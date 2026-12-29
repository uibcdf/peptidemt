"""Replay the two proposed documentary decisions without a scientific provider."""

import json
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

import pytest

from peptidemt import (
    AssessmentSet,
    SequenceRecord,
    bind_round_docking,
    prepare_manual_round,
    prepare_sequences,
    review_assessments,
    review_round,
    verify_round,
)

SHEET = (
    Path(__file__).resolve().parents[2]
    / "devguide/evidence/mdm2_cpp_pilot_2026_12_26.json"
)
PIN = "96f051b2fde31a454826ab3a2b567f1474fddb28053e8c82b08b9f44a0c6c538"


def _assessment():
    raw = SHEET.read_bytes()
    assert sha256(raw).hexdigest() == PIN
    sheet = json.loads(raw)
    inputs = prepare_sequences(
        SequenceRecord(
            sequence=None,
            header=row["name"],
            source=sheet["sources"]["Chang"],
            chemistry={"reported": row["chemistry"]},
            context={"role": row["role"]},
        )
        for row in sheet["candidates"]
    )
    return AssessmentSet(
        "mdm2-cpp-review-2026-12-26",
        inputs,
        details={"sheet": SHEET.name, "sheet_sha256": PIN},
    )


def _manual_round(raw, purpose, names):
    assessment = AssessmentSet.from_json(raw)
    by_name = {item.proposal.header: item.token for item in assessment.inputs}
    choice = {
        "schema": "peptidemt.manual_selection@1",
        "assessment_sha256": review_assessments(assessment)["assessment_sha256"],
        "purpose": purpose,
        "selected": [by_name[name] for name in names],
    }
    sources = (raw, json.dumps(choice).encode(), b"[]")
    return (*sources, json.dumps(prepare_manual_round(*sources)).encode())


def test_same_pool_two_manual_decisions():
    raw = _assessment().to_json().encode()
    shortlist = _manual_round(raw, "Require direct access and site evidence", [])
    gaps = _manual_round(raw, "Review missing access and site records", ["ATSP-7041"])
    for files, expected in ((shortlist, []), (gaps, ["input-0"])):
        review = review_round(*files, include_proposal_details=True)
        assert review["selected"] == expected
        assert review["actions"] == []
        assert review["runs"] == {}
        assert review["assessment_sha256"] == sha256(raw).hexdigest()
        saved = AssessmentSet.from_json(files[0])
        assert saved.details["sheet_sha256"] == sha256(SHEET.read_bytes()).hexdigest()
        by_token = {item["token"]: item for item in review["candidates"]}
        assert [item["header"] for item in by_token.values()] == [
            "ATSP-7041",
            "ATSP-7342",
        ]
        assert [by_token[token]["header"] for token in review["selected"]] == (
            ["ATSP-7041"] if expected else []
        )
        assert all(
            by_token[item.token]["chemistry"] == item.proposal.chemistry
            and by_token[item.token]["context"] == item.proposal.context
            and by_token[item.token]["sequence"] is None
            for item in saved.inputs
        )

    with pytest.raises(ValueError, match="Saved draft differs"):
        verify_round(*shortlist[:3], gaps[3])


def test_substituted_fluorescent_derivative_cannot_reuse_manual_choice():
    pool = _assessment()
    files = _manual_round(pool.to_json().encode(), "Review source", ["ATSP-7041"])
    parent, control = pool.inputs
    swapped = replace(parent.proposal, header="FITC-ATSP-7041")
    altered = replace(pool, inputs=(replace(parent, proposal=swapped), control))
    with pytest.raises(ValueError, match="does not match the manual selection"):
        verify_round(altered.to_json().encode(), *files[1:])


def test_documentary_identity_cannot_receive_a_sequence_pose(tmp_path):
    files = _manual_round(
        _assessment().to_json().encode(), "Review source", ["ATSP-7041"]
    )
    with pytest.raises(ValueError, match="canonical sequence-only proposal"):
        bind_round_docking(
            *files,
            tmp_path / "absent",
            archive_sha256="0" * 64,
            candidate_token="input-0",
            pose_index=0,
            target="human MDM2",
            target_reference="1YCR A",
            site="p53 interface",
        )
