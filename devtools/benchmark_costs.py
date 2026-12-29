"""Account for recorded supervision once per selected assessment operation."""

import json
import math
import re
import sys
from collections.abc import Mapping
from hashlib import sha256

from peptidemt._data import encode


def _mapping(value):
    if not isinstance(value, Mapping):
        raise ValueError("Expected an execution record mapping")
    return value


def _digest(record):
    """Bind saved metadata without exporting paths, versions or diagnostic text."""
    if not record:
        return None
    data = json.dumps(
        encode(record), sort_keys=True, separators=(",", ":"), allow_nan=False
    )
    return sha256(data.encode()).hexdigest()


def _source_id(link):
    digest = _mapping(link).get("result_file_sha256")
    if not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
        raise ValueError("Invalid saved result SHA-256")
    return digest


def _identities(details):
    request = _mapping(details.get("assessment_request", {}))
    state = details.get("state")
    versions = state.get("versions") if isinstance(state, Mapping) else None
    return {
        "request_sha256": _digest(request),
        "execution_sha256": _digest(request.get("execution")),
        "software_versions_sha256": _digest(versions),
        "supervision_sha256": _digest(details.get("supervision")),
    }


def _operation(details, failed):
    supervision = _mapping(details.get("supervision", {}))
    started = supervision.get("started")
    if supervision and type(started) is not bool:
        raise ValueError("Expected a boolean supervision start status")
    code = supervision.get("returncode")
    failure = supervision.get("failure")
    if code is not None and (type(code) is not int or not started):
        raise ValueError("Invalid supervisor return code")
    if failure is not None and (not isinstance(failure, str) or not failure.strip()):
        raise ValueError("Invalid supervision failure")
    wall = supervision.get("wall_seconds")
    peak = supervision.get("peak_sampled_process_tree_rss_bytes")
    if wall is not None and (
        type(wall) not in (float, int)
        or wall < 0
        or wall > sys.float_info.max
        or not math.isfinite(wall)
    ):
        raise ValueError("Invalid recorded wall seconds")
    if peak is not None and (type(peak) is not int or peak < 0):
        raise ValueError("Invalid sampled RSS byte count")
    if not started and (wall is not None or peak is not None):
        raise ValueError("Unstarted operations cannot have worker measurements")
    scope = supervision.get("rss_scope", "worker_and_descendants")
    if scope not in ("worker_and_descendants", "supervisor_and_descendants"):
        raise ValueError("Unknown sampled RSS scope")
    return {
        "started": started,
        "operation_failed": failed,
        "supervision_failed": failure is not None or code not in (None, 0),
        "wall_seconds": wall,
        "peak_sampled_process_tree_rss_bytes": peak,
        "rss_scope": scope if peak is not None else None,
        **_identities(details),
    }


def _reuse(link, token, original):
    digest = _source_id(link)
    status = link.get("status")
    if link.get("destination_token") != token or not isinstance(token, str):
        raise ValueError("Reuse link does not match its destination")
    if status not in ("reused", "linked_proposal_differs", "evaluated_view_differs"):
        raise ValueError("Unknown assessment reuse status")
    return {
        "result_file_sha256": digest,
        "status": status,
        **_identities(_mapping(original)),
    }


def _check_destinations(run, linked, inputs):
    if inputs is not None and linked - inputs:
        raise ValueError("Unknown assessment destination in cost records")
    seen = set(run.requested_tokens or ()) | set(run.views) | set(run.failures)
    seen.update(row.token for row in run.rows)
    if seen - linked:
        raise ValueError("Missing links for assessment destinations")


def _receipts(run, inputs):
    """Read only current supervision. Older source details stay with their links."""
    data = run.details
    if not {"round_reuse", "round_reuse_batch", "round_assessment_batch"}.intersection(
        data
    ):
        return {
            "run:" + run.run_id: _operation(data, run.operation_failure is not None)
        }, []

    if data.get("supervision"):
        raise ValueError("Ambiguous direct and linked supervision")
    if "round_reuse" in data:
        if "round_reuse_batch" in data or "round_assessment_batch" in data:
            raise ValueError("Ambiguous single and batch reuse")
        link = _mapping(data["round_reuse"])
        token = link.get("destination_token")
        reused = _reuse(link, token, data.get("source_run_details", {}))
        _check_destinations(run, {token}, inputs)
        return {}, [reused]

    previous = _mapping(data.get("round_reuse_batch", {}))
    current = _mapping(data.get("round_assessment_batch", {}))
    origins = _mapping(data.get("source_runs", {}))
    if (
        not previous
        or previous.keys() & current.keys()
        or previous.keys() | current.keys() != origins.keys()
    ):
        raise ValueError("Inconsistent assessment batch links")
    _check_destinations(run, origins.keys(), inputs)
    reused = [
        _reuse(link, token, _mapping(origins[token]).get("details"))
        for token, link in previous.items()
    ]
    operations = {}
    for token, link in current.items():
        key = "file:" + _source_id(link)
        if _mapping(link.get("action")).get("token") != token or key in operations:
            raise ValueError("Inconsistent current result link")
        original = _mapping(origins[token])
        operations[key] = _operation(
            _mapping(original.get("details")),
            original.get("operation_failure") is not None,
        )
    return operations, reused


def _totals(operations, reuse):
    entries = list(operations.values())
    times = [e["wall_seconds"] for e in entries if e["wall_seconds"] is not None]
    try:
        recorded = math.fsum(times) if times else None
    except OverflowError as exc:
        raise ValueError("Recorded wall seconds exceed the supported range") from exc
    peaks = {}
    for item in entries:
        scope = item["rss_scope"]
        if scope is not None:
            peak = peaks.setdefault(scope, {"measurements": 0, "max_bytes": 0})
            peak["measurements"] += 1
            peak["max_bytes"] = max(
                peak["max_bytes"], item["peak_sampled_process_tree_rss_bytes"]
            )
    reused = [
        link["result_file_sha256"] for link in reuse if link["status"] == "reused"
    ]
    return {
        "started": sum(e["started"] is True for e in entries),
        "not_started": sum(e["started"] is False for e in entries),
        "unreported": sum(e["started"] is None for e in entries),
        "with_failures": sum(
            e["operation_failed"] or e["supervision_failed"] for e in entries
        ),
        "reused_links": len(reused),
        "distinct_reused_files": len(set(reused)),
        "rejected_reuse_links": len(reuse) - len(reused),
        "wall_measurements": len(times),
        "recorded_wall_seconds_sum": recorded,
        "missing_wall_measurements": sum(
            e["started"] is not False and e["wall_seconds"] is None for e in entries
        ),
        "peak_sampled_rss_by_scope": peaks,
        "missing_rss_measurements": sum(
            e["started"] is not False and e["rss_scope"] is None for e in entries
        ),
    }


def supervision_totals(records: Mapping) -> dict:
    """Summarize saved supervisor records keyed by distinct operation ID.

    Use this for direct operations with no AssessmentSet. Callers establish
    identity, select one record per operation and exclude reuse before calling.
    Only supervisor failures can be counted. Missing samples retain the same
    semantics, wall seconds and RSS bytes by scope as execution_costs.
    """
    operations = {
        key: _operation({"supervision": record}, failed=False)
        for key, record in _mapping(records).items()
    }
    return _totals(operations, ())


def execution_costs(runs, *, input_tokens=None):
    """Summarize saved AssessmentRun objects selected from one assessment.

    A direct run contributes one supervision record. In mixed assessment
    batches each distinct current result file contributes once. Older results
    contribute reuse links only. Unknown measurements stay absent. Times are
    seconds per operation and sampled RSS maxima are bytes per process scope.
    """
    inputs = None if input_tokens is None else set(input_tokens)
    selected, operations, sources, reuse = {}, {}, {}, []
    prior_receipts = {}
    for run in runs:
        if run.run_id in selected:
            raise ValueError("Duplicate run in cost accounting")
        current, links = _receipts(run, inputs)
        for key, entry in current.items():
            identity = (
                run.provenance.provider,
                run.provenance.bundle_id,
                run.profile_id,
            )
            if (
                sources.setdefault(key, identity) != identity
                or operations.setdefault(key, entry) != entry
            ):
                raise ValueError("Conflicting evidence for one execution")
        for link in links:
            digest = link["result_file_sha256"]
            # A rejected destination can cite the same prior result as a valid one.
            identity = {k: v for k, v in link.items() if k != "status"}
            if prior_receipts.setdefault(digest, identity) != identity:
                raise ValueError("Conflicting evidence for one reused result")
        reuse.extend(links)
        selected[run.run_id] = {
            "operations": list(current),
            "reuse": links,
            "totals": _totals(current, links),
        }
    if any("file:" + digest in operations for digest in prior_receipts):
        raise ValueError("A result is marked both current and reused")
    return {
        "schema": "peptidemt.dev.execution_costs@1",
        "runs": selected,
        "operations": operations,
        "totals": _totals(operations, reuse),
    }


def print_costs(costs):
    """Print a bounded summary without replaying any recorded work."""
    totals = costs["totals"]
    print("Recorded assessment costs (saved data only)")
    for name, run in costs["runs"].items():
        counts = run["totals"]
        elapsed = counts["recorded_wall_seconds_sum"]
        cost = "unavailable" if elapsed is None else f"{elapsed:.8g} s"
        peaks = ", ".join(
            f"{scope} {values['max_bytes']} bytes"
            for scope, values in counts["peak_sampled_rss_by_scope"].items()
        )
        print(
            f"  {name!r} | wall sum: {cost} | maximum sampled RSS: {peaks or 'unavailable'} | "
            f"missing wall / RSS: {counts['missing_wall_measurements']} / {counts['missing_rss_measurements']} | "
            f"reused: {counts['reused_links']}"
        )
    print(
        f"Started: {totals['started']}    Not started: {totals['not_started']}    "
        f"Unreported: {totals['unreported']}    With failures: {totals['with_failures']}"
    )
    print(
        f"Reuse: {totals['reused_links']} links to {totals['distinct_reused_files']} files, "
        f"{totals['rejected_reuse_links']} unresolved links"
    )
    seconds = totals["recorded_wall_seconds_sum"]
    shown = "unavailable" if seconds is None else f"{seconds:.8g} s"
    if seconds is not None and totals["missing_wall_measurements"]:
        shown += " partial"
    print(
        f"Sum of recorded wall times: {shown} ({totals['wall_measurements']} measured, "
        f"{totals['missing_wall_measurements']} missing)"
    )
    for scope, peak in totals["peak_sampled_rss_by_scope"].items():
        print(
            f"Maximum sampled RSS ({scope}): {peak['max_bytes']} bytes ({peak['measurements']} measured)"
        )
    print(f"Missing RSS measurements: {totals['missing_rss_measurements']}")
