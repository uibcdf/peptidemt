"""Shared saved-pose declarations and review, independent of archive readers."""

from collections.abc import Mapping

from .assessments import AssessmentProfile, OutputDefinition

BINDING_SCHEMA = "peptidemt.round_docking@1"
POSE_OUTPUT = "verified_ligand_pose"
POSE_PROFILE = AssessmentProfile(
    "peptidemt.saved_ligand_pose@1",
    (
        OutputDefinition(
            POSE_OUTPUT,
            POSE_OUTPUT,
            "An archived pose has a verified ligand mapping in the requested declared context",
            kind="boolean",
        ),
    ),
    version=2,
)


def saved_pose_bindings(view):
    """Yield the same recognised references for single, batch and reused views."""
    references = view.get("docking_bindings", (view,))
    if isinstance(references, tuple):
        for ref in references:
            binding = ref.get("docking_binding") if isinstance(ref, Mapping) else None
            if isinstance(binding, Mapping) and binding.get("schema") == BINDING_SCHEMA:
                yield ref, binding


def recorded_pose_context(run, token, statuses):
    """Project the recorded scope per binding without rechecking the archive."""
    requirement = run.details.get("target_requirement")
    if (
        run.provenance.provider != "BindingMT"
        or run.provenance.evidence_kind != "imported"
        or not isinstance(requirement, Mapping)
    ):
        return None

    view = run.views.get(token, {})
    # Single imports record the context diagnostic on the output. A batch
    # stores it per binding, including mismatches beside a successful pose.
    if not isinstance(view.get("docking_bindings", ()), tuple):
        return None
    poses = []
    for ref, binding in saved_pose_bindings(view):
        mapping = binding.get("pose_binding")
        issue = (
            ref.get("context_issue")
            if "docking_bindings" in view
            else statuses.get(POSE_OUTPUT, {}).get("reason")
        )
        poses.append(
            {
                "binding_sha256": ref.get("binding_sha256"),
                "archive_sha256": binding.get("archive_sha256"),
                "entry": binding.get("entry"),
                "pose_index": binding.get("pose_index"),
                "candidate_token": binding.get("candidate_token"),
                "declared_target": binding.get("declared_target"),
                "verified_scope": mapping.get("verified_scope")
                if isinstance(mapping, Mapping)
                else None,
                "context_issue": issue,
            }
        )
    return {"target_requirement": requirement, "poses": poses}
