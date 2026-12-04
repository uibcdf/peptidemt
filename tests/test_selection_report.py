"""Check saved selection replay with invented numeric assessments."""

import json
import math
from dataclasses import replace

import pytest

from peptidemt import (
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    Provenance,
    ProviderRow,
    SelectionReport,
    prepare_sequences,
    select_assessments,
)


@pytest.fixture
def saved_case():
    inputs = prepare_sequences(("ACD", "WAK"))
    profile = AssessmentProfile(
        "invented", (OutputDefinition("activity", "num", "Invented score"),)
    )
    run = AssessmentRun(
        "run-1",
        profile.profile_id,
        (
            ProviderRow("input-0", {"num": -0.0}),
            ProviderRow("input-1", {"num": float("nan")}),
        ),
        Provenance("invented", "invented", "controlled-fixture"),
        views={item.token: {"sequence": item.proposal.sequence} for item in inputs},
    )
    assessment = AssessmentSet("example", inputs, (profile,), (run,))
    policy = {
        "purpose": "Investigate an unresolved output",
        "checks": {"activity": {"operator": ">=", "threshold": 0.0}},
        "select_when": [{"activity": "unresolved"}],
    }
    bindings = {"activity": {"run": "run-1", "output": "activity"}}
    return assessment, policy, bindings


def test_selection_report_roundtrips_and_replays_exact_native_values(saved_case):
    assessment, policy, bindings = saved_case
    report = select_assessments(assessment, policy=policy, bindings=bindings)
    assert report.selected == ("input-1",)
    saved = report.to_json()
    policy["checks"]["activity"]["threshold"] = 0.25
    bindings["activity"]["run"] = "changed"
    assert report.to_json() == saved

    restored = SelectionReport.from_json(saved)
    assert json.loads(saved)["schema"] == "peptidemt.selection_report@1"
    assert restored.to_json() == saved
    replay = restored.replay(AssessmentSet.from_json(assessment.to_json()))
    assert replay.to_json() == saved
    assert replay.policy_sha256 == report.policy_sha256
    assert replay.bindings_sha256 == report.bindings_sha256
    first, second = (item["checks"]["activity"] for item in replay.candidates)
    assert first["value"].hex() == (-0.0).hex()
    assert math.isnan(second["evidence"][0]["native_value"])
    assert second["reasons"] == ("invalid_numeric_value",)


def test_replay_checks_snapshot_content_even_with_same_snapshot_id(saved_case):
    assessment, policy, bindings = saved_case
    report = select_assessments(assessment, policy=policy, bindings=bindings)
    wrong_snapshot = replace(assessment, details={"changed": True})
    with pytest.raises(ValueError, match="snapshot does not match"):
        report.replay(wrong_snapshot)


def test_saved_selection_and_fingerprints_must_match_its_data(saved_case):
    assessment, policy, bindings = saved_case
    report = select_assessments(assessment, policy=policy, bindings=bindings)
    data = json.loads(report.to_json())
    data["data"]["mapping"]["selected"] = ["input-0"]
    with pytest.raises(ValueError, match="summary contradicts"):
        SelectionReport.from_json(json.dumps(data))

    data = json.loads(report.to_json())
    data["data"]["mapping"]["bindings_sha256"] = "0" * 64
    with pytest.raises(ValueError, match="summary contradicts"):
        SelectionReport.from_json(json.dumps(data))


def test_readback_and_source_verification_have_separate_checks(saved_case):
    assessment, policy, bindings = saved_case
    report = select_assessments(assessment, policy=policy, bindings=bindings)
    data = json.loads(report.to_json())
    candidate = data["data"]["mapping"]["candidates"][1]["mapping"]
    candidate["checks"]["mapping"]["activity"]["mapping"]["reasons"] = ["different"]
    saved_report = SelectionReport.from_json(json.dumps(data))
    with pytest.raises(ValueError, match="differs from the saved report"):
        saved_report.replay(assessment)


def test_boolean_equality_requires_the_declared_type_and_report_version(saved_case):
    assessment, policy, bindings = saved_case
    policy["checks"]["activity"] = {"equals": False}
    with pytest.raises(ValueError, match="declared boolean output"):
        select_assessments(assessment, policy=policy, bindings=bindings)
    (profile,) = assessment.profiles
    (run,) = assessment.runs
    assessment = replace(
        assessment,
        profiles=(
            replace(
                profile,
                outputs=(
                    OutputDefinition(
                        "activity", "num", "Invented flag", kind="boolean"
                    ),
                ),
            ),
        ),
        runs=(
            replace(
                run,
                rows=(
                    ProviderRow("input-0", {"num": False}),
                    ProviderRow("input-1", {"num": 0}),
                ),
            ),
        ),
    )
    policy["select_when"] = [{"activity": "met"}]
    report = select_assessments(assessment, policy=policy, bindings=bindings)
    assert report.selected == ("input-0",)
    assert report.candidates[1]["checks"]["activity"]["reasons"] == (
        "invalid_boolean_value",
    )
    saved = json.loads(report.to_json())
    assert saved["schema"] == "peptidemt.selection_report@2"
    saved["schema"] = "peptidemt.selection_report@1"
    with pytest.raises(ValueError, match="schema does not match"):
        SelectionReport.from_json(json.dumps(saved))
    policy["checks"]["activity"] = {"equals": 0}
    with pytest.raises(ValueError, match="needs a boolean equality value"):
        select_assessments(assessment, policy=policy, bindings=bindings)
