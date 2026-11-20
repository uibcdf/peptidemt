"""Artificial F0 control/receiving tests; no pretrained object or native feature."""

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest

from peptidemt import AssessmentExecution, AssessmentSet, SequenceRecord, assess

SPEC = importlib.util.spec_from_file_location(
    "perseucpp_f0_test", Path(__file__).parents[1] / "perseucpp_f0.py"
)
tool = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = tool
SPEC.loader.exec_module(tool)


@pytest.fixture
def candidate(tmp_path):
    # Routine unit controls use only our artificial entry; no private source.
    path = tmp_path / "invented_candidate.py"
    path.write_text(tool._CANDIDATE)
    manifest = {
        "candidate_sha256": tool.digest(path),
        "compiled_scope": ("_f0_validate", "_f0_predict", "process_cpps"),
    }
    return path, manifest


@pytest.fixture
def published(tmp_path):
    name = os.environ.get("PEPTIDEMT_F0_ORIGINAL")
    if not name:
        if os.environ.get("PEPTIDEMT_F0_REQUIRED") == "1":
            pytest.fail("Designated F0 gate requires the exact received text source")
        pytest.skip("Exact private source text not supplied; no native-source claim")
    original = Path(name)
    path = tmp_path / "private_candidate.py"
    manifest = tool.prepare_candidate(original, path)
    return original, path, manifest


def frame(cpp=(0.2, 0.5, 0.8), eff=(0.4, 0.5, 0.2)):
    return pd.DataFrame({"seq": ("ACD", "MKT", "GGG"), "f0_cpp": cpp, "f0_eff": eff})


def execute(candidate, table=None, inputs=None, *, failure=None, cpp=None, eff=None):
    path, manifest = candidate
    table = frame() if table is None else table
    cpp = tool.F0Estimator("cpp") if cpp is None else cpp
    eff = tool.F0Estimator("eff", failure=failure) if eff is None else eff
    adapter = tool.FixtureAdapter(path, manifest, table, cpp, eff)
    inputs = list(table["seq"]) if inputs is None else inputs
    result = assess(
        inputs,
        method=tool.fixture_method(adapter),
        execution=AssessmentExecution("PerseuCPP-F0-artificial"),
        snapshot_id="F0-invented",
    )
    return result, adapter


def values(result):
    return {(v.token, v.output_key): v for v in result.values}


def test_duplicate_occurrences_headers_and_reordered_native_views(candidate):
    inputs = [
        SequenceRecord("GGG", header="first"),
        SequenceRecord("ACD", header="middle"),
        SequenceRecord("GGG", header="second"),
    ]
    result, adapter = execute(candidate, frame().iloc[[0, 2]], inputs)
    assert [i.proposal.header for i in result.inputs] == ["first", "middle", "second"]
    assert [r.token for r in result.runs[0].rows] == ["input-0", "input-1", "input-2"]
    assert result.runs[0].details["native_unique_view_order"] == ("ACD", "GGG")
    state = result.runs[0].details["state"]
    assert state["cpp_batches_started"] == 1 and state["cpp_rows_started"] == 2
    assert state["eff_batches_started"] == 1 and state["eff_rows_started"] == 1
    assert result.runs[0].details["requested_occurrences"] == 3
    assert (
        values(result)["input-0", "cpp_score"].value
        == values(result)["input-2", "cpp_score"].value
    )
    assert len(adapter.cpp.calls) == len(adapter.eff.calls) == 1
    assert result.runs[0].provenance.evidence_kind == "controlled-fixture"


def test_no_positive_CPP_is_evaluated_empty_not_low_uptake(candidate):
    result, adapter = execute(candidate, frame(cpp=(0.1, 0.2, 0.3)))
    run = result.runs[0]
    assert (
        run.operation_failure is None and run.details["operation_outcome"] == "complete"
    )
    assert len(run.rows) == 3 and run.details["state"]["efficiency_subset_evaluated"]
    assert len(adapter.cpp.calls) == 1 and not adapter.eff.calls
    assert all(
        v.passes_checks for v in result.values if v.output_key.startswith("cpp_")
    )
    assert all(
        not v.available and v.status == "condition_not_met"
        for v in result.values
        if v.output_key.startswith("uptake_")
    )
    assert all(
        r.values["Classification_eff"] == "-" and r.values["prob_eff"] == ""
        for r in run.rows
    )


def test_mixed_native_boundaries_and_stage_rows(candidate):
    result, adapter = execute(candidate)
    v = values(result)
    assert (
        v["input-1", "cpp_label"].value == 1
        and v["input-1", "uptake_label"].value == "High"
    )
    assert v["input-2", "uptake_label"].value == "Low"
    assert v["input-0", "uptake_label"].status == "condition_not_met"
    assert adapter.eff.calls[0]["rows"] == 2
    assert not any(v.issues for v in result.values if v.available)


def test_efficiency_failure_preserves_completed_CPP_without_retry(candidate):
    result, adapter = execute(candidate, failure="raise")
    run = result.runs[0]
    v = values(result)
    assert (
        run.operation_failure is None and run.details["operation_outcome"] == "partial"
    )
    assert run.details["native_operation_failure"] == "eff_failed"
    assert all(
        v.passes_checks for v in result.values if v.output_key.startswith("cpp_")
    )
    assert v["input-0", "uptake_score"].status == "condition_not_met"
    assert (
        v["input-1", "uptake_score"].status
        == v["input-2", "uptake_label"].status
        == "failed"
    )
    assert run.details["state"]["cpp_batches_completed"] == 1
    assert (
        run.details["state"]["eff_batches_started"] == 1
        and run.details["state"]["eff_batches_returned"] == 0
    )
    assert len(adapter.cpp.calls) == len(adapter.eff.calls) == 1


def test_nonfinite_return_is_spent_but_not_validated_completion(candidate):
    result, adapter = execute(candidate, failure="nonfinite")
    state = result.runs[0].details["state"]
    assert state["eff_batches_started"] == state["eff_batches_returned"] == 1
    assert state["eff_batches_completed"] == 0 and len(adapter.eff.calls) == 1
    assert all(
        v.passes_checks for v in result.values if v.output_key.startswith("cpp_")
    )


@pytest.mark.parametrize(
    "damage",
    (
        "missing-eff",
        "reversed-classes",
        "feature-identity",
        "duplicate-view",
        "missing-column",
        "wrong-first-column",
    ),
)
def test_coupled_identity_or_transport_refusal_precedes_any_double_call(
    candidate, damage
):
    path, manifest = candidate
    table = frame()
    cpp = tool.F0Estimator("cpp")
    eff = tool.F0Estimator("eff")
    if damage == "missing-eff":
        eff = None
    elif damage == "reversed-classes":
        eff.classes_ = (1, 0)
    elif damage == "feature-identity":
        eff.feature_names_in_ = ["f0_other"]
    elif damage == "duplicate-view":
        table = pd.concat([table, table.iloc[[0]]], ignore_index=True)
    elif damage == "missing-column":
        table = table.drop(columns=["f0_eff"])
    else:
        table = table[["f0_cpp", "seq", "f0_eff"]]
    observed = tool.load_candidate(path, manifest)(
        table, cpp, eff, identity=tool.IDENTITY
    )
    assert observed["state"]["failure"] == "identity_failed" and observed["table"].empty
    assert not cpp.calls and (eff is None or not eff.calls)


def test_all_incompatible_records_preserve_inputs_and_never_dispatch(candidate):
    path, manifest = candidate
    cpp = tool.F0Estimator("cpp")
    eff = tool.F0Estimator("eff")
    adapter = tool.FixtureAdapter(path, manifest, frame(), cpp, eff)
    originals = [
        SequenceRecord("acd"),
        SequenceRecord("A"),
        SequenceRecord("ACD", chemistry={"terminus": "invented"}),
    ]
    result = assess(
        originals,
        method=tool.fixture_method(adapter),
        execution=AssessmentExecution("PerseuCPP-F0-artificial"),
    )
    assert len(result.inputs) == 3 and len(result.runs[0].failures) == 3
    assert result.runs[0].requested_tokens == () and adapter.last is None
    assert not cpp.calls and not eff.calls
    assert result.inputs[2].proposal.chemistry["terminus"] == "invented"


def test_wrong_unique_table_or_expanded_pool_never_calls_double(candidate):
    result, adapter = execute(candidate, inputs=["ACD"] * 9)
    assert (
        result.runs[0].operation_failure == "adapter_failure" and not adapter.cpp.calls
    )
    result, adapter = execute(candidate, inputs=["ACD"])
    assert (
        result.runs[0].operation_failure == "adapter_failure" and not adapter.cpp.calls
    )


def test_changed_candidate_or_extra_compile_scope_refused(candidate):
    path, manifest = candidate
    with pytest.raises(ValueError, match="scope"):
        tool.load_candidate(
            path,
            {**manifest, "compiled_scope": ("process_cpps", "calc_properties_test")},
        )
    path.write_text(path.read_text() + "\n# changed fixture\n")
    with pytest.raises(ValueError, match="changed"):
        tool.load_candidate(path, manifest)


def test_published_candidate_preserves_every_feature_and_training_function(published):
    original, path, manifest = published
    assert manifest["original_sha256"] == tool.ORIGINAL_SHA256
    before = tool._functions(original.read_bytes().decode())
    after = tool._functions(path.read_bytes().decode())
    assert all(before[n] == after[n] for n in tool.FEATURE_FUNCTIONS)
    assert manifest["real_models_supported"] is False


def test_original_zero_positive_failure_and_candidate_correction_use_only_doubles(
    published, tmp_path, monkeypatch
):
    original, path, manifest = published
    monkeypatch.chdir(tmp_path)
    table = frame(cpp=(0.1, 0.2, 0.3))
    cpp = tool.F0Estimator("cpp")
    eff = tool.F0Estimator("eff")
    with pytest.raises(UnboundLocalError):
        tool.run_original_control(original, table, cpp, eff)
    assert len(cpp.calls) == 1 and not eff.calls
    corrected = tool.load_candidate(path, manifest)(
        table, tool.F0Estimator("cpp"), tool.F0Estimator("eff"), identity=tool.IDENTITY
    )
    assert corrected["state"]["failure"] is None and len(corrected["table"]) == 3


def test_original_successful_native_CSV_and_private_candidate_match_exactly(
    published, tmp_path, monkeypatch
):
    original, path, manifest = published
    monkeypatch.chdir(tmp_path)
    table = frame()
    supplies = tool.run_original_control(
        original, table, tool.F0Estimator("cpp"), tool.F0Estimator("eff")
    )
    observed = tool.load_candidate(path, manifest)(
        table, tool.F0Estimator("cpp"), tool.F0Estimator("eff"), identity=tool.IDENTITY
    )
    assert (tmp_path / "Results.csv").read_bytes() == observed["table"].to_csv(
        index=False
    ).encode()
    assert (
        supplies == ["F0-invented-cpp", "F0-invented-eff"]
        and observed["state"]["real_artifact_loads"] == 0
    )


def test_provider_free_saved_replay_preserves_partial_and_raw_values(
    candidate, tmp_path
):
    import peptidemt

    result, _ = execute(candidate, failure="raise")
    path = tmp_path / "saved.json"
    path.write_text(result.to_json())
    code = """import sys,importlib.abc
from pathlib import Path
class Block(importlib.abc.MetaPathFinder):
 def find_spec(self,fullname,path=None,target=None):
  if fullname.split('.')[0] in {'numpy','pandas','sklearn','Bio','torch','tensorflow','smonitor','depdigest','ackredit'}:
   raise AssertionError('Saved reader imported an engine/support provider')
sys.meta_path.insert(0,Block())
sys.path.insert(0,sys.argv[1])
from peptidemt import AssessmentSet
raw=Path(sys.argv[2]).read_text();r=AssessmentSet.from_json(raw)
assert r.to_json()==raw and len(r.inputs)==3
assert r.runs[0].details['operation_outcome']=='partial'
assert len([v for v in r.values if v.output_key.startswith('cpp_') and v.passes_checks])==6
assert r.runs[0].details['scientific_credit']==0
print('Fresh F0 saved reader passed; zero model calls or scientific credit')
"""
    reader = subprocess.run(
        [
            sys.executable,
            "-I",
            "-B",
            "-c",
            code,
            str(Path(peptidemt.__file__).resolve().parent.parent),
            str(path),
        ],
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert reader.returncode == 0, reader.stdout + reader.stderr
    assert AssessmentSet.from_json(path.read_text()).to_json() == result.to_json()


def test_real_object_and_undeclared_execution_settings_refused(candidate):
    path, manifest = candidate
    cpp = tool.F0Estimator("cpp")
    adapter = tool.FixtureAdapter(path, manifest, frame(), cpp, object())
    result = assess(
        list(frame()["seq"]),
        method=tool.fixture_method(adapter),
        execution=AssessmentExecution("PerseuCPP-F0-artificial"),
    )
    assert result.runs[0].operation_failure == "adapter_failure" and not cpp.calls
    adapter.eff = tool.F0Estimator("eff")
    result = assess(
        list(frame()["seq"]),
        method=tool.fixture_method(adapter),
        execution=AssessmentExecution("PerseuCPP-F0-artificial", {"gpu": True}),
    )
    assert (
        result.runs[0].operation_failure == "adapter_failure"
        and not cpp.calls
        and not adapter.eff.calls
    )
