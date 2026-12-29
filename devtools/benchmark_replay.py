"""Check saved benchmark reports against freshly computed local data."""

import json

from peptidemt._data import load_json


def verify_report(raw: bytes, report: dict, *, kind: str) -> None:
    """Check all JSON fields and types, ignoring only formatting and key order.

    Report changed top-level fields from the trusted result. Never print
    extra field names or values from the supplied report.
    """
    if not isinstance(raw, bytes):
        raise TypeError("Supply saved report bytes")
    try:
        saved = load_json(raw)
    except ValueError as exc:
        if str(exc).startswith("Duplicate JSON key:"):
            raise ValueError("Duplicate JSON key in saved report") from None
        raise ValueError("Invalid JSON in saved report") from None
    if not isinstance(saved, dict):
        raise ValueError(f"Expected a JSON {kind} object")

    # Compare typed JSON so a boolean or floating value cannot stand in for a count.
    def canonical(value):
        return json.dumps(value, sort_keys=True, allow_nan=False)

    changes = [
        key
        for key, value in report.items()
        if key not in saved or canonical(saved[key]) != canonical(value)
    ]
    if saved.keys() - report.keys():
        changes.append("unexpected fields")
    if changes:
        raise ValueError(
            f"Saved report differs from the recomputed {kind} ({', '.join(changes)})"
        )
