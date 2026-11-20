"""Receive saved native PerseuCPP data without importing or executing its engine."""

import csv
import math
from collections import Counter
from collections.abc import Mapping
from dataclasses import replace

from ._assessment_csv import named_values, read_native_csv
from ._data import nonempty_text
from .assessment_profiles import perseucpp_assessment_profile
from .assessments import AssessmentRun, AssessmentSet
from .results import ProviderRow

_FIELDS = ("seq", "prob_cpp", "Classification_cpp", "prob_eff", "Classification_eff")
_EFFICIENCY_FIELDS = {"uptake_score": "prob_eff", "uptake_label": "Classification_eff"}


def _correspondence(row_tokens, tokens):
    if not isinstance(row_tokens, Mapping):
        raise TypeError(
            "row_tokens must map zero-based CSV record indices to occurrence tokens"
        )
    declared = {}
    for index, targets in row_tokens.items():
        if type(index) is not int or index < 0:
            raise ValueError("row_tokens indices must be nonnegative integers")
        if isinstance(targets, (str, bytes)):
            raise TypeError("Each row_tokens entry must be a collection of tokens")
        targets = tuple(targets)
        if not targets or len(set(targets)) != len(targets):
            raise ValueError("Each mapped row needs distinct occurrence tokens")
        for token in targets:
            nonempty_text(token, "occurrence token")
            if token not in tokens:
                raise ValueError("row_tokens references an unknown occurrence")
        declared[index] = targets
    return declared


def _negative_branch(values):
    if values.get("Classification_cpp") != "0":
        return False
    try:
        score = float(values["prob_cpp"])
    except (KeyError, ValueError, TypeError):
        return False
    return math.isfinite(score) and 0 <= score < 0.5


def import_perseucpp_assessments(
    csv_text,
    inputs,
    *,
    snapshot_id,
    run_id,
    provenance,
    views,
    row_tokens,
    requested_tokens=None,
    failures=None,
    operation_failure=None,
    details=None,
):
    """Receive saved CSV with explicit native-record/occurrence correspondence.

    ``row_tokens`` maps zero-based *data record* indices to nonempty collections
    of input tokens. Blank records count toward these indices. Fan-out is an
    explicit declaration that one native view represents several occurrences,
    not additional prediction evidence. No automatic sequence/position/ID join
    or input view is inferred from the returned rows. ``views`` independently
    declares the evaluated representation for each occurrence.

    Exact CSV, all decoded cells and the declared/projected mapping remain in
    reserved ``perseucpp_csv`` details. Unassigned records receive unmatched
    tokens; duplicate/ambiguous columns and rows are retained rather than chosen.
    The known native negative branch supplies conditional absence only when its
    score and label agree. An unexpected efficiency value in that branch is
    retained and marked failed. Missing positive-branch efficiency does not
    invent Low, a failure cause, or proof that an efficiency model was executed.

    Preserve a partial efficiency failure through field-local ``output_status``
    in ``details`` (common profile v2), retaining completed CPP fields. A caller's
    ``operation_failure`` deliberately applies to every field. Explicit statuses
    take precedence over derived conditional annotations. This function performs
    no file/model/network access, grants no scientific admission and generates
    no new scientific operation/attribution on saved-result receiving.
    """
    if not isinstance(csv_text, str):
        raise TypeError("csv_text must be text")
    profile = perseucpp_assessment_profile()
    initial = AssessmentRun(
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
    result = AssessmentSet(snapshot_id, inputs, (profile,), (initial,))
    if "perseucpp_csv" in initial.details:
        raise ValueError("perseucpp_csv is reserved for original transport data")
    tokens = {item.token for item in result.inputs}
    declared = _correspondence(row_tokens, tokens)
    header, records, findings, parse_failed, names = read_native_csv(csv_text, _FIELDS)
    failure = initial.operation_failure
    if parse_failed:
        failure = failure or "perseucpp_csv_parse_error"
    if not header:
        failure = failure or "perseucpp_csv_missing_header"
    for index in declared:
        if index >= len(records):
            findings.append({"reason": "mapped_record_absent", "record_index": index})

    rows, row_indices = [], []
    failures = dict(initial.failures)
    for index, cells in enumerate(records):
        if not cells:
            findings.append({"reason": "blank_record", "record_index": index})
            continue
        values = named_values(header, cells, names)
        targets = declared.get(index)
        if targets is None:
            token = f"perseucpp-unmatched-{index}"
            while token in tokens:
                token += "_"
            targets = (token,)
            findings.append({"reason": "unmapped_native_record", "record_index": index})
        width_bad = len(cells) != len(header or ())
        if width_bad:
            findings.append(
                {
                    "reason": "row_width_mismatch",
                    "record_index": index,
                    "expected": len(header or ()),
                    "observed": len(cells),
                }
            )
        for token in targets:
            if width_bad and token in tokens:
                failures.setdefault(token, "perseucpp_csv_row_width")
            rows.append(ProviderRow(token, values))
            row_indices.append(index)

    counts = Counter(row.token for row in rows)
    statuses = {
        token: dict(fields)
        for token, fields in initial.details.get("output_status", {}).items()
    }
    for row, index in zip(rows, row_indices, strict=True):
        if (
            row.token not in tokens
            or counts[row.token] != 1
            or not _negative_branch(row.values)
        ):
            continue
        for key, native_field in _EFFICIENCY_FIELDS.items():
            if key in statuses.get(row.token, {}):
                continue
            absent = row.values.get(native_field) in (
                (None, "", "-") if key == "uptake_label" else (None, "")
            )
            status = "condition_not_met" if absent else "failed"
            reason = (
                "Native CPP-negative branch; conditional receiving annotation, not execution evidence"
                if absent
                else "Efficiency value contradicts the native CPP-negative branch"
            )
            statuses.setdefault(row.token, {})[key] = {
                "status": status,
                "reason": reason,
            }
            if not absent:
                findings.append(
                    {
                        "reason": "unexpected_conditional_output",
                        "record_index": index,
                        "token": row.token,
                        "output_key": key,
                    }
                )

    transport = {
        "format": "perseucpp-native-results-csv@1",
        "csv_text": csv_text,
        "header": None if header is None else tuple(header),
        "records": tuple(records),
        "declared_row_tokens": tuple(
            {"record_index": i, "tokens": declared[i]} for i in sorted(declared)
        ),
        "projected_record_indices": tuple(row_indices),
        "findings": tuple(findings),
        "field_size_limit": csv.field_size_limit(),
        "correspondence_scope": "Caller-declared native record to input occurrences; no new model evaluation",
    }
    run = replace(
        initial,
        rows=tuple(rows),
        failures=failures,
        operation_failure=failure,
        details={
            **initial.details,
            "output_status": statuses,
            "perseucpp_csv": transport,
        },
    )
    return replace(result, runs=(run,))


def perseucpp_method(
    adapter=None, *, bundle=None, configuration=None, adapter_id="user-supplied"
):
    """Configure the native profile with an explicit trusted existing adapter.

    Construction/inspection never invoke it or discover/load an engine. This
    factory accepts an explicit adapter or keyword-only native ``bundle`` for the
    built-in isolated CPU route. Neither construction nor resource declaration
    supplies execution authority, installation or scientific qualification.
    """
    if bundle is not None:
        if (
            adapter is not None
            or configuration is not None
            or adapter_id != "user-supplied"
        ):
            raise ValueError(
                "Native bundle and user adapter configuration are separate routes"
            )
        from .perseucpp import _native_method

        return _native_method(bundle)
    from .assessment_methods import AssessmentMethod

    return AssessmentMethod(
        "perseucpp:cpp-and-conditional-efficiency",
        "PerseuCPP",
        perseucpp_assessment_profile(),
        adapter,
        adapter_id=adapter_id,
        configuration={} if configuration is None else configuration,
        capabilities={
            "outputs": ("cpp_score", "cpp_label", "uptake_score", "uptake_label"),
            "context_inputs": (),
            "qualification": "caller-declared",
            "adapter_route": "explicit trusted user adapter; no built-in live worker",
        },
    )
