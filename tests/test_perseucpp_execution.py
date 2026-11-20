"""Artificial worker/controller controls; no learned model assets or evaluations."""

import json
import sys
from dataclasses import asdict, replace
from pathlib import Path
from types import SimpleNamespace

import pytest

from peptidemt import (
    AssessmentLimits,
    PerseuCPPBundle,
    PythonAssessmentExecution,
    SequenceRecord,
    assess,
    perseucpp_method,
)
from peptidemt import _perseucpp_worker as worker
from peptidemt import perseucpp as route
from peptidemt._data import decode
from peptidemt._hydramp_process import sha256, source_manifest


@pytest.fixture
def resource(tmp_path):
    root = tmp_path / "source"
    root.mkdir()
    for name in ("PERSEUcpp.py", "utils.py"):
        (root / name).write_text("# invented source, never imported\n")
    cpp, eff = tmp_path / "cpp-not-weights.txt", tmp_path / "eff-not-weights.txt"
    cpp.write_text("invented artifact, never deserialized")
    eff.write_text("invented artifact, never deserialized")
    return PerseuCPPBundle(
        str(root),
        {name: sha256(root / name) for name in ("PERSEUcpp.py", "utils.py")},
        str(cpp),
        sha256(cpp),
        str(eff),
        sha256(eff),
        "1" * 64,
        "2" * 64,
        {
            name: "invented"
            for name in (
                "numpy",
                "pandas",
                "scipy",
                "scikit-learn",
                "biopython",
                "joblib",
                "threadpoolctl",
            )
        },
        "invented-source",
        "invented-python",
        "Controlled fixture only, no scientific resource",
    )


@pytest.fixture
def execution():
    return PythonAssessmentExecution(
        sys.executable,
        AssessmentLimits(
            max_records=6,
            wall_seconds=20,
            address_space_bytes=8 * 1024**3,
            rss_stop_bytes=512 * 1024**2,
            max_output_bytes=16 * 1024**2,
            cpu_ids=(0,),
            max_model_evaluations=6,
        ),
    )


def packet(resource, execution, records=None):
    return {
        "schema": "peptidemt.perseucpp_request@1",
        "bundle": {
            **resource.describe(),
            "source_root": resource.source_root,
            "cpp_model_path": resource.cpp_model_path,
            "efficiency_model_path": resource.efficiency_model_path,
        },
        "consumer_source_sha256": source_manifest(Path(worker.__file__).parent),
        "limits": asdict(execution.limits),
        "records": tuple(
            records
            or (
                {"token": "input-0", "sequence": "RRR"},
                {"token": "input-1", "sequence": "AAA"},
                {"token": "input-2", "sequence": "RRR"},
            )
        ),
    }


def test_bundle_configuration_detached_relocatable_and_construction_never_executes(
    resource, monkeypatch
):
    monkeypatch.setattr(
        route, "_execute_worker", lambda *a: pytest.fail("Unexpected execution")
    )
    method = perseucpp_method(bundle=resource)
    relocated = perseucpp_method(
        bundle=replace(
            resource,
            source_root="/elsewhere",
            cpp_model_path="/cpp",
            efficiency_model_path="/eff",
        )
    )
    assert method.fingerprint == relocated.fingerprint
    assert method.configuration["cpp_feature_sha256"] == "1" * 64
    assert method.adapter_id == "peptidemt.perseucpp@1"
    assert "one unique sequence" in method.capabilities["evaluation_unit"].lower()
    assert (
        method.fingerprint
        != perseucpp_method(
            bundle=replace(resource, cpp_model_sha256="3" * 64)
        ).fingerprint
    )


@pytest.mark.parametrize(
    "change",
    [
        {"source_root": "relative"},
        {"cpp_model_sha256": "bad"},
        {"efficiency_feature_sha256": "bad"},
        {"source_sha256": {"../outside": "a" * 64}},
        {"expected_versions": {"numpy": "invented"}},
    ],
)
def test_bad_bundle_identities_refused_without_io(resource, change):
    with pytest.raises((ValueError, TypeError)):
        replace(resource, **change)


def test_bundle_and_explicit_adapter_routes_not_silently_combined(resource):
    with pytest.raises(ValueError):
        perseucpp_method(object(), bundle=resource)
    with pytest.raises(ValueError):
        perseucpp_method(bundle=resource, configuration={"override": "forbidden"})
    with pytest.raises(TypeError):
        perseucpp_method(bundle=object())


def test_request_and_platform_limits_refuse_before_worker(
    resource, execution, monkeypatch
):
    monkeypatch.setattr(
        route, "_execute_worker", lambda *a: pytest.fail("Unexpected worker")
    )
    m = perseucpp_method(bundle=resource)
    limited = replace(
        execution, limits=replace(execution.limits, max_model_evaluations=1)
    )
    data = assess(["RRR", "AAA"], method=m, execution=limited)
    assert data.runs[0].operation_failure == "input_or_evaluation_limit"
    empty = assess(
        ["r", SequenceRecord("RRR", chemistry={"cap": "amide"})],
        method=m,
        execution=execution,
    )
    assert empty.runs[0].requested_tokens == () and len(empty.runs[0].failures) == 2
    monkeypatch.setattr(route.sys, "platform", "unsupported")
    assert (
        assess(["RRR"], method=m, execution=execution).runs[0].operation_failure
        == "unsupported_host"
    )


def test_duplicate_views_share_native_row_and_counts_not_added(
    resource, execution, monkeypatch
):
    def fake(request, selected, bundle):
        assert request.requested_tokens == ("input-0", "input-1", "input-2")
        return {
            "csv_text": route.HEADER + "AAA,0.2,0,,-\nRRR,0.8,1,0.5,High\n",
            "row_tokens": (
                {"record_index": 0, "tokens": ("input-1",)},
                {"record_index": 1, "tokens": ("input-0", "input-2")},
            ),
            "state": {
                "cpp_batches_completed": 1,
                "cpp_rows_completed": 2,
                "eff_rows_completed": 1,
                "positive_sequences": ["RRR"],
            },
            "operation_outcome": "complete",
        }

    monkeypatch.setattr(route, "_execute_worker", fake)
    monkeypatch.setattr(
        route, "_attribution", lambda *a: {"status": "fixture-not-science"}
    )
    data = assess(
        ["RRR", "AAA", "RRR"],
        method=perseucpp_method(bundle=resource),
        execution=execution,
    )
    assert len(data.runs[0].rows) == 3 and data.findings == ()
    assert data.runs[0].details["state"]["cpp_rows_completed"] == 2
    assert [r.token for r in data.runs[0].rows] == ["input-1", "input-0", "input-2"]
    assert data.runs[0].details["attribution"]["status"] == "fixture-not-science"
    assert all(v.passes_checks or v.status == "condition_not_met" for v in data.values)


@pytest.mark.parametrize("eff_complete", [False, True])
def test_completed_fields_survive_worker_termination_checkpoint(
    resource, execution, monkeypatch, eff_complete
):
    seen = {}

    def killed(command, directory, limits, **streams):
        assert command[1:4] == ["-I", "-B", "-m"]
        assert command[4] == "peptidemt._perseucpp_worker"
        p = decode(json.loads(Path(command[-1]).read_text()))
        alias = Path(p["short_temporary_alias"])
        assert len(str(alias)) < 40 and alias.resolve() == (directory / "tmp").resolve()
        seen["alias"] = alias
        stage = "eff" if eff_complete else "cpp"
        text = (
            route.HEADER
            + ("RRR,0.8,1,0.7,High\n" if eff_complete else "RRR,0.8,1,,-\n")
            + "AAA,0.2,0,,-\n"
        )
        checkpoint = directory / ("completed-" + stage + ".csv")
        checkpoint.write_text(text)
        state = {
            "cpp_batches_completed": 1,
            "cpp_rows_completed": 2,
            "eff_batches_completed": int(eff_complete),
            "eff_rows_completed": int(eff_complete),
            "positive_sequences": ["RRR"],
            "native_order": ["RRR", "AAA"],
            stage + "_csv_sha256": sha256(checkpoint),
        }
        worker._save(directory / "state.json", state)
        return {"started": True, "returncode": -9, "failure": "timeout"}

    monkeypatch.setattr(route, "supervise", killed)
    monkeypatch.setattr(route, "_attribution", lambda *a: None)
    data = assess(
        ["RRR", "AAA"], method=perseucpp_method(bundle=resource), execution=execution
    )
    assert not seen["alias"].exists()
    assert data.runs[0].operation_failure is None
    assert data.runs[0].details["native_operation_failure"] == "timeout"
    assert not data.runs[0].details["ledger_complete"]
    positive = {v.output_key: v for v in data.values if v.token == "input-0"}
    assert positive["cpp_score"].passes_checks
    assert positive["uptake_score"].passes_checks == eff_complete
    assert positive["uptake_score"].status == (None if eff_complete else "failed")


def test_changed_model_bytes_fail_before_optional_import_or_load(
    resource, execution, tmp_path, monkeypatch
):
    monkeypatch.setattr(
        worker, "_load_context", lambda *a: pytest.fail("Unexpected model load")
    )
    p = packet(resource, execution)
    Path(resource.cpp_model_path).write_text("changed invented bytes")
    response = worker.run(p, tmp_path)
    assert response["failure"] == "native_failure"
    assert (
        response["state"]["loads_started"] == 0
        and response["state"]["cpp_rows_started"] == 0
    )


def test_consumer_source_identity_refused_before_assets(
    resource, execution, tmp_path, monkeypatch
):
    monkeypatch.setattr(
        worker, "_load_context", lambda *a: pytest.fail("Unexpected import")
    )
    p = packet(resource, execution)
    p["consumer_source_sha256"] = {}
    response = worker.run(p, tmp_path)
    assert (
        response["state"]["stage"] == "identity"
        and response["cause_type"] == "ValueError"
    )


def test_stage_budget_counts_started_rows_and_rejects_before_next_call():
    state = {
        "cpp_rows_started": 4,
        "eff_rows_started": 0,
        "eff_batches_started": 0,
        "maximum_evaluations": 5,
    }
    with pytest.raises(ValueError):
        worker._start_prediction(
            state, "eff", 2, lambda: pytest.fail("Unexpected checkpoint")
        )
    assert state["eff_rows_started"] == 0
    worker._start_prediction(state, "eff", 1, lambda: None)
    assert state["eff_rows_started"] == state["eff_batches_started"] == 1
    with pytest.raises(ValueError):
        worker._start_prediction(state, "eff", 1, lambda: None)


@pytest.mark.parametrize(
    "branch",
    [
        "success",
        "empty",
        "cpp_failure",
        "eff_failure",
        "postprocess_failure",
        "other_unbound",
    ],
)
def test_worker_control_flow_partial_and_empty_without_real_models(
    resource, execution, tmp_path, monkeypatch, branch
):
    case = tmp_path / "case"
    case.mkdir()
    p = packet(resource, execution)
    monkeypatch.setattr(worker, "_validate", lambda p: {"artificial": True})

    def fake_context(config, state, save, directory):
        import warnings

        # A dependency replaces the handler installed by the worker.
        warnings.showwarning = lambda *a, **k: None
        context = {
            "sequences": ["AAA", "RRR"],
            "cpp_probabilities": [],
            "eff_sequences": [],
            "eff_probabilities": [],
        }

        def process(path):
            for _ in range(2):
                warnings.warn("Invented repeated native warning", RuntimeWarning)
            state.update(
                stage="cpp",
                features_started=1,
                features_completed=2,
                native_order=["AAA", "RRR"],
            )
            worker._start_prediction(state, "cpp", 2, save)
            if branch == "cpp_failure":
                raise RuntimeError("Invented CPP failure")
            context["cpp_probabilities"] = [0.2, 0.3 if branch == "empty" else 0.8]
            state.update(
                cpp_batches_returned=1,
                cpp_batches_completed=1,
                cpp_rows_completed=2,
                efficiency_subset_evaluated=True,
            )
            state["positive_sequences"] = [] if branch == "empty" else ["RRR"]
            if branch == "empty":
                raise UnboundLocalError("cannot access local variable 'df_result'")
            if branch == "other_unbound":
                raise UnboundLocalError("unrelated variable")
            state["stage"] = "eff"
            worker._start_prediction(state, "eff", 1, save)
            if branch == "eff_failure":
                raise RuntimeError("Invented efficiency failure")
            context.update(eff_sequences=["RRR"], eff_probabilities=[0.5])
            state.update(
                eff_batches_returned=1, eff_batches_completed=1, eff_rows_completed=1
            )
            if branch == "postprocess_failure":
                raise RuntimeError("Invented CSV postprocessing failure")
            (case / "Results.csv").write_text(worker._completed_cpp_csv(context))

        context["native"] = SimpleNamespace(process_cpps=process)
        return context

    monkeypatch.setattr(worker, "_load_context", fake_context)
    response = worker.run(p, case)
    assert response["state"]["loads_started"] == 0  # These are explicit doubles.
    assert response["state"]["warning_capture_reinstalled_after_dependencies"]
    assert len(response["state"]["warnings"]) == 1
    assert response["state"]["warnings"][0]["count"] == 2
    if branch == "cpp_failure":
        assert response["operation_outcome"] == "failed" and "csv_text" not in response
    else:
        assert response["csv_text"].startswith(route.HEADER)
        assert response["row_tokens"][1]["tokens"] == ("input-0", "input-2")
        assert response["state"]["cpp_rows_completed"] == 2
    if branch == "empty":
        assert response["operation_outcome"] == "complete" and not response.get(
            "failure"
        )
        assert response["state"]["eff_rows_started"] == 0
        assert response["generated_from_completed_CPP"]
        assert (
            response["state"]["corrected_native_empty_branch"]["type"]
            == "UnboundLocalError"
        )
    if branch in ("eff_failure", "postprocess_failure", "other_unbound"):
        assert (
            response["operation_outcome"] == "partial"
            and response["failure"] == "native_failure"
        )


def test_unpickler_refuses_unreviewed_classes_and_persistent_references():
    import io
    import pickle

    reader = worker._ReviewedUnpickler(io.BytesIO(b""))
    with pytest.raises(pickle.UnpicklingError):
        reader.find_class("builtins", "eval")
    with pytest.raises(pickle.UnpicklingError):
        reader.persistent_load("unreceived")


def test_attribution_credits_only_completed_stages_and_is_absence_safe(
    resource, monkeypatch
):
    from peptidemt import _attribution as owner

    calls = []
    monkeypatch.setattr(
        owner, "_capture", lambda *args: calls.append(args) or {"status": "fixture"}
    )
    request = SimpleNamespace(snapshot_id="invented")
    assert route._attribution(request, resource, {}) is None and calls == []
    route._attribution(
        request, resource, {"features_completed": 2, "cpp_rows_completed": 2}
    )
    assert calls[0][0] == ["native_features", "native_cpp_prediction"]
    assert len(calls[0][1]) == 2 and "eff" not in repr(
        calls[0][1][0]["context"]["completed_operations"]
    )


def test_actual_attribution_provider_reuses_records_in_enclosing_fixture_workflow(
    resource,
):
    import ackredit

    request = SimpleNamespace(snapshot_id="D70-controlled-attribution-fixture")
    with ackredit.session("D70-controlled-fixture-not-model-execution"):
        with ackredit.capture("outer-fixture") as enclosing:
            first = route._attribution(
                request, resource, {"features_completed": 2, "cpp_rows_completed": 2}
            )
            second = route._attribution(
                request,
                resource,
                {
                    "features_completed": 2,
                    "cpp_rows_completed": 2,
                    "eff_rows_completed": 1,
                },
            )
        assert first["status"] == second["status"] == "captured"
        assert "native_eff_prediction" not in first["completed_operations"]
        assert "native_eff_prediction" in second["completed_operations"]
        for artifact in [
            first["ackredit"],
            second["ackredit"],
            enclosing.attribution.to_dict(),
        ]:
            restored = ackredit.Attribution.from_dict(artifact)
            assert "10.1093/bioadv/vbaf213" in str(restored.to_dict())
