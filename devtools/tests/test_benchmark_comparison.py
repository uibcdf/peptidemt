"""Fixed synthetic panels exercise the comparison without providers or models."""

import json
from dataclasses import replace
from hashlib import sha256

import pytest

from devtools import benchmark_comparison as comparison
from devtools.assessment_coverage import declarations_sha256
from devtools.benchmark_examples import example_files
from devtools.benchmark_study import audit_study
from peptidemt import AssessmentSet, OutputDefinition, ProviderRow


@pytest.fixture()
def panel():
    study, planned, saved = example_files()
    return study, AssessmentSet.from_json(planned), AssessmentSet.from_json(saved)


def _replay(study, planned, saved):
    before = comparison.compare_panel(study, planned.to_json().encode())
    return comparison.compare_panel(
        study, saved.to_json().encode(), expected_plan_sha256=before["plan_sha256"]
    )


def _declare(study, planned, fields=None):
    data = json.loads(study)
    if fields is not None:
        data["fields"] = fields
    data["declarations_sha256"] = declarations_sha256(planned, fields=data["fields"])
    return json.dumps(data).encode()


def _no_statistics(name):
    pytest.fail(f"Unexpected metric backend check for {name}")


def test_planning_binds_question_and_fields_before_results(panel, monkeypatch):
    monkeypatch.setattr(comparison, "is_installed", _no_statistics)
    study, planned, saved = panel
    raw = planned.to_json().encode()
    before = comparison.compare_panel(study, raw)
    assert before["study"] == audit_study(study, raw)
    assert before["plan"]["study_sha256"] == sha256(study).hexdigest()
    assert not before["plan_hash_checked"]
    assert "contrast" not in before and "coverage" not in before
    later = saved.to_json().encode()
    with pytest.raises(ValueError, match="plan cannot contain"):
        comparison.compare_panel(study, later)
    changed = study.replace(b"measured_positive", b"measured_negative", 1)
    with pytest.raises(ValueError, match="expected SHA-256"):
        comparison.compare_panel(
            changed, b"unreadable", expected_plan_sha256=before["plan_sha256"]
        )
    with pytest.raises(ValueError, match="declarations do not match"):
        comparison.compare_panel(
            study,
            replace(saved, snapshot_id="changed").to_json().encode(),
            expected_plan_sha256=before["plan_sha256"],
        )


def test_full_coverage_and_four_shared_observations(panel):
    pytest.importorskip("sklearn.metrics")
    report = _replay(*panel)
    assert report["plan_hash_checked"]
    assert report["overlap"]["measured"] == {
        "first_only": 2,
        "second_only": 2,
        "both": 4,
        "neither": 0,
    }
    assert report["overlap"]["unlabelled"]["both"] == 1
    assert report["coverage"]["passed_all"] == 5
    assert report["coverage"]["runs"]["A"]["status_counts"] == {
        "abstained": 1,
        "failed": 1,
    }
    contrast = report["contrast"]
    assert contrast["status"] == "descriptive"
    assert contrast["included"] == {
        "P1": "input-0",
        "P2": "input-1",
        "N1": "input-2",
        "N2": "input-3",
    }
    assert contrast["excluded"]["U"] == "unlabelled"
    assert contrast["positive"] == contrast["negative"] == 2
    assert contrast["positive_negative_pairs"] == 4
    assert contrast["roc_auc"] == {"A": 1, "B": 0.75}
    assert contrast["first_minus_second"] == 0.25
    assert contrast["backend"]["callable"] == "sklearn.metrics.roc_auc_score"
    assert report == json.loads(json.dumps(report, allow_nan=False))
    assert "Invented gap" not in json.dumps(report)
    assert "native_value" not in json.dumps(report)


def test_xy_audit_avoids_false_pairs_and_does_not_need_sklearn(monkeypatch):
    monkeypatch.setattr(comparison, "is_installed", _no_statistics)
    study, planned, saved = example_files("xy")
    digest = comparison.compare_panel(study, planned)["plan_sha256"]
    report = comparison.compare_panel(study, saved, expected_plan_sha256=digest)
    assert report["overlap"]["all"]["both"] == 3
    assert report["overlap"]["measured"]["both"] == 2
    assert report["overlap"]["unlinked"]["neither"] == 1
    assert report["study"]["shared"]["measured_with_development_use"] == ["R1"]
    contrast = report["contrast"]
    assert contrast["excluded"] == {
        "R1": "repeated_reference",
        "R2": "unlabelled",
        "R3": "no_paired_result",
        "R4": "assumed_background",
    }
    assert not contrast["included"]
    assert contrast["reasons"] == ["no_paired_positive", "no_paired_negative"]
    assert contrast["roc_auc"] is contrast["first_minus_second"] is None


def test_row_and_run_order_do_not_set_the_sign(panel):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = panel
    shuffled = replace(
        saved, runs=tuple(replace(r, rows=r.rows[::-1]) for r in saved.runs[::-1])
    )
    report = _replay(study, planned, shuffled)
    assert report["contrast"] == _replay(study, planned, saved)["contrast"]
    reverse = _declare(study, planned, [["B", "score"], ["A", "score"]])
    with pytest.raises(ValueError, match="expected SHA-256"):
        comparison.compare_panel(
            reverse,
            shuffled.to_json().encode(),
            expected_plan_sha256=report["plan_sha256"],
        )
    other = _replay(reverse, planned, shuffled)
    assert other["plan_sha256"] != report["plan_sha256"]
    assert other["contrast"]["first_minus_second"] == -0.25


@pytest.mark.parametrize(
    "values,expected,constant",
    [
        ([4, 3, 3, 2], 0.875, []),
        ([7, 7, 7, 7], 0.5, ["A"]),
        ([2**53 + 1, 2**53 + 1, float(2**53), float(2**53)], 1.0, []),
        ([0.492, 0.492, 0.491, 0.491], 1.0, []),
    ],
)
def test_order_and_exact_ties(panel, values, expected, constant):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = panel
    a, b = saved.runs
    rows = [
        ProviderRow(r.token, {**r.values, "raw": v})
        for r, v in zip(a.rows[:4], values, strict=True)
    ]
    changed = replace(saved, runs=(replace(a, rows=tuple(rows)), b))
    result = _replay(study, planned, changed)["contrast"]
    assert result["roc_auc"]["A"] == expected
    assert result["constant_runs"] == constant


@pytest.mark.parametrize(
    "failure", ["missing", "duplicate", "operation", "unavailable", "status"]
)
def test_partial_results_restrict_both_sides_and_keep_diagnostics(
    panel, monkeypatch, failure
):
    monkeypatch.setattr(comparison, "is_installed", _no_statistics)
    study, planned, saved = panel
    a, b = saved.runs
    positives = a.rows[:2]
    if failure == "missing":
        a = replace(a, rows=a.rows[2:])
    elif failure == "duplicate":
        a = replace(a, rows=a.rows + positives)
    elif failure == "operation":
        a = replace(a, operation_failure="Private message")
    elif failure == "unavailable":
        rows = [ProviderRow(r.token, {**r.values, "raw": None}) for r in positives]
        a = replace(a, rows=tuple(rows) + a.rows[2:])
    else:
        statuses = {
            r.token: {"score": {"status": "unsupported", "reason": "Private message"}}
            for r in positives
        }
        a = replace(a, details={"output_status": statuses})
    report = _replay(study, planned, replace(saved, runs=(a, b)))
    assert report["overlap"]["measured_positive"]["both"] == 0
    assert report["contrast"]["status"] == "unavailable"
    assert "no_paired_positive" in report["contrast"]["reasons"]
    assert report["contrast"]["first_minus_second"] is None
    assert report["coverage"]["records"]["input-0"]["A"]["issues"]
    assert "Private message" not in json.dumps(report)


def test_categorical_responses_cannot_stand_in_for_rankings(panel, monkeypatch):
    monkeypatch.setattr(comparison, "is_installed", _no_statistics)
    study, planned, saved = panel
    profile = replace(
        planned.profiles[0],
        outputs=(OutputDefinition("score", "raw", "Decision", kind="boolean"),),
    )
    planned = replace(planned, profiles=(profile,))
    runs = tuple(
        replace(
            run,
            rows=tuple(
                ProviderRow(r.token, {**r.values, "raw": True}) for r in run.rows
            ),
        )
        for run in saved.runs
    )
    report = _replay(
        _declare(study, planned),
        planned,
        replace(saved, profiles=(profile,), runs=runs),
    )
    assert report["overlap"]["measured"]["both"] == 4
    assert report["contrast"]["reasons"] == ["non_numeric_field"]
    assert report["contrast"]["roc_auc"] is None


@pytest.mark.parametrize("mapped", [True, False])
def test_matched_occurrence_with_different_views_is_excluded(panel, mapped):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = panel

    def views(snapshot):
        runs = tuple(
            replace(
                run,
                views={
                    **run.views,
                    "input-1": {
                        **run.views["input-1"],
                        "sequence": f"view-{i}",
                        **({"correspondence": "invented mapping"} if mapped else {}),
                    },
                },
            )
            for i, run in enumerate(snapshot.runs)
        )
        return replace(snapshot, runs=runs)

    planned = views(planned)
    report = _replay(_declare(study, planned), planned, views(saved))
    if mapped:
        assert report["coverage"]["passed_all"] == 5
        assert report["contrast"]["excluded"]["P2"] == "different_declared_views"
    else:
        assert report["coverage"]["passed_all"] == 4
        assert (
            "unmapped_changed_view"
            in report["coverage"]["records"]["input-1"]["A"]["issues"]
        )
        assert report["contrast"]["excluded"]["P2"] == "no_paired_result"
    assert report["contrast"]["positive"] == 1
    assert report["contrast"]["first_minus_second"] == 0.0
    assert "view-1" not in json.dumps(report)


def test_no_observations_still_reports_zero_coverage(panel, monkeypatch):
    monkeypatch.setattr(comparison, "is_installed", _no_statistics)
    study, planned, _ = panel
    runs = tuple(replace(r, views={}) for r in planned.runs)
    empty = replace(planned, inputs=(), runs=runs)
    data = json.loads(study)
    data["references"] = {}
    report = _replay(_declare(json.dumps(data), empty), empty, empty)
    assert report["coverage"]["occurrences"] == 0
    assert sum(report["overlap"]["all"].values()) == 0
    assert report["contrast"]["status"] == "unavailable"
    assert report["contrast"]["positive_negative_pairs"] == 0


def test_three_fields_require_a_separate_prespecified_pair(panel):
    study, planned, _ = panel
    third = replace(planned.runs[0], run_id="C")
    planned = replace(planned, runs=(*planned.runs, third))
    data = json.loads(study)
    data["fields"].append(["C", "score"])
    for ref in data["references"].values():
        ref["prior_use"]["C"] = {"role": "unknown", "basis": "Invented"}
    with pytest.raises(ValueError, match="exactly two fields"):
        comparison.compare_panel(
            _declare(json.dumps(data), planned), planned.to_json().encode()
        )


def test_prior_use_remains_visible_in_a_descriptive_panel(panel):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = panel
    data = json.loads(study)
    ref = data["references"]["P1"]
    ref["prior_use"]["A"]["role"] = "training"
    ref["prior_use"]["B"]["role"] = "unknown"
    report = _replay(json.dumps(data).encode(), planned, saved)
    assert report["study"]["shared"]["measured_with_development_use"] == ["P1"]
    assert report["study"]["shared"]["measured_with_unknown_history"] == ["P1"]
    assert "P1" in report["contrast"]["included"]
    assert report["contrast"]["status"] == "descriptive"


def test_missing_backend_keeps_support_and_skips_metric(panel, monkeypatch):
    monkeypatch.setattr(comparison, "is_installed", lambda name: False)
    result = _replay(*panel)["contrast"]
    assert result["reasons"] == ["scikit_learn_unavailable"]
    assert result["positive_negative_pairs"] == 4
    assert result["backend"] is result["roc_auc"] is None


def test_local_plan_then_replay_matches_example(panel, tmp_path, capsys):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = panel
    register = tmp_path / "study.json"
    register.write_bytes(study)
    assessment = tmp_path / "snapshot.json"
    args = ["--study", str(register), "--assessment", str(assessment), "--json"]
    assessment.write_bytes(planned.to_json().encode())
    comparison.main([*args, "--plan"])
    plan = json.loads(capsys.readouterr().out)
    assessment.write_bytes(saved.to_json().encode())
    with pytest.raises(SystemExit, match="2"):
        comparison.main(args)
    capsys.readouterr()
    comparison.main([*args, "--expected-plan-sha256", plan["plan_sha256"]])
    replay = json.loads(capsys.readouterr().out)
    comparison.main(["--example", "--json"])
    assert replay == json.loads(capsys.readouterr().out)
    comparison.main(["--example"])
    summary = capsys.readouterr().out
    assert summary.count("6 of 8 measured occurrences passed") == 2
    assert "First minus second: +0.25" in summary
    comparison.main(["--example", "xy"])
    refusal = capsys.readouterr().out
    assert "3 occurrences, 2 distinct references, 1 measured" in refusal
    assert "ROC-AUC unavailable" in refusal
