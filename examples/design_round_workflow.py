"""Follow two design rounds with invented evidence and an installed PeptideMT."""

import argparse
import json
from hashlib import sha256
from pathlib import Path

from peptidemt import (
    AssessmentExecution,
    AssessmentMethod,
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    Provenance,
    ProviderRow,
    SequenceRecord,
    assess,
    assess_round_action,
    compose_assessments,
    prepare_round,
    prepare_sequences,
    select_assessments,
    verify_assessment_composition,
    verify_round,
    verify_round_assessment,
)

PROVENANCE = Provenance("invented", "design-round-example", "controlled-fixture")
ROUND_FILES = ("assessment.json", "selection.json", "requests.json", "round.json")
SECOND_SNAPSHOT_ID = "second-round-assessments"


class ExampleAdapter:
    def __init__(self, markers):
        self.markers = markers

    def execute(self, request, execution):
        return AssessmentRun(
            request.run_id,
            request.method.profile.profile_id,
            tuple(
                ProviderRow(token, {"marker": self.markers[token]})
                for token in request.requested_tokens
            ),
            PROVENANCE,
            views=request.views,
            requested_tokens=request.requested_tokens,
        )


def configured_method(name, adapter):
    keys = ("marker", "optional_marker") if name == "follow-up" else ("marker",)
    profile = AssessmentProfile(
        "example-" + name,
        tuple(OutputDefinition(key, key, "Invented marker") for key in keys),
        input_contract={"min_length": 1},
    )
    return AssessmentMethod(
        name, "invented", profile, adapter, adapter_id="design-round-example"
    )


def marker_check(run_id):
    return {"run": run_id, "output": "marker", "operator": ">", "threshold": 0.7}


def save_round(folder, assessment, policy, requests):
    selection = select_assessments(assessment, policy=policy)
    sources = (
        assessment.to_json().encode("utf-8"),
        selection.to_json().encode("utf-8"),
        json.dumps(requests, indent=2).encode("utf-8"),
    )
    draft = prepare_round(*sources)
    draft_bytes = json.dumps(draft, indent=2).encode("utf-8")
    folder.mkdir()
    for name, raw in zip(ROUND_FILES, (*sources, draft_bytes), strict=True):
        (folder / name).write_bytes(raw)
    return (*sources, draft_bytes)


def second_round_sources(baseline, followup):
    return [(baseline, ["baseline"]), (followup, ["follow-up"])]


def prepare(folder):
    folder.mkdir()
    execution = AssessmentExecution("example-fixture")
    inputs = prepare_sequences(
        [
            SequenceRecord("ACD", header="first appearance"),
            SequenceRecord("ACD", header="repeat from a different source"),
            SequenceRecord("GAT"),
            SequenceRecord(None),
        ]
    )
    adapter = ExampleAdapter({"input-0": 0.9, "input-1": 0.8, "input-2": 0.35})
    baseline = assess(
        inputs,
        method=configured_method("baseline", adapter),
        execution=execution,
        snapshot_id="first-round-assessments",
        run_id="baseline",
    )
    first = save_round(
        folder / "first",
        baseline,
        {
            "purpose": "Review occurrences using the baseline marker",
            "checks": {"baseline": marker_check("baseline")},
            "select_when": [{"baseline": "met"}],
        },
        [
            {
                "token": "input-1",
                "action": "assess",
                "reason": "Check this occurrence further",
            }
        ],
    )

    adapter = ExampleAdapter({"input-1": 0.85})
    result = assess_round_action(
        *first,
        action_index=0,
        method=configured_method("follow-up", adapter),
        execution=execution,
        snapshot_id="follow-up-assessment",
        run_id="follow-up",
    )
    raw = result.to_json().encode("utf-8")
    (folder / "followup.json").write_bytes(raw)
    (folder / "followup.sha256").write_text(
        sha256(raw).hexdigest() + "\n", encoding="ascii"
    )

    save_round(
        folder / "second",
        compose_assessments(
            second_round_sources(baseline, result), snapshot_id=SECOND_SNAPSHOT_ID
        ),
        {
            "purpose": "Review occurrences with both markers available and above threshold",
            "checks": {
                "baseline": marker_check("baseline"),
                "follow-up": marker_check("follow-up"),
            },
            "select_when": [{"baseline": "met", "follow-up": "met"}],
        },
        [
            {
                "token": "input-1",
                "action": "redesign",
                "reason": "Record a proposed next action",
            }
        ],
    )


def replay(folder):
    first = tuple((folder / "first" / name).read_bytes() for name in ROUND_FILES)
    second = tuple((folder / "second" / name).read_bytes() for name in ROUND_FILES)
    first_round = verify_round(*first)
    baseline = AssessmentSet.from_json(first[0])
    saved = (folder / "followup.json").read_bytes()
    digest = (folder / "followup.sha256").read_text(encoding="ascii").strip()
    recovered = verify_round_assessment(
        *first, saved, action_index=0, result_sha256=digest
    )
    combined = verify_assessment_composition(
        second[0],
        second_round_sources(baseline, recovered),
        snapshot_id=SECOND_SNAPSHOT_ID,
    )
    second_round = verify_round(*second)
    print(
        json.dumps(
            {
                "candidate_count": len(combined.inputs),
                "first_selected": first_round["selected"],
                "followup_requested": recovered.runs[0].requested_tokens,
                "followup_missing_fields": [
                    value.output_key for value in recovered.values if not value.present
                ],
                "second_selected": second_round["selected"],
                "second_actions": [
                    action["action"] for action in second_round["actions"]
                ],
            },
            indent=2,
        )
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=("prepare", "replay"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if args.step == "prepare":
        prepare(args.directory)
    else:
        replay(args.directory)


if __name__ == "__main__":
    main()
