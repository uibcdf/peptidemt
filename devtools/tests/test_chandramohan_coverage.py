"""Coverage of two published fields in the pinned Supplementary Data 1."""

import json
import os
import re
from collections import Counter, defaultdict
from decimal import Decimal
from hashlib import md5, sha256
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

import pytest

INDEX = "dc66723e4b833ec86aa236102d638dd8113740ae1d3a2408f3f656302751694f"
BOOK = "cc814db9acd610018f8cf4d6b030a95fb5a3659aa49bb3644c0883700a637553"
FILENAME = "41467_2023_43346_MOESM4_ESM.xlsx"


def _status(text):
    text = text.strip()
    if not text:
        return "missing"
    match = re.fullmatch(r"([<>]?)\s*[0-9]+(?:\.[0-9]+)?(?:[Ee][+-]?[0-9]+)?", text)
    if not match:
        raise ValueError("Unknown endpoint notation")
    return match[1] or "number"


def test_missing_and_limited_values_are_distinct():
    assert [_status(v) for v in ("", "\xa0", "0", "2.5", "> 2", "<1")] == [
        "missing",
        "missing",
        "number",
        "number",
        ">",
        "<",
    ]
    with pytest.raises(ValueError, match="Unknown endpoint"):
        _status("unclassified")


@pytest.fixture(scope="module")
def peptide_rows():
    folder = os.environ.get("PEPTIDEMT_CPP_REVIEW_DATA")
    if not folder:
        pytest.skip("Set PEPTIDEMT_CPP_REVIEW_DATA to the shared PeptideMT data root")
    directory = Path(folder) / "cpp-mdm2-chandramohan-2026-12-27"
    raw_index = (directory / "PMC10786919.1.json").read_bytes()
    raw_book = (directory / FILENAME).read_bytes()
    if sha256(raw_index).hexdigest() != INDEX or sha256(raw_book).hexdigest() != BOOK:
        pytest.fail("Unexpected PMC archive bytes")
    index = json.loads(raw_index)
    assert index["doi"] == "10.1038/s41467-023-43346-4"
    checksum = md5(raw_book, usedforsecurity=False).hexdigest()
    assert (
        f"s3://pmc-oa-opendata/PMC10786919.1/{FILENAME}?md5={checksum}"
        in index["media_urls"]
    )

    # Read only literal cells from this fixed worksheet. Do not open Excel.
    with ZipFile(BytesIO(raw_book)) as archive:
        table = ElementTree.fromstring(archive.read("xl/sharedStrings.xml"))
        strings = ["".join(t.text or "" for t in s.findall(".//{*}t")) for s in table]
        sheet = ElementTree.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    assert sheet.find(".//{*}f") is None
    rows = {}
    for row in sheet.findall("./{*}sheetData/{*}row"):
        cells = {}
        for cell in row.findall("{*}c"):
            column = cell.attrib["r"].rstrip("0123456789")
            value = cell.findtext("{*}v")
            if value is not None and column in {"A", "B", "C", "AE", "AF", "AG"}:
                cells[column] = strings[int(value)] if cell.get("t") == "s" else value
        rows[int(row.attrib["r"])] = cells
    for header in (3, 370, 416):
        assert rows[header - 1]["AE"] == "4Hr"
        assert rows[header - 2]["AG"] == "FP binding assay KD (nM)"
        assert rows[header - 2]["AE"] == "Nanoclick permeability assay EC50 (nM)"
        assert {k: v.strip() for k, v in rows[header].items()} == {
            "A": "MP-ID",
            "B": "CHEMICAL_NAME",
            "C": "TRIVIAL_NAME",
            "AE": "EC50",
            "AF": "% Effect",
            "AG": "KD",
        }
    records = {
        i: r for i, r in rows.items() if re.fullmatch("MP-[0-9]+", r.get("A", ""))
    }
    assert records.keys() == set(range(4, 367)) | set(range(371, 413)) | set(
        range(417, 425)
    )
    assert len({r["A"] for r in records.values()}) == 413
    assert records[4]["A"] == "MP-081"
    return records


def test_coverage_by_block_and_qualifier(peptide_rows):
    def status(row):
        return _status(row.get("AG", "")), _status(row.get("AE", ""))

    counts = Counter(status(r) for r in peptide_rows.values())
    assert counts == {
        ("number", "number"): 172,
        ("number", ">"): 18,
        (">", "number"): 9,
        ("<", "number"): 7,
        ("number", "missing"): 89,
        ("<", "missing"): 8,
        ("missing", "number"): 12,
        ("missing", "missing"): 98,
    }
    assert status(peptide_rows[4]) == ("number", "number")
    assert status(peptide_rows[410])[1] == "missing"
    # Check all five outcomes in the published review, including the two
    # single-endpoint categories and rows with neither measurement.
    guide = Path(__file__).resolve().parents[2] / "devguide"
    report = (guide / "cpp_mdm2_supplement_2026_12_27.md").read_text(encoding="utf-8")
    for first, last in ((4, 366), (371, 412), (417, 424)):
        group = [status(peptide_rows[i]) for i in range(first, last + 1)]
        numeric = group.count(("number", "number"))
        limited = sum("missing" not in pair for pair in group) - numeric
        binding = sum(a != "missing" and b == "missing" for a, b in group)
        exposure = sum(a == "missing" and b != "missing" for a, b in group)
        neither = group.count(("missing", "missing"))
        totals = (len(group), numeric, limited, binding, exposure, neither)
        assert f"{first}–{last} | " + " | ".join(map(str, totals)) + " |" in report
    assert (
        sum(
            bool(r.get("AF", "").strip()) and not r.get("AE", "").strip()
            for r in peptide_rows.values()
        )
        == 24
    )


def test_count_pairs_before_comparing_names(peptide_rows):
    # No join between rows sharing a reported chemical name.
    names = Counter()
    paired = Counter()
    numeric = Counter()
    for row in peptide_rows.values():
        name = row["B"]
        names[name] += 1
        endpoints = [_status(row.get(c, "")) for c in ("AG", "AE")]
        if "missing" not in endpoints:
            paired[name] += 1
        if endpoints == ["number", "number"]:
            numeric[name] += 1
    assert len(names) == 407
    assert (paired.total(), len(paired)) == (206, 202)
    assert Counter(paired.values()) == {1: 198, 2: 4}
    assert (numeric.total(), len(numeric)) == (172, 168)


def test_name_collisions_do_not_identify_replicates(peptide_rows):
    """Check the published labels and equality of readings without pooling them."""
    rows = peptide_rows.values()
    assert len({row["C"] for row in rows if row["C"].strip()}) == 413
    names = Counter(row["B"] for row in rows)
    assert Counter(names.values()) == {1: 402, 2: 4, 3: 1}
    assert names[peptide_rows[4]["B"]] == 1

    paired = defaultdict(list)
    for row in rows:
        if all(_status(row.get(c, "")) == "number" for c in ("AG", "AE")):
            paired[row["B"]].append(row)
    repeated = [group for group in paired.values() if len(group) > 1]
    assert Counter(len(group) for group in repeated) == {2: 4}
    for column in ("AG", "AE"):
        # Decimal comparison ignores differences in the printed precision.
        distinct = sum(Decimal(a[column]) != Decimal(b[column]) for a, b in repeated)
        assert distinct == 4


def test_count_spurious_name_matches_without_creating_cross_record_pairs(peptide_rows):
    # Count a hypothetical name-only join by multiplicity, including limits.
    counts = []
    for column in ("AG", "AE"):
        counts.append(
            Counter(
                row["B"]
                for row in peptide_rows.values()
                if _status(row.get(column, "")) != "missing"
            )
        )
    binding, exposure = counts
    by_name = sum(n * exposure[name] for name, n in binding.items())
    by_id = sum(
        all(_status(row.get(c, "")) != "missing" for c in ("AG", "AE"))
        for row in peptide_rows.values()
    )
    assert (by_name, by_id, by_name - by_id) == (216, 206, 10)
