"""Prepare and verify portable peptide design rounds from saved evidence."""

import json
from collections.abc import Mapping
from dataclasses import fields
from hashlib import sha256

from ._data import encode, load_json
from .assessments import AssessmentSet
from .design_selection import SelectionReport, _policy_checks

__all__ = ["prepare_round", "verify_round", "review_round"]
_SCHEMA = "peptidemt.design_round@1"


def _prepare_draft(assessment_bytes, selection_bytes, requests_bytes):
    """Return a data-only draft for the user's ordered action requests."""
    assessment = AssessmentSet.from_json(assessment_bytes)
    selection = SelectionReport.from_json(selection_bytes).replay(assessment)
    requests = load_json(requests_bytes)
    if not isinstance(requests, list):
        raise ValueError("Expected an ordered list of action requests")

    inputs = {item.token: item for item in assessment.inputs}
    selected = {
        token: selection.candidates[inputs[token].occurrence]
        for token in selection.selected
    }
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
        decision = selected[token]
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
                "selection_evidence": encode(
                    {
                        "checks": decision["checks"],
                        "matched_alternatives": decision["matched_alternatives"],
                    }
                ),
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


def verify_round(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
) -> dict:
    """Read a saved round, verify its sources and return the reproduced round.

    The source documents must match the bytes used in preparation. The round
    itself can be reformatted without changing its content. Verification replays
    the saved selection and checks the exact ordered actions and evidence.
    """
    stored = load_json(round_bytes)
    if not isinstance(stored, dict) or stored.get("schema") != _SCHEMA:
        raise ValueError("Unsupported design round schema")
    expected = prepare_round(assessment_bytes, selection_bytes, requests_bytes)
    return _verify_draft(stored, expected)


def review_round(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
) -> dict:
    """Summarize the evidence and action requests of a verified saved round.

    Accept the same four files as ``verify_round`` and return a JSON-ready
    review in candidate order. The check definitions identify their resolved
    run, output and provider. Each occurrence retains its outcomes, values
    or unresolved reasons, and row indices with any field-local reason.
    Recorded functional assessment and reuse links and pose reuse links are
    shown for their occurrences, with the digest of the saved evidence.
    These links are read from the verified assessment. Actions retain their
    original order and reasons. The review reads only the four supplied files.
    """
    draft = verify_round(assessment_bytes, selection_bytes, requests_bytes, round_bytes)
    assessment = AssessmentSet.from_json(assessment_bytes)
    report = SelectionReport.from_json(selection_bytes)
    runs = {run.run_id: run for run in assessment.runs}
    definitions = _policy_checks(report.policy, report.bindings)
    check_runs = {name: runs[check["run"]] for name, check in definitions.items()}

    return {
        "round_sha256": _round_digest(draft),
        "snapshot_id": draft["snapshot_id"],
        "selection_purpose": draft["selection_purpose"],
        "selected": draft["selected"],
        "checks": {
            name: {
                **check,
                "provider": check_runs[name].provenance.provider,
                "bundle_id": check_runs[name].provenance.bundle_id,
                "evidence_kind": check_runs[name].provenance.evidence_kind,
            }
            for name, check in definitions.items()
        },
        "candidates": [
            {
                "token": item.token,
                "sequence": item.proposal.sequence,
                "checks": {
                    name: _reviewed_check(check, check_runs[name], item.token)
                    for name, check in candidate["checks"].items()
                },
            }
            for item, candidate in zip(
                assessment.inputs, report.candidates, strict=True
            )
        ],
        "actions": [
            {
                "index": index,
                "token": action["source_occurrence"]["token"],
                "action": action["action"],
                "reason": action["reason"],
            }
            for index, action in enumerate(draft["actions"])
        ],
    }


def _reviewed_check(check, run, token):
    result = {
        "outcome": check["outcome"],
        "evidence": [
            {"row_index": row["row_index"], "status_reason": row["status_reason"]}
            for row in check["evidence"]
        ],
    }
    if "value" in check:
        result["value"] = check["value"]
    else:
        result["reasons"] = list(check["reasons"])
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
