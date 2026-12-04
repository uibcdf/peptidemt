"""Check the approved PMI–MDM2 comparison with saved artificial scores."""

import argparse
import json
from decimal import Decimal, InvalidOperation
from itertools import combinations
from pathlib import Path

from devtools.mdm2_t1a import EvidenceError, digest, require
from peptidemt._data import load_json

REFERENCE_SHA256 = "b9af350ef8a39febcb807c18c7d56d8a11391c2c6284ab689ac9d3293007cea6"
REFERENCE_BYTES = 582_445
SCORES = "peptidemt.mdm2_pmi_artificial_scores@1"
REPORT = "peptidemt.mdm2_pmi_artificial_comparison@1"


def _read(path, limit):
    with Path(path).open("rb") as stream:
        data = stream.read(limit + 1)
    require(len(data) <= limit, "Input exceeds the expected size limit")
    return data


def _cohort(reference):
    rows = {}
    for occurrence in reference["occurrences"]:
        if (
            occurrence["table"] != "T1"
            or occurrence["target"] != "MDM2"
            or not 3 <= occurrence["html_tr_index"] <= 15
        ):
            continue
        evidence_id = occurrence["evidence_id"]
        if evidence_id not in rows:
            rows[evidence_id] = {
                "evidence_id": evidence_id,
                "source_occurrence_ids": [],
                "kd_decimal": occurrence["kd_decimal"],
                "sd_decimal": occurrence["sd_decimal"],
                "kd_unit": occurrence["unit"],
            }
        rows[evidence_id]["source_occurrence_ids"].append(occurrence["occurrence_id"])
    return rows


def _score(raw):
    if isinstance(raw, dict):
        require(
            set(raw) == {"reason"}
            and isinstance(raw["reason"], str)
            and raw["reason"].strip(),
            "An unavailable score needs a nonempty reason",
        )
        return {"status": "unavailable", "reason": raw["reason"]}, None
    require(
        isinstance(raw, str),
        "A score must be a decimal string or an unavailable outcome",
    )
    try:
        value = Decimal(raw)
    except InvalidOperation as error:
        raise EvidenceError("Invalid decimal score") from error
    if not value.is_finite():
        return {"status": "unavailable", "reason": "nonfinite", "raw": raw}, None
    return {"status": "scored", "raw": raw}, value


def _ordered_codes(values, *, higher_is_stronger=False):
    order = sorted(set(values), reverse=higher_is_stronger)
    codes = {value: index for index, value in enumerate(order)}
    return [codes[value] for value in values]


def _pair_counts(kd_ranks, score_ranks):
    counts = dict.fromkeys(
        ("concordant", "discordant", "kd_tied_only", "score_tied_only", "both_tied"), 0
    )
    for (kd_left, score_left), (kd_right, score_right) in combinations(
        zip(kd_ranks, score_ranks, strict=True), 2
    ):
        kd_delta = kd_left - kd_right
        score_delta = score_left - score_right
        if not kd_delta and not score_delta:
            category = "both_tied"
        elif not kd_delta:
            category = "kd_tied_only"
        elif not score_delta:
            category = "score_tied_only"
        elif kd_delta * score_delta > 0:
            category = "concordant"
        else:
            category = "discordant"
        counts[category] += 1
    return counts


def compare(reference_path, score_path):
    """Return the finite comparison and coverage without scoring any peptide."""
    reference = _read(reference_path, REFERENCE_BYTES)
    require(digest(reference) == REFERENCE_SHA256, "Expected the exact D53 reference")
    rows = _cohort(load_json(reference))

    score_data = _read(score_path, 64 * 1024)
    score_input = load_json(score_data)
    require(
        isinstance(score_input, dict)
        and set(score_input) == {"schema", "stronger", "definition", "unit", "scores"}
        and score_input["schema"] == SCORES,
        "Expected the PMI artificial score format",
    )
    direction = score_input["stronger"]
    scores = score_input["scores"]
    require(direction in ("higher", "lower"), "Declare the stronger-score direction")
    for field in ("definition", "unit"):
        require(
            isinstance(score_input[field], str) and score_input[field].strip(),
            f"Declare score {field}",
        )
    require(
        isinstance(scores, dict) and scores.keys() <= rows.keys(),
        "Unknown score evidence ID",
    )

    finite = []
    for evidence_id, row in rows.items():
        if evidence_id not in scores:
            row["score"] = {"status": "unavailable", "reason": "missing"}
            continue
        outcome, value = _score(scores[evidence_id])
        row["score"] = outcome
        if value is not None:
            finite.append(value)

    report = {
        "schema": REPORT,
        "reference_sha256": REFERENCE_SHA256,
        "scores_sha256": digest(score_data),
        "score_definition": score_input["definition"],
        "score_unit": score_input["unit"],
        "stronger_score": direction,
        "rows": list(rows.values()),
        "finite_scores": len(finite),
        "expected_scores": len(rows),
        "status": "incomplete",
        "pair_counts": None,
        "kendall_tau_b": None,
    }
    if len(finite) == len(rows):
        kd_ranks = _ordered_codes([Decimal(row["kd_decimal"]) for row in rows.values()])
        score_ranks = _ordered_codes(finite, higher_is_stronger=direction == "higher")
        report["pair_counts"] = _pair_counts(kd_ranks, score_ranks)
        report["status"] = "undefined"
        if len(set(kd_ranks)) > 1 and len(set(score_ranks)) > 1:
            from scipy import __version__
            from scipy.stats import kendalltau

            report["kendall_tau_b"] = float(
                kendalltau(kd_ranks, score_ranks, variant="b").statistic
            )
            report["scipy_version"] = __version__
            report["status"] = "complete"
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("scores", type=Path)
    args = parser.parse_args()
    try:
        report = compare(args.reference, args.scores)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
