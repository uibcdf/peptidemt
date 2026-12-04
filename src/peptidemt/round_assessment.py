"""Execute, verify and combine evidence from explicit round assessments."""

from collections.abc import Mapping, Sequence
from dataclasses import replace
from hashlib import sha256

from ._data import mapping, nonempty_text
from .assessment_methods import AssessmentMethod, _method_fingerprint, assess
from .assessments import (
    AssessmentRun,
    AssessmentSet,
    _encoded_key,
    _pack,
    _pack_input,
    _pack_profile,
)
from .design_round import _action_at, _round_digest, _verified_action, verify_round
from .results import Provenance

__all__ = [
    "assess_round_action",
    "verify_round_assessment",
    "reuse_round_assessment",
    "reuse_round_assessments",
]


def assess_round_action(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    *,
    action_index: int,
    method: AssessmentMethod,
    execution,
    snapshot_id: str,
    run_id: str,
    reuse: tuple[bytes, str] | None = None,
) -> AssessmentSet:
    """Assess one verified occurrence or recover its pinned saved assessment.

    ``action_index`` is the zero-based position of an ``assess`` request.
    Supply an explicit method, execution settings and new snapshot/run IDs.
    The existing adapter owns its runtime and resource checks. The result
    retains the whole candidate pool and binds the run to the selected action.
    To recover a result, pass its saved JSON bytes and file SHA-256 as ``reuse``.
    Recovery checks the round, candidate pool, method and execution binding
    and makes no adapter call.
    """
    binding = _round_binding(
        (assessment_bytes, selection_bytes, requests_bytes, round_bytes),
        action_index,
    )
    if not isinstance(method, AssessmentMethod):
        raise TypeError("method must be a configured AssessmentMethod")
    source = AssessmentSet.from_json(assessment_bytes)
    _check_new_ids(source, snapshot_id, run_id)
    binding["method_fingerprint"] = method.fingerprint
    if reuse is not None:
        description = mapping(execution.describe())
        nonempty_text(description.get("route"), "execution route")
        binding["execution"] = description
        restored = _recover(*reuse, source, binding)
        if (
            restored.snapshot_id != snapshot_id
            or restored.runs[0].run_id != run_id
            or _encoded_key(restored.details["round_action"]) != _encoded_key(binding)
        ):
            raise ValueError(
                "Saved assessment differs from the verified round action or configuration"
            )
        return restored
    result = assess(
        source.inputs,
        tokens=(binding["token"],),
        method=method,
        execution=execution,
        snapshot_id=snapshot_id,
        run_id=run_id,
    )
    binding["execution"] = result.runs[0].details["assessment_request"]["execution"]
    return replace(result, details={**result.details, "round_action": binding})


def verify_round_assessment(
    assessment_bytes: bytes,
    selection_bytes: bytes,
    requests_bytes: bytes,
    round_bytes: bytes,
    result_bytes: bytes,
    *,
    result_sha256: str,
    action_index: int,
) -> AssessmentSet:
    """Recover a pinned result without constructing a provider or its configuration.

    Supply the original result-file digest and zero-based action index. This
    checks the verified round, candidate pool and internally recorded method
    and execution binding. It returns the saved assessment without dispatching
    an adapter. Use ``assess_round_action(..., reuse=...)`` to also compare the
    saved result with a caller-supplied method, execution settings and run IDs.
    """
    binding = _round_binding(
        (assessment_bytes, selection_bytes, requests_bytes, round_bytes), action_index
    )
    source = AssessmentSet.from_json(assessment_bytes)
    return _recover(result_bytes, result_sha256, source, binding)


def reuse_round_assessment(
    source_round: tuple[bytes, bytes, bytes, bytes],
    destination_round: tuple[bytes, bytes, bytes, bytes],
    result_bytes: bytes,
    *,
    result_sha256: str,
    action_index: int,
    destination_token: str,
    method_fingerprint: str,
    execution_description: Mapping,
    expected_view: Mapping | None,
    snapshot_id: str,
    run_id: str,
) -> AssessmentSet:
    """Carry a pinned assessment of one action into another candidate pool.

    Supply both rounds' four files in ``verify_round`` order, the original
    result-file digest, and the action index and destination token that
    declare continuity. Compare the intended method fingerprint, execution
    description and evaluated view with the saved run. The view uses its
    original provider-side identifiers. ``None`` means no recorded view.

    A changed method or execution description raises an error. A changed
    proposal or evaluated view leaves the destination unresolved and records
    the reason. An exact match retains the original native rows, failures,
    field-local status and provenance. The destination pool keeps its order.
    This operation reads saved data and makes no adapter calls.
    """
    binding = _round_binding(source_round, action_index)
    source = AssessmentSet.from_json(source_round[0])
    saved = _recover(result_bytes, result_sha256, source, binding)
    nonempty_text(method_fingerprint, "method_fingerprint")
    _check_reuse_configuration(
        saved.runs[0], method_fingerprint, mapping(execution_description)
    )
    view = None if expected_view is None else mapping(expected_view)

    draft = verify_round(*destination_round)
    destination = AssessmentSet.from_json(destination_round[0])
    for assessment in (source, saved, destination):
        _check_new_ids(assessment, snapshot_id, run_id)
    run = _carry_round_run(
        source,
        destination,
        _round_digest(draft),
        binding,
        saved,
        result_sha256=result_sha256,
        destination_token=destination_token,
        view=view,
        run_id=run_id,
    )
    return AssessmentSet(snapshot_id, destination.inputs, saved.profiles, (run,))


def reuse_round_assessments(
    source_round: tuple[bytes, bytes, bytes, bytes],
    destination_round: tuple[bytes, bytes, bytes, bytes],
    links: Sequence[Mapping],
    *,
    method_fingerprint: str,
    execution_description: Mapping,
    snapshot_id: str,
    run_id: str,
    destination_results: Sequence[Mapping] = (),
) -> AssessmentSet:
    """Carry several saved actions into one run on a verified destination pool.

    Each link supplies ``action_index``, ``destination_token``, ``result_bytes``,
    ``result_sha256`` and ``expected_view``. Supply at least one link. Source
    and destination occurrences must each be distinct. Each result must
    match the specified method and execution description. Rows that carry over
    must share one provider, bundle and evidence scope.

    To include newly assessed occurrences in the same run, supply saved
    actions from the destination round as ``destination_results``. Each
    supplies ``action_index``, ``result_bytes`` and ``result_sha256``. The
    same configuration and row compatibility checks apply. Each current
    occurrence must be distinct from the others and from all reuse links.

    Keep native values and views in destination order with separate origins
    and field outcomes. An operation failure stays local to its occurrence.
    Changed proposals or views remain unresolved. The result can be used
    by one selection check and makes no adapter calls.
    """
    if not isinstance(links, Sequence) or isinstance(links, (str, bytes)) or not links:
        raise ValueError("Supply a nonempty ordered sequence of reuse links")
    if not isinstance(destination_results, Sequence) or isinstance(
        destination_results, (str, bytes)
    ):
        raise ValueError("Supply an ordered sequence of destination results")
    nonempty_text(method_fingerprint, "method_fingerprint")
    execution = mapping(execution_description)
    source_draft = verify_round(*source_round)
    target_draft = verify_round(*destination_round)
    source_sha256, destination_sha256 = map(_round_digest, (source_draft, target_draft))
    source = AssessmentSet.from_json(source_round[0])
    destination = AssessmentSet.from_json(destination_round[0])
    for assessment in (source, destination):
        _check_new_ids(assessment, snapshot_id, run_id)

    carried = {}
    source_tokens = set()
    for link in links:
        if not isinstance(link, Mapping) or set(link) != {
            "action_index",
            "destination_token",
            "result_bytes",
            "result_sha256",
            "expected_view",
        }:
            raise ValueError(
                "Each reuse link needs its action, destination, result, digest and view"
            )
        index = link["action_index"]
        binding = _assessment_binding(
            _action_at(source_draft, index, "assess"), source_sha256, index
        )
        source_token = binding["token"]
        token = nonempty_text(link["destination_token"], "destination_token")
        if source_token in source_tokens or token in carried:
            raise ValueError(
                "Reuse links must identify distinct source and destination occurrences"
            )
        saved = _recover(link["result_bytes"], link["result_sha256"], source, binding)
        _check_new_ids(saved, snapshot_id, run_id)
        (original,) = saved.runs
        (profile,) = saved.profiles
        _check_reuse_configuration(original, method_fingerprint, execution)
        view = link["expected_view"]
        run = _carry_round_run(
            source,
            destination,
            destination_sha256,
            binding,
            saved,
            result_sha256=link["result_sha256"],
            destination_token=token,
            view=None if view is None else mapping(view),
            run_id=run_id,
        )
        source_tokens.add(source_token)
        carried[token] = (original, run)

    for result in destination_results:
        if not isinstance(result, Mapping) or set(result) != {
            "action_index",
            "result_bytes",
            "result_sha256",
        }:
            raise ValueError(
                "Each destination result needs its action, bytes and digest"
            )
        index = result["action_index"]
        binding = _assessment_binding(
            _action_at(target_draft, index, "assess"), destination_sha256, index
        )
        token = binding["token"]
        if token in carried:
            raise ValueError(
                "Destination results and reuse links must cover distinct occurrences"
            )
        saved = _recover(
            result["result_bytes"], result["result_sha256"], destination, binding
        )
        _check_new_ids(saved, snapshot_id, run_id)
        (original,) = saved.runs
        _check_reuse_configuration(original, method_fingerprint, execution)
        local = _remap_round_run(
            original,
            profile,
            token,
            token,
            run_id,
            {
                "round_assessment": {
                    "action": saved.details["round_action"],
                    "result_file_sha256": result["result_sha256"],
                    "result_snapshot_id": saved.snapshot_id,
                    "result_run_id": original.run_id,
                },
            },
        )
        carried[token] = (original, local)

    run = _merge_round_runs(destination, profile, carried, method_fingerprint, run_id)
    return AssessmentSet(snapshot_id, destination.inputs, (profile,), (run,))


def _check_reuse_configuration(run, method_fingerprint, execution):
    request = run.details["assessment_request"]
    if method_fingerprint != request["method_fingerprint"] or _encoded_key(
        execution
    ) != _encoded_key(request["execution"]):
        raise ValueError(
            "Intended method or execution differs from the saved assessment"
        )


def _carry_round_run(
    source,
    destination,
    destination_sha256,
    binding,
    saved,
    *,
    result_sha256,
    destination_token,
    view,
    run_id,
):
    (original,) = saved.runs
    (profile,) = saved.profiles
    nonempty_text(destination_token, "destination_token")
    current = next(
        (item for item in destination.inputs if item.token == destination_token), None
    )
    if current is None:
        raise ValueError("Destination token does not identify a round occurrence")
    previous = next(item for item in source.inputs if item.token == binding["token"])
    source_view = original.views.get(previous.token)

    issue = None
    if _encoded_key(_pack_input(previous)["proposal"]) != _encoded_key(
        _pack_input(current)["proposal"]
    ):
        issue = "linked_proposal_differs"
    elif _encoded_key(source_view) != _encoded_key(view):
        issue = "evaluated_view_differs"
    details = {
        "round_reuse": {
            "source_action": binding,
            "source_snapshot_id": source.snapshot_id,
            "result_file_sha256": result_sha256,
            "result_snapshot_id": saved.snapshot_id,
            "result_run_id": original.run_id,
            "destination_round_sha256": destination_sha256,
            "destination_snapshot_id": destination.snapshot_id,
            "destination_token": destination_token,
            "source_evaluated_view": source_view,
            "expected_view": view,
            "status": issue or "reused",
        },
        "source_run_details": original.details,
    }
    if issue is None:
        return _remap_round_run(
            original, profile, previous.token, destination_token, run_id, details
        )
    return AssessmentRun(
        run_id,
        profile.profile_id,
        (),
        original.provenance,
        requested_tokens=(),
        details=details,
    )


def _merge_round_runs(destination, profile, carried, method_fingerprint, run_id):
    rows, requested = [], []
    views, failures, statuses, links, current, origins = {}, {}, {}, {}, {}, {}
    provenance = None
    for item in destination.inputs:
        token = item.token
        if token not in carried:
            continue
        original, run = carried[token]
        if run.rows:
            identity = replace(run.provenance, details={})
            if provenance is not None and identity != provenance:
                raise ValueError(
                    "Saved rows have different provider, bundle or evidence scope"
                )
            provenance = identity
        rows.extend(run.rows)
        requested.extend(run.requested_tokens)
        views.update(run.views)
        failures.update(run.failures)
        if run.operation_failure:
            reason = "operation_failure:" + run.operation_failure
            if token in failures:
                reason += ";" + failures[token]
            failures[token] = reason
        statuses.update(run.details.get("output_status", {}))
        if "round_reuse" in run.details:
            links[token] = run.details["round_reuse"]
        else:
            current[token] = run.details["round_assessment"]
        origins[token] = {
            "provenance": _pack(original.provenance),
            "details": original.details,
            "operation_failure": original.operation_failure,
            "failures": original.failures,
        }
    if provenance is None:
        original, _ = next(iter(carried.values()))
        provider = original.details["assessment_request"]["method"]["provider"]
        provenance = Provenance(provider, method_fingerprint, "imported")
    return AssessmentRun(
        run_id,
        profile.profile_id,
        tuple(rows),
        provenance,
        views=views,
        failures=failures,
        requested_tokens=tuple(requested),
        details={
            "round_reuse_batch": links,
            "source_runs": origins,
            "output_status": statuses,
            **({"round_assessment_batch": current} if current else {}),
        },
    )


def _remap_round_run(run, profile, source_token, destination_token, run_id, details):
    statuses = run.details.get("output_status", {}) if profile.version == 2 else {}
    scoped_tokens = set(run.views) | set(run.failures) | set(statuses)
    scoped_tokens.update(row.token for row in run.rows)
    if scoped_tokens - {source_token}:
        raise ValueError("Saved result has evidence outside its assessment action")

    source_view = run.views.get(source_token)
    if (
        source_view
        and profile.id_field is not None
        and "provider_id" not in source_view
    ):
        # Bind the original implicit native ID before changing the occurrence token.
        source_view = {**source_view, "provider_id": source_token}
    if source_token in statuses:
        details = {
            **details,
            "output_status": {destination_token: statuses[source_token]},
        }
    return replace(
        run,
        run_id=run_id,
        rows=tuple(replace(row, token=destination_token) for row in run.rows),
        views={} if source_view is None else {destination_token: source_view},
        failures=(
            {destination_token: run.failures[source_token]}
            if source_token in run.failures
            else {}
        ),
        requested_tokens=(destination_token,) if run.requested_tokens else (),
        details=details,
    )


def _round_binding(sources, action_index):
    action, round_sha256 = _verified_action(sources, action_index, "assess")
    return _assessment_binding(action, round_sha256, action_index)


def _assessment_binding(action, round_sha256, action_index):
    return {
        "round_sha256": round_sha256,
        "index": action_index,
        "token": action["source_occurrence"]["token"],
        "action": action["action"],
        "reason": action["reason"],
    }


def _check_new_ids(source, snapshot_id, run_id):
    nonempty_text(snapshot_id, "snapshot_id")
    nonempty_text(run_id, "run_id")
    if snapshot_id == source.snapshot_id or any(
        run.run_id == run_id for run in source.runs
    ):
        raise ValueError("Use new snapshot and run IDs for the round assessment")


def _recover(raw, expected_sha256, source, binding):
    if sha256(raw).hexdigest() != expected_sha256:
        raise ValueError("Saved round assessment digest mismatch")
    restored = AssessmentSet.from_json(raw)
    if (
        len(restored.runs) != 1
        or len(restored.profiles) != 1
        or _encoded_key(tuple(_pack_input(item) for item in restored.inputs))
        != _encoded_key(tuple(_pack_input(item) for item in source.inputs))
    ):
        raise ValueError(
            "Saved assessment differs from the verified round candidate pool"
        )
    (run,) = restored.runs
    (profile,) = restored.profiles
    _check_new_ids(source, restored.snapshot_id, run.run_id)
    token = binding["token"]
    if run.profile_id != profile.profile_id or (
        run.requested_tokens != (token,)
        and not (run.requested_tokens == () and token in run.failures)
    ):
        raise ValueError(
            "Saved assessment differs from the verified round action scope"
        )
    request = run.details.get("assessment_request")
    if not isinstance(request, Mapping):
        raise ValueError("Saved run has no recorded assessment request")
    method = request.get("method")
    execution = request.get("execution")
    if (
        not isinstance(method, Mapping)
        or _encoded_key(method.get("profile")) != _encoded_key(_pack_profile(profile))
        or _method_fingerprint(method) != request.get("method_fingerprint")
        or not isinstance(execution, Mapping)
        or not isinstance(execution.get("route"), str)
        or not execution["route"]
    ):
        raise ValueError("Saved run request differs from the verified configuration")
    expected_binding = {
        **binding,
        "method_fingerprint": request["method_fingerprint"],
        "execution": execution,
    }
    if _encoded_key(restored.details.get("round_action")) != _encoded_key(
        expected_binding
    ):
        raise ValueError(
            "Saved assessment differs from the verified round action or configuration"
        )
    return restored
