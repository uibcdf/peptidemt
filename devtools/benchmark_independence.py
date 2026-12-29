"""Check a proposed independent panel before receiving any results."""

import argparse
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path

from devtools.benchmark_replay import verify_report
from devtools.benchmark_study import inspect_study
from peptidemt._data import load_json
from peptidemt.evidence import EvidenceSnapshotError, RecordRef, open_snapshot


def _read_evidence(raw, audit):
    if raw is None:
        return {}
    if not isinstance(raw, bytes):
        raise TypeError("Supply evidence bytes")
    data = load_json(raw)
    if (
        not isinstance(data, dict)
        or data.get("schema") != "peptidemt.dev.independence_evidence@1"
    ):
        raise ValueError("Unsupported independence evidence schema")
    if data.get("study_sha256") != audit["study_sha256"]:
        raise ValueError("Evidence does not match the study")
    if data.get("planned_file_sha256") != audit["assessment_file_sha256"]:
        raise ValueError("Evidence does not match the planned assessment")
    if data.keys() - {
        "schema",
        "study_sha256",
        "planned_file_sha256",
        "selection",
        "units",
        "groups",
        "development",
        "evaluation",
    }:
        raise ValueError("Unexpected independence evidence field")
    for key in ("groups", "development", "evaluation"):
        if not isinstance(data.get(key, {}), dict):
            raise ValueError(f"Expected a mapping for {key}")
    return data


def _finding(data, key):
    if key not in data:
        return "missing", None
    item = data[key]
    if not isinstance(item, dict) or set(item) != {
        "finding",
        "source_id",
        "version",
        "locator",
    }:
        raise ValueError("A finding requires a versioned source and locator")
    if item["finding"] not in ("supports", "contradicts", "unresolved"):
        raise ValueError("Invalid finding")
    return item["finding"], RecordRef(
        item["source_id"], item["version"], item["locator"]
    )


def _record_status(lookup):
    # Only propagate fixed reason codes. Availability details can contain private text.
    coverage = lookup.coverage
    if coverage.metadata is None and coverage.reason in (
        "source_absent",
        "version_absent",
    ):
        return coverage.reason
    if lookup.record is not None and (lookup.record.issues or lookup.record.conflict):
        return "record_flagged"
    return lookup.status


def _check_sources(snapshot, study, findings):
    """Resolve each identity once, but account for every link and finding."""
    resolved = {}
    statuses, scopes, issues = Counter(), Counter(), Counter()

    def cite(section, run, ref):
        if ref not in resolved:
            lookup = snapshot.get_record(ref)
            resolved[ref] = _record_status(lookup), lookup.coverage.scope
        status, scope = resolved[ref]
        statuses[status] += 1
        if scope is not None:
            scopes[scope] += 1
        if status != "found":
            issues[section, run, status, scope] += 1

    for item in study["references"].values():
        for locator in item["links"].values():
            cite("study", None, RecordRef(**study["source"], locator=locator))
    for section, run, ref in findings:
        cite(section, run, ref)

    gaps = []
    for (section, run, reason, scope), count in issues.items():
        issue = {"section": section, "reason": reason, "count": count}
        if run is not None:
            issue["run"] = run
        if scope is not None:
            issue["search_scope"] = scope
        gaps.append(issue)
    return {
        "snapshot_id": snapshot.id,
        "citations": statuses.total(),
        "distinct_lookups": len(resolved),
        "by_status": dict(statuses),
        "by_search_scope": dict(scopes),
    }, gaps


def review_independence(
    study_bytes: bytes,
    planned_bytes: bytes,
    *,
    evidence_bytes: bytes | None = None,
    expected_study_sha256: str | None = None,
    snapshot_path: str | Path | None = None,
    expected_snapshot_id: str | None = None,
    expected_report_bytes: bytes | None = None,
) -> dict:
    """Report contradictions and missing documentation for the full planned panel.

    The study fixes all run and reference identities. Check every declared use,
    even on unlabelled records. Group counts cover measured references only.
    A complete record still needs human review. Plans containing results are
    rejected and no metric is calculated.

    Optionally verify all citations against a pinned local evidence snapshot.
    Supply an earlier JSON report to require an exact replay of its contents.
    """
    if (snapshot_path is None) != (expected_snapshot_id is None):
        raise ValueError("Supply both the evidence snapshot path and its expected ID")
    review = inspect_study(
        study_bytes, planned_bytes, expected_study_sha256=expected_study_sha256
    )
    audit = review.report
    population = audit["population"]
    evidence = _read_evidence(evidence_bytes, audit)
    conflicts, gaps, citations = [], [], []

    def check(section, run=None):
        if run is None:
            finding, ref = _finding(evidence, section)
        else:
            finding, ref = _finding(evidence.get(section, {}), run)
        if ref is not None:
            citations.append((section, run, ref))
        if finding != "supports":
            issue = {"section": section, "reason": finding}
            if run is not None:
                issue["run"] = run
            (conflicts if finding == "contradicts" else gaps).append(issue)
        return finding

    selection = check("selection")
    units = check("units")
    if population["unlinked"]:
        gaps.append(
            {
                "section": "selection",
                "reason": "unlinked_occurrences",
                "count": len(population["unlinked"]),
            }
        )

    measured = population["measured_prior_use"]
    groups = evidence.get("groups", {})
    if groups.keys() - measured.keys():
        raise ValueError("Groups must refer to measured references in this study")
    if any(
        not isinstance(group, str) or not group or group.strip() != group
        for group in groups.values()
    ):
        raise ValueError("Invalid observation group ID")
    sizes = Counter(groups.values())
    if not measured:
        gaps.append({"section": "units", "reason": "no_measured_references"})
    if len(groups) != len(measured):
        gaps.append(
            {
                "section": "units",
                "reason": "missing_groups",
                "count": len(measured) - len(groups),
            }
        )

    development = evidence.get("development", {})
    evaluation = evidence.get("evaluation", {})
    methods = {}
    for run, _ in audit["fields"]:
        roles = Counter(
            ref["prior_use"][run]["role"] for ref in review.study["references"].values()
        )
        for role in ("training", "tuning", "unknown"):
            if roles[role]:
                issue = {
                    "section": "development",
                    "run": run,
                    "reason": role,
                    "count": roles[role],
                }
                (gaps if role == "unknown" else conflicts).append(issue)
        methods[run] = {
            "references_by_role": dict(roles),
            "development": check("development", run),
            "evaluation": check("evaluation", run) if roles["evaluation"] else None,
        }
    if development.keys() - methods.keys():
        raise ValueError("Development evidence refers to an unregistered run")
    if any(
        run not in methods or methods[run]["evaluation"] is None for run in evaluation
    ):
        raise ValueError("Evaluation evidence requires declared prior evaluation")

    source_check = None
    if snapshot_path is not None:
        try:
            with open_snapshot(
                snapshot_path, expected_id=expected_snapshot_id
            ) as snapshot:
                source_check, source_gaps = _check_sources(
                    snapshot, review.study, citations
                )
        except EvidenceSnapshotError as exc:
            raise ValueError("Cannot verify the pinned evidence snapshot") from exc
        gaps.extend(source_gaps)

    if conflicts:
        status = "conflict"
    elif gaps:
        status = "incomplete"
    else:
        status = "ready_for_review"

    report = {
        "schema": "peptidemt.dev.independence_review@1",
        "scope": "planned_panel_documentation",
        "study_id": audit["study_id"],
        "study_sha256": audit["study_sha256"],
        "declarations_sha256": audit["declarations_sha256"],
        "planned_file_sha256": audit["assessment_file_sha256"],
        "evidence_sha256": sha256(evidence_bytes).hexdigest()
        if evidence_bytes is not None
        else None,
        "status": status,
        "conflicts": conflicts,
        "gaps": gaps,
        "occurrences": population["occurrences"],
        "references": population["reference_count"],
        "outcomes": population["outcomes"],
        "selection": selection,
        "units": units,
        "measured": len(measured),
        "grouped": len(groups),
        "groups": len(sizes),
        "groups_with_repeats": sum(n > 1 for n in sizes.values()),
        "methods": methods,
    }
    if source_check is not None:
        report["source_check"] = source_check
    if expected_report_bytes is not None:
        verify_report(expected_report_bytes, report, kind="review")
    return report


def _summary(report):
    print(f"Independence review for {report['study_id']!r}: {report['status']}")
    print(f"Study SHA-256: {report['study_sha256']}")
    print(f"Planned file SHA-256: {report['planned_file_sha256']}")
    print(f"Evidence SHA-256: {report['evidence_sha256'] or 'not supplied'}")
    if "source_check" in report:
        check = report["source_check"]
        print(f"Evidence snapshot: {check['snapshot_id']}")
        print(
            f"{check['citations']} citations, {check['distinct_lookups']} distinct lookups"
        )
        print(f"Citation status: {check['by_status']}")
        print(f"Search scope: {check['by_search_scope']}")
    else:
        print("Cited records were not checked against a snapshot.")
    print(
        f"{report['occurrences']} occurrences, {report['references']} references, "
        f"{report['measured']} measured"
    )
    print(
        f"Grouped references: {report['grouped']}    Groups: {report['groups']}    "
        f"Groups with multiple references: {report['groups_with_repeats']}"
    )
    for run, method in report["methods"].items():
        print(f"  {run!r} prior use: {method['references_by_role']}")
    for key in ("conflicts", "gaps"):
        for issue in report[key]:
            scope = issue["section"]
            if "run" in issue:
                scope += f" for {issue['run']!r}"
            if "search_scope" in issue:
                scope += f" in {issue['search_scope']}"
            count = f" ({issue['count']})" if "count" in issue else ""
            print(f"{key.capitalize()} | {scope} | {issue['reason']}{count}")
    print("The meaning of the records and independence require scientific review.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--example",
        nargs="?",
        const="ab",
        choices=("ab", "abc", "xy"),
        help="Use the invented A/B, A/B/C or X/Y study plan",
    )
    parser.add_argument("--study", type=Path)
    parser.add_argument(
        "--assessment", type=Path, help="Planned AssessmentSet with empty runs"
    )
    parser.add_argument(
        "--expected-study-sha256", help="Check the earlier study digest"
    )
    parser.add_argument(
        "--evidence", type=Path, help="Study-specific record of evidence"
    )
    parser.add_argument("--snapshot", type=Path, help="Local SQLite evidence snapshot")
    parser.add_argument(
        "--expected-snapshot-id", help="Required logical ID for --snapshot"
    )
    parser.add_argument(
        "--verify-report", type=Path, help="Require a match to an earlier JSON review"
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.example:
            if args.study or args.assessment:
                parser.error("Use an example or a study and assessment file")
            from devtools.benchmark_examples import example_files

            study, planned, _ = example_files(args.example, include_results=False)
        else:
            if not args.study or not args.assessment:
                parser.error("Supply --example or both --study and --assessment")
            study, planned = args.study.read_bytes(), args.assessment.read_bytes()
        report = review_independence(
            study,
            planned,
            evidence_bytes=args.evidence.read_bytes() if args.evidence else None,
            expected_study_sha256=args.expected_study_sha256,
            snapshot_path=args.snapshot,
            expected_snapshot_id=args.expected_snapshot_id,
            expected_report_bytes=args.verify_report.read_bytes()
            if args.verify_report
            else None,
        )
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(report, indent=2, allow_nan=False))
    else:
        _summary(report)
        if args.verify_report:
            print("The saved report matches this review.")


if __name__ == "__main__":
    main()
