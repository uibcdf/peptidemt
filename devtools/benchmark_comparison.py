"""Compare ordered fields in pairs on a fixed panel using saved data only."""

import argparse
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path

from depdigest import is_installed

from devtools.benchmark_costs import print_costs
from devtools.benchmark_replay import verify_report
from devtools.benchmark_study import inspect_study, reference_history

_CLASSES = {"measured_positive": 1, "measured_negative": 0}


def _plan(study_bytes, all_pairs):
    plan = {
        "schema": "peptidemt.dev.paired_plan@1",
        "study_sha256": sha256(study_bytes).hexdigest(),
        "scope": "descriptive_fixed_panel",
        "unit": "single_link_source_observation",
        "support": "measured_shared_passing",
        "views": "exclude_different_declared_sequences",
        "prior_use": "describe_all_histories",
        "weighting": "equal_per_included_reference",
        "positive": "measured_positive",
        "directions": ["higher", "higher"],
        "metric": "full_roc_auc",
        "ties": "half",
        "contrast": "first_minus_second",
    }
    if all_pairs:
        # The study digest binds the complete ordered list of runs and fields.
        plan.update(
            schema="peptidemt.dev.all_pairs_plan@1",
            directions="higher_for_each_selected_field",
            comparisons="every_pair_in_study_order",
            support="measured_shared_passing_per_pair",
            common_support="membership_and_counts_only",
        )
    return plan


def _overlap(review, runs):
    """Count occurrences, including gaps. The contrast counts source observations."""
    outcomes = {
        token: ref["outcome"]
        for ref in review.study["references"].values()
        for token in ref["links"]
    }
    groups = ("all", "measured", *review.report["population"]["outcomes"], "unlinked")
    counts = {
        name: dict.fromkeys(("both", "first_only", "second_only", "neither"), 0)
        for name in groups
    }
    for token, cells in review.coverage["records"].items():
        first, second = (cells[run]["passes_checks"] for run in runs)
        if first and second:
            category = "both"
        elif first or second:
            category = "first_only" if first else "second_only"
        else:
            category = "neither"
        outcome = outcomes.get(token, "unlinked")
        counts["all"][category] += 1
        counts[outcome][category] += 1
        if outcome in _CLASSES:
            counts["measured"][category] += 1
    return counts


def _support(review, shared_views, *, missing):
    """Use only the checked intersection for the requested runs."""
    included, excluded = {}, {}
    positives = 0
    for key, ref in review.study["references"].items():
        links = ref["links"]
        if ref["outcome"] not in _CLASSES:
            excluded[key] = ref["outcome"]
        elif len(links) != 1:
            excluded[key] = "repeated_reference"
        else:
            token = next(iter(links))
            if token not in shared_views:
                excluded[key] = missing
            elif shared_views[token] == "different":
                excluded[key] = "different_declared_views"
            else:
                included[key] = token
                positives += _CLASSES[ref["outcome"]]
    negatives = len(included) - positives
    return {
        "included": included,
        "excluded": excluded,
        "positive": positives,
        "negative": negatives,
        "positive_negative_pairs": positives * negatives,
    }


def _pair(review, runs, views):
    support = _support(review, views, missing="no_paired_result")
    reasons = []
    if any(
        review.coverage["runs"][r]["kind"] not in {"number", "integer"} for r in runs
    ):
        reasons.append("non_numeric_field")
    if not support["positive"]:
        reasons.append("no_paired_positive")
    if not support["negative"]:
        reasons.append("no_paired_negative")
    return {
        "runs": runs,
        "overlap": _overlap(review, runs),
        "contrast": {
            **support,
            "status": "unavailable",
            "reasons": reasons,
            "roc_auc": None,
            "first_minus_second": None,
            "constant_runs": [],
            "backend": None,
        },
    }


def _score_pairs(review, pairs):
    eligible = [pair for pair in pairs if not pair["contrast"]["reasons"]]
    if not eligible:
        return
    if not is_installed("sklearn"):
        for pair in eligible:
            pair["contrast"]["reasons"].append("scikit_learn_unavailable")
        return

    from sklearn import __version__ as sklearn_version
    from sklearn.metrics import roc_auc_score
    from threadpoolctl import threadpool_limits

    with threadpool_limits(limits=1):
        for pair in eligible:
            result = pair["contrast"]
            included = result["included"]
            labels = [
                _CLASSES[review.study["references"][key]["outcome"]] for key in included
            ]
            scores = {}
            for run_id in pair["runs"]:
                values = [review.values[token, run_id] for token in included.values()]
                # Preserve mixed integer/float order before array conversion.
                order = {value: i for i, value in enumerate(sorted(set(values)))}
                if len(order) == 1:
                    result["constant_runs"].append(run_id)
                scores[run_id] = float(
                    roc_auc_score(labels, [order[v] for v in values])
                )
                if not 0 <= scores[run_id] <= 1:
                    raise ValueError("Invalid ROC-AUC from the statistics backend")
            first, second = scores.values()
            result.update(
                status="descriptive",
                roc_auc=scores,
                first_minus_second=first - second,
                backend={
                    "callable": "sklearn.metrics.roc_auc_score",
                    "version": sklearn_version,
                },
            )


def compare_panel(
    study_bytes: bytes,
    assessment_bytes: bytes,
    *,
    expected_plan_sha256: str | None = None,
    all_pairs: bool = False,
    include_costs: bool = False,
    expected_report_bytes: bytes | None = None,
) -> dict:
    """Check an empty plan or replay a fixed study with its plan digest.

    Study field order fixes the subtraction. Both scores must increase toward
    the measured positive class. Repeated references stay out of this first
    comparison. With all_pairs=True each pair gets its own intersection
    and use history. The all-run intersection carries counts and membership
    only. Neither mode estimates performance on missing observations.
    Request recorded costs on replay using include_costs. Supply a previous
    JSON report to require an exact match to the recomputed plan or replay.
    """
    if type(all_pairs) is not bool:
        raise TypeError("all_pairs must be a bool")
    plan = _plan(study_bytes, all_pairs)
    digest = sha256(
        json.dumps(plan, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    replay = expected_plan_sha256 is not None
    if replay and expected_plan_sha256 != digest:
        raise ValueError("Comparison plan differs from the expected SHA-256")
    review = inspect_study(
        study_bytes,
        assessment_bytes,
        with_results=replay,
        expected_study_sha256=plan["study_sha256"] if replay else None,
        include_pair_views=all_pairs,
        include_costs=include_costs,
    )
    if not all_pairs and len(review.report["fields"]) != 2:
        raise ValueError("A paired comparison requires exactly two fields")
    report = {
        "schema": "peptidemt.dev.all_pairs_comparison@1"
        if all_pairs
        else "peptidemt.dev.paired_comparison@1",
        "plan": plan,
        "plan_sha256": digest,
        "plan_hash_checked": replay,
        "study": review.report,
    }
    if all_pairs:
        report["history"] = reference_history(review.study, review.study["references"])
    if replay:
        _add_comparisons(report, review, all_pairs)
    if expected_report_bytes is not None:
        verify_report(expected_report_bytes, report, kind="comparison")
    return report


def _add_comparisons(report, review, all_pairs):
    coverage = review.coverage
    report["coverage"] = coverage
    pairs = [
        _pair(
            review,
            pair["runs"],
            pair["declared_sequences"] if all_pairs else coverage["declared_sequences"],
        )
        for pair in coverage["pairs"]
    ]
    _score_pairs(review, pairs)
    if all_pairs:
        report["common_support"] = _support(
            review, coverage["declared_sequences"], missing="no_common_result"
        )
        for pair in pairs:
            pair["history"] = reference_history(
                review.study, pair["contrast"]["included"], runs=pair["runs"]
            )
        report["pairs"] = pairs
    else:
        (pair,) = pairs
        report.update(overlap=pair["overlap"], contrast=pair["contrast"])


def _all_pairs_summary(report):
    study = report["study"]
    population = study["population"]
    count = len(study["fields"])
    print(f"Study {study['study_id']!r}   Plan SHA-256: {report['plan_sha256']}")
    print(
        f"Methods: {count}    Pairs in study order: {count * (count - 1) // 2}. "
        "Higher scores favour the positive class."
    )
    print(
        f"{population['occurrences']} planned occurrences, {population['measured']} measured references"
    )
    for run, roles in report["history"]["per_run"].items():
        counts = {role: sum(classes.values()) for role, classes in roles.items()}
        print(f"  {run!r} prior use among measured references: {counts}")
    if not report["plan_hash_checked"]:
        print("Planned comparisons only. Retain the digest for replay.")
        return

    coverage = report["coverage"]
    print(f"Saved assessment SHA-256: {coverage['source_sha256']}")
    for name, run in coverage["runs"].items():
        print(
            f"  {name!r} ({run['provider']!r}, {run['bundle_id']!r}): "
            f"{run['requested']} requested, {run['passed']} passed checks"
        )
    print(
        "Pair | Both passed | Positive | Negative | ROC-AUC first / second | "
        "First minus second | Prior use on included references"
    )
    for pair in report["pairs"]:
        a, b = pair["runs"]
        contrast = pair["contrast"]
        scores = contrast["roc_auc"]
        if scores is None:
            result = "Unavailable (" + ", ".join(contrast["reasons"]) + ") | —"
        else:
            result = (
                f"{scores[a]:.6g} / {scores[b]:.6g} | "
                f"{contrast['first_minus_second']:+.6g}"
            )
        flags = [
            f"{name!r} {role} ({sum(classes.values())})"
            for name, roles in pair["history"]["per_run"].items()
            for role, classes in roles.items()
            if role != "no_known_use"
        ]
        prior = ", ".join(flags) or ("no known use" if contrast["included"] else "—")
        print(
            f"{a!r}, {b!r} | {pair['overlap']['all']['both']} | "
            f"{contrast['positive']} | {contrast['negative']} | {result} | {prior}"
        )
    common = report["common_support"]
    print(
        f"Occurrences passing all checks: {coverage['passed_all']}. "
        f"Shared references: {common['positive']} positive, {common['negative']} negative."
    )
    print(
        "Each difference describes its own panel. Pairwise results do not establish an overall ranking."
    )


def _summary(report):
    study = report["study"]
    first, second = (run for run, _ in study["fields"])
    print(f"Study {study['study_id']!r}   Plan SHA-256: {report['plan_sha256']}")
    print(
        f"Order: {first!r} minus {second!r}. Higher scores favour the positive class."
    )
    if not report["plan_hash_checked"]:
        print("Planned comparison only. Retain the digest for replay.")
        return
    coverage = report["coverage"]
    print(f"Saved assessment SHA-256: {study['assessment_file_sha256']}")
    measured = report["overlap"]["measured"]
    for (run_id, run), exclusive in zip(
        coverage["runs"].items(), ("first_only", "second_only"), strict=True
    ):
        print(
            f"{run_id!r}: {run['requested']} requested, "
            f"{run['passed']} of {coverage['occurrences']} passed, "
            f"{measured[exclusive] + measured['both']} of {sum(measured.values())} "
            "measured occurrences passed"
        )
        if run["status_counts"]:
            print("  Field statuses:", run["status_counts"])
        if run["issue_counts"]:
            print("  Receiving issues:", run["issue_counts"])
    print("Occurrences             First only  Second only  Both  Neither")
    for group, row in report["overlap"].items():
        if group in ("all", "measured") or sum(row.values()):
            print(
                f"{group:22} {row['first_only']:10} {row['second_only']:12} "
                f"{row['both']:5} {row['neither']:8}"
            )
    shared = study["shared"]
    print(
        f"Shared: {shared['occurrences']} occurrences, {shared['reference_count']} "
        f"distinct references, {shared['measured']} measured"
    )
    result = report["contrast"]
    print(
        f"Paired references: {result['positive']} positive, {result['negative']} negative, "
        f"{result['positive_negative_pairs']} positive-negative pairs"
    )
    if result["excluded"]:
        print("Excluded references:", dict(Counter(result["excluded"].values())))
    population = study["population"]
    print(
        f"Measured references with prior training or tuning use: "
        f"{len(population['measured_with_development_use'])}. "
        f"Unknown history: {len(population['measured_with_unknown_history'])}."
    )
    if result["status"] == "unavailable":
        print("ROC-AUC unavailable:", ", ".join(result["reasons"]))
    else:
        for run_id, value in result["roc_auc"].items():
            flag = " (constant)" if run_id in result["constant_runs"] else ""
            print(f"Paired ROC-AUC {run_id!r}: {value:.6g}{flag}")
        print(f"First minus second: {result['first_minus_second']:+.6g}")
    print("Descriptive only. No independence or population inference established.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--example",
        nargs="?",
        const="default",
        choices=("default", "ab", "xy", "abc", "costs"),
        metavar="{ab,abc,xy,costs}",
        help="Invented rankings (ab, abc), gaps (xy) or saved execution records (costs). Defaults to abc with --all-pairs and ab otherwise.",
    )
    parser.add_argument(
        "--all-pairs",
        action="store_true",
        help="Compare every pair of selected runs in study order",
    )
    parser.add_argument(
        "--study", type=Path, help="Fixed register with higher-positive fields"
    )
    parser.add_argument(
        "--assessment", type=Path, help="Planned or completed AssessmentSet JSON"
    )
    action = parser.add_mutually_exclusive_group()
    action.add_argument(
        "--plan", action="store_true", help="Check a plan without results"
    )
    action.add_argument(
        "--expected-plan-sha256", help="Replay against an earlier comparison plan"
    )
    parser.add_argument(
        "--costs",
        action="store_true",
        help="Include recorded execution costs on replay",
    )
    parser.add_argument(
        "--verify-report",
        type=Path,
        help="Require a match to an earlier JSON comparison",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    expected = args.expected_plan_sha256
    all_pairs = args.all_pairs or args.example in ("abc", "costs")
    costs = args.costs or (args.example == "costs" and not args.plan)
    try:
        if args.example:
            if args.study or args.assessment:
                parser.error("Use an example or a study and assessment file")
            from devtools.benchmark_examples import example_files

            example = args.example
            if example == "default":
                example = "abc" if all_pairs else "ab"
            study, planned, saved = example_files(
                example, include_results=not args.plan
            )
            if not args.plan and expected is None:
                expected = compare_panel(study, planned, all_pairs=all_pairs)[
                    "plan_sha256"
                ]
            source = planned if args.plan else saved
        else:
            if not args.study or not args.assessment:
                parser.error("Supply --example or both --study and --assessment")
            if not args.plan and expected is None:
                parser.error(
                    "Select --plan or supply --expected-plan-sha256 for replay"
                )
            study, source = args.study.read_bytes(), args.assessment.read_bytes()
        report = compare_panel(
            study,
            source,
            expected_plan_sha256=expected,
            all_pairs=all_pairs,
            include_costs=costs,
            expected_report_bytes=args.verify_report.read_bytes()
            if args.verify_report
            else None,
        )
    except (OSError, ValueError, TypeError, ImportError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(report, indent=2, allow_nan=False))
        return
    if all_pairs:
        _all_pairs_summary(report)
    else:
        _summary(report)
    if costs:
        print_costs(report["coverage"]["costs"])
    if args.verify_report:
        print("The saved report matches this comparison.")


if __name__ == "__main__":
    main()
