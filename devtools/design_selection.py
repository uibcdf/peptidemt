"""Apply a user-supplied selection policy to saved assessments for design review."""

import argparse
import json
from hashlib import sha256
from pathlib import Path

from peptidemt import AssessmentSet, select_assessments
from peptidemt._data import encode, load_json
from peptidemt.design_selection import _decisions


def _selection_inputs(assessment_bytes, policy_bytes, bindings_bytes):
    snapshot = AssessmentSet.from_json(assessment_bytes)
    policy = load_json(policy_bytes)
    bindings = None
    if bindings_bytes is not None:
        bindings = load_json(bindings_bytes)
        if not isinstance(bindings, dict):
            raise ValueError("Expected a JSON object of evidence bindings")
    return snapshot, policy, bindings


def screen(assessment_bytes, policy_bytes, *, bindings_bytes=None):
    """Preserve the developer report and its exact source-file hashes."""
    snapshot, policy, bindings = _selection_inputs(
        assessment_bytes, policy_bytes, bindings_bytes
    )
    candidates = _decisions(snapshot, policy, bindings)
    for item in candidates:
        for check in item["checks"].values():
            check["evaluated_view"] = encode(check["evaluated_view"])
            for evidence in check["evidence"]:
                evidence["native_value"] = encode(evidence["native_value"])
    report = {
        "snapshot_id": snapshot.snapshot_id,
        "assessment_sha256": sha256(assessment_bytes).hexdigest(),
        "policy_sha256": sha256(policy_bytes).hexdigest(),
        "policy": policy,
        "selected": [
            item["token"] for item in candidates if item["matched_alternatives"]
        ],
        "candidates": candidates,
    }
    if bindings is not None:
        report["bindings"] = bindings
        report["bindings_sha256"] = sha256(bindings_bytes).hexdigest()
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assessment", type=Path, help="Saved AssessmentSet JSON")
    parser.add_argument("policy", type=Path, help="User-supplied policy JSON")
    parser.add_argument(
        "--bindings",
        type=Path,
        help="Map policy checks to the saved assessment run and output",
    )
    parser.add_argument(
        "--selection-report",
        action="store_true",
        help="Write the replayable SelectionReport used by design_round",
    )
    args = parser.parse_args()
    try:
        assessment = args.assessment.read_bytes()
        policy = args.policy.read_bytes()
        bindings = args.bindings.read_bytes() if args.bindings is not None else None
        if args.selection_report:
            snapshot, rules, evidence = _selection_inputs(assessment, policy, bindings)
            output = select_assessments(
                snapshot, policy=rules, bindings=evidence
            ).to_json()
        else:
            report = screen(assessment, policy, bindings_bytes=bindings)
            output = json.dumps(
                report, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False
            )
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(output)


if __name__ == "__main__":
    main()
