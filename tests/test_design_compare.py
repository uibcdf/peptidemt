"""Check descendant comparisons with artificial receipts and Macrel-shaped data."""

import json
from dataclasses import replace
from hashlib import sha256

import pytest
from analogue_fixtures import artificial_receipt

from devtools.design_compare import compare_saved_analogues
from devtools.design_relative import prepare_relative_assessments
from peptidemt import (
    AssessmentSet,
    Provenance,
    ProviderRow,
    ResultSet,
    SelectionReport,
    prepare_sequences,
    select_assessments,
)


def score_row(item, amp, hemolysis):
    values = {"Sequence": item.proposal.sequence, "AMP_probability": amp}
    if hemolysis is not None:
        values["Hemolytic_probability"] = hemolysis
    return ProviderRow(item.token, values)


@pytest.fixture
def saved_case():
    receipt = artificial_receipt()
    parent_inputs = prepare_sequences(
        ["ACDE", *(item.proposal for item in receipt.parents)]
    )
    provenance = Provenance("Macrel", "artificial", "controlled-fixture")
    parents = ResultSet(
        "parents",
        parent_inputs,
        (
            score_row(parent_inputs[1], 0.25, 0.25),
            score_row(parent_inputs[3], 0.75, 0.5),
        ),
        provenance,
    )
    child_inputs = receipt.proposals()
    children = ResultSet(
        "children",
        child_inputs,
        (score_row(child_inputs[1], 0.5, 0.5), score_row(child_inputs[2], 0.5, None)),
        provenance,
    )
    return receipt, parents, children


def compare(receipt, parents, children, tokens=None):
    if tokens is None:
        tokens = [p.token for p in parents.inputs[1:]]
    return compare_saved_analogues(
        receipt.to_json().encode(),
        parents.to_json().encode(),
        children.to_json().encode(),
        json.dumps(tokens).encode(),
    )


def test_comparison_uses_parent_occurrences_and_distinguishes_missing_scores(
    saved_case,
):
    report = compare(*saved_case)
    assert report["attempts"] == 9
    empty, first, second, *_ = report["comparisons"]
    assert empty["macrel"]["amp_score"]["delta"] is None
    assert first["parent_source_token"] == "input-1"
    assert second["parent_source_token"] == "input-3"
    assert first["macrel"]["amp_score"]["delta"] == 0.25
    assert second["macrel"]["amp_score"]["delta"] == -0.25
    assert first["macrel"]["hemolysis_score"]["delta"] == 0.25
    assert second["macrel"]["hemolysis_score"]["delta"] is None
    assert second["macrel"]["hemolysis_score"]["child"]["rows"][0]["issues"] == (
        "missing_native_field",
    )
    assert first["hydramp_native"]["amp"] == {"parent": 0.3, "child": 0.8}


def test_attempts_keep_trace_order_and_parent_local_sequence_matches(saved_case):
    attempts = compare(*saved_case)["hydramp_attempts"]
    assert [row["trace_row"] for row in attempts] == list(range(9))
    assert [row["attempt_index"] for row in attempts] == [0] * 3 + [1] * 3 + [2] * 3
    assert [row["parent_source_token"] for row in attempts] == [
        "input-1",
        "input-3",
        "input-4",
    ] * 3
    assert attempts[0]["first_same_sequence_trace_row"] == 0
    assert attempts[1]["first_same_sequence_trace_row"] == 1
    assert attempts[3]["first_same_sequence_trace_row"] == 0
    assert attempts[3]["native_flags"]["duplicate"]
    assert attempts[0]["child_occurrence"] == 1
    assert attempts[3]["child_occurrence"] is None
    assert attempts[6]["native_flags"]["projected_empty"]
    assert attempts[0]["scores"]["amp"] == {"parent": 0.3, "child": 0.8, "delta": 0.5}


def test_duplicate_assessment_rows_remain_ambiguous(saved_case):
    receipt, parents, children = saved_case
    duplicate = replace(children, rows=(*children.rows, children.rows[0]))
    first = compare(receipt, parents, duplicate)["comparisons"][1]
    score = first["macrel"]["amp_score"]
    assert score["delta"] is None
    assert len(score["child"]["rows"]) == 2
    assert all(
        "duplicate_provider_rows" in row["issues"] for row in score["child"]["rows"]
    )


def test_rejects_swapped_parent_bindings_for_identical_sequence_text(saved_case):
    tokens = ["input-3", "input-2", "input-1", "input-4", "input-5"]
    with pytest.raises(ValueError, match="Source proposal differs for parent input-0"):
        compare(*saved_case, tokens=tokens)


def test_rejects_assessment_from_a_different_bundle_or_analogue_receipt(saved_case):
    receipt, parents, children = saved_case
    with pytest.raises(ValueError, match="same Macrel bundle"):
        compare(
            receipt,
            parents,
            replace(
                children, provenance=replace(children.provenance, bundle_id="other")
            ),
        )
    with pytest.raises(ValueError, match="inputs differ from the analogue receipt"):
        compare(replace(receipt, snapshot_id="different"), parents, children)


def test_keeps_native_no_hits_when_macrel_had_no_inputs(saved_case):
    receipt, parents, children = saved_case
    trace = receipt.original_trace
    no_hit = replace(
        receipt,
        original_trace={
            **trace,
            "amp": [0.1] * 9,
            "improves": [False] * 9,
            "duplicate": [False] * 9,
            "retained": [False] * 9,
            "results": [{**row, "candidates": []} for row in trace["results"]],
        },
    )
    provenance = replace(
        children.provenance,
        bundle_id="macrel-1.6.1:unexecuted",
        details={"execution": "not-requested:no-compatible-inputs"},
    )
    empty = replace(children, inputs=(), rows=(), provenance=provenance)
    report = compare(no_hit, parents, empty)
    assert report["attempts"] == 9
    assert report["macrel_bundle_id"] == parents.provenance.bundle_id
    assert report["child_macrel_bundle_id"] is None
    assert report["child_assessment_execution"] == "not-requested:no-compatible-inputs"
    assert report["comparisons"] == []
    assert sum(p["status"] == "no_hit" for p in report["parents"]) == 3
    repeated = report["hydramp_attempts"][3]
    assert repeated["first_same_sequence_trace_row"] == 0
    assert not repeated["native_flags"]["duplicate"]
    assert repeated["child_occurrence"] is None

    with pytest.raises(ValueError, match="same Macrel bundle"):
        compare(receipt, parents, replace(children, rows=(), provenance=provenance))


def relative_inputs(parents, children):
    parent_bytes = parents.to_json().encode()
    child_bytes = children.to_json().encode()
    bindings = {
        "parent_assessment_sha256": sha256(parent_bytes).hexdigest(),
        "child_assessment_sha256": sha256(child_bytes).hexdigest(),
        "parents_by_child": {
            item.token: "input-3" if item.token == "input-2" else "input-1"
            for item in children.inputs
        },
    }
    return parent_bytes, child_bytes, bindings


def test_policy_combines_native_and_parent_relative_evidence(saved_case):
    _, parents, children = saved_case
    parent_bytes, child_bytes, bindings = relative_inputs(parents, children)
    snapshot = prepare_relative_assessments(
        parent_bytes, child_bytes, json.dumps(bindings).encode()
    )
    assert snapshot.inputs == children.inputs
    native, relative = snapshot.runs
    assert native.rows == children.rows
    assert relative.rows[1].values == {
        "amp_score_delta": 0.25,
        "hemolysis_score_delta": 0.25,
    }
    assert relative.rows[2].values == {"amp_score_delta": -0.25}
    assert relative.views["input-2"]["correspondence"]["parent_token"] == "input-3"
    policy = {
        "purpose": "Review a native score with a separate gain check",
        "checks": {
            "absolute": {
                "run": native.run_id,
                "output": "amp_score",
                "operator": ">=",
                "threshold": 0.5,
            },
            "gain": {
                "run": relative.run_id,
                "output": "amp_score_delta",
                "operator": ">",
                "threshold": 0.0,
            },
            "hemolysis": {
                "run": relative.run_id,
                "output": "hemolysis_score_delta",
                "operator": "<=",
                "threshold": 0.0,
            },
        },
        "select_when": [{"absolute": "met", "gain": "met"}],
    }
    report = select_assessments(snapshot, policy=policy)
    assert report.selected == ("input-1",)
    assert report.candidates[2]["checks"]["hemolysis"]["outcome"] == "unresolved"
    replay = SelectionReport.from_json(report.to_json()).replay(
        AssessmentSet.from_json(snapshot.to_json())
    )
    assert replay.to_json() == report.to_json()


def test_relative_bindings_reject_stale_sources_and_conflicting_ancestry(saved_case):
    _, parents, children = saved_case
    parent_bytes, child_bytes, bindings = relative_inputs(parents, children)
    bindings["parent_assessment_sha256"] = "0" * 64
    with pytest.raises(ValueError, match="different saved assessments"):
        prepare_relative_assessments(
            parent_bytes, child_bytes, json.dumps(bindings).encode()
        )

    first, *rest = children.inputs
    traced = replace(
        first,
        proposal=replace(
            first.proposal,
            context={
                "saved_hydramp_decoded_view": {"baseline_parent_token": "input-3"}
            },
        ),
    )
    parent_bytes, child_bytes, bindings = relative_inputs(
        parents, replace(children, inputs=(traced, *rest))
    )
    with pytest.raises(ValueError, match="contradicts the saved ancestry"):
        prepare_relative_assessments(
            parent_bytes, child_bytes, json.dumps(bindings).encode()
        )
