"""Prepare explicit assessment or redesign requests from a verified selection."""

import argparse
from pathlib import Path

from peptidemt._data import load_json
from peptidemt.design_round import _draft_json, _verify_draft
from peptidemt.design_round import _prepare_draft as prepare_round


def verify_round(assessment_bytes, selection_bytes, requests_bytes, draft_bytes):
    """Verify the original checkout-only draft format against its sources."""
    stored = load_json(draft_bytes)
    return _verify_draft(
        stored, prepare_round(assessment_bytes, selection_bytes, requests_bytes)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assessment", type=Path, help="Saved AssessmentSet JSON")
    parser.add_argument("selection", type=Path, help="Saved SelectionReport JSON")
    parser.add_argument("requests", type=Path, help="Ordered action requests as JSON")
    parser.add_argument(
        "--verify-draft",
        type=Path,
        help="Verify a saved draft against the supplied sources",
    )
    args = parser.parse_args()
    try:
        sources = (
            args.assessment.read_bytes(),
            args.selection.read_bytes(),
            args.requests.read_bytes(),
        )
        if args.verify_draft is None:
            draft = prepare_round(*sources)
        else:
            draft = verify_round(*sources, args.verify_draft.read_bytes())
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(_draft_json(draft))


if __name__ == "__main__":
    main()
