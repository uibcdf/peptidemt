"""Check descriptive comparisons over shared, invented records only."""

import json
from dataclasses import replace
from itertools import combinations

import pytest

from devtools import benchmark_comparison as comparison
from devtools.assessment_coverage import checked_fields, declarations_sha256
from devtools.benchmark_examples import example_files
from devtools.benchmark_independence import review_independence
from devtools.benchmark_study import reference_history
from peptidemt import AssessmentSet, OutputDefinition, ProviderRow


@pytest.fixture
def data():
    study, planned, saved = example_files("abc")
    return (
        json.loads(study),
        AssessmentSet.from_json(planned),
        AssessmentSet.from_json(saved),
    )


def _inputs(study, planned):
    study = {
        **study,
        "declarations_sha256": declarations_sha256(planned, fields=study["fields"]),
    }
    return json.dumps(study, sort_keys=True).encode(), planned.to_json().encode()


def _run(study, planned, saved, *, multi=True):
    raw, empty = _inputs(study, planned)
    before = comparison.compare_panel(raw, empty, all_pairs=multi)
    return comparison.compare_panel(
        raw,
        saved.to_json().encode(),
        expected_plan_sha256=before["plan_sha256"],
        all_pairs=multi,
    )


def test_distinct_plan_replay_and_method_history(monkeypatch):
    def unexpected_backend(*args):
        pytest.fail("Planning consulted the metric backend")

    monkeypatch.setattr(comparison, "is_installed", unexpected_backend)
    study, plan, saved = example_files("abc")
    before = comparison.compare_panel(study, plan, all_pairs=True)
    assert before["schema"] == "peptidemt.dev.all_pairs_comparison@1"
    assert not before["plan_hash_checked"]
    assert {"common_support", "coverage", "pairs"}.isdisjoint(before)
    assert before["history"]["per_run"]["C"]["tuning"]["measured_positive"] == 1
    assert before["history"]["per_run"]["C"]["unknown"]["measured_negative"] == 1
    assert review_independence(study, plan)["status"] == "conflict"
    with pytest.raises(ValueError, match="plan cannot contain"):
        comparison.compare_panel(study, saved, all_pairs=True)
    with pytest.raises(ValueError, match="exactly two"):
        comparison.compare_panel(study, plan)
    with pytest.raises(TypeError, match="all_pairs"):
        comparison.compare_panel(study, plan, all_pairs=1)
    with pytest.raises(TypeError, match="include_pair_views"):
        checked_fields(saved, fields=[], include_pair_views="false")

    ab, empty, results = example_files()
    paired = comparison.compare_panel(ab, empty)["plan_sha256"]
    assert paired == "36d9e8182911ea08b341d1c493b9aaecd8db496cf41526fa6f9fa1f2e184310f"
    multi = comparison.compare_panel(ab, empty, all_pairs=True)["plan_sha256"]
    for flag, digest in ((True, paired), (False, multi)):
        with pytest.raises(ValueError, match="expected SHA-256"):
            comparison.compare_panel(
                ab, results, all_pairs=flag, expected_plan_sha256=digest
            )


def test_different_denominators_can_reverse_every_pair(data):
    pytest.importorskip("sklearn.metrics")
    result = _run(*data)
    assert result["plan_hash_checked"]
    assert result["coverage"]["passed_all"] == 1
    assert result["common_support"]["included"] == {}
    assert result["common_support"]["excluded"]["U"] == "unlabelled"
    assert result["common_support"]["excluded"]["P1"] == "no_common_result"
    assert {"winner", "ranking", "roc_auc", "consensus"}.isdisjoint(result)
    assert [p["runs"] for p in result["pairs"]] == [["A", "B"], ["A", "C"], ["B", "C"]]
    expected = [
        (5, {"P1", "P2", "N1", "N2"}, {"A": 1, "B": 0.75}, 0.25),
        (3, {"P3", "N3"}, {"A": 0, "C": 1}, -1),
        (3, {"P4", "N4"}, {"B": 1, "C": 0}, 1),
    ]
    for pair, (passed, ids, auc, difference) in zip(
        result["pairs"], expected, strict=True
    ):
        assert pair["overlap"]["all"]["both"] == passed
        contrast = pair["contrast"]
        assert contrast["included"].keys() == ids
        assert contrast["roc_auc"] == auc
        assert contrast["first_minus_second"] == difference
    ab, ac, bc = result["pairs"]
    assert set(ab["history"]["per_run"]) == {"A", "B"}
    assert ac["history"]["per_run"]["C"]["tuning"]["measured_positive"] == 1
    assert bc["history"]["per_run"]["C"]["unknown"]["measured_negative"] == 1
    assert result["coverage"]["runs"]["C"]["bundle_id"] == "C-v1"
    assert result["coverage"]["runs"]["C"]["provider"] == "invented-local"
    assert result == json.loads(json.dumps(result, allow_nan=False))
    assert "Invented gap" not in json.dumps(result)


def test_each_pair_equals_a_separate_d75_study(data):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = data
    for pair in _run(*data)["pairs"]:
        runs = pair["runs"]
        refs = {
            key: {**ref, "prior_use": {r: ref["prior_use"][r] for r in runs}}
            for key, ref in study["references"].items()
        }
        subset = {
            **study,
            "fields": [[run, "score"] for run in runs],
            "references": refs,
        }
        standalone = _run(subset, planned, saved, multi=False)
        for key in ("contrast", "overlap"):
            assert pair[key] == standalone[key]
        assert all(
            "declared_sequences" not in item for item in standalone["coverage"]["pairs"]
        )


def test_only_the_affected_pairs_lose_mismatched_views(data):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = data

    def with_views(snapshot):
        runs = []
        for run in snapshot.runs:
            value = "view-one" if run.run_id == "A" else "view-two"
            views = {
                **run.views,
                "input-4": {
                    **run.views["input-4"],
                    "sequence": value,
                    "correspondence": "invented private mapping",
                },
            }
            runs.append(replace(run, views=views))
        return replace(snapshot, runs=tuple(runs))

    report = _run(study, with_views(planned), with_views(saved))
    ab, ac, bc = report["pairs"]
    assert "input-4" not in report["coverage"]["declared_sequences"]
    assert (
        report["coverage"]["pairs"][1]["declared_sequences"]["input-4"] == "different"
    )
    assert ac["contrast"]["excluded"]["P3"] == "different_declared_views"
    assert ac["contrast"]["reasons"] == ["no_paired_positive"]
    assert ac["contrast"]["roc_auc"] is None
    assert "tuning" not in ac["history"]["per_run"]["C"]
    assert ab["contrast"]["first_minus_second"] == 0.25
    assert bc["contrast"]["first_minus_second"] == 1
    assert "view-one" not in json.dumps(report)
    assert "private mapping" not in json.dumps(report)


def test_common_support_excludes_conflicting_views_without_changing_other_pairs(data):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = data

    def with_views(snapshot):
        runs = []
        for run in snapshot.runs:
            views = dict(run.views)
            for token in ("input-0", "input-2"):
                value = "other" if token == "input-0" and run.run_id == "C" else "same"
                views[token] = {
                    **views[token],
                    "sequence": value,
                    "correspondence": "invented",
                }
            runs.append(replace(run, views=views))
        return replace(snapshot, runs=tuple(runs))

    a, b, c = saved.runs
    c = replace(c, rows=(*c.rows, a.rows[0], a.rows[2]), details={})
    result = _run(
        study, with_views(planned), with_views(replace(saved, runs=(a, b, c)))
    )
    assert result["coverage"]["passed_all"] == 3
    assert result["common_support"]["included"] == {"N1": "input-2"}
    assert result["common_support"]["excluded"]["P1"] == "different_declared_views"
    ab, ac, bc = result["pairs"]
    assert ab["contrast"]["included"]["P1"] == "input-0"
    assert ab["contrast"]["first_minus_second"] == 0.25
    for pair in (ac, bc):
        assert pair["contrast"]["excluded"]["P1"] == "different_declared_views"
        assert pair["contrast"]["included"]["N1"] == "input-2"


@pytest.mark.parametrize("change", ["failure", "categorical"])
def test_bad_third_method_does_not_suppress_a_valid_pair(data, change):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = data
    a, b, c = saved.runs
    if change == "failure":
        c = replace(c, operation_failure="private operation failure")
        reason = "no_paired_negative"
    else:
        categorical = replace(
            planned.profiles[0],
            profile_id="decision",
            outputs=(OutputDefinition("score", "raw", "Decision", kind="boolean"),),
        )
        profiles = (*planned.profiles, categorical)
        x, y, z = planned.runs
        planned = replace(
            planned, profiles=profiles, runs=(x, y, replace(z, profile_id="decision"))
        )
        rows = tuple(
            ProviderRow(row.token, {**row.values, "raw": True}) for row in c.rows
        )
        c = replace(c, profile_id="decision", rows=rows)
        saved = replace(saved, profiles=profiles)
        reason = "non_numeric_field"
    report = _run(study, planned, replace(saved, runs=(a, b, c)))
    ab, ac, bc = report["pairs"]
    assert ab["contrast"]["status"] == "descriptive"
    assert ab["contrast"]["first_minus_second"] == 0.25
    for pair in (ac, bc):
        assert reason in pair["contrast"]["reasons"]
        assert pair["contrast"]["roc_auc"] is None
    assert "private operation failure" not in json.dumps(report)


def test_replay_binds_a_local_version_and_run_order(data):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = data
    before = _run(*data)
    a, b, c = saved.runs
    changed = replace(c, provenance=replace(c.provenance, bundle_id="C-v2"))
    with pytest.raises(ValueError, match="declarations"):
        _run(study, planned, replace(saved, runs=(a, b, changed)))
    shuffled = replace(saved, runs=(c, b, a))
    assert _run(study, planned, shuffled)["pairs"] == before["pairs"]
    reverse = {**study, "fields": study["fields"][::-1]}
    with pytest.raises(ValueError, match="expected SHA-256"):
        comparison.compare_panel(
            _inputs(reverse, planned)[0],
            saved.to_json().encode(),
            all_pairs=True,
            expected_plan_sha256=before["plan_sha256"],
        )
    reversed_pairs = _run(reverse, planned, saved)["pairs"]
    assert [p["runs"] for p in reversed_pairs] == [["C", "B"], ["C", "A"], ["B", "A"]]
    assert [p["contrast"]["first_minus_second"] for p in reversed_pairs] == [
        -1,
        1,
        -0.25,
    ]


def test_history_counts_distinct_measured_ids_in_registered_runs(data):
    study, _, _ = data
    history = reference_history(study, ["P3", "P3", "U"], runs=["C", "A"])
    assert history["joint"] == [
        {
            "roles": {"C": "tuning", "A": "no_known_use"},
            "measured_positive": 1,
            "measured_negative": 0,
        }
    ]
    for invalid in (["A", "A"], [], ["absent"]):
        with pytest.raises(ValueError, match="distinct registered"):
            reference_history(study, [], runs=invalid)
    with pytest.raises(TypeError, match="run IDs"):
        reference_history(study, [], runs="AB")
    with pytest.raises(TypeError, match="reference IDs"):
        reference_history(study, "P3")


@pytest.mark.parametrize("available", [False, True])
def test_many_fields_with_no_common_outputs_and_one_backend_check(
    data, monkeypatch, available
):
    if available:
        pytest.importorskip("sklearn.metrics")
    study, planned, saved = data
    names = [f"run-{i}" for i in range(21)]
    study["fields"] = [[name, "score"] for name in names]
    for ref in study["references"].values():
        ref["prior_use"] = {name: ref["prior_use"]["A"] for name in names}

    def expand(snapshot):
        base = snapshot.runs[0]
        runs = tuple(
            replace(
                base,
                run_id=name,
                provenance=replace(base.provenance, bundle_id=name),
                rows=tuple(row for j, row in enumerate(base.rows[:4]) if j != i % 4),
                details={},
            )
            for i, name in enumerate(names)
        )
        return replace(snapshot, runs=runs)

    checks = []

    def backend_check(name):
        checks.append(name)
        return available

    monkeypatch.setattr(comparison, "is_installed", backend_check)
    report = _run(study, expand(planned), expand(saved))
    assert checks == ["sklearn"]
    assert report["coverage"]["passed_all"] == 0
    assert report["common_support"]["included"] == {}
    assert [p["runs"] for p in report["pairs"]] == [
        list(pair) for pair in combinations(names, 2)
    ]
    assert len(report["pairs"]) == 210
    assert all(p["overlap"]["all"]["both"] in (2, 3) for p in report["pairs"])
    # Omitting P1 in six runs and P2 in five leaves 30 pairs without a positive.
    # The two negative omissions each affect five runs, leaving 25 without a negative.
    reasons = [reason for p in report["pairs"] for reason in p["contrast"]["reasons"]]
    assert reasons.count("no_paired_positive") == 30
    assert reasons.count("no_paired_negative") == 25
    assert reasons.count("scikit_learn_unavailable") == (0 if available else 155)
    scored = [
        p["contrast"] for p in report["pairs"] if p["contrast"]["roc_auc"] is not None
    ]
    assert len(scored) == (155 if available else 0)
    assert all(item["first_minus_second"] == 0 for item in scored)


def test_cli_plan_replay_and_example_match(tmp_path, capsys):
    pytest.importorskip("sklearn.metrics")
    study, planned, saved = example_files("abc")
    register = tmp_path / "study.json"
    assessment = tmp_path / "plan.json"
    register.write_bytes(study)
    assessment.write_bytes(planned)
    flags = [
        "--all-pairs",
        "--study",
        str(register),
        "--assessment",
        str(assessment),
        "--json",
    ]
    comparison.main([*flags, "--plan"])
    plan = json.loads(capsys.readouterr().out)
    assert (
        plan["plan_sha256"]
        == "5b22594ee859d1fafcfefebf63527f68ad33de8f23775e1eab72445bbe642139"
    )
    assessment.write_bytes(saved)
    with pytest.raises(SystemExit, match="2"):
        comparison.main(flags)
    capsys.readouterr()
    comparison.main([*flags, "--expected-plan-sha256", plan["plan_sha256"]])
    report = json.loads(capsys.readouterr().out)
    comparison.main(["--example", "abc", "--json"])
    assert report == json.loads(capsys.readouterr().out)
    comparison.main(["--all-pairs", "--example"])
    text = capsys.readouterr().out
    assert (
        "Pairs in study order: 3" in text
        and "Shared references: 0 positive, 0 negative" in text
    )
    assert "C-v1" in text and "'C' tuning (1)" in text and "'C' unknown (1)" in text
    comparison.main(["--example", "xy", "--all-pairs"])
    assert (
        "Unavailable (no_paired_positive, no_paired_negative)"
        in capsys.readouterr().out
    )
