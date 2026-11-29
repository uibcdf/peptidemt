"""Isolated Linux worker for the exact historical CPP2Vec classification pair."""

import ast
import hashlib
import importlib.metadata
import importlib.util
import io
import json
import os
import pickle
import platform
import resource
import sys
import traceback
import warnings
from pathlib import Path
from types import SimpleNamespace

from ._cpp2vec_isolation import restrict_worker
from ._data import decode, load_json
from ._hydramp_process import configure_child, sha256, source_manifest
from .cpp2vec import (
    _DIGESTS,
    _DISTRIBUTIONS,
    _INPUT_CONTRACT,
    _REQUEST_SCHEMA,
    _REVISION,
)

_SIZES = {"embedding_helper": 2418, "word2vec": 729567, "svc": 31148323}
_ARRAYS = {
    ("numpy", "dtype"),
    ("numpy", "ndarray"),
    ("numpy.core.multiarray", "_reconstruct"),
}
_GLOBALS = {
    "word2vec": _ARRAYS
    | {
        ("builtins", "hash"),
        ("builtins", "int"),
        ("collections", "defaultdict"),
        ("gensim.models.keyedvectors", "KeyedVectors"),
        ("gensim.models.word2vec", "Word2Vec"),
        ("gensim.utils", "call_on_class_only"),
        ("numpy.random._pickle", "__randomstate_ctor"),
    },
    "svc": _ARRAYS
    | {("numpy.core.multiarray", "scalar"), ("sklearn.svm._classes", "SVC")},
}


class _ReviewedUnpickler(pickle.Unpickler):
    def __init__(self, stream, allowed, **kwargs):
        super().__init__(stream, **kwargs)
        self.allowed = allowed

    def find_class(self, module, name):
        if (module, name) not in self.allowed:
            raise pickle.UnpicklingError(
                f"Unreviewed CPP2Vec model global: {module}.{name}"
            )
        return super().find_class(module, name)

    def persistent_load(self, pid):
        raise pickle.UnpicklingError("Persistent model references unsupported")


def _validate(packet):
    config = packet["bundle"]
    if (
        packet["schema"] != _REQUEST_SCHEMA
        or config["source_revision"] != _REVISION
        or config["resource_sha256"] != _DIGESTS
    ):
        raise ValueError("Unreceived CPP2Vec method")
    if source_manifest(Path(__file__).parent) != dict(packet["consumer_source_sha256"]):
        raise ValueError("Installed PeptideMT worker source differs")
    for name, digest in _DIGESTS.items():
        path = Path(config["paths"][name])
        if (
            not path.is_absolute()
            or path.stat().st_size != _SIZES[name]
            or sha256(path) != digest
        ):
            raise ValueError(f"Pinned CPP2Vec bytes differ: {name}")
    if platform.python_version() != config["python_version"] or sys.version_info[
        :2
    ] != (3, 14):
        raise ValueError("Pinned CPP2Vec Python version differs")
    records, limits = packet["records"], packet["limits"]
    if (
        len(records) > min(limits["max_records"], limits["max_model_evaluations"])
        or sum(len(r["token"].encode()) + len(r["sequence"].encode()) for r in records)
        > limits["max_input_bytes"]
        or len({row["token"] for row in records}) != len(records)
    ):
        raise ValueError("Invalid occurrence or input/evaluation limit exceeded")
    alphabet = set(_INPUT_CONTRACT["alphabet"])
    if any(
        not (1 <= len(row["sequence"]) <= 36) or set(row["sequence"]) - alphabet
        for row in records
    ):
        raise ValueError("Unsupported CPP2Vec sequence view")
    versions = {name: importlib.metadata.version(name) for name in _DISTRIBUTIONS}
    if versions != dict(config["expected_versions"]):
        raise ValueError("Pinned CPP2Vec distribution versions differ")
    return versions


def _load_runtime(state):
    from depdigest import dep_digest

    origins = {}
    library_roots = tuple(
        {Path(prefix).resolve() / "lib" for prefix in (sys.prefix, sys.base_prefix)}
    )
    for distribution, module in _DISTRIBUTIONS.items():
        dist = importlib.metadata.distribution(distribution)
        spec = importlib.util.find_spec(module)
        possible = (
            Path(dist.locate_file(f"{module}/__init__.py")).resolve(),
            Path(dist.locate_file(f"{module}.py")).resolve(),
        )
        origin = Path(spec.origin).resolve() if spec and spec.origin else None
        if origin not in possible or not any(
            origin.is_relative_to(root) for root in library_roots
        ):
            raise ValueError(f"Shadowed or out-of-prefix CPP2Vec dependency: {module}")
        origins[module] = str(origin)
    state["import_origins"] = origins

    def load():
        import gensim.utils
        import numpy
        from gensim.models import Word2Vec
        from sklearn.svm import SVC
        from threadpoolctl import threadpool_info

        pools = threadpool_info()
        if any(pool["num_threads"] != 1 for pool in pools):
            raise ValueError("CPP2Vec requires a single numerical thread")
        state["thread_pools"] = pools
        return SimpleNamespace(
            np=numpy,
            gensim_utils=gensim.utils,
            word2vec_type=Word2Vec,
            svc_type=SVC,
            library_roots=library_roots,
        )

    return dep_digest("gensim")(dep_digest("sklearn")(load))()


def _verified_bytes(paths, name):
    with Path(paths[name]).open("rb") as source:
        data = source.read(_SIZES[name] + 1)
    if len(data) != _SIZES[name] or hashlib.sha256(data).hexdigest() != _DIGESTS[name]:
        raise ValueError(f"Pinned CPP2Vec bytes changed: {name}")
    return data


def _deserialize(paths, name, state, save, *, encoding="ASCII"):
    stream = io.BytesIO(_verified_bytes(paths, name))
    state["loads_started"].append(name)
    save()
    result = _ReviewedUnpickler(stream, _GLOBALS[name], encoding=encoding).load()
    if stream.read(1):
        raise ValueError("Trailing data in CPP2Vec model")
    state["loads_completed"].append(name)
    save()
    return result


def _embedding(runtime, paths, state, save):
    original = runtime.gensim_utils.unpickle

    def exact_load(path):
        if (
            Path(path) != Path(paths["word2vec"])
            or "word2vec" in state["loads_started"]
        ):
            raise ValueError("Unexpected Word2Vec load")
        return _deserialize(paths, "word2vec", state, save, encoding="latin1")

    try:
        runtime.gensim_utils.unpickle = exact_load
        embedding = runtime.word2vec_type.load(str(paths["word2vec"]), rethrow=True)
    finally:
        runtime.gensim_utils.unpickle = original
    if (
        type(embedding) is not runtime.word2vec_type
        or embedding.wv.vector_size != 200
        or embedding.wv.vectors.shape != (446, 200)
    ):
        raise ValueError("Unexpected received CPP2Vec embedding")
    return embedding


def _classifier(runtime, paths, state, save):
    model = _deserialize(paths, "svc", state, save)
    if (
        type(model) is not runtime.svc_type
        or model.n_features_in_ != 7000
        or model.classes_.dtype.kind not in "iu"
        or model.classes_.tolist() != [0, 1]
        or model.C != 1.0
        or not model.probability
        or model.kernel != "rbf"
        or model.gamma != "scale"
    ):
        raise ValueError("Unexpected historical CPP2Vec SVC contract")
    state["class_order"] = [0, 1]
    return model


def _features(runtime, paths, padded, embedding):
    # Execute only the exact received helper, leaving its unrelated imports and
    # file-based sequence preparation outside this sequence-view adapter.
    text = _verified_bytes(paths, "embedding_helper")
    tree = ast.parse(text, filename=str(paths["embedding_helper"]))
    (helper,) = (
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "w2v_emb_gen"
    )
    scope = {"np": runtime.np, "__builtins__": {"len": len, "range": range}}
    exec(
        compile(
            ast.Module([helper], type_ignores=[]),
            str(paths["embedding_helper"]),
            "exec",
        ),
        scope,
    )
    matrix = scope[helper.name](padded, embedding, 2)
    if len(padded) == 1 and matrix.shape == (7000,):
        matrix = matrix.reshape(1, 7000)
    if matrix.shape != (len(padded), 7000) or not runtime.np.isfinite(matrix).all():
        raise ValueError("Invalid historical CPP2Vec feature matrix")
    return matrix


def _score(runtime, paths, records, state, failures, save):
    if not records:
        return []
    state["stage"] = "embedding_load"
    embedding = _embedding(runtime, paths, state, save)
    eligible, padded = [], []
    for record in records:
        view = record["sequence"].ljust(36, "X")
        missing = next(
            (view[i : i + 2] for i in range(35) if view[i : i + 2] not in embedding.wv),
            None,
        )
        if missing is None:
            eligible.append(record)
            padded.append(view)
        else:
            failures[record["token"]] = f"unknown_dipeptide:{missing}"
    save()
    if not eligible:
        return []
    state["stage"] = "features"
    matrix = _features(runtime, paths, padded, embedding)
    state["feature_shape"] = list(matrix.shape)
    state["feature_sha256"] = hashlib.sha256(matrix.tobytes(order="C")).hexdigest()
    state["stage"] = "classifier_load"
    classifier = _classifier(runtime, paths, state, save)
    state["stage"] = "predict"
    state["predictions_started"] = len(eligible)
    save()
    native = classifier.predict_proba(matrix)
    state["probability_batch_returned"] = True
    probabilities = runtime.np.asarray(native)
    state["predictions_returned"] = len(probabilities) if probabilities.ndim == 2 else 0
    save()
    if (
        probabilities.shape != (len(eligible), 2)
        or probabilities.dtype.kind not in "fiu"
        or not runtime.np.isfinite(probabilities).all()
        or (probabilities < 0).any()
        or (probabilities > 1).any()
    ):
        raise ValueError("Invalid historical CPP2Vec probabilities")
    state["predictions_completed"] = len(eligible)
    return [
        {**record, "predict_proba": [float(value) for value in pair]}
        for record, pair in zip(eligible, probabilities, strict=True)
    ]


def run(packet, publish):
    """Keep a journal of spent calls and occurrence refusals on worker stdout."""
    state = {
        "stage": "identity",
        "loads_started": [],
        "loads_completed": [],
        "predictions_started": 0,
        "predictions_returned": 0,
        "predictions_completed": 0,
        "probability_batch_returned": False,
        "warnings": [],
    }
    failures = {}

    def save():
        publish({"state": state, "failures": failures})

    def record_warning(message, category, filename, lineno, file=None, line=None):
        state["warnings"].append(
            {"category": category.__name__, "message": str(message)}
        )
        save()

    save()
    response = {}
    rows = []
    with warnings.catch_warnings():
        warnings.simplefilter("always")
        warnings.showwarning = record_warning
        try:
            state["versions"] = _validate(packet)
            state["stage"] = "runtime"
            save()
            runtime = _load_runtime(state)
            # Dependency imports can configure warning routing. Restore this
            # child-local journal before opening either artifact.
            warnings.showwarning = record_warning
            warnings.simplefilter("always")
            paths = packet["bundle"]["paths"]
            state["stage"] = "isolation"
            save()
            state["landlock_abi"] = restrict_worker(
                (*runtime.library_roots, Path("/usr/lib")), tuple(paths.values())
            )
            rows = _score(runtime, paths, packet["records"], state, failures, save)
            state["stage"] = "complete"
        except Exception as error:
            response.update(failure="native_failure", cause_type=type(error).__name__)
            traceback.print_exc()
    response.update(state=state, failures=failures, rows=rows)
    publish(response)
    return response


def main():
    packet = decode(load_json(Path(sys.argv[1]).read_text(encoding="utf-8")))
    configure_child(packet["limits"], packet["parent_pid"])
    resource.setrlimit(resource.RLIMIT_CPU, (packet["limits"]["cpu_seconds"],) * 2)
    resource.setrlimit(
        resource.RLIMIT_FSIZE, (packet["limits"]["max_output_bytes"],) * 2
    )
    os.environ["OMP_THREAD_LIMIT"] = "1"
    if packet["limits"]["threads"] != 1:
        raise ValueError("CPP2Vec requires one worker thread")
    run(packet, lambda event: print(json.dumps(event, allow_nan=False), flush=True))


if __name__ == "__main__":
    main()
