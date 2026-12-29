"""Invented, non-scientific data only: no model, weights, fitting or remote calls."""

import json
import math
import subprocess
import sys
from dataclasses import replace
from pathlib import Path

import pytest

import peptidemt
from peptidemt import (
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    Provenance,
    ProviderRow,
    ResultSet,
    SequenceRecord,
    import_macrel_assessments,
    lightcpp_assessment_profile,
    macrel_assessment_profile,
    prepare_sequences,
    select,
)


def provenance():
    return Provenance(
        "invented-test-provider",
        "artificial-values-no-model",
        "controlled-fixture",
        details={"scientific_data": False, "provider_executed": False},
    )


def amp_row(token="input-0", sequence="ACD", **changes):
    values = {
        "Sequence": sequence,
        "AMP_probability": 0.8,
        "is_AMP": True,
        "Hemolytic_probability": 0.1,
        "Hemolytic": "NonHemo",
        "AMP_family": "ADP",
    }
    values.update(changes)
    return ProviderRow(token, values)


def snapshot(profile=None, rows=None, sequences=("ACD",), **run_changes):
    profile = profile or macrel_assessment_profile()
    inputs = prepare_sequences(sequences)
    params = {
        "run_id": "invented-run",
        "profile_id": profile.profile_id,
        "rows": (amp_row(),) if rows is None else rows,
        "provenance": provenance(),
        "views": {i.token: {"sequence": i.proposal.sequence} for i in inputs},
    }
    params.update(run_changes)
    return AssessmentSet(
        "invented-snapshot", inputs, (profile,), (AssessmentRun(**params),)
    )


def cpp_snapshot(**values):
    raw = {
        "id": "input-0",
        "sequence": "RRRRRRRR",
        "length": "8",
        "penetration_score": "0.20000000000000001",
        "anomaly_score": "",
    }
    raw.update(values)
    return snapshot(
        lightcpp_assessment_profile(), (ProviderRow("input-0", raw),), ("RRRRRRRR",)
    )


def by_key(data):
    return {item.output_key: item for item in data.values}


def test_amp_native_columns_profiles_and_exact_legacy_compatibility():
    legacy = ResultSet(
        "old",
        prepare_sequences(["ACD", "ACD"]),
        (amp_row("input-1", AMP_probability=0.4, is_AMP=False), amp_row()),
        provenance(),
    )
    original = legacy.to_json()
    before = select(legacy, policy="amp-first", k=2)
    data = import_macrel_assessments(legacy)
    assert all(item.passes_checks for item in data.values)
    assert data.runs[0].rows is legacy.rows
    assert data.runs[0].rows[0].token == "input-1"
    assert data.details["original_saved_result"] == original
    assert legacy.to_json() == original
    assert ResultSet.from_json(original).to_json() == original
    assert select(legacy, policy="amp-first", k=2) == before
    assert before.selected == ("input-0", "input-1")
    # ADP remains a native category, not an inferred antidiabetic function.
    category = next(o for o in data.profiles[0].outputs if o.key == "native_category")
    assert category.bindings == ()


def test_cpp_preserves_original_text_missing_anomaly_and_extra_columns():
    data = cpp_snapshot(extra_native_column={"observed_dtype": "upstream CSV text"})
    values = by_key(data)
    assert values["cpp_score"].value.hex() == (0.2).hex()
    assert values["cpp_score"].native_value == "0.20000000000000001"
    assert values["cpp_score"].passes_checks
    anomaly = values["anomaly_score"]
    assert anomaly.present and not anomaly.available and anomaly.value is None
    assert anomaly.native_value == ""
    assert anomaly.issues == ("unavailable_native_value",)
    assert "AMP_probability" not in data.runs[0].rows[0].values
    assert "Hemolytic_probability" not in data.runs[0].rows[0].values
    assert (
        data.runs[0].rows[0].values["extra_native_column"]["observed_dtype"]
        == "upstream CSV text"
    )


def test_two_providers_share_occurrence_without_averaging_or_joint_probability():
    amp = snapshot(rows=(amp_row(sequence="RRRRRRRR"),), sequences=("RRRRRRRR",))
    cpp = cpp_snapshot()
    data = replace(
        amp,
        profiles=(*amp.profiles, *cpp.profiles),
        runs=(*amp.runs, replace(cpp.runs[0], run_id="invented-cpp")),
    )
    assert len(data.values) == 7
    assert {v.run_id for v in data.values} == {"invented-run", "invented-cpp"}
    assert {v.token for v in data.values} == {"input-0"}
    assert {v.output_key for v in data.values} == {
        "amp_score",
        "amp_label",
        "hemolysis_score",
        "hemolysis_label",
        "native_category",
        "cpp_score",
        "anomaly_score",
    }


def test_partial_amp_retains_available_score_and_legacy_selector_still_refuses():
    row = amp_row()
    values = {
        k: v
        for k, v in row.values.items()
        if k not in ("Hemolytic_probability", "Hemolytic")
    }
    row = ProviderRow(row.token, values)
    legacy = ResultSet("old-partial", prepare_sequences(["ACD"]), (row,), provenance())
    data = import_macrel_assessments(legacy)
    fields = by_key(data)
    assert fields["amp_score"].passes_checks
    assert fields["amp_score"].value == 0.8
    assert not fields["hemolysis_score"].present
    assert "missing_native_field" in fields["hemolysis_score"].issues
    assert select(legacy, policy="amp-first", k=1).selected == ()
    assert not legacy.outcomes[0].eligible


def test_real_zero_is_not_unsupported_execution_returning_zero():
    data = cpp_snapshot(penetration_score="0")
    zero = by_key(data)["cpp_score"]
    assert zero.passes_checks and zero.value == 0
    failed = replace(
        data,
        runs=(
            replace(
                data.runs[0],
                operation_failure="unsupported_model_type",
                details={"stdout": "Type of model not supported"},
            ),
        ),
    )
    outcome = by_key(failed)["cpp_score"]
    assert outcome.native_value == zero.native_value and outcome.value == zero.value
    assert not outcome.passes_checks
    assert "operation_failure:unsupported_model_type" in outcome.issues
    assert failed.findings == (
        ("invented-run", None, None, "operation_failure:unsupported_model_type"),
    )


def test_duplicate_inputs_reordered_rows_and_unmatched_rows_are_not_lost():
    data = snapshot(
        sequences=("ACD", "ACD"),
        rows=(
            amp_row("input-1"),
            amp_row("input-0"),
            amp_row("input-1"),
            amp_row("not-an-input"),
        ),
    )
    assert len(data.inputs) == 2 and len(data.runs[0].rows) == 4
    assert len(data.values) == 15
    assert all(
        "duplicate_provider_rows" in v.issues
        for v in data.values
        if v.token == "input-1"
    )
    assert all(v.passes_checks for v in data.values if v.token == "input-0")
    assert (
        "invented-run",
        "not-an-input",
        3,
        "unknown_provider_token",
    ) in data.findings
    assert data.runs[0].rows[3].values["Sequence"] == "ACD"
    assert AssessmentSet.from_json(data.to_json()).to_json() == data.to_json()


def test_missing_rows_and_token_failure_have_distinct_facts_and_no_fabricated_values():
    missing = snapshot(rows=())
    assert missing.values == ()
    assert missing.findings == (
        ("invented-run", "input-0", None, "missing_provider_row"),
    )
    failure = snapshot(rows=(), failures={"input-0": "missing_assets"})
    assert failure.values == ()
    assert failure.findings == (
        ("invented-run", "input-0", None, "reported_failure:missing_assets"),
    )
    with_row = snapshot(failures={"input-0": "scoring_failure"})
    assert all(not v.passes_checks for v in with_row.values)


@pytest.mark.parametrize("raw", ["NaN", "inf", "-inf", "not-a-number", False, {}, ()])
def test_invalid_cpp_values_remain_raw_and_do_not_pass_checks(raw):
    data = cpp_snapshot(penetration_score=raw)
    score = by_key(data)["cpp_score"]
    assert not score.passes_checks
    assert score.issues
    restored = AssessmentSet.from_json(data.to_json())
    assert restored.to_json() == data.to_json()


def test_nonfinite_numeric_values_and_unknown_profile_kinds_survive_replay():
    data = snapshot(rows=(amp_row(AMP_probability=float("nan")),))
    assert math.isnan(by_key(data)["amp_score"].native_value)
    assert "invalid_numeric_value" in by_key(data)["amp_score"].issues
    assert "label_score_unavailable" in by_key(data)["amp_label"].issues
    assert AssessmentSet.from_json(data.to_json()).to_json() == data.to_json()
    unknown = AssessmentProfile(
        "invented-unknown-kind",
        (
            OutputDefinition(
                "future", "opaque", "Unknown owner data", kind="future-owner-kind"
            ),
        ),
    )
    data = snapshot(
        unknown, (ProviderRow("input-0", {"opaque": {"unit": "owner-defined"}}),)
    )
    assert by_key(data)["future"].issues == ("unsupported_value_kind",)
    assert AssessmentSet.from_json(data.to_json()).to_json() == data.to_json()


def test_future_function_negative_index_no_global_alphabet_length_or_probability_range(
    monkeypatch,
):
    def forbidden(_):
        raise AssertionError("Shared core must not inherit legacy AMP admission")

    monkeypatch.setattr(peptidemt.InputRecord, "issues", property(forbidden))
    profile = AssessmentProfile(
        "invented-function-C",
        (
            OutputDefinition(
                "test_index",
                "arbitrary",
                "Invented non-biological index",
                bindings=(
                    {
                        "concept": "synthetic:function-C",
                        "relation": "invented test mapping",
                    },
                ),
            ),
        ),
    )
    data = snapshot(
        profile, (ProviderRow("input-0", {"arbitrary": -2.0}),), ("M?" * 60,)
    )
    score = by_key(data)["test_index"]
    assert score.passes_checks and score.value == -2.0
    assert data.profiles[0].outputs[0].bindings[0]["concept"] == "synthetic:function-C"
    assert not hasattr(data, "eligible")
    assert AssessmentSet.from_json(data.to_json()).to_json() == data.to_json()


def test_family_without_provider_retains_requirement_but_no_evaluation():
    data = AssessmentSet(
        "unassessed-invented-function",
        prepare_sequences(["ACD"]),
        details={
            "requested_functions": [
                {"concept": "synthetic:function-C", "coverage": "unassessed"}
            ]
        },
    )
    assert data.runs == data.values == data.findings == ()
    assert AssessmentSet.from_json(data.to_json()).details == data.details


def test_opaque_owner_view_does_not_require_or_invent_a_sequence():
    profile = AssessmentProfile(
        "invented-owner-view", (OutputDefinition("index", "index", "Synthetic index"),)
    )
    data = snapshot(
        profile,
        (ProviderRow("input-0", {"index": -2}),),
        (SequenceRecord(None),),
        views={
            "input-0": {
                "owner_artifact_reference": "invented:owner-view",
                "status": "opaque reference, not loaded",
            }
        },
    )
    assert by_key(data)["index"].passes_checks
    assert data.inputs[0].proposal.sequence is None


def test_known_profile_input_rules_do_not_silently_normalize_or_erase_chemistry():
    for sequence in ("rrrrrrrr", "RR?RRRRR", "RRR", " RRRRRRRR"):
        data = snapshot(
            lightcpp_assessment_profile(),
            (
                ProviderRow(
                    "input-0",
                    {
                        "sequence": sequence,
                        "length": str(len(sequence)),
                        "penetration_score": "0.2",
                        "anomaly_score": "",
                    },
                ),
            ),
            (sequence,),
        )
        assert not by_key(data)["cpp_score"].passes_checks
        assert data.inputs[0].proposal.sequence == sequence
    modified = SequenceRecord("RRRRRRRR", chemistry={"terminal_amide": True})
    data = snapshot(
        lightcpp_assessment_profile(),
        (
            ProviderRow(
                "input-0",
                {
                    "sequence": modified.sequence,
                    "length": 8,
                    "penetration_score": "0.2",
                    "anomaly_score": "",
                },
            ),
        ),
        (modified,),
    )
    assert "unassessed_explicit_chemistry" in by_key(data)["cpp_score"].issues
    assert data.inputs[0].proposal.chemistry["terminal_amide"] is True
    # Macrel's leading-M refusal is a profile rule, not a core/family rule.
    assert (
        "sequence_changing_native_preprocessing"
        in by_key(snapshot(rows=(amp_row(sequence="MACD"),), sequences=("MACD",)))[
            "amp_score"
        ].issues
    )


def test_explicit_changed_view_keeps_original_and_map_without_claiming_chemical_equivalence():
    data = cpp_snapshot()
    run = replace(data.runs[0], views={"input-0": {"sequence": "RRRRRRRR"}})
    changed = replace(data, inputs=prepare_sequences(["ARRRRRRRR"]), runs=(run,))
    assert "unmapped_changed_view" in by_key(changed)["cpp_score"].issues
    mapped = replace(
        changed,
        runs=(
            replace(
                run,
                views={
                    "input-0": {
                        "sequence": "RRRRRRRR",
                        "correspondence": {
                            "source_positions": list(range(1, 9)),
                            "status": "declared test map; not qualified chemistry",
                        },
                    }
                },
            ),
        ),
    )
    assert mapped.inputs[0].proposal.sequence == "ARRRRRRRR"
    assert mapped.runs[0].views["input-0"]["sequence"] == "RRRRRRRR"
    assert by_key(mapped)["cpp_score"].passes_checks
    assert (
        "not qualified chemistry"
        in mapped.runs[0].views["input-0"]["correspondence"]["status"]
    )


def test_identity_length_and_missing_view_failures_are_not_hidden():
    assert (
        "inconsistent_provider_id"
        in by_key(cpp_snapshot(id="other"))["cpp_score"].issues
    )
    assert (
        "changed_sequence_view"
        in by_key(cpp_snapshot(sequence="RRRRRRRRR"))["cpp_score"].issues
    )
    assert (
        "inconsistent_native_length"
        in by_key(cpp_snapshot(length="9"))["cpp_score"].issues
    )
    data = cpp_snapshot()
    missing = replace(data, runs=(replace(data.runs[0], views={}),))
    assert "missing_evaluated_view" in by_key(missing)["cpp_score"].issues
    empty = replace(data, runs=(replace(data.runs[0], views={"input-0": {}}),))
    assert "missing_evaluated_view" in by_key(empty)["cpp_score"].issues


def test_inapplicable_numeric_constraint_cannot_be_silently_ignored():
    profile = AssessmentProfile(
        "invented-malformed-declaration",
        (
            OutputDefinition(
                "label",
                "label",
                "Synthetic text with unsupported bound",
                kind="text",
                minimum=0,
            ),
        ),
    )
    data = snapshot(profile, (ProviderRow("input-0", {"label": "example"}),))
    assert by_key(data)["label"].issues == ("unsupported_numeric_constraint",)


def test_requested_subset_is_distinct_from_missing_or_unexpected_output():
    data = snapshot(sequences=("ACD", "ACD"), requested_tokens=("input-0",))
    assert data.findings == (("invented-run", "input-1", None, "not_requested"),)
    unexpected = replace(
        data,
        runs=(replace(data.runs[0], rows=(*data.runs[0].rows, amp_row("input-1"))),),
    )
    assert all(
        "unrequested_provider_row" in v.issues
        for v in unexpected.values
        if v.token == "input-1"
    )
    assert all(v.passes_checks for v in unexpected.values if v.token == "input-0")
    legacy = ResultSet(
        "legacy-rejected-input", prepare_sequences(["MACD"]), (), provenance()
    )
    imported = import_macrel_assessments(legacy)
    assert imported.values == ()
    assert imported.findings == (
        (legacy.snapshot_id, "input-0", None, "not_requested"),
    )


def test_missing_profile_version_and_unsupported_rules_never_trigger_code_loading():
    data = cpp_snapshot()
    unavailable = replace(data, profiles=())
    assert unavailable.values == ()
    assert unavailable.findings[0][-1] == "unavailable_profile"
    assert (
        AssessmentSet.from_json(unavailable.to_json()).runs[0].rows
        == unavailable.runs[0].rows
    )
    future = replace(data, profiles=(replace(data.profiles[0], version=99),))
    assert future.values == ()
    assert future.findings[0][-1] == "unsupported_profile_version"
    assert AssessmentSet.from_json(future.to_json()).to_json() == future.to_json()
    unknown_rule = replace(
        data.profiles[0], input_contract={"future_rule": "do not execute"}
    )
    unknown = replace(data, profiles=(unknown_rule,))
    assert "unsupported_input_rule:future_rule" in by_key(unknown)["cpp_score"].issues


def test_unexpected_anomaly_is_preserved_and_does_not_erase_cpp_score():
    data = cpp_snapshot(anomaly_score="1.2")
    assert by_key(data)["cpp_score"].passes_checks
    anomaly = by_key(data)["anomaly_score"]
    assert anomaly.native_value == "1.2" and not anomaly.passes_checks
    assert anomaly.issues == ("unexpected_native_value",)


@pytest.mark.parametrize("score,label", [(0.5, False), (0.5000000000000001, True)])
def test_macrel_profile_keeps_strict_native_label_rule(score, label):
    assert by_key(snapshot(rows=(amp_row(AMP_probability=score, is_AMP=label),)))[
        "amp_label"
    ].passes_checks
    bad = by_key(snapshot(rows=(amp_row(AMP_probability=score, is_AMP=not label),)))
    assert bad["amp_score"].passes_checks
    assert "inconsistent_native_label" in bad["amp_label"].issues


def test_qualification_reference_is_not_a_hidden_field_validity_gate_or_certification():
    data = snapshot()
    unqualified = Provenance("invented-import", "unreceived-test-bundle", "imported")
    data = replace(data, runs=(replace(data.runs[0], provenance=unqualified),))
    assert all(value.passes_checks for value in data.values)
    assert data.runs[0].provenance.qualification_reference is None
    assert not hasattr(data, "qualified")


def test_json_is_lossless_detached_and_recomputes_checks_instead_of_trusting_flags():
    metadata = {
        "warnings": ["invented"],
        "checks_passed": True,
        "raw_csv": "id,penetration_score\ninput-0,0.20000000000000001\n",
    }
    data = cpp_snapshot()
    data = replace(data, runs=(replace(data.runs[0], details=metadata),))
    metadata["warnings"].clear()
    restored = AssessmentSet.from_json(data.to_json())
    assert restored.to_json() == data.to_json()
    assert restored.runs[0].details["warnings"] == ("invented",)
    with pytest.raises(TypeError):
        restored.runs[0].details["warnings"] = ()
    changed = replace(
        restored,
        runs=(
            replace(
                restored.runs[0],
                rows=(
                    ProviderRow(
                        "input-0",
                        {
                            **restored.runs[0].rows[0].values,
                            "penetration_score": "broken",
                        },
                    ),
                ),
            ),
        ),
    )
    changed = AssessmentSet.from_json(changed.to_json())
    assert changed.runs[0].details["checks_passed"] is True
    assert not by_key(changed)["cpp_score"].passes_checks


@pytest.mark.parametrize("key", ["schema", "snapshot_id", "native_field", "profile_id"])
def test_duplicate_json_keys_are_rejected(key):
    text = cpp_snapshot().to_json()
    marker = json.dumps(key) + ":"
    bad = text.replace(marker, marker + "null," + marker, 1)
    with pytest.raises(ValueError, match="Duplicate JSON key"):
        AssessmentSet.from_json(bad)


def test_unknown_common_schema_and_malformed_shape_refuse_explicitly():
    doc = json.loads(cpp_snapshot().to_json())
    doc["schema"] = "peptidemt.assessments@999"
    with pytest.raises(ValueError, match="Unsupported assessment schema"):
        AssessmentSet.from_json(json.dumps(doc))
    with pytest.raises(ValueError, match="Malformed assessment fields"):
        AssessmentSet.from_json(
            '{"schema":"peptidemt.assessments@1","data":{"mapping":{}}}'
        )
    with pytest.raises(ValueError, match="Duplicate output key"):
        AssessmentProfile("bad", (OutputDefinition("x", "x", "test"),) * 2)
    data = cpp_snapshot()
    with pytest.raises(ValueError, match="unknown input token"):
        replace(data, runs=(replace(data.runs[0], failures={"not-an-input": "test"}),))


def test_replay_and_public_profile_creation_in_fresh_process_block_all_engines_and_network():
    code = """
import importlib.abc, socket, sys
sys.path.insert(0, sys.argv[1])
class NoEngines(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname.split('.')[0] in {'numpy','pandas','torch','tensorflow','keras',
            'macrel','lightgbm','sklearn','Bio','peptides','molsysmt','hydramp_torch',
            'onnxruntime','ackredit','depdigest','smonitor'}:
            raise AssertionError('Saved reader attempted an engine/support import: '+fullname)
sys.meta_path.insert(0, NoEngines())
def no_network(*args, **kwargs):
    raise AssertionError('Saved reader attempted network')
socket.socket = no_network
import peptidemt
saved = sys.stdin.read()
data = peptidemt.AssessmentSet.from_json(saved)
assert data.to_json() == saved
sources = [(data, [data.runs[0].run_id])]
raw = peptidemt.compose_assessments(sources, snapshot_id="review").to_json().encode()
verified = peptidemt.verify_assessment_composition(raw, sources, snapshot_id="review")
assert verified.to_json().encode() == raw
review = peptidemt.review_assessments(verified, include_profile_notes=True)
notes = review["profile_notes"][data.runs[0].run_id]
assert notes["scope"] == data.profiles[0].details["scope"]
assert notes["outputs"]["cpp_score"]["bindings"][0]["relation"] == (
    data.profiles[0].outputs[0].bindings[0]["relation"]
)
assert data.values[0].passes_checks
assert peptidemt.macrel_assessment_profile().profile_id
assert peptidemt.lightcpp_assessment_profile().profile_id
assert 'ResultSet' in peptidemt.__all__ and 'AssessmentSet' in peptidemt.__all__
assert not any(m in sys.modules for m in ('numpy','torch','macrel','lightgbm'))
"""
    result = subprocess.run(
        [
            sys.executable,
            "-B",
            "-I",
            "-c",
            code,
            str(Path(peptidemt.__file__).parent.parent),
        ],
        input=cpp_snapshot().to_json(),
        text=True,
        capture_output=True,
        timeout=10,
    )
    assert result.returncode == 0, result.stdout + result.stderr
