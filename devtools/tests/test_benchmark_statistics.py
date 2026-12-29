"""Arithmetic checks for the invented A/B panel in the benchmark discussion."""

import csv
from itertools import product
from pathlib import Path

import pytest

GUIDE = Path(__file__).resolve().parents[2] / "devguide"
COMMON = ("P1", "P2", "N1", "N2")


@pytest.fixture(scope="module")
def panel():
    example = GUIDE / "evidence/benchmark_statistics_example_2026_12_27.csv"
    with example.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 9
    panel = {row["case"]: row for row in rows}
    assert len(panel) == len(rows)
    return panel


@pytest.fixture(scope="module")
def auc():
    return pytest.importorskip("sklearn.metrics").roc_auc_score


def test_equal_coverage_hides_different_cases(panel):
    note = GUIDE / "benchmark_statistics_2026_12_27.md"
    lines = note.read_text(encoding="utf-8").splitlines()
    for row in panel.values():
        assert "| " + " | ".join(row.values()) + " |" in lines
    positives = {key for key, row in panel.items() if row["reference"] == "positive"}
    negatives = {key for key, row in panel.items() if row["reference"] == "negative"}
    labelled = positives | negatives
    assert panel.keys() - labelled == {"U"}
    covered = {}
    for method, abstention, failure in [("A", "P4", "N4"), ("B", "P3", "N3")]:
        gaps = {
            key: row[method]
            for key, row in panel.items()
            if row[method] in {"abstained", "failed"}
        }
        assert gaps == {abstention: "abstained", failure: "failed"}
        covered[method] = panel.keys() - gaps.keys()
    a, b = covered["A"], covered["B"]
    assert len(a) == len(b) == 7
    assert a & b == {*COMMON, "U"}
    assert a & labelled == {*COMMON, "P3", "N3"}
    assert b & labelled == {*COMMON, "P4", "N4"}
    assert panel["N4"]["B"] == "0"
    for title, cases in (
        ("All nine", panel.keys()),
        ("Eight labelled", labelled),
        ("Four positives", positives),
        ("Four negatives", negatives),
    ):
        counts = [
            len(cases & subset) for subset in (a - b, b - a, a & b, cases - a - b)
        ]
        assert f"| {title} | " + " | ".join(map(str, counts)) + " |" in lines


@pytest.mark.parametrize(
    "method, extra, expected",
    [("A", ("P3", "N3"), 4 / 9), ("B", ("P4", "N4"), 8 / 9)],
)
def test_separate_populations(panel, auc, method, extra, expected):
    rows = [panel[key] for key in COMMON + extra]
    assert auc(
        [row["reference"] == "positive" for row in rows],
        [int(row[method]) for row in rows],
    ) == pytest.approx(expected)


@pytest.mark.parametrize(
    "hypothesis, expected_a, expected_b, delta",
    [
        (None, 1, 3 / 4, 1 / 4),
        ("positive", 1, 1 / 2, 1 / 2),
        ("negative", 2 / 3, 5 / 6, -1 / 6),
    ],
)
def test_one_reference_scenario_for_both_columns(
    panel, auc, hypothesis, expected_a, expected_b, delta
):
    assert panel["U"]["reference"] == "unlabelled"
    keys = COMMON if hypothesis is None else (*COMMON, "U")
    labels = [panel[key]["reference"] for key in COMMON]
    if hypothesis is not None:
        labels.append(hypothesis)
    truth = [label == "positive" for label in labels]
    a, b = (
        auc(truth, [int(panel[key][column]) for key in keys]) for column in ("A", "B")
    )
    assert (a, b, a - b) == pytest.approx((expected_a, expected_b, delta))


def test_influence_of_each_shared_case(panel, auc):
    differences = []
    for omitted in COMMON:
        rows = [panel[key] for key in COMMON if key != omitted]
        truth = [row["reference"] == "positive" for row in rows]
        a, b = (auc(truth, [int(row[column]) for row in rows]) for column in ("A", "B"))
        differences.append(a - b)
    assert differences == pytest.approx([1 / 2, 0, 0, 1 / 2])


def test_resampling_can_lose_a_class(panel):
    draws = list(product(COMMON, repeat=4))
    assert len(draws) == 256
    assert (
        sum(len({panel[key]["reference"] for key in draw}) == 1 for draw in draws) == 32
    )


def test_rounding_can_create_a_tie(auc):
    scores = [0.491, 0.492]
    assert auc([0, 1], scores) == 1
    assert auc([0, 1], [round(score, 2) for score in scores]) == 0.5
