"""Check a proposed benchmark register against planned or saved assessment data."""

import argparse
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path
from typing import NamedTuple

from devtools.assessment_coverage import (
    checked_fields,
    declarations_sha256,
    example_assessment,
)
from peptidemt import AssessmentSet
from peptidemt._data import load_json
from peptidemt.evidence import RecordRef, SourceRef

EXAMPLE = (
    Path(__file__).resolve().parents[1]
    / "devguide/evidence/benchmark_study_example_2026_12_27.json"
)
_MEASURED = {"measured_positive", "measured_negative"}
_OUTCOMES = _MEASURED | {"unlabelled", "assumed_background"}
_ROLES = {"training", "tuning", "evaluation", "no_known_use", "unknown"}


def _object(value, keys, name):
    if not isinstance(value, dict) or set(value) != keys:
        raise ValueError(f"Unexpected or missing fields in {name}")


def _text(value, name):
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise ValueError(f"Invalid {name}")


def _read_study(raw):
    study = load_json(raw)
    _object(
        study,
        set(
            "schema study_id question unit endpoint context missing_policy snapshot_id "
            "declarations_sha256 fields source references unlinked".split()
        ),
        "study",
    )
    if study["schema"] != "peptidemt.dev.benchmark_study@1":
        raise ValueError("Unsupported study schema")
    if (
        study["unit"] != "source_observation"
        or study["missing_policy"] != "retain_and_report"
    ):
        raise ValueError("Unsupported unit or missing-data policy")
    for key in ("study_id", "question", "endpoint", "context"):
        _text(study[key], key)
    _object(study["source"], {"source_id", "version"}, "source")
    _text(study["source"]["version"], "source version")
    SourceRef(**study["source"])
    for key in ("references", "unlinked"):
        if not isinstance(study[key], dict):
            raise ValueError(f"Expected a mapping for {key}")
    return study


def _validate_register(study, tokens, runs):
    assigned = set(study["unlinked"])
    for reason in study["unlinked"].values():
        _text(reason, "unlinked reason")
    owners = {}
    for ref_id, ref in study["references"].items():
        _text(ref_id, "reference ID")
        _object(ref, {"links", "basis", "outcome", "prior_use"}, "reference")
        _text(ref["basis"], "link basis")
        _text(ref["outcome"], "outcome")
        if ref["outcome"] not in _OUTCOMES:
            raise ValueError("Unknown reference outcome")
        _object(ref["prior_use"], runs, "prior use")
        for item in ref["prior_use"].values():
            _object(item, {"role", "basis"}, "prior-use declaration")
            _text(item["role"], "prior-use role")
            _text(item["basis"], "prior-use basis")
            if item["role"] not in _ROLES:
                raise ValueError("Unknown prior-use role")
        if not isinstance(ref["links"], dict) or not ref["links"]:
            raise ValueError("A reference needs at least one occurrence link")
        for token, locator in ref["links"].items():
            if token in assigned:
                raise ValueError("An occurrence was assigned more than once")
            assigned.add(token)
            record = RecordRef(**study["source"], locator=locator)
            if owners.setdefault(record, ref_id) != ref_id:
                raise ValueError("One source record has conflicting reference IDs")
    if assigned != set(tokens):
        raise ValueError(
            "Account for every occurrence in the declared snapshot exactly once"
        )


def _summarize(study, tokens):
    # Intersect at the occurrence level first. Two disjoint rows that happen to
    # cite one observation cannot supply a pair of checked outputs.
    position = {token: i for i, token in enumerate(tokens)}
    groups = {}
    outcomes = Counter()
    histories = {}
    for ref_id, ref in study["references"].items():
        touched = position.keys() & ref["links"].keys()
        if not touched:
            continue
        groups[ref_id] = sorted(touched, key=position.__getitem__)
        outcomes[ref["outcome"]] += 1
        if ref["outcome"] in _MEASURED:
            histories[ref_id] = {k: v["role"] for k, v in ref["prior_use"].items()}
    return {
        "occurrences": len(tokens),
        "unlinked": [t for t in tokens if t in study["unlinked"]],
        "reference_count": len(groups),
        "reference_tokens": groups,
        "outcomes": {key: outcomes[key] for key in sorted(_OUTCOMES)},
        "measured": len(histories),
        "measured_prior_use": histories,
        "measured_with_development_use": [
            ref
            for ref, roles in histories.items()
            if {"training", "tuning"}.intersection(roles.values())
        ],
        "measured_with_unknown_history": [
            ref for ref, roles in histories.items() if "unknown" in roles.values()
        ],
    }


def reference_history(study, reference_ids, *, runs=None):
    """Count declared uses by class on a subset of an inspected register.

    Count a measured ID once even when it occurs repeatedly. The requested
    runs determine the order of joint roles. Empty groups retain all runs.
    """
    if isinstance(reference_ids, (str, bytes)):
        raise TypeError("Supply a collection of reference IDs")
    registered = [run for run, _ in study["fields"]]
    if isinstance(runs, (str, bytes)):
        raise TypeError("Supply a sequence of run IDs")
    runs = registered if runs is None else list(runs)
    if not runs or len(set(runs)) != len(runs) or set(runs) - set(registered):
        raise ValueError("Expected distinct registered runs")
    empty = dict.fromkeys(sorted(_MEASURED), 0)
    per_run = {run: {} for run in runs}
    joint = {}
    for ref_id in dict.fromkeys(reference_ids):
        ref = study["references"][ref_id]
        outcome = ref["outcome"]
        if outcome not in _MEASURED:
            continue
        pattern = tuple(ref["prior_use"][run]["role"] for run in runs)
        for run, role in zip(runs, pattern, strict=True):
            per_run[run].setdefault(role, empty.copy())[outcome] += 1
        joint.setdefault(pattern, empty.copy())[outcome] += 1
    return {
        "per_run": per_run,
        "joint": [
            {"roles": dict(zip(runs, pattern, strict=True)), **joint[pattern]}
            for pattern in sorted(joint)
        ],
    }


def audit_study(
    study_bytes: bytes,
    assessment_bytes: bytes,
    *,
    with_results=False,
    expected_study_sha256: str | None = None,
    include_history: bool = False,
) -> dict:
    """Check one versioned register and an explicit, ordered assessment pool.

    The default checks a plan with no result rows, statuses or failures.
    Replay recomputes coverage from the saved file. Prior use is a declaration,
    never a proof of independence. No labels are inferred and no metric is run.
    With include_history, each measured observation contributes to one joint
    pattern and one role for each run, regardless of its number of links.
    """
    if type(include_history) is not bool:
        raise TypeError("include_history must be a bool")
    review = inspect_study(
        study_bytes,
        assessment_bytes,
        with_results=with_results,
        expected_study_sha256=expected_study_sha256,
    )
    if include_history:
        for key in ("population", "shared"):
            if key in review.report:
                group = review.report[key]
                group["history"] = reference_history(
                    review.study, group["measured_prior_use"]
                )
    return review.report


class StudyInspection(NamedTuple):
    """Only report and coverage are summaries. The other fields hold source data."""

    report: dict
    study: dict
    coverage: dict | None
    values: dict


def inspect_study(
    study_bytes: bytes,
    assessment_bytes: bytes,
    *,
    with_results=False,
    expected_study_sha256: str | None = None,
    include_pair_views: bool = False,
    include_costs: bool = False,
) -> StudyInspection:
    """Check a study once and retain local evidence for a downstream comparison."""
    if not isinstance(study_bytes, bytes) or not isinstance(assessment_bytes, bytes):
        raise TypeError("Supply study and assessment bytes")
    if type(with_results) is not bool:
        raise TypeError("with_results must be a bool")
    if type(include_pair_views) is not bool:
        raise TypeError("include_pair_views must be a bool")
    if type(include_costs) is not bool:
        raise TypeError("include_costs must be a bool")
    if include_costs and not with_results:
        raise ValueError("Cost reporting requires a saved assessment replay")
    study_digest = sha256(study_bytes).hexdigest()
    if expected_study_sha256 is not None and study_digest != expected_study_sha256:
        raise ValueError("Study file differs from the expected SHA-256")
    study = _read_study(study_bytes)
    fields = study["fields"]
    coverage, values = None, {}
    if with_results:
        coverage, values = checked_fields(
            assessment_bytes,
            fields=fields,
            include_pair_views=include_pair_views,
            include_costs=include_costs,
        )
        digest = coverage["declarations_sha256"]
        snapshot_id = coverage["snapshot_id"]
        tokens = list(coverage["records"])
    else:
        planned = AssessmentSet.from_json(assessment_bytes)
        if any(
            r.rows
            or r.failures
            or r.operation_failure
            or r.details.get("output_status")
            for r in planned.runs
        ):
            raise ValueError("A plan cannot contain results, statuses or failures")
        digest = declarations_sha256(planned, fields=fields)
        snapshot_id = planned.snapshot_id
        tokens = [item.token for item in planned.inputs]
    if study["snapshot_id"] != snapshot_id or study["declarations_sha256"] != digest:
        raise ValueError("Assessment declarations do not match the study")
    _validate_register(study, tokens, {run_id for run_id, _ in fields})
    report = {
        "study_id": study["study_id"],
        "study_sha256": study_digest,
        "study_hash_checked": expected_study_sha256 is not None,
        "assessment_file_sha256": sha256(assessment_bytes).hexdigest(),
        "snapshot_id": snapshot_id,
        "declarations_sha256": digest,
        "source": study["source"],
        "fields": fields,
        "population": _summarize(study, tokens),
    }
    if with_results:
        shared = [
            token
            for token, cells in coverage["records"].items()
            if all(cell["passes_checks"] for cell in cells.values())
        ]
        report["shared"] = _summarize(study, shared)
    return StudyInspection(report, study, coverage, values)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--example", action="store_true", help="Use the invented X/Y register"
    )
    parser.add_argument("--study", type=Path)
    parser.add_argument("--assessment", type=Path)
    parser.add_argument(
        "--expected-study-sha256",
        help="Check the exact study file against an earlier digest",
    )
    parser.add_argument(
        "--with-results", action="store_true", help="Replay saved results"
    )
    parser.add_argument(
        "--history",
        action="store_true",
        help="Show prior use across runs by measured class, counting references once",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if args.example and (args.study or args.assessment):
        parser.error("Use the example or supply both files")
    if not args.example and not (args.study and args.assessment):
        parser.error("Supply --study and --assessment or use --example")
    try:
        if args.example:
            study = EXAMPLE.read_bytes()
            source, _ = example_assessment(include_results=args.with_results)
        else:
            study = args.study.read_bytes()
            source = args.assessment.read_bytes()
        report = audit_study(
            study,
            source,
            with_results=args.with_results,
            expected_study_sha256=args.expected_study_sha256,
            include_history=args.history,
        )
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(report, indent=2, allow_nan=False))
        return
    print(f"Study: {report['study_id']!r}   SHA-256: {report['study_sha256']}")
    print(
        "Earlier digest matched."
        if report["study_hash_checked"]
        else "No earlier digest supplied."
    )
    for key in ("population", "shared"):
        if key in report:
            group = report[key]
            print(
                f"{key.capitalize()}: {group['occurrences']} occurrences, "
                f"{len(group['unlinked'])} unlinked, {group['reference_count']} references, "
                f"{group['measured']} measured"
            )
            print("  Outcomes:", group["outcomes"])
            print(
                "  Measured references with development use:",
                len(group["measured_with_development_use"]),
            )
            print(
                "  Measured references with unknown history:",
                len(group["measured_with_unknown_history"]),
            )
            if args.history:
                print("  Joint prior use by measured reference:")
                if not group["history"]["joint"]:
                    print("    No measured references")
                for row in group["history"]["joint"]:
                    roles = ", ".join(
                        f"{run!r}={role}" for run, role in row["roles"].items()
                    )
                    print(
                        f"    {roles}: {row['measured_positive']} positive, "
                        f"{row['measured_negative']} negative"
                    )
    print(
        "Use histories can overlap. No independence or performance estimate is inferred."
    )


if __name__ == "__main__":
    main()
