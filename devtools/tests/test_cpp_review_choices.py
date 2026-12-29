"""Counterexamples for the CPP pilot. No sequences, predictors or real outcomes."""

import json

import pytest

import peptidemt as pmt

# Prior review tier, target support and two columns of invented flags.
# B and C tie on target evidence. Missing evidence differs from a negative flag.
CASES = {
    "A": (1, True, False, True),
    "B": (2, True, None, True),
    "C": (2, True, True, False),
    "D": (3, True, True, True),
    "E": (None, None, True, True),
}


def _pool(order):
    inputs = pmt.prepare_sequences(
        pmt.SequenceRecord(None, header=name, context={"tier": CASES[name][0]})
        for name in order
    )
    profile = pmt.AssessmentProfile(
        "invented",
        (pmt.OutputDefinition("support", "flag", "Illustrative flag", kind="boolean"),),
        id_field="case",
    )
    views = {item.token: {"provider_id": item.proposal.header} for item in inputs}
    runs = []
    for column, name in enumerate(("target", "X", "Y"), start=1):
        rows = tuple(
            pmt.ProviderRow(item.token, {"case": item.proposal.header, "flag": flag})
            for item in reversed(inputs)
            if (flag := CASES[item.proposal.header][column]) is not None
        )
        runs.append(
            pmt.AssessmentRun(
                name,
                profile.profile_id,
                rows,
                pmt.Provenance("invented", name, "controlled-fixture"),
                views=views,
            )
        )
    return pmt.AssessmentSet("invented-review", inputs, (profile,), tuple(runs))


@pytest.mark.parametrize("order", ["ABCDE", "EDCBA"])
def test_same_evidence_different_review_choices(order):
    pool = _pool(order)
    raw = pool.to_json().encode()
    digest = pmt.review_assessments(pool)["assessment_sha256"]
    tokens = {item.proposal.header: item.token for item in pool.inputs}
    checks = {
        name: {"run": name, "output": "support", "equals": True}
        for name in ("target", "X", "Y")
    }
    # Required flags determine eligibility. The two-slot choices below are
    # explicit manual decisions, never inferred from provider or pool order.
    available = {}
    for required, eligible in (("", "ABCD"), ("X", "CD"), ("Y", "ABD"), ("XY", "D")):
        policy = {
            "purpose": "Review eligibility in the invented pool",
            "checks": checks,
            "select_when": [{"target": "met", **dict.fromkeys(required, "met")}],
        }
        report = pmt.select_assessments(pool, policy=policy)
        files = raw, report.to_json().encode(), b"[]"
        review = pmt.review_round(
            *files,
            json.dumps(pmt.prepare_round(*files)).encode(),
            include_proposal_details=True,
        )
        assert report.assessment_sha256 == digest
        available[required] = set(review["selected"])
        assert available[required] == {tokens[name] for name in eligible}
        by_id = {row["header"]: row["checks"] for row in review["candidates"]}
        assert by_id["A"]["X"]["outcome"] == "not_met"
        assert by_id["B"]["X"]["outcome"] == "unresolved"
        assert by_id["C"]["X"]["outcome"] == "met"
        assert by_id["E"]["target"]["outcome"] == "unresolved"
        tiers = {row["header"]: row["context"]["tier"] for row in review["candidates"]}
        assert tiers["A"] < tiers["B"] == tiers["C"] < tiers["D"]

    choices = {}
    for purpose, required, names in (
        ("Target alone", "", "AB"),
        ("X breaks the tie", "", "AC"),
        ("Require X", "X", "CD"),
        ("Require Y", "Y", "AB"),
        ("Require X and Y", "XY", "D"),
    ):
        choice = {
            "schema": "peptidemt.manual_selection@1",
            "assessment_sha256": digest,
            "purpose": purpose,
            "selected": [tokens[name] for name in names],
        }
        files = raw, json.dumps(choice).encode(), b"[]"
        saved = json.dumps(pmt.prepare_manual_round(*files)).encode()
        reopened = pmt.review_round(*files, saved, include_proposal_details=True)
        assert reopened["assessment_sha256"] == digest
        assert len(reopened["selected"]) == min(2, len(available[required]))
        assert set(reopened["selected"]) <= available[required]
        headers = {item["token"]: item["header"] for item in reopened["candidates"]}
        assert [headers[token] for token in reopened["selected"]] == list(names)
        choices[purpose] = {headers[token] for token in reopened["selected"]}
        assert reopened["actions"] == []

    # Two incompatible hypothetical endpoints fit exactly the same observed
    # inputs. Neither endpoint went into the assessment or the manual choices.
    assert [len(ids & {"A", "B"}) for ids in choices.values()] == [2, 1, 0, 2, 0]
    assert [len(ids & {"C", "D"}) for ids in choices.values()] == [0, 1, 2, 0, 1]
