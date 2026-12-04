"""Check that planning preserves the exact occurrence selected by the caller."""

import json
from dataclasses import replace

import pytest

from devtools.design_round import prepare_round, verify_round
from peptidemt import (
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    Provenance,
    ProviderRow,
    SequenceRecord,
    prepare_sequences,
    select_assessments,
)
from peptidemt._data import decode


@pytest.fixture
def selected_case():
    inputs = prepare_sequences(
        (
            SequenceRecord("ACD", context={"parent": "first"}),
            SequenceRecord("ACD", context={"parent": "second"}),
            SequenceRecord("WAK"),
        )
    )
    profile = AssessmentProfile(
        "control", (OutputDefinition("score", "score", "Control"),)
    )
    run = AssessmentRun(
        "saved",
        profile.profile_id,
        tuple(
            ProviderRow(item.token, {"score": score})
            for item, score in zip(inputs, (0.9, 0.8, 0.2), strict=True)
        ),
        Provenance("invented", "invented", "controlled-fixture"),
        views={item.token: {"sequence": item.proposal.sequence} for item in inputs},
    )
    assessment = AssessmentSet("saved-control", inputs, (profile,), (run,))
    policy = {
        "purpose": "Choose technical follow-up controls",
        "checks": {
            "score": {
                "run": "saved",
                "output": "score",
                "operator": ">",
                "threshold": 0.5,
            }
        },
        "select_when": [{"score": "met"}],
    }
    return assessment, policy


def _prepare(assessment, selection, requests):
    return prepare_round(
        assessment.to_json().encode(),
        selection.to_json().encode(),
        json.dumps(requests).encode(),
    )


def test_requests_preserve_order_and_distinct_parents_for_identical_strings(
    selected_case,
):
    assessment, policy = selected_case
    selection = select_assessments(assessment, policy=policy)
    draft = _prepare(
        assessment,
        selection,
        [
            {"token": "input-1", "action": "redesign", "reason": "Seed for redesign"},
            {
                "token": "input-0",
                "action": "assess",
                "reason": "Need additional evidence",
            },
        ],
    )
    assert draft["selected"] == ("input-0", "input-1")
    second, first = draft["actions"]
    assert [second["action"], first["action"]] == ["redesign", "assess"]
    assert [
        second["source_occurrence"]["index"],
        first["source_occurrence"]["index"],
    ] == [1, 0]
    assert (
        decode(second["source_occurrence"]["proposal"])["context"]["parent"] == "second"
    )
    assert (
        decode(first["source_occurrence"]["proposal"])["context"]["parent"] == "first"
    )
    assert decode(second["selection_evidence"])["checks"]["score"]["value"] == 0.8


def test_rejects_actions_for_unselected_occurrences_or_changed_evidence(selected_case):
    assessment, policy = selected_case
    selection = select_assessments(assessment, policy=policy)
    with pytest.raises(ValueError, match="does not match the verified selection"):
        _prepare(
            assessment,
            selection,
            [{"token": "input-2", "action": "assess", "reason": "Control"}],
        )
    with pytest.raises(ValueError, match="snapshot does not match"):
        _prepare(replace(assessment, details={"changed": True}), selection, [])


def test_empty_selection_can_yield_an_empty_draft(selected_case):
    assessment, policy = selected_case
    policy["checks"]["score"]["threshold"] = 1
    selection = select_assessments(assessment, policy=policy)
    draft = _prepare(assessment, selection, [])
    assert not draft["selected"]
    assert draft["actions"] == []


@pytest.fixture
def draft_and_sources(selected_case):
    assessment, policy = selected_case
    selection = select_assessments(assessment, policy=policy)
    sources = (
        assessment.to_json().encode(),
        selection.to_json().encode(),
        json.dumps(
            [
                {
                    "token": "input-0",
                    "action": "assess",
                    "reason": "Review the evidence",
                },
                {
                    "token": "input-1",
                    "action": "redesign",
                    "reason": "Review the parent",
                },
            ]
        ).encode(),
    )
    return prepare_round(*sources), sources


def test_saved_draft_can_be_verified_after_json_reformatting(draft_and_sources):
    draft, sources = draft_and_sources
    reformatted = json.dumps(draft, separators=(",", ":"), sort_keys=True)
    assert verify_round(*sources, reformatted.encode()) == draft


@pytest.mark.parametrize(
    "path, value",
    [
        (("actions", 0, "reason"), "A different request"),
        (("actions", 0, "source_occurrence", "index"), False),
        (("actions", 0, "source_occurrence", "proposal", "mapping", "sequence"), "WAK"),
        (("actions", 0, "selection_evidence"), {}),
    ],
)
def test_verification_rejects_changed_actions_or_evidence(
    draft_and_sources, path, value
):
    draft, sources = draft_and_sources
    field = draft
    for part in path[:-1]:
        field = field[part]
    field[path[-1]] = value
    with pytest.raises(ValueError, match="Saved draft differs"):
        verify_round(*sources, json.dumps(draft).encode())


def test_verification_checks_the_original_requests_and_action_order(draft_and_sources):
    draft, (assessment, selection, requests) = draft_and_sources
    with pytest.raises(ValueError, match="Saved draft differs"):
        verify_round(assessment, selection, requests + b" ", json.dumps(draft).encode())

    draft["actions"].reverse()
    with pytest.raises(ValueError, match="Saved draft differs"):
        verify_round(assessment, selection, requests, json.dumps(draft).encode())
