"""Saved-only timing, memory, reuse and strict comparison replay."""

import json
from dataclasses import replace
from hashlib import sha256

import pytest

from devtools import assessment_coverage as coverage
from devtools import benchmark_comparison as comparison
from devtools.benchmark_costs import execution_costs
from devtools.benchmark_examples import example_files
from peptidemt import AssessmentSet

PEAK = "peak_sampled_process_tree_rss_bytes"


@pytest.fixture
def example():
    study, planned, saved = example_files("costs")
    return study, planned, AssessmentSet.from_json(saved)


def _replay(example, **kwargs):
    study, planned, saved = example
    digest = comparison.compare_panel(study, planned, all_pairs=True)["plan_sha256"]
    return comparison.compare_panel(
        study,
        saved.to_json().encode(),
        expected_plan_sha256=digest,
        all_pairs=True,
        include_costs=True,
        **kwargs,
    )


def _direct(base, name, supervision, failure=None):
    return replace(
        base,
        run_id=name,
        operation_failure=failure,
        details={"supervision": supervision},
    )


def test_selected_costs_are_independent_of_pair_count_and_support(example):
    study, planned, saved = example
    assert (study, planned) == example_files("abc", include_results=False)[:2]
    before = comparison.compare_panel(study, planned, all_pairs=True)
    assert "coverage" not in before
    report = _replay(example)
    plain = comparison.compare_panel(
        study,
        saved.to_json().encode(),
        expected_plan_sha256=before["plan_sha256"],
        all_pairs=True,
    )
    costs = report["coverage"].pop("costs")
    assert plain == report and len(report["pairs"]) == 3
    assert len(costs["operations"]) == 3
    assert costs["totals"] == {
        "started": 2,
        "not_started": 0,
        "unreported": 1,
        "with_failures": 0,
        "reused_links": 8,
        "distinct_reused_files": 8,
        "rejected_reuse_links": 0,
        "wall_measurements": 2,
        "recorded_wall_seconds_sum": 3.75,
        "missing_wall_measurements": 1,
        "peak_sampled_rss_by_scope": {
            "supervisor_and_descendants": {"measurements": 1, "max_bytes": 33554432}
        },
        "missing_rss_measurements": 2,
    }
    c = costs["runs"]["C"]
    assert c["totals"]["recorded_wall_seconds_sum"] is None
    assert len(c["operations"]) == 1 and len(c["reuse"]) == 8
    assert all(r["supervision_sha256"] and "wall_seconds" not in r for r in c["reuse"])
    assert "100.0" not in json.dumps(costs)
    orig = costs["operations"]["run:A"]
    for key in (
        "request_sha256",
        "execution_sha256",
        "supervision_sha256",
        "software_versions_sha256",
    ):
        assert len(orig[key]) == 64
    subset = coverage.assessment_coverage(
        saved.to_json().encode(),
        fields=[("C", "score"), ("A", "score")],
        include_costs=True,
    )
    assert list(subset["costs"]["runs"]) == ["C", "A"]
    assert subset["costs"]["totals"]["recorded_wall_seconds_sum"] == 1.25


def test_missing_zero_unstarted_and_failed_operations_are_distinct(example):
    base = example[2].runs[0]
    runs = [
        _direct(base, "missing", {}),
        _direct(base, "skipped", {"started": False, "failure": "private refusal"}),
        _direct(base, "zero", {"started": True, "wall_seconds": 0, PEAK: 0}),
        _direct(
            base,
            "failed",
            {"started": True, "returncode": 3, "wall_seconds": 2.25, PEAK: 1536},
            "private failure",
        ),
        _direct(base, "other", {"started": True, "wall_seconds": 1.5, PEAK: 512}),
        _direct(
            base,
            "guard",
            {"started": True, "rss_scope": "supervisor_and_descendants", PEAK: 9999},
        ),
    ]
    costs = execution_costs(runs)
    totals = costs["totals"]
    assert (totals["unreported"], totals["not_started"], totals["started"]) == (1, 1, 4)
    assert totals["with_failures"] == 2
    assert totals["wall_measurements"] == 3
    assert totals["missing_wall_measurements"] == 2
    assert totals["recorded_wall_seconds_sum"] == 3.75
    assert totals["missing_rss_measurements"] == 1
    assert totals["peak_sampled_rss_by_scope"] == {
        "worker_and_descendants": {"measurements": 3, "max_bytes": 1536},
        "supervisor_and_descendants": {"measurements": 1, "max_bytes": 9999},
    }
    assert costs["runs"]["zero"]["totals"]["recorded_wall_seconds_sum"] == 0
    assert costs["runs"]["skipped"]["totals"]["recorded_wall_seconds_sum"] is None
    assert costs["operations"]["run:missing"]["started"] is None
    assert "private" not in json.dumps(costs, allow_nan=False)
    assert execution_costs([])["totals"]["recorded_wall_seconds_sum"] is None


@pytest.mark.parametrize(
    "observation",
    [
        {"started": 1},
        {"wall_seconds": 5},
        {"started": False, PEAK: 0},
        {"started": True, "wall_seconds": -1},
        {"started": True, "wall_seconds": float("nan")},
        {"started": True, "wall_seconds": float("inf")},
        {"started": True, "wall_seconds": False},
        {"started": True, "wall_seconds": 10**350},
        {"started": True, PEAK: -1},
        {"started": True, PEAK: 1.5},
        {"started": True, PEAK: True},
        {"started": True, "rss_scope": "private path"},
        {"started": True, "returncode": False},
        {"started": False, "returncode": 0},
        {"started": True, "failure": 42},
        "private text",
    ],
)
def test_malformed_supervision_fails_only_on_request(example, observation):
    saved = example[2]
    a, b, c = saved.runs
    bad = _direct(a, "A", observation)
    raw = replace(saved, runs=(bad, b, c)).to_json().encode()
    fields = [("A", "score"), ("B", "score")]
    assert "costs" not in coverage.assessment_coverage(raw, fields=fields)
    with pytest.raises(ValueError) as error:
        coverage.assessment_coverage(raw, fields=fields, include_costs=True)
    assert "private" not in str(error.value)
    assert (
        "A"
        not in coverage.assessment_coverage(
            raw, fields=[("B", "score"), ("C", "score")], include_costs=True
        )["costs"]["runs"]
    )


def test_identical_measurements_are_not_execution_identifiers(example):
    a = example[2].runs[0]
    assert (
        execution_costs([a, replace(a, run_id="clone")])["totals"][
            "recorded_wall_seconds_sum"
        ]
        == 2.5
    )
    with pytest.raises(ValueError, match="Duplicate run"):
        execution_costs([a, a])
    huge = _direct(a, "large", {"started": True, "wall_seconds": 1e308})
    with pytest.raises(ValueError, match="exceed"):
        execution_costs([huge, replace(huge, run_id="other")])


def _single(base, name, status="reused", elapsed=9):
    token = base.rows[0].token
    return replace(
        base,
        run_id=name,
        views={token: base.views[token]},
        requested_tokens=(token,),
        rows=base.rows[:1],
        details={
            "round_reuse": {
                "status": status,
                "result_file_sha256": "e" * 64,
                "destination_token": token,
            },
            "source_run_details": {
                "supervision": {"started": True, "wall_seconds": elapsed}
            },
        },
    )


def test_prior_results_are_only_links_including_rejections(example):
    base = example[2].runs[0]
    x, y = _single(base, "X"), _single(base, "Y")
    z = replace(
        _single(base, "Z", "evaluated_view_differs"),
        rows=(),
        requested_tokens=(),
        views={},
    )
    costs = execution_costs([x, y, z])
    counters = costs["totals"]
    assert counters["reused_links"] == 2
    assert counters["distinct_reused_files"] == 1
    assert counters["rejected_reuse_links"] == 1
    assert not costs["operations"]
    assert counters["missing_wall_measurements"] == counters["wall_measurements"] == 0
    with pytest.raises(ValueError, match="Conflicting"):
        execution_costs([x, _single(base, "W", elapsed=8)])
    with pytest.raises(ValueError, match="Missing links"):
        execution_costs([replace(x, rows=base.rows)])
    with pytest.raises(ValueError, match="reuse status"):
        execution_costs([_single(base, "W", status="unsupported")])


def _mixed(base, seconds):
    (token,) = base.details["round_assessment_batch"]
    origins = {
        **base.details["source_runs"],
        token: {
            "details": {"supervision": {"started": True, "wall_seconds": seconds}},
            "operation_failure": "private failure",
        },
    }
    return replace(base, details={**base.details, "source_runs": origins})


def test_one_current_file_can_contribute_to_several_reports_once(example):
    base = example[2].runs[2]
    x = _mixed(base, 3)
    y = replace(x, run_id="alias")
    costs = execution_costs([x, y])
    assert len(costs["operations"]) == 1
    assert costs["totals"]["recorded_wall_seconds_sum"] == 3
    assert costs["totals"]["with_failures"] == 1
    assert (
        costs["totals"]["reused_links"] == 16
        and costs["totals"]["distinct_reused_files"] == 8
    )
    assert costs["runs"]["alias"]["totals"]["recorded_wall_seconds_sum"] == 3
    assert "private failure" not in json.dumps(costs)
    for conflict in (
        _mixed(y, 4),
        replace(y, provenance=replace(y.provenance, bundle_id="another")),
    ):
        with pytest.raises(ValueError, match="Conflicting"):
            execution_costs([x, conflict])


def test_unrequested_extra_destination_cannot_inflate_costs(example):
    saved = example[2]
    a, b, c = saved.runs
    token = "unknown-destination"
    fictitious = {
        "action": {"token": token},
        "result_file_sha256": "0" * 64,
    }
    details = {
        **c.details,
        "round_assessment_batch": {
            **c.details["round_assessment_batch"],
            token: fictitious,
        },
        "source_runs": {
            **c.details["source_runs"],
            token: {"details": {"supervision": {"started": True, "wall_seconds": 5}}},
        },
    }
    bad = replace(saved, runs=(a, b, replace(c, details=details)))
    with pytest.raises(ValueError, match="Unknown assessment destination"):
        coverage.assessment_coverage(
            bad.to_json().encode(),
            fields=[("A", "score"), ("C", "score")],
            include_costs=True,
        )


def test_inconsistent_source_links_are_rejected(example):
    base = example[2].runs[2]
    earlier, current = (
        base.details["round_reuse_batch"],
        base.details["round_assessment_batch"],
    )
    prior_token = next(iter(earlier))
    (token,) = current
    same = earlier[prior_token]["result_file_sha256"]
    for change in [
        {"round_reuse": {}},
        {"source_runs": {}},
        {"supervision": {"started": True}},
        {"round_assessment_batch": {prior_token: current[token]}},
        {
            "round_assessment_batch": {
                token: {**current[token], "action": {"token": prior_token}}
            }
        },
        {
            "round_assessment_batch": {
                token: {**current[token], "result_file_sha256": same}
            }
        },
        {
            "round_reuse_batch": {
                **earlier,
                prior_token: {**earlier[prior_token], "result_file_sha256": "bad"},
            }
        },
        {
            "round_reuse_batch": {
                **earlier,
                prior_token: {**earlier[prior_token], "destination_token": token},
            }
        },
    ]:
        with pytest.raises(ValueError):
            execution_costs([replace(base, details={**base.details, **change})])


@pytest.mark.parametrize("field", ["runtime", "execution", "supervision"])
def test_private_metadata_is_bound_and_changed_evidence_breaks_replay(example, field):
    study, planned, saved = example
    prior = _replay(example)
    a, b, c = saved.runs
    details = dict(a.details)
    if field == "runtime":
        details["state"] = {"versions": {"private component": "private release"}}
        digest = "software_versions_sha256"
    elif field == "execution":
        details["assessment_request"] = {
            **details["assessment_request"],
            "execution": {"route": "private route"},
        }
        digest = "execution_sha256"
    else:
        details["supervision"] = {**details["supervision"], "failure": "private log"}
        digest = "supervision_sha256"
    inputs = (study, planned, replace(saved, runs=(replace(a, details=details), b, c)))
    current = _replay(inputs)
    assert "private" not in json.dumps(current)
    assert current["plan_sha256"] == prior["plan_sha256"]
    assert current["pairs"] == prior["pairs"]
    assert (
        current["coverage"]["costs"]["operations"]["run:A"][digest]
        != prior["coverage"]["costs"]["operations"]["run:A"][digest]
    )
    with pytest.raises(ValueError, match="recomputed comparison"):
        _replay(inputs, expected_report_bytes=json.dumps(prior).encode())


def test_strict_verification_covers_the_entire_report(example):
    full = _replay(example)
    assert (
        _replay(
            example,
            expected_report_bytes=json.dumps(full, sort_keys=True, indent=1).encode(),
        )
        == full
    )
    for key in ("plan", "pairs", "coverage"):
        changed = json.loads(json.dumps(full))
        if key == "plan":
            changed["plan"]["ties"] = "other"
        elif key == "pairs":
            changed["pairs"].reverse()
        else:
            changed["coverage"]["costs"]["totals"]["missing_wall_measurements"] = True
        with pytest.raises(ValueError, match=key):
            _replay(example, expected_report_bytes=json.dumps(changed).encode())
    with pytest.raises(ValueError, match="Duplicate JSON key") as error:
        _replay(example, expected_report_bytes=b'{"private":[],"private":[]}')
    assert "private" not in str(error.value)
    with pytest.raises(ValueError, match="replay"):
        comparison.compare_panel(*example[:2], all_pairs=True, include_costs=True)
    with pytest.raises(TypeError, match="include_costs"):
        comparison.compare_panel(*example[:2], all_pairs=True, include_costs="yes")


def test_unavailable_metric_and_unreported_cost_are_separate(capsys):
    study, plan, saved = example_files("xy")
    digest = comparison.compare_panel(study, plan)["plan_sha256"]
    report = comparison.compare_panel(
        study, saved, expected_plan_sha256=digest, include_costs=True
    )
    assert report["contrast"]["status"] == "unavailable"
    counts = report["coverage"]["costs"]["totals"]
    assert counts["recorded_wall_seconds_sum"] is None
    assert counts["unreported"] == counts["missing_wall_measurements"] == 2
    assert report["coverage"]["source_sha256"] == sha256(saved).hexdigest()
    comparison.main(["--example", "xy", "--costs"])
    text = capsys.readouterr().out
    assert (
        "ROC-AUC unavailable" in text
        and "Sum of recorded wall times: unavailable" in text
    )


def test_cli_comparison_and_coverage_share_one_receipt(tmp_path, capsys):
    study, planned, saved = example_files("costs")
    comparison.main(["--example", "costs", "--json"])
    report = json.loads(capsys.readouterr().out)
    for name, raw in (("study", study), ("plan", planned), ("result", saved)):
        (tmp_path / name).write_bytes(raw)
    past = tmp_path / "prior.json"
    past.write_text(json.dumps(report), encoding="utf-8")
    args = [
        "--all-pairs",
        "--study",
        str(tmp_path / "study"),
        "--assessment",
        str(tmp_path / "result"),
        "--expected-plan-sha256",
        report["plan_sha256"],
        "--verify-report",
        str(past),
    ]
    comparison.main([*args, "--costs"])
    text = capsys.readouterr().out
    assert "3.75 s partial" in text and "8 links to 8 files" in text
    assert "saved report matches" in text
    comparison.main([*args, "--costs", "--json"])
    assert json.loads(capsys.readouterr().out) == report
    with pytest.raises(SystemExit, match="2"):
        comparison.main([*args, "--json"])
    assert not capsys.readouterr().out
    coverage.main(
        [
            str(tmp_path / "result"),
            "--field",
            "A",
            "score",
            "--field",
            "B",
            "score",
            "--field",
            "C",
            "score",
            "--costs",
            "--json",
        ]
    )
    assert json.loads(capsys.readouterr().out)["costs"] == report["coverage"]["costs"]


def test_standalone_coverage_replay_rejects_altered_costs(tmp_path, capsys):
    coverage.main(["--example", "--costs", "--json"])
    saved = capsys.readouterr().out
    past = tmp_path / "coverage.json"
    past.write_text(saved, encoding="utf-8")
    args = ["--example", "--costs", "--verify-report", str(past)]
    coverage.main(args)
    assert "matches this coverage audit" in capsys.readouterr().out
    coverage.main([*args, "--json"])
    assert capsys.readouterr().out == saved
    changed = json.loads(saved)
    changed["costs"]["totals"]["recorded_wall_seconds_sum"] = 0
    past.write_text(json.dumps(changed), encoding="utf-8")
    with pytest.raises(SystemExit, match="2"):
        coverage.main(args)
    captured = capsys.readouterr()
    assert not captured.out and "coverage report (costs)" in captured.err
