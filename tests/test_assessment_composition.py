"""Composition checks on invented saved runs and partial outputs."""

import json
from dataclasses import replace
from hashlib import sha256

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
    review_assessments,
    select_assessments,
    verify_assessment_composition,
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
    with pytest.raises(ValueError, match="different ordered candidate pools") as exc:
        compose_assessments(
            [(first, ["first-run"]), (other, ["second-run"])], snapshot_id="both"
        )
    assert "Source 2 first differs from source 1 at input-0 (context)" in str(exc.value)
    assert type(exc.value)(*exc.value.args).args == exc.value.args


def test_reports_only_first_different_occurrence_and_public_field_names(sources):
    first, second = sources
    proposals = [item.proposal for item in second.inputs]
    proposals[1] = replace(
        proposals[1],
        header="private header",
        source="private path",
        context={"private key": ["private value"]},
        raw_record="private record",
    )
    proposals[2] = SequenceRecord("private sequence")
    other = replace(
        second, snapshot_id="private snapshot", inputs=prepare_sequences(proposals)
    )
    pairs = iter(
        [(first, ["first-run"]), (first, ["omitted"]), (other, ["second-run"])]
    )
    with pytest.raises(ValueError) as exc:
        compose_assessments(pairs, snapshot_id="both")
    message = str(exc.value)
    assert "Source 3 first differs from source 1 at input-1" in message
    assert "(header, context, source, raw_record)" in message
    assert "private" not in message and "input-2" not in message


def test_mismatch_preserves_signed_zero_and_distinguishes_missing_from_empty(sources):
    first, _ = sources
    left = SequenceRecord(None, chemistry={"note": [0.0]})
    right = SequenceRecord("", chemistry={"note": [-0.0]})
    a, b = (
        replace(first, inputs=prepare_sequences([proposal]))
        for proposal in (left, right)
    )
    with pytest.raises(ValueError, match=r"input-0 \(sequence, chemistry\)"):
        compose_assessments([(a, ["first-run"]), (b, ["omitted"])], snapshot_id="both")


@pytest.mark.parametrize(
    ("count", "difference"), [(2, "missing input"), (4, "extra input")]
)
def test_reports_first_missing_or_extra_occurrence(sources, count, difference):
    first, _ = sources
    proposals = [item.proposal for item in first.inputs] + [SequenceRecord(None)]
    other = replace(first, inputs=prepare_sequences(proposals[:count]))
    with pytest.raises(ValueError) as exc:
        compose_assessments(
            [(first, ["first-run"]), (other, ["omitted"])], snapshot_id="both"
        )
    assert f"input-{min(count, 3)} ({difference})" in str(exc.value)
    assert f"{count} in source 2 and 3 in source 1" in str(exc.value)


def test_review_shows_only_selected_run_origins_on_request(sources):
    first, second = sources
    second = replace(
        second, snapshot_id=first.snapshot_id, details={"private": "private details"}
    )
    pairs = [(first, ["omitted", "first-run"]), (second, ["second-run"])]
    saved = compose_assessments(pairs, snapshot_id="both").to_json()
    combined = AssessmentSet.from_json(saved)
    assert "composition_sources" not in review_assessments(
        combined, include_proposal_details=True
    )
    review = review_assessments(combined, include_composition_sources=True)
    assert review["composition_sources"] == [
        {
            "snapshot_id": source.snapshot_id,
            "assessment_sha256": sha256(source.to_json().encode()).hexdigest(),
            "run_ids": run_ids,
        }
        for source, run_ids in pairs
    ]
    assert "private" not in json.dumps(review, allow_nan=False)
    assert "context" not in review["candidates"][0]
    review["composition_sources"][0]["run_ids"].clear()
    assert combined.to_json() == saved
    assert (
        review_assessments(first, include_composition_sources=True)[
            "composition_sources"
        ]
        == []
    )
    with pytest.raises(TypeError, match="include_composition_sources"):
        review_assessments(combined, include_composition_sources=1)


def test_review_never_assigns_inconsistent_source_declarations_to_runs(sources):
    first, second = sources
    combined = compose_assessments(
        [(first, ["first-run"]), (second, ["second-run"])], snapshot_id="both"
    )
    a, b = combined.details["composition"]
    for invalid in (
        None,
        [],
        ["private"],
        [a],
        [b, a],
        [a, a],
        [a, {**b, "assessment_sha256": "private"}],
        [a, {**b, "snapshot_id": "both"}],
        [a, {**b, "run_ids": "second-run"}],
    ):
        pool = replace(combined, details={"composition": invalid})
        review = review_assessments(pool, include_composition_sources=True)
        assert review["composition_sources"] is None
        assert "private" not in json.dumps(review)


@pytest.fixture
def composition(sources):
    first, second = sources
    pairs = [(first, ["first-run"]), (second, ["second-run"])]
    return compose_assessments(pairs, snapshot_id="both"), pairs


def test_verify_rebuilds_from_explicit_runs_and_distinguishes_file_bytes(composition):
    combined, pairs = composition
    raw = combined.to_json().encode()
    verified = verify_assessment_composition(raw, iter(pairs), snapshot_id="both")
    assert verified.to_json().encode() == raw
    assert verified.runs[1] is pairs[1][0].runs[0]
    reformatted = raw + b"\n"
    with pytest.raises(ValueError, match="serialized representation"):
        verify_assessment_composition(reformatted, pairs, snapshot_id="both")
    opened = AssessmentSet.from_json(reformatted)
    restored = verify_assessment_composition(opened, pairs, snapshot_id="both")
    assert restored is not opened and restored.to_json() == opened.to_json()
    with pytest.raises(TypeError, match="AssessmentSet or bytes"):
        verify_assessment_composition("file.json", pairs, snapshot_id="both")


def test_verify_uses_independent_snapshot_and_run_order(sources):
    first, second = sources
    same_name = replace(second, snapshot_id=first.snapshot_id)
    pairs = [(first, ["omitted", "first-run"]), (same_name, ["second-run"])]
    combined = compose_assessments(pairs, snapshot_id="both")
    verify_assessment_composition(combined, pairs, snapshot_id="both")
    with pytest.raises(ValueError, match="snapshot_id"):
        verify_assessment_composition(combined, pairs, snapshot_id="another")
    with pytest.raises(ValueError, match=r"source 1 \(run_ids\)"):
        verify_assessment_composition(combined, reversed(pairs), snapshot_id="both")
    reordered = [(first, ["first-run", "omitted"]), pairs[1]]
    with pytest.raises(ValueError, match=r"source 1 \(run_ids\)"):
        verify_assessment_composition(combined, reordered, snapshot_id="both")


def test_verify_checks_complete_source_even_when_selected_runs_are_unchanged(
    composition,
):
    combined, pairs = composition
    first, ids = pairs[0]
    selected, omitted = first.runs
    changed = replace(
        first, runs=(selected, replace(omitted, details={"private": True}))
    )
    with pytest.raises(ValueError, match=r"source 1 \(assessment_sha256\)") as exc:
        verify_assessment_composition(
            combined, [(changed, ids), pairs[1]], snapshot_id="both"
        )
    assert "private" not in str(exc.value)
    assert type(exc.value)(*exc.value.args).args == exc.value.args


def test_verify_checks_saved_data_even_with_unchanged_source_references(composition):
    combined, pairs = composition
    first, second = combined.runs
    item = combined.inputs[0]
    changed = replace(item, proposal=replace(item.proposal, context={"parent": 1}))
    for field, changes in (
        ("inputs[0]", {"inputs": (changed, *combined.inputs[1:])}),
        ("profiles[0]", {"profiles": combined.profiles[::-1]}),
        ("runs[0]", {"runs": (replace(first, rows=()), second)}),
        ("runs[1]", {"runs": (first, replace(second, failures={}))}),
        ("details", {"details": {**combined.details, "private": "private"}}),
    ):
        edited = replace(combined, **changes)
        with pytest.raises(ValueError) as exc:
            verify_assessment_composition(
                edited.to_json().encode(), pairs, snapshot_id="both"
            )
        assert field in str(exc.value) and "private" not in str(exc.value)


def test_verify_rejects_forged_and_missing_origins(composition):
    combined, pairs = composition
    a, b = combined.details["composition"]
    for origins, location in (
        ([a], "composition sources"),
        ([a, "private"], "source 2"),
        ([a, {**b, "assessment_sha256": "0" * 64}], "source 2 (assessment_sha256)"),
        ([a, {**b, "details": {"private": True}}], "source 2 (details)"),
    ):
        edited = replace(combined, details={"composition": origins})
        with pytest.raises(ValueError) as exc:
            verify_assessment_composition(edited, pairs, snapshot_id="both")
        assert location in str(exc.value) and "private" not in str(exc.value)


@pytest.mark.parametrize("raw", [b"\xff", b'{"private":0,"private":1}', b"{}"])
def test_verify_refuses_malformed_file_without_echoing_it(composition, raw):
    _, pairs = composition
    with pytest.raises(ValueError, match="assessment document") as exc:
        verify_assessment_composition(raw, pairs, snapshot_id="both")
    assert "private" not in str(exc.value)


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
