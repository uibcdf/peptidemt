"""Configured functional methods and explicit adapters, independent of engines."""

import hashlib
import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field, fields, replace
from typing import Protocol
from uuid import uuid4

from smonitor import signal
from smonitor.integrations import register_provider

from ._data import encode, mapping, nonempty_text
from ._diagnostics import PACKAGE_ROOT
from .assessments import AssessmentProfile, AssessmentRun, AssessmentSet, _input_issues
from .inputs import InputRecord, prepare_sequences
from .results import Provenance

register_provider(PACKAGE_ROOT, provider="peptidemt")


class AssessmentAdapter(Protocol):
    """Explicit trusted code, never discovered or reconstructed from saved data.

    Implementations validate their execution settings, use only requested_tokens,
    preserve actual views and return one AssessmentRun. An invocation is not
    necessarily one native evaluation. Record observed branches and calls in
    run details, including failures; do not infer scientific applicability.
    """

    def execute(self, request, execution) -> AssessmentRun: ...


@dataclass(frozen=True)
class AssessmentExecution:
    """Route-specific settings for user adapters; the adapter validates its keys."""

    route: str
    settings: Mapping = field(default_factory=dict)

    def __post_init__(self):
        nonempty_text(self.route, "execution route")
        object.__setattr__(self, "settings", mapping(self.settings))

    def describe(self):
        return mapping({"route": self.route, "settings": self.settings})


@dataclass(frozen=True)
class AssessmentMethod:
    """Inspectable scientific configuration with an explicitly supplied adapter.

    Construction/description never invoke the adapter. The adapter ID is a
    declaration; fingerprinting configuration is not software certification.
    Saved results contain description data, never the executable adapter.
    """

    method_id: str
    provider: str
    profile: AssessmentProfile
    adapter: AssessmentAdapter = field(repr=False, compare=False)
    adapter_id: str = "user-supplied"
    configuration: Mapping = field(default_factory=dict)
    capabilities: Mapping = field(default_factory=dict)

    def __post_init__(self):
        for name in ("method_id", "provider", "adapter_id"):
            nonempty_text(getattr(self, name), name)
        if not isinstance(self.profile, AssessmentProfile):
            raise TypeError("profile must be AssessmentProfile")
        if not callable(getattr(self.adapter, "execute", None)):
            raise TypeError("adapter must implement execute(request, execution)")
        for name in ("configuration", "capabilities"):
            object.__setattr__(self, name, mapping(getattr(self, name)))

    def describe(self):
        profile = {f.name: getattr(self.profile, f.name) for f in fields(self.profile)}
        profile["outputs"] = tuple(
            {f.name: getattr(o, f.name) for f in fields(o)}
            for o in self.profile.outputs
        )
        return mapping(
            {
                "method_id": self.method_id,
                "provider": self.provider,
                "adapter_id": self.adapter_id,
                "profile": profile,
                "configuration": self.configuration,
                "capabilities": self.capabilities,
            }
        )

    @property
    def fingerprint(self):
        return _method_fingerprint(self.describe())


def _method_fingerprint(description):
    payload = json.dumps(encode(description), sort_keys=True).encode("utf-8")
    return "sha256:" + hashlib.sha256(payload).hexdigest()


@dataclass(frozen=True)
class AssessmentRequest:
    """Complete occurrence pool plus the exact subset admissible for this method."""

    snapshot_id: str
    run_id: str
    method: AssessmentMethod
    inputs: tuple[InputRecord, ...]
    views: Mapping
    requested_tokens: tuple[str, ...]
    failures: Mapping
    context: Mapping


@signal(tags=["assessment"])
def assess(
    inputs,
    *,
    method,
    execution,
    views=None,
    context=None,
    snapshot_id=None,
    run_id=None,
    tokens=None,
):
    """Assess with one configured method, keeping all original occurrences.

    Missing IDs are bookkeeping only. Context is retained as requested context;
    only the adapter can record which fields the method actually used. A direct
    unchanged sequence view is recorded by default. No global AMP gates, model
    selection, normalization, fitting, retry or scientific cutoff is applied.
    ``tokens`` optionally restricts assessment to specified occurrence tokens
    while retaining the complete input pool and its original order. Explicit
    views must belong to that scope.
    Exceptions from explicit user adapter code become scoped operation failures;
    interrupts propagate. Existing legacy assessment/selection APIs are unchanged.
    """
    if not isinstance(method, AssessmentMethod):
        raise TypeError("method must be a configured AssessmentMethod")
    description = mapping(execution.describe())
    nonempty_text(description.get("route"), "execution route")
    snapshot_id = (
        snapshot_id if snapshot_id is not None else "assessment-" + uuid4().hex
    )
    run_id = run_id if run_id is not None else "run-" + uuid4().hex
    nonempty_text(snapshot_id, "snapshot_id")
    nonempty_text(run_id, "run_id")
    if isinstance(inputs, (str, bytes, Mapping)):
        raise TypeError("inputs must be a collection of peptide occurrences")
    items = tuple(inputs)
    if not all(isinstance(item, InputRecord) for item in items):
        items = prepare_sequences(items)
    scope = {item.token for item in items}
    if tokens is not None:
        if not isinstance(tokens, Sequence) or isinstance(tokens, (str, bytes)):
            raise TypeError("tokens must be a sequence of occurrence tokens")
        selected = {nonempty_text(token, "occurrence token") for token in tokens}
        if len(selected) != len(tokens) or not selected <= scope:
            raise ValueError(
                "tokens must identify distinct occurrences in the input pool"
            )
        scope = selected
    actual_views = mapping(
        views
        if views is not None
        else {
            item.token: {"sequence": item.proposal.sequence, "provider_id": item.token}
            for item in items
            if item.token in scope
        }
    )
    if tokens is not None and set(actual_views) - scope:
        raise ValueError("Evaluated views extend beyond the selected occurrence scope")
    requested_context = mapping({} if context is None else context)
    empty = AssessmentRun(
        run_id,
        method.profile.profile_id,
        (),
        Provenance(method.provider, method.fingerprint, "imported"),
        views=actual_views,
        requested_tokens=(),
        details={"execution_started": False, "retries": 0},
    )
    result = AssessmentSet(snapshot_id, items, (method.profile,), (empty,))
    if method.profile.version not in (1, 2):
        raise ValueError("Cannot execute an unsupported profile version")
    failures = {}
    for item in items:
        if item.token not in scope:
            continue
        if item.token not in actual_views:
            failures[item.token] = "missing_evaluated_view"
        else:
            issues = _input_issues(method.profile, item, actual_views[item.token])
            if issues:
                failures[item.token] = ";".join(issues)
    requested = tuple(
        item.token
        for item in items
        if item.token in scope and item.token not in failures
    )
    request = AssessmentRequest(
        snapshot_id,
        run_id,
        method,
        items,
        actual_views,
        requested,
        mapping(failures),
        requested_context,
    )
    run = replace(empty, failures=failures, requested_tokens=requested)
    if requested:
        try:
            run = method.adapter.execute(request, execution)
            if (
                not isinstance(run, AssessmentRun)
                or run.run_id != run_id
                or run.profile_id != method.profile.profile_id
                or run.requested_tokens != requested
            ):
                raise ValueError("Adapter returned a mismatched run or request scope")
            run = replace(run, failures={**run.failures, **failures})
            # Validate unknown view/failure references before accepting the run.
            replace(result, runs=(run,))
        except Exception as error:
            from ._diagnostics import AssessmentFailureWarning, bundle

            run = replace(
                empty,
                failures=failures,
                requested_tokens=requested,
                operation_failure="adapter_failure",
                details={
                    "cause_type": type(error).__name__,
                    "execution_started": "unknown",
                    "retries": 0,
                },
            )
            diagnostic = AssessmentFailureWarning(
                stage="adapter", cause_type=type(error).__name__
            )
            try:
                bundle.warn(diagnostic)
            except Warning:
                pass
    if run.operation_failure and run.operation_failure != "adapter_failure":
        from ._diagnostics import AssessmentFailureWarning, bundle

        try:
            bundle.warn(
                AssessmentFailureWarning(
                    stage=run.operation_failure,
                    cause_type=run.details.get("failure_type") or "OperationFailure",
                )
            )
        except Warning:
            pass
    run = replace(
        run,
        details={
            **run.details,
            "assessment_request": {
                "method": method.describe(),
                "method_fingerprint": method.fingerprint,
                "execution": description,
                "requested_context": requested_context,
                "requested_views": actual_views,
                "bookkeeping_only_ids": True,
            },
        },
    )
    return replace(result, runs=(run,))
