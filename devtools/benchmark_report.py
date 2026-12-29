"""Bring a benchmark plan, independence review and saved results into one report."""

import argparse
import json
import re
from collections import Counter
from hashlib import sha256
from html import escape
from pathlib import Path

from devtools.benchmark_comparison import compare_panel
from devtools.benchmark_independence import review_independence
from devtools.benchmark_replay import verify_report
from peptidemt._data import load_json

_ARCHIVE = (
    Path(__file__).resolve().parents[1]
    / "devguide/evidence/benchmark_cost_audit_2026_12_27.json"
)
_ARCHIVE_SHA256 = "24a3de8921070deb1cf00eabd0d10caccf97eeff7385adb1d2687d9179bd86bb"


def _pairs(comparison):
    if "pairs" in comparison:
        return comparison["pairs"]
    return [
        {
            "runs": [run for run, _ in comparison["study"]["fields"]],
            "overlap": comparison["overlap"],
            "contrast": comparison["contrast"],
        }
    ]


def _limitations(review, comparison):
    yield "Independence requires scientific review. The files alone cannot establish when the plan was fixed."
    if review["conflicts"]:
        yield "The documentation contains conflicts with an independent interpretation."
    if review["gaps"]:
        yield "Some planned observations or method histories lack supporting documentation."
    if "source_check" not in review:
        yield "Citations were not checked against a local snapshot."
    if review["groups_with_repeats"]:
        yield "Several measured references share a group."
    if "coverage" not in comparison:
        return
    yield "Each contrast describes only the observations shared by that pair. An overall ranking cannot be inferred."
    if any(p["contrast"]["status"] == "unavailable" for p in _pairs(comparison)):
        yield "At least one contrast is unavailable. Its reasons and coverage remain visible."
    costs = comparison["coverage"]["costs"]["totals"]
    if costs["missing_wall_measurements"] or costs["missing_rss_measurements"]:
        yield "Some costs are missing. Only recorded measurements contribute to the totals."
    if costs["reused_links"]:
        yield "Reused results contribute no new execution time."


def benchmark_report(
    study_bytes: bytes,
    planned_bytes: bytes,
    *,
    assessment: bytes | Path | None = None,
    expected_plan_bytes: bytes | None = None,
    evidence_bytes: bytes | None = None,
    snapshot_path: str | Path | None = None,
    expected_snapshot_id: str | None = None,
    all_pairs: bool = False,
    archive_costs: bool = False,
    expected_report_bytes: bytes | None = None,
) -> dict:
    """Build a plan or replay it with one saved assessment, without invoking providers.

    Use the same study, empty assessment, optional evidence and snapshot
    in both stages. Results require the complete earlier JSON plan report.
    A result path is opened only after the plan and review match. Charges
    come exclusively from the saved assessment. The optional dated D78
    summary is a separate retrospective appendix on results only.
    """
    if type(archive_costs) is not bool:
        raise TypeError("archive_costs must be a bool")
    replay = assessment is not None
    if replay != (expected_plan_bytes is not None):
        raise ValueError("Supply the saved assessment and its plan report together")
    if archive_costs and not replay:
        raise ValueError("Archived costs require a results report")

    review = review_independence(
        study_bytes,
        planned_bytes,
        evidence_bytes=evidence_bytes,
        snapshot_path=snapshot_path,
        expected_snapshot_id=expected_snapshot_id,
    )
    planned = compare_panel(study_bytes, planned_bytes, all_pairs=all_pairs)
    register = load_json(study_bytes)
    report = {
        "schema": "peptidemt.dev.benchmark_report@1",
        "stage": "plan",
        "design": {
            k: register[k]
            for k in ("question", "unit", "endpoint", "context", "missing_policy")
        },
        "independence": review,
        "comparison": planned,
        "limitations": list(_limitations(review, planned)),
    }
    if replay:
        verify_report(expected_plan_bytes, report, kind="benchmark plan report")
        raw = assessment.read_bytes() if isinstance(assessment, Path) else assessment
        result = compare_panel(
            study_bytes,
            raw,
            expected_plan_sha256=planned["plan_sha256"],
            all_pairs=all_pairs,
            include_costs=True,
        )
        report.update(
            stage="results",
            comparison=result,
            limitations=list(_limitations(review, result)),
        )
    if archive_costs:
        archive = _ARCHIVE.read_bytes()
        if sha256(archive).hexdigest() != _ARCHIVE_SHA256:
            raise ValueError("Archived cost report differs from D78")
        report["historical_costs"] = {
            "scope": "separate_retrospective_audit",
            "source_sha256": _ARCHIVE_SHA256,
            "report": load_json(archive),
        }
    if expected_report_bytes is not None:
        verify_report(expected_report_bytes, report, kind="benchmark report")
    return report


def _text(value):
    # Keep identifiers and study text in one Markdown cell.
    clean = escape(" ".join(str(value).split()), quote=False)
    return re.sub(r"([\\`*_|\[\]~])", r"\\\1", clean)


def _table(headers, rows):
    def line(row):
        return "| " + " | ".join(_text(value) for value in row) + " |"

    return "\n".join([line(headers), line(["---"] * len(headers)), *map(line, rows)])


def _counts(items):
    return (
        ", ".join(
            f"{name.replace('_', ' ')} ({count})" for name, count in items.items()
        )
        or "none"
    )


def _documentation(review):
    yield "## Independence review"
    yield (
        f"**{review['status'].replace('_', ' ').capitalize()}** · Conflicts {len(review['conflicts'])} · "
        f"Gaps {len(review['gaps'])} · Grouped references {review['grouped']} of {review['measured']} · "
        f"Groups {review['groups']}"
    )
    if review.get("source_check"):
        check = review["source_check"]
        yield f"Local snapshot {_text(check['snapshot_id'])} · {_text(_counts(check['by_status']))}."
    issues = [
        (
            kind,
            item["section"],
            item.get("run", "—"),
            item["reason"].replace("_", " "),
            item.get("count", "—"),
        )
        for kind, key in (("Conflict", "conflicts"), ("Gap", "gaps"))
        for item in review[key]
    ]
    if issues:
        yield _table(("Finding", "Section", "Run", "Reason", "Count"), issues)


def _results(comparison):
    coverage = comparison["coverage"]
    runs = coverage["runs"]
    yield "## Coverage"
    yield (
        f"Of {coverage['occurrences']} occurrences, {coverage['passed_any']} passed checks "
        f"for at least one run and {coverage['passed_all']} passed for all runs."
    )
    yield _table(
        (
            "Run",
            "Provider",
            "Bundle",
            "Field",
            "Requested",
            "Passed",
            "Field statuses",
            "Issues",
        ),
        (
            (
                run,
                r["provider"],
                r["bundle_id"],
                r["output_key"],
                r["requested"],
                r["passed"],
                _counts(r["status_counts"]),
                _counts(r["issue_counts"]),
            )
            for run, r in runs.items()
        ),
    )
    yield "One occurrence can have several issues. Status and issue counts can overlap."
    yield "## Paired comparisons"
    if "common_support" in comparison:
        common = comparison["common_support"]
        if not common["included"]:
            yield "**No labelled observation passes the comparison checks across all runs.**"
        else:
            yield f"Across all runs the shared observations include {common['positive']} positive and {common['negative']} negative."
    rows = []
    histories = comparison["study"]["population"]["measured_prior_use"]
    for pair in _pairs(comparison):
        a, b = pair["runs"]
        c = pair["contrast"]
        auc = c["roc_auc"]
        values = f"{auc[a]:.6g} / {auc[b]:.6g}" if auc else "Unavailable"
        difference = f"{c['first_minus_second']:+.6g}" if auc else "—"
        flags = [reason.replace("_", " ") for reason in c["reasons"]]
        flags.extend(f"constant {run}" for run in c["constant_runs"])
        if c["excluded"]:
            flags.append("excluded · " + _counts(Counter(c["excluded"].values())))
        # Keep the histories of included references apart from exclusions.
        uses = Counter(
            (run, histories[ref][run])
            for run in pair["runs"]
            for ref in c["included"]
            if histories[ref][run] != "no_known_use"
        )
        prior = ", ".join(
            f"{run} {role} ({count})" for (run, role), count in uses.items()
        )
        rows.append(
            (
                f"{a} / {b}",
                pair["overlap"]["all"]["both"],
                c["positive"],
                c["negative"],
                values,
                difference,
                prior or ("No known use" if c["included"] else "—"),
                ", ".join(flags) or "—",
            )
        )
    yield _table(
        (
            "Runs",
            "Both passed",
            "Positive",
            "Negative",
            "ROC-AUC",
            "First minus second",
            "Prior use among included observations",
            "Notes and exclusions",
        ),
        rows,
    )
    yield (
        "“Both passed” counts occurrences. The positive and negative columns count the "
        "observations included in each contrast. Higher values favour the positive class."
    )
    yield from _costs(coverage["costs"])


def _seconds(totals):
    value = totals["recorded_wall_seconds_sum"]
    if value is None:
        return "Unavailable"
    suffix = " (partial)" if totals["missing_wall_measurements"] else ""
    return f"{value:.8g} s{suffix}"


def _costs(costs):
    yield "## Recorded costs"
    totals = costs["totals"]
    yield (
        f"Wall sum **{_seconds(totals)}** · Timed operations {totals['wall_measurements']} · "
        f"Started {totals['started']} · Unstarted {totals['not_started']} · "
        f"Unreported {totals['unreported']} · With failures {totals['with_failures']}"
    )
    rows = []
    for name, run in costs["runs"].items():
        counts = run["totals"]
        peaks = ", ".join(
            f"{data['max_bytes'] / 2**20:.6g} MiB ({scope.replace('_', ' ')})"
            for scope, data in counts["peak_sampled_rss_by_scope"].items()
        )
        rows.append(
            (
                name,
                _seconds(counts),
                peaks or "Unavailable",
                counts["missing_wall_measurements"],
                counts["missing_rss_measurements"],
                counts["reused_links"],
            )
        )
    yield _table(
        (
            "Run",
            "Wall sum",
            "Max sampled RSS",
            "Missing times",
            "Missing peaks",
            "Reused links",
        ),
        rows,
    )
    yield (
        f"Distinct reused files {totals['distinct_reused_files']} · Rejected links {totals['rejected_reuse_links']}. "
        "Each current operation counts once."
    )


def render_markdown(report: dict) -> str:
    """Render a verified report locally. Keep the JSON for exact replay."""
    comparison = report["comparison"]
    design, study = report["design"], comparison["study"]
    review, source = report["independence"], study["source"]
    stage = report["stage"]
    sections = [
        f"# Benchmark {stage} · {_text(study['study_id'])}",
        f"**{_text(design['question'])}**",
        f"Source {_text(source['source_id'])} · version {_text(source['version'])} · "
        f"{_text(design['endpoint'])} · {_text(design['context'])}",
        f"{review['occurrences']} planned occurrences · {review['references']} references · "
        f"{review['measured']} measured · {len(study['fields'])} methods",
        *_documentation(review),
    ]
    if stage == "plan":
        sections.extend(
            [
                "## Planned comparison",
                _table(
                    ("Run", "Field", "Prior use across all references"),
                    (
                        (
                            run,
                            field,
                            _counts(review["methods"][run]["references_by_role"]),
                        )
                        for run, field in study["fields"]
                    ),
                ),
                "Retain the complete JSON plan to check the review and the comparison on replay.",
            ]
        )
    else:
        sections.extend(_results(comparison))
    identities = [
        ("Study", review["study_sha256"]),
        ("Planned assessment", review["planned_file_sha256"]),
        ("Evidence", review["evidence_sha256"] or "Absent"),
        ("Comparison plan", comparison["plan_sha256"]),
    ]
    if stage == "results":
        identities.append(("Saved assessment", study["assessment_file_sha256"]))
    sections.extend(
        [
            "## Interpretation",
            "\n".join("- " + message for message in report["limitations"]),
            "## Provenance",
            _table(("Record", "SHA-256"), identities),
        ]
    )
    if "historical_costs" in report:
        archive = report["historical_costs"]
        records = archive["report"]
        rows = []
        labels = {
            "chu": "Chu U2OS",
            "bagging": "BaggingCPP",
            "bagging_followup": "BaggingCPP follow-up",
            "sanders": "Sanders",
        }
        for key, case in records["cases"].items():
            totals = case["totals"]
            rows.append(
                (
                    labels[key],
                    totals["operations"],
                    totals["sum_then_round_seconds"],
                    totals["max_sampled_rss_mib"],
                )
            )
        total = records["totals"]
        rows.append(
            (
                "Archive total",
                total["operations"],
                total["sum_then_round_seconds"],
                total["max_sampled_rss_mib"],
            )
        )
        sections.extend(
            [
                "## Appendix · Historical costs from D78",
                "These retrospective figures are separate from the study above. They contribute no time or memory to its totals.",
                _table(
                    (
                        "Archive case",
                        "Operations",
                        "Wall sum (s)",
                        "Max sampled RSS (MiB)",
                    ),
                    rows,
                ),
                "The archive total uses unrounded times and the largest sampled peak, including the supervisor.",
                f"Archived summary SHA-256 `{archive['source_sha256']}`.",
            ]
        )
    return "\n\n".join(sections) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--example",
        nargs="?",
        const="costs",
        choices=("ab", "abc", "xy", "costs"),
        help="Use an invented case. Defaults to three runs with recorded costs.",
    )
    parser.add_argument("--study", type=Path, help="Study register")
    parser.add_argument("--planned", type=Path, help="Empty planned AssessmentSet")
    parser.add_argument(
        "--assessment", type=Path, help="Completed AssessmentSet for replay"
    )
    stage = parser.add_mutually_exclusive_group()
    stage.add_argument("--plan", action="store_true", help="Review the plan alone")
    stage.add_argument("--plan-report", type=Path, help="Full JSON report from --plan")
    parser.add_argument(
        "--all-pairs", action="store_true", help="Use the D76 all-pairs comparison"
    )
    parser.add_argument(
        "--evidence", type=Path, help="Study-specific independence evidence"
    )
    parser.add_argument("--snapshot", type=Path, help="Local evidence snapshot")
    parser.add_argument("--expected-snapshot-id", help="Required ID for --snapshot")
    parser.add_argument(
        "--archive-costs",
        action="store_true",
        help="Append the separate D78 historical summary",
    )
    parser.add_argument(
        "--json", action="store_true", help="Write complete JSON instead of Markdown"
    )
    parser.add_argument(
        "--verify-report", type=Path, help="Require a match to this earlier JSON report"
    )
    args = parser.parse_args(argv)
    try:
        if args.example:
            if args.study or args.planned or args.assessment:
                parser.error("Use an example or local study and assessment files")
            from devtools.benchmark_examples import example_files

            study, planned, assessment = example_files(
                args.example, include_results=not args.plan
            )
        else:
            if not args.study or not args.planned:
                parser.error("Supply --example or both --study and --planned")
            if args.plan and args.assessment:
                parser.error("An empty plan cannot receive --assessment")
            if not args.plan and not (args.assessment and args.plan_report):
                parser.error(
                    "Select --plan or supply both --plan-report and --assessment"
                )
            study, planned = args.study.read_bytes(), args.planned.read_bytes()
            assessment = args.assessment
        options = dict(
            evidence_bytes=args.evidence.read_bytes() if args.evidence else None,
            snapshot_path=args.snapshot,
            expected_snapshot_id=args.expected_snapshot_id,
            all_pairs=args.all_pairs or args.example in ("abc", "costs"),
        )
        expected = args.plan_report.read_bytes() if args.plan_report else None
        if args.example and not args.plan and expected is None:
            # Only the invented demonstration may construct its own plan here.
            plan = benchmark_report(study, planned, **options)
            expected = json.dumps(plan, allow_nan=False).encode()
        report = benchmark_report(
            study,
            planned,
            assessment=assessment,
            expected_plan_bytes=expected,
            archive_costs=args.archive_costs,
            expected_report_bytes=args.verify_report.read_bytes()
            if args.verify_report
            else None,
            **options,
        )
    except (OSError, TypeError, ValueError, ImportError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(report, indent=2, allow_nan=False))
    else:
        print(render_markdown(report), end="")


if __name__ == "__main__":
    main()
