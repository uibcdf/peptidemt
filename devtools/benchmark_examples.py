"""Invented plans and saved files for fixed-panel demonstrations."""

import csv
import json
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

from devtools.assessment_coverage import declarations_sha256, example_assessment
from devtools.benchmark_study import EXAMPLE
from peptidemt import (
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    Provenance,
    ProviderRow,
    SequenceRecord,
    prepare_sequences,
)

PANEL = (
    Path(__file__).resolve().parents[1]
    / "devguide/evidence/benchmark_statistics_example_2026_12_27.csv"
)
PANEL_SHA256 = "e69874011aafdb2e681a08e1acb899cd1f646f31096cf9a4caa886bcc10c18cf"


def example_files(name="ab", *, include_results=True):
    """Return detached study and plan bytes, plus saved data or None for planning."""
    if name == "costs":
        study, planned, saved = example_files("abc", include_results=include_results)
        return study, planned, _with_costs(saved) if saved is not None else None
    if name == "xy":
        return (
            EXAMPLE.read_bytes(),
            example_assessment(include_results=False)[0],
            example_assessment()[0] if include_results else None,
        )
    if name not in ("ab", "abc"):
        raise ValueError("Expected the ab, abc, xy or costs example")
    data = PANEL.read_bytes()
    if sha256(data).hexdigest() != PANEL_SHA256:
        raise ValueError("The invented A/B panel differs from its documented CSV")
    panel = list(csv.DictReader(data.decode("utf-8").splitlines()))
    inputs = prepare_sequences(
        SequenceRecord(None, header=row["case"]) for row in panel
    )
    profile = AssessmentProfile(
        "invented-rankings",
        (OutputDefinition("score", "raw", "Larger values favour the positive class"),),
        version=2,
        id_field="case",
    )
    views = {item.token: {"provider_id": item.proposal.header} for item in inputs}
    runs = tuple(
        AssessmentRun(
            run_id,
            profile.profile_id,
            (),
            Provenance("invented-local", "C-v1", "controlled-fixture")
            if run_id == "C"
            else Provenance("invented", run_id, "controlled-fixture"),
            views=views,
        )
        for run_id in name.upper()
    )
    planned = AssessmentSet(f"invented-{name}", inputs, (profile,), runs)
    fields = [(run.run_id, "score") for run in runs]
    study = {
        "schema": "peptidemt.dev.benchmark_study@1",
        "study_id": f"invented-{name}-v1",
        "question": (
            "Which ranking orders the shared labelled cases better?"
            if name == "ab"
            else "Which labelled cases and orderings does each pair share?"
        ),
        "unit": "source_observation",
        "endpoint": "invented event",
        "context": "One fixed panel",
        "missing_policy": "retain_and_report",
        "snapshot_id": planned.snapshot_id,
        "declarations_sha256": declarations_sha256(planned, fields=fields),
        "fields": fields,
        "source": {"source_id": "invented-rankings", "version": "1"},
        "references": {},
        "unlinked": {},
    }
    outcomes = {
        "positive": "measured_positive",
        "negative": "measured_negative",
        "unlabelled": "unlabelled",
    }
    for item, row in zip(inputs, panel, strict=True):
        study["references"][row["case"]] = {
            "links": {item.token: row["case"]},
            "basis": "One invented observation per row",
            "outcome": outcomes[row["reference"]],
            "prior_use": {
                run.run_id: {"role": "no_known_use", "basis": "Invented control"}
                for run in runs
            },
        }

    if name == "abc":
        for key, role in (("P3", "tuning"), ("N4", "unknown")):
            study["references"][key]["prior_use"]["C"]["role"] = role

    def completed(run):
        rows, statuses = [], {}
        third = {"P3": "2", "N3": "1", "P4": "1", "N4": "2", "U": "0"}
        for item, row in zip(inputs, panel, strict=True):
            value = (
                third.get(row["case"], "abstained")
                if run.run_id == "C"
                else row[run.run_id]
            )
            if value in ("abstained", "failed"):
                statuses[item.token] = {
                    "score": {"status": value, "reason": "Invented gap"}
                }
            else:
                rows.append(
                    ProviderRow(item.token, {"case": row["case"], "raw": int(value)})
                )
        return replace(run, rows=tuple(rows), details={"output_status": statuses})

    saved = None
    if include_results:
        saved = replace(planned, runs=tuple(map(completed, runs))).to_json().encode()
    return json.dumps(study, sort_keys=True).encode(), planned.to_json().encode(), saved


def _with_costs(saved):
    """Add invented supervision and link records without changing the ABC scores."""
    snapshot = AssessmentSet.from_json(saved)
    a, b, c = snapshot.runs

    def measured(run, seconds, peak=None):
        supervision = {
            "started": True,
            "returncode": 0,
            "failure": None,
            "wall_seconds": seconds,
        }
        if peak is not None:
            supervision.update(
                peak_sampled_process_tree_rss_bytes=peak,
                rss_scope="supervisor_and_descendants",
            )
        return replace(
            run,
            details={
                **run.details,
                "assessment_request": {
                    "method": {"fixture": run.run_id},
                    "execution": {"route": "invented", "threads": 1},
                },
                "state": {"versions": {"invented": "1"}},
                "supervision": supervision,
            },
        )

    # C contains eight linked results and one current result without timing.
    # The recorded times on older sources must never enter the current sum.
    reused, current, origins = {}, {}, {}
    for index, item in enumerate(snapshot.inputs):
        token = item.token
        digest = sha256(f"invented-prior-or-current-{token}".encode()).hexdigest()
        if index == len(snapshot.inputs) - 1:
            current[token] = {"result_file_sha256": digest, "action": {"token": token}}
            details = {}
        else:
            reused[token] = {
                "result_file_sha256": digest,
                "destination_token": token,
                "status": "reused",
            }
            details = {"supervision": {"started": True, "wall_seconds": 100.0}}
        origins[token] = {"details": details, "operation_failure": None}
    c = replace(
        c,
        details={
            **c.details,
            "round_reuse_batch": reused,
            "round_assessment_batch": current,
            "source_runs": origins,
        },
    )
    runs = (measured(a, 1.25, 32 * 2**20), measured(b, 2.5), c)
    return replace(snapshot, runs=runs).to_json().encode()
