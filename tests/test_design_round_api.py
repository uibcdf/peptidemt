"""Exercise the installed-facing contract with invented assessment data."""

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
    prepare_manual_round,
    prepare_round,
    prepare_sequences,
    review_assessments,
    review_round,
    select_assessments,
    verify_round,
)
from peptidemt._data import decode


def _assessment():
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
    return AssessmentSet("control", inputs, (profile,), (run,))


def _sources(*, empty=False, assessment=None):
    if assessment is None:
        assessment = _assessment()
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


def _manual_sources(*, empty=False, assessment=None):
    if assessment is None:
        assessment = _assessment()
    manual = {
        "schema": "peptidemt.manual_selection@1",
        "assessment_sha256": review_assessments(assessment)["assessment_sha256"],
        "purpose": "Investigate the repeated proposal and its missing evidence",
        "selected": [] if empty else ["input-2", "input-1"],
    }
    requests = (
        []
        if empty
        else [
            {"token": "input-1", "action": "assess", "reason": "Inspect the repeat"},
            {"token": "input-2", "action": "redesign", "reason": "Inspect the gap"},
        ]
    )
    return (
        assessment.to_json().encode(),
        json.dumps(manual).encode(),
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
@pytest.mark.parametrize(
    ("sources_factory", "prepare"),
    [(_sources, prepare_round), (_manual_sources, prepare_manual_round)],
)
def test_verify_pins_exact_source_bytes(index, sources_factory, prepare):
    sources = list(sources_factory())
    stored = json.dumps(prepare(*sources)).encode()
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


@pytest.mark.parametrize("empty", [False, True])
def test_manual_round_reopens_with_original_candidates_and_reasons(empty):
    sources = _manual_sources(empty=empty)
    draft = prepare_manual_round(*sources)
    assert draft["schema"] == "peptidemt.manual_design_round@1"
    assert draft["selected"] == ([] if empty else ["input-2", "input-1"])
    raw = json.dumps(draft, indent=4).encode()
    assert verify_round(*sources, raw) == draft

    review = review_round(*sources, raw)
    assert review["selection_mode"] == "manual"
    assert review["selected"] == draft["selected"]
    assert "checks" not in review and "policy_sha256" not in draft
    assert review["runs"]["saved"]["findings"] == [
        {"token": "input-2", "row_index": None, "reason": "missing_provider_row"}
    ]
    assert [item["sequence"] for item in review["candidates"]] == ["ACD", "ACD", None]
    assert review["actions"] == [
        {"index": index, **request}
        for index, request in enumerate(json.loads(sources[2]))
    ]
    if not empty:
        repeat, missing = (action["source_occurrence"] for action in draft["actions"])
        assert repeat["index"] == 1 and decode(repeat["proposal"])["context"] == {}
        assert missing["index"] == 2 and decode(missing["proposal"])["sequence"] is None
        draft["actions"][0]["source_occurrence"]["token"] = "input-0"
        with pytest.raises(ValueError, match="Saved draft differs"):
            verify_round(*sources, json.dumps(draft).encode())


@pytest.mark.parametrize(
    ("key", "value", "message"),
    [
        ("assessment_sha256", "0" * 64, "does not match the manual selection"),
        ("purpose", " ", "State the purpose"),
        ("selected", ["input-1", "input-1"], "duplicate occurrence"),
        ("selected", ["input-9"], "known candidate occurrence"),
        ("selected", ["input-0"], "does not match the verified selection"),
    ],
)
def test_manual_selection_refuses_wrong_scope(key, value, message):
    assessment, manual, requests = _manual_sources()
    choice = {**json.loads(manual), key: value}
    with pytest.raises(ValueError, match=message):
        prepare_manual_round(assessment, json.dumps(choice).encode(), requests)


def test_review_assessments_preserves_partial_and_unmatched_evidence():
    profile = AssessmentProfile(
        "control",
        (
            OutputDefinition("score", "native_score", "Score", numeric_text=True),
            OutputDefinition("extra", "extra", "Conditional result"),
        ),
        version=2,
    )
    run = AssessmentRun(
        "saved",
        profile.profile_id,
        (
            ProviderRow("input-0", {"native_score": "0.8"}),
            ProviderRow("input-1", {"native_score": float("nan")}),
            ProviderRow("unmatched", {"native_score": 0.9}),
        ),
        Provenance("invented", "invented-bundle", "controlled-fixture"),
        views={"input-0": {"sequence": "ACD"}},
        details={
            "output_status": {
                "input-0": {
                    "extra": {"status": "condition_not_met", "reason": "native branch"}
                },
                "input-2": {
                    "score": {"status": "abstained", "reason": "missing sequence"}
                },
            },
        },
    )
    assessment = AssessmentSet(
        "pool",
        prepare_sequences(["ACD", "ACD", SequenceRecord(None)]),
        (profile,),
        (run,),
    )
    saved = assessment.to_json()
    review = review_assessments(AssessmentSet.from_json(saved))

    assert set(review) == {"snapshot_id", "assessment_sha256", "runs", "candidates"}
    assert review["assessment_sha256"] == sha256(saved.encode()).hexdigest()
    assert review["runs"]["saved"]["bundle_id"] == "invented-bundle"
    assert review["runs"]["saved"]["findings"] == [
        {"token": "unmatched", "row_index": 2, "reason": "unknown_provider_token"},
        {"token": "input-2", "row_index": None, "reason": "missing_provider_row"},
    ]
    first, repeated, missing = review["candidates"]
    assert [item["token"] for item in (first, repeated, missing)] == [
        "input-0",
        "input-1",
        "input-2",
    ]
    assert first["sequence"] == repeated["sequence"] == "ACD"
    assert first["runs"]["saved"]["view"] == {"sequence": "ACD"}
    score, extra = first["runs"]["saved"]["outputs"]
    assert score["row_index"] == 0
    assert score["native_value"] == "0.8"
    assert score["value"] == 0.8
    assert not extra["available"]
    assert extra["status"] == "condition_not_met"
    assert extra["status_reason"] == "native branch"
    invalid = repeated["runs"]["saved"]["outputs"][0]
    assert invalid["native_value"] == {"float_hex": "nan"}
    assert invalid["issues"] == ["missing_evaluated_view", "invalid_numeric_value"]
    assert missing["input_issues"] == ["incomplete_sequence"]
    assert missing["runs"]["saved"]["outputs"] == []
    assert missing["runs"]["saved"]["field_status"] == {
        "score": {"status": "abstained", "reason": "missing sequence"}
    }
    assert json.loads(json.dumps(review, allow_nan=False)) == review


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


@pytest.fixture
def annotated_assessment():
    pool = _assessment()
    output = replace(
        pool.profiles[0].outputs[0],
        bindings=(
            {
                "concept": "Marker",
                "relation": "Illustration only",
                "private": "private",
            },
            {"concept": "Other", "relation": {"private": "nested"}},
        ),
        details={"representation": "Recorded category", "raw_record": "private"},
    )
    profile = AssessmentProfile(
        "control",
        (output, OutputDefinition("extra", "extra", "Unused field")),
        version=2,
        details={
            "scope": "Historical note",
            "input_scope": "Reported specimen only",
            "chemistry": "Unresolved",
            "source": "private location",
        },
    )
    other = AssessmentProfile("other", (), details={"scope": "Unrelated run"})
    return replace(
        pool,
        profiles=(other, profile),
        runs=(*pool.runs, replace(pool.runs[0], run_id="another", profile_id="other")),
    )


def test_saved_profile_notes_preserve_declarations_without_copying_private_fields(
    annotated_assessment,
):
    raw = annotated_assessment.to_json()
    pool = AssessmentSet.from_json(raw)
    compact = review_assessments(pool)
    detailed = review_assessments(pool, include_profile_notes=True)
    assert json.loads(json.dumps(detailed, allow_nan=False)) == detailed
    assert "private" not in json.dumps(detailed)
    notes = detailed.pop("profile_notes")
    assert detailed == compact
    assert list(notes) == ["saved", "another"]
    assert notes["saved"] == {
        "profile_id": "control",
        "profile_version": 2,
        "scope": "Historical note",
        "input_scope": "Reported specimen only",
        "chemistry": "Unresolved",
        "outputs": {
            "score": {
                "meaning": "Score",
                "bindings": [
                    {"concept": "Marker", "relation": "Illustration only"},
                    {"concept": "Other"},
                ],
                "representation": "Recorded category",
            },
            "extra": {"meaning": "Unused field", "bindings": []},
        },
    }
    assert notes["another"]["outputs"] == {}
    notes["saved"]["outputs"]["score"]["bindings"][0].clear()
    assert pool.to_json() == raw
    with pytest.raises(TypeError, match="include_profile_notes"):
        review_assessments(pool, include_profile_notes=1)


def test_missing_profile_and_unrecognized_profile_version_are_distinct(
    annotated_assessment,
):
    other, _ = annotated_assessment.profiles
    pool = replace(annotated_assessment, profiles=(replace(other, version=99),))
    review = review_assessments(pool, include_profile_notes=True)
    assert review["profile_notes"]["saved"] is None
    assert review["profile_notes"]["another"]["profile_version"] == 99
    assert review["profile_notes"]["another"]["scope"] == "Unrelated run"
    assert review["runs"]["saved"]["findings"][0]["reason"] == "unavailable_profile"


@pytest.mark.parametrize(
    ("factory", "prepare"),
    [(_sources, prepare_round), (_manual_sources, prepare_manual_round)],
)
def test_round_notes_follow_the_verified_review_scope(
    annotated_assessment, factory, prepare
):
    sources = factory(assessment=annotated_assessment)
    raw = json.dumps(prepare(*sources)).encode()
    compact = review_round(*sources, raw)
    detailed = review_round(*sources, raw, include_profile_notes=True)
    notes = detailed.pop("profile_notes")
    assert detailed == compact
    if factory is _manual_sources:
        assert (
            notes
            == review_assessments(annotated_assessment, include_profile_notes=True)[
                "profile_notes"
            ]
        )
    else:
        assert list(notes) == ["saved"]
        assert list(notes["saved"]["outputs"]) == ["score"]
        assert notes["saved"]["scope"] == "Historical note"
    with pytest.raises(TypeError, match="include_profile_notes"):
        review_round(*sources, raw, include_profile_notes="false")
    with pytest.raises(ValueError, match="Saved draft differs"):
        review_round(*sources[:2], sources[2] + b" ", raw, include_profile_notes=True)


def test_proposal_details_are_optional_and_independent_of_the_saved_inputs():
    proposals = [
        SequenceRecord(
            "ACD",
            header="First",
            source="study A",
            chemistry={"annotations": ["unknown", None]},
            context={"measurements": [0.0, float("nan")]},
            raw_record="private record",
        ),
        SequenceRecord("ACD", header="Second", source="study B"),
    ]
    pool = AssessmentSet("origins", prepare_sequences(proposals))
    compact = review_assessments(pool)
    assert "header" not in compact["candidates"][0]
    detailed = review_assessments(pool, include_proposal_details=True)
    first, second = detailed["candidates"]
    assert first["sequence"] == second["sequence"]
    assert first["header"] == "First" and second["header"] == "Second"
    assert first["source"] == "study A" and second["source"] == "study B"
    assert first["chemistry"] == {"annotations": ["unknown", None]}
    assert first["context"]["measurements"] == [0.0, {"float_hex": "nan"}]
    assert second["chemistry"] == second["context"] == {}
    assert "private record" not in json.dumps(detailed, allow_nan=False)
    assert detailed["assessment_sha256"] == compact["assessment_sha256"]
    first["chemistry"]["annotations"].clear()
    assert pool.inputs[0].proposal.chemistry["annotations"] == ("unknown", None)
    with pytest.raises(TypeError, match="include_proposal_details"):
        review_assessments(pool, include_proposal_details=1)


@pytest.mark.parametrize(
    ("factory", "prepare"),
    [
        (_sources, prepare_round),
        (_manual_sources, prepare_manual_round),
    ],
)
def test_detailed_round_review_rejects_swapped_context(factory, prepare):
    sources = factory()
    raw = json.dumps(prepare(*sources)).encode()
    compact = review_round(*sources, raw)
    assert "context" not in compact["candidates"][0]
    result = review_round(*sources, raw, include_proposal_details=True)
    assert result["round_sha256"] == compact["round_sha256"]
    assert [row["context"] for row in result["candidates"]] == [
        {"parent": "first"},
        {},
        {},
    ]
    with pytest.raises(TypeError, match="include_proposal_details"):
        review_round(*sources, raw, include_proposal_details="false")
    pool = AssessmentSet.from_json(sources[0])
    first, second, third = (item.proposal for item in pool.inputs)
    swapped = replace(pool, inputs=prepare_sequences([second, first, third]))
    with pytest.raises(ValueError, match="Assessment snapshot does not match"):
        review_round(
            swapped.to_json().encode(), *sources[1:], raw, include_proposal_details=True
        )


@pytest.mark.parametrize(
    ("factory", "prepare"),
    [(_sources, prepare_round), (_manual_sources, prepare_manual_round)],
)
def test_recorded_composition_is_optional_in_both_round_reviews(factory, prepare):
    pool = compose_assessments([(_assessment(), ["saved"])], snapshot_id="merged")
    sources = factory(assessment=pool)
    raw = json.dumps(prepare(*sources)).encode()
    compact = review_round(*sources, raw)
    detailed = review_round(*sources, raw, include_composition_sources=True)
    assert detailed.pop("composition_sources") == [
        {
            "snapshot_id": "control",
            "assessment_sha256": sha256(_assessment().to_json().encode()).hexdigest(),
            "run_ids": ["saved"],
        }
    ]
    assert detailed == compact
    with pytest.raises(TypeError, match="include_composition_sources"):
        review_round(*sources, raw, include_composition_sources="false")


def test_check_review_preserves_declared_abstention_without_inventing_a_row():
    profile = AssessmentProfile(
        "marker",
        (
            OutputDefinition("flag", "native_flag", "Flag", kind="boolean"),
            OutputDefinition("score", "native_score", "Score"),
        ),
        version=2,
    )
    status = {"status": "abstained", "reason": "No marker for this view"}
    run = AssessmentRun(
        "saved",
        profile.profile_id,
        (ProviderRow("input-0", {"native_flag": False, "native_score": 0}),),
        Provenance("invented", "invented", "controlled-fixture"),
        views={"input-0": {"sequence": "MAC"}},
        details={"output_status": {"input-1": {"flag": status}}},
        requested_tokens=("input-0", "input-1", "input-2"),
        failures={"input-3": "outside_profile_length_scope"},
    )
    legacy = replace(profile, profile_id="legacy", version=1)
    other = replace(run, run_id="other", profile_id=legacy.profile_id)
    pool = AssessmentSet(
        "markers", prepare_sequences(["MAC"] * 4), (profile, legacy), (run, other)
    )
    policy = {
        "purpose": "Inspect reported and missing fields",
        "checks": {
            "marker": {"equals": False},
            "zero": {"operator": ">=", "threshold": 0},
            "legacy": {"equals": False},
        },
        "select_when": [{"marker": "met", "zero": "met"}],
    }
    report = select_assessments(
        pool,
        policy=policy,
        bindings={
            "marker": {"run": "saved", "output": "flag"},
            "zero": {"run": "saved", "output": "score"},
            "legacy": {"run": "other", "output": "flag"},
        },
    )
    files = pool.to_json().encode(), report.to_json().encode(), b"[]"
    review = review_round(*files, json.dumps(prepare_round(*files)).encode())
    assert review["selected"] == ["input-0"]
    first, abstained, absent, excluded = review["candidates"]
    assert first["input_issues_scope"] == "macrel_increment_1"
    assert first["input_issues"] == ["sequence_changing_native_preprocessing"]
    assert first["checks"]["marker"]["value"] is False
    assert first["checks"]["zero"]["value"] == 0
    assert first["checks"]["marker"]["evaluated_sequence"] == "MAC"
    for row in (abstained, absent):
        check = row["checks"]["marker"]
        assert check["outcome"] == "unresolved"
        assert check["reasons"] == ["missing_provider_row"]
        assert check["evidence"] == []
    assert abstained["checks"]["marker"]["field_status"] == status
    assert "field_status" not in absent["checks"]["marker"]
    assert "field_status" not in abstained["checks"]["zero"]
    assert "field_status" not in abstained["checks"]["legacy"]
    assert excluded["checks"]["marker"]["requested"] is False
    assert excluded["checks"]["marker"]["failure"] == "outside_profile_length_scope"
    before = review_assessments(pool)["candidates"]
    assert before[0]["input_issues_scope"] == first["input_issues_scope"]
    assert before[0]["runs"]["saved"]["requested"] is True
    assert before[3]["runs"]["saved"]["failure"] == "outside_profile_length_scope"
    assert json.loads(json.dumps(review, allow_nan=False)) == review
