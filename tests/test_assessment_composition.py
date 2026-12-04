"""Composition checks on invented saved runs and partial outputs."""

from dataclasses import replace

import pytest

from peptidemt import (
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    Provenance,
    ProviderRow,
    SequenceRecord,
    compose_assessments,
    prepare_sequences,
    select_assessments,
)


@pytest.fixture
def sources():
    inputs = prepare_sequences(
        [SequenceRecord("ACD", context={"parent": True}), "ACD", SequenceRecord(None)]
    )
    provenance = Provenance("invented", "fixture", "controlled-fixture")
    first = AssessmentProfile(
        "first", (OutputDefinition("score", "raw", "First score"),)
    )
    second = AssessmentProfile(
        "second", (OutputDefinition("score", "raw", "Second score"),), version=2
    )
    first_run = AssessmentRun(
        "first-run",
        "first",
        (ProviderRow("input-0", {"raw": 0.8}),),
        provenance,
        views={"input-0": {"sequence": "ACD"}},
        requested_tokens=("input-0",),
    )
    second_run = AssessmentRun(
        "second-run",
        "second",
        (ProviderRow("input-0", {"raw": 0.2}),),
        provenance,
        views={"input-0": {"sequence": "ACD", "context": "different view"}},
        failures={"input-1": "controlled failure"},
        details={
            "output_status": {
                "input-2": {"score": {"status": "unsupported", "reason": "incomplete"}}
            }
        },
    )
    return (
        AssessmentSet(
            "one", inputs, (first,), (first_run, replace(first_run, run_id="omitted"))
        ),
        AssessmentSet(
            "two", inputs, (second,), (second_run,), {"configured_method": "control"}
        ),
    )


def test_compose_keeps_selected_runs_views_and_policy_bindings(sources):
    first, second = sources
    combined = compose_assessments(
        [(first, ["first-run"]), (second, ["second-run"])], snapshot_id="both"
    )
    assert combined.inputs == first.inputs
    assert combined.runs == (first.runs[0], second.runs[0])
    assert combined.profiles == first.profiles + second.profiles
    assert (
        "second-run",
        "input-1",
        None,
        "reported_failure:controlled failure",
    ) in combined.findings
    assert combined.details["composition"][1]["details"] == second.details
    assert AssessmentSet.from_json(combined.to_json()).to_json() == combined.to_json()
    policy = {
        "purpose": "Review tests",
        "checks": {"score": {"operator": ">", "threshold": 0.5}},
        "select_when": [{"score": "met"}],
    }
    selections = [
        select_assessments(
            combined,
            policy=policy,
            bindings={"score": {"run": run.run_id, "output": "score"}},
        )
        for run in combined.runs
    ]
    assert selections[0].selected == ("input-0",) and selections[1].selected == ()


def test_refuses_equal_sequence_with_different_context(sources):
    first, second = sources
    original = second.inputs[0]
    changed = replace(
        original, proposal=replace(original.proposal, context={"parent": 1})
    )
    other = replace(second, inputs=(changed, *second.inputs[1:]))
    with pytest.raises(ValueError, match="different ordered candidate pools"):
        compose_assessments(
            [(first, ["first-run"]), (other, ["second-run"])], snapshot_id="both"
        )


def test_refuses_conflicting_profiles_and_does_not_fill_missing_definitions(sources):
    first, _ = sources
    absent = replace(first, snapshot_id="absent", profiles=())
    kept = compose_assessments([(absent, ["omitted"])], snapshot_id="kept")
    assert (
        kept.profiles == ()
        and ("omitted", None, None, "unavailable_profile") in kept.findings
    )
    with pytest.raises(ValueError, match="Conflicting assessment profile"):
        compose_assessments(
            [(first, ["first-run"]), (absent, ["omitted"])], snapshot_id="both"
        )


@pytest.mark.parametrize(
    "ids, diagnostic",
    [
        ([], "at least one run"),
        (["absent"], "Unknown run"),
        (["first-run", "first-run"], "Duplicate selected run"),
    ],
)
def test_explicit_run_selection_refuses_invalid_ids(sources, ids, diagnostic):
    with pytest.raises(ValueError, match=diagnostic):
        compose_assessments([(sources[0], ids)], snapshot_id="both")
