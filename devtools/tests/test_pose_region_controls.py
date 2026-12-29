"""Synthetic correspondence checks only. Labels stand in for owner evidence."""

import json
from dataclasses import dataclass, replace
from hashlib import sha256

import pytest

import peptidemt as pmt
from peptidemt import round_docking


@dataclass(frozen=True)
class _Complex:
    binding_sha256: str
    frame: int
    state: int
    geometry: str
    participant_maps: tuple[str | None, str | None]


@dataclass(frozen=True)
class _Observation:
    analysis: str
    source: _Complex
    positions: tuple[str, ...] | None
    covered: tuple[str, ...] = ("R1", "R2", "R3")
    reason: str | None = None


def _describe(pose, complex_record, observation, requested=("R1", "R2")):
    """Compare supplied labels for one fictional pose without judging placement."""
    if pose["binding_sha256"] != complex_record.binding_sha256:
        raise ValueError("Wrong pose binding")
    source = {"pose": pose, "analysis": observation.analysis, "requested": requested}
    if None in complex_record.participant_maps:
        return {**source, "status": "unresolved", "reason": "missing_participant_map"}
    if observation.source != complex_record:
        raise ValueError("Observation belongs to a different complex")
    if observation.positions is None:
        return {**source, "status": "unevaluated", "reason": observation.reason}
    seen = set(observation.positions)
    if not seen.issubset(observation.covered):
        raise ValueError("Observation outside reported coverage")
    result = {
        **source,
        "status": "evaluated_nonempty" if seen else "evaluated_empty",
        "positions": observation.positions,
    }
    if requested is not None:
        result.update(
            inside=sorted(seen.intersection(requested)),
            outside=sorted(seen.difference(requested)),
            missing=sorted(set(requested).difference(observation.covered)),
        )
    return result


def _invented_pose(path, entry, index):
    return {
        "archive_profile": "docking",
        "archive_version": "0.1",
        "peptide_view": {"sequence": "ACD", "chain_index": 1, "scope": "sequence_only"},
        "native": {"rank": 2 - index},
        "pose_binding": {
            "pose_id": f"fixture-{index}",
            "pose_index": index,
            "structure_index": 1 - index,
            "chemical_state_index": 0,
            "verified_scope": "ligand",
        },
    }


def _review_pair(folder, other_site):
    pool = pmt.AssessmentSet("invented", pmt.prepare_sequences(["ACD", "ACD"]))
    choice = {
        "schema": "peptidemt.manual_selection@1",
        "purpose": "Inspect two invented poses of one occurrence",
        "assessment_sha256": pmt.review_assessments(pool)["assessment_sha256"],
        "selected": ["input-0"],
    }
    files = pool.to_json().encode(), json.dumps(choice).encode(), b"[]"
    source = (*files, json.dumps(pmt.prepare_manual_round(*files)).encode())
    archive = folder / "invented.h5bdm"
    archive.write_bytes(b"Invented archive without geometry")
    target = {"target": "T", "target_reference": "invented construct"}
    sources = []
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(round_docking, "_read_pose", _invented_pose)
        for index, site in enumerate((other_site, "A")):
            binding = pmt.bind_round_docking(
                *source,
                archive,
                archive_sha256=sha256(archive.read_bytes()).hexdigest(),
                candidate_token="input-0",
                pose_index=index,
                site=site,
                **target,
            )
            raw = json.dumps(binding).encode()
            sources.append((archive, raw, sha256(raw).hexdigest()))
        saved = pmt.import_round_docking_assessments(
            *source,
            sources,
            site="A",
            snapshot_id="poses",
            run_id="ligand",
            **target,
        )
    policy = {
        "purpose": "Inspect saved ligand availability only",
        "checks": {
            "pose": {"run": "ligand", "output": "verified_ligand_pose", "equals": True}
        },
        "select_when": [{"pose": "met"}],
    }
    selection = pmt.select_assessments(saved, policy=policy)
    files = saved.to_json().encode(), selection.to_json().encode(), b"[]"
    review = pmt.review_round(*files, json.dumps(pmt.prepare_round(*files)).encode())
    bound, duplicate = [row["checks"]["pose"] for row in review["candidates"]]
    assert bound["outcome"] == "met"
    assert duplicate["outcome"] == "unresolved"
    assert duplicate["pose_context"]["poses"] == []
    poses = bound["pose_context"]["poses"]
    assert [p["binding_sha256"] for p in poses] == [pin for _, _, pin in sources]
    assert [p["verified_scope"] for p in poses] == ["ligand", "ligand"]
    views = pmt.AssessmentSet.from_json(files[0]).runs[0].views
    records = {
        ref["binding_sha256"]: ref["docking_binding"]
        for ref in views["input-0"]["docking_bindings"]
    }
    ranked = {}
    for pose in poses:
        binding = records[pose["binding_sha256"]]
        row = binding["pose_binding"]
        context = _Complex(
            pose["binding_sha256"],
            row["structure_index"],
            row["chemical_state_index"],
            f"geometry-{row['pose_id']}",
            ("receptor-map", "peptide-map"),
        )
        ranked[binding["native"]["rank"]] = pose, context
    return ranked


@pytest.fixture(scope="module")
def reviewed(tmp_path_factory):
    return _review_pair(tmp_path_factory.mktemp("synthetic"), "B")


def test_declaration_and_observation_must_share_one_pose(reviewed):
    primary, first = reviewed[1]
    other, second = reviewed[2]
    assert (primary["pose_index"], first.frame) == (1, 0)
    assert (other["pose_index"], second.frame) == (0, 1)
    assert primary["declared_target"]["site"] == "A"
    assert primary["context_issue"] is None
    assert other["context_issue"] == "declared_site_does_not_match"
    outside = _Observation("one", first, ("R3",))
    overlap = _Observation("two", second, ("R1", "R1"))
    before = _describe(primary, first, outside)
    after = _describe(other, second, overlap)
    assert before["inside"] == [] and before["outside"] == ["R3"]
    assert after["inside"] == ["R1"] and after["positions"] == ("R1", "R1")
    assert before["analysis"] != after["analysis"]
    assert not any(
        row["pose"]["context_issue"] is None and row["inside"]
        for row in (before, after)
    )
    with pytest.raises(ValueError, match="Wrong pose binding"):
        _describe(primary, second, overlap)
    with pytest.raises(ValueError, match="different complex"):
        _describe(primary, first, overlap)


def test_only_second_rank_has_overlap_with_matching_declarations(tmp_path):
    ranked = _review_pair(tmp_path, "A")
    primary, first = ranked[1]
    other, second = ranked[2]
    assert primary["context_issue"] is other["context_issue"] is None
    assert (
        _describe(primary, first, _Observation("one", first, ("R3",)))["inside"] == []
    )
    assert _describe(other, second, _Observation("two", second, ("R1",)))["inside"] == [
        "R1"
    ]


@pytest.mark.parametrize(
    "change",
    [
        {"frame": 1},
        {"state": 1},
        {"geometry": "different"},
        {"participant_maps": ("peptide-map", "receptor-map")},
    ],
)
def test_stale_observation_even_with_the_same_binding_digest(reviewed, change):
    pose, context = reviewed[1]
    wrong = _Observation("stale", replace(context, **change), ("R1",))
    with pytest.raises(ValueError, match="different complex"):
        _describe(pose, context, wrong)


def test_empty_partial_missing_and_unevaluated_remain_distinct(reviewed):
    pose, context = reviewed[1]
    empty = _Observation("empty", context, ())
    assert _describe(pose, context, empty)["status"] == "evaluated_empty"
    missing = replace(context, participant_maps=(None, "peptide-map"))
    assert _describe(pose, missing, empty)["status"] == "unresolved"
    refused = _Observation("refused", context, None, reason="pair_budget_exceeded")
    stopped = _describe(pose, context, refused)
    assert stopped["status"] == "unevaluated" and "inside" not in stopped
    assert stopped["reason"] == "pair_budget_exceeded"
    partial = _Observation("partial", context, ("R1",), covered=("R1", "R3"))
    report = _describe(pose, context, partial)
    assert report["inside"] == ["R1"] and report["missing"] == ["R2"]
    without_region = _describe(pose, context, partial, requested=None)
    assert without_region["positions"] == ("R1",) and "inside" not in without_region
    with pytest.raises(ValueError, match="outside reported coverage"):
        _describe(pose, context, replace(partial, positions=("R2",)))
