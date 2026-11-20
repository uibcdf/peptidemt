"""Installed isolated CPU worker. Provider imports occur only after preflight."""

import importlib.metadata
import importlib.util
import json
import os
import pickle
import platform
import resource
import sys
import traceback
from pathlib import Path

from ._data import decode, encode, freeze
from ._hydramp_process import configure_child, sha256, source_manifest

_GLOBALS = {
    ("lightgbm.engine", "CVBooster"),
    ("lightgbm.basic", "Booster"),
    ("collections", "defaultdict"),
    ("collections", "OrderedDict"),
    ("numpy.core.multiarray", "scalar"),
    ("numpy", "dtype"),
}


class _ReviewedUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) not in _GLOBALS:
            raise pickle.UnpicklingError("Unreviewed model global")
        return super().find_class(module, name)

    def persistent_load(self, pid):
        raise pickle.UnpicklingError("Persistent model references unsupported")


def _save(path, data):
    temporary = path.with_suffix(".writing")
    temporary.write_text(json.dumps(encode(freeze(data))))
    temporary.replace(path)


def _validate(packet):
    if packet["schema"] != "peptidemt.lightcpp_request@1":
        raise ValueError("Unsupported worker request")
    config = packet["bundle"]
    if source_manifest(Path(__file__).parent) != dict(packet["consumer_source_sha256"]):
        raise ValueError("Installed PeptideMT worker source differs")
    root = Path(config["source_root"]).resolve()
    for name, digest in config["source_sha256"].items():
        path = (root / name).resolve()
        if not path.is_relative_to(root) or sha256(path) != digest:
            raise ValueError("Pinned native source/table differs: " + name)
    if sha256(config["model_path"]) != config["model_sha256"]:
        raise ValueError("Pinned model bytes differ")
    if platform.python_version() != config["python_version"]:
        raise ValueError("Pinned Python version differs")
    versions = {
        name: importlib.metadata.version(name) for name in config["expected_versions"]
    }
    if versions != dict(config["expected_versions"]):
        raise ValueError("Pinned native runtime differs")
    records, limits = packet["records"], packet["limits"]
    if (
        len(records) > min(limits["max_records"], limits["max_model_evaluations"])
        or sum(
            len(r["sequence"].encode())
            + len(r["token"].encode())
            + len(r["id"].encode())
            for r in records
        )
        > limits["max_input_bytes"]
    ):
        raise ValueError("Input/evaluation limit exceeded")
    if len({r["id"] for r in records}) != len(records):
        raise ValueError("Native IDs must be unique")
    if any(
        len(r["sequence"]) < 6 or set(r["sequence"]) - set("ACDEFGHIKLMNPQRSTVWY")
        for r in records
    ):
        raise ValueError("Unsupported sequence view")
    return versions


def _module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _load_context(config, state, save):
    from depdigest import dep_digest

    def load():
        # Resolve installed numerical packages independently of provider source.
        origins = {}
        for distribution, package in (
            ("lightgbm", "lightgbm"),
            ("numpy", "numpy"),
            ("pandas", "pandas"),
            ("scipy", "scipy"),
            ("scikit-learn", "sklearn"),
            ("biopython", "Bio"),
            ("peptides", "peptides"),
        ):
            expected = Path(
                importlib.metadata.distribution(distribution).locate_file(
                    package + "/__init__.py"
                )
            ).resolve()
            candidate = importlib.util.find_spec(package)
            if candidate is None or Path(candidate.origin).resolve() != expected:
                raise ValueError("Shadowed numerical runtime: " + package)
            origins[package] = str(expected)
        import lightgbm
        import numpy

        state["import_origins"] = origins
        root = Path(config["source_root"])
        native = _module("optimization", root / "src/optimization.py")
        cli = _module(
            "_peptidemt_lightcpp_native_cli", root / "scripts/lightcppgen_optimizer.py"
        )
        state["loads_started"] += 1
        save()
        with Path(config["model_path"]).open("rb") as handle:
            original = _ReviewedUnpickler(handle).load()
        if (
            type(original) is not dict
            or type(original.get("refit_model")) is not lightgbm.Booster
            or original.get("best_iteration") != 547
        ):
            raise ValueError("Unsupported original refit/iteration contract")
        model = original["refit_model"]
        featurizer = native.Featurizer(data_folder=str(root / "data"))
        cli.validate_model_features(model, featurizer)
        if len(featurizer.feature_names) != 20:
            raise ValueError("Expected twenty native features")
        predict = model.predict

        def guarded_predict(features, *args, **kwargs):
            if args or kwargs != {"num_iteration": 547}:
                raise ValueError("Changed native prediction policy")
            if list(features.columns) != list(
                model.feature_name()
            ) or features.shape != (1, 20):
                raise ValueError("Changed native feature frame")
            if not numpy.isfinite(features.to_numpy(dtype=float)).all():
                raise ValueError("Nonfinite native features")
            if state["predictions_started"] >= state["maximum_evaluations"]:
                raise ValueError("Prediction budget exhausted")
            state["predictions_started"] += 1
            save()  # A started call remains spent if native prediction fails.
            value = predict(features, **kwargs)
            if value.shape != (1,) or not numpy.isfinite(value).all():
                raise ValueError("Nonfinite or nonscalar native output")
            state["predictions_completed"] += 1
            save()
            return value

        model.predict = guarded_predict
        return cli, {
            "optimization": native,
            "model": model,
            "best_iteration": 547,
            "featurizer": featurizer,
        }

    guarded = load
    for library in reversed(
        ("lightgbm", "numpy", "pandas", "scipy", "sklearn", "Bio", "peptides")
    ):
        guarded = dep_digest(library)(guarded)
    return guarded()


def run(packet, directory):
    """Persist started calls and partial native output on failure; never retry."""
    directory = Path(directory)
    state = {
        "loads_started": 0,
        "predictions_started": 0,
        "predictions_completed": 0,
        "maximum_evaluations": packet["limits"]["max_model_evaluations"],
        "stage": "identity",
    }
    response = {"state": state}
    state_path = directory / "state.json"

    def save():
        _save(state_path, state)

    rows, cli = [], None
    try:
        state["versions"] = _validate(packet)
        state["stage"] = "load"
        cli, ctx = _load_context(packet["bundle"], state, save)
        state["stage"] = "predict"
        for record in packet["records"]:
            value, _ = cli.predict_sequence(ctx, record["sequence"])
            rows.append(
                {
                    "id": record["id"],
                    "sequence": record["sequence"],
                    "length": len(record["sequence"]),
                    "penetration_score": value,
                    "anomaly_score": "",
                }
            )
    except Exception as error:
        response.update(failure="native_failure", cause_type=type(error).__name__)
        traceback.print_exc()
    finally:
        save()
        if cli is not None:
            output = directory / "native.csv"
            cli.write_rows(
                output,
                rows,
                ["id", "sequence", "length", "penetration_score", "anomaly_score"],
            )
            response["csv_text"] = output.read_bytes().decode("utf-8")
        _save(directory / "response.json", response)
    return response


def main():
    path = Path(sys.argv[1]).resolve()
    packet = decode(json.loads(path.read_text()))
    configure_child(packet["limits"], packet["parent_pid"])
    resource.setrlimit(resource.RLIMIT_CPU, (packet["limits"]["cpu_seconds"],) * 2)
    os.environ["OMP_THREAD_LIMIT"] = str(packet["limits"]["threads"])

    def offline(event, args):
        if event in ("socket.connect", "socket.getaddrinfo", "subprocess.Popen"):
            raise RuntimeError("Offline inference worker")

    sys.addaudithook(offline)
    run(packet, path.parent)


if __name__ == "__main__":
    main()
