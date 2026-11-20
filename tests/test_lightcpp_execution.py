"""Artificial worker/source/CSV controls, never deserializing learned weights."""

import json
import sys
from dataclasses import asdict, replace
from pathlib import Path

import pytest

from peptidemt import (
    AssessmentLimits,
    LightCPPBundle,
    PythonAssessmentExecution,
    assess,
    lightcpp_method,
)
from peptidemt import _lightcpp_worker as worker
from peptidemt import lightcpp as route
from peptidemt._data import decode
from peptidemt._hydramp_process import sha256, source_manifest


@pytest.fixture
def resource(tmp_path):
    root = tmp_path / "native"
    names = (
        "src/optimization.py",
        "scripts/lightcppgen_optimizer.py",
        "data/PAAC.txt",
        "data/Grantham.txt",
    )
    for name in names:
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("# invented source, not executed\n")
    model = tmp_path / "not-weights.txt"
    model.write_text("invented bytes, NEVER deserialized")
    return LightCPPBundle(
        str(root),
        {name: sha256(root / name) for name in names},
        str(model),
        sha256(model),
        {
            name: "invented"
            for name in (
                "lightgbm",
                "numpy",
                "pandas",
                "scipy",
                "scikit-learn",
                "biopython",
                "peptides",
            )
        },
        "invented-source",
        "invented-python",
        "artificial fixture only",
    )


@pytest.fixture
def execution():
    return PythonAssessmentExecution(
        sys.executable,
        AssessmentLimits(
            max_records=3,
            wall_seconds=10,
            address_space_bytes=8 * 1024**3,
            rss_stop_bytes=512 * 1024**2,
            max_output_bytes=1024**2,
            cpu_ids=(0,),
            max_model_evaluations=3,
        ),
    )


def test_resource_is_data_only_relocatable_and_detached(resource, monkeypatch):
    monkeypatch.setattr(
        worker, "_load_context", lambda *a: pytest.fail("Unexpected model load")
    )
    method = lightcpp_method(resource)
    relocated = lightcpp_method(
        replace(resource, source_root="/elsewhere", model_path="/different")
    )
    assert method.fingerprint == relocated.fingerprint
    assert method.configuration["num_iteration"] == 547
    assert method.describe()["capabilities"]["anomaly_available"] is False
    with pytest.raises(ValueError):
        replace(resource, source_sha256={"../outside": "a" * 64})
    with pytest.raises(ValueError):
        replace(resource, model_sha256="bad")


@pytest.mark.parametrize(
    "change", [{"cpu_seconds": 0}, {"max_model_evaluations": True}, {"cpu_ids": (0, 0)}]
)
def test_limits_validate_before_execution(execution, change):
    with pytest.raises(ValueError):
        replace(execution.limits, **change)


def test_limit_refusal_and_incompatible_inputs_never_start_worker(
    resource, execution, monkeypatch
):
    monkeypatch.setattr(
        route, "_execute_worker", lambda *a: pytest.fail("Unexpected worker")
    )
    method = lightcpp_method(resource)
    data = assess(
        ["MACDEFG", "ACDEFG"],
        method=method,
        execution=replace(
            execution, limits=replace(execution.limits, max_model_evaluations=1)
        ),
    )
    assert data.runs[0].operation_failure == "input_or_evaluation_limit"
    assert data.runs[0].details["state"]["predictions_started"] == 0
    empty = assess(["acdefg", "AC"], method=method, execution=execution)
    assert empty.runs[0].requested_tokens == () and len(empty.runs[0].failures) == 2


def test_controller_receives_exact_csv_and_preserves_duplicate_occurrences(
    resource, execution, monkeypatch
):
    def fake(request, selected, bundle):
        assert request.requested_tokens == ("input-0", "input-1")
        return {
            "csv_text": "id,sequence,length,penetration_score,anomaly_score\r\ninput-1,MACDEFG,7,0.2,\r\ninput-0,MACDEFG,7,0.3,\r\n",
            "state": {
                "loads_started": 0,
                "predictions_started": 0,
                "predictions_completed": 0,
            },
        }

    monkeypatch.setattr(route, "_execute_worker", fake)
    result = assess(
        ["MACDEFG", "MACDEFG"], method=lightcpp_method(resource), execution=execution
    )
    assert [r.token for r in result.runs[0].rows] == ["input-1", "input-0"]
    assert [v.value for v in result.values if v.output_key == "cpp_score"] == [0.2, 0.3]
    assert result.runs[0].details["context_used"] == ()
    assert "\r\n" in result.runs[0].details["lightcpp_csv"]["csv_text"]


def packet(resource, execution):
    return {
        "schema": "peptidemt.lightcpp_request@1",
        "bundle": {
            **resource.describe(),
            "source_root": resource.source_root,
            "model_path": resource.model_path,
        },
        "consumer_source_sha256": source_manifest(Path(worker.__file__).parent),
        "records": ({"id": "input-0", "token": "input-0", "sequence": "ACDEFG"},),
        "limits": asdict(execution.limits),
    }


def test_changed_model_bytes_fail_before_import_or_deserialization(
    resource, execution, tmp_path, monkeypatch, capsys
):
    monkeypatch.setattr(
        worker, "_load_context", lambda *a: pytest.fail("Unexpected import/load")
    )
    p = packet(resource, execution)
    Path(resource.model_path).write_text("changed invented bytes")
    response = worker.run(p, tmp_path)
    assert response["failure"] == "native_failure"
    assert response["state"]["loads_started"] == 0
    assert response["state"]["predictions_started"] == 0
    assert "ValueError: Pinned model bytes differ" in capsys.readouterr().err
    assert (
        decode(json.loads((tmp_path / "response.json").read_text()))["failure"]
        == "native_failure"
    )


def test_worker_preserves_partial_output_and_started_failure(
    resource, execution, tmp_path, monkeypatch
):
    import csv
    from types import SimpleNamespace

    monkeypatch.setattr(worker, "_validate", lambda packet: {"artificial": True})

    def fake_load(config, state, save):
        def predict(ctx, seq):
            state["predictions_started"] += 1
            save()
            if state["predictions_started"] == 2:
                raise RuntimeError("invented second-call failure")
            state["predictions_completed"] += 1
            return 0.2, None

        def write(path, rows, names):
            with path.open("w", newline="") as handle:
                w = csv.DictWriter(handle, fieldnames=names)
                w.writeheader()
                w.writerows(rows)

        return SimpleNamespace(predict_sequence=predict, write_rows=write), {}

    monkeypatch.setattr(worker, "_load_context", fake_load)
    p = packet(resource, execution)
    p["records"] = p["records"] + (
        {"id": "input-1", "token": "input-1", "sequence": "MACDEFG"},
    )
    response = worker.run(p, tmp_path)
    assert response["state"]["predictions_started"] == 2
    assert response["state"]["predictions_completed"] == 1
    assert "input-0,ACDEFG,6,0.2," in response["csv_text"]
    assert "input-1" not in response["csv_text"]


def test_supervisor_retains_last_call_ledger_even_without_worker_response(
    resource, execution, tmp_path, monkeypatch
):
    import peptidemt
    from peptidemt import (
        AssessmentExecution,
        AssessmentMethod,
        AssessmentProfile,
        OutputDefinition,
    )
    from peptidemt._data import encode, freeze

    observed = []

    def stop(command, directory, limits, **options):
        observed.append(command)
        state = {
            "predictions_started": 1,
            "predictions_completed": 0,
            "loads_started": 1,
        }
        (directory / "state.json").write_text(json.dumps(encode(freeze(state))))
        return {"started": True, "failure": "timeout"}

    class Capture:
        def execute(self, request, e):
            response = route._execute_worker(request, execution, resource)
            assert response["state"]["predictions_started"] == 1
            assert response["failure"] == "timeout"
            raise RuntimeError("artificial capture end")

    monkeypatch.setattr(route, "supervise", stop)
    m = AssessmentMethod(
        "invented",
        "invented",
        AssessmentProfile("fixture", (OutputDefinition("a", "a", "fixture"),)),
        Capture(),
    )
    events = []
    monkeypatch.setattr(peptidemt._diagnostics.bundle, "warn", events.append)
    assess(["ACDEFG"], method=m, execution=AssessmentExecution("fixture"))
    assert len(events) == 1
    assert isinstance(events[0], peptidemt._diagnostics.AssessmentFailureWarning)
    assert "-I" in observed[0] and "peptidemt._lightcpp_worker" in observed[0]


def test_public_installed_worker_fails_preflight_without_loading_assets(
    resource, execution, tmp_path
):
    import shutil
    import venv

    import peptidemt

    prefix = tmp_path / "model-free-installed-worker"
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
    selected = replace(execution, worker_python=str(prefix / "bin/python"))
    data = assess(["ACDEFG"], method=lightcpp_method(resource), execution=selected)
    run = data.runs[0]
    assert run.operation_failure == "native_failure"
    assert run.details["supervision"]["started"] is True
    assert run.details["state"]["loads_started"] == 0
    assert run.details["state"]["predictions_started"] == 0
    assert not run.rows and run.details["failure_type"] == "ValueError"
    assert (
        "ValueError: Pinned Python version differs"
        in run.details["diagnostics"]["stderr"]["text"]
    )


def test_completed_prefix_survives_a_later_native_failure(
    resource, execution, monkeypatch
):
    from peptidemt import _attribution

    observed = []
    monkeypatch.setattr(
        _attribution,
        "_capture",
        lambda *a: observed.append(a) or {"status": "invented-capture"},
    )
    monkeypatch.setattr(
        route,
        "_execute_worker",
        lambda *a: {
            "failure": "native_failure",
            "cause_type": "InventedFailure",
            "csv_text": "id,sequence,length,penetration_score,anomaly_score\ninput-0,ACDEFG,6,0.2,\n",
            "state": {
                "stage": "predict",
                "loads_started": 0,
                "predictions_started": 2,
                "predictions_completed": 1,
            },
        },
    )
    result = assess(
        ["ACDEFG", "MACDEFG"], method=lightcpp_method(resource), execution=execution
    )
    run = result.runs[0]
    assert run.operation_failure is None
    assert run.failures["input-1"] == "native_prediction_failure"
    assert result.values[0].passes_checks and result.values[0].value == 0.2
    assert run.details["native_operation_failure"] == "native_failure"
    assert len(observed) == 1


def test_native_optional_guards_use_the_single_library_sdk_contract(monkeypatch):
    import depdigest

    calls = []

    class StoppedBeforeNative(RuntimeError):
        pass

    def decorate(library):
        calls.append(library)

        def wrapper(target):
            def stopped():
                raise StoppedBeforeNative()

            return stopped

        return wrapper

    monkeypatch.setattr(depdigest, "dep_digest", decorate)
    with pytest.raises(StoppedBeforeNative):
        worker._load_context({}, {}, lambda: None)
    assert set(calls) == {
        "lightgbm",
        "numpy",
        "pandas",
        "scipy",
        "sklearn",
        "Bio",
        "peptides",
    }


@pytest.fixture
def invented_child(resource, execution, tmp_path, monkeypatch):
    """Exercise real launch flags/FD capture with an explicit model-free stand-in."""
    import peptidemt

    native = Path(resource.source_root) / "src/optimization.py"
    native.write_text("VALUE = 42\n")
    before = {
        str(p.relative_to(native.parent.parent)): p.read_bytes()
        for p in native.parent.parent.rglob("*")
        if p.is_file()
    }
    script = tmp_path / "invented_child.py"
    script.write_text(
        "import sys\nsys.path.insert(0, "
        + repr(str(Path(peptidemt.__file__).resolve().parent.parent))
        + ")\n"
        + """import importlib.abc, importlib.util, json, os, warnings
from pathlib import Path
from peptidemt._data import decode, encode, freeze
from peptidemt._hydramp_process import configure_child
packet_path = Path(sys.argv[-1])
packet = decode(json.loads(packet_path.read_text()))
configure_child(packet['limits'], packet['parent_pid'])
class NoEngines(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname.split('.')[0] in {'numpy','pandas','scipy','sklearn','Bio','peptides','lightgbm','torch','tensorflow'}:
            raise AssertionError('Model-free stand-in imported an engine')
sys.meta_path.insert(0, NoEngines())
source = Path(packet['bundle']['source_root']) / 'src/optimization.py'
spec = importlib.util.spec_from_file_location('invented_native', source)
native = importlib.util.module_from_spec(spec)
spec.loader.exec_module(native)
assert native.VALUE == 42
os.write(1, b'invented stdout\\xff\\n')
os.write(2, b'invented stderr\\xfe\\n')
warnings.warn('invented native warning', UserWarning)
state = {'stage':'invented', 'loads_started':0, 'predictions_started':0,
         'predictions_completed':0, 'dont_write_bytecode':sys.dont_write_bytecode}
for name, value in [('state.json',state),('response.json',{'state':state, 'failure':'fixture_only'})]:
    (packet_path.parent/name).write_text(json.dumps(encode(freeze(value))))
"""
    )
    actual = route.supervise

    def stand_in(command, directory, limits, **options):
        module_flag = command.index("-m")
        selected = [*command[:module_flag], str(script), command[-1]]
        return actual(selected, directory, limits, **options)

    monkeypatch.setattr(route, "supervise", stand_in)
    monkeypatch.setattr(peptidemt._diagnostics.bundle, "warn", lambda event: None)
    data = assess(["ACDEFG"], method=lightcpp_method(resource), execution=execution)
    return data, native.parent.parent, before


def test_isolated_child_import_does_not_write_beside_native_source(invented_child):
    result, root, before = invented_child
    assert result.runs[0].details["state"]["loads_started"] == 0
    assert result.runs[0].details["state"]["dont_write_bytecode"] is True
    after = {
        str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*") if p.is_file()
    }
    assert after == before
    assert not list(root.rglob("__pycache__"))


def test_actual_child_binary_streams_and_warning_survive_saved_result(invented_child):
    import base64

    from peptidemt import AssessmentSet

    result, _, _ = invented_child
    diagnostics = result.runs[0].details["diagnostics"]
    assert diagnostics["process_started"] is True
    assert diagnostics["process_returncode"] == 0
    assert base64.b64decode(diagnostics["stdout"]["base64"]) == b"invented stdout\xff\n"
    stderr = base64.b64decode(diagnostics["stderr"]["base64"])
    assert (
        b"invented stderr\xfe\n" in stderr
        and b"UserWarning: invented native warning" in stderr
    )
    assert diagnostics["stdout"]["truncated"] is False
    assert "\ufffd" in diagnostics["stdout"]["text"]
    assert AssessmentSet.from_json(result.to_json()).to_json() == result.to_json()
    assert result.runs[0].details["state"]["predictions_started"] == 0


def test_failed_worker_logs_are_bounded_without_losing_spent_state(
    resource, execution, monkeypatch
):
    import base64

    import peptidemt
    from peptidemt._data import encode, freeze

    payload = b"\xff" * (70 * 1024)

    def failed(command, directory, limits, **options):
        options["stdout"].write(payload)
        options["stderr"].write(b"\xfe\x00\n")
        (directory / "state.json").write_text(
            json.dumps(
                encode(
                    freeze(
                        {
                            "loads_started": 0,
                            "predictions_started": 0,
                            "predictions_completed": 0,
                        }
                    )
                )
            )
        )
        return {"started": True, "returncode": -9, "failure": "timeout"}

    monkeypatch.setattr(route, "supervise", failed)
    monkeypatch.setattr(peptidemt._diagnostics.bundle, "warn", lambda event: None)
    result = assess(["ACDEFG"], method=lightcpp_method(resource), execution=execution)
    run = result.runs[0]
    diagnostics = run.details["diagnostics"]
    stdout = diagnostics["stdout"]
    assert (
        run.operation_failure == "timeout" and run.details["ledger_complete"] is False
    )
    assert run.details["state"]["predictions_started"] == 0
    assert (
        stdout["total_bytes"] == len(payload) and stdout["retained_bytes"] == 64 * 1024
    )
    assert (
        stdout["truncated"] is True
        and base64.b64decode(stdout["base64"]) == payload[: 64 * 1024]
    )
    assert base64.b64decode(diagnostics["stderr"]["base64"]) == b"\xfe\x00\n"
    assert diagnostics["stderr"]["truncated"] is False
