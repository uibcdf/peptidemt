"""Exercise the installed-facing contract with invented assessment data."""

import json

import pytest

from peptidemt import (
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    Provenance,
    ProviderRow,
    SequenceRecord,
    prepare_round,
    prepare_sequences,
    review_round,
    select_assessments,
    verify_round,
)
from peptidemt._data import decode


def _sources(*, empty=False):
    inputs = prepare_sequences(
        [
            SequenceRecord("ACD", context={"parent": "first"}),
            "ACD",
            SequenceRecord(None),
        ]
    )
    profile = AssessmentProfile(
        "control", (OutputDefinition("score", "score", "Score"),)
    )
    run = AssessmentRun(
        "saved",
        profile.profile_id,
        (
            ProviderRow("input-0", {"score": 0.8}),
            ProviderRow("input-1", {"score": 0.7}),
        ),
        Provenance("invented", "invented", "controlled-fixture"),
        views={item.token: {"sequence": item.proposal.sequence} for item in inputs[:2]},
    )
    assessment = AssessmentSet("control", inputs, (profile,), (run,))
    policy = {
        "purpose": "Review invented evidence",
        "checks": {
            "score": {
                "run": "saved",
                "output": "score",
                "operator": ">",
                "threshold": 1 if empty else 0.5,
            }
        },
        "select_when": [{"score": "met"}],
    }
    if not empty:
        policy["select_when"].append({"score": "unresolved"})
    report = select_assessments(assessment, policy=policy)
    requests = (
        []
        if empty
        else [
            {
                "token": token,
                "action": "assess",
                "reason": "Review the saved occurrence",
            }
            for token in ("input-1", "input-2", "input-0")
        ]
    )
    return (
        assessment.to_json().encode(),
        report.to_json().encode(),
        json.dumps(requests).encode(),
    )


def test_versioned_round_preserves_incomplete_and_repeated_occurrences():
    sources = _sources()
    draft = prepare_round(*sources)
    assert draft["schema"] == "peptidemt.design_round@1"
    assert draft["selected"] == ["input-0", "input-1", "input-2"]
    origins = [action["source_occurrence"] for action in draft["actions"]]
    assert [item["index"] for item in origins] == [1, 2, 0]
    proposals = [decode(item["proposal"]) for item in origins]
    assert [item["sequence"] for item in proposals] == ["ACD", None, "ACD"]
    assert proposals[-1]["context"]["parent"] == "first"
    assert verify_round(*sources, json.dumps(draft, indent=4).encode()) == draft


@pytest.mark.parametrize("index", [0, 1, 2])
def test_verify_pins_exact_source_bytes(index):
    sources = list(_sources())
    stored = json.dumps(prepare_round(*sources)).encode()
    sources[index] += b"\n"
    with pytest.raises(ValueError, match="Saved draft differs"):
        verify_round(*sources, stored)


def test_verify_checks_schema_and_action_identity():
    sources = _sources()
    draft = prepare_round(*sources)
    draft["actions"][0]["source_occurrence"]["index"] = True
    with pytest.raises(ValueError, match="Saved draft differs"):
        verify_round(*sources, json.dumps(draft).encode())
    draft["schema"] = "peptidemt.design_round@2"
    with pytest.raises(ValueError, match="Unsupported design round schema"):
        verify_round(*sources, json.dumps(draft).encode())


def test_empty_round_can_reopen():
    sources = _sources(empty=True)
    round_data = prepare_round(*sources)
    assert round_data["actions"] == round_data["selected"] == []
    assert verify_round(*sources, json.dumps(round_data).encode()) == round_data


def test_saved_round_review_keeps_policy_bindings_outcomes_and_request_order():
    raw, _, _ = _sources()
    assessment = AssessmentSet.from_json(raw)
    report = select_assessments(
        assessment,
        policy={
            "purpose": "Review an explicit external binding",
            "checks": {"score": {"operator": ">", "threshold": 0.75}},
            "select_when": [{"score": "met"}, {"score": "unresolved"}],
        },
        bindings={"score": {"run": "saved", "output": "score"}},
    )
    requests = [
        {
            "token": "input-2",
            "action": "assess",
            "reason": "Review this missing result",
        },
        {
            "token": "input-0",
            "action": "redesign",
            "reason": "Record a proposed redesign",
        },
    ]
    sources = raw, report.to_json().encode(), json.dumps(requests).encode()
    draft = json.dumps(prepare_round(*sources)).encode()
    review = review_round(*sources, draft)
    assert review["selected"] == ["input-0", "input-2"]
    assert review["checks"]["score"] == {
        "run": "saved",
        "output": "score",
        "operator": ">",
        "threshold": 0.75,
        "provider": "invented",
        "bundle_id": "invented",
        "evidence_kind": "controlled-fixture",
    }
    assert [candidate["sequence"] for candidate in review["candidates"]] == [
        "ACD",
        "ACD",
        None,
    ]
    checks = [candidate["checks"]["score"] for candidate in review["candidates"]]
    assert [check["outcome"] for check in checks] == ["met", "not_met", "unresolved"]
    assert checks[1]["value"] == 0.7
    assert checks[2]["reasons"] == ["missing_provider_row"]
    assert review["actions"] == [
        {"index": index, **item} for index, item in enumerate(requests)
    ]
    assert json.loads(json.dumps(review, allow_nan=False)) == review
    with pytest.raises(ValueError, match="Saved draft differs"):
        review_round(*sources[:2], sources[2] + b"\n", draft)
