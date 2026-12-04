"""Receive saved BindingMT poses and their occurrence-scoped evidence."""

from collections import defaultdict
from collections.abc import Mapping, Sequence
from hashlib import file_digest, sha256
from pathlib import Path

from depdigest import dep_digest

from ._data import load_json, nonempty_text
from ._molsysmt import _load_molsysmt
from .assessments import (
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    _encoded_key,
    _pack_input,
)
from .design_round import _draft_json, _round_digest, verify_round
from .inputs import _ALPHABET
from .results import Provenance, ProviderRow

__all__ = [
    "bind_round_docking",
    "import_round_docking_assessment",
    "import_round_docking_assessments",
    "reuse_round_docking_assessment",
    "verify_round_docking",
]
_SCHEMA = "peptidemt.round_docking@1"
_POSE_OUTPUT = "verified_ligand_pose"
_POSE_PROFILE = AssessmentProfile(
    "peptidemt.saved_ligand_pose@1",
    (
        OutputDefinition(
            _POSE_OUTPUT,
            _POSE_OUTPUT,
            "An archived pose has a verified ligand mapping in the requested declared context",
            kind="boolean",
        ),
    ),
    version=2,
)


def bind_round_docking(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    archive_path: str | Path,
    *,
    archive_sha256: str,
    candidate_token: str,
    pose_index: int,
    target: str,
    target_reference: str,
    site: str | None = None,
    entry: str | None = None,
) -> dict:
    """Link one checked saved pose to a selected candidate's exact sequence.

    Supply the archive digest, the original zero-based pose position and, for
    a named study, its entry. The mapped ligand must cover a complete peptide
    chain whose canonical sequence equals the candidate's sequence. The
    caller chooses the occurrence and gives a sourced target label and
    optional site. These labels remain distinct from the owner's native
    problem declaration. The check covers the ligand and its sequence view.
    The archive retains the complete owner result and structure.
    """
    _, candidates, round_sha256 = _verify_pose_round(
        assessment_bytes, selection_bytes, requests_bytes, round_bytes
    )
    return _bind_pose(
        candidates,
        round_sha256,
        archive_path,
        archive_sha256=archive_sha256,
        candidate_token=candidate_token,
        pose_index=pose_index,
        target=target,
        target_reference=target_reference,
        site=site,
        entry=entry,
    )


def _verify_pose_round(assessment_bytes, selection_bytes, requests_bytes, round_bytes):
    round_data = verify_round(
        assessment_bytes, selection_bytes, requests_bytes, round_bytes
    )
    assessment = AssessmentSet.from_json(assessment_bytes)
    selected = set(round_data["selected"])
    candidates = {
        item.token: item for item in assessment.inputs if item.token in selected
    }
    return assessment, candidates, _round_digest(round_data)


def _bind_pose(
    candidates,
    round_sha256,
    archive_path,
    *,
    archive_sha256,
    candidate_token,
    pose_index,
    target,
    target_reference,
    site,
    entry,
):
    if not isinstance(candidate_token, str) or candidate_token not in candidates:
        raise ValueError("Candidate token does not match the verified selection")
    if type(pose_index) is not int or pose_index < 0:
        raise ValueError("Use a nonnegative zero-based pose index")
    nonempty_text(target, "target")
    nonempty_text(target_reference, "target_reference")
    if site is not None:
        nonempty_text(site, "site")
    if entry is not None:
        nonempty_text(entry, "entry")

    candidate = candidates[candidate_token]
    proposal = candidate.proposal
    if (
        not proposal.sequence
        or not set(proposal.sequence) <= _ALPHABET
        or proposal.chemistry
    ):
        raise ValueError(
            "This receiving path requires a canonical sequence-only proposal"
        )
    path = Path(archive_path)
    _check_archive_digest(path, archive_sha256)
    pose = _read_pose(path, entry, pose_index)
    _check_archive_digest(path, archive_sha256)
    if pose["peptide_view"]["sequence"] != proposal.sequence:
        raise ValueError("Saved ligand sequence differs from the selected candidate")
    return {
        "schema": _SCHEMA,
        "round_sha256": round_sha256,
        "candidate_token": candidate.token,
        "archive_sha256": archive_sha256,
        "entry": entry,
        "pose_index": pose_index,
        "declared_target": {
            "target": target,
            "site": site,
            "reference": target_reference,
        },
        **pose,
    }


def verify_round_docking(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    archive_path: str | Path,
    binding_bytes: bytes,
) -> dict:
    """Reopen the archive and verify a saved binding against its round sources."""
    saved = _read_binding(binding_bytes)
    _, candidates, round_sha256 = _verify_pose_round(
        assessment_bytes, selection_bytes, requests_bytes, round_bytes
    )
    return _verify_binding(candidates, round_sha256, archive_path, saved)


def _read_binding(binding_bytes):
    saved = load_json(binding_bytes)
    if not isinstance(saved, dict) or saved.get("schema") != _SCHEMA:
        raise ValueError("Unsupported round docking binding schema")
    if not isinstance(saved.get("declared_target"), dict):
        raise ValueError("Expected the saved target declaration")
    return saved


def _verify_binding(candidates, round_sha256, archive_path, saved):
    if saved.get("round_sha256") != round_sha256:
        raise ValueError("Saved docking binding differs from the verified round")
    target = saved["declared_target"]
    expected = _bind_pose(
        candidates,
        round_sha256,
        archive_path,
        archive_sha256=saved.get("archive_sha256"),
        candidate_token=saved.get("candidate_token"),
        pose_index=saved.get("pose_index"),
        target=target.get("target"),
        target_reference=target.get("reference"),
        site=target.get("site"),
        entry=saved.get("entry"),
    )
    if _draft_json(saved) != _draft_json(expected):
        raise ValueError("Saved docking binding differs from verified evidence")
    return expected


def import_round_docking_assessment(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    archive_path: str | Path,
    binding_bytes: bytes,
    *,
    binding_sha256: str,
    target: str,
    target_reference: str,
    site: str | None = None,
    snapshot_id: str,
    run_id: str,
) -> AssessmentSet:
    """Receive a pinned pose binding as boolean availability evidence.

    The new assessment uses the source round's complete ordered candidate
    pool. A verified ligand mapping in the exact requested declaration
    supplies ``verified_ligand_pose=True``. Other occurrences or missing
    context leave availability unresolved. If provided, the site is
    compared to the saved declaration. Verification is scoped to the
    ligand. The archived metadata and exact binding digest accompany
    the evaluated view.
    """
    requirement = _target_requirement(target, target_reference, site)
    saved = _read_pinned_binding(binding_bytes, binding_sha256)
    source, candidates, round_sha256 = _verify_pose_round(
        assessment_bytes, selection_bytes, requests_bytes, round_bytes
    )
    _check_pose_assessment_ids(source, snapshot_id, run_id)
    binding = _verify_binding(candidates, round_sha256, archive_path, saved)
    token = binding["candidate_token"]
    issue = _pose_requirement_issue(binding, requirement)
    views = {
        token: {
            "sequence": binding["peptide_view"]["sequence"],
            "binding_sha256": binding_sha256,
            "docking_binding": binding,
        }
    }
    return _pose_assessment(
        source,
        snapshot_id,
        run_id,
        binding["archive_sha256"],
        requirement,
        views,
        {token: issue} if issue is not None else {},
    )


def import_round_docking_assessments(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    pose_sources: Sequence[tuple[str | Path, bytes, str]],
    *,
    target: str,
    target_reference: str,
    site: str | None = None,
    snapshot_id: str,
    run_id: str,
) -> AssessmentSet:
    """Receive an ordered collection of pinned poses from one saved round.

    Supply triples of archive path, saved binding bytes and trusted binding
    digest. Each occurrence gets one availability result. Any matching
    verified ligand mapping makes it available, and every supplied pose keeps
    its scope and context diagnosis. Occurrences without matching evidence
    remain unresolved. An empty collection leaves the whole pool unresolved.
    """
    requirement = _target_requirement(target, target_reference, site)
    if not isinstance(pose_sources, Sequence) or isinstance(pose_sources, (str, bytes)):
        raise TypeError("Supply an ordered sequence of saved pose sources")
    pinned = []
    digests = set()
    for path, binding_bytes, pin in pose_sources:
        saved = _read_pinned_binding(binding_bytes, pin)
        if pin in digests:
            raise ValueError("Duplicate saved pose binding digest")
        digests.add(pin)
        pinned.append((path, pin, saved))
    source, candidates, round_sha256 = _verify_pose_round(
        assessment_bytes, selection_bytes, requests_bytes, round_bytes
    )
    _check_pose_assessment_ids(source, snapshot_id, run_id)
    evidence = defaultdict(list)
    poses = set()
    for path, pin, saved in pinned:
        binding = _verify_binding(candidates, round_sha256, path, saved)
        token = binding["candidate_token"]
        identity = (
            token,
            binding["archive_sha256"],
            binding["entry"],
            binding["pose_index"],
        )
        if identity in poses:
            raise ValueError("Duplicate saved pose for the same occurrence")
        poses.add(identity)
        evidence[token].append(
            {
                "binding_sha256": pin,
                "docking_binding": binding,
                "context_issue": _pose_requirement_issue(binding, requirement),
            }
        )

    views = {}
    issues = {}
    for item in source.inputs:
        references = evidence.get(item.token)
        if not references:
            continue
        views[item.token] = {
            "sequence": item.proposal.sequence,
            "docking_bindings": references,
        }
        issue = _combined_pose_issue(ref["context_issue"] for ref in references)
        if issue is not None:
            issues[item.token] = issue
    bundle_checksum = sha256(
        _draft_json([pin for _, pin, _ in pinned]).encode()
    ).hexdigest()
    return _pose_assessment(
        source,
        snapshot_id,
        run_id,
        bundle_checksum,
        requirement,
        views,
        issues,
    )


def reuse_round_docking_assessment(
    source_round: tuple[bytes, bytes, bytes, bytes],
    destination_round: tuple[bytes, bytes, bytes, bytes],
    pose_assessment_bytes: bytes,
    *,
    pose_assessment_sha256: str,
    pose_run_id: str,
    occurrence_links: Sequence[tuple[str, str]],
    snapshot_id: str,
    run_id: str,
) -> AssessmentSet:
    """Carry saved ligand-pose evidence to explicitly linked occurrences.

    Supply the four files for each round in ``verify_round`` order, and a
    saved assessment pinned by its trusted file digest. Choose the original
    single-pose or batch run by ID, including runs saved in a composition.
    Each link pairs a source token with a destination token. Both tokens must
    be known and used at most once. The full proposal must agree for evidence
    to carry over. Missing links, changed proposals and absent or unmatched
    source evidence leave availability unresolved.

    The result keeps the complete destination pool, the original target
    requirement and a reference to both rounds and the saved run. It reads
    detached data without reopening the archive or running a provider.
    """
    if sha256(pose_assessment_bytes).hexdigest() != pose_assessment_sha256:
        raise ValueError("Saved pose assessment digest mismatch")
    source, selected, source_sha256 = _verify_pose_round(*source_round)
    destination, _, destination_sha256 = _verify_pose_round(*destination_round)
    saved = AssessmentSet.from_json(pose_assessment_bytes)
    for assessment in (source, destination, saved):
        _check_pose_assessment_ids(assessment, snapshot_id, run_id)
    original, requirement, source_issues = _saved_pose_run(
        source, selected, source_sha256, saved, pose_run_id
    )
    links = _pose_occurrence_links(source, destination, occurrence_links)
    lineage = {
        "source_round_sha256": source_sha256,
        "source_snapshot_id": source.snapshot_id,
        "pose_assessment_file_sha256": pose_assessment_sha256,
        "pose_snapshot_id": saved.snapshot_id,
        "pose_run_id": original.run_id,
        "destination_round_sha256": destination_sha256,
        "destination_snapshot_id": destination.snapshot_id,
    }
    views, issues = {}, {}
    for item in destination.inputs:
        previous = links.get(item.token)
        if previous is None:
            continue
        view = {}
        if _encoded_key(_pack_input(previous)["proposal"]) != _encoded_key(
            _pack_input(item)["proposal"]
        ):
            issues[item.token] = "linked_proposal_differs"
        elif previous.token not in original.views:
            issues[item.token] = "no_saved_pose_for_source_occurrence"
        else:
            view = original.views[previous.token]
            if previous.token in source_issues:
                issues[item.token] = source_issues[previous.token]
        views[item.token] = {
            **view,
            "sequence": item.proposal.sequence,
            "target_requirement": requirement,
            "round_reuse": {
                **lineage,
                "source_token": previous.token,
                "destination_token": item.token,
            },
        }
    run = _pose_run(
        run_id, original.provenance, requirement, views, issues, lineage=lineage
    )
    return AssessmentSet(snapshot_id, destination.inputs, (_POSE_PROFILE,), (run,))


def _pose_occurrence_links(source, destination, occurrence_links):
    if not isinstance(occurrence_links, Sequence) or isinstance(
        occurrence_links, (str, bytes)
    ):
        raise TypeError("Supply an ordered sequence of occurrence pairs")
    sources = {item.token: item for item in source.inputs}
    destinations = {item.token for item in destination.inputs}
    used_sources = set()
    links = {}
    for pair in occurrence_links:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise ValueError("Each link needs a source and destination token")
        previous, current = pair
        nonempty_text(previous, "source token")
        nonempty_text(current, "destination token")
        if previous not in sources or current not in destinations:
            raise ValueError("Link references an unknown round occurrence")
        if previous in used_sources or current in links:
            raise ValueError("Each occurrence can be linked only once per round")
        used_sources.add(previous)
        links[current] = sources[previous]
    return links


def _saved_pose_run(source, selected, round_sha256, saved, pose_run_id):
    nonempty_text(pose_run_id, "pose_run_id")
    run = next((run for run in saved.runs if run.run_id == pose_run_id), None)
    if (
        run is None
        or run.profile_id != _POSE_PROFILE.profile_id
        or _POSE_PROFILE not in saved.profiles
        or run.provenance.provider != "BindingMT"
        or run.provenance.evidence_kind != "imported"
    ):
        raise ValueError("Choose an original saved ligand-pose run")
    if _encoded_key(tuple(_pack_input(item) for item in saved.inputs)) != _encoded_key(
        tuple(_pack_input(item) for item in source.inputs)
    ):
        raise ValueError("Saved pose assessment differs from the source round pool")
    requirement = run.details.get("target_requirement")
    if not isinstance(requirement, Mapping) or set(requirement) != {
        "target",
        "reference",
        "site",
    }:
        raise ValueError("Expected the original saved pose target requirement")
    _target_requirement(
        requirement["target"], requirement["reference"], requirement["site"]
    )
    issues = {}
    for token, view in run.views.items():
        if (
            token not in selected
            or view.get("sequence") != selected[token].proposal.sequence
        ):
            raise ValueError("Saved pose view differs from the source round occurrence")
        references = view.get("docking_bindings", (view,))
        if not isinstance(references, tuple) or not references:
            raise ValueError("Expected a saved binding for each source pose view")
        issue = _combined_pose_issue(
            _saved_pose_issue(reference, selected[token], round_sha256, requirement)
            for reference in references
        )
        if issue is not None:
            issues[token] = issue
    ordered_views = {
        item.token: run.views[item.token]
        for item in source.inputs
        if item.token in run.views
    }
    expected = _pose_run(
        pose_run_id, run.provenance, requirement, ordered_views, issues
    )
    if run != expected or any(
        row.values.get(_POSE_OUTPUT, True) is not True for row in run.rows
    ):
        raise ValueError(
            "Saved pose run differs from its original availability evidence"
        )
    return run, requirement, issues


def _saved_pose_issue(reference, candidate, round_sha256, requirement):
    binding = (
        reference.get("docking_binding") if isinstance(reference, Mapping) else None
    )
    if (
        not isinstance(binding, Mapping)
        or binding.get("schema") != _SCHEMA
        or binding.get("candidate_token") != candidate.token
        or binding.get("round_sha256") != round_sha256
    ):
        raise ValueError("Saved pose binding differs from the source round occurrence")
    peptide_view = binding.get("peptide_view")
    if not isinstance(peptide_view, Mapping) or (
        peptide_view.get("sequence") != candidate.proposal.sequence
    ):
        raise ValueError("Saved ligand sequence differs from the source proposal")
    declaration = binding.get("declared_target")
    if (
        not isinstance(declaration, Mapping)
        or declaration.keys() != requirement.keys()
        or not isinstance(binding.get("pose_binding"), Mapping)
    ):
        raise ValueError("Malformed saved pose context")
    nonempty_text(reference.get("binding_sha256"), "binding_sha256")
    issue = _pose_requirement_issue(binding, requirement)
    if "context_issue" in reference and reference["context_issue"] != issue:
        raise ValueError("Saved pose context differs from the original requirement")
    return issue


def _combined_pose_issue(reasons):
    reasons = set(reasons)
    if None in reasons:
        return None
    return reasons.pop() if len(reasons) == 1 else "no_pose_matches_declared_context"


def _target_requirement(target, reference, site):
    nonempty_text(target, "target")
    nonempty_text(reference, "target_reference")
    if site is not None:
        nonempty_text(site, "site")
    return {"target": target, "reference": reference, "site": site}


def _read_pinned_binding(binding_bytes, binding_sha256):
    if sha256(binding_bytes).hexdigest() != binding_sha256:
        raise ValueError("Saved docking binding digest mismatch")
    return _read_binding(binding_bytes)


def _check_pose_assessment_ids(source, snapshot_id, run_id):
    nonempty_text(snapshot_id, "snapshot_id")
    nonempty_text(run_id, "run_id")
    if snapshot_id == source.snapshot_id or any(
        run.run_id == run_id for run in source.runs
    ):
        raise ValueError("Use a new snapshot ID and run ID for the pose assessment")


def _pose_assessment(
    source, snapshot_id, run_id, bundle_checksum, requirement, views, issues
):
    provenance = Provenance("BindingMT", "sha256:" + bundle_checksum, "imported")
    run = _pose_run(run_id, provenance, requirement, views, issues)
    return AssessmentSet(snapshot_id, source.inputs, (_POSE_PROFILE,), (run,))


def _pose_run(run_id, provenance, requirement, views, issues, *, lineage=None):
    details = {"target_requirement": requirement}
    if issues:
        details["output_status"] = {
            token: {_POSE_OUTPUT: {"status": "unsupported", "reason": reason}}
            for token, reason in issues.items()
        }
    if lineage is not None:
        details["round_reuse"] = lineage
    return AssessmentRun(
        run_id,
        _POSE_PROFILE.profile_id,
        tuple(
            ProviderRow(token, {} if token in issues else {_POSE_OUTPUT: True})
            for token in views
        ),
        provenance,
        views=views,
        requested_tokens=tuple(views),
        details=details,
    )


def _pose_requirement_issue(binding, requirement):
    if binding["pose_binding"].get("verified_scope") != "ligand":
        return "ligand_verification_not_recorded"
    declaration = binding["declared_target"]
    if declaration["target"] != requirement["target"]:
        return "declared_target_does_not_match"
    if declaration["reference"] != requirement["reference"]:
        return "target_reference_does_not_match"
    site = requirement["site"]
    if site is not None and declaration["site"] != site:
        return (
            "site_not_declared"
            if declaration["site"] is None
            else "declared_site_does_not_match"
        )
    return None


def _check_archive_digest(path, expected):
    with path.open("rb") as stream:
        actual = file_digest(stream, "sha256").hexdigest()
    if actual != expected:
        raise ValueError("Saved BindingMT archive digest mismatch")


@dep_digest("bindingmt")
def _read_pose(path, entry, pose_index):
    from bindingmt import h5bdm

    msm = _load_molsysmt()
    with h5bdm.read(str(path)) as archive:
        result = archive.read_docking_result(entry=entry)
        binding = archive.verify_pose_binding(pose_index, entry=entry)
        carrier = archive.read_molecular_system(entry=entry)
        pose = result[pose_index]
        atoms = binding["atom_indices"]
        frame = [binding["structure_index"]]
        state = {"structure_indices": frame, "chemical_state": "structure"}
        chains = msm.get(
            carrier, element="atom", selection=atoms, chain_index=True, **state
        )
        indices = set(chains)
        if len(indices) != 1:
            raise ValueError("Saved ligand must map to one complete peptide chain")
        chain = int(indices.pop())
        selection = f"chain_index == {chain}"
        if set(msm.select(carrier, selection=selection, **state)) != set(atoms):
            raise ValueError("Saved ligand must map to one complete peptide chain")
        groups = msm.select(carrier, selection=selection, element="group", **state)
        sequence = msm.convert(
            carrier,
            to_form="string:amino_acids_1",
            selection=selection,
            structure_indices=frame,
        )
        if (
            not sequence
            or len(sequence) != len(groups)
            or not set(sequence) <= _ALPHABET
        ):
            raise ValueError(
                "Saved ligand must have a complete canonical sequence view"
            )
        return {
            "archive_profile": archive.profile,
            "archive_version": archive.format_version,
            "peptide_view": {
                "sequence": sequence,
                "chain_index": chain,
                "scope": "sequence_only",
            },
            "pose_binding": binding,
            "native": {
                "pose_count": len(result),
                "rank": pose.rank,
                "scores": pose.scores,
                "score_definitions": pose.score_definitions,
                "problem": result.problem_info,
                "protocol": result.protocol_info,
                "provenance": result.provenance,
            },
        }
