"""Exercise the finite snapshot refresh with two invented catalogue versions."""

import shutil
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy

import pytest
from test_evidence import _save
from test_peptide_evidence_pilot import (
    identity,
    measurement,
    observation,
    record,
    source,
)

from devtools import peptide_evidence_multisource as producer
from devtools import peptide_evidence_refresh as tool
from peptidemt.evidence import RecordRef, open_snapshot


def invented_snapshot(path, version, *, broken_link=False):
    catalogue = {
        "1": {"C01": "MNPQ", "C02": "aQVT", "C03": "MNPQ", "C04": "LQHG"},
        "2": {"C05": "MNPQ", "C03": "LQHG", "C02": "AQVT", "C01": "MNPQ"},
    }[version]
    rows = []
    for locator, notation in catalogue.items():
        item = record("catalogue", locator, notation)
        item.update(version=version, specimen=None)
        if notation == "aQVT":
            item.update(sequence=None, match_basis=None)
        if locator == "C01":
            item["observations"] = [
                {
                    "id": "missing" if broken_link else "E1",
                    "basis": "Reviewed link to the same invented assay",
                }
            ]
        if locator == "C03" and version == "1":
            item["annotations"] = [
                {"label": "Invented annotation", "context": {"version": "1"}}
            ]
        rows.append(item)
    catalogue_manifest = {
        **source("catalogue", list(catalogue)),
        "version": version,
        "sha256": producer._digest(catalogue),
        "scope": "full_source",
        "retained_records": 4,
        "indexed_records": 3 if version == "1" else 4,
        "unindexed_records": 1 if version == "1" else 0,
        "curation": f"invented review {version}",
    }
    primary = record("study", "P01", "MNPQ", "E1")
    rows.append(primary)
    study_manifest = {
        **source("study", ["P01"]),
        "scope": "selected_rows",
        "retained_records": 1,
        "indexed_records": 1,
        "unindexed_records": 0,
    }
    manifest = {
        "format": producer.FORMAT,
        "inputs": {
            item["source"]: item["sha256"]
            for item in (catalogue_manifest, study_manifest)
        },
        "sources": [catalogue_manifest, study_manifest],
    }
    assay = observation(
        "E1",
        identity("study", "P01"),
        "response",
        [measurement("rate", "12", "nM", ">")],
    )
    stored = [
        (rank, item["source"], item["locator"], item["sequence"], producer._json(item))
        for rank, item in enumerate(rows, 1)
    ]
    snapshot_id = _save(path, manifest, stored, [("E1", producer._json(assay))])
    return {"id": snapshot_id, "sha256": tool._sha256(path)}


def expectations(version):
    def refs(*locators):
        return [["catalogue", version, locator] for locator in locators]

    def scopes(cat_hits, study_hits):
        return [
            ["catalogue", version, "searched", "full_source", cat_hits],
            ["study", "1", "searched", "selected_rows", study_hits],
        ]

    primary = ["study", "1", "P01"]
    canonical = version == "2"
    membership = refs("C05", "C01") if canonical else refs("C01", "C03")
    return {
        "queries": [
            {
                "name": "same_count",
                "sequence": "MNPQ",
                "expect": {
                    "hits": [*membership, primary],
                    "observations": ["E1"],
                    "observation_references": [],
                    "coverage": scopes(2, 1),
                },
            },
            {
                "name": "promoted",
                "sequence": "AQVT",
                "expect": {
                    "hits": refs("C02") if canonical else [],
                    "observations": [],
                    "observation_references": [],
                    "coverage": scopes(int(canonical), 0),
                },
            },
            {
                "name": "replaced",
                "sequence": "LQHG",
                "expect": {
                    "hits": refs("C03" if canonical else "C04"),
                    "observations": [],
                    "observation_references": [],
                    "coverage": scopes(1, 0),
                },
            },
            {
                "name": "catalogue_only",
                "sequence": "MNPQ",
                "sources": [["catalogue", version]],
                "expect": {
                    "hits": membership,
                    "observations": [],
                    "observation_references": ["E1"],
                    "coverage": scopes(2, 1)[:1],
                },
            },
            {
                "name": "old_version",
                "sequence": "MNPQ",
                "sources": [["catalogue", "1"]],
                "expect": {
                    "hits": [] if canonical else membership,
                    "observations": [],
                    "observation_references": [] if canonical else ["E1"],
                    "coverage": [["catalogue", "1", "unavailable", None, None]]
                    if canonical
                    else scopes(2, 1)[:1],
                },
            },
        ],
        "locators": [
            {
                "name": "native_C02",
                "ref": refs("C02")[0],
                "expect": {
                    "status": "found",
                    "notation": "AQVT" if canonical else "aQVT",
                    "sequence": "AQVT" if canonical else None,
                },
            }
        ],
    }


def prepare_invented(directory):
    baseline, candidate = (
        directory / "baseline.sqlite3",
        directory / "candidate.sqlite3",
    )
    review = {
        "schema": tool.REVIEW,
        "baseline": invented_snapshot(baseline, "1"),
        "candidate": invented_snapshot(candidate, "2"),
        "source": "catalogue",
        "alignment": {
            "basis": "Stable accession declaration for the invented catalogue",
            "pairs": [[locator, locator] for locator in ("C01", "C02", "C03")],
        },
        "record_dispositions": [
            {
                "before": ["catalogue", "1", "C01"],
                "after": ["catalogue", "2", "C01"],
                "reason": "Confirmed link to the same E1 subject and report",
            },
            {
                "before": ["catalogue", "1", "C03"],
                "after": ["catalogue", "2", "C03"],
                "reason": "Retire earlier annotation after the native sequence change",
            },
        ],
        "observation_dispositions": {},
        "replay": {"baseline": expectations("1"), "candidate": expectations("2")},
    }
    return baseline, candidate, review


@pytest.fixture
def refreshed(tmp_path):
    return prepare_invented(tmp_path)


def test_report_and_exact_reader_replay(refreshed, tmp_path):
    baseline, candidate, review = refreshed
    report = tool.compare(baseline, candidate, review)
    assert report["status"] == "eligible" and report["relative_order_changed"]
    assert report["summary"] == dict(
        native_unchanged=1,
        native_changed=2,
        before_only=1,
        after_only=1,
        gained_keys=1,
        lost_keys=0,
        changed_keys=1,
    )
    membership = report["sequence_membership"]["MNPQ"]
    assert membership["membership_or_order_changed"]
    assert [ref[2] for ref in membership["before"]] == ["C01", "C03", "P01"]
    assert [ref[2] for ref in membership["after"]] == ["C05", "C01", "P01"]
    assert not report["observation_changes"] and not report["pending_record_reviews"]
    assert len(report["replay"]["candidate"]["queries"]) == 5
    moved = tmp_path / "moved snapshot.sqlite3"
    shutil.copyfile(candidate, moved)
    assert tool.compare(baseline, moved, review) == report
    with open_snapshot(moved, expected_id=review["candidate"]["id"]) as snapshot:
        (observation_,) = snapshot.lookup("MNPQ").observations
        assert observation_.subject == RecordRef("study", "1", "P01")
        assert observation_.measurements[0]["raw"] == ">12"


def test_repeated_locator_requires_declared_alignment(refreshed):
    baseline, candidate, review = refreshed
    review["alignment"]["pairs"].remove(["C02", "C02"])
    report = tool.compare(baseline, candidate, review)
    assert report["status"] == "eligible"
    assert report["unresolved_repeated_locators"] == ["C02"]
    c02 = [
        record
        for record in report["record_changes"]
        if (record["before"] or record["after"])[2] == "C02"
    ]
    assert [record["presence"] for record in c02] == ["before_only", "after_only"]
    assert report["summary"]["gained_keys"] == 0


def test_explicit_install_publishes_once_and_preserves_baseline(refreshed, tmp_path):
    baseline, candidate, review = refreshed
    report = tool.compare(baseline, candidate, review)
    store = tmp_path / "store"
    with ThreadPoolExecutor(max_workers=2) as executor:
        results = list(
            executor.map(
                lambda _: tool.install(baseline, candidate, review, report, store),
                range(2),
            )
        )
    assert {item["action"] for item in results} == {"created", "reused"}
    (installed,) = store.iterdir()
    assert tool._sha256(installed) == review["candidate"]["sha256"]
    assert tool._sha256(baseline) == review["baseline"]["sha256"]
    with open_snapshot(baseline, expected_id=review["baseline"]["id"]) as snapshot:
        assert [hit.ref.locator for hit in snapshot.lookup("MNPQ").hits] == [
            "C01",
            "C03",
            "P01",
        ]


@pytest.mark.parametrize(
    "failure", ["unreviewed", "broken_link", "stale_report", "collision"]
)
def test_refusal_preserves_existing_work(refreshed, tmp_path, failure):
    baseline, candidate, review = refreshed
    store = tmp_path / "store"
    report = tool.compare(baseline, candidate, review)
    if failure == "unreviewed":
        held = deepcopy(review)
        held["record_dispositions"].pop()
        review = held
        report = tool.compare(baseline, candidate, review)
        assert (
            report["status"] == "held"
            and report["pending_record_reviews"][0]["after"][-1] == "C03"
        )
        message = "not eligible"
    elif failure == "broken_link":
        candidate = tmp_path / "broken.sqlite3"
        review["candidate"] = invented_snapshot(candidate, "2", broken_link=True)
        report = tool.compare(baseline, candidate, review)
        assert (
            report["status"] == "invalid"
            and "Unknown observation link" in report["diagnostic"]
        )
        message = "not eligible"
    elif failure == "stale_report":
        report["summary"]["gained_keys"] += 1
        message = "report no longer matches"
    else:
        store.mkdir()
        collision = store / f"{review['candidate']['id']}.sqlite3"
        collision.write_bytes(b"unrelated data")
        message = "Expected a standalone SQLite snapshot"
    with pytest.raises(ValueError, match=message):
        tool.install(baseline, candidate, review, report, store)
    if failure == "collision":
        assert (
            list(store.iterdir()) == [collision]
            and collision.read_bytes() == b"unrelated data"
        )
    else:
        assert not store.exists()
    assert tool._sha256(baseline) == review["baseline"]["sha256"]
