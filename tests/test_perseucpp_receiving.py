"""Invented native-shaped data and trusted doubles; no provider/model runs."""

import subprocess
import sys
from pathlib import Path

import pytest

import peptidemt
from peptidemt import (
    AssessmentExecution,
    AssessmentSet,
    Provenance,
    SequenceRecord,
    assess,
    import_perseucpp_assessments,
    perseucpp_method,
    prepare_sequences,
)

HEADER = "seq,prob_cpp,Classification_cpp,prob_eff,Classification_eff\n"
POSITIVE = "RRR,0.5,1,0.5,High\n"
NEGATIVE = "AAA,0.2,0,,-\n"


def receive(text=HEADER + POSITIVE, sequences=("RRR",), **changes):
    inputs = prepare_sequences(sequences)
    args = dict(
        csv_text=text,
        inputs=inputs,
        snapshot_id="invented-snapshot",
        run_id="invented-run",
        provenance=Provenance(
            "invented-native-shaped", "no-model", "controlled-fixture"
        ),
        views={item.token: {"sequence": item.proposal.sequence} for item in inputs},
        row_tokens={0: ("input-0",)},
    )
    args.update(changes)
    return import_perseucpp_assessments(**args)


def transport(data):
    return data.runs[0].details["perseucpp_csv"]


def values(data, token="input-0"):
    return {v.output_key: v for v in data.values if v.token == token}


def reasons(data):
    return {f["reason"] for f in transport(data)["findings"]}


def test_public_profile_preserves_raw_labels_typed_views_and_inclusive_boundaries():
    for name in [
        "perseucpp_assessment_profile",
        "import_perseucpp_assessments",
        "perseucpp_method",
    ]:
        assert name in peptidemt.__all__
    data = receive()
    got = values(data)
    assert data.profiles[0].version == 2 and all(v.passes_checks for v in got.values())
    assert got["cpp_label"].native_value == "1" and got["cpp_label"].value == 1
    assert got["cpp_score"].value.hex() == (0.5).hex()
    assert got["uptake_label"].value == "High" and data.findings == ()
    assert (
        data.profiles[0]
        .details["source"]
        .endswith("e838b63fdb8125ac155048e75ef7df00b03e059b")
    )


def test_explicit_fanout_preserves_occurrences_headers_order_and_one_native_record():
    inputs = [
        SequenceRecord("RRR", header="same"),
        SequenceRecord("AAA", header="same"),
        SequenceRecord("RRR", header="third"),
    ]
    data = receive(
        HEADER + NEGATIVE + POSITIVE,
        inputs,
        row_tokens={0: ("input-1",), 1: ("input-0", "input-2")},
    )
    assert [i.proposal.header for i in data.inputs] == ["same", "same", "third"]
    assert [r.token for r in data.runs[0].rows] == ["input-1", "input-0", "input-2"]
    assert transport(data)["projected_record_indices"] == (0, 1, 1)
    assert len(transport(data)["records"]) == 2 and len(data.runs[0].rows) == 3
    assert (
        values(data, "input-0")["cpp_score"].value
        == values(data, "input-2")["cpp_score"].value
    )
    assert data.findings == ()


def test_unmapped_row_does_not_join_by_matching_sequence_or_position():
    data = receive(row_tokens={})
    assert data.values == () and len(data.runs[0].rows) == 1
    assert data.runs[0].rows[0].token.startswith("perseucpp-unmatched-")
    assert {f[3] for f in data.findings} == {
        "unknown_provider_token",
        "missing_provider_row",
    }
    assert "unmapped_native_record" in reasons(data)


def test_independent_evaluated_view_required_and_sequence_mismatch_retained():
    data = receive(views={})
    assert all("missing_evaluated_view" in v.issues for v in data.values)
    wrong = receive(views={"input-0": {"sequence": "AAA"}})
    assert "changed_sequence_view" in values(wrong)["cpp_score"].issues
    assert "unmapped_changed_view" in values(wrong)["cpp_score"].issues


def test_zero_positive_branch_has_no_fabricated_low_or_efficiency_execution():
    data = receive(HEADER + NEGATIVE, sequences=("AAA",))
    got = values(data)
    assert got["cpp_score"].passes_checks and got["cpp_label"].value == 0
    for key in ["uptake_score", "uptake_label"]:
        assert got[key].status == "condition_not_met" and not got[key].available
    assert got["uptake_label"].native_value == "-"
    assert "state" not in data.runs[0].details


def test_positive_missing_efficiency_stays_unknown_without_invented_cause():
    data = receive(HEADER + "RRR,0.8,1,,-\n")
    got = values(data)
    assert got["cpp_score"].passes_checks
    assert not got["uptake_score"].available and got["uptake_score"].status is None
    assert not got["uptake_label"].available and got["uptake_label"].native_value == "-"
    assert data.runs[0].operation_failure is None


def test_partial_efficiency_failure_keeps_completed_cpp_and_original_cause():
    status = {
        k: {"status": "failed", "reason": "invented efficiency failure"}
        for k in ["uptake_score", "uptake_label"]
    }
    data = receive(
        HEADER + "RRR,0.8,1,,-\n",
        details={
            "output_status": {"input-0": status},
            "operation_outcome": "partial",
            "native_operation_failure": "invented_eff_failure",
        },
    )
    got = values(data)
    assert got["cpp_score"].passes_checks and got["cpp_label"].passes_checks
    assert got["uptake_score"].status == got["uptake_label"].status == "failed"
    assert data.runs[0].operation_failure is None
    assert data.runs[0].details["native_operation_failure"] == "invented_eff_failure"


def test_explicit_status_wins_and_inconsistent_conditional_values_remain_raw():
    data = receive(HEADER + "AAA,0.2,0,0.7,High\n", sequences=("AAA",))
    got = values(data)
    assert got["cpp_score"].passes_checks
    assert (
        got["uptake_score"].native_value == "0.7"
        and got["uptake_score"].status == "failed"
    )
    assert "unexpected_conditional_output" in reasons(data)
    explicit = receive(
        HEADER + NEGATIVE,
        sequences=("AAA",),
        details={
            "output_status": {
                "input-0": {
                    "uptake_score": {
                        "status": "not_requested",
                        "reason": "declared omitted",
                    }
                }
            }
        },
    )
    assert values(explicit)["uptake_score"].status == "not_requested"


@pytest.mark.parametrize(
    "score,label",
    [
        ("nan", "0"),
        ("inf", "0"),
        ("-0.1", "0"),
        ("1.1", "1"),
        ("abc", "0"),
        ("0.5", "0"),
        ("0.2", "2"),
    ],
)
def test_invalid_or_inconsistent_cpp_does_not_establish_negative_condition(
    score, label
):
    data = receive(HEADER + f"RRR,{score},{label},,-\n")
    got = values(data)
    assert not (got["cpp_score"].passes_checks and got["cpp_label"].passes_checks)
    assert got["uptake_score"].status is None


def test_genuine_zero_retained_under_reported_whole_operation_failure():
    data = receive(HEADER + "RRR,0,0,,-\n", operation_failure="reported_native_failure")
    score = values(data)["cpp_score"]
    assert score.value == 0 and score.native_value == "0" and not score.passes_checks
    assert "operation_failure:reported_native_failure" in score.issues


def test_duplicate_native_records_are_not_silently_selected_or_conditionalized():
    data = receive(
        HEADER + POSITIVE + "RRR,0.2,0,,-\n",
        row_tokens={0: ("input-0",), 1: ("input-0",)},
    )
    assert len(data.runs[0].rows) == 2
    assert all("duplicate_provider_rows" in v.issues for v in data.values)
    assert data.runs[0].details["output_status"] == {}


def test_extra_quoted_cells_and_newlines_survive_and_ambiguous_columns_not_chosen():
    text = (
        HEADER.rstrip("\n") + ',note,note\r\nRRR,0.5,1,0.5,High,"a,b\n""c""",other\r\n'
    )
    data = receive(text)
    assert transport(data)["csv_text"] == text
    assert transport(data)["records"][0][-2] == 'a,b\n"c"'
    assert "note" not in data.runs[0].rows[0].values
    assert "duplicate_column" in reasons(data)
    assert all(v.passes_checks for v in data.values)
    duplicate = receive(HEADER.rstrip("\n") + ",prob_cpp\nRRR,0.5,1,0.5,High,0.9\n")
    assert not values(duplicate)["cpp_score"].available
    assert "prob_cpp" not in duplicate.runs[0].rows[0].values


def test_short_and_long_rows_remain_transport_failures_with_original_cells():
    for row in ["RRR,0.5,1\n", "RRR,0.5,1,0.5,High,extra\n"]:
        data = receive(HEADER + row)
        assert "row_width_mismatch" in reasons(data)
        assert data.runs[0].failures["input-0"] == "perseucpp_csv_row_width"
        assert not any(v.passes_checks for v in data.values)


def test_parse_error_retains_partial_rows_text_and_declared_absent_record():
    text = HEADER + POSITIVE + '"unfinished'
    data = receive(text, row_tokens={0: ("input-0",), 1: ("input-0",)})
    assert data.runs[0].operation_failure == "perseucpp_csv_parse_error"
    assert len(data.runs[0].rows) == 1 and transport(data)["csv_text"] == text
    assert "mapped_record_absent" in reasons(data)


def test_header_only_empty_and_blank_records_preserve_request_semantics():
    empty = receive(HEADER, sequences=(), row_tokens={}, requested_tokens=())
    assert empty.inputs == empty.values == empty.findings == ()
    missing = receive(HEADER, row_tokens={})
    assert missing.values == () and missing.findings[0][3] == "missing_provider_row"
    assert (
        receive("", row_tokens={}).runs[0].operation_failure
        == "perseucpp_csv_missing_header"
    )
    blank = receive(HEADER + "\n" + POSITIVE, row_tokens={1: ("input-0",)})
    assert "blank_record" in reasons(blank) and transport(blank)[
        "projected_record_indices"
    ] == (1,)
    assert values(blank)["cpp_score"].passes_checks


@pytest.mark.parametrize(
    "mapping",
    [
        {-1: ("input-0",)},
        {True: ("input-0",)},
        {"0": ("input-0",)},
        {0: ("unknown",)},
        {0: ("input-0", "input-0")},
        {0: ()},
    ],
)
def test_invalid_correspondence_refused(mapping):
    with pytest.raises(ValueError):
        receive(row_tokens=mapping)


def test_reserved_transport_and_string_token_collection_refused():
    with pytest.raises(ValueError, match="reserved"):
        receive(details={"perseucpp_csv": {}})
    with pytest.raises(TypeError):
        receive(row_tokens={0: "input-0"})


def test_parent_chemistry_and_views_retained_without_global_amp_preprocessing():
    data = receive(HEADER + "MAA,0.7,1,0.1,Low\n", sequences=("MAA",))
    assert all(v.passes_checks for v in data.values)
    chemistry = receive(
        sequences=(SequenceRecord("RRR", chemistry={"terminus": "amide"}),)
    )
    assert all("unassessed_explicit_chemistry" in v.issues for v in chemistry.values)
    assert chemistry.inputs[0].proposal.chemistry["terminus"] == "amide"
    assert chemistry.runs[0].rows[0].values["prob_cpp"] == "0.5"
    long = "M" + "A" * 100
    assert values(receive(HEADER + f"{long},0.7,1,0.1,Low\n", sequences=(long,)))[
        "cpp_score"
    ].passes_checks


def test_explicit_method_uses_existing_assess_contract_and_never_discovers_engine():
    class SavedAdapter:
        def __init__(self):
            self.calls = 0

        def execute(self, request, execution):
            self.calls += 1
            assert execution.route == "saved-invented-csv" and not execution.settings
            return import_perseucpp_assessments(
                HEADER + POSITIVE,
                request.inputs,
                snapshot_id=request.snapshot_id,
                run_id=request.run_id,
                provenance=Provenance("invented", "no-model", "controlled-fixture"),
                views=request.views,
                row_tokens={0: request.requested_tokens},
                requested_tokens=request.requested_tokens,
            ).runs[0]

    adapter = SavedAdapter()
    config = {"evidence": "invented"}
    method = perseucpp_method(adapter, configuration=config)
    config["evidence"] = "changed"
    assert method.configuration["evidence"] == "invented" and adapter.calls == 0
    assert method.describe()["capabilities"]["qualification"] == "caller-declared"
    data = assess(
        ["RRR", "RRR"],
        method=method,
        execution=AssessmentExecution("saved-invented-csv"),
    )
    assert adapter.calls == 1 and len(data.inputs) == len(data.runs[0].rows) == 2
    assert all(v.passes_checks for v in data.values)
    assert data.runs[0].provenance.evidence_kind == "controlled-fixture"
    rejected = assess(
        ["r"], method=method, execution=AssessmentExecution("saved-invented-csv")
    )
    assert adapter.calls == 1 and rejected.runs[0].rows == ()


def test_fresh_saved_replay_blocks_engines_network_and_unpickling(tmp_path):
    data = receive(
        HEADER + NEGATIVE + POSITIVE,
        sequences=("AAA", "RRR", "RRR"),
        row_tokens={0: ("input-0",), 1: ("input-1", "input-2")},
    )
    path = tmp_path / "saved.json"
    path.write_text(data.to_json())
    script = """
import importlib.abc,pickle,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
class Block(importlib.abc.MetaPathFinder):
 def find_spec(self,fullname,path=None,target=None):
  if fullname.split('.')[0] in {'numpy','pandas','sklearn','scipy','Bio','torch','tensorflow','jax','esm','lightgbm','molsysmt','peptides'}:raise AssertionError('Engine import forbidden: '+fullname)
sys.meta_path.insert(0,Block())
def forbidden(*a,**k):raise AssertionError('Deserialization forbidden')
pickle.load=forbidden;pickle.loads=forbidden
def offline(event,args):
 if event in {'socket.connect','socket.getaddrinfo','subprocess.Popen'}:raise AssertionError('Offline reader')
sys.addaudithook(offline)
from peptidemt import AssessmentSet
text=Path(sys.argv[2]).read_text();data=AssessmentSet.from_json(text)
assert data.to_json()==text and len(data.inputs)==3 and len(data.runs[0].rows)==3
assert data.runs[0].provenance.evidence_kind=='controlled-fixture'
assert data.runs[0].details['perseucpp_csv']['records'][0][0]=='AAA'
assert any(v.status=='condition_not_met' for v in data.values)
print('Exact provider-free replay passed')
"""
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            "-B",
            "-c",
            script,
            str(Path(peptidemt.__file__).parents[1]),
            str(path),
        ],
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Exact provider-free replay passed" in result.stdout
    assert AssessmentSet.from_json(data.to_json()).to_json() == data.to_json()
