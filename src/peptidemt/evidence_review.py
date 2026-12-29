"""Read saved assessments, source reports and attributed pose observations together."""

import re
from collections import defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import asdict, dataclass

from ._data import nonempty_text
from ._pose_evidence import saved_pose_bindings
from .assessments import AssessmentSet
from .design_round import _review_metadata, review_assessments
from .evidence import SequenceEvidence, _canonical, _observation_matches

__all__ = ["PoseObservation", "review_candidate_evidence"]


@dataclass(frozen=True, kw_only=True)
class PoseObservation:
    """A source's statement about a specific archived pose.

    Use the current run and occurrence, the original binding digest and the
    recorded structure and chemical state indices. Give each statement a
    distinct source locator within the pose. Region names are opaque labels.
    A reported empty tuple means the source listed no regions. Partial
    reports require a reason. Unresolved or unevaluated observations have
    a reason and no region list.
    """

    run_id: str
    token: str
    binding_sha256: str
    structure_index: int
    chemical_state_index: int
    source: str
    status: str
    regions: tuple[str, ...] | None = None
    reason: str | None = None

    def __post_init__(self):
        for field in ("run_id", "token", "source"):
            if not nonempty_text(getattr(self, field), field).strip():
                raise ValueError(f"{field} must contain non-whitespace text")
        if not re.fullmatch("[0-9a-f]{64}", self.binding_sha256):
            raise ValueError("Expected a lowercase SHA-256 binding digest")
        for index in (self.structure_index, self.chemical_state_index):
            if type(index) is not int or index < 0:
                raise ValueError("Expected nonnegative structure and state indices")
        if self.status not in ("reported", "partial", "unevaluated", "unresolved"):
            raise ValueError("Unknown pose observation status")
        if self.status != "reported" or self.reason is not None:
            if not isinstance(self.reason, str) or not self.reason.strip():
                raise ValueError("Expected a reason for this pose observation")
        if self.status in ("reported", "partial"):
            if not isinstance(self.regions, (list, tuple)) or any(
                not isinstance(region, str) or not region.strip()
                for region in self.regions
            ):
                raise ValueError("Expected a list or tuple of region labels")
            object.__setattr__(self, "regions", tuple(self.regions))
        elif self.regions is not None:
            raise ValueError(
                "Unresolved or unevaluated observations cannot supply regions"
            )


def _reported_evidence(result, candidate):
    """Project the reader's selected fields without disclosing raw source rows."""
    if not isinstance(result, SequenceEvidence):
        raise TypeError("Each lookup must be a SequenceEvidence")
    if (
        not _canonical(result.sequence)
        or result.sequence != candidate["sequence"]
        or any(hit.sequence != result.sequence for hit in result.hits)
    ):
        raise ValueError(
            f"Lookup sequence differs from occurrence {candidate['token']}"
        )
    hits = {hit.ref for hit in result.hits}
    if len(hits) != len(result.hits):
        raise ValueError("Duplicate source record in sequence lookup")
    expected = _observation_matches(result.hits)
    seen = set()
    for record in (*result.observations, *result.observation_references):
        if record.id in seen:
            raise ValueError("Duplicate observation identifier in sequence lookup")
        seen.add(record.id)
        if (
            not record.matched_records
            or tuple(expected.get(record.id, ())) != record.matched_records
        ):
            raise ValueError("Observation link has no matching lookup record")
    if expected.keys() != seen:
        raise ValueError("Lookup record refers to a missing observation")

    def link(record):
        return {
            "id": record.id,
            "subject": asdict(record.subject),
            "matched_records": [asdict(match) for match in record.matched_records],
        }

    return _review_metadata(
        {
            "snapshot_id": result.snapshot_id,
            "sequence": result.sequence,
            "match_scope": "sequence_only",
            "requested_sources": (
                None
                if result.requested_sources is None
                else [asdict(source) for source in result.requested_sources]
            ),
            "coverage": [
                {
                    "source": asdict(item.source),
                    "state": item.state,
                    "scope": item.scope,
                    "hit_count": item.hit_count,
                    "reason": item.reason,
                    "citation": (item.metadata or {}).get("citation"),
                }
                for item in result.coverage
            ],
            "hits": [
                {
                    "ref": asdict(hit.ref),
                    "match_basis": hit.match_basis,
                    "specimen": hit.specimen,
                    "annotations": hit.annotations,
                    "issues": hit.issues,
                    "conflict": hit.conflict,
                }
                for hit in result.hits
            ],
            "observations": [
                {
                    **link(obs),
                    "reported_specimen": obs.reported_specimen,
                    "endpoint": obs.endpoint,
                    "conditions": obs.conditions,
                    "measurements": obs.measurements,
                    "outcome": obs.outcome,
                }
                for obs in result.observations
            ],
            "observation_references": [
                link(ref) for ref in result.observation_references
            ],
        }
    )


def _pose_details(binding, frame_notes, sequence, origin):
    """Check the stored identity before appending any independent statements."""
    mapping = binding.get("pose_binding")
    peptide = binding.get("peptide_view")
    pose_index = binding.get("pose_index")
    if (
        binding.get("candidate_token") != origin
        or not isinstance(peptide, Mapping)
        or peptide.get("sequence") != sequence
        or not isinstance(mapping, Mapping)
        or type(pose_index) is not int
        or pose_index < 0
        or type(mapping.get("pose_index", pose_index)) is not int
        or mapping.get("pose_index", pose_index) != pose_index
    ):
        raise ValueError("Saved pose differs from its source occurrence or pose index")
    frame = mapping.get("structure_index")
    state = mapping.get("chemical_state_index")
    for index in (frame, state):
        if index is not None and (type(index) is not int or index < 0):
            raise ValueError("Invalid saved structure or chemical state index")
    notes = []
    for obs in frame_notes:
        if (frame, state) != (obs.structure_index, obs.chemical_state_index):
            raise ValueError("Observation has a different structure or chemical state")
        notes.append(
            {
                "source": obs.source,
                "status": obs.status,
                "regions": None if obs.regions is None else list(obs.regions),
                "reason": obs.reason,
            }
        )
    return {
        "structure_index": frame,
        "chemical_state_index": state,
        "region_observations": notes,
    }


def _annotate_poses(assessments, candidates, observations):
    """Attach notes only to their exact occurrence, binding, frame and state."""
    if not isinstance(observations, Sequence) or isinstance(observations, (str, bytes)):
        raise TypeError("Expected a sequence of PoseObservation objects")
    pending = defaultdict(dict)
    for obs in observations:
        if not isinstance(obs, PoseObservation):
            raise TypeError("Expected PoseObservation objects")
        entries = pending[obs.run_id, obs.token, obs.binding_sha256]
        if obs.source in entries:
            raise ValueError("Duplicate observation source for the same pose")
        entries[obs.source] = obs

    for candidate in candidates:
        token = candidate["token"]
        for run in assessments.runs:
            record = candidate["runs"][run.run_id]
            if "pose_context" not in record:
                continue
            poses = record["pose_context"]["poses"]
            view = run.views.get(token, {})
            origin = record.get("round_reuse", {}).get("source_token", token)
            seen = set()
            for pose, (ref, binding) in zip(
                poses, saved_pose_bindings(view), strict=True
            ):
                digest = pose["binding_sha256"]
                if (
                    not isinstance(digest, str)
                    or not re.fullmatch("[0-9a-f]{64}", digest)
                    or digest in seen
                    or digest != ref.get("binding_sha256")
                ):
                    raise ValueError("Missing or ambiguous saved pose binding")
                seen.add(digest)
                if (
                    not candidate["sequence"]
                    or view.get("sequence") != candidate["sequence"]
                ):
                    raise ValueError(
                        "Saved pose view differs from the proposal sequence"
                    )
                notes = pending.pop((run.run_id, token, digest), {})
                pose.update(
                    _pose_details(
                        binding, notes.values(), candidate["sequence"], origin
                    )
                )
    if pending:
        raise ValueError(
            "Observation does not match a saved run, occurrence and pose binding"
        )


def review_candidate_evidence(
    assessments: AssessmentSet,
    *,
    lookups: Mapping[str, SequenceEvidence] | None = None,
    pose_observations: Sequence[PoseObservation] = (),
    include_proposal_details: bool = False,
) -> dict:
    """Review reported evidence alongside saved assessments in occurrence order.

    Supply detached sequence lookups by occurrence token. A sequence match
    does not establish chemical identity. An omitted lookup gives None.
    Pose observations retain their own sources, separate from declared
    target sites and archived ligand verification. An empty observation
    list means no statement was supplied for that pose.

    Returns a detached JSON-ready assessment review including profile notes
    and composition sources. Proposal details are opt-in. Supplied evidence
    may itself contain private information. The assessment digest covers
    only the original assessment. This operation neither reopens the
    sources nor computes geometry, resolves disagreements or selects inputs.
    """
    report = review_assessments(
        assessments,
        include_proposal_details=include_proposal_details,
        include_profile_notes=True,
        include_composition_sources=True,
    )
    if lookups is None:
        lookups = {}
    if not isinstance(lookups, Mapping):
        raise TypeError("lookups must map occurrence tokens to SequenceEvidence")
    candidates = report["candidates"]
    if set(lookups) - {candidate["token"] for candidate in candidates}:
        raise ValueError("Lookup references an unknown occurrence")
    for candidate in candidates:
        token = candidate["token"]
        candidate["sequence_evidence"] = (
            _reported_evidence(lookups[token], candidate) if token in lookups else None
        )
    _annotate_poses(assessments, candidates, pose_observations)
    return report
