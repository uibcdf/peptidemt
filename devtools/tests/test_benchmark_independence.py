"""Independence documentation checks with invented registers and empty plans."""

import json
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

import pytest

from devtools import benchmark_examples
from devtools.benchmark_comparison import compare_panel
from devtools.benchmark_examples import example_files
from devtools.benchmark_independence import main, review_independence
from peptidemt import AssessmentSet

EVIDENCE = (
    Path(__file__).resolve().parents[2]
    / "devguide/evidence/benchmark_independence_example_2026_12_27.json"
)


@pytest.fixture
def plan():
    return example_files(include_results=False)[:2]


@pytest.fixture
def evidence():
    return json.loads(EVIDENCE.read_bytes())


def _review(plan, evidence):
    return review_independence(*plan, evidence_bytes=json.dumps(evidence).encode())


def test_no_known_use_is_insufficient(plan):
    result = review_independence(*plan)
    assert result["status"] == "incomplete"
    assert result["evidence_sha256"] is None
    assert result["methods"]["A"]["references_by_role"] == {"no_known_use": 9}
    assert result["conflicts"] == []
    assert {item["section"] for item in result["gaps"]} == {
        "development",
        "selection",
        "units",
    }


def test_evidence_supports_review_only_and_keeps_records_private(plan):
    data = EVIDENCE.read_bytes()
    report = review_independence(*plan, evidence_bytes=data)
    assert report["status"] == "ready_for_review"
    assert report["conflicts"] == report["gaps"] == []
    assert report["study_sha256"] == sha256(plan[0]).hexdigest()
    assert report["planned_file_sha256"] == sha256(plan[1]).hexdigest()
    assert report["evidence_sha256"] == sha256(data).hexdigest()
    assert report["occurrences"] == report["references"] == 9
    assert report["measured"] == report["grouped"] == 8
    assert report["groups"] == 7
    assert report["groups_with_repeats"] == 1
    text = json.dumps(report, allow_nan=False)
    for hidden in (
        "entry-rules",
        "invented-method-records",
        "group-1",
        "P1",
        "roc_auc",
    ):
        assert hidden not in text
    assert "approved" not in report
    assert "source_check" not in report


def test_conflicts_on_the_full_register_coexist_with_gaps():
    study, planned, saved = example_files("xy", include_results=False)
    assert saved is None
    report = review_independence(study, planned)
    assert report["status"] == "conflict"
    assert report["references"] == 4 and report["occurrences"] == 6
    # Training is declared on a repeated observation, tuning on an assumed background.
    assert report["conflicts"] == [
        {"section": "development", "run": "X", "reason": role, "count": 1}
        for role in ("training", "tuning")
    ]
    assert {
        "section": "development",
        "run": "Y",
        "reason": "unknown",
        "count": 3,
    } in report["gaps"]
    assert {"section": "evaluation", "run": "Y", "reason": "missing"} in report["gaps"]
    assert {
        "section": "selection",
        "reason": "unlinked_occurrences",
        "count": 1,
    } in report["gaps"]


def test_reject_results_and_changed_plans(plan):
    study, planned, saved = example_files()
    assert (study, planned) == plan
    with pytest.raises(ValueError, match="plan cannot contain"):
        review_independence(study, saved)
    with pytest.raises(ValueError, match="expected SHA-256"):
        review_independence(study, planned, expected_study_sha256="0" * 64)
    with pytest.raises(ValueError, match="match the study"):
        review_independence(study + b" ", planned, evidence_bytes=EVIDENCE.read_bytes())
    # Plan details fall outside the declarations digest but are bound by the exact file.
    changed = replace(AssessmentSet.from_json(planned), details={"record": "changed"})
    with pytest.raises(ValueError, match="match the planned assessment"):
        review_independence(
            study, changed.to_json().encode(), evidence_bytes=EVIDENCE.read_bytes()
        )


@pytest.mark.parametrize(
    "role,state",
    [("training", "conflict"), ("tuning", "conflict"), ("unknown", "incomplete")],
)
def test_method_finding_cannot_override_reference_history(plan, evidence, role, state):
    study = json.loads(plan[0])
    study["references"]["P1"]["prior_use"]["A"]["role"] = role
    raw = json.dumps(study).encode()
    evidence["study_sha256"] = sha256(raw).hexdigest()
    result = _review((raw, plan[1]), evidence)
    assert result["status"] == state
    assert result["methods"]["A"]["development"] == "supports"
    assert {"section": "development", "run": "A", "reason": role, "count": 1} in result[
        "conflicts"
    ] + result["gaps"]


def test_previous_evaluation_needs_its_own_record(plan, evidence):
    study = json.loads(plan[0])
    study["references"]["P1"]["prior_use"]["A"]["role"] = "evaluation"
    raw = json.dumps(study).encode()
    evidence["study_sha256"] = sha256(raw).hexdigest()
    prior = (raw, plan[1])
    assert _review(prior, evidence)["status"] == "incomplete"
    evidence["evaluation"] = {
        "A": {**evidence["development"]["A"], "locator": "earlier-review"}
    }
    assert _review(prior, evidence)["status"] == "ready_for_review"
    evidence["evaluation"]["A"]["finding"] = "contradicts"
    report = _review(prior, evidence)
    assert report["status"] == "conflict"
    assert report["conflicts"] == [
        {"section": "evaluation", "run": "A", "reason": "contradicts"}
    ]


def test_selection_units_and_groups_are_separate_checks(plan, evidence):
    evidence["selection"]["finding"] = "contradicts"
    evidence["units"]["finding"] = "unresolved"
    del evidence["groups"]["P1"]
    review = _review(plan, evidence)
    assert review["status"] == "conflict"
    assert review["conflicts"] == [{"section": "selection", "reason": "contradicts"}]
    assert review["gaps"] == [
        {"section": "units", "reason": "unresolved"},
        {"section": "units", "reason": "missing_groups", "count": 1},
    ]
    assert review["groups_with_repeats"] == 0


def test_plan_build_skips_result_rows_and_preserves_d75(monkeypatch):
    def unexpected_result(*args, **kwargs):
        pytest.fail("Planning built a provider row")

    monkeypatch.setattr(benchmark_examples, "ProviderRow", unexpected_result)
    study, planned, saved = example_files(include_results=False)
    assert saved is None
    assert compare_panel(study, planned)["plan_sha256"] == (
        "36d9e8182911ea08b341d1c493b9aaecd8db496cf41526fa6f9fa1f2e184310f"
    )


def test_documentation_readiness_and_metric_support_are_separate(plan, evidence):
    study = plan[0].replace(b"measured_negative", b"measured_positive")
    evidence["study_sha256"] = sha256(study).hexdigest()
    review = _review((study, plan[1]), evidence)
    assert review["scope"] == "planned_panel_documentation"
    assert review["status"] == "ready_for_review"
    digest = compare_panel(study, plan[1])["plan_sha256"]
    contrast = compare_panel(study, example_files()[2], expected_plan_sha256=digest)[
        "contrast"
    ]
    assert contrast["reasons"] == ["no_paired_negative"]
    assert contrast["roc_auc"] is None


def test_no_measured_observations_cannot_produce_a_ready_report(plan, evidence):
    study = json.loads(plan[0])
    for ref in study["references"].values():
        ref["outcome"] = "unlabelled"
    raw = json.dumps(study).encode()
    evidence["study_sha256"] = sha256(raw).hexdigest()
    evidence["groups"] = {}
    result = _review((raw, plan[1]), evidence)
    assert result["status"] == "incomplete"
    assert result["gaps"] == [{"section": "units", "reason": "no_measured_references"}]


@pytest.mark.parametrize(
    "edit,message",
    [
        (lambda d: d.update(schema="future"), "schema"),
        (lambda d: d.update(approved=True), "Unexpected"),
        (lambda d: d.update(groups=[]), "mapping"),
        (lambda d: d["groups"].update(U="unmeasured"), "measured references"),
        (lambda d: d["groups"].update(P1=" "), "group ID"),
        (lambda d: d["selection"].update(finding="pass"), "finding"),
        (lambda d: d["units"].pop("locator"), "versioned source"),
        (lambda d: d["selection"].update(locator="  "), "locator"),
        (lambda d: d["development"].update(Z=d["selection"]), "unregistered run"),
        (lambda d: d.update(evaluation={"A": d["selection"]}), "prior evaluation"),
    ],
)
def test_reject_invalid_evidence(plan, evidence, edit, message):
    edit(evidence)
    with pytest.raises(ValueError, match=message):
        _review(plan, evidence)


def test_duplicate_evidence_keys_are_rejected(plan):
    raw = EVIDENCE.read_bytes().replace(b'"groups":', b'"groups": {}, "groups":')
    with pytest.raises(ValueError, match="Duplicate JSON key"):
        review_independence(*plan, evidence_bytes=raw)


def test_cli_and_local_files_agree(plan, tmp_path, capsys):
    study = tmp_path / "study.json"
    planned = tmp_path / "plan.json"
    study.write_bytes(plan[0])
    planned.write_bytes(plan[1])
    flags = ["--json", "--evidence", str(EVIDENCE)]
    main(["--example", *flags])
    result = json.loads(capsys.readouterr().out)
    assert result["status"] == "ready_for_review"
    main(["--study", str(study), "--assessment", str(planned), *flags])
    assert json.loads(capsys.readouterr().out) == result
    main(["--example", "xy"])
    summary = capsys.readouterr().out
    assert "conflict" in summary and "missing_groups" in summary
    with pytest.raises(SystemExit, match="2"):
        main(["--example", "xy", *flags])


def test_replay_binds_exact_inputs_and_allows_json_formatting(plan):
    data = EVIDENCE.read_bytes()
    review = review_independence(*plan, evidence_bytes=data)
    saved = json.dumps(review, sort_keys=True, indent=4).encode()
    assert (
        review_independence(*plan, evidence_bytes=data, expected_report_bytes=saved)
        == review
    )
    # Even a harmless change in the evidence file has a different byte identity.
    for changed in (None, data + b" "):
        with pytest.raises(ValueError, match="recomputed review"):
            review_independence(
                *plan, evidence_bytes=changed, expected_report_bytes=saved
            )
    bare = json.dumps(review_independence(*plan)).encode()
    for inputs in ((plan[0] + b" ", plan[1]), (plan[0], plan[1] + b" ")):
        with pytest.raises(ValueError, match="recomputed review"):
            review_independence(*inputs, expected_report_bytes=bare)


@pytest.mark.parametrize(
    "edit",
    [
        {"groups_with_repeats": True},
        {"groups": 7.0},
        {"approved": True},
        {"status": "conflict"},
        {"evidence_sha256": None},
        {"gaps": [{"section": "units", "reason": "missing"}]},
    ],
)
def test_replay_rejects_report_changes(plan, edit):
    data = EVIDENCE.read_bytes()
    altered = {**review_independence(*plan, evidence_bytes=data), **edit}
    with pytest.raises(ValueError, match="recomputed review"):
        review_independence(
            *plan,
            evidence_bytes=data,
            expected_report_bytes=json.dumps(altered).encode(),
        )


def test_replay_names_changed_fields_without_disclosing_extra_data(plan):
    altered = {**review_independence(*plan), "groups": 2, "private": "detail"}
    with pytest.raises(ValueError, match="groups, unexpected fields") as failure:
        review_independence(*plan, expected_report_bytes=json.dumps(altered).encode())
    assert "private" not in str(failure.value)
    assert "detail" not in str(failure.value)


def test_replay_rejects_duplicate_keys_and_malformed_input(plan):
    report = json.dumps(review_independence(*plan)).encode()
    duplicate = b'{"groups": 17, ' + report[1:]
    with pytest.raises(ValueError, match="Duplicate JSON key"):
        review_independence(*plan, expected_report_bytes=duplicate)
    with pytest.raises(TypeError, match="report bytes"):
        review_independence(*plan, expected_report_bytes=report.decode())
    for invalid in (b"", b"NaN", b'{"extra":Infinity}'):
        with pytest.raises(ValueError):
            review_independence(*plan, expected_report_bytes=invalid)


def test_cli_reproduces_incomplete_report_without_claiming_source_checks(
    tmp_path, capsys
):
    main(["--example", "--json"])
    previous = tmp_path / "saved.json"
    previous.write_text(capsys.readouterr().out, encoding="utf-8")
    flags = ["--verify-report", str(previous)]
    main(["--example", *flags])
    summary = capsys.readouterr().out
    assert "incomplete" in summary and "saved report matches" in summary
    assert "not checked against a snapshot" in summary
    with pytest.raises(SystemExit, match="2"):
        main(["--example", "xy", *flags, "--json"])
    output = capsys.readouterr()
    assert not output.out and "recomputed review" in output.err
