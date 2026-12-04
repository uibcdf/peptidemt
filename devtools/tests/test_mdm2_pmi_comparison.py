"""Artificial controls for the finite PMI comparison and reference pin."""

import json

import pytest

from devtools import mdm2_pmi_comparison as case


@pytest.fixture
def inputs(tmp_path, monkeypatch):
    kds = ("1", "1", "2", "3", "4", "4", "5", "6", "7", "8", "9", "10")
    source = []
    for index, kd in zip((3, 4, 5, 6, *range(8, 16)), kds, strict=True):
        source.append(
            {
                "table": "T1",
                "target": "MDM2",
                "html_tr_index": index,
                "occurrence_id": f"row-{index}",
                "evidence_id": f"evidence-{index}",
                "kd_decimal": kd,
                "sd_decimal": "0.120",
                "unit": "mole/liter",
            }
        )
    source.insert(4, {**source[0], "html_tr_index": 7, "occurrence_id": "alias"})
    source.extend(
        (
            {**source[0], "target": "MDMX", "evidence_id": "other-target"},
            {**source[0], "table": "T3", "evidence_id": "other-table"},
            {**source[0], "html_tr_index": 17, "evidence_id": "other-block"},
        )
    )
    reference = tmp_path / "reference.json"
    reference.write_text(json.dumps({"occurrences": source}))
    monkeypatch.setattr(case, "REFERENCE_SHA256", case.digest(reference.read_bytes()))
    scores = tmp_path / "scores.json"
    payload = {
        "schema": case.SCORES,
        "stronger": "lower",
        "definition": "Invented score",
        "unit": "1",
        "scores": dict.fromkeys(
            (
                row["evidence_id"]
                for row in source
                if row["evidence_id"].startswith("evidence-")
            ),
            "0",
        ),
    }
    return reference, scores, payload


@pytest.mark.parametrize("direction", ["lower", "higher"])
def test_complete_comparison_preserves_all_tie_categories(inputs, direction):
    reference, scores, payload = inputs
    numbers = (1, 1, 3, 2, 2, 4, 5, 6, 7, 8, 9, 10)
    payload["stronger"] = direction
    payload["scores"] = dict(
        zip(
            payload["scores"],
            (str(n if direction == "lower" else -n) for n in numbers),
            strict=True,
        )
    )
    scores.write_text(json.dumps(payload))
    report = case.compare(reference, scores)
    assert report["status"] == "complete"
    assert report["finite_scores"] == report["expected_scores"] == 12
    assert report["pair_counts"] == {
        "concordant": 61,
        "discordant": 2,
        "kd_tied_only": 1,
        "score_tied_only": 1,
        "both_tied": 1,
    }
    assert report["kendall_tau_b"] == pytest.approx(59 / 64)
    assert report["rows"][0]["source_occurrence_ids"] == ["row-3", "alias"]
    assert report["rows"][0]["sd_decimal"] == "0.120"


def test_partial_coverage_keeps_refusal_missing_and_nonfinite(inputs):
    reference, scores, payload = inputs
    payload["scores"]["evidence-3"] = {"reason": "artificial refusal"}
    del payload["scores"]["evidence-4"]
    payload["scores"]["evidence-5"] = "NaN"
    scores.write_text(json.dumps(payload))
    report = case.compare(reference, scores)
    assert report["status"] == "incomplete"
    assert report["finite_scores"] == 9
    assert report["pair_counts"] is None and report["kendall_tau_b"] is None
    assert [row["score"] for row in report["rows"][:3]] == [
        {"status": "unavailable", "reason": "artificial refusal"},
        {"status": "unavailable", "reason": "missing"},
        {"status": "unavailable", "reason": "nonfinite", "raw": "NaN"},
    ]


def test_constant_scores_are_undefined(inputs):
    reference, scores, payload = inputs
    scores.write_text(json.dumps(payload))
    report = case.compare(reference, scores)
    assert report["status"] == "undefined"
    assert report["kendall_tau_b"] is None
    assert sum(report["pair_counts"].values()) == 66


def test_exact_decimal_order_avoids_binary64_tie():
    lower, higher = map(case.Decimal, ("1.000000000000000001", "1.000000000000000002"))
    assert float(lower) == float(higher)
    assert case._ordered_codes([lower, higher]) == [0, 1]


@pytest.mark.parametrize("invalid", ["reference", "unknown", "duplicate"])
def test_invalid_source_or_score_correspondence_is_refused(inputs, invalid):
    reference, scores, payload = inputs
    pattern = "Expected the exact D53 reference"
    if invalid == "reference":
        reference.write_text("{}")
    if invalid == "unknown":
        payload["scores"]["alias"] = "1"
        pattern = "Unknown score evidence ID"
    score_text = json.dumps(payload)
    if invalid == "duplicate":
        score_text = score_text.replace(
            '"evidence-3": "0"', '"evidence-3": "0", "evidence-3": "1"'
        )
        pattern = "Duplicate JSON key"
    scores.write_text(score_text)
    with pytest.raises(ValueError, match=pattern):
        case.compare(reference, scores)
