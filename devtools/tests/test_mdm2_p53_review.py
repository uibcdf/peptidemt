"""Check the documentary example against the original sheet and pilot."""

import json
import runpy
import shutil
import socket
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

import pytest

from examples import mdm2_p53_review as example
from peptidemt import AssessmentSet, review_assessments

ROOT = Path(__file__).resolve().parents[2]
SHEET = ROOT / "devguide" / "evidence" / example.SHEET


def test_reopened_notes_are_separate_from_the_pilot():
    raw = SHEET.read_bytes()
    reading = example.read_review(raw)
    reopened = AssessmentSet.from_json(reading.to_json())
    assert reopened == reading
    assert not reopened.profiles and not reopened.runs
    assert all(item.proposal.sequence is None for item in reopened.inputs)
    assert reopened.details["sheet_sha256"] == sha256(raw).hexdigest()

    pilot = replace(
        reopened,
        snapshot_id="mdm2-cpp-review-2026-12-26",
        details={"sheet": SHEET.name, "sheet_sha256": sha256(raw).hexdigest()},
    )
    original = "abae3790078de3351ff720476c06addfe1e67d05ff9380b798769f61eddfb5e4"
    assert sha256(pilot.to_json().encode()).hexdigest() == original
    assert reopened.details["pilot_assessment_sha256"] == original
    assert review_assessments(reopened)["assessment_sha256"] != original
    with pytest.raises(TypeError):
        reopened.details["parent_notes"]["input-0"][0]["reported"] = "replacement"


def test_each_paper_panel_and_specimen_keeps_its_own_text():
    raw = SHEET.read_bytes()
    sheet = json.loads(raw)
    reading = example.read_review(raw)
    notes = reading.details

    def check_notes(rows, originals):
        for row, original in zip(rows, originals, strict=True):
            assert {
                k: v for k, v in row.items() if k not in {"url", "reading"}
            } == original
            assert row["url"] == sheet["sources"][row["source"]]
            assert row["reading"]

    parents = notes["parent_notes"]
    assert tuple(parents) == ("input-0", "input-1")
    assert [len(rows) for rows in parents.values()] == [5, 3]
    for item, original in zip(reading.inputs, sheet["candidates"], strict=True):
        assert item.proposal.header == original["name"]
        assert item.proposal.context["role"] == original["role"]
        assert item.proposal.chemistry["reported"] == original["chemistry"]
        check_notes(parents[item.token], original["observations"])

    labelled = notes["separate_specimens"]
    assert len(labelled) == 4
    check_notes(labelled, sheet["separate_specimens"])
    assert labelled[1]["related_control"] == reading.inputs[1].proposal.header
    assert "Supplementary Table 1" in labelled[2]["reading"]
    assert all("related_control" not in row for row in parents["input-1"])

    structures = notes["structures"]
    assert len(structures) == 3
    for row, original in zip(structures, sheet["structures"], strict=True):
        assert {key: row[key] for key in original} == original
        assert row["url"] == f"https://www.rcsb.org/structure/{original['entry']}"
        assert row["reading"]
    assert len(notes["unresolved"]) == 3


def test_missing_and_negative_observations_stay_distinct():
    control = example.load_review().details["parent_notes"]["input-1"]
    assert not any(row["panel"] == "1B" for row in control)
    reported = next(row for row in control if row["panel"] == "2g")
    assert reported["reported"] == "no disruption observed"
    assert "cell entry open" in reported["reading"]


def test_wrong_assessment_identity_stops_the_reading(monkeypatch):
    monkeypatch.setattr(example, "PILOT_SHA256", "0" * 64)
    with pytest.raises(ValueError, match="original pilot"):
        example.read_review(SHEET.read_bytes())


def test_relocated_script_checks_the_adjacent_sheet_before_reading(
    tmp_path, capsys, monkeypatch
):
    def offline(*args, **kwargs):
        pytest.fail("Unexpected network access")

    monkeypatch.setattr(socket.socket, "connect", offline)
    monkeypatch.setattr(socket, "getaddrinfo", offline)
    script = shutil.copy(example.__file__, tmp_path)
    local = Path(shutil.copy(SHEET, tmp_path))
    runpy.run_path(script, run_name="__main__")
    output = capsys.readouterr().out
    assert output.count("https://pmc.ncbi.nlm.nih.gov/") == 12
    assert output.count("https://www.rcsb.org/structure/") == 3
    assert output.index("Labelled specimens") < output.index("FAM-mt-7041")
    assert "Unresolved in these sources" in output

    altered = local.read_bytes().replace(b"delayed inhibition", b"replacement")
    assert altered != SHEET.read_bytes()
    local.write_bytes(altered)
    with pytest.raises(ValueError, match="original bytes"):
        runpy.run_path(script, run_name="__main__")
    assert not capsys.readouterr().out
