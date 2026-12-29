"""Reconcile the eight archived D78 operations with their four pilot notes.

Pass the shared development data root explicitly. The dated checkpoint
pins each receipt, which in turn pins the operational files. Read only
those records and the four tracked notes. No assessment files are needed.
"""

import argparse
import json
from decimal import Decimal
from hashlib import sha256
from pathlib import Path

from devtools.benchmark_costs import supervision_totals
from devtools.benchmark_replay import verify_report
from peptidemt._data import load_json

_GUIDE = Path(__file__).resolve().parents[1] / "devguide"
_CHECKPOINT = "RESTART_CHECKPOINT_2026_11_28.json"
_CHECKPOINT_SHA256 = "893e8e76e068da98a0b6db7867782b6c25215b324908486620b24ad631032a00"
_SCOPE = "supervisor_and_descendants"
_PEAK = "peak_sampled_process_tree_rss_bytes"
_ROUTES = {"light": "LightCPPgen", "perseu": "PerseuCPP", "cpp2vec": "CPP2Vec"}
# Different receipt versions use different names for document and operation pins.
_CASES = {
    "chu": (
        "cpp-chu-u2os-pilot-2026-11-28-",
        "cpp_chu_u2os_pilot_2026_11_28.md",
        "documentation_sha256",
        ("light", "perseu", "cpp2vec"),
    ),
    "bagging": (
        "cpp-baggingcpp-pilot-2026-11-27-",
        "cpp_baggingcpp_pilot_2026_11_27.md",
        "maintained_documents_sha256",
        ("light", "perseu"),
    ),
    "bagging_followup": (
        "cpp2vec-baggingcpp-dispatch-2026-11-27-",
        "cpp2vec_experimental_acceptance_2026_11_27.md",
        "documents_sha256",
        ("cpp2vec",),
    ),
    "sanders": (
        "cpp-sanders-pilot-2026-11-26-",
        "cpp_sanders_pilot_2026_11_26.md",
        "maintained_records_sha256",
        ("light", "perseu"),
    ),
}


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def _read(root, name, digest):
    path = (root / name).resolve()
    _require(
        path.is_relative_to(root) and path.is_file(),
        "Missing or misplaced cost evidence",
    )
    _require(path.stat().st_size <= 256 * 1024, "Oversized cost evidence")
    data = path.read_bytes()
    _require(sha256(data).hexdigest() == digest, "Cost evidence SHA-256 mismatch")
    return data


def _receipt(root, pins, prefix):
    matches = [
        path
        for path in pins
        if path.startswith("local_data/" + prefix) and path.endswith("/RECEIPT.json")
    ]
    _require(len(matches) == 1, "Expected one pinned case receipt")
    key = matches[0]
    path = Path(key).relative_to("local_data")
    return path.parent, load_json(_read(root, path, pins[key]))


def _supervision(case, receipt, route):
    if case == "chu":
        return receipt["observed_supervision"][route]
    if case == "bagging":
        return receipt["actual"][route]["supervision"]
    if case == "bagging_followup":
        return receipt["observed"]["supervision"]
    return receipt["methods"][route]["supervision"]


def _counts(route, summary, observed):
    if route == "cpp2vec":
        started = observed["loads_started"]
        rows = summary["scored_rows"]
        _require(
            observed["ledger_complete"] is True
            and started == observed["loads_completed"]
            and len(started) == summary["artifact_loads"]
            and summary["probability_batches"] == 1
            and observed["predictions_started"]
            == observed["predictions_completed"]
            == observed["predictions_returned"]
            == rows,
            "Inconsistent batch ledger",
        )
        return len(started), len(started), rows, 0
    ledger = summary["ledger"]
    _require(
        ledger == observed["ledger"]
        and ledger["ledger_complete"] is True
        and ledger["cpp_started"] == ledger["cpp_completed"]
        and ledger["eff_started"] == ledger["eff_completed"]
        and (
            ledger["loads_completed"] is None
            if route == "light"
            else ledger["loads_started"] == ledger["loads_completed"]
        ),
        "Inconsistent operation ledger",
    )
    return (
        ledger["loads_started"],
        ledger["loads_completed"],
        ledger["cpp_completed"],
        ledger["eff_completed"],
    )


def _operation(root, folder, case, receipt, route):
    evidence = receipt[
        "evidence_sha256" if case == "chu" else "private_evidence_sha256"
    ]
    if route == "cpp2vec":
        prefix = "cpp2vec/" if case == "chu" else ""
        files = (prefix + "native-summary.json", prefix + "native-observed.json")
    else:
        files = (route + "-native/SUMMARY.json", route + "-native/OBSERVED.json")
    summary, observed = (load_json(_read(root, folder / f, evidence[f])) for f in files)
    record = _supervision(case, receipt, route)
    _require(
        record == summary["supervision"] == observed["supervision"]
        and record["started"] is True
        and record["rss_scope"] == _SCOPE
        and record["retry"] is False
        and record["returncode"] == 0
        and record["failure"] is None
        and summary["status"] == "passed"
        and summary.get("operation_failure") is None
        and observed["operation_failure"] is None,
        "Inconsistent historical supervision",
    )
    loads, completed, rows, conditional = _counts(route, summary, observed)
    row = {
        "route": _ROUTES[route],
        "loads_started": loads,
        "loads_completed": completed,
        "rows": rows,
        "conditional_rows": conditional,
        "wall_seconds": f"{record['wall_seconds']:.2f}",
        "peak_sampled_rss_mib": f"{record[_PEAK] / 2**20:.1f}",
    }
    return evidence[files[0]], record, row


def _check_note(note, row, *, followup=False):
    wall, peak = row["wall_seconds"], row["peak_sampled_rss_mib"]
    if followup:
        times = (
            f"It took {wall} seconds and peaked at {peak} MiB of sampled aggregate RSS"
        )
        matched = " ".join(note.split()).count(times) == 1
    else:
        line = (
            f"| {row['route']} | {row['loads_started']} | {row['rows']} | "
            f"{row['conditional_rows']} | {wall} s | {peak} MiB |"
        )
        matched = note.splitlines().count(line) == 1
    _require(matched, "Archived figures disagree with pilot note")


def _totals(records, rows):
    costs = supervision_totals(records)
    _require(
        costs["started"] == costs["wall_measurements"] == len(rows)
        and costs["missing_rss_measurements"] == costs["with_failures"] == 0,
        "Incomplete historical cost coverage",
    )
    peak = costs["peak_sampled_rss_by_scope"][_SCOPE]["max_bytes"]
    displayed = sum(Decimal(r["wall_seconds"]) for r in rows)
    return {
        "operations": len(rows),
        "loads_started": sum(r["loads_started"] for r in rows),
        "unreported_load_completions": sum(
            r["loads_started"] for r in rows if r["loads_completed"] is None
        ),
        "rows": sum(r["rows"] for r in rows),
        "conditional_rows": sum(r["conditional_rows"] for r in rows),
        "sum_then_round_seconds": f"{costs['recorded_wall_seconds_sum']:.2f}",
        "sum_of_displayed_seconds": str(displayed),
        "max_sampled_rss_mib": f"{peak / 2**20:.1f}",
    }


def _check_closed(case, receipt, totals):
    if case == "sanders":
        ledger = receipt["allowance"]
        keys = (
            "total_model_file_loads",
            "cpp_rows_completed",
            "conditional_efficiency_rows_completed",
            "open_after_case",
        )
    elif case == "bagging_followup":
        ledger = receipt["case_ledger_closed"]
        keys = ("artifact_loads", "scored_rows", None, "remaining")
    elif case == "bagging":
        ledger = receipt["closed_call_ledger"]
        keys = (
            "artifact_file_loads",
            "CPP_rows",
            "conditional_efficiency_rows",
            "open_after_case",
        )
    else:
        ledger = receipt["closed_call_ledger"]
        keys = (
            "artifact_file_loads_started",
            "CPP_rows",
            "conditional_efficiency_completed",
            "remaining_open",
        )
    expected = (totals["loads_started"], totals["rows"], totals["conditional_rows"], 0)
    actual = tuple(ledger[key] if key else 0 for key in keys)
    _require(actual == expected, "Closed ledger differs from operation counts")


def audit_costs(local_data: Path) -> dict:
    """Verify the D78 checkpoint and return only rounded costs and counts.

    Each native summary digest contributes once. Take the maximum sampled
    RSS across operations in MiB. Sum the archived seconds before rounding
    and also sum the original displays to expose any rounding difference.
    """
    root = Path(local_data).resolve()
    checkpoint = load_json(_read(root, _CHECKPOINT, _CHECKPOINT_SHA256))
    pins = checkpoint["source_and_execution_receipts"]
    receipts = {
        case: _receipt(root, pins, prefix) for case, (prefix, *_) in _CASES.items()
    }
    cases, all_records, all_rows = {}, {}, []
    for case, (_, filename, field, routes) in _CASES.items():
        folder, receipt = receipts[case]
        document = "devguide/" + filename
        digest = receipt[field][document]
        if case == "bagging":
            # The later receipt preserves both revisions of the base note.
            later, followup = receipts["bagging_followup"]
            backup = "before-documentation/" + document
            _require(
                followup["private_evidence_sha256"][backup] == digest,
                "Missing original BaggingCPP document identity",
            )
            original = _read(root, later / backup, digest).decode()
            digest = followup["documents_sha256"][document]
        note = _read(_GUIDE, filename, digest).decode()
        records, rows = {}, []
        for route in routes:
            key, record, row = _operation(root, folder, case, receipt, route)
            _require(key not in all_records, "Repeated historical operation")
            _check_note(note, row, followup=case == "bagging_followup")
            if case == "bagging":
                _check_note(original, row)
            all_records[key] = records[key] = record
            rows.append(row)
        totals = _totals(records, rows)
        _check_closed(case, receipt, totals)
        all_rows.extend(rows)
        cases[case] = {
            "document": document,
            "document_sha256": digest,
            "operations": rows,
            "totals": totals,
        }
    return {
        "schema": "peptidemt.dev.historical_cost_audit@1",
        "rss_scope": _SCOPE,
        "cases": cases,
        "totals": _totals(all_records, all_rows),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--local-data", required=True, type=Path, help="Authorized shared data root"
    )
    parser.add_argument(
        "--verify-report", type=Path, help="Compare the complete JSON report"
    )
    args = parser.parse_args(argv)
    try:
        report = audit_costs(args.local_data)
        if args.verify_report:
            verify_report(
                args.verify_report.read_bytes(), report, kind="historical cost audit"
            )
    except (OSError, KeyError, TypeError, UnicodeError, json.JSONDecodeError):
        parser.error("Missing or unreadable historical cost evidence")
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
