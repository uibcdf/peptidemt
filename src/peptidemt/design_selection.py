"""Apply explicit selection policies to detached assessment evidence."""

import json
import math
import operator
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass
from hashlib import sha256

from ._data import decode, encode, freeze, load_json, mapping, nonempty_text
from .assessments import AssessmentSet

COMPARISONS = {">": operator.gt, ">=": operator.ge, "<": operator.lt, "<=": operator.le}
CHECK_OUTCOMES = ("met", "not_met", "unresolved")
_REPORT_SCHEMA = "peptidemt.selection_report@1"
_BOOLEAN_REPORT_SCHEMA = "peptidemt.selection_report@2"
_COMPARISON_KEYS = ({"operator", "threshold"}, {"equals"})
_BINDING_KEYS = {"run", "output"}


def _finite_number(value):
    return type(value) is int or type(value) is float and math.isfinite(value)


def _bind_checks(checks, bindings):
    if bindings is None:
        return checks
    if not isinstance(bindings, Mapping):
        raise ValueError("Expected a mapping of evidence bindings")
    if bindings.keys() != checks.keys():
        raise ValueError("Bind exactly the named checks in the policy")
    resolved = {}
    for name, check in checks.items():
        binding = bindings[name]
        if not isinstance(check, Mapping) or set(check) not in _COMPARISON_KEYS:
            raise ValueError(
                f"Check {name!r} needs only operator and threshold or equals "
                "with external bindings"
            )
        if not isinstance(binding, Mapping) or set(binding) != _BINDING_KEYS:
            raise ValueError(f"Binding {name!r} needs an assessment run and output")
        resolved[name] = {**check, **binding}
    return resolved


def _policy_checks(policy, bindings):
    if not isinstance(policy, Mapping) or set(policy) != {
        "purpose",
        "checks",
        "select_when",
    }:
        raise ValueError("Expected a policy with purpose, checks and select_when")
    if not isinstance(policy["purpose"], str) or not policy["purpose"].strip():
        raise ValueError("Declare a nonempty selection purpose")
    checks = policy["checks"]
    if not isinstance(checks, Mapping) or not checks:
        raise ValueError("Declare at least one named check")
    checks = _bind_checks(checks, bindings)
    for name, check in checks.items():
        if (
            not isinstance(name, str)
            or not name.strip()
            or not isinstance(check, Mapping)
            or not _BINDING_KEYS <= check.keys()
            or set(check) - _BINDING_KEYS not in _COMPARISON_KEYS
        ):
            raise ValueError(f"Malformed check: {name!r}")
        if not all(
            isinstance(check[key], str) and check[key].strip()
            for key in ("run", "output")
        ):
            raise ValueError(f"Check {name!r} needs an assessment run and output")
        if "equals" in check:
            if type(check["equals"]) is not bool:
                raise ValueError(f"Check {name!r} needs a boolean equality value")
            continue
        comparison = check["operator"]
        if not isinstance(comparison, str) or comparison not in COMPARISONS:
            raise ValueError(f"Unsupported comparison in check {name!r}")
        threshold = check["threshold"]
        if not _finite_number(threshold):
            raise ValueError(f"Check {name!r} needs a finite numeric threshold")

    alternatives = policy["select_when"]
    if not isinstance(alternatives, (list, tuple)) or not alternatives:
        raise ValueError("Declare at least one explicit selection alternative")
    for alternative in alternatives:
        if (
            not isinstance(alternative, Mapping)
            or not alternative
            or any(
                name not in checks or outcome not in CHECK_OUTCOMES
                for name, outcome in alternative.items()
            )
        ):
            raise ValueError(
                "Each selection alternative must name checks and their outcomes"
            )
    return checks


def _check_outcome(check, values, diagnostics):
    evidence = [
        {
            "row_index": value.row_index,
            "native_value": value.native_value,
            "issues": value.issues,
            "status_reason": value.status_reason,
        }
        for value in values
    ]
    if len(values) == 1 and values[0].passes_checks:
        value = values[0].value
        return {
            "outcome": _value_outcome(check, value),
            "value": value,
            "evidence": evidence,
        }
    reasons = list(
        dict.fromkeys([*diagnostics, *(issue for v in values for issue in v.issues)])
    )
    return {
        "outcome": "unresolved",
        "reasons": reasons or ["missing_or_ambiguous_evidence"],
        "evidence": evidence,
    }


def _value_outcome(check, value):
    matched = (
        value is check["equals"]
        if "equals" in check
        else COMPARISONS[check["operator"]](value, check["threshold"])
    )
    return "met" if matched else "not_met"


def _matching_alternatives(checks, alternatives):
    return [
        alternative
        for alternative in alternatives
        if all(
            checks[name]["outcome"] == outcome for name, outcome in alternative.items()
        )
    ]


def _decisions(snapshot, policy, bindings):
    resolved_checks = _policy_checks(policy, bindings)
    profiles = {profile.profile_id: profile for profile in snapshot.profiles}
    runs = {run.run_id: run for run in snapshot.runs}
    for name, check in resolved_checks.items():
        run = runs.get(check["run"])
        if run is None:
            raise ValueError(f"Check {name!r} references an unknown assessment run")
        profile = profiles.get(run.profile_id)
        boolean = "equals" in check
        kinds = ("boolean",) if boolean else ("number", "integer")
        if profile is None or not any(
            definition.key == check["output"] and definition.kind in kinds
            for definition in profile.outputs
        ):
            kind = "boolean" if boolean else "numeric"
            raise ValueError(f"Check {name!r} needs a declared {kind} output")

    fields = defaultdict(list)
    for value in snapshot.values:
        fields[value.token, value.run_id, value.output_key].append(value)
    diagnostics = defaultdict(list)
    for run_id, token, _, reason in snapshot.findings:
        diagnostics[run_id, token].append(reason)

    candidates = []
    for item in snapshot.inputs:
        checks = {}
        for name, check in resolved_checks.items():
            run_id, output = check["run"], check["output"]
            run = runs[run_id]
            occurrence_diagnostics = diagnostics.get((run_id, item.token), ())
            if (
                "not_requested" in occurrence_diagnostics
                and run.details.get("source_schema") == "peptidemt.results@1"
            ):
                occurrence_diagnostics = (*occurrence_diagnostics, *item.issues)
            checks[name] = _check_outcome(
                check,
                fields.get((item.token, run_id, output), ()),
                (
                    *diagnostics.get((run_id, None), ()),
                    *occurrence_diagnostics,
                ),
            )
            checks[name]["evaluated_view"] = run.views.get(item.token)
        matches = _matching_alternatives(checks, policy["select_when"])
        candidates.append(
            {"token": item.token, "checks": checks, "matched_alternatives": matches}
        )
    return candidates


def _check_saved_candidate(candidate, occurrence, resolved, alternatives):
    if (
        not isinstance(candidate, Mapping)
        or set(candidate) != {"token", "checks", "matched_alternatives"}
        or candidate["token"] != f"input-{occurrence}"
        or not isinstance(candidate["checks"], Mapping)
        or candidate["checks"].keys() != resolved.keys()
    ):
        raise ValueError("Malformed candidate or occurrence order in selection report")

    for name, check in candidate["checks"].items():
        if (
            not isinstance(check, Mapping)
            or not {"evidence", "evaluated_view", "outcome"} <= check.keys()
        ):
            raise ValueError("Malformed check in selection report")
        outcome = check["outcome"]
        if outcome == "unresolved":
            if (
                not isinstance(check.get("reasons"), tuple)
                or not check["reasons"]
                or "value" in check
            ):
                raise ValueError(
                    "Unresolved check needs reasons and no interpreted value"
                )
        else:
            value = check.get("value")
            comparison = resolved[name]
            boolean = "equals" in comparison
            valid = type(value) is bool if boolean else _finite_number(value)
            if not valid or outcome != _value_outcome(comparison, value):
                kind = "Boolean" if boolean else "Numeric"
                raise ValueError(f"{kind} outcome contradicts the saved check policy")

    matches = tuple(_matching_alternatives(candidate["checks"], alternatives))
    if candidate["matched_alternatives"] != matches:
        raise ValueError("Saved selection alternatives contradict the recorded checks")


def _data_sha256(data):
    serialized = json.dumps(
        encode(data), ensure_ascii=False, allow_nan=False, sort_keys=True
    )
    return sha256(serialized.encode("utf-8")).hexdigest()


def _report_schema(policy):
    if any("equals" in check for check in policy["checks"].values()):
        return _BOOLEAN_REPORT_SCHEMA
    return _REPORT_SCHEMA


@dataclass(frozen=True)
class SelectionReport:
    """Detached decisions for one user policy on an identified assessment snapshot."""

    snapshot_id: str
    assessment_sha256: str
    policy: Mapping
    bindings: Mapping | None
    candidates: tuple[Mapping, ...]

    def __post_init__(self):
        nonempty_text(self.snapshot_id, "snapshot_id")
        checksum = nonempty_text(self.assessment_sha256, "assessment_sha256")
        if len(checksum) != 64 or any(
            char not in "0123456789abcdef" for char in checksum
        ):
            raise ValueError("Expected a lowercase SHA-256 assessment digest")
        object.__setattr__(self, "policy", mapping(self.policy))
        if self.bindings is not None:
            object.__setattr__(self, "bindings", mapping(self.bindings))
        resolved = _policy_checks(self.policy, self.bindings)
        if not isinstance(self.candidates, (tuple, list)):
            raise TypeError("Expected ordered candidate decisions")
        candidates = freeze(self.candidates)
        for occurrence, candidate in enumerate(candidates):
            _check_saved_candidate(
                candidate, occurrence, resolved, self.policy["select_when"]
            )
        object.__setattr__(self, "candidates", candidates)

    @property
    def selected(self) -> tuple[str, ...]:
        """Occurrence tokens that match the policy, in input order."""
        return tuple(
            item["token"] for item in self.candidates if item["matched_alternatives"]
        )

    @property
    def policy_sha256(self) -> str:
        """Digest of the canonical encoded policy data."""
        return _data_sha256(self.policy)

    @property
    def bindings_sha256(self) -> str | None:
        """Digest of the canonical separate bindings, if supplied."""
        return None if self.bindings is None else _data_sha256(self.bindings)

    def to_json(self) -> str:
        """Save the report with exact floats and its versioned schema."""
        data = {
            "snapshot_id": self.snapshot_id,
            "assessment_sha256": self.assessment_sha256,
            "policy_sha256": self.policy_sha256,
            "bindings_sha256": self.bindings_sha256,
            "policy": self.policy,
            "bindings": self.bindings,
            "selected": self.selected,
            "candidates": self.candidates,
        }
        return json.dumps(
            {"schema": _report_schema(self.policy), "data": encode(data)},
            ensure_ascii=False,
            allow_nan=False,
            indent=2,
            sort_keys=True,
        )

    @classmethod
    def from_json(cls, text: str) -> "SelectionReport":
        """Read a saved report and check consistency with its own policy."""
        document = load_json(text)
        if (
            not isinstance(document, dict)
            or set(document) != {"schema", "data"}
            or document["schema"] not in (_REPORT_SCHEMA, _BOOLEAN_REPORT_SCHEMA)
        ):
            raise ValueError("Unsupported selection report schema")
        data = decode(document["data"])
        summaries = ("policy_sha256", "bindings_sha256", "selected")
        if not isinstance(data, dict) or not set(summaries) <= data.keys():
            raise ValueError("Missing selection report summary")
        saved = {name: data.pop(name) for name in summaries}
        try:
            report = cls(**data)
        except TypeError as error:
            raise ValueError("Malformed selection report data") from error
        if document["schema"] != _report_schema(report.policy):
            raise ValueError("Selection report schema does not match its check types")
        if any(saved[name] != getattr(report, name) for name in summaries):
            raise ValueError("Saved selection summary contradicts the report data")
        return report

    def replay(self, assessments: AssessmentSet) -> "SelectionReport":
        """Reapply the policy and verify the complete report against its source."""
        if (
            not isinstance(assessments, AssessmentSet)
            or assessments.snapshot_id != self.snapshot_id
            or _assessment_sha256(assessments) != self.assessment_sha256
        ):
            raise ValueError("Assessment snapshot does not match the selection report")
        actual = select_assessments(
            assessments, policy=self.policy, bindings=self.bindings
        )
        if actual.to_json() != self.to_json():
            raise ValueError("Replayed selection differs from the saved report")
        return actual


def _assessment_sha256(assessments):
    return sha256(assessments.to_json().encode("utf-8")).hexdigest()


def select_assessments(
    assessments: AssessmentSet, *, policy: Mapping, bindings: Mapping | None = None
) -> SelectionReport:
    """Apply explicit numeric and boolean checks to existing assessment evidence.

    Supply a purpose, named checks and alternatives. Bind each check to a run
    and output inline or via separate bindings. Numeric checks use an operator
    and threshold. Boolean checks use an explicit ``equals`` value.
    The report retains all occurrences and keeps unresolved evidence explicit.
    """
    if not isinstance(assessments, AssessmentSet):
        raise TypeError("assessments must be an AssessmentSet")
    return SelectionReport(
        assessments.snapshot_id,
        _assessment_sha256(assessments),
        policy,
        bindings,
        tuple(_decisions(assessments, policy, bindings)),
    )
