"""Saved docking evidence stays bound to a specific selected occurrence."""

import json
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

import pytest
from test_assessment_methods import method as invented_method
from test_design_round_api import _sources

from peptidemt import (
    AssessmentExecution,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    PoseObservation,
    ProviderRow,
    SelectionReport,
    SequenceRecord,
    assess_round_action,
    bind_round_docking,
    compose_assessments,
    import_round_docking_assessment,
    import_round_docking_assessments,
    prepare_round,
    prepare_sequences,
    reuse_round_assessment,
    reuse_round_docking_assessment,
    review_assessments,
    review_candidate_evidence,
    review_round,
    round_assessment,
    round_docking,
    select_assessments,
    verify_round,
    verify_round_docking,
)


@pytest.fixture
def prepared(tmp_path, monkeypatch):
    sources = _sources()
    draft = json.dumps(prepare_round(*sources)).encode()
    archive = tmp_path / "control.h5bdm"
    archive.write_bytes(b"Invented archive")
    calls = []

    def read_pose(path, entry, index):
        calls.append((path, entry, index))
        return {
            "archive_profile": "docking_study",
            "archive_version": "0.1",
            "peptide_view": {
                "sequence": "ACD",
                "chain_index": 1,
                "scope": "sequence_only",
            },
            "native": {
                "scores": {"control": -1.25},
                "rank": None,
                "score_definitions": {},
            },
            "pose_binding": {
                "pose_index": index,
                "structure_index": 3,
                "chemical_state_index": 0,
                "verified_scope": "ligand",
            },
        }

    monkeypatch.setattr(round_docking, "_read_pose", read_pose)
    options = {
        "archive_sha256": sha256(archive.read_bytes()).hexdigest(),
        "candidate_token": "input-1",
        "pose_index": 1,
        "target": "Invented target",
        "target_reference": "Controlled fixture",
        "entry": "control",
    }
    return (*sources, draft, archive), options, calls


def test_receiving_keeps_the_declared_occurrence_and_native_data(prepared):
    sources, options, calls = prepared
    result = bind_round_docking(*sources, **options)
    assert result["candidate_token"] == "input-1"
    assert result["declared_target"] == {
        "target": "Invented target",
        "reference": "Controlled fixture",
        "site": None,
    }
    assert result["native"]["rank"] is None
    assert result["native"]["score_definitions"] == {}
    assert result["pose_binding"]["structure_index"] == 3
    raw = json.dumps(result).encode()
    assert verify_round_docking(*sources, raw) == result
    assert calls == [(sources[-1], "control", 1)] * 2
    result["native"]["scores"]["control"] = 5
    with pytest.raises(ValueError, match="binding differs"):
        verify_round_docking(*sources, json.dumps(result).encode())


@pytest.mark.parametrize(
    ("changes", "error"),
    [
        ({"archive_sha256": "0" * 64}, "archive digest mismatch"),
        ({"candidate_token": "absent"}, "verified selection"),
        ({"candidate_token": "input-2"}, "canonical sequence-only proposal"),
        ({"pose_index": True}, "zero-based pose index"),
    ],
)
def test_invalid_source_stops_before_reading(prepared, changes, error):
    sources, options, calls = prepared
    with pytest.raises(ValueError, match=error):
        bind_round_docking(*sources, **{**options, **changes})
    assert not calls


def test_different_ligand_sequence_is_refused(prepared, monkeypatch):
    sources, options, _ = prepared
    monkeypatch.setattr(
        round_docking,
        "_read_pose",
        lambda *args: {"peptide_view": {"sequence": "DDD"}},
    )
    with pytest.raises(ValueError, match="sequence differs"):
        bind_round_docking(*sources, **options)


def _pose_sources(prepared):
    sources, options, _ = prepared
    binding = json.dumps(bind_round_docking(*sources, **options)).encode()
    context = {
        "binding_sha256": sha256(binding).hexdigest(),
        "target": options["target"],
        "target_reference": options["target_reference"],
        "snapshot_id": "pose-review",
        "run_id": "saved-pose",
    }
    return (*sources, binding), context


def test_saved_pose_joins_functional_selection_on_exact_occurrences(prepared):
    sources, context = _pose_sources(prepared)
    baseline = AssessmentSet.from_json(sources[0])
    target = import_round_docking_assessment(*sources, **context)
    assert target.inputs == baseline.inputs
    assert baseline.inputs[0].proposal.sequence == baseline.inputs[1].proposal.sequence
    combined = compose_assessments(
        [(baseline, ["saved"]), (target, ["saved-pose"])], snapshot_id="joined"
    )
    policy = {
        "purpose": "Exercise combined fixture evidence",
        "checks": {
            "functional": {
                "run": "saved",
                "output": "score",
                "operator": ">",
                "threshold": 0.5,
            },
            "pose": {
                "run": "saved-pose",
                "output": "verified_ligand_pose",
                "equals": True,
            },
        },
        "select_when": [{"functional": "met", "pose": "met"}],
    }
    report = select_assessments(combined, policy=policy)
    assert report.selected == ("input-1",)
    unbound, bound = (
        candidate["checks"]["pose"] for candidate in report.candidates[:2]
    )
    assert unbound["outcome"] == "unresolved"
    assert bound["value"] is True
    view = bound["evaluated_view"]
    assert view["binding_sha256"] == context["binding_sha256"]
    assert view["docking_binding"]["pose_binding"]["structure_index"] == 3
    assert view["docking_binding"]["native"]["scores"]["control"] == -1.25
    assert json.loads(report.to_json())["schema"] == "peptidemt.selection_report@2"
    assert SelectionReport.from_json(report.to_json()).replay(combined) == report

    policy["select_when"].append({"functional": "met", "pose": "unresolved"})
    permissive = select_assessments(combined, policy=policy)
    assert permissive.selected == ("input-0", "input-1")
    files = (combined.to_json().encode(), permissive.to_json().encode(), b"[]")
    draft = prepare_round(*files)
    assert verify_round(*files, json.dumps(draft).encode()) == draft


@pytest.mark.parametrize(
    ("change", "reason"),
    [
        ({"site": "Unrecorded site"}, "site_not_declared"),
        ({"target": "Another target"}, "declared_target_does_not_match"),
        ({"target_reference": "Another source"}, "target_reference_does_not_match"),
    ],
)
def test_missing_or_different_pose_context_stays_unresolved(prepared, change, reason):
    sources, context = _pose_sources(prepared)
    assessment = import_round_docking_assessment(*sources, **{**context, **change})
    (value,) = assessment.values
    assert value.token == "input-1" and value.status_reason == reason
    assert not value.available and value.value is None
    report = select_assessments(
        assessment,
        policy={
            "purpose": "Review the requested pose context",
            "checks": {
                "pose": {
                    "run": "saved-pose",
                    "output": "verified_ligand_pose",
                    "equals": True,
                },
            },
            "select_when": [{"pose": "met"}],
        },
    )
    check = report.candidates[1]["checks"]["pose"]
    assert check["outcome"] == "unresolved"
    assert check["evidence"][0]["status_reason"] == reason
    assert report.selected == ()


def test_import_refuses_rebound_occurrence_using_original_digest(prepared):
    sources, context = _pose_sources(prepared)
    amended = json.loads(sources[-1])
    amended["candidate_token"] = "input-0"
    with pytest.raises(ValueError, match="Saved docking binding digest mismatch"):
        import_round_docking_assessment(
            *sources[:-1], json.dumps(amended).encode(), **context
        )


@pytest.mark.parametrize(
    ("declared", "requested", "issue"),
    [("A", "A", None), ("B", "B", None), ("A", "B", "declared_site_does_not_match")],
)
def test_pose_review_separates_site_declarations_from_verified_scope(
    prepared, declared, requested, issue
):
    original, options, calls = prepared
    _, binding, pin = _pinned_pose(prepared, site=declared)
    pool = import_round_docking_assessment(
        *original,
        binding,
        binding_sha256=pin,
        target=options["target"],
        target_reference=options["target_reference"],
        site=requested,
        snapshot_id="saved",
        run_id="reused",
    )
    report = select_assessments(pool, policy=_pose_policy())
    sources = pool.to_json().encode(), report.to_json().encode(), b"[]"
    calls.clear()
    review = review_round(*sources, json.dumps(prepare_round(*sources)).encode())
    unbound, bound, _ = [row["checks"]["pose"] for row in review["candidates"]]
    assert review["selected"] == ([] if issue else ["input-1"])
    assert unbound["pose_context"]["poses"] == []
    assert unbound["pose_context"]["target_requirement"]["site"] == requested
    assert bound["pose_context"] == {
        "target_requirement": {
            "target": options["target"],
            "reference": options["target_reference"],
            "site": requested,
        },
        "poses": [
            {
                "declared_target": json.loads(binding)["declared_target"],
                "verified_scope": "ligand",
                "context_issue": issue,
                "candidate_token": "input-1",
                "binding_sha256": pin,
                "archive_sha256": options["archive_sha256"],
                "entry": options["entry"],
                "pose_index": options["pose_index"],
            }
        ],
    }
    if issue:
        assert bound["field_status"] == {"status": "unsupported", "reason": issue}
    before = review_assessments(pool)["candidates"][1]["runs"]["reused"]
    assert before["pose_context"] == bound["pose_context"]
    assert json.loads(json.dumps(review, allow_nan=False)) == review
    assert calls == []


def _pinned_pose(prepared, **changes):
    sources, options, _ = prepared
    binding = json.dumps(
        bind_round_docking(*sources, **{**options, **changes})
    ).encode()
    return sources[-1], binding, sha256(binding).hexdigest()


def _receive_pose_batch(prepared, pose_sources, **changes):
    sources, options, _ = prepared
    settings = {
        "target": options["target"],
        "target_reference": options["target_reference"],
        "snapshot_id": "pose-batch",
        "run_id": "saved-poses",
    }
    return import_round_docking_assessments(
        *sources[:-1], pose_sources, **{**settings, **changes}
    )


def test_batch_checks_each_occurrence_and_keeps_every_pose_reference(prepared):
    pose_sources = [
        _pinned_pose(
            prepared, candidate_token="input-1", pose_index=1, site="Other site"
        ),
        _pinned_pose(prepared, candidate_token="input-0", pose_index=0),
        _pinned_pose(
            prepared, candidate_token="input-0", pose_index=1, site="Required site"
        ),
        _pinned_pose(prepared, candidate_token="input-1", pose_index=0),
    ]
    result = _receive_pose_batch(prepared, pose_sources, site="Required site")
    original = AssessmentSet.from_json(prepared[0][0])
    assert result.inputs == original.inputs
    assert result.inputs[0].proposal.sequence == result.inputs[1].proposal.sequence
    assert result.runs[0].requested_tokens == ("input-0", "input-1")
    assert [(value.token, value.value) for value in result.values] == [
        ("input-0", True),
        ("input-1", None),
    ]
    assert result.values[1].status_reason == "no_pose_matches_declared_context"
    combined = compose_assessments(
        [(original, ["saved"]), (result, ["saved-poses"])], snapshot_id="combined"
    )
    policy = {
        "purpose": "Review functional and saved pose evidence across candidates",
        "checks": {
            "function": {
                "run": "saved",
                "output": "score",
                "operator": ">",
                "threshold": 0.5,
            },
            "pose": {
                "run": "saved-poses",
                "output": "verified_ligand_pose",
                "equals": True,
            },
        },
        "select_when": [{"function": "met", "pose": "met"}],
    }
    report = select_assessments(combined, policy=policy)
    assert report.selected == ("input-0",)
    expected_issues = (
        ["site_not_declared", None],
        ["declared_site_does_not_match", "site_not_declared"],
    )
    for candidate, expected in zip(report.candidates[:2], expected_issues, strict=True):
        references = candidate["checks"]["pose"]["evaluated_view"]["docking_bindings"]
        assert [ref["context_issue"] for ref in references] == expected
    assert report.candidates[2]["checks"]["pose"]["outcome"] == "unresolved"
    assert [
        reference["binding_sha256"]
        for reference in result.runs[0].views["input-0"]["docking_bindings"]
    ] == [entry[2] for entry in pose_sources[1:3]]
    broad = _receive_pose_batch(prepared, pose_sources)
    assert [(value.token, value.value) for value in broad.values] == [
        ("input-0", True),
        ("input-1", True),
    ]
    raw = (combined.to_json().encode(), report.to_json().encode(), b"[]")
    draft = prepare_round(*raw)
    assert verify_round(*raw, json.dumps(draft).encode()) == draft
    review = review_round(*raw, json.dumps(draft).encode())
    for candidate, issues in zip(
        review["candidates"][:2], expected_issues, strict=True
    ):
        assert "pose_context" not in candidate["checks"]["function"]
        poses = candidate["checks"]["pose"]["pose_context"]["poses"]
        assert [pose["context_issue"] for pose in poses] == issues
        assert all(pose["candidate_token"] == candidate["token"] for pose in poses)
    first = review["candidates"][0]["checks"]["pose"]["pose_context"]
    assert [pose["pose_index"] for pose in first["poses"]] == [0, 1]
    assert [pose["declared_target"]["site"] for pose in first["poses"]] == [
        None,
        "Required site",
    ]
    assert SelectionReport.from_json(raw[1]).replay(
        AssessmentSet.from_json(raw[0])
    ).selected == ("input-0",)


def test_empty_batch_keeps_the_candidate_pool_unresolved(prepared):
    result = _receive_pose_batch(prepared, [])
    assert result.inputs == AssessmentSet.from_json(prepared[0][0]).inputs
    assert result.values == () and result.runs[0].requested_tokens == ()
    assert result.findings == tuple(
        ("saved-poses", item.token, None, "not_requested") for item in result.inputs
    )
    assert not prepared[2]


def test_batch_checks_all_pins_before_opening_archives(prepared):
    first = _pinned_pose(prepared)
    second = _pinned_pose(prepared, candidate_token="input-0")
    calls = prepared[2]
    calls.clear()
    with pytest.raises(ValueError, match="binding digest mismatch"):
        _receive_pose_batch(
            prepared, [first, (second[0], second[1] + b"\n", second[2])]
        )
    with pytest.raises(ValueError, match="Duplicate saved pose binding digest"):
        _receive_pose_batch(prepared, [first, first])
    assert not calls


def test_batch_refuses_duplicate_native_pose_with_different_file_bytes(prepared):
    path, raw, pin = _pinned_pose(prepared)
    reformatted = json.dumps(json.loads(raw), indent=2).encode()
    with pytest.raises(
        ValueError, match="Duplicate saved pose for the same occurrence"
    ):
        _receive_pose_batch(
            prepared,
            [(path, raw, pin), (path, reformatted, sha256(reformatted).hexdigest())],
        )


def test_batch_refuses_a_binding_from_another_round(prepared):
    pose = _pinned_pose(prepared)
    sources, options, calls = prepared
    other_sources = (*sources[:2], b"[]")
    draft = json.dumps(prepare_round(*other_sources)).encode()
    calls.clear()
    with pytest.raises(ValueError, match="differs from the verified round"):
        _receive_pose_batch(
            ((*other_sources, draft, sources[-1]), options, calls), [pose]
        )
    assert not calls


def _destination_round(prepared, *proposals):
    original = AssessmentSet.from_json(prepared[0][0])
    inputs = prepare_sequences(proposals)
    profile = original.profiles[0]
    run = AssessmentRun(
        "review",
        profile.profile_id,
        tuple(ProviderRow(item.token, {"score": 0.8}) for item in inputs),
        original.runs[0].provenance,
        views={item.token: {"sequence": item.proposal.sequence} for item in inputs},
    )
    pool = AssessmentSet("destination", inputs, (profile,), (run,))
    policy = {
        "purpose": "Prepare the next review pool",
        "checks": {
            "score": {
                "run": "review",
                "output": "score",
                "operator": ">",
                "threshold": 1,
            }
        },
        "select_when": [{"score": "met"}],
    }
    files = (
        pool.to_json().encode(),
        select_assessments(pool, policy=policy).to_json().encode(),
        b"[]",
    )
    return (*files, json.dumps(prepare_round(*files)).encode())


def _reuse_pose(prepared, destination, saved, links, **changes):
    raw = saved.to_json().encode()
    settings = {
        "source_round": prepared[0][:-1],
        "destination_round": destination,
        "pose_assessment_bytes": raw,
        "pose_assessment_sha256": sha256(raw).hexdigest(),
        "pose_run_id": saved.runs[-1].run_id,
        "occurrence_links": links,
        "snapshot_id": "reused-poses",
        "run_id": "reused",
    }
    return reuse_round_docking_assessment(**{**settings, **changes})


def _pose_policy():
    return {
        "purpose": "Review previously verified fixture poses",
        "checks": {
            "pose": {"run": "reused", "output": "verified_ligand_pose", "equals": True}
        },
        "select_when": [{"pose": "met"}],
    }


def test_functional_and_pose_reuse_drive_the_same_second_round(prepared, monkeypatch):
    source = prepared[0][:-1]
    baseline = AssessmentSet.from_json(source[0])
    configured = invented_method()
    profile = replace(
        configured.profile,
        outputs=(
            *configured.profile.outputs,
            OutputDefinition("optional", "optional", "Unreturned control field"),
        ),
    )
    configured = replace(configured, profile=profile)
    execution = AssessmentExecution("controlled-fixture")
    saved_function = assess_round_action(
        *source,
        action_index=0,
        method=configured,
        execution=execution,
        snapshot_id="first-functional-result",
        run_id="saved-function",
    )
    saved_poses = _receive_pose_batch(
        prepared,
        [
            _pinned_pose(prepared),
            _pinned_pose(prepared, candidate_token="input-0", pose_index=0),
        ],
    )
    destination = _destination_round(
        prepared,
        baseline.inputs[0].proposal,
        SequenceRecord(None, context={"redesign_action": {"parent_token": "input-1"}}),
        baseline.inputs[1].proposal,
    )

    def unexpected(*args, **kwargs):
        raise AssertionError("The second round tried to execute or reopen a provider")

    monkeypatch.setattr(round_assessment, "assess", unexpected)
    monkeypatch.setattr(round_docking, "_read_pose", unexpected)
    raw = saved_function.to_json().encode()
    functional = reuse_round_assessment(
        source,
        destination,
        raw,
        result_sha256=sha256(raw).hexdigest(),
        action_index=0,
        destination_token="input-2",
        method_fingerprint=configured.fingerprint,
        execution_description=execution.describe(),
        expected_view={"sequence": "ACD", "provider_id": "input-1"},
        snapshot_id="second-functional-result",
        run_id="previous-function",
    )
    poses = _reuse_pose(
        prepared,
        destination,
        saved_poses,
        [("input-0", "input-0"), ("input-1", "input-2")],
        run_id="previous-poses",
    )
    functional_origin = functional.runs[0].details["round_reuse"]
    pose_origin = poses.runs[0].details["round_reuse"]
    assert (
        functional_origin["source_action"]["round_sha256"]
        == pose_origin["source_round_sha256"]
    )
    assert (
        functional_origin["destination_round_sha256"]
        == pose_origin["destination_round_sha256"]
    )

    pool = AssessmentSet.from_json(destination[0])
    combined = compose_assessments(
        [
            (pool, ["review"]),
            (functional, ["previous-function"]),
            (poses, ["previous-poses"]),
        ],
        snapshot_id="second-joint-review",
    )
    report = select_assessments(
        combined,
        policy={
            "purpose": "Review the retained functional result and verified pose together",
            "checks": {
                "function": {
                    "run": "previous-function",
                    "output": "index",
                    "operator": ">=",
                    "threshold": -2.0,
                },
                "pose": {
                    "run": "previous-poses",
                    "output": "verified_ligand_pose",
                    "equals": True,
                },
                "optional": {
                    "run": "previous-function",
                    "output": "optional",
                    "operator": ">=",
                    "threshold": 0,
                },
            },
            "select_when": [{"function": "met", "pose": "met"}],
        },
    )
    assert [
        tuple(
            candidate["checks"][name]["outcome"]
            for name in ("function", "pose", "optional")
        )
        for candidate in report.candidates
    ] == [
        ("unresolved", "met", "unresolved"),
        ("unresolved", "unresolved", "unresolved"),
        ("met", "met", "unresolved"),
    ]
    assert report.selected == ("input-2",)
    files = combined.to_json().encode(), report.to_json().encode(), b"[]"
    review = review_round(*files, json.dumps(prepare_round(*files)).encode())
    assert review["selected"] == ["input-2"]
    assert review["checks"]["pose"]["provider"] == "BindingMT"
    moved = review["candidates"][2]["checks"]
    assert moved["pose"]["value"] is True
    assert moved["pose"]["pose_context"]["poses"][0]["candidate_token"] == "input-1"
    assert moved["optional"]["reasons"] == ["missing_native_field"]
    assert moved["function"]["round_reuse"]["saved_run_id"] == "saved-function"
    assert moved["pose"]["round_reuse"]["saved_run_id"] == "saved-poses"
    assert (
        moved["function"]["round_reuse"]["source_token"]
        == moved["pose"]["round_reuse"]["source_token"]
        == "input-1"
    )
    separate = review["candidates"][0]["checks"]
    assert "round_reuse" not in separate["function"]
    assert separate["pose"]["round_reuse"]["source_token"] == "input-0"


def test_reuse_moves_an_origin_and_keeps_other_occurrences_unresolved(prepared):
    baseline = AssessmentSet.from_json(prepared[0][0])
    poses = [
        _pinned_pose(prepared, pose_index=1, site="Required site"),
        _pinned_pose(prepared, pose_index=0, site="Other site"),
        _pinned_pose(prepared, candidate_token="input-0", site="Required site"),
    ]
    imported = _receive_pose_batch(prepared, poses, site="Required site")
    saved = compose_assessments(
        [(baseline, ["saved"]), (imported, ["saved-poses"])], snapshot_id="pose-review"
    )
    function_run, pose_run = saved.runs
    reversed_views = dict(reversed(tuple(pose_run.views.items())))
    saved = replace(saved, runs=(function_run, replace(pose_run, views=reversed_views)))
    destination = _destination_round(
        prepared,
        SequenceRecord("AAA", context={"redesign_action": {"parent_token": "input-0"}}),
        SequenceRecord("ACD", source="Another preparation"),
        baseline.inputs[1].proposal,
        baseline.inputs[2].proposal,
    )
    calls = prepared[2]
    calls.clear()
    result = _reuse_pose(
        prepared,
        destination,
        saved,
        [("input-1", "input-2"), ("input-2", "input-3"), ("input-0", "input-0")],
    )
    pool = AssessmentSet.from_json(destination[0])
    assert result.inputs == pool.inputs
    (run,) = result.runs
    assert run.provenance == imported.runs[0].provenance
    assert run.requested_tokens == ("input-0", "input-2", "input-3")
    combined = compose_assessments(
        [(pool, ["review"]), (result, ["reused"])], snapshot_id="next-review"
    )
    report = select_assessments(combined, policy=_pose_policy())
    redesign, unrelated, moved, missing = (
        candidate["checks"]["pose"] for candidate in report.candidates
    )
    assert report.selected == ("input-2",)
    assert redesign["evidence"][0]["status_reason"] == "linked_proposal_differs"
    assert "docking_bindings" not in redesign["evaluated_view"]
    assert unrelated["outcome"] == "unresolved" and unrelated["evaluated_view"] is None
    assert (
        missing["evidence"][0]["status_reason"] == "no_saved_pose_for_source_occurrence"
    )
    view = moved["evaluated_view"]
    assert (
        view["docking_bindings"]
        == imported.runs[0].views["input-1"]["docking_bindings"]
    )
    assert view["target_requirement"] == imported.runs[0].details["target_requirement"]
    assert view["round_reuse"] == {
        "source_round_sha256": json.loads(poses[0][1])["round_sha256"],
        "source_snapshot_id": baseline.snapshot_id,
        "pose_assessment_file_sha256": sha256(saved.to_json().encode()).hexdigest(),
        "pose_snapshot_id": saved.snapshot_id,
        "pose_run_id": "saved-poses",
        "destination_round_sha256": round_docking._round_digest(
            json.loads(destination[3])
        ),
        "destination_snapshot_id": pool.snapshot_id,
        "source_token": "input-1",
        "destination_token": "input-2",
    }
    files = combined.to_json().encode(), report.to_json().encode(), b"[]"
    replay = verify_round(*files, json.dumps(prepare_round(*files)).encode())
    assert replay["selected"] == ["input-2"]
    assert not calls


def test_explicit_link_requires_matching_origin_even_for_the_same_sequence(prepared):
    sources, context = _pose_sources(prepared)
    saved = import_round_docking_assessment(*sources, **context)
    destination = _destination_round(prepared, SequenceRecord("ACD", source="Other"))
    result = _reuse_pose(prepared, destination, saved, [("input-1", "input-0")])
    check = select_assessments(result, policy=_pose_policy()).candidates[0]["checks"][
        "pose"
    ]
    assert check["outcome"] == "unresolved"
    assert check["evidence"][0]["status_reason"] == "linked_proposal_differs"
    assert "docking_binding" not in check["evaluated_view"]


def test_reuse_preserves_the_single_pose_context_outcome(prepared):
    sources, context = _pose_sources(prepared)
    saved = import_round_docking_assessment(*sources, **context, site="Required site")
    destination = _destination_round(prepared, "ACD")
    result = _reuse_pose(prepared, destination, saved, [("input-1", "input-0")])
    (value,) = result.values
    view = result.runs[0].views["input-0"]
    assert value.token == "input-0" and not value.available
    assert value.status_reason == "site_not_declared"
    assert view["target_requirement"]["site"] == "Required site"
    assert view["binding_sha256"] == context["binding_sha256"]


@pytest.mark.parametrize(
    ("links", "error"),
    [
        ([("input-0", "input-0"), ("input-0", "input-1")], "only once"),
        ([("input-0", "input-0"), ("input-1", "input-0")], "only once"),
        ([("input-3", "input-0")], "unknown round occurrence"),
        ([("input-0", "input-3")], "unknown round occurrence"),
    ],
)
def test_reuse_refuses_ambiguous_or_missing_link_addresses(prepared, links, error):
    saved = _receive_pose_batch(prepared, [])
    destination = _destination_round(prepared, "ACD", "ACD")
    with pytest.raises(ValueError, match=error):
        _reuse_pose(prepared, destination, saved, links)


def test_no_occurrence_links_keep_the_destination_entirely_unresolved(prepared):
    saved = _receive_pose_batch(prepared, [_pinned_pose(prepared)])
    destination = _destination_round(prepared, "ACD", "ACD")
    result = _reuse_pose(prepared, destination, saved, [])
    assert result.inputs == AssessmentSet.from_json(destination[0]).inputs
    assert result.runs[0].requested_tokens == ()
    assert result.runs[0].details["round_reuse"]["source_snapshot_id"] == "control"
    assert select_assessments(result, policy=_pose_policy()).selected == ()


def test_reuse_checks_the_saved_digest_and_both_rounds(prepared):
    saved = _receive_pose_batch(prepared, [_pinned_pose(prepared)])
    destination = _destination_round(prepared, "ACD")
    links = [("input-1", "input-0")]
    with pytest.raises(ValueError, match="pose assessment digest mismatch"):
        _reuse_pose(prepared, destination, saved, links, pose_assessment_bytes=b"{}")
    changed_destination = (*destination[:2], b"[]\n", destination[3])
    with pytest.raises(ValueError, match="Saved draft differs"):
        _reuse_pose(prepared, changed_destination, saved, links)
    other_sources = (*prepared[0][:2], b"[]")
    other_round = (*other_sources, json.dumps(prepare_round(*other_sources)).encode())
    with pytest.raises(ValueError, match="binding differs from the source round"):
        _reuse_pose(prepared, destination, saved, links, source_round=other_round)


def test_reuse_checks_saved_availability_against_the_original_context(prepared):
    saved = _receive_pose_batch(
        prepared, [_pinned_pose(prepared)], site="Required site"
    )
    forged = replace(
        saved.runs[0], rows=(ProviderRow("input-1", {"verified_ligand_pose": True}),)
    )
    destination = _destination_round(prepared, "ACD")
    with pytest.raises(ValueError, match="differs from its original availability"):
        _reuse_pose(
            prepared,
            destination,
            replace(saved, runs=(forged,)),
            [("input-1", "input-0")],
        )


def _pose_note(pin, **changes):
    fields = dict(
        run_id="saved-poses",
        token="input-1",
        binding_sha256=pin,
        structure_index=3,
        chemical_state_index=0,
        source="Invented note 1",
        status="reported",
        regions=("A",),
    )
    return PoseObservation(**{**fields, **changes})


def test_review_binds_observations_to_their_own_pose_in_the_cookbook(prepared):
    original = AssessmentSet.from_json(prepared[0][0])
    sources = [
        _pinned_pose(prepared, pose_index=i, site=site)
        for i, site in enumerate(("B", "A"))
    ]
    poses = _receive_pose_batch(prepared, sources, site="A")
    joined = compose_assessments(
        [(original, ["saved"]), (poses, ["saved-poses"])],
        snapshot_id="invented-reader-example",
    )
    example = (
        Path(__file__).resolve().parents[1] / "examples" / "invented_evidence.json"
    )
    assert AssessmentSet.from_json(example.read_bytes()).to_json() == joined.to_json()
    first, second = (ref[-1] for ref in sources)
    prepared[-1].clear()
    raw = joined.to_json()
    notes = [
        _pose_note(second, regions=()),
        _pose_note(first),
        _pose_note(
            first,
            source="Invented note 2",
            regions=("B", "B"),
            status="partial",
            reason="Some labels missing",
        ),
        _pose_note(
            second,
            source="Invented note 3",
            regions=None,
            status="unevaluated",
            reason="Stopped before observation",
        ),
        _pose_note(
            second,
            source="Invented note 4",
            regions=None,
            status="unresolved",
            reason="Missing participant map",
        ),
    ]
    report = review_candidate_evidence(joined, pose_observations=notes)
    assert json.loads(json.dumps(report, allow_nan=False)) == report
    unbound, bound, _ = report["candidates"]
    assert unbound["runs"]["saved-poses"]["pose_context"]["poses"] == []
    assert "pose_context" not in bound["runs"]["saved"]
    assert bound["runs"]["saved"]["outputs"][0]["value"] == 0.7
    row = bound["runs"]["saved-poses"]
    assert row["outputs"][0]["value"] is True
    a, b = row["pose_context"]["poses"]
    assert a["declared_target"]["site"] == "B"
    assert a["context_issue"] == "declared_site_does_not_match"
    assert b["declared_target"]["site"] == "A" and b["context_issue"] is None
    assert [n["regions"] for n in a["region_observations"]] == [["A"], ["B", "B"]]
    assert a["region_observations"][1]["status"] == "partial"
    assert b["region_observations"][0]["regions"] == []
    assert b["region_observations"][1]["regions"] is None
    assert b["region_observations"][2]["reason"] == "Missing participant map"
    assert [n["status"] for n in b["region_observations"]] == [
        "reported",
        "unevaluated",
        "unresolved",
    ]
    a["region_observations"][0]["regions"].clear()
    assert notes[1].regions == ("A",)
    assert joined.to_json() == raw and not prepared[-1]
    before = review_assessments(joined)["candidates"][1]["runs"]["saved-poses"]
    assert "region_observations" not in before["pose_context"]["poses"][0]


def test_single_and_reused_pose_keep_original_source_and_current_token(prepared):
    sources, context = _pose_sources(prepared)
    saved = import_round_docking_assessment(*sources, **context)
    destination = _destination_round(prepared, saved.inputs[1].proposal)
    moved = _reuse_pose(prepared, destination, saved, [("input-1", "input-0")])
    for pool, run, token in [
        (saved, "saved-pose", "input-1"),
        (moved, "reused", "input-0"),
    ]:
        note = _pose_note(context["binding_sha256"], run_id=run, token=token)
        report = review_candidate_evidence(pool, pose_observations=[note])
        occurrence = next(c for c in report["candidates"] if c["token"] == token)
        (pose,) = occurrence["runs"][run]["pose_context"]["poses"]
        assert pose["candidate_token"] == "input-1"
        assert pose["region_observations"][0]["source"] == note.source
        assert (pose["structure_index"], pose["chemical_state_index"]) == (3, 0)
        bare = review_candidate_evidence(pool)
        record = next(c for c in bare["candidates"] if c["token"] == token)
        assert (
            record["runs"][run]["pose_context"]["poses"][0]["region_observations"] == []
        )


def test_candidate_review_rejects_stale_and_ambiguous_pose_notes(prepared):
    ref = _pinned_pose(prepared)
    saved = _receive_pose_batch(prepared, [ref])
    note = _pose_note(ref[-1])
    for change in [
        {"run_id": "wrong"},
        {"token": "input-0"},
        {"binding_sha256": "b" * 64},
        {"chemical_state_index": 1},
        {"structure_index": 0},
    ]:
        with pytest.raises(ValueError, match="Observation"):
            review_candidate_evidence(
                saved, pose_observations=[replace(note, **change)]
            )
    with pytest.raises(ValueError, match="Duplicate observation source"):
        review_candidate_evidence(saved, pose_observations=[note, note])
    (run,) = saved.runs
    duplicated = {
        **run.views["input-1"],
        "docking_bindings": run.views["input-1"]["docking_bindings"] * 2,
    }
    ambiguous = replace(saved, runs=(replace(run, views={"input-1": duplicated}),))
    with pytest.raises(ValueError, match="ambiguous"):
        review_candidate_evidence(ambiguous, pose_observations=[note])
    with pytest.raises(TypeError, match="PoseObservation"):
        review_candidate_evidence(saved, pose_observations="")


def test_candidate_review_rejects_inconsistent_saved_pose_views(prepared):
    ref = _pinned_pose(prepared)
    saved = _receive_pose_batch(prepared, [ref])
    (run,) = saved.runs
    view = run.views["input-1"]
    (source,) = view["docking_bindings"]
    binding = source["docking_binding"]
    mapping = binding["pose_binding"]

    def review_with(**changes):
        changed = replace(run, views={"input-1": {**view, **changes}})
        return review_candidate_evidence(
            replace(saved, runs=(changed,)), pose_observations=[_pose_note(ref[-1])]
        )

    with pytest.raises(ValueError, match="proposal sequence"):
        review_with(sequence="DDD")
    for change in [
        {"candidate_token": "input-0"},
        {"peptide_view": {"sequence": "DDD"}},
        {"pose_index": 99},
        {"pose_binding": {**mapping, "pose_index": True}},
        {"pose_binding": {**mapping, "chemical_state_index": False}},
    ]:
        modified = {**source, "docking_binding": {**binding, **change}}
        with pytest.raises(ValueError, match="source occurrence|chemical state"):
            review_with(docking_bindings=[modified])


@pytest.mark.parametrize(
    "change",
    [
        {"structure_index": True},
        {"chemical_state_index": -1},
        {"source": " "},
        {"status": "unknown"},
        {"regions": "A"},
        {"regions": [""]},
        {"status": "partial"},
        {"regions": None},
        {"status": "unevaluated", "reason": "No result"},
        {"binding_sha256": "wrong"},
    ],
)
def test_invalid_observation(change):
    with pytest.raises(ValueError):
        _pose_note("f" * 64, **change)
