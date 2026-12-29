"""D78 counts and offline controls for the private-receipt reader."""

import json
from decimal import Decimal
from hashlib import sha256
from pathlib import Path

import pytest

from devtools import benchmark_cost_audit as audit
from devtools.benchmark_costs import supervision_totals

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "devguide/evidence/benchmark_cost_audit_2026_12_27.json"


def test_portable_report_reconciles_all_four_tracked_notes():
    report = json.loads(REPORT.read_bytes())
    assert report["schema"] == "peptidemt.dev.historical_cost_audit@1"
    assert report["rss_scope"] == "supervisor_and_descendants"
    cases = report["cases"]
    assert list(cases) == ["chu", "bagging", "bagging_followup", "sanders"]
    operations = []
    for name, entry in cases.items():
        data = (ROOT / entry["document"]).read_bytes()
        assert sha256(data).hexdigest() == entry["document_sha256"]
        rows = entry["operations"]
        assert [row["route"] for row in rows] == [
            audit._ROUTES[route] for route in audit._CASES[name][-1]
        ]
        for row in rows:
            audit._check_note(data.decode(), row, followup=name == "bagging_followup")
            if row["route"] == "LightCPPgen":
                assert row["loads_completed"] is None
            else:
                assert row["loads_completed"] == row["loads_started"]
        totals = entry["totals"]
        assert totals["operations"] == len(rows)
        for count in ("rows", "conditional_rows", "loads_started"):
            assert totals[count] == sum(r[count] for r in rows)
        assert Decimal(totals["max_sampled_rss_mib"]) == max(
            Decimal(r["peak_sampled_rss_mib"]) for r in rows
        )
        assert Decimal(totals["sum_of_displayed_seconds"]) == sum(
            Decimal(r["wall_seconds"]) for r in rows
        )
        operations.extend(rows)

    assert len(operations) == 8
    assert cases["bagging"]["totals"]["sum_of_displayed_seconds"] == "4.17"
    assert cases["bagging"]["totals"]["sum_then_round_seconds"] == "4.18"
    assert cases["bagging_followup"]["totals"]["rows"] == 8
    assert report["totals"] == {
        "operations": 8,
        "loads_started": 13,
        "unreported_load_completions": 3,
        "rows": 51,
        "conditional_rows": 2,
        "sum_then_round_seconds": "21.46",
        "sum_of_displayed_seconds": "21.46",
        "max_sampled_rss_mib": "231.8",
    }
    assert sum(
        Decimal(c["totals"]["sum_then_round_seconds"]) for c in cases.values()
    ) == Decimal("21.47")


def test_direct_records_keep_the_d77_scope_and_missing_rules():
    assert supervision_totals({})["recorded_wall_seconds_sum"] is None
    data = {
        "no evidence": {},
        "refused": {"started": False, "failure": "guard"},
        "failed": {"started": True, "returncode": 1, "wall_seconds": 0, audit._PEAK: 5},
        "complete": {
            "started": True,
            "wall_seconds": 2,
            audit._PEAK: 7,
            "rss_scope": audit._SCOPE,
        },
    }
    totals = supervision_totals(data)
    assert totals["recorded_wall_seconds_sum"] == 2
    assert totals["wall_measurements"] == 2
    assert (
        totals["missing_wall_measurements"] == totals["missing_rss_measurements"] == 1
    )
    assert totals["with_failures"] == 2
    assert totals["peak_sampled_rss_by_scope"] == {
        "worker_and_descendants": {"max_bytes": 5, "measurements": 1},
        "supervisor_and_descendants": {"max_bytes": 7, "measurements": 1},
    }
    with pytest.raises(ValueError, match="wall seconds"):
        supervision_totals({"invalid": {"started": True, "wall_seconds": -1}})


def _write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(obj).encode()
    path.write_bytes(data)
    return sha256(data).hexdigest()


def _archive(tmp_path, monkeypatch, flaw=None):
    """Only two artificial supervisor records. No private or assessment data."""
    guide = tmp_path / "guide"
    guide.mkdir()
    folder = tmp_path / "invented-sample"
    cases = {"chu": ("invented-", "note.md", "docs", ("light", "perseu"))}
    monkeypatch.setattr(audit, "_CASES", cases)
    monkeypatch.setattr(audit, "_GUIDE", guide)
    lines, evidence, supervised = [], {}, {}
    for route, seconds, mib in (("light", 1.123, 3), ("perseu", 2.234, 2)):
        details = {
            "started": True,
            "wall_seconds": seconds,
            audit._PEAK: mib * 2**20,
            "rss_scope": audit._SCOPE,
            "returncode": 0,
            "retry": False,
            "failure": None,
        }
        count = {
            "loads_started": 1,
            "loads_completed": 1 if route == "perseu" else None,
            "ledger_complete": True,
            "cpp_started": 2,
            "cpp_completed": 2,
            "eff_started": 0,
            "eff_completed": 0,
        }
        supervised[route] = details.copy()
        if flaw == "supervision":
            supervised[route]["wall_seconds"] += 0.001
        if flaw == "loads":
            count["loads_completed"] = 0
        operation = {"ledger": count, "operation_failure": None, "supervision": details}
        for filename, data in [
            (
                "SUMMARY.json",
                dict(operation, status="passed", diagnostics="private message"),
            ),
            ("OBSERVED.json", operation),
        ]:
            path = f"{route}-native/{filename}"
            evidence[path] = _write(folder / path, data)
        lines.append(
            f"| {audit._ROUTES[route]} | 1 | 2 | 0 | {seconds:.2f} s | {mib:.1f} MiB |"
        )
    if flaw == "note":
        lines.append(lines[0])
    note = "\n".join(lines).encode()
    (guide / "note.md").write_bytes(note)
    receipt = {
        "evidence_sha256": evidence,
        "docs": {"devguide/note.md": sha256(note).hexdigest()},
        "observed_supervision": supervised,
        "closed_call_ledger": {
            "artifact_file_loads_started": 2,
            "CPP_rows": 4,
            "conditional_efficiency_completed": 0,
            "remaining_open": int(flaw == "open"),
        },
    }
    pins = {
        "local_data/invented-sample/RECEIPT.json": _write(
            folder / "RECEIPT.json", receipt
        )
    }
    digest = _write(
        tmp_path / audit._CHECKPOINT, {"source_and_execution_receipts": pins}
    )
    monkeypatch.setattr(audit, "_CHECKPOINT_SHA256", digest)
    return folder


def test_cli_replays_only_checked_operational_totals(tmp_path, monkeypatch, capsys):
    _archive(tmp_path, monkeypatch)
    args = ["--local-data", str(tmp_path)]
    audit.main(args)
    raw = capsys.readouterr().out
    assert "private" not in raw and "invented-sample" not in raw and "1.123" not in raw
    result = json.loads(raw)
    assert result["totals"]["sum_then_round_seconds"] == "3.36"
    assert result["totals"]["sum_of_displayed_seconds"] == "3.35"
    assert result["totals"]["max_sampled_rss_mib"] == "3.0"
    report = tmp_path / "report.json"
    _write(report, result)
    audit.main([*args, "--verify-report", str(report)])
    assert capsys.readouterr().out == raw
    result["totals"]["sum_then_round_seconds"] = "3.35"
    _write(report, result)
    with pytest.raises(SystemExit, match="2"):
        audit.main([*args, "--verify-report", str(report)])
    captured = capsys.readouterr()
    assert not captured.out and "historical cost audit (totals)" in captured.err


@pytest.mark.parametrize(
    "flaw,reason",
    [
        ("supervision", "historical supervision"),
        ("loads", "operation ledger"),
        ("note", "disagree"),
        ("open", "Closed ledger"),
    ],
)
def test_cross_checks_inside_pinned_evidence(tmp_path, monkeypatch, flaw, reason):
    _archive(tmp_path, monkeypatch, flaw)
    with pytest.raises(ValueError, match=reason):
        audit.audit_costs(tmp_path)


@pytest.mark.parametrize(
    "name",
    [
        audit._CHECKPOINT,
        "invented-sample/RECEIPT.json",
        "invented-sample/light-native/OBSERVED.json",
        "invented-sample/perseu-native/SUMMARY.json",
        "guide/note.md",
    ],
)
def test_changed_bytes_break_the_corresponding_pin(tmp_path, monkeypatch, name):
    _archive(tmp_path, monkeypatch)
    path = tmp_path / name
    path.write_bytes(path.read_bytes() + b" ")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        audit.audit_costs(tmp_path)


def test_batch_counts_and_note_are_separate_checks():
    summary = {"scored_rows": 4, "artifact_loads": 2, "probability_batches": 1}
    observed = {
        "loads_started": ["first", "second"],
        "loads_completed": ["first", "second"],
        "ledger_complete": True,
        "predictions_started": 4,
        "predictions_completed": 4,
        "predictions_returned": 4,
    }
    assert audit._counts("cpp2vec", summary, observed) == (2, 2, 4, 0)
    for change in ({"loads_completed": ["second"]}, {"predictions_returned": 3}):
        with pytest.raises(ValueError, match="batch ledger"):
            audit._counts("cpp2vec", summary, {**observed, **change})
    note = "It took 0.12 seconds and peaked at 1.1 MiB of sampled aggregate RSS"
    row = {"wall_seconds": "0.12", "peak_sampled_rss_mib": "1.1"}
    audit._check_note(note, row, followup=True)
    with pytest.raises(ValueError, match="disagree"):
        audit._check_note(note.replace("1.1 MiB", "1.2 MiB"), row, followup=True)


def test_repeated_operation_and_wrong_scope_fail(tmp_path, monkeypatch):
    _archive(tmp_path, monkeypatch)
    original = audit._operation

    def repeat_key(*args):
        _, record, row = original(*args)
        return "same", record, row

    with monkeypatch.context() as patch:
        patch.setattr(audit, "_operation", repeat_key)
        with pytest.raises(ValueError, match="Repeated"):
            audit.audit_costs(tmp_path)
    monkeypatch.setattr(audit, "_SCOPE", "worker_and_descendants")
    with pytest.raises(ValueError, match="historical supervision"):
        audit.audit_costs(tmp_path)


def test_no_implicit_search_for_missing_files(tmp_path, capsys):
    with pytest.raises(SystemExit, match="2"):
        audit.main(["--local-data", str(tmp_path)])
    output = capsys.readouterr()
    assert (
        not output.out and "Missing" in output.err and str(tmp_path) not in output.err
    )


def test_duplicate_receipt_and_outside_path_rejected(tmp_path):
    pins = {f"local_data/case-{i}/RECEIPT.json": "a" * 64 for i in range(2)}
    with pytest.raises(ValueError, match="one pinned"):
        audit._receipt(tmp_path, pins, "case-")
    with pytest.raises(ValueError, match="misplaced"):
        audit._read(tmp_path, REPORT, sha256(REPORT.read_bytes()).hexdigest())
