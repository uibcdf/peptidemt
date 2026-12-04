"""Inspect saved HydrAMP attempts and compare returned children with their parents."""

import argparse
import json
from collections import defaultdict
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path

from peptidemt import HydrAMPAnalogueReceipt, ResultSet, import_macrel_assessments
from peptidemt._data import encode, load_json

_SCORES = ("amp_score", "hemolysis_score")
_NATIVE_DECISIONS = (
    "improves",
    "excludes_self",
    "projected_empty",
    "duplicate",
    "retained",
)


def _score_rows(assessment):
    rows = defaultdict(list)
    for field in assessment.values:
        if field.output_key in _SCORES:
            rows[field.token, field.output_key].append(field)
    return rows


def _score(fields):
    value = fields[0].value if len(fields) == 1 and fields[0].passes_checks else None
    return {
        "value": value,
        "rows": [
            {
                "row_index": field.row_index,
                "present": field.present,
                "native_value": encode(field.native_value),
                "issues": field.issues,
            }
            for field in fields
        ],
    }


def _native_scores(trace, provider_index, trace_row):
    return {
        key: {
            "parent": trace[f"prototype_{key}"][provider_index],
            "child": trace[key][trace_row],
        }
        for key in ("amp", "mic")
    }


def _native_attempts(receipt, source_tokens, links):
    trace = receipt.original_trace
    child_by_row = {link.trace_row: link.child_occurrence for link in links}
    first_row = {}
    attempts = []
    for row, provider_index in enumerate(trace.get("prototype_indices", ())):
        parent = receipt.submitted_parent_indices[provider_index]
        first_with_sequence = first_row.setdefault(
            (parent, trace["sequences"][row]), row
        )
        scores = _native_scores(trace, provider_index, row)
        attempts.append(
            {
                "trace_row": row,
                "provider_index": provider_index,
                "attempt_index": trace["attempt_indices"][row],
                "parent_occurrence": parent,
                "parent_source_token": source_tokens[parent],
                "child_occurrence": child_by_row.get(row),
                "first_same_sequence_trace_row": first_with_sequence,
                "native_flags": {name: trace[name][row] for name in _NATIVE_DECISIONS},
                "scores": {
                    key: {**pair, "delta": pair["child"] - pair["parent"]}
                    for key, pair in scores.items()
                },
            }
        )
    return attempts


def compare_saved_analogues(receipt_bytes, parent_bytes, child_bytes, bindings_bytes):
    """Use ordered source tokens to bind each batch-local parent to saved evidence."""
    receipt = HydrAMPAnalogueReceipt.from_json(receipt_bytes)
    parents = ResultSet.from_json(parent_bytes)
    children = ResultSet.from_json(child_bytes)
    if receipt.proposals() != children.inputs:
        raise ValueError("Child assessment inputs differ from the analogue receipt")

    child_execution = children.provenance.details.get("execution")
    if not isinstance(child_execution, str):
        child_execution = None
    no_assessment = (
        children.provenance.bundle_id == "macrel-1.6.1:unexecuted"
        and child_execution == "not-requested:no-compatible-inputs"
        and not children.rows
        and not children.failures
        and all(item.provider_sequence is None for item in children.inputs)
    )
    if (
        parents.provenance.provider != "Macrel"
        or children.provenance.provider != "Macrel"
    ):
        raise ValueError("Expected Macrel parent and child assessments")
    if (
        not no_assessment
        and parents.provenance.bundle_id != children.provenance.bundle_id
    ):
        raise ValueError("The assessments must declare the same Macrel bundle")

    source_tokens = load_json(bindings_bytes)
    if (
        not isinstance(source_tokens, list)
        or len(source_tokens) != len(receipt.parents)
        or any(not isinstance(token, str) for token in source_tokens)
        or len(set(source_tokens)) != len(source_tokens)
    ):
        raise ValueError("Supply one distinct source token for each receipt parent")
    parent_inputs = {item.token: item for item in parents.inputs}
    for item, token in zip(receipt.parents, source_tokens, strict=True):
        if token not in parent_inputs or parent_inputs[token].proposal != item.proposal:
            raise ValueError(
                f"Source proposal differs for parent {item.token}: {token}"
            )

    parent_assessment = import_macrel_assessments(parents)
    child_assessment = import_macrel_assessments(children)
    parent_rows = _score_rows(parent_assessment)
    child_rows = _score_rows(child_assessment)
    trace = receipt.original_trace
    links = receipt.links
    native_attempts = _native_attempts(receipt, source_tokens, links)
    comparisons = []
    for link in links:
        source_token = source_tokens[link.parent_occurrence]
        child_token = children.inputs[link.child_occurrence].token
        scores = {}
        for key in _SCORES:
            parent_score = _score(parent_rows[source_token, key])
            child_score = _score(child_rows[child_token, key])
            before, after = parent_score["value"], child_score["value"]
            scores[key] = {
                "parent": parent_score,
                "child": child_score,
                "delta": after - before
                if before is not None and after is not None
                else None,
            }
        comparisons.append(
            {
                "link": asdict(link),
                "parent_source_token": source_token,
                "child_token": child_token,
                "macrel": scores,
                "hydramp_native": _native_scores(
                    trace, link.provider_index, link.trace_row
                ),
            }
        )
    return {
        "receipt_id": receipt.content_id,
        "source_sha256": {
            "receipt": sha256(receipt_bytes).hexdigest(),
            "parents": sha256(parent_bytes).hexdigest(),
            "children": sha256(child_bytes).hexdigest(),
            "parent_bindings": sha256(bindings_bytes).hexdigest(),
        },
        "macrel_bundle_id": parents.provenance.bundle_id,
        "child_macrel_bundle_id": None
        if no_assessment
        else children.provenance.bundle_id,
        "child_assessment_execution": child_execution,
        "parents": [
            {**asdict(outcome), "source_token": token}
            for outcome, token in zip(receipt.outcomes, source_tokens, strict=True)
        ],
        "parent_assessment_findings": parent_assessment.findings,
        "child_assessment_findings": child_assessment.findings,
        "attempts": len(native_attempts),
        "hydramp_attempts": native_attempts,
        "comparisons": comparisons,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path, help="Saved HydrAMP analogue receipt")
    parser.add_argument("parents", type=Path, help="Saved parent Macrel ResultSet")
    parser.add_argument("children", type=Path, help="Saved child Macrel ResultSet")
    parser.add_argument(
        "bindings", type=Path, help="Ordered JSON list of parent source tokens"
    )
    args = parser.parse_args()
    try:
        report = compare_saved_analogues(
            args.receipt.read_bytes(),
            args.parents.read_bytes(),
            args.children.read_bytes(),
            args.bindings.read_bytes(),
        )
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
