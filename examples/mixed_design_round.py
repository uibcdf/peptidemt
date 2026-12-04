"""Combine saved assessments and one synthetic redesign in a PeptideMT round."""

import argparse
import json
from hashlib import sha256
from math import isfinite
from pathlib import Path

from peptidemt import (
    AssessmentExecution,
    AssessmentMethod,
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    HydrAMPAnalogueReceipt,
    OutputDefinition,
    Provenance,
    ProviderRow,
    SequenceRecord,
    assess_round_action,
    prepare_round,
    prepare_sequences,
    receive_round_redesign_batch,
    redesign_round_action,
    reuse_round_assessments,
    review_round,
    select_assessments,
)

ROUND_FILES = ("assessment.json", "selection.json", "requests.json", "round.json")
PROFILE = AssessmentProfile(
    "example-marker@2",
    (
        OutputDefinition("marker", "marker", "Invented numeric marker"),
        OutputDefinition("label", "label", "Invented label", kind="boolean"),
    ),
    version=2,
)
PROVENANCE = Provenance("invented", "mixed-round-example", "controlled-fixture")


class MarkerAdapter:
    """Return declared values for the requested occurrences."""

    def execute(self, request, execution):
        markers = {"ACD": 0.8, "GAT": 0.4, "ACDE": 0.9}
        rows, statuses = [], {}
        for token in request.requested_tokens:
            sequence = request.views[token]["sequence"]
            values = {"marker": markers[sequence]}
            if sequence == "ACDE":
                statuses[token] = {
                    "label": {
                        "status": "condition_not_met",
                        "reason": "The synthetic child has no label",
                    },
                }
            else:
                values["label"] = True
            rows.append(ProviderRow(token, values))
        return AssessmentRun(
            request.run_id,
            PROFILE.profile_id,
            tuple(rows),
            PROVENANCE,
            views=request.views,
            requested_tokens=request.requested_tokens,
            details={"output_status": statuses},
        )


def synthetic_redesign(parent, snapshot_id):
    """Supply a declared one-attempt receipt with one synthetic child."""
    if parent.sequence != "ACD":
        raise ValueError("This fixture supplies a child only for ACD")
    parent_tokens = (1, 2, 3) + (0,) * 22
    zeros, ones, flags = (0.0,) * 64, (1.0,) * 64, (False,) * 64
    trace = dict(
        seed=7,
        temperature=1.0,
        n_attempts=1,
        prototype_tokens=(parent_tokens,),
        prototype_mean=(zeros,),
        prototype_log_variance=(zeros,),
        prototype_std=(ones,),
        prototype_scale=(ones,),
        std_underflow=(flags,),
        scale_underflow=(flags,),
        prototype_amp=(0.2,),
        prototype_mic=(0.2,),
        prototype_indices=(0,),
        attempt_indices=(0,),
        submitted_tokens=(parent_tokens,),
        means=(zeros,),
        noise=(zeros,),
        latents=(zeros,),
        conditioned=(zeros + (1.0, 1.0),),
        decoder_inputs=(zeros + (1.0, 1.0),),
        tokens=((1, 2, 3, 4) + (0,) * 21,),
        sequences=("ACDE",),
        amp=(0.3,),
        mic=(0.3,),
        improves=(True,),
        excludes_self=(False,),
        projected_empty=(False,),
        duplicate=(False,),
        retained=(True,),
        results=(
            {
                "prototype_index": 0,
                "prototype_sequence": parent.sequence,
                "amp": 0.2,
                "mic": 0.2,
                "candidates": (
                    {
                        "sequence": "ACDE",
                        "attempt_index": 0,
                        "trace_row": 0,
                        "amp": 0.3,
                        "mic": 0.3,
                    },
                ),
            },
        ),
    )
    return HydrAMPAnalogueReceipt(
        snapshot_id=snapshot_id,
        parents=prepare_sequences([parent]),
        seed=7,
        temperature=1.0,
        n_attempts=1,
        submitted_parent_indices=(0,),
        provenance=PROVENANCE,
        original_trace=trace,
    )


def json_bytes(value):
    return (json.dumps(value, indent=2, allow_nan=False) + "\n").encode("utf-8")


def save_round(folder, assessment, policy, requests=()):
    selection = select_assessments(assessment, policy=policy)
    sources = (
        assessment.to_json().encode("utf-8"),
        selection.to_json().encode("utf-8"),
        json_bytes(tuple(requests)),
    )
    files = (*sources, json_bytes(prepare_round(*sources)))
    folder.mkdir()
    for name, content in zip(ROUND_FILES, files, strict=True):
        (folder / name).write_bytes(content)
    return files


def read_round(folder):
    return tuple((folder / name).read_bytes() for name in ROUND_FILES)


def plan_round(folder, proposals, requests):
    pool = AssessmentSet(
        folder.name,
        prepare_sequences(proposals),
        (PROFILE,),
        (
            AssessmentRun(
                "pending", PROFILE.profile_id, (), PROVENANCE, requested_tokens=()
            ),
        ),
    )
    policy = {
        "purpose": "Plan actions for proposals awaiting the marker",
        "checks": {
            "marker": {
                "run": "pending",
                "output": "marker",
                "operator": ">",
                "threshold": 0,
            },
        },
        "select_when": [{"marker": "unresolved"}],
    }
    return save_round(folder, pool, policy, requests)


def destination_proposals(folder, source):
    children = receive_round_redesign_batch(
        *source,
        (folder / "redesign.json").read_bytes(),
        [(folder / "redesign-binding.json").read_bytes()],
        snapshot_id="redesign-proposals",
    )
    first, second = AssessmentSet.from_json(source[0]).inputs
    (child,) = children.inputs
    return second.proposal, child.proposal, first.proposal


def combine_saved(folder):
    source, destination = (
        read_round(folder / name) for name in ("previous", "current")
    )
    expected = prepare_sequences(destination_proposals(folder, source))
    if AssessmentSet.from_json(destination[0]).inputs != expected:
        raise ValueError(
            "The destination pool differs from the saved redesign and parents"
        )
    manifest = json.loads((folder / "manifest.json").read_bytes())
    links = manifest["reuse_links"]
    current = manifest["current_results"]
    for item in (*links, *current):
        item["result_bytes"] = (folder / item.pop("file")).read_bytes()
    return reuse_round_assessments(
        source,
        destination,
        links,
        method_fingerprint=manifest["method_fingerprint"],
        execution_description=manifest["execution"],
        destination_results=current,
        snapshot_id="mixed-assessment",
        run_id="mixed-marker",
    )


def prepare(folder, threshold):
    folder.mkdir()
    method = AssessmentMethod(
        "example-marker",
        "invented",
        PROFILE,
        MarkerAdapter(),
        adapter_id="mixed-round-example",
    )
    execution_description = {"route": "synthetic", "settings": {}}
    execution = AssessmentExecution(**execution_description)

    def save_action(round_files, index, name):
        result = assess_round_action(
            *round_files,
            action_index=index,
            method=method,
            execution=execution,
            snapshot_id=name,
            run_id=name,
        )
        raw = result.to_json().encode("utf-8")
        filename = f"{name}.json"
        (folder / filename).write_bytes(raw)
        address = {
            "action_index": index,
            "file": filename,
            "result_sha256": sha256(raw).hexdigest(),
        }
        token = result.details["round_action"]["token"]
        return address, dict(result.runs[0].views[token])

    source = plan_round(
        folder / "previous",
        [
            SequenceRecord("ACD", header="Parent"),
            SequenceRecord("GAT", header="Second proposal"),
        ],
        [
            {
                "action": "assess",
                "token": "input-0",
                "reason": "Save the parent marker",
            },
            {
                "action": "assess",
                "token": "input-1",
                "reason": "Save the second marker",
            },
            {
                "action": "redesign",
                "token": "input-0",
                "reason": "Receive one example child",
            },
        ],
    )
    reuse_links = []
    for index, token in enumerate(("input-2", "input-0")):
        saved, view = save_action(source, index, f"previous-result-{index}")
        reuse_links.append({**saved, "destination_token": token, "expected_view": view})

    receipt, binding = redesign_round_action(
        *source,
        action_index=2,
        adapter=synthetic_redesign,
        snapshot_id="redesign-result",
    )
    (folder / "redesign.json").write_bytes(receipt)
    (folder / "redesign-binding.json").write_bytes(json_bytes(binding))
    destination = plan_round(
        folder / "current",
        destination_proposals(folder, source),
        [{"action": "assess", "token": "input-1", "reason": "Assess the new child"}],
    )
    current, _ = save_action(destination, 0, "child-assessment")
    manifest = {
        "method_fingerprint": method.fingerprint,
        "execution": execution_description,
        "reuse_links": reuse_links,
        "current_results": [current],
    }
    (folder / "manifest.json").write_bytes(json_bytes(manifest))
    policy = {
        "purpose": "Select mixed-round proposals by the requested marker threshold",
        "checks": {
            "marker": {
                "run": "mixed-marker",
                "output": "marker",
                "operator": ">=",
                "threshold": threshold,
            },
            "label": {"run": "mixed-marker", "output": "label", "equals": True},
        },
        "select_when": [{"marker": "met"}],
    }
    save_round(folder / "closed", combine_saved(folder), policy)


def replay(folder):
    mixed = combine_saved(folder)
    closed = read_round(folder / "closed")
    if mixed.to_json().encode("utf-8") != closed[0]:
        raise ValueError("The closed assessment differs from the saved source results")
    print(json_bytes(review_round(*closed)).decode("utf-8"), end="")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    steps = parser.add_subparsers(dest="step", required=True)
    prepare_parser = steps.add_parser("prepare", help="Create a new example directory")
    prepare_parser.add_argument("directory", type=Path)
    prepare_parser.add_argument("--threshold", required=True, type=float)
    replay_parser = steps.add_parser("replay", help="Verify and review the saved round")
    replay_parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if args.step == "prepare":
        if not isfinite(args.threshold):
            prepare_parser.error("--threshold must be finite")
        prepare(args.directory, args.threshold)
    else:
        replay(args.directory)


if __name__ == "__main__":
    main()
