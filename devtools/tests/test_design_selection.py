"""Exercise user policy choices with fictional saved numeric outputs."""

import json
import sys
from dataclasses import replace
from hashlib import sha256

import pytest

from devtools.design_selection import main, screen
from peptidemt import (
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    Provenance,
    ProviderRow,
    ResultSet,
    SelectionReport,
    import_macrel_assessments,
    prepare_sequences,
)


@pytest.fixture
def assessment():
    inputs = prepare_sequences(("ACD", "WAK", "GVK", "FKW", "QSA"))
    profile = AssessmentProfile(
        "invented",
        (
            OutputDefinition("activity", "a", "Invented activity output"),
            OutputDefinition("liability", "b", "Invented liability output"),
        ),
    )
    run = AssessmentRun(
        "invented-run",
        profile.profile_id,
        (
            ProviderRow("input-0", {"a": 0.75, "b": 0.25}),
            ProviderRow("input-1", {"a": 0.9}),
            ProviderRow("input-2", {"a": 0.3, "b": 0.1}),
            ProviderRow("input-4", {"a": 0.95, "b": 0.05}),
            ProviderRow("input-4", {"a": 0.95, "b": 0.05}),
        ),
        Provenance("invented", "invented", "controlled-fixture"),
        views={item.token: {"sequence": item.proposal.sequence} for item in inputs},
        failures={"input-3": "invented failure"},
    )
    return (
        AssessmentSet("invented-review", inputs, (profile,), (run,)).to_json().encode()
    )


@pytest.fixture
def policy():
    return {
        "purpose": "Both invented checks required",
        "checks": {
            "activity": {
                "run": "invented-run",
                "output": "activity",
                "operator": ">=",
                "threshold": 0.75,
            },
            "liability": {
                "run": "invented-run",
                "output": "liability",
                "operator": "<=",
                "threshold": 0.25,
            },
        },
        "select_when": [{"activity": "met", "liability": "met"}],
    }


def _apply(assessment, policy):
    return screen(assessment, json.dumps(policy).encode())


def _separate_policy(policy):
    checks = {
        name: {key: check[key] for key in ("operator", "threshold")}
        for name, check in policy["checks"].items()
    }
    bindings = {
        name: {key: check[key] for key in ("run", "output")}
        for name, check in policy["checks"].items()
    }
    return {**policy, "checks": checks}, bindings


@pytest.mark.parametrize("separate_bindings", [False, True])
def test_cli_can_emit_a_replayable_selection_report(
    assessment, policy, separate_bindings, tmp_path, monkeypatch, capsys
):
    assessment_path = tmp_path / "assessment.json"
    assessment_path.write_bytes(assessment)
    policy_path = tmp_path / "policy.json"
    arguments = [
        "design_selection",
        str(assessment_path),
        str(policy_path),
        "--selection-report",
    ]
    if separate_bindings:
        policy, bindings = _separate_policy(policy)
        binding_path = tmp_path / "bindings.json"
        binding_path.write_text(json.dumps(bindings))
        arguments.extend(("--bindings", str(binding_path)))
    policy_path.write_text(json.dumps(policy))
    monkeypatch.setattr(sys, "argv", arguments)

    main()

    stored = SelectionReport.from_json(capsys.readouterr().out)
    assert stored.selected == ("input-0",)
    assert (
        stored.replay(AssessmentSet.from_json(assessment)).to_json() == stored.to_json()
    )


def test_same_policy_can_bind_to_two_different_runs(assessment, policy):
    portable, bindings = _separate_policy(policy)
    policy_bytes = json.dumps(portable).encode()
    binding_bytes = json.dumps(bindings).encode()
    original = _apply(assessment, policy)
    first = screen(assessment, policy_bytes, bindings_bytes=binding_bytes)
    assert "bindings" not in original and "bindings_sha256" not in original
    assert first["candidates"] == original["candidates"]
    assert first["bindings"] == bindings
    assert first["bindings_sha256"] == sha256(binding_bytes).hexdigest()

    snapshot = AssessmentSet.from_json(assessment)
    new_run = replace(snapshot.runs[0], run_id="different-run")
    second_assessment = replace(snapshot, runs=(new_run,)).to_json().encode()
    for binding in bindings.values():
        binding["run"] = new_run.run_id
    second = screen(
        second_assessment, policy_bytes, bindings_bytes=json.dumps(bindings).encode()
    )
    assert first["selected"] == second["selected"] == ["input-0"]
    assert first["candidates"] == second["candidates"]
    assert first["policy_sha256"] == second["policy_sha256"]
    assert first["bindings_sha256"] != second["bindings_sha256"]
    assert first["assessment_sha256"] != second["assessment_sha256"]


@pytest.mark.parametrize(
    "problem, message",
    (
        ("missing", "exactly the named checks"),
        ("extra", "exactly the named checks"),
        ("unknown_run", "unknown assessment run"),
        ("unknown_output", "declared numeric output"),
        ("mixed", "needs only operator and threshold"),
    ),
)
def test_invalid_external_bindings_fail_explicitly(
    assessment, policy, problem, message
):
    portable, bindings = _separate_policy(policy)
    if problem == "missing":
        del bindings["activity"]
    elif problem == "extra":
        bindings["typo"] = bindings["activity"]
    elif problem == "unknown_run":
        bindings["activity"]["run"] = "typo"
    elif problem == "unknown_output":
        bindings["activity"]["output"] = "typo"
    else:
        portable["checks"]["activity"]["run"] = "invented-run"
    with pytest.raises(ValueError, match=message):
        screen(
            assessment,
            json.dumps(portable).encode(),
            bindings_bytes=json.dumps(bindings).encode(),
        )


def test_user_purpose_changes_selection_without_changing_checks(assessment, policy):
    joint = _apply(assessment, policy)
    investigation = _apply(
        assessment,
        {
            **policy,
            "purpose": "Investigate missing liability evidence",
            "select_when": [{"activity": "met", "liability": "unresolved"}],
        },
    )
    assert joint["selected"] == ["input-0"]
    assert investigation["selected"] == ["input-1"]
    assert [item["checks"] for item in joint["candidates"]] == [
        item["checks"] for item in investigation["candidates"]
    ]
    assert (
        joint["assessment_sha256"]
        == investigation["assessment_sha256"]
        == sha256(assessment).hexdigest()
    )
    assert joint["policy_sha256"] != investigation["policy_sha256"]


def test_alternatives_keep_input_order_and_duplicate_evidence(assessment, policy):
    policy["select_when"].append({"activity": "not_met", "liability": "met"})
    report = _apply(assessment, policy)
    assert report["selected"] == ["input-0", "input-2"]
    failed = report["candidates"][3]["checks"]["activity"]
    assert failed["outcome"] == "unresolved"
    assert failed["reasons"] == ["reported_failure:invented failure"]
    duplicate = report["candidates"][4]["checks"]["activity"]
    assert duplicate["outcome"] == "unresolved"
    assert "duplicate_provider_rows" in duplicate["reasons"]
    assert [row["row_index"] for row in duplicate["evidence"]] == [3, 4]


def test_stricter_policy_can_return_empty_selection(assessment, policy):
    policy["checks"]["liability"]["threshold"] = 0.0
    result = _apply(assessment, policy)
    assert result["selected"] == []
    assert len(result["candidates"]) == 5


def test_skipped_legacy_reason_stays_scoped_to_its_run():
    inputs = prepare_sequences(("MKT",))
    provenance = Provenance("invented", "invented", "controlled-fixture")
    snapshot = import_macrel_assessments(ResultSet("legacy", inputs, (), provenance))
    profile = AssessmentProfile(
        "other", (OutputDefinition("score", "score", "Independent invented output"),)
    )
    run = AssessmentRun(
        "other-run",
        profile.profile_id,
        (ProviderRow("input-0", {"score": 0.9}),),
        provenance,
        views={"input-0": {"sequence": "MKT"}},
    )
    snapshot = replace(
        snapshot, profiles=(*snapshot.profiles, profile), runs=(*snapshot.runs, run)
    )
    policy = {
        "purpose": "Review an invention with one available assessment",
        "checks": {
            "legacy": {
                "run": "legacy",
                "output": "amp_score",
                "operator": ">",
                "threshold": 0.5,
            },
            "other": {
                "run": "other-run",
                "output": "score",
                "operator": ">",
                "threshold": 0.5,
            },
        },
        "select_when": [{"legacy": "unresolved", "other": "met"}],
    }
    report = _apply(snapshot.to_json().encode(), policy)
    assert report["selected"] == ["input-0"]
    checks = report["candidates"][0]["checks"]
    assert checks["legacy"]["reasons"] == [
        "not_requested",
        "sequence_changing_native_preprocessing",
    ]
    assert checks["other"]["outcome"] == "met"
    assert checks["other"]["evidence"][0]["issues"] == ()


@pytest.mark.parametrize(
    "invalid", ("unknown_output", "bad_threshold", "empty_alternative")
)
def test_invalid_policy_is_rejected(assessment, policy, invalid):
    if invalid == "unknown_output":
        policy["checks"]["activity"]["output"] = "typo"
    elif invalid == "bad_threshold":
        policy["checks"]["activity"]["threshold"] = True
    else:
        policy["select_when"] = [{}]
    with pytest.raises(ValueError):
        _apply(assessment, policy)
