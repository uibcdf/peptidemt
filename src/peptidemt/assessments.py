"""Detached, extensible assessment receiving; never executes a scientific provider."""

import json
import math
import operator
from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field, fields
from hashlib import sha256

from ._data import decode, encode, freeze, load_json, mapping, nonempty_text
from .inputs import InputRecord, SequenceRecord
from .results import Provenance, ProviderRow


def _unique(items, attribute, name):
    keys = [getattr(item, attribute) for item in items]
    if len(set(keys)) != len(keys):
        raise ValueError(f"Duplicate {name}")


def _number(value):
    return type(value) is int or (type(value) is float and math.isfinite(value))


def _same(left, right):
    return type(left) is type(right) and left == right


@dataclass(frozen=True)
class OutputDefinition:
    """Declared output meaning/checks, not proof of empirical model applicability.

    Unknown kinds can be retained, but their values cannot pass receiving checks.
    Numeric text conversion is explicit and never replaces the original field.
    """

    key: str
    native_field: str
    meaning: str
    kind: str = "number"
    minimum: float | None = None
    maximum: float | None = None
    allowed_values: tuple = ()
    missing_values: tuple = (None,)
    numeric_text: bool = False
    expected_missing: bool = False
    bindings: tuple = ()
    details: Mapping = field(default_factory=dict)

    def __post_init__(self):
        for name in ("key", "native_field", "meaning", "kind"):
            nonempty_text(getattr(self, name), name)
        if (
            type(self.numeric_text) is not bool
            or type(self.expected_missing) is not bool
        ):
            raise TypeError("numeric_text and expected_missing must be bool")
        for name in ("minimum", "maximum"):
            value = getattr(self, name)
            if value is not None and not _number(value):
                raise ValueError(f"{name} must be a finite number or None")
        if (
            self.minimum is not None
            and self.maximum is not None
            and self.minimum > self.maximum
        ):
            raise ValueError("minimum exceeds maximum")
        for name in ("allowed_values", "missing_values", "bindings"):
            object.__setattr__(self, name, freeze(tuple(getattr(self, name))))
        for binding in self.bindings:
            if not isinstance(binding, Mapping):
                raise TypeError("Each binding must be a mapping")
            nonempty_text(binding.get("concept"), "binding concept")
        object.__setattr__(self, "details", mapping(self.details))


@dataclass(frozen=True)
class AssessmentProfile:
    """Portable declarative checks; no callbacks, engine imports or discovery.

    The profile's ID/definitions are assertions retained for audit, not certified
    provider identity. Unknown versions are preserved without running their checks.
    """

    profile_id: str
    outputs: tuple[OutputDefinition, ...]
    version: int = 1
    sequence_field: str | None = None
    id_field: str | None = None
    length_field: str | None = None
    length_numeric_text: bool = False
    input_contract: Mapping = field(default_factory=dict)
    label_checks: tuple = ()
    details: Mapping = field(default_factory=dict)

    def __post_init__(self):
        nonempty_text(self.profile_id, "profile_id")
        if type(self.version) is not int or self.version < 1:
            raise ValueError("Profile version must be a positive integer")
        if type(self.length_numeric_text) is not bool:
            raise TypeError("length_numeric_text must be bool")
        for name in ("sequence_field", "id_field", "length_field"):
            if getattr(self, name) is not None:
                nonempty_text(getattr(self, name), name)
        outputs = tuple(self.outputs)
        if any(not isinstance(item, OutputDefinition) for item in outputs):
            raise TypeError("outputs must contain OutputDefinition objects")
        _unique(outputs, "key", "output key")
        object.__setattr__(self, "outputs", outputs)
        object.__setattr__(self, "input_contract", mapping(self.input_contract))
        object.__setattr__(self, "details", mapping(self.details))
        checks = freeze(tuple(self.label_checks))
        for check in checks:
            if not isinstance(check, Mapping) or set(check) != (
                {
                    "score",
                    "label",
                    "threshold",
                    "positive",
                    "negative",
                }
                | ({"operator"} if self.version == 2 else set())
            ):
                raise ValueError("Malformed label check")
            if self.version == 2 and check["operator"] not in (">", ">=", "<", "<="):
                raise ValueError("Unsupported label comparison")
            for name in ("score", "label"):
                nonempty_text(check[name], name)
            if not _number(check["threshold"]):
                raise ValueError("Label threshold must be finite")
        object.__setattr__(self, "label_checks", checks)


@dataclass(frozen=True)
class AssessmentRun:
    """One attributed operation's original rows and explicitly declared views.

    Views are metadata, not a molecular parser or verified chemical equivalence.
    Failures are token-scoped; operation_failure applies to all returned values.
    """

    run_id: str
    profile_id: str
    rows: tuple[ProviderRow, ...]
    provenance: Provenance
    views: Mapping = field(default_factory=dict)
    failures: Mapping = field(default_factory=dict)
    operation_failure: str | None = None
    requested_tokens: tuple[str, ...] | None = None
    details: Mapping = field(default_factory=dict)

    def __post_init__(self):
        nonempty_text(self.run_id, "run_id")
        nonempty_text(self.profile_id, "profile_id")
        if not isinstance(self.provenance, Provenance):
            raise TypeError("provenance must be Provenance")
        rows = tuple(self.rows)
        if any(not isinstance(row, ProviderRow) for row in rows):
            raise TypeError("rows must contain ProviderRow objects")
        object.__setattr__(self, "rows", rows)
        for name in ("views", "failures", "details"):
            object.__setattr__(self, name, mapping(getattr(self, name)))
        for view in self.views.values():
            if not isinstance(view, Mapping):
                raise TypeError("Each evaluated view must be a mapping")
            if "sequence" in view and view["sequence"] is not None:
                if not isinstance(view["sequence"], str):
                    raise TypeError("View sequence must be text or None")
        for reason in self.failures.values():
            nonempty_text(reason, "failure reason")
        if self.operation_failure is not None:
            nonempty_text(self.operation_failure, "operation_failure")
        if self.requested_tokens is not None:
            tokens = tuple(self.requested_tokens)
            for token in tokens:
                nonempty_text(token, "requested token")
            if len(set(tokens)) != len(tokens):
                raise ValueError("Duplicate requested token")
            object.__setattr__(self, "requested_tokens", tokens)


@dataclass(frozen=True)
class AssessmentValue:
    """Field-level receiving result, not biological activity or action eligibility."""

    run_id: str
    token: str
    row_index: int
    output_key: str
    present: bool
    available: bool
    native_value: object
    value: object
    issues: tuple[str, ...]
    status: str | None = None
    status_reason: str | None = None

    @property
    def passes_checks(self):
        """Meets the declared receiving checks; no scientific qualification implied."""
        return self.available and not self.issues


def _input_issues(profile, item, view):
    reasons = []
    rules = profile.input_contract
    known = {
        "alphabet",
        "min_length",
        "max_length_exclusive",
        "reject_prefixes",
        "allow_explicit_chemistry",
    }
    reasons.extend(
        "unsupported_input_rule:" + name for name in rules if name not in known
    )
    sequence = view.get("sequence")
    if rules and not isinstance(sequence, str):
        return tuple([*reasons, "incomplete_sequence_view"])
    alphabet = rules.get("alphabet")
    if alphabet is not None:
        if not isinstance(alphabet, str):
            reasons.append("invalid_input_rule:alphabet")
        elif not set(sequence) <= set(alphabet):
            reasons.append("unsupported_symbols")
    for name in ("min_length", "max_length_exclusive"):
        if name not in rules:
            continue
        bound = rules[name]
        if type(bound) is not int or bound < 0:
            reasons.append("invalid_input_rule:" + name)
        elif name == "min_length" and len(sequence) < bound:
            reasons.append("below_profile_minimum_length")
        elif name == "max_length_exclusive" and len(sequence) >= bound:
            reasons.append("outside_profile_length_scope")
    if (
        "allow_explicit_chemistry" in rules
        and type(rules["allow_explicit_chemistry"]) is not bool
    ):
        reasons.append("invalid_input_rule:allow_explicit_chemistry")
    prefixes = rules.get("reject_prefixes", ())
    if not isinstance(prefixes, tuple) or any(
        not isinstance(p, str) or not p for p in prefixes
    ):
        reasons.append("invalid_input_rule:reject_prefixes")
    elif prefixes and sequence.startswith(prefixes):
        reasons.append("sequence_changing_native_preprocessing")
    if rules.get("allow_explicit_chemistry") is False and item.proposal.chemistry:
        reasons.append("unassessed_explicit_chemistry")
    return tuple(reasons)


def _row_issues(profile, item, view, row):
    if not view:
        return ("missing_evaluated_view",)
    reasons = list(_input_issues(profile, item, view))
    if profile.id_field is not None:
        expected_id = view.get("provider_id", item.token)
        if row.values.get(profile.id_field) != expected_id:
            reasons.append("inconsistent_provider_id")
    sequence = view.get("sequence")
    if (
        "sequence" in view
        and sequence != item.proposal.sequence
        and not view.get("correspondence")
    ):
        reasons.append("unmapped_changed_view")
    if profile.sequence_field is not None:
        if not isinstance(sequence, str):
            reasons.append("missing_sequence_view")
        elif row.values.get(profile.sequence_field) != sequence:
            reasons.append("changed_sequence_view")
    if profile.length_field is not None:
        length = row.values.get(profile.length_field)
        if profile.length_numeric_text and isinstance(length, str):
            try:
                length = int(length)
            except ValueError:
                length = None
        if (
            type(length) is not int
            or not isinstance(sequence, str)
            or length != len(sequence)
        ):
            reasons.append("inconsistent_native_length")
    return tuple(reasons)


def _interpret(definition, raw, present):
    if not present:
        return False, None, ("missing_native_field",)
    if any(_same(raw, missing) for missing in definition.missing_values):
        return False, None, ("unavailable_native_value",)
    if definition.expected_missing:
        return True, raw, ("unexpected_native_value",)
    if definition.kind not in ("number", "integer") and (
        definition.numeric_text
        or definition.minimum is not None
        or definition.maximum is not None
    ):
        return True, raw, ("unsupported_numeric_constraint",)
    value = raw
    if definition.numeric_text and isinstance(value, str):
        try:
            value = int(value) if definition.kind == "integer" else float(value)
        except (ValueError, OverflowError):
            return True, None, ("invalid_numeric_text",)
    kind = definition.kind
    if kind in ("number", "integer"):
        if not _number(value) or (kind == "integer" and type(value) is not int):
            return True, value, ("invalid_numeric_value",)
        if definition.minimum is not None and value < definition.minimum:
            return True, value, ("below_declared_minimum",)
        if definition.maximum is not None and value > definition.maximum:
            return True, value, ("above_declared_maximum",)
    elif kind == "boolean":
        if type(value) is not bool:
            return True, value, ("invalid_boolean_value",)
    elif kind in ("category", "text"):
        if not isinstance(value, str):
            return True, value, ("invalid_text_value",)
    else:
        return True, value, ("unsupported_value_kind",)
    if definition.allowed_values and not any(
        _same(value, allowed) for allowed in definition.allowed_values
    ):
        return True, value, ("outside_declared_categories",)
    return True, value, ()


def _label_issues(profile, definition, row):
    reasons = []
    for check in profile.label_checks:
        if definition.native_field != check["label"]:
            continue
        score = row.values.get(check["score"])
        for output in profile.outputs:
            if output.native_field == check["score"]:
                available, score, issues = _interpret(
                    output, score, check["score"] in row.values
                )
                if not available or issues:
                    score = None
        if not _number(score):
            reasons.append("label_score_unavailable")
        else:
            expected = (
                check["positive"]
                if {
                    ">": operator.gt,
                    ">=": operator.ge,
                    "<": operator.lt,
                    "<=": operator.le,
                }[check.get("operator", ">")](score, check["threshold"])
                else check["negative"]
            )
            if not _same(row.values.get(check["label"]), expected):
                reasons.append("inconsistent_native_label")
    return tuple(reasons)


def _pack(item):
    return {f.name: getattr(item, f.name) for f in fields(item)}


def _pack_input(item):
    return {"occurrence": item.occurrence, "proposal": _pack(item.proposal)}


def _pack_profile(profile):
    return {
        **_pack(profile),
        "outputs": tuple(_pack(output) for output in profile.outputs),
    }


def _pack_run(run):
    return {
        **_pack(run),
        "rows": tuple(_pack(row) for row in run.rows),
        "provenance": _pack(run.provenance),
    }


@dataclass(frozen=True)
class AssessmentSet:
    """Shared detached assessments with native profiles, no universal family enum.

    No legacy InputRecord.issues/provider_sequence gate is applied by this core.
    Availability, applicability, qualification and selection remain separate.
    """

    snapshot_id: str
    inputs: tuple[InputRecord, ...]
    profiles: tuple[AssessmentProfile, ...] = ()
    runs: tuple[AssessmentRun, ...] = ()
    details: Mapping = field(default_factory=dict)

    def __post_init__(self):
        nonempty_text(self.snapshot_id, "snapshot_id")
        for name, kind in (
            ("inputs", InputRecord),
            ("profiles", AssessmentProfile),
            ("runs", AssessmentRun),
        ):
            items = tuple(getattr(self, name))
            if any(not isinstance(item, kind) for item in items):
                raise TypeError(f"{name} must contain {kind.__name__} objects")
            object.__setattr__(self, name, items)
        if any(item.occurrence != index for index, item in enumerate(self.inputs)):
            raise ValueError("inputs must retain complete occurrence order")
        _unique(self.profiles, "profile_id", "profile_id")
        _unique(self.runs, "run_id", "run_id")
        object.__setattr__(self, "details", mapping(self.details))
        tokens = {item.token for item in self.inputs}
        for run in self.runs:
            if set(run.views) - tokens or set(run.failures) - tokens:
                raise ValueError("View/failure references an unknown input token")
            if run.requested_tokens is not None and set(run.requested_tokens) - tokens:
                raise ValueError("Request references an unknown input token")

            profile = next(
                (p for p in self.profiles if p.profile_id == run.profile_id), None
            )
            if profile is not None and profile.version == 2:
                statuses = run.details.get("output_status", {})
                keys = {o.key for o in profile.outputs}
                if not isinstance(statuses, Mapping) or set(statuses) - tokens:
                    raise ValueError("Invalid output-status token scope")
                for per_output in statuses.values():
                    if not isinstance(per_output, Mapping) or set(per_output) - keys:
                        raise ValueError("Invalid output-status field scope")
                    for declaration in per_output.values():
                        if (
                            not isinstance(declaration, Mapping)
                            or set(declaration) != {"status", "reason"}
                            or declaration["status"]
                            not in (
                                "not_requested",
                                "condition_not_met",
                                "unsupported",
                                "abstained",
                                "failed",
                            )
                        ):
                            raise ValueError("Invalid output-status declaration")
                        nonempty_text(declaration["reason"], "output status reason")

    @property
    def findings(self):
        """Return run ID, optional token, optional row index and reason for each finding."""
        findings = []
        profiles = {p.profile_id: p for p in self.profiles}
        tokens = {item.token for item in self.inputs}
        for run in self.runs:
            requested = (
                tokens if run.requested_tokens is None else set(run.requested_tokens)
            )
            profile = profiles.get(run.profile_id)
            if profile is None or profile.version not in (1, 2):
                reason = (
                    "unavailable_profile"
                    if profile is None
                    else "unsupported_profile_version"
                )
                findings.append((run.run_id, None, None, reason))
            if run.operation_failure:
                findings.append(
                    (
                        run.run_id,
                        None,
                        None,
                        "operation_failure:" + run.operation_failure,
                    )
                )
            counts = Counter(row.token for row in run.rows)
            for index, row in enumerate(run.rows):
                if row.token not in tokens:
                    findings.append(
                        (run.run_id, row.token, index, "unknown_provider_token")
                    )
                elif row.token not in requested:
                    findings.append(
                        (run.run_id, row.token, index, "unrequested_provider_row")
                    )
                elif counts[row.token] > 1:
                    findings.append(
                        (run.run_id, row.token, index, "duplicate_provider_rows")
                    )
            for item in self.inputs:
                if item.token in run.failures:
                    findings.append(
                        (
                            run.run_id,
                            item.token,
                            None,
                            "reported_failure:" + run.failures[item.token],
                        )
                    )
                elif item.token not in requested:
                    findings.append((run.run_id, item.token, None, "not_requested"))
                elif not counts[item.token] and not run.operation_failure:
                    findings.append(
                        (run.run_id, item.token, None, "missing_provider_row")
                    )
        return tuple(findings)

    @property
    def values(self):
        """Recompute field checks on original rows; never trust serialized outcomes."""
        values = []
        profiles = {p.profile_id: p for p in self.profiles}
        inputs = {item.token: item for item in self.inputs}
        for run in self.runs:
            profile = profiles.get(run.profile_id)
            if profile is None or profile.version not in (1, 2):
                continue
            counts = Counter(row.token for row in run.rows)
            for index, row in enumerate(run.rows):
                item = inputs.get(row.token)
                if item is None:
                    continue
                shared = list(_row_issues(profile, item, run.views.get(row.token), row))
                if (
                    run.requested_tokens is not None
                    and row.token not in run.requested_tokens
                ):
                    shared.append("unrequested_provider_row")
                if counts[row.token] > 1:
                    shared.append("duplicate_provider_rows")
                if run.operation_failure:
                    shared.append("operation_failure:" + run.operation_failure)
                if row.token in run.failures:
                    shared.append("reported_failure:" + run.failures[row.token])
                for definition in profile.outputs:
                    present = definition.native_field in row.values
                    raw = row.values.get(definition.native_field)
                    available, value, issues = _interpret(definition, raw, present)
                    status = (
                        run.details.get("output_status", {})
                        .get(item.token, {})
                        .get(definition.key)
                        if profile.version == 2
                        else None
                    )
                    if status is not None:
                        available = False
                        issues = (*issues, "output_status:" + status["status"])
                    issues = (
                        *shared,
                        *issues,
                        *_label_issues(profile, definition, row),
                    )
                    values.append(
                        AssessmentValue(
                            run.run_id,
                            row.token,
                            index,
                            definition.key,
                            present,
                            available,
                            raw,
                            value,
                            tuple(issues),
                            None if status is None else status["status"],
                            None if status is None else status["reason"],
                        )
                    )
        return tuple(values)

    def to_json(self):
        """Versioned detached data with exact float values and original anomalies."""
        data = {
            "snapshot_id": self.snapshot_id,
            "inputs": tuple(_pack_input(item) for item in self.inputs),
            "profiles": tuple(_pack_profile(profile) for profile in self.profiles),
            "runs": tuple(_pack_run(run) for run in self.runs),
            "details": self.details,
        }
        return json.dumps(
            {"schema": "peptidemt.assessments@1", "data": encode(data)},
            ensure_ascii=False,
            allow_nan=False,
            indent=2,
        )

    @classmethod
    def from_json(cls, text):
        """Read data only, retaining unknown profile IDs/versions without loading code."""
        document = load_json(text)
        if (
            not isinstance(document, dict)
            or set(document) != {"schema", "data"}
            or document["schema"] != "peptidemt.assessments@1"
        ):
            raise ValueError("Unsupported assessment schema")
        data = decode(document["data"])
        if not isinstance(data, Mapping) or set(data) != {
            "snapshot_id",
            "inputs",
            "profiles",
            "runs",
            "details",
        }:
            raise ValueError("Malformed assessment fields")
        try:
            inputs = tuple(
                InputRecord(item["occurrence"], SequenceRecord(**item["proposal"]))
                for item in data["inputs"]
            )
            profiles = tuple(
                AssessmentProfile(
                    **{
                        **p,
                        "outputs": tuple(OutputDefinition(**o) for o in p["outputs"]),
                    }
                )
                for p in data["profiles"]
            )
            runs = tuple(
                AssessmentRun(
                    **{
                        **r,
                        "rows": tuple(ProviderRow(**row) for row in r["rows"]),
                        "provenance": Provenance(**r["provenance"]),
                    }
                )
                for r in data["runs"]
            )
            return cls(data["snapshot_id"], inputs, profiles, runs, data["details"])
        except (KeyError, TypeError) as error:
            raise ValueError("Malformed assessment data") from error


def _encoded_key(value):
    return json.dumps(encode(value), sort_keys=True, allow_nan=False)


def _first_pool_difference(reference, actual):
    """Report only fixed field names, using the same typed encoding as composition."""
    for left, right in zip(reference, actual, strict=False):
        if _encoded_key(_pack_input(left)) == _encoded_key(_pack_input(right)):
            continue
        changed = [
            field.name
            for field in fields(SequenceRecord)
            if _encoded_key(getattr(left.proposal, field.name))
            != _encoded_key(getattr(right.proposal, field.name))
        ]
        return left.token, ", ".join(changed) or "proposal"
    if len(actual) < len(reference):
        return reference[len(actual)].token, "missing input"
    return actual[len(reference)].token, "extra input"


def compose_assessments(sources, *, snapshot_id: str) -> AssessmentSet:
    """Compose explicitly selected saved runs over identical ordered occurrences.

    Supply ordered ``(AssessmentSet, run_ids)`` pairs, each with a nonempty
    sequence of run IDs. The original proposals must agree in full, including
    chemistry, context and ancestry. Runs keep their IDs and original views,
    rows and diagnostics. Require unique run IDs and compatible definitions
    of every referenced profile. Source identities and details are retained.
    A pool mismatch identifies the source by position (starting at 1) and
    the first differing input token, without showing the original values.
    """
    nonempty_text(snapshot_id, "snapshot_id")
    inputs = None
    profiles, runs, origins = {}, {}, []
    for source_number, (source, run_ids) in enumerate(sources, 1):
        if not isinstance(source, AssessmentSet):
            raise TypeError("Each source must be an AssessmentSet")
        if snapshot_id == source.snapshot_id:
            raise ValueError("Use a new snapshot ID for the composition")
        if not isinstance(run_ids, Sequence) or isinstance(run_ids, (str, bytes)):
            raise TypeError("Supply run IDs in an ordered collection")
        run_ids = tuple(run_ids)
        if not run_ids:
            raise ValueError("Select at least one run from each source")
        if inputs is None:
            inputs = source.inputs
            pool = _encoded_key(tuple(_pack_input(item) for item in inputs))
        elif pool != _encoded_key(tuple(_pack_input(item) for item in source.inputs)):
            from smonitor.integrations import register_provider

            from ._diagnostics import PACKAGE_ROOT, AssessmentPoolMismatchError

            register_provider(PACKAGE_ROOT, provider="peptidemt")
            token, differences = _first_pool_difference(inputs, source.inputs)
            raise AssessmentPoolMismatchError(
                source_number=source_number,
                token=token,
                differences=differences,
                actual_count=len(source.inputs),
                reference_count=len(inputs),
            )

        available = {run.run_id: run for run in source.runs}
        definitions = {profile.profile_id: profile for profile in source.profiles}
        for run_id in run_ids:
            nonempty_text(run_id, "run ID")
            if run_id not in available:
                raise ValueError(f"Unknown run in {source.snapshot_id!r}: {run_id!r}")
            if run_id in runs:
                raise ValueError(f"Duplicate selected run ID: {run_id!r}")
            run = available[run_id]
            profile = definitions.get(run.profile_id)
            packed = None if profile is None else _encoded_key(_pack_profile(profile))
            if run.profile_id in profiles and profiles[run.profile_id][1] != packed:
                raise ValueError(f"Conflicting assessment profile: {run.profile_id!r}")
            profiles.setdefault(run.profile_id, (profile, packed))
            runs[run_id] = run
        origins.append(
            {
                "snapshot_id": source.snapshot_id,
                "assessment_sha256": sha256(
                    source.to_json().encode("utf-8")
                ).hexdigest(),
                "run_ids": run_ids,
                "details": source.details,
            }
        )
    if inputs is None:
        raise ValueError("Supply at least one assessment source")
    return AssessmentSet(
        snapshot_id,
        inputs,
        tuple(profile for profile, _ in profiles.values() if profile is not None),
        tuple(runs.values()),
        {"composition": origins},
    )


def _composition_difference(saved, expected):
    """Locate a mismatch for display only. Never echo user keys or values."""
    if isinstance(saved, bytes):
        try:
            saved = AssessmentSet.from_json(saved)
        except (ValueError, TypeError, OverflowError, RecursionError):
            return "assessment document"
    if saved.snapshot_id != expected.snapshot_id:
        return "snapshot_id"
    origins = saved.details.get("composition")
    reference = expected.details["composition"]
    if not isinstance(origins, tuple) or len(origins) != len(reference):
        return "composition sources"
    for number, (source, original) in enumerate(
        zip(origins, reference, strict=True), 1
    ):
        if not isinstance(source, Mapping):
            return f"source {number}"
        for key in ("snapshot_id", "run_ids", "assessment_sha256", "details"):
            if key not in source or _encoded_key(source[key]) != _encoded_key(
                original[key]
            ):
                return f"source {number} ({key})"
    if _encoded_key(saved.details) != _encoded_key(expected.details):
        return "details"
    for group, pack in (
        ("inputs", _pack_input),
        ("profiles", _pack_profile),
        ("runs", _pack_run),
    ):
        actual, original = getattr(saved, group), getattr(expected, group)
        if len(actual) != len(original):
            return group
        for index, (left, right) in enumerate(zip(actual, original, strict=True)):
            if _encoded_key(pack(left)) != _encoded_key(pack(right)):
                return f"{group}[{index}]"
    return "serialized representation"


def verify_assessment_composition(
    saved: AssessmentSet | bytes, sources, *, snapshot_id: str
) -> AssessmentSet:
    """Reproduce a saved composition from independently supplied direct sources.

    Supply the original ordered ``(AssessmentSet, run_ids)`` pairs and expected
    snapshot ID as for ``compose_assessments``. Pass the saved UTF-8 bytes to
    check the exact file, or an AssessmentSet to compare its ``to_json()``
    representation. Each recorded source digest covers the entire source
    assessment, including runs omitted from the composition.

    Return the rebuilt assessment on success. Raise ValueError on disagreement.
    No provider runs, and no files are discovered from saved metadata.
    """
    if not isinstance(saved, (AssessmentSet, bytes)):
        raise TypeError("saved must be an AssessmentSet or bytes")
    expected = compose_assessments(sources, snapshot_id=snapshot_id)
    actual = (
        saved.to_json().encode("utf-8") if isinstance(saved, AssessmentSet) else saved
    )
    if actual != expected.to_json().encode("utf-8"):
        from smonitor.integrations import register_provider

        from ._diagnostics import PACKAGE_ROOT, AssessmentCompositionMismatchError

        register_provider(PACKAGE_ROOT, provider="peptidemt")
        raise AssessmentCompositionMismatchError(
            location=_composition_difference(saved, expected)
        )
    return expected
