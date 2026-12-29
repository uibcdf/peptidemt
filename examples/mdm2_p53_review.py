"""Reopen one fixed literature review offline. Run this file to print the notes."""

import json
from hashlib import sha256
from pathlib import Path

from peptidemt import AssessmentSet, SequenceRecord, prepare_sequences

SHEET = "mdm2_cpp_pilot_2026_12_26.json"
SHEET_SHA256 = "96f051b2fde31a454826ab3a2b567f1474fddb28053e8c82b08b9f44a0c6c538"
PILOT_SHA256 = "abae3790078de3351ff720476c06addfe1e67d05ff9380b798769f61eddfb5e4"

# Reading notes from the feasibility review. Keys identify figures in this sheet only.
_FIGURES = {
    ("Chang", "1A"): "Competition with MDM2(1–138). Keep Ki separate from KD.",
    ("Chang", "1B"): "This Biacore panel supplies no paired KD for the control.",
    ("Li", "4B"): (
        "The reporter uses a transcriptionally inactive p53 fusion. "
        "Its timing differs from the Wachter experiment."
    ),
    ("Wachter", "2d"): "The intact parent’s location remains unknown.",
    ("Wachter", "2g"): "No disruption leaves the question of cell entry open.",
    ("Wachter", "2f"): "This control tests an unrelated interaction.",
    ("Wachter", "2i"): "This control tests an unrelated interaction.",
    ("Chang", "3A"): "Both labelled specimens gave a signal in this cell line.",
    ("Wachter", "3d-e"): (
        "The cells differ from Fig. 2. The original review could not check "
        "the specimen assignments against Supplementary Table 1."
    ),
}
_STRUCTURES = {
    "1YCR": "The bound fragment belongs to the reference partner.",
    "4N5T": "Both receptor identity and species differ from human MDM2.",
    "3V3B": "The ligand differs from both parents in this review.",
}


def read_review(raw: bytes) -> AssessmentSet:
    """Reproduce the pilot identity and return a distinct copy with reading notes."""
    if sha256(raw).hexdigest() != SHEET_SHA256:
        raise ValueError(f"Expected the original bytes of {SHEET}")
    sheet = json.loads(raw)
    parents = sheet["candidates"]
    inputs = prepare_sequences(
        SequenceRecord(
            sequence=None,
            header=row["name"],
            source=sheet["sources"]["Chang"],
            chemistry={"reported": row["chemistry"]},
            context={"role": row["role"]},
        )
        for row in parents
    )
    pilot = AssessmentSet(
        "mdm2-cpp-review-2026-12-26",
        inputs,
        details={"sheet": SHEET, "sheet_sha256": SHEET_SHA256},
    )
    if sha256(pilot.to_json().encode()).hexdigest() != PILOT_SHA256:
        raise ValueError("The reconstructed assessment differs from the original pilot")

    def note(row):
        source, panel = row["source"], row["panel"]
        return {
            **row,
            "url": sheet["sources"][source],
            "reading": _FIGURES[source, panel],
        }

    return AssessmentSet(
        "mdm2-p53-reading-2026-12-27",
        pilot.inputs,
        details={
            **pilot.details,
            "pilot_assessment_sha256": PILOT_SHA256,
            "scope": sheet["scope"],
            "unresolved": (
                "A shared name leaves cross-study chemistry and batch identity open.",
                "The location of each intact parent in the reporter cells remains open.",
                "None of these structures places either parent on human MDM2.",
            ),
            "parent_notes": {
                item.token: [note(row) for row in parent["observations"]]
                for item, parent in zip(pilot.inputs, parents, strict=True)
            },
            "separate_specimens": [note(row) for row in sheet["separate_specimens"]],
            "structures": [
                {
                    **row,
                    "url": f"https://www.rcsb.org/structure/{row['entry']}",
                    "reading": _STRUCTURES[row["entry"]],
                }
                for row in sheet["structures"]
            ],
        },
    )


def load_review() -> AssessmentSet:
    """Find the sheet next to the downloaded example or in the checkout."""
    here = Path(__file__).resolve().parent
    path = here / SHEET
    if not path.exists():
        path = here.parent / "devguide" / "evidence" / SHEET
    return read_review(path.read_bytes())


if __name__ == "__main__":
    review = load_review()
    print(review.details["scope"])
    for item in review.inputs:
        print(f"\n{item.proposal.header} · {item.proposal.context['role']}")
        print(item.proposal.chemistry["reported"])
        for row in review.details["parent_notes"][item.token]:
            print(f"  {row['source']} Fig. {row['panel']} · {row['url']}")
            print(f"  {row['endpoint']} — {row['reported']}")
            print(f"  {row['reading']}")
    print("\nLabelled specimens · observations stay with the measured material")
    for row in review.details["separate_specimens"]:
        print(f"  {row['source']} Fig. {row['panel']} · {row['url']}")
        print(f"  {row['name']} · {row['context']} — {row['reported']}")
        if "related_control" in row:
            print(f"  Related control only · {row['related_control']}")
        print(f"  {row['reading']}")
    print("\nStructural references")
    for row in review.details["structures"]:
        print(
            f"  {row['entry']} v{row['version']} · {row['receptor']} · {row['ligand']}"
        )
        print(f"  {row['url']}")
        print(f"  {row['reading']}")
    print("\nUnresolved in these sources")
    for gap in review.details["unresolved"]:
        print(f"  {gap}")
