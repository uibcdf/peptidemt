"""Private assessment CSV transport; source cells are never normalized."""

import csv
import io
from collections import Counter


def read_native_csv(text, required_fields):
    """Read original cells/findings without choosing ambiguous column values."""
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    header, records, findings, parse_failed = None, [], [], False
    try:
        header = next(reader, None)
        for cells in reader:
            records.append(tuple(cells))
    except csv.Error as exc:
        parse_failed = True
        findings.append(
            {
                "reason": "csv_parse_error",
                "physical_line": reader.line_num,
                "message": str(exc),
            }
        )
    if not header:
        findings.append({"reason": "missing_header"})
    names = Counter(header or ())
    for name in dict.fromkeys(header or ()):
        if not name:
            findings.append({"reason": "unnamed_column"})
        elif names[name] > 1:
            findings.append({"reason": "duplicate_column", "column": name})
    for name in required_fields:
        if name not in names:
            findings.append({"reason": "missing_column", "column": name})
    return header, records, findings, parse_failed, names


def named_values(header, cells, names):
    """Project uniquely named present cells; raw records remain authoritative."""
    return {
        name: cells[index]
        for index, name in enumerate(header or ())
        if name and names[name] == 1 and index < len(cells)
    }
