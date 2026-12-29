"""Audit which saved assessment fields overlap, without scoring or selecting."""

import argparse
import json
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import replace
from hashlib import sha256
from itertools import combinations
from pathlib import Path

from devtools.benchmark_costs import execution_costs, print_costs
from devtools.benchmark_replay import verify_report
from peptidemt import AssessmentSet


def _resolve(snapshot, fields):
    if not isinstance(fields, Sequence) or isinstance(fields, (str, bytes)):
        raise TypeError("Supply an ordered sequence of (run ID, output key) pairs")
    runs = {r.run_id: r for r in snapshot.runs}
    profiles = {p.profile_id: p for p in snapshot.profiles}
    columns = {}
    for pair in fields:
        if not isinstance(pair, (tuple, list)) or len(pair) != 2:
            raise ValueError("Supply (run ID, output key) pairs")
        run_id, key = pair
        if not isinstance(run_id, str) or not isinstance(key, str):
            raise TypeError("Run IDs and output keys must be strings")
        if run_id in columns:
            raise ValueError(f"Select only one output per run: {run_id!r}")
        if run_id not in runs:
            raise ValueError(f"Unknown run: {run_id!r}")
        run = runs[run_id]
        profile = profiles.get(run.profile_id)
        if profile is None or profile.version not in (1, 2):
            raise ValueError(f"Cannot check profile for run {run_id!r}")
        output = next((o for o in profile.outputs if o.key == key), None)
        if output is None:
            raise ValueError(f"Unknown output {key!r} for run {run_id!r}")
        columns[run_id] = (run, profile, output)
    if len(columns) < 2:
        raise ValueError("Select at least two distinct runs")
    return columns


def _declarations_sha256(snapshot, columns):
    profiles = {profile.profile_id: profile for _, profile, _ in columns.values()}
    declarations = AssessmentSet(
        snapshot.snapshot_id,
        snapshot.inputs,
        tuple(profiles.values()),
        tuple(
            replace(
                run,
                provenance=replace(run.provenance, details={}),
                rows=(),
                failures={},
                operation_failure=None,
                details={},
            )
            for run, _, _ in columns.values()
        ),
        details={"selected_outputs": [output.key for _, _, output in columns.values()]},
    )
    return sha256(declarations.to_json().encode()).hexdigest()


def declarations_sha256(snapshot: AssessmentSet, *, fields) -> str:
    """Bind ordered inputs, selected profiles, views and requests before results.

    Run and provenance details can include execution data. Only the explicit
    provenance fields enter this digest. Keep the full file for exact replay.
    """
    return _declarations_sha256(snapshot, _resolve(snapshot, fields))


def _sequence_comparison(columns, token, runs):
    sequences = [columns[name][0].views.get(token, {}).get("sequence") for name in runs]
    stated = {s for s in sequences if s}
    if len(stated) > 1:
        return "different"
    return "same_text" if all(sequences) else "incomplete"


def _cell(rows, findings, requested, operation_failure, declaration):
    issues = set(findings)
    if not requested:
        issues.add("not_requested")
    if operation_failure:
        issues.add("operation_failure")
    for row in rows:
        issues.update(reason.partition(":")[0] for reason in row.issues)
    # A declaration can survive even when the provider returned no row.
    if declaration:
        issues.add("output_status")
    return {
        "requested": requested,
        "row_indices": [row.row_index for row in rows],
        "passes_checks": len(rows) == 1 and rows[0].passes_checks,
        "status": declaration["status"] if declaration else None,
        "issues": sorted(issues),
    }


def assessment_coverage(
    source: bytes,
    *,
    fields,
    include_costs: bool = False,
    expected_report_bytes: bytes | None = None,
) -> dict:
    """Review explicit (run ID, output key) pairs from one saved AssessmentSet.

    Each occurrence counts once per run. A field passes only when there is
    exactly one AssessmentValue and it passes the existing receiving checks.
    Counts describe the saved file, without a judgement of comparability.
    The digest binds the exact input bytes. Keep them for full diagnostics.
    """
    report, _ = checked_fields(source, fields=fields, include_costs=include_costs)
    if expected_report_bytes is not None:
        verify_report(expected_report_bytes, report, kind="coverage report")
    return report


def checked_fields(
    source: bytes, *, fields, include_pair_views=False, include_costs=False
) -> tuple[dict, dict]:
    """Return coverage and a separate in-memory index of passing field values.

    Keys are (occurrence token, run ID) for the one selected output per run.
    Keep the values local to the analysis. They are absent from coverage JSON.
    With include_pair_views, each pair also has a declared_sequences map for
    just its passing tokens, independent of any other selected run.
    With include_costs, report saved supervision for just the selected runs.
    """
    if type(include_costs) is not bool:
        raise TypeError("include_costs must be a bool")
    if type(include_pair_views) is not bool:
        raise TypeError("include_pair_views must be a bool")
    if not isinstance(source, bytes):
        raise TypeError("Supply saved assessment bytes")
    snapshot = AssessmentSet.from_json(source)
    columns = _resolve(snapshot, fields)
    values = defaultdict(list)
    for value in snapshot.values:
        if value.run_id in columns and value.output_key == columns[value.run_id][2].key:
            values[value.run_id, value.token].append(value)

    findings = defaultdict(set)
    unmatched = defaultdict(list)
    for run_id, token, index, reason in snapshot.findings:
        if reason == "unknown_provider_token":
            unmatched[run_id].append(index)
        elif token is not None:
            findings[run_id, token].add(reason.partition(":")[0])

    tokens = [item.token for item in snapshot.inputs]
    records = {token: {} for token in tokens}
    requests, passes, summaries = {}, {}, {}
    for run_id, (run, profile, output) in columns.items():
        requests[run_id] = set(
            tokens if run.requested_tokens is None else run.requested_tokens
        )
        passes[run_id] = set()
        statuses = run.details.get("output_status", {}) if profile.version == 2 else {}
        reasons, status_counts = Counter(), Counter()
        returned = 0
        for token in tokens:
            rows = values.get((run_id, token), ())
            cell = _cell(
                rows,
                findings.get((run_id, token), ()),
                token in requests[run_id],
                run.operation_failure,
                statuses.get(token, {}).get(output.key),
            )
            records[token][run_id] = cell
            if rows:
                returned += 1
            if cell["passes_checks"]:
                passes[run_id].add(token)
            reasons.update(cell["issues"])
            if cell["status"]:
                status_counts[cell["status"]] += 1
        summaries[run_id] = {
            "provider": run.provenance.provider,
            "bundle_id": run.provenance.bundle_id,
            "evidence_kind": run.provenance.evidence_kind,
            "profile_id": profile.profile_id,
            "profile_version": profile.version,
            "output_key": output.key,
            "kind": output.kind,
            "operation_failed": run.operation_failure is not None,
            "provider_rows": len(run.rows),
            "unmatched_row_indices": unmatched[run_id],
            "requested": len(requests[run_id]),
            "returned": returned,
            "passed": len(passes[run_id]),
            "issue_counts": dict(reasons),
            "status_counts": dict(status_counts),
        }

    common = set.intersection(*passes.values())
    report = {
        "source_sha256": sha256(source).hexdigest(),
        "declarations_sha256": _declarations_sha256(snapshot, columns),
        "snapshot_id": snapshot.snapshot_id,
        "occurrences": len(tokens),
        "runs": summaries,
        "pairs": [
            {
                "runs": [a, b],
                "requested_both": len(requests[a] & requests[b]),
                "passed_both": len(passes[a] & passes[b]),
            }
            for a, b in combinations(columns, 2)
        ],
        "requested_all": len(set.intersection(*requests.values())),
        "passed_any": len(set.union(*passes.values())),
        "passed_all": len(common),
        "declared_sequences": {
            token: _sequence_comparison(columns, token, columns)
            for token in tokens
            if token in common
        },
        "records": records,
    }
    if include_costs:
        report["costs"] = execution_costs(
            (run for run, _, _ in columns.values()), input_tokens=tokens
        )
    if include_pair_views:
        for pair in report["pairs"]:
            a, b = pair["runs"]
            shared = passes[a] & passes[b]
            pair["declared_sequences"] = {
                token: _sequence_comparison(columns, token, (a, b))
                for token in tokens
                if token in shared
            }
    return report, {
        (token, run_id): rows[0].value
        for (run_id, token), rows in values.items()
        if token in passes[run_id]
    }


def example_assessment(*, include_results=True):
    """Return the invented assessment or just the planned runs and inputs."""
    from peptidemt import (
        AssessmentProfile,
        AssessmentRun,
        OutputDefinition,
        Provenance,
        ProviderRow,
        SequenceRecord,
        prepare_sequences,
    )

    inputs = prepare_sequences(SequenceRecord(None, header="repeat") for _ in range(6))
    profile = AssessmentProfile(
        "invented",
        (OutputDefinition("value", "raw", "Invented measurement"),),
        version=2,
    )
    tokens = [item.token for item in inputs]
    views = {token: {"provider_id": token} for token in tokens}

    def run(name, indices, **kwargs):
        if not include_results:
            indices = ()
            kwargs = {"requested_tokens": kwargs.get("requested_tokens")}
        return AssessmentRun(
            name,
            profile.profile_id,
            tuple(ProviderRow(tokens[i], {"raw": i}) for i in indices),
            Provenance("invented", name, "controlled-fixture"),
            views=views,
            **kwargs,
        )

    abstention = {"value": {"status": "abstained", "reason": "Fixture abstention"}}
    runs = (
        run(
            "X",
            (3, 2, 1, 0),
            requested_tokens=tokens[:5],
            failures={tokens[4]: "Fixture failure"},
        ),
        run("Y", (0, 1, 2, 4), details={"output_status": {tokens[3]: abstention}}),
        run("Z", (0, 1, 2, 2, 3, 5)),
    )
    snapshot = AssessmentSet("invented-overlap", inputs, (profile,), runs)
    return snapshot.to_json().encode(), [(r.run_id, "value") for r in runs]


def _overlap_matrix(report):
    runs = report["runs"]
    counts = {(name, name): run["passed"] for name, run in runs.items()}
    for pair in report["pairs"]:
        a, b = pair["runs"]
        counts[a, b] = counts[b, a] = pair["passed_both"]
    width = len(str(max(len(runs), report["occurrences"]))) + 1
    print("Occurrences passing both checks (run numbers)")
    print(" " * width + "".join(f"{i:>{width}}" for i in range(1, len(runs) + 1)))
    for i, name in enumerate(runs, 1):
        print(f"{i:>{width}}" + "".join(f"{counts[name, b]:>{width}}" for b in runs))


def _summary(report):
    print(f"Saved occurrences: {report['occurrences']}")
    print(f"File SHA-256: {report['source_sha256']}")
    for number, (name, run) in enumerate(report["runs"].items(), 1):
        print(
            f"[{number}] {name!r} / {run['output_key']!r}: {run['requested']} requested, "
            f"{run['provider_rows']} rows, {run['returned']} known occurrences with rows, "
            f"{run['passed']} passed checks"
        )
        if run["unmatched_row_indices"]:
            print(f"  Unmatched rows: {len(run['unmatched_row_indices'])}")
        if run["issue_counts"]:
            print("  Issues by occurrence:", run["issue_counts"])
        if run["status_counts"]:
            print("  Declared field statuses:", run["status_counts"])
    _overlap_matrix(report)
    print(f"Requested by all: {report['requested_all']}")
    print(f"Passed any: {report['passed_any']}    Passed all: {report['passed_all']}")
    print(
        "Declared sequence comparisons among shared records:",
        dict(Counter(report["declared_sequences"].values())),
    )
    print("These counts describe receiving checks only. Use --json for diagnostics.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument(
        "assessment", type=Path, nargs="?", help="Saved AssessmentSet JSON file"
    )
    source.add_argument("--example", action="store_true", help="Use invented data")
    parser.add_argument(
        "--field",
        nargs=2,
        action="append",
        metavar=("RUN", "OUTPUT"),
        help="Select one field per run. Repeat for at least two runs.",
    )
    parser.add_argument(
        "--costs", action="store_true", help="Summarize recorded execution costs"
    )
    parser.add_argument(
        "--verify-report",
        type=Path,
        help="Require a match to an earlier JSON coverage report",
    )
    parser.add_argument(
        "--json", action="store_true", help="Include per-occurrence diagnostics as JSON"
    )
    args = parser.parse_args(argv)
    if args.example and args.field:
        parser.error("The example has fixed fields")
    try:
        raw, fields = (
            example_assessment()
            if args.example
            else (args.assessment.read_bytes(), args.field or [])
        )
        report = assessment_coverage(
            raw,
            fields=fields,
            include_costs=args.costs,
            expected_report_bytes=args.verify_report.read_bytes()
            if args.verify_report
            else None,
        )
    except (OSError, TypeError, ValueError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(report, indent=2, allow_nan=False))
    else:
        _summary(report)
        if args.costs:
            print_costs(report["costs"])
        if args.verify_report:
            print("The saved report matches this coverage audit.")


if __name__ == "__main__":
    main()
