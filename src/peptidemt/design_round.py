"""Review saved evidence and prepare and verify portable peptide design rounds."""

import json
import math
import re
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import fields
from hashlib import sha256

from ._data import encode, load_json
from ._pose_evidence import POSE_PROFILE, recorded_pose_context
from .assessments import AssessmentSet
from .design_selection import SelectionReport, _assessment_sha256, _policy_checks

__all__ = [
    "prepare_round",
    "prepare_manual_round",
    "verify_round",
    "review_assessments",
    "review_round",
]
_SCHEMA = "peptidemt.design_round@1"
_MANUAL_SELECTION_SCHEMA = "peptidemt.manual_selection@1"
_MANUAL_ROUND_SCHEMA = "peptidemt.manual_design_round@1"


def _prepare_draft(assessment_bytes, selection_bytes, requests_bytes):
    """Return a data-only draft for the user's ordered action requests."""
    assessment = AssessmentSet.from_json(assessment_bytes)
    selection = SelectionReport.from_json(selection_bytes).replay(assessment)
    inputs = {item.token: item for item in assessment.inputs}
    selected = {
        token: selection.candidates[inputs[token].occurrence]
        for token in selection.selected
    }
    planned = _plan_actions(inputs, selected, requests_bytes)
    for action in planned:
        decision = selected[action["source_occurrence"]["token"]]
        action["selection_evidence"] = encode(
            {
                "checks": decision["checks"],
                "matched_alternatives": decision["matched_alternatives"],
            }
        )
    return {
        "stage": "preparation",
        "snapshot_id": assessment.snapshot_id,
        "assessment_sha256": selection.assessment_sha256,
        "selection_report_sha256": sha256(selection_bytes).hexdigest(),
        "policy_sha256": selection.policy_sha256,
        "bindings_sha256": selection.bindings_sha256,
        "selection_purpose": selection.policy["purpose"],
        "selected": selection.selected,
        "requests_sha256": sha256(requests_bytes).hexdigest(),
        "actions": planned,
    }


def _plan_actions(inputs, selected, requests_bytes):
    requests = load_json(requests_bytes)
    if not isinstance(requests, list):
        raise ValueError("Expected an ordered list of action requests")
    planned = []
    for request in requests:
        if not isinstance(request, dict) or set(request) != {
            "token",
            "action",
            "reason",
        }:
            raise ValueError("Each request needs a token, action and reason")
        token, action, reason = (request[key] for key in ("token", "action", "reason"))
        if not isinstance(token, str) or token not in selected:
            raise ValueError(
                f"Request token does not match the verified selection: {token!r}"
            )
        if action not in ("assess", "redesign"):
            raise ValueError(f"Unsupported action: {action!r}")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError("State why each action is requested")

        item = inputs[token]
        proposal = {
            field.name: getattr(item.proposal, field.name)
            for field in fields(item.proposal)
        }
        planned.append(
            {
                "action": action,
                "reason": reason,
                "source_occurrence": {
                    "token": token,
                    "index": item.occurrence,
                    "proposal": encode(proposal),
                },
            }
        )

    return planned


def _draft_json(draft):
    return json.dumps(
        draft, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False
    )


def _round_digest(draft):
    return sha256(_draft_json(draft).encode("utf-8")).hexdigest()


def _verify_draft(stored, expected):
    if _draft_json(stored) != _draft_json(expected):
        raise ValueError(
            "Saved draft differs from the draft prepared from these sources"
        )
    return expected


def prepare_round(
    assessment_bytes: bytes, selection_bytes: bytes, requests_bytes: bytes
) -> dict:
    """Prepare a JSON-serializable round from three UTF-8 JSON documents.

    Supply a saved AssessmentSet, its SelectionReport and an ordered JSON array
    of requests. Each request gives the selected occurrence token, action
    (``assess`` or ``redesign``) and reason. An empty array is valid.
    The result pins the exact input bytes and keeps each requested occurrence's
    original proposal and selection checks. Keep the three inputs for replay.
    """
    draft = _prepare_draft(assessment_bytes, selection_bytes, requests_bytes)
    draft["selected"] = list(draft["selected"])
    return {
        "schema": _SCHEMA,
        "assessment_file_sha256": sha256(assessment_bytes).hexdigest(),
        **draft,
    }


def prepare_manual_round(
    assessment_bytes: bytes, selection_bytes: bytes, requests_bytes: bytes
) -> dict:
    """Prepare a saved round from an explicit manual choice of candidates.

    The second file declares the ``peptidemt.manual_selection@1`` schema, the
    canonical ``assessment_sha256`` from ``review_assessments``, a ``purpose``,
    and an ordered list of unique ``selected`` occurrence tokens. Supply the
    same ordered requests as in ``prepare_round`` for these occurrences. Both
    lists can be empty. Keep all three input files to verify the saved round.
    """
    assessment = AssessmentSet.from_json(assessment_bytes)
    selection = load_json(selection_bytes)
    if (
        not isinstance(selection, dict)
        or set(selection) != {"schema", "purpose", "assessment_sha256", "selected"}
        or selection["schema"] != _MANUAL_SELECTION_SCHEMA
    ):
        raise ValueError("Expected a versioned manual selection")
    assessment_digest = _assessment_sha256(assessment)
    if selection["assessment_sha256"] != assessment_digest:
        raise ValueError("Assessment snapshot does not match the manual selection")
    purpose, tokens = selection["purpose"], selection["selected"]
    if not isinstance(purpose, str) or not purpose.strip():
        raise ValueError("State the purpose of the manual selection")
    inputs = {item.token: item for item in assessment.inputs}
    if not isinstance(tokens, list) or any(
        not isinstance(token, str) or token not in inputs for token in tokens
    ):
        raise ValueError("Manual selection must list known candidate occurrence tokens")
    selected = set(tokens)
    if len(selected) != len(tokens):
        raise ValueError("Manual selection contains duplicate occurrence tokens")

    return {
        "schema": _MANUAL_ROUND_SCHEMA,
        "assessment_file_sha256": sha256(assessment_bytes).hexdigest(),
        "stage": "preparation",
        "snapshot_id": assessment.snapshot_id,
        "assessment_sha256": assessment_digest,
        "manual_selection_sha256": sha256(selection_bytes).hexdigest(),
        "selection_purpose": purpose,
        "selected": tokens,
        "requests_sha256": sha256(requests_bytes).hexdigest(),
        "actions": _plan_actions(inputs, selected, requests_bytes),
    }


def verify_round(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
) -> dict:
    """Read a saved round, verify its sources and return the reproduced round.

    The source documents must match the bytes used in preparation. The round
    itself can be reformatted without changing its content. Verification checks
    the saved selection, whether manual or policy-based, and the exact ordered
    actions and evidence.
    """
    stored = load_json(round_bytes)
    schema = stored.get("schema") if isinstance(stored, dict) else None
    if schema == _SCHEMA:
        expected = prepare_round(assessment_bytes, selection_bytes, requests_bytes)
    elif schema == _MANUAL_ROUND_SCHEMA:
        expected = prepare_manual_round(
            assessment_bytes, selection_bytes, requests_bytes
        )
    else:
        raise ValueError("Unsupported design round schema")
    return _verify_draft(stored, expected)


def _review_metadata(value):
    """Keep nested proposal and pose fields readable in a detached JSON summary."""
    if isinstance(value, Mapping):
        return {key: _review_metadata(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [_review_metadata(item) for item in value]
    return _review_value(value)


def _reviewed_candidates(inputs, include_proposal_details):
    if type(include_proposal_details) is not bool:
        raise TypeError("include_proposal_details must be a bool")
    for item in inputs:
        proposal = item.proposal
        candidate = {
            "token": item.token,
            "sequence": proposal.sequence,
            "input_issues": list(item.issues),
            "input_issues_scope": "macrel_increment_1",
        }
        if include_proposal_details:
            candidate.update(
                header=proposal.header,
                source=proposal.source,
                chemistry=_review_metadata(proposal.chemistry),
                context=_review_metadata(proposal.context),
            )
        yield candidate


class _RunReview:
    """Index occurrence and field declarations independently of returned rows."""

    def __init__(self, run, profile):
        self.run = run
        self.profile = profile
        self.requested = (
            None if run.requested_tokens is None else set(run.requested_tokens)
        )
        self.statuses = (
            run.details.get("output_status", {})
            if profile is not None and profile.version == 2
            else {}
        )

    def occurrence(self, token):
        result = {
            "requested": self.requested is None or token in self.requested,
            "failure": self.run.failures.get(token),
            **_reviewed_links(self.run, token),
        }
        if self.profile == POSE_PROFILE:
            context = recorded_pose_context(
                self.run, token, self.statuses.get(token, {})
            )
            if context is not None:
                result["pose_context"] = _review_metadata(context)
        return result


def _run_reviews(assessment):
    profiles = {profile.profile_id: profile for profile in assessment.profiles}
    return {
        run.run_id: _RunReview(run, profiles.get(run.profile_id))
        for run in assessment.runs
    }


def _text_notes(record, *names):
    """Copy only the named text fields from a caller-supplied declaration."""
    return {
        name: record[name]
        for name in names
        if isinstance(record.get(name), str) and record[name].strip()
    }


def _reviewed_profile_notes(reviews, include_profile_notes, checks=None):
    if type(include_profile_notes) is not bool:
        raise TypeError("include_profile_notes must be a bool")
    if not include_profile_notes:
        return {}

    # A policy review should expose notes only for the fields it references.
    referenced = defaultdict(set)
    if checks is not None:
        for check in checks.values():
            referenced[check["run"]].add(check["output"])

    notes = {}
    for run_id, review in reviews.items():
        if checks is not None and run_id not in referenced:
            continue
        profile = review.profile
        if profile is None:
            notes[run_id] = None
            continue
        notes[run_id] = {
            "profile_id": profile.profile_id,
            "profile_version": profile.version,
            **_text_notes(profile.details, "scope", "input_scope", "chemistry"),
            "outputs": {
                output.key: {
                    "meaning": output.meaning,
                    "bindings": [
                        _text_notes(binding, "concept", "relation")
                        for binding in output.bindings
                    ],
                    **_text_notes(output.details, "representation"),
                }
                for output in profile.outputs
                if checks is None or output.key in referenced[run_id]
            },
        }
    return {"profile_notes": notes}


def _reviewed_composition(assessment, include_composition_sources):
    """Read direct source references without exposing arbitrary source details."""
    if type(include_composition_sources) is not bool:
        raise TypeError("include_composition_sources must be a bool")
    if not include_composition_sources:
        return {}
    if "composition" not in assessment.details:
        return {"composition_sources": []}
    return {"composition_sources": _composition_sources(assessment)}


def _composition_sources(assessment):
    # Details are user-supplied. Only present a complete map in saved run order.
    origins = assessment.details["composition"]
    if not isinstance(origins, tuple) or not origins:
        return None
    expected = tuple(run.run_id for run in assessment.runs)
    offset = 0
    sources = []
    for origin in origins:
        if not isinstance(origin, Mapping):
            return None
        snapshot = origin.get("snapshot_id")
        digest = origin.get("assessment_sha256")
        run_ids = origin.get("run_ids")
        if (
            not isinstance(snapshot, str)
            or not snapshot
            or snapshot == assessment.snapshot_id
            or not isinstance(digest, str)
            or not re.fullmatch(r"[0-9a-f]{64}", digest)
            or not isinstance(run_ids, tuple)
            or not run_ids
            or run_ids != expected[offset : offset + len(run_ids)]
        ):
            return None
        offset += len(run_ids)
        sources.append(
            {
                "snapshot_id": snapshot,
                "assessment_sha256": digest,
                "run_ids": list(run_ids),
            }
        )
    return sources if offset == len(expected) else None


def review_assessments(
    assessments: AssessmentSet,
    *,
    include_proposal_details: bool = False,
    include_composition_sources: bool = False,
    include_profile_notes: bool = False,
) -> dict:
    """Review the available evidence in an assessment before choosing a policy.

    Return a JSON-ready summary with original candidate and run order. The
    run definitions give the declared outputs, provenance and receiving
    findings. Each candidate keeps the evaluated views, values with their
    row indices, declared field statuses and any recorded round links.
    Set ``include_proposal_details=True`` to include the original header,
    source, chemistry and context, which may contain private information.
    With ``include_composition_sources=True``, ``composition_sources`` lists the
    recorded source snapshots, canonical digests and run IDs in order.
    An empty list means no composition was declared. None means the declaration
    is malformed or inconsistent with the runs. Source files are not reopened.
    With ``include_profile_notes=True``, ``profile_notes`` gives the saved
    scope and output descriptions by run ID, or None for a missing profile.
    These are declarations in the file. Their scientific validity is unchecked.
    Input issues describe the legacy Macrel route. Inspect each run for its
    own request scope, failures and recorded pose declarations.
    The digest identifies the canonical assessment, which retains the
    complete source data. This operation applies no selection policy and
    makes no provider calls.
    """
    if not isinstance(assessments, AssessmentSet):
        raise TypeError("assessments must be an AssessmentSet")

    reviews = _run_reviews(assessments)
    findings = defaultdict(list)
    for run_id, token, row_index, reason in assessments.findings:
        findings[run_id].append(
            {"token": token, "row_index": row_index, "reason": reason}
        )

    values = defaultdict(list)
    for value in assessments.values:
        values[value.run_id, value.token].append(
            {
                "row_index": value.row_index,
                "output_key": value.output_key,
                "present": value.present,
                "available": value.available,
                "native_value": _review_value(value.native_value),
                "value": _review_value(value.value),
                "issues": list(value.issues),
                "status": value.status,
                "status_reason": value.status_reason,
            }
        )

    runs = {}
    for review in reviews.values():
        run, profile = review.run, review.profile
        provenance = run.provenance
        runs[run.run_id] = {
            "profile_id": run.profile_id,
            "profile_version": None if profile is None else profile.version,
            "outputs": [
                {
                    "key": output.key,
                    "native_field": output.native_field,
                    "meaning": output.meaning,
                    "kind": output.kind,
                }
                for output in (() if profile is None else profile.outputs)
            ],
            "provider": provenance.provider,
            "bundle_id": provenance.bundle_id,
            "evidence_kind": provenance.evidence_kind,
            "qualification_reference": provenance.qualification_reference,
            "operation_failure": run.operation_failure,
            "findings": findings[run.run_id],
        }

    candidates = list(
        _reviewed_candidates(assessments.inputs, include_proposal_details)
    )
    for candidate in candidates:
        token = candidate["token"]
        candidate_runs = {}
        for run_id, review in reviews.items():
            view = review.run.views.get(token)
            statuses = review.statuses.get(token, {})
            candidate_runs[run_id] = {
                "view": (
                    None
                    if view is None
                    else {key: _review_value(value) for key, value in view.items()}
                ),
                "outputs": values[run_id, token],
                "field_status": {
                    output: dict(status) for output, status in statuses.items()
                },
                **review.occurrence(token),
            }
        candidate["runs"] = candidate_runs
    return {
        "snapshot_id": assessments.snapshot_id,
        "assessment_sha256": _assessment_sha256(assessments),
        **_reviewed_composition(assessments, include_composition_sources),
        **_reviewed_profile_notes(reviews, include_profile_notes),
        "runs": runs,
        "candidates": candidates,
    }


def _review_value(value):
    if type(value) is float and math.isfinite(value):
        return value
    return encode(value)


def review_round(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    *,
    include_proposal_details: bool = False,
    include_composition_sources: bool = False,
    include_profile_notes: bool = False,
) -> dict:
    """Summarize the evidence and action requests of a verified saved round.

    Accept the same four files as ``verify_round`` and return a JSON-ready
    review in candidate order. A manual round shows the selected occurrences
    with the saved assessment review. For a policy-based round, check
    definitions identify the resolved run, output and provider. Each
    occurrence retains its outcomes, values or unresolved reasons, and row
    indices with any field-local reason. A declared field status can be
    present even without a provider row. Saved ligand poses retain the
    requested declaration and the scope recorded for each supplied pose.
    Use ``include_proposal_details=True`` for the original header, source,
    chemistry and context. These fields may contain private information.
    Use ``include_composition_sources=True`` for the same recorded source
    references as in ``review_assessments``.
    Use ``include_profile_notes=True`` to read the saved descriptions by run.
    Manual reviews include all runs. Policy reviews limit these notes to
    the runs and outputs referenced by the verified checks.
    Recorded functional assessment and reuse links and pose reuse links are
    shown for their occurrences, with the digest of the saved evidence.
    These links are read from the verified assessment. Actions retain their
    original order and reasons. The review reads only the four supplied files.
    """
    draft = verify_round(assessment_bytes, selection_bytes, requests_bytes, round_bytes)
    assessment = AssessmentSet.from_json(assessment_bytes)
    if draft["schema"] == _MANUAL_ROUND_SCHEMA:
        return {
            "round_sha256": _round_digest(draft),
            "selection_mode": "manual",
            "selection_purpose": draft["selection_purpose"],
            "selected": draft["selected"],
            **review_assessments(
                assessment,
                include_proposal_details=include_proposal_details,
                include_composition_sources=include_composition_sources,
                include_profile_notes=include_profile_notes,
            ),
            "actions": _reviewed_actions(draft),
        }
    report = SelectionReport.from_json(selection_bytes)
    runs = _run_reviews(assessment)
    definitions = _policy_checks(report.policy, report.bindings)
    check_runs = {name: runs[check["run"]] for name, check in definitions.items()}

    candidates = list(_reviewed_candidates(assessment.inputs, include_proposal_details))
    for candidate, decision in zip(candidates, report.candidates, strict=True):
        candidate["checks"] = {
            name: _reviewed_check(
                check, check_runs[name], candidate["token"], definitions[name]["output"]
            )
            for name, check in decision["checks"].items()
        }
    return {
        "round_sha256": _round_digest(draft),
        "snapshot_id": draft["snapshot_id"],
        **_reviewed_composition(assessment, include_composition_sources),
        **_reviewed_profile_notes(runs, include_profile_notes, definitions),
        "selection_purpose": draft["selection_purpose"],
        "selected": draft["selected"],
        "checks": {
            name: {
                **check,
                "provider": check_runs[name].run.provenance.provider,
                "bundle_id": check_runs[name].run.provenance.bundle_id,
                "evidence_kind": check_runs[name].run.provenance.evidence_kind,
            }
            for name, check in definitions.items()
        },
        "candidates": candidates,
        "actions": _reviewed_actions(draft),
    }


def _reviewed_actions(draft):
    return [
        {
            "index": index,
            "token": action["source_occurrence"]["token"],
            "action": action["action"],
            "reason": action["reason"],
        }
        for index, action in enumerate(draft["actions"])
    ]


def _reviewed_check(check, review, token, output):
    result = {
        "outcome": check["outcome"],
        "evaluated_sequence": review.run.views.get(token, {}).get("sequence"),
        **review.occurrence(token),
        "evidence": [
            {"row_index": row["row_index"], "status_reason": row["status_reason"]}
            for row in check["evidence"]
        ],
    }
    if "value" in check:
        result["value"] = check["value"]
    else:
        result["reasons"] = list(check["reasons"])
    declaration = review.statuses.get(token, {}).get(output)
    if declaration is not None:
        result["field_status"] = dict(declaration)
    return result


def _reviewed_links(run, token):
    result = {}
    reuse = _recorded_reuse(run, token)
    if reuse is not None:
        result["round_reuse"] = reuse
    batch = run.details.get("round_assessment_batch")
    if isinstance(batch, Mapping) and isinstance(batch.get(token), Mapping):
        saved = batch[token]
        action = saved.get("action")
        if isinstance(action, Mapping) and action.get("token") == token:
            result["round_assessment"] = {
                "round_sha256": action.get("round_sha256"),
                "action_index": action.get("index"),
                "saved_assessment_sha256": saved.get("result_file_sha256"),
                "saved_run_id": saved.get("result_run_id"),
            }
    return result


def _recorded_reuse(run, token):
    reuse = run.details.get("round_reuse")
    batch = run.details.get("round_reuse_batch")
    if reuse is None and isinstance(batch, Mapping):
        reuse = batch.get(token)
    if not isinstance(reuse, Mapping):
        return None
    action = reuse.get("source_action")
    if isinstance(action, Mapping):
        if reuse.get("destination_token") != token:
            return None
        reference = {
            "source_round_sha256": action.get("round_sha256"),
            "source_token": action.get("token"),
            "destination_round_sha256": reuse.get("destination_round_sha256"),
            "saved_assessment_sha256": reuse.get("result_file_sha256"),
            "saved_run_id": reuse.get("result_run_id"),
            "status": reuse.get("status"),
        }
    else:
        link = run.views.get(token, {}).get("round_reuse")
        if not isinstance(link, Mapping) or link.get("destination_token") != token:
            return None
        reference = {
            "source_round_sha256": link.get("source_round_sha256"),
            "source_token": link.get("source_token"),
            "destination_round_sha256": link.get("destination_round_sha256"),
            "saved_assessment_sha256": link.get("pose_assessment_file_sha256"),
            "saved_run_id": link.get("pose_run_id"),
        }
    return (
        reference
        if all(isinstance(value, str) and value for value in reference.values())
        else None
    )


def _verified_action(sources, index, operation):
    draft = verify_round(*sources)
    return _action_at(draft, index, operation), _round_digest(draft)


def _action_at(draft, index, operation):
    if type(index) is not int or not 0 <= index < len(draft["actions"]):
        raise ValueError("Action index is outside the verified round")
    action = draft["actions"][index]
    if action["action"] != operation:
        article = "an" if operation == "assess" else "a"
        raise ValueError(f"This operation requires {article} {operation} action")
    return action
