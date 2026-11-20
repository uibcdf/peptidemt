"""Invented CSV fixtures only: no models, native predictions or biological data."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

import peptidemt
from peptidemt import (
    AssessmentSet,
    Provenance,
    import_lightcpp_assessments,
    prepare_sequences,
)

HEADER = "id,sequence,length,penetration_score,anomaly_score\n"
ROW = "seq_1,ACDEFG,6,0.20000000000000001,\n"


def receive(text=HEADER + ROW, sequences=("ACDEFG",), **changes):
    inputs = prepare_sequences(sequences)
    arguments = {
        "csv_text": text,
        "inputs": inputs,
        "snapshot_id": "invented-snapshot",
        "run_id": "invented-cpp-run",
        "provenance": Provenance(
            "invented-provider",
            "no-model-fixture",
            "controlled-fixture",
            details={"scientific_data": False, "provider_executed": False},
        ),
        "views": {
            item.token: {
                "provider_id": f"seq_{index + 1}",
                "sequence": item.proposal.sequence,
            }
            for index, item in enumerate(inputs)
        },
    }
    arguments.update(changes)
    return import_lightcpp_assessments(**arguments)


def scores(data):
    return tuple(value for value in data.values if value.output_key == "cpp_score")


def transport(data):
    return data.runs[0].details["lightcpp_csv"]


def reasons(data):
    return tuple(item["reason"] for item in transport(data)["findings"])


def test_public_data_receiver_preserves_text_cells_and_typed_value():
    assert "import_lightcpp_assessments" in peptidemt.__all__
    data = receive()
    score, anomaly = data.values
    assert score.passes_checks and score.value.hex() == (0.2).hex()
    assert score.native_value == "0.20000000000000001"
    assert anomaly.present and not anomaly.available and anomaly.native_value == ""
    assert anomaly.issues == ("unavailable_native_value",)
    assert tuple(data.runs[0].rows[0].values) == tuple(HEADER.strip().split(","))
    assert transport(data)["csv_text"] == HEADER + ROW
    assert transport(data)["records"] == (
        ("seq_1", "ACDEFG", "6", "0.20000000000000001", ""),
    )
    assert data.profiles[0].outputs[0].maximum is None
    assert data.runs[0].provenance.evidence_kind == "controlled-fixture"
    assert data.findings == ()


def test_quotes_newlines_extra_column_and_original_newline_style_survive():
    text = 'id,sequence,length,penetration_score,anomaly_score,note\r\nseq_1,ACDEFG,0006, 0.2 ,,"a,b\n""c"""\r\n'
    data = receive(text)
    row = data.runs[0].rows[0]
    assert row.values["note"] == 'a,b\n"c"'
    assert row.values["length"] == "0006"
    assert row.values["penetration_score"] == " 0.2 "
    assert scores(data)[0].passes_checks
    assert transport(data)["csv_text"] == text
    assert AssessmentSet.from_json(data.to_json()).to_json() == data.to_json()


def test_reordered_duplicate_sequences_keep_distinct_occurrences_and_native_order():
    data = receive(
        HEADER + "seq_2,ACDEFG,6,0.9,\n" + ROW,
        sequences=("ACDEFG", "ACDEFG"),
    )
    assert [row.token for row in data.runs[0].rows] == ["input-1", "input-0"]
    assert [(score.token, score.value) for score in scores(data)] == [
        ("input-1", 0.9),
        ("input-0", 0.2),
    ]
    assert all(score.passes_checks for score in scores(data))
    assert data.findings == ()


def test_unknown_id_cannot_impersonate_a_known_token_or_join_by_sequence():
    data = receive(HEADER + "input-0,ACDEFG,6,0.8,\n")
    assert data.runs[0].rows[0].token != "input-0"
    assert data.runs[0].rows[0].values["id"] == "input-0"
    assert scores(data) == ()
    assert "unmatched_provider_id" in reasons(data)
    assert {fact[3] for fact in data.findings} == {
        "unknown_provider_token",
        "missing_provider_row",
    }


def test_empty_and_unknown_provider_ids_are_retained_without_positional_repair():
    data = receive(HEADER + ",ACDEFG,6,0.3,\nother,ACDEFG,6,0.4,\n")
    assert [row.values["id"] for row in data.runs[0].rows] == ["", "other"]
    assert len({row.token for row in data.runs[0].rows}) == 2
    assert scores(data) == ()


def test_duplicate_provider_output_is_not_overwritten():
    data = receive(HEADER + ROW + "seq_1,ACDEFG,6,0.8,\n")
    assert len(scores(data)) == 2
    assert [value.value for value in scores(data)] == [0.2, 0.8]
    assert all("duplicate_provider_rows" in value.issues for value in scores(data))


def test_request_subset_and_unrequested_row_are_distinct_from_missing_output():
    data = receive(sequences=("ACDEFG", "MACDEFG"), requested_tokens=("input-0",))
    assert data.findings == (("invented-cpp-run", "input-1", None, "not_requested"),)
    extra = receive(
        HEADER + ROW + "seq_2,MACDEFG,7,0.9,\n",
        sequences=("ACDEFG", "MACDEFG"),
        requested_tokens=("input-0",),
    )
    assert scores(extra)[0].passes_checks
    assert "unrequested_provider_row" in scores(extra)[1].issues


def test_header_only_empty_request_and_failed_operation_preserve_distinct_states():
    missing = receive(HEADER)
    assert missing.runs[0].operation_failure is None
    assert missing.findings[0][3] == "missing_provider_row"
    empty = receive(HEADER, requested_tokens=())
    assert empty.findings[0][3] == "not_requested"
    failed = receive("", operation_failure="unavailable_provider")
    assert failed.runs[0].operation_failure == "unavailable_provider"
    assert transport(failed)["csv_text"] == ""
    assert "missing_header" in reasons(failed)
    assert scores(failed) == ()


def test_genuine_zero_and_reported_unsupported_zero_are_not_conflated():
    text = HEADER + "seq_1,ACDEFG,6,0,\n"
    genuine = scores(receive(text))[0]
    assert genuine.value == 0 and genuine.passes_checks
    failed = receive(
        text,
        operation_failure="unsupported_model_type",
        details={"stdout": "Type of model not supported"},
    )
    value = scores(failed)[0]
    assert value.native_value == "0" and value.value == 0
    assert not value.passes_checks
    assert "operation_failure:unsupported_model_type" in value.issues
    assert failed.runs[0].details["stdout"] == "Type of model not supported"


def test_reported_token_failure_is_retained_with_original_values():
    data = receive(failures={"input-0": "upstream_failure"})
    assert scores(data)[0].available and not scores(data)[0].passes_checks
    assert "reported_failure:upstream_failure" in scores(data)[0].issues


@pytest.mark.parametrize("value", ["NaN", "inf", "-inf", "false", "not-a-number", ""])
def test_bad_numeric_cells_remain_raw_without_fabricating_scores(value):
    data = receive(HEADER + f"seq_1,ACDEFG,6,{value},\n")
    score = scores(data)[0]
    assert score.native_value == value
    assert not score.passes_checks
    assert AssessmentSet.from_json(data.to_json()).to_json() == data.to_json()


def test_native_value_outside_probability_interval_is_not_automatically_redefined():
    score = scores(receive(HEADER + "seq_1,ACDEFG,6,1.7,\n"))[0]
    assert score.value == 1.7 and score.passes_checks
    assert score.native_value == "1.7"


def test_missing_score_field_and_missing_optional_anomaly_have_scoped_findings():
    missing_score = receive("id,sequence,length,anomaly_score\nseq_1,ACDEFG,6,\n")
    assert not scores(missing_score)[0].present
    assert "missing_native_field" in scores(missing_score)[0].issues
    partial = receive("id,sequence,length,penetration_score\nseq_1,ACDEFG,6,0.2\n")
    assert scores(partial)[0].passes_checks
    assert not partial.values[1].present
    assert any(
        fact.get("column") == "anomaly_score" for fact in transport(partial)["findings"]
    )


def test_duplicate_score_header_never_selects_first_or_last_value():
    text = HEADER.strip() + ",penetration_score\nseq_1,ACDEFG,6,0.2,,0.9\n"
    data = receive(text)
    assert "penetration_score" not in data.runs[0].rows[0].values
    assert not scores(data)[0].present
    assert transport(data)["records"][0][3:] == ("0.2", "", "0.9")
    assert "duplicate_column" in reasons(data)


def test_duplicate_unrelated_columns_preserve_scoped_available_evidence():
    text = HEADER.strip() + ",note,note\nseq_1,ACDEFG,6,0.2,,a,b\n"
    data = receive(text)
    assert scores(data)[0].passes_checks
    assert "note" not in data.runs[0].rows[0].values
    assert transport(data)["records"][0][-2:] == ("a", "b")


@pytest.mark.parametrize("row", ["seq_1,ACDEFG,6,0.2\n", "seq_1,ACDEFG,6,0.2,,extra\n"])
def test_short_or_long_rows_retain_cells_and_report_token_transport_failure(row):
    data = receive(HEADER + row)
    assert scores(data)[0].available
    assert "reported_failure:lightcpp_csv_row_width" in scores(data)[0].issues
    assert transport(data)["csv_text"] == HEADER + row
    assert "row_width_mismatch" in reasons(data)
    explicit = receive(HEADER + row, failures={"input-0": "original_failure"})
    assert explicit.runs[0].failures["input-0"] == "original_failure"


def test_partial_csv_parse_failure_keeps_complete_original_and_prior_parsed_rows():
    text = HEADER + ROW + 'seq_1,"unfinished'
    data = receive(text)
    assert len(data.runs[0].rows) == 1
    assert transport(data)["csv_text"] == text
    assert data.runs[0].operation_failure == "lightcpp_csv_parse_error"
    assert "operation_failure:lightcpp_csv_parse_error" in scores(data)[0].issues
    assert "csv_parse_error" in reasons(data)


def test_blank_records_and_unnamed_columns_are_preserved_without_fake_rows():
    text = HEADER + "\n" + ROW
    data = receive(text)
    assert len(data.runs[0].rows) == 1
    assert transport(data)["records"][0] == ()
    assert transport(data)["row_record_indices"] == (1,)
    assert "blank_record" in reasons(data)
    extra = receive(HEADER.strip() + ",\nseq_1,ACDEFG,6,0.2,,retained\n")
    assert "" not in extra.runs[0].rows[0].values
    assert transport(extra)["records"][0][-1] == "retained"
    assert "unnamed_column" in reasons(extra)


def test_default_identity_mapping_still_requires_an_evaluated_view():
    text = HEADER + "input-0,ACDEFG,6,0.2,\n"
    assert scores(receive(text, views={"input-0": {"sequence": "ACDEFG"}}))[
        0
    ].passes_checks
    missing = receive(text, views={})
    assert "missing_evaluated_view" in scores(missing)[0].issues


def test_native_sequence_and_length_disagreements_are_not_repaired():
    data = receive(HEADER + "seq_1,MACDEFG,9,0.2,\n")
    assert data.runs[0].rows[0].values["sequence"] == "MACDEFG"
    assert {"changed_sequence_view", "inconsistent_native_length"} <= set(
        scores(data)[0].issues
    )


def test_no_legacy_amp_preprocessing_or_model_specific_gate_is_applied():
    data = receive(HEADER + "seq_1,MACDEFG,7,0.2,\n", sequences=("MACDEFG",))
    assert scores(data)[0].passes_checks
    assert data.runs[0].rows[0].values["sequence"] == "MACDEFG"
    assert data.inputs[0].proposal.sequence == "MACDEFG"


@pytest.mark.parametrize("provider_id", [None, 3, ""])
def test_invalid_declared_provider_id_is_an_argument_error(provider_id):
    with pytest.raises((TypeError, ValueError)):
        receive(views={"input-0": {"provider_id": provider_id, "sequence": "ACDEFG"}})


def test_ambiguous_caller_mapping_and_reserved_details_are_not_silently_overwritten():
    with pytest.raises(ValueError, match="distinct input occurrences"):
        receive(
            sequences=("ACDEFG", "ACDEFG"),
            views={
                "input-0": {"provider_id": "same"},
                "input-1": {"provider_id": "same"},
            },
        )
    with pytest.raises(ValueError, match="reserved"):
        receive(details={"lightcpp_csv": {"human_data": "preserve"}})
    with pytest.raises(TypeError, match="csv_text"):
        receive(csv_text=b"not decoded text")


def test_replay_and_new_receiving_work_with_engines_assets_and_network_blocked():
    code = """
import importlib.abc
import sys
class BlockEngines(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname.split('.')[0] in {'lightgbm', 'numpy', 'scipy', 'pandas', 'sklearn', 'peptides', 'torch', 'tensorflow', 'molsysmt', 'macrel', 'depdigest', 'smonitor', 'ackredit'}:
            raise AssertionError('Engine/support import: ' + fullname)
sys.meta_path.insert(0, BlockEngines())
def audit(event, args):
    if event in {'socket.connect', 'socket.getaddrinfo', 'urllib.Request'}:
        raise AssertionError('Network access')
    if event == 'open' and isinstance(args[0], str) and args[0].endswith(('.pickle', '.pkl', '.npy', '.npz', '.pt')):
        raise AssertionError('Model/array asset access')
sys.addaudithook(audit)
from peptidemt import AssessmentSet, import_lightcpp_assessments
saved = sys.stdin.read()
restored = AssessmentSet.from_json(saved)
assert restored.to_json() == saved
run = restored.runs[0]
received = import_lightcpp_assessments(run.details['lightcpp_csv']['csv_text'], restored.inputs, snapshot_id='second-snapshot', run_id='second-run', provenance=run.provenance, views=run.views)
assert received.values[0].native_value == restored.values[0].native_value
assert received.values[0].value.hex() == restored.values[0].value.hex()
print('engine-free-replay-and-import: passed')
"""
    environment = os.environ.copy()
    environment["PYTHONPATH"] = str(Path(__file__).resolve().parents[1] / "src")
    child = subprocess.run(
        [sys.executable, "-B", "-c", code],
        input=receive().to_json(),
        text=True,
        capture_output=True,
        env=environment,
        timeout=20,
        check=True,
    )
    assert child.stdout.strip() == "engine-free-replay-and-import: passed"
