"""Check the finite documentary comparison without importing any predictor."""

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

import pytest

GUIDE = Path(__file__).resolve().parents[2] / "devguide"
EVIDENCE = GUIDE / "evidence"


@pytest.fixture
def records():
    with (EVIDENCE / "cpp_binder_coverage_2026_12_26.csv").open(
        encoding="utf-8", newline=""
    ) as stream:
        rows = list(csv.DictReader(stream, strict=True))
    assert all(None not in row and all(row.values()) for row in rows)
    by_id = {(row["study"], row["specimen"]): row for row in rows}
    assert len(by_id) == len(rows) == 32
    return by_id


def test_original_mdm2_panels_stay_with_their_reported_material(records):
    sheet = json.loads((EVIDENCE / "mdm2_cpp_pilot_2026_12_26.json").read_bytes())
    panels = defaultdict(list)
    for parent in sheet["candidates"]:
        for obs in parent["observations"]:
            panels[obs["source"], parent["name"]].append(obs)
    for key, observations in panels.items():
        row = records[key]
        assert row["form"] == "stapled"
        assert row["locator"].split("|") == [o["panel"] for o in observations]
        if key[0] == "Chang":
            assert row["mdm2_binding"].split("|") == [
                o["endpoint"].split()[-1] for o in observations
            ]
            assert row["cell_endpoint"] == "unresolved"
        else:
            assert row["mdm2_binding"] == "unresolved"
            assert row["cell_endpoint"] == "ReBiL"
            assert row["cell_observation"].split("|") == [
                o["reported"] for o in observations
            ]
    for specimen in sheet["separate_specimens"]:
        row = records[specimen["source"], specimen["name"]]
        assert row["form"] == specimen["name"].split("-")[0] + "-stapled"
        assert row["locator"] == specimen["panel"]
        assert row["cell_context"] == specimen["context"]
        assert row["cell_observation"] == specimen["reported"]
        assert row["mdm2_binding"] == "unresolved"


def test_classifiers_describe_only_the_four_panels_of_related_cores(records):
    wender = {
        "L-R9": "C1-R9",
        "Antennapedia43–58": "C1-Penetratin",
        "Tat49–57": "C1-Tat49-57",
    }
    c1 = json.loads((EVIDENCE / "cpp_C1_qualification_2026_11_15.json").read_bytes())
    assert {query["id"] for query in c1["queries"]} == set(wender.values())
    panels = {
        "Wender": ("fluorescein-Ahx-amide", set(wender)),
        "Sanders": ("FITC-amide", {f"Peptide-{n}" for n in range(1, 7)}),
        "BaggingCPP": ("FITC", {f"row-{n}" for n in range(1, 9)}),
        "Chu": ("FITC-β-alanine", {"D8", "J45", "R17", "R20", "R22"}),
    }
    methods = Counter()
    for study, (form, names) in panels.items():
        assert {name for source, name in records if source == study} == names
        for name in names:
            row = records[study, name]
            assert row["form"] == form
            assert row["scored_core"] == (wender[name] if study == "Wender" else name)
            assert row["mdm2_binding"] == "unresolved"
            expected = ["LightCPPgen", "PerseuCPP"]
            if study in ("BaggingCPP", "Chu"):
                expected.append("CPP2Vec")
            assert row["core_methods"].split("|") == expected
            methods.update(row["core_methods"].split("|"))
    assert methods == {"LightCPPgen": 22, "PerseuCPP": 22, "CPP2Vec": 13}
    assert (
        records["Sanders", "Peptide-5"]["cell_observation"] == "reported nonpenetrating"
    )
    for (study, _), row in records.items():
        if study not in panels:
            assert row["core_methods"] == row["scored_core"] == "none"


def test_sanders_register_and_archived_counts_describe_the_same_six_cases(records):
    panel = {key: row for (study, key), row in records.items() if study == "Sanders"}
    assert len(panel) == len({row["scored_core"] for row in panel.values()}) == 6
    assert {row["locator"] for row in panel.values()} == {"Table 10|Fig 1"}
    assert {row["cell_endpoint"] for row in panel.values()} == {"internalization"}
    assert {row["cell_context"] for row in panel.values()} == {"SOgE"}
    assert Counter(row["cell_observation"] for row in panel.values()) == {
        "observed": 5,
        "reported nonpenetrating": 1,
    }

    def table(path, prefix):
        lines = (GUIDE / path).read_text(encoding="utf-8").splitlines()
        return [
            [field.strip() for field in line.strip("|").split("|")]
            for line in lines
            if line.startswith("| " + prefix)
        ]

    # Match the public documentary records, without opening native results.
    register = "cpp_sanders_assay_panel_2026_11_26.md"
    reported = table(register, "Peptide-")
    assert len(reported) == len(panel) and {row[0] for row in reported} == panel.keys()
    for name, _, outcome, _ in reported:
        expected = {
            "Internalization": "observed",
            "Reported nonpenetrating": "reported nonpenetrating",
        }
        assert panel[name]["cell_observation"] == expected[outcome]

    pilot = "cpp_sanders_pilot_2026_11_26.md"
    methods = Counter(
        method for row in panel.values() for method in row["core_methods"].split("|")
    )
    assert methods == {"LightCPPgen": 6, "PerseuCPP": 6}
    for method, count in methods.items():
        (ledger,) = table(pilot, method + " |")
        assert int(ledger[2]) == count
    (total,) = table(pilot, "Total |")
    assert total[1:4] == ["3", str(sum(methods.values())), "2"]
    higher, lower = table(pilot, "Scores ")
    assert higher[1:] == ["Peptides 1, 2, 3 and 4"] * 2
    assert lower[1:] == ["Peptide-6"] * 2
    assert table(pilot, "Ties or missing scores")[0][1:] == ["0", "0"]


def test_paired_reference_is_the_tagged_form_and_excludes_the_affinity_ratio(records):
    reference = records["Chandramohan", "MP-081"]
    assert reference["form"] == "azide-stapled"
    assert reference["locator"] == "1b|2a|3a"
    assert reference["mdm2_binding"] == "KD"
    assert reference["cell_endpoint"] == "NanoClick"
    assert reference["cell_observation"] == "relative cytosolic exposure at 4 h"
    # Even the broader compartment question cannot transfer a dye to a parent.
    localization = {
        k for k, r in records.items() if r["cell_endpoint"] == "localization"
    }
    assert localization == {
        ("Wachter", "FITC-ATSP-7041"),
        ("Wachter", "FITC-ATSP-7342"),
    }
    assert all(records[k]["mdm2_binding"] == "unresolved" for k in localization)


def test_reproduce_all_three_coverage_rows_from_measurements(records):
    text = (GUIDE / "cpp_binder_coverage_2026_12_26.md").read_text(encoding="utf-8")
    binding = {k for k, r in records.items() if r["mdm2_binding"] != "unresolved"}
    assert binding == {
        ("Chang", "ATSP-7041"),
        ("Chang", "ATSP-7342"),
        ("Chandramohan", "MP-081"),
    }
    saos = {k for k, r in records.items() if r["cell_context"] == "SAOS-2"}
    assert saos == {("Wachter", "ATSP-7041"), ("Wachter", "ATSP-7342")}
    # The reporter is the only SAOS-2 measurement in the reviewed panels.
    reporter = {k for k, r in records.items() if r["cell_endpoint"] == "ReBiL"}
    assert saos <= reporter
    proxy = {k for k, r in records.items() if r["cell_endpoint"] == "NanoClick"}
    assert proxy == {("Chandramohan", "MP-081")}
    imaging = {k for k, r in records.items() if r["cell_endpoint"] == "localization"}
    for title, second in (
        ("Access of the intact unlabelled parent in SAOS-2", saos - reporter),
        ("Target-independent quantitative cytosolic exposure proxy", proxy),
        ("Proxy or compartment localization by microscopy", proxy | imaging),
    ):
        groups = (
            binding & second,
            binding - second,
            second - binding,
            records.keys() - (binding | second),
        )
        counts = " | ".join(str(len(group)) for group in groups)
        assert f"| {title} | {counts} |" in text
