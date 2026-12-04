"""Verify local DBAASP intake using invented captures and curation."""

import hashlib
import json

import pytest

from devtools import dbaasp_evidence_intake as intake
from peptidemt.evidence import RecordRef, SourceRef, open_snapshot


def dump(path, value):
    data = json.dumps(value, ensure_ascii=False).encode()
    path.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


@pytest.fixture
def inputs(tmp_path):
    raw = {
        "id": 1,
        "dbaaspId": "unmapped",
        "sequence": "ARND",
        "name": "",
        "majorName": "",
        "targetActivities": [{"concentration": "2 ± 1", "unit": None}],
        "native_extra": {"blank": "", "missing": None, "empty": []},
    }
    assay = {
        "id": 9,
        "peptideId": 2,
        "reference": "1",
        "concentration": "  ≥ 4.50 ",
        "unit": {"name": "µM"},
    }
    reviewed = {
        "id": 2,
        "dbaaspId": "reviewed",
        "sequence": "ARND",
        "name": "Invented specimen",
        "targetActivities": [assay],
        "hemoliticCytotoxicActivities": [
            {**assay, "concentration": " 3 ", "unit": None}
        ],
    }
    declaration = {
        "schema": intake.SCHEMA,
        "cards": [
            {"path": "raw.json", "id": 1, "sha256": dump(tmp_path / "raw.json", raw)},
            {
                "path": "reviewed.json",
                "id": 2,
                "sha256": dump(tmp_path / "reviewed.json", reviewed),
                "review": {
                    "sequence": "ARND",
                    "specimen": {"chemistry": {}, "unknown": ["c_terminus"]},
                    "observations": [
                        {
                            "collection": collection,
                            "row_id": 9,
                            "reference": "1",
                            "endpoint": endpoint,
                            "conditions": {
                                "primary_source": "Invented paper",
                                "table": "2",
                            },
                        }
                        for collection, endpoint in (
                            ("targetActivities", "MIC"),
                            ("hemoliticCytotoxicActivities", "hemolytic EC50"),
                        )
                    ],
                },
            },
        ],
    }
    return tmp_path, declaration, reviewed


def test_intake_preserves_raw_cards_and_reviewed_observations(inputs):
    directory, declaration, _ = inputs
    manifest, store = directory / "capture.json", directory / "store"
    pin = dump(manifest, declaration)
    result = intake.build(manifest, pin, store)
    assert result["publication"] == "created" and result["observations"] == 2
    with open_snapshot(result["path"], expected_id=result["snapshot"]) as snapshot:
        (source,) = snapshot.sources
        assert source["locators"] == ("unmapped", "reviewed")
        version = source["version"]
        raw = snapshot.get_record(RecordRef("dbaasp", version, "unmapped")).record
        assert raw.original["name"] == "" and raw.specimen is None
        assert raw.sequence is None and raw.original["notation"] == "ARND"
        assert raw.original["fields"]["native_extra"] == {
            "blank": "",
            "missing": None,
            "empty": (),
        }
        (original,) = raw.original["fields"]["targetActivities"]
        assert original["concentration"] == "2 ± 1" and original["unit"] is None
        query = snapshot.lookup("ARND", sources=[SourceRef("dbaasp", version)])
        (hit,) = query.hits
        assert hit.ref.locator == "reviewed"
        assert (
            query.coverage[0].scope == "selected_rows"
            and source["unindexed_records"] == 1
        )
        mic, hemo = query.observations
        assert mic.id != hemo.id and mic.subject == hemo.subject == hit.ref
        assert mic.endpoint == "MIC" and hemo.endpoint == "hemolytic EC50"
        assert mic.measurements[0] == {
            "quantity": "concentration",
            "raw": "  ≥ 4.50 ",
            "value": "4.50",
            "unit": "µM",
            "comparator": ">=",
        }
        assert hemo.measurements[0]["unit"] is None
        assert hemo.conditions["native_assay_row"]["reference"] == "1"

    (directory / "raw.json").rename(directory / "renamed.json")
    declaration["cards"][0]["path"] = "renamed.json"
    replay_pin = dump(manifest, declaration)
    replay = intake.build(manifest, replay_pin, store)
    assert replay_pin != pin and replay["snapshot"] == result["snapshot"]
    assert replay["publication"] == "reused"


@pytest.mark.parametrize(
    ("change", "diagnostic"),
    [
        ("digest", "capture digest mismatch"),
        ("request_id", "differs from the captured request"),
        ("duplicate", "Duplicate DBAASP identity"),
        ("sequence", "must equal the original canonical sequence"),
        ("reference", "reference differs from the native assay row"),
        ("owner", "belongs to a different peptide"),
        ("missing_row", "must occur exactly once"),
        ("compound", "must be a scalar or one-sided bound"),
    ],
)
def test_failed_intake_leaves_the_previous_snapshot(inputs, change, diagnostic):
    directory, declaration, reviewed = inputs
    manifest, store = directory / "capture.json", directory / "store"
    pin = dump(manifest, declaration)
    baseline = intake.build(manifest, pin, store)
    (artifact,) = store.iterdir()
    original = artifact.read_bytes()
    entry = declaration["cards"][1]
    assertion = entry["review"]["observations"][0]
    if change == "digest":
        entry["sha256"] = "0" * 64
    elif change == "request_id":
        entry["id"] = 3
    elif change == "duplicate":
        declaration["cards"].append(entry)
    elif change == "sequence":
        entry["review"]["sequence"] = "ACDE"
    elif change == "reference":
        assertion["reference"] = "2"
    elif change == "missing_row":
        assertion["row_id"] = 10
    else:
        native = reviewed["targetActivities"][0]
        if change == "owner":
            native["peptideId"] = 1
        else:
            native["concentration"] = "4 ± 1"
        entry["sha256"] = dump(directory / "reviewed.json", reviewed)

    with pytest.raises(ValueError, match=diagnostic):
        intake.build(manifest, dump(manifest, declaration), store)
    assert list(store.iterdir()) == [artifact] and artifact.read_bytes() == original
    with open_snapshot(artifact, expected_id=baseline["snapshot"]) as snapshot:
        assert len(snapshot.lookup("ARND").observations) == 2


def test_refuses_manifest_bytes_that_differ_from_the_supplied_pin(inputs):
    directory, declaration, _ = inputs
    manifest = directory / "capture.json"
    dump(manifest, declaration)
    store = directory / "store"
    with pytest.raises(ValueError, match="manifest digest mismatch"):
        intake.build(manifest, "0" * 64, store)
    assert not store.exists()
