"""Installed isolated PerseuCPP CPU worker; provider imports follow preflight."""

import csv
import hashlib
import importlib.abc
import importlib.metadata
import importlib.util
import io
import json
import os
import pickle
import platform
import resource
import sys
import tempfile
import traceback
import warnings
from pathlib import Path
from types import SimpleNamespace

from ._data import decode, encode, freeze
from ._hydramp_process import configure_child, sha256, source_manifest

HEADER = "seq,prob_cpp,Classification_cpp,prob_eff,Classification_eff\n"
_GLOBALS = {
    ("sklearn.ensemble._forest", "ExtraTreesClassifier"),
    ("sklearn.tree._classes", "ExtraTreeClassifier"),
    ("sklearn.tree._tree", "Tree"),
    ("numpy.core.multiarray", "_reconstruct"),
    ("numpy.core.multiarray", "scalar"),
    ("numpy", "ndarray"),
    ("numpy", "dtype"),
}


class _ReviewedUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) not in _GLOBALS:
            raise pickle.UnpicklingError("Unreviewed PerseuCPP model global")
        return super().find_class(module, name)

    def persistent_load(self, pid):
        raise pickle.UnpicklingError("Persistent model references unsupported")


def _save(path, data):
    temporary = path.with_suffix(".writing")
    temporary.write_text(json.dumps(encode(freeze(data))))
    temporary.replace(path)


def _validate(packet):
    if packet["schema"] != "peptidemt.perseucpp_request@1":
        raise ValueError("Unsupported PerseuCPP request")
    if source_manifest(Path(__file__).parent) != dict(packet["consumer_source_sha256"]):
        raise ValueError("Installed PeptideMT worker source differs")
    config, limits = packet["bundle"], packet["limits"]
    root = Path(config["source_root"]).resolve()
    for name, digest in config["source_sha256"].items():
        path = (root / name).resolve()
        if not path.is_relative_to(root) or sha256(path) != digest:
            raise ValueError("Pinned native source differs: " + name)
    for prefix in ("cpp", "efficiency"):
        if sha256(config[prefix + "_model_path"]) != config[prefix + "_model_sha256"]:
            raise ValueError("Pinned " + prefix + " model bytes differ")
    if platform.python_version() != config["python_version"]:
        raise ValueError("Pinned Python version differs")
    versions = {
        name: importlib.metadata.version(name) for name in config["expected_versions"]
    }
    if versions != dict(config["expected_versions"]):
        raise ValueError("Pinned native runtime differs")
    records = packet["records"]
    if (
        len(records) > limits["max_records"]
        or len({r["sequence"] for r in records}) > limits["max_model_evaluations"]
        or sum(len(r["sequence"].encode()) + len(r["token"].encode()) for r in records)
        > limits["max_input_bytes"]
    ):
        raise ValueError("Input/evaluation limit exceeded")
    if len({r["token"] for r in records}) != len(records):
        raise ValueError("Occurrence tokens must be unique")
    if any(
        len(r["sequence"]) < 2 or set(r["sequence"]) - set("ACDEFGHIKLMNPQRSTVWY")
        for r in records
    ):
        raise ValueError("Unsupported native sequence view")
    return versions


def _module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _start_prediction(state, stage, count, save):
    spent = state["cpp_rows_started"] + state["eff_rows_started"]
    if (
        count < 1
        or state[stage + "_batches_started"]
        or spent + count > state["maximum_evaluations"]
    ):
        raise ValueError("Prediction budget exhausted")
    state[stage + "_batches_started"] += 1
    state[stage + "_rows_started"] += count
    save()


def _load_context(config, state, save, directory):
    from depdigest import dep_digest

    def load():
        origins = {}
        for distribution, package in (
            ("numpy", "numpy"),
            ("pandas", "pandas"),
            ("scipy", "scipy"),
            ("scikit-learn", "sklearn"),
            ("biopython", "Bio"),
        ):
            expected = Path(
                importlib.metadata.distribution(distribution).locate_file(
                    package + "/__init__.py"
                )
            ).resolve()
            candidate = importlib.util.find_spec(package)
            if candidate is None or Path(candidate.origin).resolve() != expected:
                raise ValueError("Shadowed native runtime: " + package)
            origins[package] = str(expected)
        import numpy as np
        from Bio import SeqIO
        from sklearn.ensemble import ExtraTreesClassifier

        state["import_origins"] = origins
        root = Path(config["source_root"])
        old_utils = sys.modules.get("utils")
        try:
            utils = _module("utils", root / "utils.py")
            native = _module("_peptidemt_perseucpp_native", root / "PERSEUcpp.py")
        finally:
            if old_utils is None:
                sys.modules.pop("utils", None)
            else:
                sys.modules["utils"] = old_utils
        if native.utils is not utils:
            raise ValueError("Native utility source differs")
        context = {
            "native": native,
            "sequences": [],
            "cpp_probabilities": [],
            "eff_sequences": [],
            "eff_probabilities": [],
            "models": {},
        }

        def no_fit(*args, **kwargs):
            raise RuntimeError("Training/fitting is not part of inference")

        ExtraTreesClassifier.fit = no_fit

        def predict(model, stage, frame, original):
            state["stage"] = stage
            if (
                list(frame.columns) != list(model.feature_names_in_)
                or not np.isfinite(frame.to_numpy(dtype=float)).all()
            ):
                raise ValueError("Native feature frame differs or is nonfinite")
            _start_prediction(state, stage, len(frame), save)
            values = original(frame)
            state[stage + "_batches_returned"] += 1
            save()
            if (
                values.shape != (len(frame), 2)
                or not np.isfinite(values).all()
                or ((values < 0) | (values > 1)).any()
                or not np.allclose(values.sum(axis=1), 1)
            ):
                raise ValueError("Invalid native probability array")
            probabilities = values[:, 1].tolist()
            context[stage + "_probabilities"] = probabilities
            if stage == "cpp":
                state["positive_sequences"] = [
                    s
                    for s, p in zip(context["sequences"], probabilities, strict=True)
                    if p >= 0.5
                ]
                state["efficiency_subset_evaluated"] = True
            else:
                context["eff_sequences"] = list(state["positive_sequences"])
            # Immutable per-stage checkpoints survive a killed worker. Never
            # overwrite the CPP checkpoint while committing efficiency output.
            checkpoint = directory / ("completed-" + stage + ".csv")
            checkpoint.write_text(_completed_cpp_csv(context))
            state[stage + "_csv_sha256"] = sha256(checkpoint)
            state[stage + "_batches_completed"] += 1
            state[stage + "_rows_completed"] += len(frame)
            save()
            return values

        def load_model(handle):
            name = Path(handle.name).name
            if name not in ("PERSEU-MODEL.pkl", "PERSEU-Efficiency.pkl"):
                handle.close()
                raise ValueError("Unexpected native model filename")
            prefix, stage, dimension = (
                ("cpp", "cpp", 546)
                if name == "PERSEU-MODEL.pkl"
                else ("efficiency", "eff", 5)
            )
            try:
                if (
                    Path(handle.name).resolve()
                    != Path(config[prefix + "_model_path"]).resolve()
                ):
                    raise ValueError("Native model path differs")
                if state["loads_started"] >= 2:
                    raise ValueError("Native model-load bound exceeded")
                state["stage"] = "load_" + stage
                state["loads_started"] += 1
                save()
                model = _ReviewedUnpickler(handle).load()
                state["loads_completed"] += 1
                save()
            finally:
                handle.close()
            features = list(model.feature_names_in_)
            feature_hash = hashlib.sha256(
                json.dumps(features, separators=(",", ":")).encode()
            ).hexdigest()
            if (
                type(model) is not ExtraTreesClassifier
                or model.n_features_in_ != dimension
                or feature_hash != config[prefix + "_feature_sha256"]
                or not np.array_equal(model.classes_, [0, 1])
                or len(model.estimators_) != 100
                or model.n_jobs not in (None, 1)
            ):
                raise ValueError(
                    "Native model/feature/class/parallelism identity differs"
                )
            state.setdefault("models", {})[stage] = {
                "features": dimension,
                "classes": model.classes_.tolist(),
                "trees": len(model.estimators_),
                "feature_sha256": feature_hash,
                "n_jobs": model.n_jobs,
            }
            original = model.predict_proba
            model.predict_proba = lambda frame: predict(model, stage, frame, original)
            context["models"][stage] = model
            save()
            return model

        def closing_records(*args, **kwargs):
            with SeqIO.parse(*args, **kwargs) as records:
                yield from records

        original_matrix = native.test_matrix

        def matrix(data, features):
            state["stage"] = "features"
            state["features_started"] += 1
            save()
            table = original_matrix(data, features)
            sequence_order = list(table["seq"])
            if (
                len(sequence_order) != len(set(sequence_order))
                or set(sequence_order) != set(state["unique_sequences"])
                or len(table.columns) != 547
            ):
                raise ValueError(
                    "Native unique-view feature-table correspondence differs"
                )
            context["sequences"] = sequence_order
            state["native_order"] = sequence_order
            state["features_completed"] = len(table)
            save()
            return table

        native.pickle = SimpleNamespace(load=load_model)
        native.SeqIO = SimpleNamespace(parse=closing_records)
        native.test_matrix = matrix
        return context

    guarded = load
    for name in reversed(("numpy", "pandas", "scipy", "sklearn", "Bio")):
        guarded = dep_digest(name)(guarded)
    return guarded()


def _completed_cpp_csv(context):
    """Declared native-shaped union of completed stages, never invented scores."""
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(
        ("seq", "prob_cpp", "Classification_cpp", "prob_eff", "Classification_eff")
    )
    efficiencies = dict(
        zip(context["eff_sequences"], context["eff_probabilities"], strict=True)
    )
    for sequence, score in zip(
        context["sequences"], context["cpp_probabilities"], strict=True
    ):
        efficiency = efficiencies.get(sequence)
        writer.writerow(
            (
                sequence,
                score,
                int(score >= 0.5),
                efficiency,
                "-" if efficiency is None else "High" if efficiency >= 0.5 else "Low",
            )
        )
    return output.getvalue()


def run(packet, directory):
    """Run one finite native call; preserve completed CPP on later failure."""
    directory = Path(directory)
    state = {
        "stage": "identity",
        "loads_started": 0,
        "loads_completed": 0,
        "features_started": 0,
        "features_completed": 0,
        "maximum_evaluations": packet["limits"]["max_model_evaluations"],
        "efficiency_subset_evaluated": False,
        "positive_sequences": [],
        "unique_sequences": list(
            dict.fromkeys(r["sequence"] for r in packet["records"])
        ),
        "requested_occurrences": len(packet["records"]),
    }
    for stage in ("cpp", "eff"):
        for suffix in (
            "batches_started",
            "batches_returned",
            "batches_completed",
            "rows_started",
            "rows_completed",
        ):
            state[stage + "_" + suffix] = 0
    response, context = {"state": state}, None

    def save():
        _save(directory / "state.json", state)

    warnings_by_message = {}
    with warnings.catch_warnings():
        warnings.simplefilter("always")

        def record_warning(message, category, filename, lineno, file=None, line=None):
            key = (category.__name__, str(message), filename, lineno)
            warnings_by_message[key] = warnings_by_message.get(key, 0) + 1
            state["warnings"] = tuple(
                {
                    "category": k[0],
                    "message": k[1],
                    "filename": k[2],
                    "lineno": k[3],
                    "count": count,
                }
                for k, count in warnings_by_message.items()
            )
            save()

        warnings.showwarning = record_warning
        try:
            state["versions"] = _validate(packet)
            if not packet["records"]:
                response.update(
                    csv_text=HEADER, row_tokens=(), operation_outcome="complete"
                )
                state["stage"] = "empty_request"
            else:
                state["stage"] = "load"
                context = _load_context(packet["bundle"], state, save, directory)
                # Dependency diagnostics may install their own warning hook.
                # Reclaim only this private child capture after receiving them.
                state["warning_capture_reinstalled_after_dependencies"] = (
                    warnings.showwarning is not record_warning
                )
                state["warning_capture_scope"] = (
                    "native model load/features/prediction; import diagnostics in streams"
                )
                warnings.showwarning = record_warning
                path = directory / "input.fasta"
                # Narrow provider codec for already validated canonical views;
                # no general FASTA parser, chemistry conversion or ID inference.
                path.write_text(
                    "".join(
                        f">view-{i}\n{s}\n"
                        for i, s in enumerate(state["unique_sequences"])
                    )
                )
                state["input_sha256"] = sha256(path)
                for name, key in (
                    ("PERSEU-MODEL.pkl", "cpp_model_path"),
                    ("PERSEU-Efficiency.pkl", "efficiency_model_path"),
                ):
                    (directory / name).symlink_to(Path(packet["bundle"][key]).resolve())
                try:
                    context["native"].process_cpps(str(path))
                except UnboundLocalError as error:
                    if (
                        state["cpp_batches_completed"]
                        and not state["positive_sequences"]
                        and "df_result" in str(error)
                    ):
                        state["corrected_native_empty_branch"] = {
                            "type": type(error).__name__,
                            "message": str(error),
                        }
                        response["generated_from_completed_CPP"] = True
                    else:
                        raise
                response["operation_outcome"] = "complete"
                state["stage"] = "complete"
        except Exception as error:
            response.update(
                failure="native_failure",
                cause_type=type(error).__name__,
                operation_outcome="failed",
            )
            traceback.print_exc()
        finally:
            if context is not None and state["cpp_batches_completed"]:
                result_path = directory / "Results.csv"
                if (
                    result_path.is_file()
                    and result_path.stat().st_size
                    <= packet["limits"]["max_output_bytes"]
                ):
                    response["original_result_csv"] = result_path.read_bytes().decode(
                        "utf-8"
                    )
                if "original_result_csv" in response and not response.get("failure"):
                    response["csv_text"] = response["original_result_csv"]
                else:
                    response["csv_text"] = _completed_cpp_csv(context)
                    response["generated_from_completed_CPP"] = True
                response["row_tokens"] = tuple(
                    {
                        "record_index": i,
                        "tokens": tuple(
                            r["token"]
                            for r in packet["records"]
                            if r["sequence"] == sequence
                        ),
                    }
                    for i, sequence in enumerate(context["sequences"])
                )
                if response.get("failure"):
                    response["operation_outcome"] = "partial"
            matrix_path = directory / "cpps_test_matrix.csv"
            if (
                matrix_path.is_file()
                and matrix_path.stat().st_size <= packet["limits"]["max_output_bytes"]
            ):
                response["matrix_csv"] = matrix_path.read_bytes().decode("utf-8")
                state["matrix_sha256"] = sha256(matrix_path)
            # Preserve exact unique messages plus counts without flooding stderr.
            state.setdefault("warnings", ())
            save()
            _save(directory / "response.json", response)
    return response


def main():
    path = Path(sys.argv[1]).resolve()
    packet = decode(json.loads(path.read_text()))
    configure_child(packet["limits"], packet["parent_pid"])
    resource.setrlimit(resource.RLIMIT_CPU, (packet["limits"]["cpu_seconds"],) * 2)
    os.environ["OMP_THREAD_LIMIT"] = str(packet["limits"]["threads"])
    directory = path.parent
    alias = Path(packet["short_temporary_alias"])
    if not alias.is_symlink() or alias.resolve() != (directory / "tmp").resolve():
        raise ValueError("Unreceived short temporary alias")
    os.environ["TMPDIR"] = str(alias)
    tempfile.tempdir = str(alias)

    def offline(event, args):
        if event in (
            "socket.connect",
            "socket.getaddrinfo",
            "subprocess.Popen",
            "os.system",
        ):
            raise RuntimeError("Offline sequential inference worker")
        if event == "open" and isinstance(args[0], str):
            writing = (
                isinstance(args[1], str) and any(m in args[1] for m in "wax+")
            ) or (
                len(args) > 2
                and isinstance(args[2], int)
                and args[2]
                & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)
            )
            if writing and not Path(args[0]).resolve().is_relative_to(directory):
                raise RuntimeError("Write outside owned worker directory")

    class NoNeural(importlib.abc.MetaPathFinder):
        def find_spec(self, fullname, path=None, target=None):
            if fullname.split(".")[0] in {"torch", "tensorflow", "jax", "esm", "cupy"}:
                raise RuntimeError("Neural/GPU engines are outside this native route")

    sys.meta_path.insert(0, NoNeural())
    sys.addaudithook(offline)
    run(packet, directory)


if __name__ == "__main__":
    main()
