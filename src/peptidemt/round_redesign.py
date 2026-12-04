"""Execute and bind explicit redesign actions with detached analogue receipts."""

from collections.abc import Callable, Sequence
from dataclasses import asdict, replace
from hashlib import sha256

from ._analogue_receiving import HydrAMPAnalogueReceipt, _record_data
from ._data import encode, load_json, nonempty_text
from .assessments import AssessmentSet
from .design_round import _action_at, _draft_json, _round_digest, verify_round
from .inputs import SequenceRecord, prepare_sequences

__all__ = [
    "bind_round_redesign",
    "redesign_round_action",
    "verify_round_redesign",
    "receive_round_redesign_batch",
]
_SCHEMA = "peptidemt.round_redesign@1"


def redesign_round_action(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    *,
    action_index: int,
    adapter: Callable[[SequenceRecord, str], HydrAMPAnalogueReceipt],
    snapshot_id: str,
) -> tuple[bytes, dict]:
    """Dispatch one verified redesign action to an explicit analogue adapter.

    The adapter receives the exact selected proposal and requested snapshot
    ID. It returns a receipt for that one parent with the same snapshot ID.
    The adapter owns its configuration, execution limits and any recorded
    interruption. Exceptions propagate to the caller.

    Save the returned receipt bytes as written and the binding as JSON.
    Use ``verify_round_redesign`` and ``receive_round_redesign_batch`` to
    reopen the result and receive its proposals without dispatching again.
    """
    draft = verify_round(assessment_bytes, selection_bytes, requests_bytes, round_bytes)
    action = _action_at(draft, action_index, "redesign")
    nonempty_text(snapshot_id, "snapshot_id")
    if snapshot_id == draft["snapshot_id"]:
        raise ValueError("Use a new snapshot ID for the redesign receipt")
    if not callable(adapter):
        raise TypeError("Expected an explicit analogue receipt adapter")

    assessment = AssessmentSet.from_json(assessment_bytes)
    parent = assessment.inputs[action["source_occurrence"]["index"]].proposal
    receipt = adapter(parent, snapshot_id)
    if not isinstance(receipt, HydrAMPAnalogueReceipt):
        raise TypeError("The redesign adapter must return a HydrAMPAnalogueReceipt")
    if receipt.snapshot_id != snapshot_id or len(receipt.parents) != 1:
        raise ValueError("Expected one receipt parent and the requested snapshot ID")
    raw = receipt.to_json().encode("utf-8")
    (binding,) = _bind_redesigns(
        draft, receipt, sha256(raw).hexdigest(), [(action_index, 0)]
    )
    return raw, binding


def bind_round_redesign(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    receipt_bytes: bytes,
    *,
    action_index: int,
    parent_index: int,
) -> dict:
    """Bind a saved HydrAMP analogue receipt to one verified redesign action.

    The caller declares the correspondence between the zero-based action index
    and parent index in the receipt. The full parent proposal must match. The
    binding pins the receipt file and records the parent outcome and its child
    links in receipt order. Preserve the receipt for the detached native data
    and proposal records. This operation reads saved data only.
    """
    draft = verify_round(assessment_bytes, selection_bytes, requests_bytes, round_bytes)
    receipt = HydrAMPAnalogueReceipt.from_json(receipt_bytes)
    (binding,) = _bind_redesigns(
        draft,
        receipt,
        sha256(receipt_bytes).hexdigest(),
        [(action_index, parent_index)],
    )
    return binding


def verify_round_redesign(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    receipt_bytes: bytes,
    binding_bytes: bytes,
) -> dict:
    """Recompute a saved binding and check its exact receipt and round sources."""
    pin = sha256(receipt_bytes).hexdigest()
    saved = _read_binding(binding_bytes, pin)
    draft = verify_round(assessment_bytes, selection_bytes, requests_bytes, round_bytes)
    receipt = HydrAMPAnalogueReceipt.from_json(receipt_bytes)
    (verified,) = _check_bindings(draft, receipt, pin, [saved])
    return verified


def receive_round_redesign_batch(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    receipt_bytes: bytes,
    bindings: Sequence[bytes],
    *,
    snapshot_id: str,
) -> AssessmentSet:
    """Build an unassessed candidate pool from one saved analogue receipt.

    Supply one or more saved bindings for distinct round actions and receipt
    parents. Proposals follow the binding order and each parent's native child
    order. The returned snapshot preserves the source occurrence and attempt
    on each child and the original parent outcomes even when the pool is
    empty. All checks use saved data.
    """
    nonempty_text(snapshot_id, "snapshot_id")
    if not isinstance(bindings, Sequence) or isinstance(bindings, (str, bytes)):
        raise TypeError("Supply an ordered sequence of saved bindings")
    if not bindings:
        raise ValueError("Supply at least one saved redesign binding")
    pin = sha256(receipt_bytes).hexdigest()
    saved = [_read_binding(raw, pin) for raw in bindings]
    draft = verify_round(assessment_bytes, selection_bytes, requests_bytes, round_bytes)
    if snapshot_id == draft["snapshot_id"]:
        raise ValueError("Use a new snapshot ID for the redesign batch")
    receipt = HydrAMPAnalogueReceipt.from_json(receipt_bytes)
    verified = _check_bindings(draft, receipt, pin, saved)
    for key in ("action_index", "receipt_parent_index"):
        if len({binding[key] for binding in verified}) != len(verified):
            raise ValueError(
                "Bindings must reference distinct actions and receipt parents"
            )

    proposals = receipt.proposals() if any(b["child_links"] for b in verified) else ()
    children = []
    for binding in verified:
        origin = {
            "round_sha256": binding["round_sha256"],
            "action_index": binding["action_index"],
            "parent_snapshot_id": draft["snapshot_id"],
            "parent_token": binding["round_parent_token"],
        }
        for link in binding["child_links"]:
            proposal = proposals[link["child_occurrence"]].proposal
            children.append(
                replace(
                    proposal, context={**proposal.context, "redesign_action": origin}
                )
            )
    return AssessmentSet(
        snapshot_id,
        prepare_sequences(children),
        details={
            "redesign": {
                "parent_snapshot_id": draft["snapshot_id"],
                "bindings": verified,
            }
        },
    )


def _read_binding(raw, receipt_sha256):
    saved = load_json(raw)
    if not isinstance(saved, dict) or saved.get("schema") != _SCHEMA:
        raise ValueError("Unsupported round redesign binding schema")
    if saved.get("receipt_sha256") != receipt_sha256:
        raise ValueError("Saved analogue receipt digest mismatch")
    return saved


def _check_bindings(draft, receipt, pin, saved):
    expected = _bind_redesigns(
        draft,
        receipt,
        pin,
        [
            (item.get("action_index"), item.get("receipt_parent_index"))
            for item in saved
        ],
    )
    if _draft_json(saved) != _draft_json(expected):
        raise ValueError("Saved redesign binding differs from verified evidence")
    return expected


def _bind_redesigns(draft, receipt, pin, addresses):
    round_sha256 = _round_digest(draft)
    outcomes = receipt.outcomes
    receipt_id = receipt.content_id
    links = {}
    for link in receipt.links:
        links.setdefault(link.parent_occurrence, []).append(asdict(link))
    result = []
    for action_index, parent_index in addresses:
        action = _action_at(draft, action_index, "redesign")
        if type(parent_index) is not int or not 0 <= parent_index < len(
            receipt.parents
        ):
            raise ValueError("Parent index is outside the analogue receipt")
        source = action["source_occurrence"]
        parent = receipt.parents[parent_index]
        if _draft_json(encode(_record_data(parent.proposal))) != _draft_json(
            source["proposal"]
        ):
            raise ValueError("Receipt parent differs from the selected round proposal")
        outcome = outcomes[parent_index]
        result.append(
            {
                "schema": _SCHEMA,
                "round_sha256": round_sha256,
                "action_index": action_index,
                "round_parent_token": source["token"],
                "receipt_sha256": pin,
                "receipt_content_id": receipt_id,
                "receipt_parent_index": parent_index,
                "outcome": {**asdict(outcome), "issues": list(outcome.issues)},
                "child_links": links.get(parent_index, []),
            }
        )
    return result
