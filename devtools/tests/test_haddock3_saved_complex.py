"""Opt-in replay of the two archived BindingMT #54 poses and crossed control."""

import gzip
import json
import os
import runpy
from hashlib import sha256
from pathlib import Path

import pytest

import peptidemt as pmt
from peptidemt._data import freeze

REVIEW = "132e1e4ddd00a71030a1d0abda17e85951bfd7ebb4c61336e4e1c8f2631640ce"
JOINT = "af9cdc207476fdc575f97bafe6f9c1e697a0da5b64c343f9faa30a794aec8524"
MANIFEST = "c7b0de5a1d1c3bc808bad75cdc8f2005e3bfe799ac4d9c57789595507117f85e"
EVALUATION = "630ca729073807639b7d3eae1bd52470f5810d16e1890f82efaa01a8438d4b11"
LINEAGE = "154d7537026174d7660876cc83e63ad93614878957642a40d52e412b4af682bf"
NATIVE = "a63edf4d6e1ac65958f5e861e38f0c0408b48c2dd444b9c3efc650c37942b1d0"
CROSSED = "5f088ab1deb285b5695ac53f6b95a642e7d29320b09142cfc06a641f138e336b"


def _checked(path, digest):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != digest:
        pytest.fail(f"Wrong SHA-256 for {path.name}")
    return raw


def _round_files(root):
    review = root / "round-review-2026-12-02"
    joint = root / "joint-round-review-2026-12-02"
    pins = json.loads(_checked(review / "source-receipt.json", REVIEW))
    original = json.loads(_checked(joint / "source-receipt.json", JOINT))

    def read_round(name):
        files = []
        for part in ("assessment", "selection", "requests", "round"):
            key = f"rounds/{name}/{part}.json"
            digest = pins["evidence_file_sha256"][key]
            assert digest == original["evidence_file_sha256"][key]
            files.append(_checked(review / key, digest))
        return files

    bindings = {}
    for index in (1, 0):
        key = f"rounds/binding-{index}.json"
        bindings[index] = _checked(joint / key, original["evidence_file_sha256"][key])
    return read_round("first"), read_round("review"), bindings


def _reviewed_bindings(files):
    review = pmt.review_round(*files)
    checks = {row["token"]: row["checks"]["pose"] for row in review["candidates"]}
    assert set(checks) == {"input-0", "input-1", "input-2"}
    assert review["selected"] == ["input-2"]
    chosen = checks.pop("input-2")
    assert chosen["round_reuse"]["source_token"] == "input-0"
    for other in checks.values():
        assert other["outcome"] == "unresolved"
        assert other["pose_context"]["poses"] == []
    saved = pmt.AssessmentSet.from_json(files[0])
    pose_run = next(
        run for run in saved.runs if run.run_id == review["checks"]["pose"]["run"]
    )
    refs = pose_run.views["input-2"]["docking_bindings"]
    poses = chosen["pose_context"]["poses"]
    assert [pose["pose_index"] for pose in poses] == [1, 0]
    return zip(poses, refs, strict=True)


def _archive(root, digest, folder):
    manifest = root / "validation-data-2026-12-04/manifest.json"
    files = json.loads(_checked(manifest, MANIFEST))["files"]
    (key,) = [key for key, item in files.items() if item["sha256"] == digest]
    path = folder / Path(key).name
    path.write_bytes(_checked(root / key, digest))
    return path


def _carrier(path, folder):
    from bindingmt import h5bdm
    from molsysmt import get, pyunitwizard

    with h5bdm.read(path) as archive:
        asset = archive.extract_asset(
            "native_pose_evidence", folder / f"{path.stem}.json"
        )
        native = json.loads(_checked(asset, NATIVE))
        xyz = get(archive.read_molecular_system(), coordinates=True)
        return native, pyunitwizard.get_value(xyz, to_unit="nm")


def _owner_check(tmp_path):
    import bindingmt

    owner = (
        Path(bindingmt.__file__).resolve().parents[1]
        / "devguide/validation/data/haddock3_saved_poses"
    )
    receipt = json.loads(
        _checked(owner / "peptide_evaluation_2026-12-01.json", EVALUATION)
    )
    output = json.loads(
        _checked(owner / "stage_lineage_receipt_2026-12-01.json", LINEAGE)
    )["output"]
    packed = _checked(
        owner / output["manifest_name"], output["manifest_compressed_sha256"]
    )
    lineage = json.loads(gzip.decompress(packed))
    # Execute only the exact owner recipe from the pinned evaluation receipt.
    recipe = tmp_path / "verify_peptide_evaluation.py"
    recipe.write_bytes(
        _checked(owner / recipe.name, receipt["receiving_source"]["script_sha256"])
    )
    return runpy.run_path(str(recipe))["verify"], receipt["verification"], lineage


def _check_intervention(archive, crossed, tmp_path):
    import numpy as np

    native, xyz = _carrier(archive, tmp_path)
    _, switched = _carrier(crossed, tmp_path)
    maps = native["atom_maps"]
    peptide = maps["peptide"]["carrier_atom_indices"]
    receptor = maps["receptor"]["carrier_atom_indices"]
    assert xyz.shape == switched.shape == (2, 993, 3)
    assert np.array_equal(xyz[:, peptide], switched[:, peptide])
    assert np.array_equal(xyz[::-1, receptor], switched[:, receptor])
    assert not np.array_equal(xyz[:, receptor], switched[:, receptor])
    return native


def _check_pose(binding, native, lineage, frames):
    row = binding["pose_binding"]
    model = native["poses"][binding["pose_index"]]
    pose_id = row["pose_id"]
    stage = lineage["by_pose_id"][pose_id]
    assert pose_id == model["pose_id"]
    assert row["receptor_state_id"] == f"{pose_id}:chain-A:geometry"
    assert row["partner_state_id"] == f"{pose_id}:chain-B:geometry"
    assert binding["native"]["protocol"]["stage"] == model["stage"] == "03_flexref"
    assert stage["flexref"]["uncompressed_sha256"] == model["native_pdb_sha256"]
    assert row["structure_index"] == stage["h5msm_structure_index"] == frames[pose_id]
    assert row["chemical_state_index"] == stage["h5msm_chemical_state_index"]
    assert row["atom_indices"] == native["atom_maps"]["peptide"]["carrier_atom_indices"]

    # The last edge preserves participant order in this fixture. Full coverage
    # here must not erase partial correspondence through earlier preparation.
    for role in ("receptor", "peptide"):
        participant = stage["participants"][role]
        mapping = native["atom_maps"][role]
        assert participant["flexref_atom_indices"] == mapping["native_pdb_atom_indices"]
        assert participant["h5msm_atom_indices"] == mapping["carrier_atom_indices"]
        edge = participant["maps_in_participant_order"]["flexref_to_h5msm"]
        order = list(range(len(mapping["carrier_atom_indices"])))
        assert edge["source_to_output_atom_indices"] == order
        assert edge["output_to_source_atom_indices"] == order
        source = lineage["inputs"][role]
        assert source["identity_partial"] is True
        assert (
            participant["submitted_to_h5msm_coverage"] == source["preparation_coverage"]
        )


def test_saved_complex_correspondence(tmp_path):
    rounds = os.environ.get("PEPTIDEMT_TUTORIAL_ROUNDS")
    archives = os.environ.get("PEPTIDEMT_TUTORIAL_ARCHIVES")
    if not rounds and not archives:
        pytest.skip("Opt in with the PeptideMT and BindingMT tutorial data roots")
    if not rounds or not archives:
        pytest.fail("Both tutorial data roots are required")

    first, review, originals = _round_files(Path(rounds))
    verify, expected, lineage = _owner_check(tmp_path)
    digest = expected["h5bdm_sha256"]
    assert lineage["h5bdm_sha256"] == digest
    archive = _archive(Path(archives), digest, tmp_path)
    crossed = _archive(Path(archives), CROSSED, tmp_path)
    native = _check_intervention(archive, crossed, tmp_path)
    stage_index = lineage["flexref_stage_index"]
    assert stage_index["archive_member_sha256"] == native["stage_index"]["sha256"]
    assert lineage["source_zip_sha256"] == native["source_archive"]["sha256"]

    result = verify(archive, digest)
    assert result["h5bdm_sha256"] == digest
    assert result["max_coordinate_error_nm"] == expected["max_coordinate_error_nm"]
    assert result["local_frames_by_pose_id"] == expected["local_frames_by_pose_id"]
    for role, values in expected["measurements"].items():
        assert result["measurements"][role] == pytest.approx(
            values, abs=expected["numerical_tolerance_nm"]
        )

    for pose, ref in _reviewed_bindings(review):
        index = pose["pose_index"]
        raw = originals[index]
        binding = pmt.verify_round_docking(*first, archive, raw)
        assert (
            sha256(raw).hexdigest() == pose["binding_sha256"] == ref["binding_sha256"]
        )
        assert ref["docking_binding"] == freeze(binding)
        assert binding["candidate_token"] == pose["candidate_token"] == "input-0"
        assert binding["archive_sha256"] == pose["archive_sha256"] == digest
        assert binding["declared_target"] == pose["declared_target"]
        assert (
            binding["pose_binding"]["verified_scope"]
            == pose["verified_scope"]
            == "ligand"
        )
        _check_pose(binding, native, lineage, result["local_frames_by_pose_id"])

        # An old binding must fail on a different archive. Issue a fresh ligand
        # check for that archive so a digest error cannot pass the control.
        with pytest.raises(ValueError, match="archive digest mismatch"):
            pmt.verify_round_docking(*first, crossed, raw)
        target = binding["declared_target"]
        control = pmt.bind_round_docking(
            *first,
            crossed,
            archive_sha256=CROSSED,
            candidate_token="input-0",
            pose_index=index,
            target=target["target"],
            target_reference=target["reference"],
            site=target["site"],
        )
        assert control == {**binding, "archive_sha256": CROSSED}

    with pytest.raises(
        ValueError,
        match=r"^Changed receptor coordinates for run1/03_flexref/flexref_2\.pdb\.$",
    ):
        verify(crossed, CROSSED)
