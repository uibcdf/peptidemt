"""Model-free controls for the historical CPP2Vec score-only route."""

import io
import json
import os
import pickle
import platform
import shutil
import subprocess
import sys
import venv
import warnings
from copy import deepcopy
from dataclasses import asdict, replace
from pathlib import Path
from types import SimpleNamespace

import pytest

import peptidemt
from peptidemt import (
    AssessmentLimits,
    AssessmentSet,
    CPP2VecBundle,
    PythonAssessmentExecution,
    SequenceRecord,
    assess,
    cpp2vec_method,
)
from peptidemt import _cpp2vec_worker as worker
from peptidemt import cpp2vec as route
from peptidemt._hydramp_process import sha256, source_manifest


@pytest.fixture
def bundle(tmp_path):
    paths = {name: tmp_path / name for name in route._DIGESTS}
    for path in paths.values():
        path.write_text("Invented text sentinel.")
    return CPP2VecBundle(
        **{name: str(path) for name, path in paths.items()},
        python_version="3.14.10",
        expected_versions={name: "invented" for name in route._DISTRIBUTIONS},
        use_reference="Invented controls only",
    )


@pytest.fixture
def execution(tmp_path):
    return PythonAssessmentExecution(
        sys.executable,
        AssessmentLimits(
            temporary_root=str(tmp_path),
            max_records=5,
            max_model_evaluations=5,
            wall_seconds=20,
            rss_stop_bytes=512 * 1024**2,
            address_space_bytes=1024**3,
            max_output_bytes=8 * 1024**2,
            cpu_ids=(
                min(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else 0,
            ),
        ),
    )


def packet(bundle, execution, sequences=("ACD",)):
    return {
        "schema": route._REQUEST_SCHEMA,
        "bundle": {
            **bundle.describe(),
            "paths": {name: getattr(bundle, name) for name in route._DIGESTS},
        },
        "consumer_source_sha256": source_manifest(Path(worker.__file__).parent),
        "limits": asdict(execution.limits),
        "records": tuple(
            {"token": f"input-{i}", "sequence": seq} for i, seq in enumerate(sequences)
        ),
    }


def test_bundle_is_relocatable_and_factory_does_not_dispatch(bundle, monkeypatch):
    monkeypatch.setattr(
        route, "_execute_worker", lambda *args: pytest.fail("Worker started")
    )
    method = cpp2vec_method(bundle=bundle)
    relocated = cpp2vec_method(bundle=replace(bundle, word2vec="/elsewhere/word2vec"))
    assert method.fingerprint == relocated.fingerprint
    assert method.configuration["source_revision"] == route._REVISION
    assert method.configuration["resource_sha256"] == route._DIGESTS
    assert method.profile.label_checks == ()
    assert not method.profile.details
    with pytest.raises(ValueError, match="absolute"):
        replace(bundle, svc="relative")


def test_optional_factory_can_be_inspected_without_numerical_imports(bundle):
    script = """
import importlib.abc
import json
import sys
class Guard(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name in {"numpy", "gensim", "scipy", "sklearn", "peptidemt._cpp2vec_worker"}:
            raise AssertionError(f"Unexpected optional import: {name}")
sys.meta_path.insert(0, Guard())
from peptidemt import CPP2VecBundle, cpp2vec_method
method = cpp2vec_method(bundle=CPP2VecBundle(**json.loads(sys.argv[1])))
assert method.describe()["capabilities"]["outputs"] == ("cpp_probability",)
"""
    config = {
        **{name: getattr(bundle, name) for name in route._DIGESTS},
        "python_version": bundle.python_version,
        "expected_versions": dict(bundle.expected_versions),
        "use_reference": bundle.use_reference,
    }
    subprocess.run(
        [sys.executable, "-IB", "-c", script, json.dumps(config)],
        check=True,
        timeout=10,
    )


def test_common_admission_and_limits_are_applied_before_dispatch(
    bundle, execution, monkeypatch
):
    monkeypatch.setattr(
        route, "_execute_worker", lambda *args: pytest.fail("Worker started")
    )
    method = cpp2vec_method(bundle=bundle)
    inputs = ["x", "A" * 37, SequenceRecord("CA", chemistry={"terminal": "amide"})]
    result = assess(inputs, method=method, execution=execution)
    assert result.runs[0].requested_tokens == ()
    assert len(result.runs[0].failures) == len(inputs)
    limited = replace(
        execution, limits=replace(execution.limits, max_model_evaluations=1)
    )
    assert (
        assess(["ACD", "ACD"], method=method, execution=limited)
        .runs[0]
        .operation_failure
        == "input_or_evaluation_limit"
    )


@pytest.fixture
def artificial_runtime(monkeypatch):
    np = pytest.importorskip("numpy")
    vocabulary = {
        token: np.arange(i * 256, i * 256 + 200, dtype=np.float32)
        for i, token in enumerate(("AC", "CD", "DX", "XX", "CA", "AX"))
    }
    calls = []

    class InventedSVC:
        classes_ = np.array([0, 1])
        C = 1.0
        probability = True
        n_features_in_ = 7000
        kernel = "rbf"
        gamma = "scale"

        def predict_proba(self, matrix):
            calls.append(matrix.copy())
            return np.tile((0.125, 0.875), (len(matrix), 1))

    class InventedEmbedding:
        wv = vocabulary

    runtime = SimpleNamespace(np=np, library_roots=(), svc_type=InventedSVC)
    monkeypatch.setattr(worker, "_validate", lambda packet: {"invented": "1"})
    monkeypatch.setattr(worker, "_load_runtime", lambda state: runtime)
    monkeypatch.setattr(worker, "restrict_worker", lambda *args: 8)
    monkeypatch.setattr(worker, "_embedding", lambda *args: InventedEmbedding())
    monkeypatch.setattr(worker, "_deserialize", lambda *args, **kwargs: InventedSVC())
    return runtime, calls


def use_invented_helper(monkeypatch):
    # Exercise the worker's selection of the named helper and the historic
    # single-row squeeze with only invented feature values.
    source = b"""
def w2v_emb_gen(views, embedding, k):
    return np.array(
        [[embedding.wv[s[i:i+k]] for i in range(35)] for s in views]
    ).reshape(len(views), 7000).squeeze()

raise RuntimeError("Unrelated provider code must not execute")
"""
    monkeypatch.setattr(worker, "_verified_bytes", lambda paths, name: source)


@pytest.mark.parametrize("sequences", [("ACD",), ("ACD", "CA", "ACD")])
def test_worker_shape_order_and_duplicates(
    bundle, execution, artificial_runtime, monkeypatch, sequences
):
    _, calls = artificial_runtime
    use_invented_helper(monkeypatch)
    emitted = []
    p = packet(bundle, execution, sequences)
    response = worker.run(p, lambda event: emitted.append(deepcopy(event)))
    assert "failure" not in response and len(calls) == 1
    assert calls[0].shape == (len(sequences), 7000)
    assert calls[0][0, 0] == 0 and calls[0][0, 200] == 256
    assert calls[0][0, 400] == 512 and calls[0][0, -1] == 3 * 256 + 199
    assert [row["sequence"] for row in response["rows"]] == list(sequences)
    assert all(row["predict_proba"] == [0.125, 0.875] for row in response["rows"])
    assert response["state"]["predictions_completed"] == len(sequences)
    assert any(
        state["state"]["predictions_started"] == len(sequences) for state in emitted
    )


@pytest.mark.parametrize(
    "sequences,failed_token", [(("AD",), "input-0"), (("ACD", "AD"), "input-1")]
)
def test_out_of_vocabulary_preserves_occurrence(
    bundle, execution, artificial_runtime, monkeypatch, sequences, failed_token
):
    _, calls = artificial_runtime
    use_invented_helper(monkeypatch)
    if len(sequences) == 1:
        monkeypatch.setattr(
            worker,
            "_classifier",
            lambda *args: pytest.fail("SVC dispatched for empty batch"),
        )
    response = worker.run(packet(bundle, execution, sequences), lambda event: None)
    assert "failure" not in response
    assert response["failures"] == {failed_token: "unknown_dipeptide:AD"}
    assert len(calls) == len(sequences) - 1
    assert response["state"]["predictions_completed"] == len(sequences) - 1


@pytest.mark.parametrize(
    "output", [((0.5,),), ((0.25, float("nan")),), ((0.0, 1.01),), ()]
)
def test_invalid_probability_retains_spent_call(
    bundle, execution, artificial_runtime, monkeypatch, output
):
    runtime, _ = artificial_runtime
    use_invented_helper(monkeypatch)
    monkeypatch.setattr(runtime.svc_type, "predict_proba", lambda self, matrix: output)
    response = worker.run(packet(bundle, execution), lambda event: None)
    assert response["failure"] == "native_failure"
    assert response["state"]["predictions_started"] == 1
    assert response["state"]["predictions_completed"] == 0
    assert response["state"]["predictions_returned"] == len(output)
    assert response["state"]["probability_batch_returned"]
    assert not response["rows"]


def test_reversed_classes_refused_before_scoring(
    bundle, execution, artificial_runtime, monkeypatch
):
    runtime, calls = artificial_runtime
    use_invented_helper(monkeypatch)
    monkeypatch.setattr(runtime.svc_type, "classes_", runtime.np.array([1, 0]))
    response = worker.run(packet(bundle, execution), lambda event: None)
    assert response["failure"] == "native_failure"
    assert response["state"]["stage"] == "classifier_load"
    assert response["state"]["predictions_started"] == 0 and not calls


def test_warning_capture_survives_dependency_routing(
    bundle, execution, artificial_runtime, monkeypatch
):
    runtime, _ = artificial_runtime
    use_invented_helper(monkeypatch)

    def load_runtime(state):
        warnings.showwarning = lambda *args, **kwargs: None
        return runtime

    def deserialize(*args, **kwargs):
        warnings.warn("Invented estimator version warning", RuntimeWarning)
        return runtime.svc_type()

    monkeypatch.setattr(worker, "_load_runtime", load_runtime)
    monkeypatch.setattr(worker, "_deserialize", deserialize)
    journal = []
    result = worker.run(
        packet(bundle, execution), lambda event: journal.append(deepcopy(event))
    )
    recorded = [
        {"category": "RuntimeWarning", "message": "Invented estimator version warning"}
    ]
    assert result["state"]["warnings"] == recorded
    assert any(
        event["state"]["stage"] == "classifier_load"
        and event["state"]["warnings"] == recorded
        for event in journal
    )


def test_wrong_runtime_refused_before_imports_or_deserialization(
    bundle, execution, monkeypatch
):
    p = packet(bundle, execution)
    monkeypatch.setattr(
        worker,
        "_SIZES",
        {
            name: Path(path).stat().st_size
            for name, path in p["bundle"]["paths"].items()
        },
    )
    digests = {name: sha256(path) for name, path in p["bundle"]["paths"].items()}
    monkeypatch.setattr(worker, "_DIGESTS", digests)
    p["bundle"]["resource_sha256"] = digests
    p["bundle"]["python_version"] = platform.python_version()
    monkeypatch.setattr(worker.importlib.metadata, "version", lambda name: "different")
    monkeypatch.setattr(
        worker, "_load_runtime", lambda state: pytest.fail("Runtime imported")
    )
    response = worker.run(p, lambda event: None)
    assert response["failure"] == "native_failure"
    assert response["state"]["stage"] == "identity"
    assert not response["state"]["loads_started"]


@pytest.mark.parametrize(
    "replacement",
    [{"token": "input-5"}, {"sequence": "AAA"}, {"predict_proba": [0, 2]}],
)
def test_controller_refuses_mapped_row_corruption(
    bundle, execution, monkeypatch, replacement
):
    def fake(records, *args):
        return {"rows": [{**records[0], "predict_proba": [0.1, 0.9], **replacement}]}

    monkeypatch.setattr(route, "_execute_worker", fake)
    run = assess(
        ["ACD"], method=cpp2vec_method(bundle=bundle), execution=execution
    ).runs[0]
    assert run.operation_failure == "worker_response_invalid"
    assert not run.rows


def test_common_saved_replay_keeps_raw_columns_and_refusals(
    bundle, execution, monkeypatch, tmp_path
):
    def fake(records, *args):
        return {
            "rows": [{**records[0], "predict_proba": [0.375, 0.625]}],
            "failures": {"input-1": "unknown_dipeptide:AD"},
        }

    monkeypatch.setattr(route, "_execute_worker", fake)
    result = assess(
        ["ACD", "AD"], method=cpp2vec_method(bundle=bundle), execution=execution
    )
    path = tmp_path / "saved.json"
    path.write_text(result.to_json())
    check = """
import importlib.abc
import sys
from pathlib import Path
class Guard(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name in {"numpy", "gensim", "scipy", "sklearn", "peptidemt._cpp2vec_worker", "peptidemt.cpp2vec"}:
            raise AssertionError(f"Unexpected optional import: {name}")
sys.meta_path.insert(0, Guard())
from peptidemt import AssessmentSet
text = Path(sys.argv[1]).read_text()
result = AssessmentSet.from_json(text)
assert result.to_json() == text
assert result.runs[0].rows[0].values["predict_proba"] == (0.375, 0.625)
assert result.runs[0].failures == {"input-1":"unknown_dipeptide:AD"}
assert result.values[0].value == 0.625
"""
    subprocess.run(
        [sys.executable, "-IB", "-c", check, str(path)], check=True, timeout=10
    )
    assert AssessmentSet.from_json(path.read_text()).to_json() == result.to_json()


def test_interruption_retains_last_spent_checkpoint(bundle, execution, monkeypatch):
    def stop(command, directory, limits, **streams):
        assert "-I" in command and "-B" in command
        fields = {"loads_started": ["word2vec", "svc"], "predictions_started": 1}
        streams["stdout"].write(
            (json.dumps({"state": fields, "failures": {}}) + "\n").encode()
        )
        streams["stdout"].write(b'{"state":')
        streams["stderr"].write(b"interrupted after dispatch\n")
        return {"started": True, "returncode": -9, "failure": "timeout"}

    monkeypatch.setattr(route, "supervise", stop)
    run = assess(
        ["ACD"], method=cpp2vec_method(bundle=bundle), execution=execution
    ).runs[0]
    assert run.operation_failure == "timeout"
    assert run.details["state"]["predictions_started"] == 1
    assert run.details["ledger_complete"] is False
    assert "after dispatch" in run.details["diagnostics"]["stderr"]["text"]
    assert run.details["retries"] == 0


@pytest.mark.skipif(sys.platform != "linux", reason="Linux worker layout")
def test_actual_installed_layout_rejects_text_sentinels(bundle, execution, tmp_path):
    prefix = tmp_path / "installed-worker"
    venv.EnvBuilder(with_pip=False, system_site_packages=True).create(prefix)
    site = (
        prefix
        / f"lib/python{sys.version_info.major}.{sys.version_info.minor}/site-packages"
    )
    shutil.copytree(
        Path(peptidemt.__file__).parent,
        site / "peptidemt",
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    installed = replace(execution, worker_python=str(prefix / "bin/python"))
    run = assess(
        ["ACD"], method=cpp2vec_method(bundle=bundle), execution=installed
    ).runs[0]
    assert run.operation_failure == "native_failure"
    assert run.details["supervision"]["started"] is True
    assert run.details["state"]["stage"] == "identity"
    assert run.details["state"]["loads_started"] == ()
    assert run.details["state"]["predictions_started"] == 0
    assert (
        "Pinned CPP2Vec bytes differ: embedding_helper"
        in run.details["diagnostics"]["stderr"]["text"]
    )


def test_unpickler_rejects_unreviewed_globals():
    reader = worker._ReviewedUnpickler(io.BytesIO(), worker._GLOBALS["svc"])
    with pytest.raises(pickle.UnpicklingError, match="Unreviewed"):
        reader.find_class("builtins", "open")
    with pytest.raises(pickle.UnpicklingError, match="Persistent"):
        reader.persistent_load("invented")


@pytest.mark.skipif(
    sys.platform != "linux" or platform.machine() != "x86_64",
    reason="Historical CPP2Vec isolation uses Linux x86-64",
)
def test_worker_isolation_refuses_unreviewed_reads_writes_and_sockets(tmp_path):
    allowed = tmp_path / "permitted-test.txt"
    denied = tmp_path / "outside-test.txt"
    for path in (allowed, denied):
        path.write_bytes(b"Invented file")
    check = """
import ctypes
import socket
import sys
from pathlib import Path
from peptidemt._cpp2vec_isolation import restrict_worker
libc = ctypes.CDLL(None, use_errno=True)
if libc.syscall(444, ctypes.c_void_p(), ctypes.c_size_t(0), 1) < 3:
    raise SystemExit(77)
allowed, denied = map(Path, sys.argv[1:])
restrict_worker((Path("/usr/lib"),), (allowed,))
assert allowed.read_bytes() == b"Invented file"
for action in (denied.read_bytes, lambda: allowed.write_bytes(b"Rejected"), socket.socket):
    try:
        action()
    except PermissionError:
        continue
    raise AssertionError("Worker isolation did not restrict the operation")
"""
    checked = subprocess.run(
        [sys.executable, "-IB", "-c", check, str(allowed), str(denied)],
        capture_output=True,
        text=True,
        timeout=10,
    )
    if checked.returncode == 77:
        pytest.skip("Landlock ABI 3 unavailable")
    assert checked.returncode == 0, checked.stderr
    assert allowed.read_bytes() == b"Invented file"
