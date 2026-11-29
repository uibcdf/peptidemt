"""Check exact lookup and snapshot receiving with invented records only."""

import hashlib
import importlib.util
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "devtools/peptide_evidence_pilot.py"
SPEC = importlib.util.spec_from_file_location("peptide_evidence_pilot", SCRIPT)
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)


def write_json(path, content):
    data = json.dumps(content, ensure_ascii=False, indent=2).encode()
    path.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


def identity(source, locator):
    return {"source": source, "version": "1", "locator": locator}


def record(source, locator, sequence, observation=None):
    links = []
    if observation:
        links.append(
            {"id": observation, "basis": "Reviewed invented source occurrence"}
        )
    return {
        **identity(source, locator),
        "sequence": sequence,
        "match_basis": "literal",
        "original": {"name": f"invented {locator}", "notation": sequence, "fields": {}},
        "specimen": {
            "chemistry": {"c_terminus": "amide"},
            "unknown": ["stereochemistry"],
        },
        "annotations": [],
        "observations": links,
    }


def source(name, locators, availability="indexed"):
    return {
        "source": name,
        "version": "1",
        "sha256": hashlib.sha256(name.encode()).hexdigest(),
        "citation": f"Invented study {name}",
        "attribution": "Synthetic fixture",
        "reuse": "Test fixture",
        "curation": "fixture version 1",
        "locators": locators,
        "availability": availability,
        "detail": "Synthetic coverage control",
    }


def observation(name, subject, endpoint, measurements, outcome=None):
    return {
        "id": name,
        "subject": subject,
        "endpoint": endpoint,
        "conditions": {"assay": "invented assay", "run": subject["locator"]},
        "outcome": outcome,
        "measurements": measurements,
    }


def measurement(quantity, value, unit, comparator="="):
    raw = value if comparator == "=" else comparator + value
    return {
        "quantity": quantity,
        "value": value,
        "comparator": comparator,
        "unit": unit,
        "raw": raw,
    }


@pytest.fixture
def prepared(tmp_path):
    primary = record("uptake", "fit-row", "MNPQ", "kinetics")
    primary["original"]["notation"] = "label-MNPQ-NH2"
    primary["specimen"]["chemistry"]["n_terminus"] = "invented label"
    primary.update(
        match_basis="reviewed_core",
        core_evidence="Invented table identifies the labelled core",
    )
    primary["annotations"] = [
        {
            "label": "reported penetration",
            "function": "cpp",
            "context": {"scope": "synthetic"},
        },
        {
            "label": "reported inhibition",
            "function": "amp",
            "context": {"scope": "synthetic"},
        },
    ]
    derivative = record("catalogue", "copy", "MNPQ")
    derivative["observations"] = [
        {"id": "kinetics", "basis": "Synthetic verified reference to the same fit"}
    ]
    conflict = record("catalogue", "conflict", "MNPQ")
    conflict["original"]["fields"]["annotation"] = "unresolved source claim"
    conflict.update(specimen=None, conflict="Invented name and sequence disagree")
    records = [
        conflict,
        primary,
        record("activity", "well-b", "AQVT", "upper"),
        derivative,
        record("activity", "well-a", "AQVT", "point"),
        record("activity", "well-c", "LQHG", "negative"),
    ]
    observations = [
        observation(
            "kinetics",
            identity("uptake", "fit-row"),
            "uptake fit",
            [measurement("Km", "4.70", "µM"), measurement("Vmax", "0.80", None)],
        ),
        observation(
            "point",
            identity("activity", "well-a"),
            "MIC",
            [measurement("MIC", "8", "µg/mL")],
        ),
        observation(
            "upper",
            identity("activity", "well-b"),
            "MIC",
            [measurement("MIC", "512", "µg/mL", ">")],
        ),
        observation(
            "negative",
            identity("activity", "well-c"),
            "growth inhibition",
            [],
            "negative under the stated criterion",
        ),
    ]
    observations[-1]["conditions"]["criterion"] = "invented endpoint threshold"
    manifest = {
        "schema": tool.MANIFEST_SCHEMA,
        "sources": [
            source("uptake", ["fit-row"]),
            source("catalogue", ["copy", "conflict"]),
            source("activity", ["well-a", "well-b", "well-c"]),
            source("bibliography", [], "reference_only"),
            source("offline", [], "unavailable"),
        ],
    }
    payload = {"records": records, "observations": observations}
    manifest_path, payload_path = tmp_path / "manifest.json", tmp_path / "payload.json"
    store = tmp_path / "store"
    return manifest, payload, manifest_path, payload_path, store


def receive(prepared):
    manifest, payload, manifest_path, payload_path, store = prepared
    manifest["payload_sha256"] = write_json(payload_path, payload)
    reviewed = write_json(manifest_path, manifest)
    return tool.import_snapshot(manifest_path, payload_path, reviewed, store)


def test_core_match_conflict_annotations_and_shared_observation(prepared):
    *_, store = prepared
    imported = receive(prepared)
    result = tool.lookup(store, imported["snapshot"], "MNPQ")
    assert [hit["locator"] for hit in result["hits"]] == ["fit-row", "copy", "conflict"]
    primary, _, conflict = result["hits"]
    assert primary["original"]["notation"] == "label-MNPQ-NH2"
    assert primary["match_basis"] == "reviewed_core"
    assert [item["function"] for item in primary["annotations"]] == ["cpp", "amp"]
    assert conflict["specimen"] is None and conflict["annotations"] == []
    assert conflict["original"]["fields"]["annotation"] == "unresolved source claim"
    assert conflict["conflict"] == "Invented name and sequence disagree"
    (shared,) = result["observations"]
    assert shared["reported_specimen"] == primary["specimen"]
    assert [item["locator"] for item in shared["matched_records"]] == [
        "fit-row",
        "copy",
    ]
    assert shared["measurements"][1]["unit"] is None
    assert shared["measurements"][1]["value"] == "0.80"


def test_distinct_measurements_censoring_and_measured_negative(prepared):
    imported = receive(prepared)
    snapshot, store = imported["snapshot"], prepared[-1]
    result = tool.lookup(store, snapshot, "AQVT")
    assert [row["locator"] for row in result["hits"]] == ["well-a", "well-b"]
    assert [item["conditions"]["run"] for item in result["observations"]] == [
        "well-a",
        "well-b",
    ]
    point, bound = [item["measurements"][0] for item in result["observations"]]
    assert point["value"] == "8"
    assert (bound["raw"], bound["value"], bound["comparator"], bound["unit"]) == (
        ">512",
        "512",
        ">",
        "µg/mL",
    )
    result = tool.lookup(store, snapshot, "LQHG")
    (negative,) = result["observations"]
    assert negative["outcome"] == "negative under the stated criterion"
    empty = tool.lookup(store, snapshot, "ACDE")
    assert empty["hits"] == empty["observations"] == []
    assert [s["availability"] for s in empty["coverage"]] == [
        "indexed",
        "indexed",
        "indexed",
        "reference_only",
        "unavailable",
    ]


@pytest.mark.parametrize("sequence", ["", "mnpq", " MNPQ", "MNXQ", "MNPQ-NH2"])
def test_invalid_query_has_no_empty_search_result(prepared, sequence):
    imported = receive(prepared)
    with pytest.raises(tool.PilotError, match="canonical residue sequence"):
        tool.lookup(prepared[-1], imported["snapshot"], sequence)


def test_repeat_concurrent_receive_and_new_version(prepared):
    manifest, payload, manifest_path, payload_path, store = prepared
    manifest["payload_sha256"] = write_json(payload_path, payload)
    reviewed = write_json(manifest_path, manifest)
    with ThreadPoolExecutor(max_workers=2) as executor:
        imports = list(
            executor.map(
                lambda _: tool.import_snapshot(
                    manifest_path, payload_path, reviewed, store
                ),
                range(2),
            )
        )
    initial, repeated = imports
    assert initial == repeated
    original = tool.lookup(store, initial["snapshot"], "MNPQ")
    manifest["sources"][1]["version"] = "2"
    manifest["sources"][1]["sha256"] = hashlib.sha256(
        b"invented catalogue 2"
    ).hexdigest()
    for row in payload["records"]:
        if row["source"] == "catalogue":
            row["version"] = "2"
    newer = receive(prepared)
    assert newer["snapshot"] != initial["snapshot"]
    assert tool.lookup(store, initial["snapshot"], "MNPQ") == original
    assert tool.lookup(store, newer["snapshot"], "MNPQ")["hits"][1]["version"] == "2"
    assert len(list(store.iterdir())) == 2


def test_shared_observation_retains_its_specimen_when_only_derivative_matches(prepared):
    source_record = prepared[1]["records"][1]
    source_record.update(sequence=None, match_basis=None)
    imported = receive(prepared)
    result = tool.lookup(prepared[-1], imported["snapshot"], "MNPQ")
    assert [record["locator"] for record in result["hits"]] == ["copy", "conflict"]
    (observation,) = result["observations"]
    assert observation["subject"] == identity("uptake", "fit-row")
    assert observation["reported_specimen"] == source_record["specimen"]
    assert [item["locator"] for item in observation["matched_records"]] == ["copy"]


@pytest.mark.parametrize(
    ("mutate", "message"),
    [
        (lambda p: p["records"].pop(), "selected locators"),
        (lambda p: p["records"].append(p["records"][0]), "Duplicate identity"),
        (lambda p: p["records"][0].update(version="unreviewed"), "selected locators"),
        (lambda p: p["observations"].pop(), "Broken observation reference"),
        (
            lambda p: p["records"][0].update(specimen={"chemistry": {}, "unknown": []}),
            "Conflicted source record",
        ),
        (
            lambda p: p["records"][1].pop("core_evidence"),
            "Missing reviewed core relation",
        ),
    ],
)
def test_failed_import_preserves_previous_snapshot(prepared, mutate, message):
    existing = receive(prepared)
    path = Path(existing["path"])
    before = path.read_bytes()
    mutate(prepared[1])
    with pytest.raises(tool.PilotError, match=message):
        receive(prepared)
    assert list(prepared[-1].iterdir()) == [path]
    assert path.read_bytes() == before


def test_manifest_and_payload_pins_and_corrupt_snapshot(prepared):
    existing = receive(prepared)
    _, _, manifest_path, payload_path, store = prepared
    reviewed = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
    with pytest.raises(tool.PilotError, match="Reviewed manifest digest"):
        tool.import_snapshot(manifest_path, payload_path, "0" * 64, store)
    payload_path.write_bytes(payload_path.read_bytes() + b" ")
    with pytest.raises(tool.PilotError, match="Prepared payload digest"):
        tool.import_snapshot(manifest_path, payload_path, reviewed, store)
    path = Path(existing["path"])
    path.write_bytes(path.read_bytes() + b" ")
    with pytest.raises(tool.PilotError, match="Snapshot digest"):
        tool.lookup(store, existing["snapshot"], "MNPQ")


def test_cli_import_and_fresh_lookup_without_original_files(prepared):
    manifest, payload, manifest_path, payload_path, store = prepared
    manifest["payload_sha256"] = write_json(payload_path, payload)
    pin = write_json(manifest_path, manifest)
    command = [sys.executable, "-I", "-B", str(SCRIPT)]
    imported = subprocess.run(
        [
            *command,
            "import",
            "--manifest",
            str(manifest_path),
            "--manifest-sha256",
            pin,
            "--payload",
            str(payload_path),
            "--store",
            str(store),
        ],
        check=True,
        timeout=10,
        capture_output=True,
        text=True,
    )
    snapshot = json.loads(imported.stdout)["snapshot"]
    manifest_path.unlink()
    payload_path.unlink()
    searched = subprocess.run(
        [*command, "lookup", "--store", str(store), "--snapshot", snapshot, "MNPQ"],
        check=True,
        timeout=10,
        capture_output=True,
        text=True,
    )
    assert json.loads(searched.stdout) == tool.lookup(store, snapshot, "MNPQ")


@pytest.fixture
def reviewed_inputs(prepared, monkeypatch, tmp_path):
    manifest, payload, _, _, store = prepared
    candidate = tmp_path / "candidate.json"
    pin = write_json(candidate, {"sources": manifest["sources"], "payload": payload})
    paths = {role: tmp_path / f"{role}.txt" for role in tool._REVIEWED_SOURCE_SHA256}
    for role, path in paths.items():
        path.write_text(f"Invented {role} fixture", encoding="utf-8")
    expected = {
        role: hashlib.sha256(path.read_bytes()).hexdigest()
        for role, path in paths.items()
    }
    monkeypatch.setattr(tool, "_REVIEWED_CANDIDATE_SHA256", pin)
    monkeypatch.setattr(tool, "_REVIEWED_SOURCE_SHA256", expected)
    return candidate, paths, store


def test_reviewed_receiving_and_replay_are_separate_from_synthetic(reviewed_inputs):
    candidate, paths, store = reviewed_inputs
    pin = hashlib.sha256(candidate.read_bytes()).hexdigest()
    with pytest.raises(tool.PilotError, match="synthetic pilot manifest"):
        tool.import_snapshot(candidate, candidate, pin, store)
    result = tool.import_reviewed_snapshot(candidate, paths, store)
    assert tool.import_reviewed_snapshot(candidate, paths, store) == result
    data = json.loads(Path(result["path"]).read_bytes())
    assert data["schema"] == tool.REVIEWED_SNAPSHOT_SCHEMA
    assert data["candidate"].encode() == candidate.read_bytes()
    assert data["source_sha256"] == tool._REVIEWED_SOURCE_SHA256
    candidate.unlink()
    for path in paths.values():
        path.unlink()
    lookup = tool.lookup(store, result["snapshot"], "MNPQ")
    assert [row["locator"] for row in lookup["hits"]] == ["fit-row", "copy", "conflict"]
    assert len(lookup["observations"]) == 1


@pytest.mark.parametrize("role", ["candidate", "hydramp_review", "cppsite3_csv"])
def test_reviewed_receiving_rejects_mutation_before_publication(reviewed_inputs, role):
    candidate, paths, store = reviewed_inputs
    path = candidate if role == "candidate" else paths[role]
    path.write_bytes(path.read_bytes() + b" ")
    diagnostic = (
        "Reviewed five-record candidate digest mismatch"
        if role == "candidate"
        else f"Source digest mismatch: {role}"
    )
    with pytest.raises(tool.PilotError, match=diagnostic):
        tool.import_reviewed_snapshot(candidate, paths, store)
    assert not store.exists()


def test_reviewed_replay_requires_original_source_pins(reviewed_inputs):
    candidate, paths, store = reviewed_inputs
    result = tool.import_reviewed_snapshot(candidate, paths, store)
    data = json.loads(Path(result["path"]).read_bytes())
    data["source_sha256"].pop("wender_capture")
    corrupted = store / "changed.json"
    digest = write_json(corrupted, data)
    corrupted.rename(store / f"{digest}.json")
    with pytest.raises(tool.PilotError, match="Reviewed source pins differ"):
        tool.lookup(store, digest, "MNPQ")
