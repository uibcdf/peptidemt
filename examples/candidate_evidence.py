"""Read an invented assessment and two independent sets of source notes."""

import argparse
import json
from pathlib import Path

from peptidemt import AssessmentSet, PoseObservation, review_candidate_evidence
from peptidemt.evidence import (
    EvidenceObservation,
    EvidenceRecord,
    ObservationMatch,
    RecordRef,
    SequenceEvidence,
    SourceCoverage,
    SourceRef,
)

ASSESSMENT = Path(__file__).with_name("invented_evidence.json")


def invented_lookup():
    """Stand in for the detached result of a local snapshot lookup."""
    ref = RecordRef("invented", "1", "sheet-1/row-4")
    specimen = {"chemistry": {"tag": "blue"}, "unknown": ["termini"]}
    record = EvidenceRecord(
        ref,
        {
            "sequence": "ACD",
            "match_basis": "reviewed_core",
            "original": {"notation": "blue-tagged sample", "fields": {}},
            "specimen": specimen,
            "annotations": (),
            "observations": ({"id": "reading-4", "basis": "same row"},),
        },
    )
    reading = EvidenceObservation(
        "reading-4",
        ref,
        (ObservationMatch(ref, "same row"),),
        specimen,
        {
            "endpoint": "invented signal",
            "conditions": {"instrument": "invented reader"},
            "measurements": (
                {"raw": "<2", "comparator": "<", "value": "2", "unit": None},
            ),
        },
    )
    coverage = SourceCoverage(
        SourceRef("invented", "1"),
        "searched",
        {"scope": "selected_rows", "citation": "Invented sheet 1"},
        hit_count=1,
    )
    return SequenceEvidence(
        "invented-sheet", "ACD", None, (coverage,), (record,), (reading,), ()
    )


def review():
    """Keep both notes pinned to the original records, independent of list order."""
    assessment = AssessmentSet.from_json(ASSESSMENT.read_bytes())
    notes = [
        PoseObservation(
            run_id="saved-poses",
            token="input-1",
            binding_sha256="42e833651d39697d5a50c892a05a83158fca09b4bfaf642f366c130fa2fc5726",
            structure_index=3,
            chemical_state_index=0,
            source="Invented log, row 9",
            status="unevaluated",
            reason="No observation was made",
        ),
        PoseObservation(
            run_id="saved-poses",
            token="input-1",
            binding_sha256="988a16d656b62c549bb47a4042c8d6676052767d26cbb2c5b33834d2deb6f157",
            structure_index=3,
            chemical_state_index=0,
            source="Invented log, row 8",
            status="reported",
            regions=("A",),
        ),
    ]
    return review_candidate_evidence(
        assessment,
        lookups={"input-1": invented_lookup()},
        pose_observations=notes,
        include_proposal_details=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print the complete review")
    args = parser.parse_args()
    result = review()
    if args.json:
        print(json.dumps(result, indent=2, allow_nan=False))
        return

    print("Invented evidence")
    for row in result["candidates"]:
        lookup = row["sequence_evidence"]
        poses = row["runs"]["saved-poses"]["pose_context"]["poses"]
        sequence = row["sequence"] or "(missing sequence)"
        estimates = row["runs"]["saved"]["outputs"]
        score = estimates[0]["value"] if estimates else None
        print(
            row["token"],
            sequence,
            "· estimate",
            score if score is not None else "unavailable",
            "·",
            len(poses),
            "poses",
        )
        if lookup is not None:
            (obs,) = lookup["observations"]
            tag = obs["reported_specimen"]["chemistry"]["tag"]
            print(
                "  Source",
                obs["subject"]["locator"],
                "reported",
                obs["measurements"][0]["raw"],
                "for a sample with tag",
                tag,
            )
        for pose in poses:
            (note,) = pose["region_observations"]
            detail = (
                note["reason"]
                if note["regions"] is None
                else ", ".join(note["regions"])
            )
            print(
                "  Pose",
                pose["pose_index"],
                "declared",
                pose["declared_target"]["site"],
                "·",
                note["status"],
                "·",
                detail,
            )


if __name__ == "__main__":
    main()
