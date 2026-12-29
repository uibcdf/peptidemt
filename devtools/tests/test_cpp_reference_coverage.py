"""Opt-in checks for the archived CPP and MDM2 records. No model execution."""

import csv
import json
import os
from collections import Counter
from hashlib import sha256
from pathlib import Path

import pytest

from peptidemt import AssessmentSet
from peptidemt.evidence import SourceRef, open_snapshot

EVIDENCE = Path(__file__).resolve().parents[2] / "devguide/evidence"
CHECKPOINT = "893e8e76e068da98a0b6db7867782b6c25215b324908486620b24ad631032a00"
C1 = "0d52b00eeaabd7b0cd16f69d40c935b34b81e0146cc5a3e44955274bea382ec2"
T1A = "b9af350ef8a39febcb807c18c7d56d8a11391c2c6284ab689ac9d3293007cea6"
SNAPSHOT = "dd2d91888b2f976c5a6dc4d8e92d3cc6a7cd42f011fa5decfdb8e17ed067c36e"
SQLITE = "13fb18dd83b69c6f8e73c6a99fe8f7c9b3e8e0515e6f6652e4e82bddae660ab4"
READBACK = "b2194716a2e9dcdf761f7a9037bb9e8485af8fdffdac659fcd99dbcf93bf3a08"


def _checked(path, pin):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != pin:
        pytest.fail(f"Unexpected digest for {path.name}")
    return raw


@pytest.fixture(scope="module")
def root():
    folder = os.environ.get("PEPTIDEMT_CPP_REVIEW_DATA")
    if not folder:
        pytest.skip("Set PEPTIDEMT_CPP_REVIEW_DATA to the shared PeptideMT data root")
    return Path(folder)


@pytest.fixture(scope="module")
def receipts(root):
    checkpoint = json.loads(
        _checked(root / "RESTART_CHECKPOINT_2026_11_28.json", CHECKPOINT)
    )
    return checkpoint["source_and_execution_receipts"]


def _receipt(root, pins, prefix):
    (name,) = [k for k in pins if k.startswith("local_data/" + prefix + "-2026-")]
    path = root / Path(name).relative_to("local_data")
    return path.parent, json.loads(_checked(path, pins[name]))


@pytest.fixture(scope="module")
def panels(root, receipts):
    # C1's LightCPPgen batch contains only the new query. The C1 receipt
    # includes both reused observations and the three declared queries.
    c1 = json.loads(_checked(EVIDENCE / "cpp_C1_qualification_2026_11_15.json", C1))
    assert c1["executed"]["saved_LightCPP_rows_reused"] == 2
    views = {"Wender": {q["id"]: q["sequence"] for q in c1["queries"]}}
    method_counts = Counter({"light": 3, "perseu": 3})
    for study, prefix in (
        ("Sanders", "cpp-sanders-pilot"),
        ("BaggingCPP", "cpp-baggingcpp-pilot"),
        ("Chu", "cpp-chu-u2os-pilot"),
        ("BaggingCPP", "cpp2vec-baggingcpp-dispatch"),
    ):
        base, case = _receipt(root, receipts, prefix)
        pins = case.get("private_evidence_sha256") or case["evidence_sha256"]
        report = (
            "REPLAY_PRIVATE.json"
            if "REPLAY_PRIVATE.json" in pins
            else "COMPARISON_PRIVATE.json"
        )
        saved = json.loads(_checked(base / report, pins[report]))
        methods = saved.get("scores") or saved.get("results") or saved["providers"]
        if prefix == "cpp2vec-baggingcpp-dispatch":
            # LightCPPgen and PerseuCPP are the original base-case references.
            methods = {"cpp2vec": methods["cpp2vec"]}
        for method, details in methods.items():
            pin = details.get("saved_sha256") or details["source_result_sha256"]
            (file,) = [k for k, h in pins.items() if h == pin]
            result = AssessmentSet.from_json(_checked(base / file, pin))
            inputs = {item.token: item.proposal.sequence for item in result.inputs}
            rows = (
                details.get("observations")
                or details.get("rows")
                or details["row_results"]
            )
            tokens = {k: v.get("token") or v["occurrence"] for k, v in rows.items()}
            assert len(tokens) == len(inputs) and set(tokens.values()) == inputs.keys()
            by_id = {name: inputs[token] for name, token in tokens.items()}
            if study in views and by_id != views[study]:
                pytest.fail(f"Inconsistent saved query identities in {study}")
            views[study] = by_id
            method_counts[method] += len(by_id)
    assert method_counts == {"light": 22, "perseu": 22, "cpp2vec": 13}
    assert {k: len(v) for k, v in views.items()} == {
        "Wender": 3,
        "Sanders": 6,
        "BaggingCPP": 8,
        "Chu": 5,
    }
    assert len({s for group in views.values() for s in group.values()}) == 22
    return views


def test_review_keys_match_saved_occurrences(panels):
    with (EVIDENCE / "cpp_binder_coverage_2026_12_26.csv").open(
        encoding="utf-8", newline=""
    ) as f:
        keys = {
            (r["study"], r["scored_core"])
            for r in csv.DictReader(f)
            if r["scored_core"] != "none"
        }
    expected = set()
    for study, group in panels.items():
        for name in group:
            if study == "Sanders":
                name = name.capitalize()
            elif study == "BaggingCPP":
                name = "row-" + name
            expected.add((study, name))
    assert keys == expected


@pytest.fixture(scope="module")
def mdm2(root):
    path = root / "mdm2-t1a-reference-receiving-2026-11-29/reference.json"
    source = json.loads(_checked(path, T1A))
    rows = [r for r in source["occurrences"] if r["target"] == "MDM2"]
    originals = [r for r in rows if r["alias_of"] is None]
    assert len(rows) == 36
    assert Counter(r["status"] for r in originals) == {
        "quantified": 33,
        "not_quantified_weak_binding": 2,
    }
    keys = {r["literal_sequence_display"] for r in originals}
    assert len(keys) == 35
    assert all(r["literal_sequence_display"] in keys for r in rows)
    return keys


def test_target_index_coverage_with_positive_control(root, panels, mdm2):
    base = root / "peptide-evidence-dbaasp-combined-2026-12-01"
    receipt = json.loads(_checked(base / "readback.json", READBACK))
    assert receipt["snapshot_id"] == SNAPSHOT and receipt["snapshot_sha256"] == SQLITE
    path = base / "snapshots" / f"{SNAPSHOT}.sqlite3"
    _checked(path, SQLITE)
    selected = (SourceRef("cppsite3"), SourceRef("wender2000"))
    with open_snapshot(path, expected_id=SNAPSHOT) as db:

        def counts(key):
            result = db.lookup(key, sources=selected)
            assert [(c.source.source_id, c.state) for c in result.coverage] == [
                (s.source_id, "searched") for s in selected
            ]
            return tuple(c.hit_count for c in result.coverage) + (
                len(result.observations),
                len(result.observation_references),
            )

        assert [
            (s["indexed_records"], s["unindexed_records"]) for s in db.sources[:2]
        ] == [(4857, 1931), (1, 0)]
        assert counts(panels["Wender"]["C1-Penetratin"]) == (160, 1, 1, 0)
        assert Counter(counts(key) for key in mdm2) == {(0, 0, 0, 0): 35}
        assert all(mdm2.isdisjoint(p.values()) for p in panels.values())


def _first_column(name, raw):
    # Only the eleven pinned texts below. Keep every row for the count,
    # including the first in the headerless MLCPP20 negative CSV. Ignore labels.
    lines = raw.decode("utf-8-sig").splitlines()
    if name.endswith(".fasta"):
        assert len(lines) % 2 == 0 and all(s.startswith(">") for s in lines[::2])
        return lines[1::2]
    rows = csv.reader(lines)
    if name.startswith("Perseu_") and name != "Perseu_MLCPP20_VAL_NEG.csv":
        assert next(rows)[0] in ("seq", "sequence")
    return [r[0] for r in rows]


@pytest.fixture(scope="module")
def reference_pins(root, receipts):
    _, external = _receipt(root, receipts, "cpp-external-validation")
    _, panel = _receipt(root, external["prior_receipts_sha256"], "cpp-assay-panel")
    return panel["raw_source_files_sha256"]


@pytest.fixture(scope="module")
def reference_files(root, reference_pins):
    pins = reference_pins

    def strings(name, n):
        (key,) = [k for k in pins if Path(k).name == name]
        values = _first_column(name, _checked(root / key, pins[key]))
        assert len(values) == n and all(
            s.isascii() and s.isalpha() and s.isupper() for s in values
        )
        return set(values)

    train = (
        strings("LightCPP_MLCPP2_Training.fasta", 1146),
        strings("Perseu_train.csv", 1934),
        strings("KELM-CPPpred_training.txt", 826),
    )
    evaluation = (
        strings("LightCPP_MLCPP2_Independent.fasta", 2341),
        strings("Perseu_CPP924_VAL_NEG.csv", 98)
        | strings("Perseu_CPP924_VAL_POS.csv", 85)
        | strings("Perseu_MLCPP20_VAL_NEG.csv", 2184)
        | strings("Perseu_MLCPP20_VAL_POS.csv", 157),
        strings("KELM-CPPpred_independent.txt", 192)
        | strings("MLCPP_independent.txt", 622),
    )
    return train, evaluation, strings("17884470-CPP2Vec-GenSet.txt", 5197)


def test_distinct_strings_in_published_reference_files(reference_files, panels, mdm2):
    train, evaluation, v2 = reference_files
    assert [len(s) for s in train] == [1146, 1934, 823]
    assert [len(s) for s in evaluation] == [2341, 2523, 814]
    assert len(set.intersection(*train)) == 289
    assert len(set.intersection(*evaluation)) == 301
    assert [[len(group & t) for t in train] for group in evaluation] == [
        [4, 77, 4],
        [116, 91, 76],
        [120, 220, 37],
    ]
    training, validation = set.union(*train), set.union(*evaluation)
    assert (len(training), len(validation), len(training & validation)) == (
        2667,
        3024,
        425,
    )
    within = set.union(*(t & e for t, e in zip(train, evaluation, strict=True)))
    assert len(within) == 127
    assert len((training & validation) - within) == 298
    queries = {s for p in panels.values() for s in p.values()}
    assert (training | validation).isdisjoint(queries | mdm2)
    # GenSet v2 is outside the May CPP2Vec reference files.
    assert v2.isdisjoint(mdm2)
    assert {
        (study, key) for study, p in panels.items() for key, s in p.items() if s in v2
    } == {
        *(("Wender", k) for k in panels["Wender"]),
        ("Sanders", "peptide-3"),
        ("Sanders", "peptide-4"),
    }


@pytest.fixture(scope="module")
def assay_sources(root, reference_pins):
    # These receipt digests were traced through the November checkpoint.
    # A receipt provides the expected digest for its own local transcription.
    def read(folder, pin, field, name):
        directory = root / folder
        receipt = json.loads(_checked(directory / "RECEIPT.json", pin))
        return json.loads(_checked(directory / name, receipt[field][name]))

    ramaker = read(
        "cpp-ramaker-source-2026-11-26-HkrGri64",
        "fb8dc2738c77d6a0683fa3f8e5d38efb7839a6a0ebfff0a946642f290f829aa0",
        "private_file_sha256",
        "RAMAKER_TSI_AUDIT_PRIVATE.json",
    )
    matched = read(
        "cpp-matched-uptake-review-2026-11-27-EQG6q3Q2",
        "ff5192e7a500d6ea4d250276c08428e7279883bac96a1da45ead3b3c17db13fe",
        "private_working_files_sha256",
        "MATCHED_UPTAKE_AUDIT_PRIVATE.json",
    )
    bagging = read(
        "cpp-recent-assay-review-2026-11-26-yHgTFGOE",
        "e1dce386d9186e5f06138a116ca311e32b2a483275b0ecbeb58785b28c6c5f10",
        "private_evidence_sha256",
        "BAGGINGCPP_T4_AUDIT_PRIVATE.json",
    )
    gronewold = read(
        "cpp-second-panel-followup-2026-11-26-dDETFLyb",
        "9b1cd399624dee76a07ca738faccccfb439a2865eb14803210c284ec948e0bda",
        "private_evidence_sha256",
        "GRONEWOLD_SOURCE_AUDIT_PRIVATE.json",
    )
    milech = read(
        "cpp-external-validation-2026-11-27-H8ACvq6P",
        "e46cce8b53d54b6bf76d93a3e2ba45fe04f2f06f0fb0155b48a39f09cd7943e7",
        "local_evidence_sha256",
        "MILECH_EXTENDED_AUDIT_PRIVATE.json",
    )
    for hashes in (
        ramaker["source_hashes"],
        matched["reference_sha256"],
        bagging["source_hashes"],
        gronewold["source_hashes"],
        milech["source_corpus_hashes"],
    ):
        assert Counter(hashes.values()) == Counter(reference_pins.values())
    return ramaker, matched, bagging, gronewold, milech


@pytest.fixture(scope="module")
def assay_records(assay_sources, panels):
    ramaker, matched, bagging, gronewold, milech = assay_sources
    chu = matched["chu_table_S1_type_1_rows"]
    # Preserve the noncanonical J37 display outside the literal comparison.
    by_id = {r["code"]: r for r in chu}
    assert len(chu) == len(by_id) == 23 and "J37" in by_id
    assert by_id["A38"]["core"] == by_id["A50"]["core"]
    assert by_id["J11"]["core"] == by_id["J23"]["core"]
    assert by_id["J11"]["linker"] != by_id["J23"]["linker"]
    assert all(by_id[k]["core"] == s for k, s in panels["Chu"].items())
    by_row = {r["row"]: r["core"] for r in bagging["rows"]}
    assert set(by_row) == {str(i) for i in range(1, 13)}
    assert all(by_row[k] == s for k, s in panels["BaggingCPP"].items())
    return {
        "Ramaker": [r["canonical_core"] for r in ramaker["rows"]],
        "Chu": [r["core"] for r in chu if r["code"] != "J37"],
        "BaggingCPP": [r["core"] for r in bagging["rows"]],
        "Gronewold": [r["canonical_sequence_view"] for r in gronewold["rows"]],
        "Guo": list(matched["cdn1_figure_3_core_views"].values()),
        "Milech": [
            r["literal_N_terminal_sequence_column"]
            for r in milech["case_rows"].values()
        ],
    }


def test_assay_rows_and_reference_membership(assay_records, reference_files, mdm2):
    train, evaluation, v2 = reference_files
    training, testing = set.union(*train), set.union(*evaluation)

    def counts(keys):
        return (
            len(keys),
            len(keys & training),
            len((keys & testing) - training),
            len(keys - training - testing),
            len(keys & v2),
        )

    by_study = {study: set(rows) for study, rows in assay_records.items()}
    assert sum(map(len, assay_records.values())) == 527
    assert {study: counts(keys) for study, keys in by_study.items()} == {
        "Ramaker": (474, 395, 13, 66, 404),
        "Chu": (20, 2, 0, 18, 3),
        "BaggingCPP": (12, 2, 0, 10, 1),
        "Gronewold": (5, 1, 0, 4, 5),
        "Guo": (2, 0, 0, 2, 2),
        "Milech": (12, 2, 0, 10, 4),
    }
    distinct = set.union(*by_study.values())
    assert counts(distinct) == (521, 400, 13, 108, 415)
    assert len((distinct - training - testing) & v2) == 58
    assert mdm2.isdisjoint(distinct)


def test_archived_near_matches_are_distinct_from_no_exact_match(
    assay_sources, assay_records, reference_files
):
    ramaker, matched, bagging, gronewold, milech = assay_sources
    train, evaluation, v2 = reference_files
    published = set.union(*train, *evaluation)
    distances = {}

    def note(key, matches, field="source_sequence"):
        # Extended matches have different criteria and can lack a distance.
        hits = {
            (item[field], item["distance"])
            for kind, entries in matches.items()
            if kind not in ("extended", "extended_only")
            for item in entries
            if item[field] in published
        }
        assert all(n in (0, 1, 2) for _, n in hits)
        assert ((key, 0) in hits) == (key in published)
        if distances.setdefault(key, hits) != hits:
            pytest.fail("Archived source matches differ between studies")

    for source, field in (
        (ramaker, "canonical_core"),
        (bagging, "core"),
        (gronewold, "canonical_sequence_view"),
    ):
        for row in source["rows"]:
            note(row[field], row["source_matches"])
    for row in milech["case_rows"].values():
        note(row["literal_N_terminal_sequence_column"], row["source_matches"])
    for key in assay_records["Chu"] + assay_records["Guo"]:
        note(
            key,
            matched["source_comparison_by_core"][key]["matches"],
            "reference_sequence",
        )

    assert len(distances) == 521
    unmatched = distances.keys() - published
    assert Counter(
        min((n for _, n in distances[k]), default=None) for k in unmatched
    ) == {1: 46, 2: 14, None: 48}
    assert sum(bool(distances[k]) for k in unmatched & v2) == 43


def test_original_panels_are_not_independent_repeats(assay_records, panels):
    elsewhere = {
        (study, key, other)
        for study, mapping in panels.items()
        for key, query in mapping.items()
        for other, rows in assay_records.items()
        if other != study and query in rows
    }
    assert elsewhere == {
        *(("Wender", key, "Ramaker") for key in panels["Wender"]),
        ("Wender", "C1-Penetratin", "Chu"),
    }


def test_historical_compilation_stays_outside_primary_counts(
    root, receipts, assay_records, mdm2
):
    base, receipt = _receipt(root, receipts, "cpp-primary-negative-lineage")
    name = "NEGATIVE_LINEAGE_PRIVATE.json"
    audit = json.loads(_checked(base / name, receipt["receipt_files_sha256"][name]))
    cited = {r["literal_sequence"] for r in audit["canonical_rows"].values()}
    primary = {s for rows in assay_records.values() for s in rows}
    assert len(cited) == 9 and len(primary & cited) == 2
    assert cited.isdisjoint(mdm2)
