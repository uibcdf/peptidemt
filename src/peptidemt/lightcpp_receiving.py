"""Receive saved LightCPPgen CSV data; never imports or executes its provider."""

import csv
from dataclasses import replace

from ._assessment_csv import named_values, read_native_csv
from ._data import nonempty_text
from .assessment_profiles import lightcpp_assessment_profile
from .assessments import AssessmentRun, AssessmentSet
from .results import ProviderRow

_FIELDS = ("id", "sequence", "length", "penetration_score", "anomaly_score")


def import_lightcpp_assessments(
    csv_text,
    inputs,
    *,
    snapshot_id,
    run_id,
    provenance,
    views,
    requested_tokens=None,
    failures=None,
    operation_failure=None,
    details=None,
):
    """Receive native ``score --no-anomaly`` CSV text into common assessments.

    ``inputs`` contains the complete ordered InputRecord occurrences. ``views``
    declares evaluated representations; each provider ID is the view's
    ``provider_id``, or the input token when omitted. IDs must be unique across
    input occurrences. Rows are never joined by sequence or position. Unknown
    IDs receive collision-free unmatched tokens and remain in original order.

    Exact CSV text, headers, decoded records and transport findings are retained
    under the reserved run-details key ``lightcpp_csv``. Unique columns retain
    their original strings, including extra columns. Duplicate/unnamed columns
    are not arbitrarily projected into ProviderRow.values. Common profile checks
    provide typed views without replacing originals or inferring probability
    calibration. A short/long row is a recorded token-scoped transport failure;
    a parse error or absent header is an operation failure. Explicit caller
    failures are preserved, including unsupported execution that returned zero.

    This data-only operation does not detect concealed execution failures or
    certify provider identity, chemistry, applicability or scientific admission.
    It performs no file/network/model access or native preprocessing. A new live
    execution API and prediction authority are separate from saved-data import.
    """
    if not isinstance(csv_text, str):
        raise TypeError("csv_text must be text")
    profile = lightcpp_assessment_profile()
    initial_run = AssessmentRun(
        run_id,
        profile.profile_id,
        (),
        provenance,
        views=views,
        failures={} if failures is None else failures,
        operation_failure=operation_failure,
        requested_tokens=requested_tokens,
        details={} if details is None else details,
    )
    result = AssessmentSet(snapshot_id, inputs, (profile,), (initial_run,))
    if "lightcpp_csv" in initial_run.details:
        raise ValueError("lightcpp_csv is reserved for original transport data")

    by_provider_id = {}
    tokens = {item.token for item in result.inputs}
    for item in result.inputs:
        view = initial_run.views.get(item.token, {})
        provider_id = view.get("provider_id", item.token)
        nonempty_text(provider_id, "provider_id")
        if provider_id in by_provider_id:
            raise ValueError("Provider IDs must identify distinct input occurrences")
        by_provider_id[provider_id] = item.token

    header, records, findings, parse_failed, names = read_native_csv(csv_text, _FIELDS)
    operation_failure = initial_run.operation_failure
    if parse_failed:
        operation_failure = operation_failure or "lightcpp_csv_parse_error"
    if not header:
        operation_failure = operation_failure or "lightcpp_csv_missing_header"

    rows = []
    row_record_indices = []
    failures = dict(initial_run.failures)
    for record_index, cells in enumerate(records):
        if not cells:
            findings.append({"reason": "blank_record", "record_index": record_index})
            continue
        values = named_values(header, cells, names)
        token = by_provider_id.get(values.get("id"))
        if token is None:
            token = f"lightcpp-unmatched-{record_index}"
            while token in tokens:
                token += "_"
            findings.append(
                {
                    "reason": "unmatched_provider_id",
                    "record_index": record_index,
                    "provider_id": values.get("id"),
                }
            )
        if len(cells) != len(header or ()):
            findings.append(
                {
                    "reason": "row_width_mismatch",
                    "record_index": record_index,
                    "expected": len(header or ()),
                    "observed": len(cells),
                }
            )
            if token in tokens:
                failures.setdefault(token, "lightcpp_csv_row_width")
        rows.append(ProviderRow(token, values))
        row_record_indices.append(record_index)

    transport = {
        "format": "lightcppgen-score-csv@1",
        "csv_text": csv_text,
        "header": None if header is None else tuple(header),
        "records": tuple(records),
        "row_record_indices": tuple(row_record_indices),
        "findings": tuple(findings),
        "field_size_limit": csv.field_size_limit(),
    }
    received_run = replace(
        initial_run,
        rows=tuple(rows),
        failures=failures,
        operation_failure=operation_failure,
        details={**initial_run.details, "lightcpp_csv": transport},
    )
    return replace(result, runs=(received_run,))
