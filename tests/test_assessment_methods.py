"""Invented adapters and scalar outputs only; no learned engines or weights."""

import json
import os
import subprocess
import sys
from dataclasses import replace

import pytest

from peptidemt import (
    AssessmentExecution,
    AssessmentMethod,
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
    Provenance,
    ProviderRow,
    SequenceRecord,
    assess,
)
from peptidemt._diagnostics import AssessmentFailureWarning


class InventedAdapter:
    def __init__(self):
        self.calls = []

    def execute(self, request, execution):
        self.calls.append(request)
        rows = tuple(
            ProviderRow(t, {"signal": -2.0, "class": True})
            for t in reversed(request.requested_tokens)
        )
        return AssessmentRun(
            request.run_id,
            request.method.profile.profile_id,
            rows,
            Provenance("invented", "no-model", "controlled-fixture"),
            views=request.views,
            requested_tokens=request.requested_tokens,
            details={"scientific_data": False, "context_used": ()},
        )


def method(adapter=None, profile=None):
    return AssessmentMethod(
        "invented-function",
        "invented",
        profile
        or AssessmentProfile(
            "invented@1",
            (
                OutputDefinition("index", "signal", "Invented signed index"),
                OutputDefinition(
                    "membership", "class", "Invented label", kind="boolean"
                ),
            ),
        ),
        adapter or InventedAdapter(),
        capabilities={"functions": ("unregistered-example",)},
    )


def execute(inputs=("MACD", "MACD"), **changes):
    kwargs = {
        "method": method(),
        "execution": AssessmentExecution("controlled-fixture"),
        "snapshot_id": "fixture",
        "context": {"requested_cell": "invented"},
    }
    kwargs.update(changes)
    return assess(inputs, **kwargs)


def test_inspection_is_detached_and_does_not_execute():
    adapter = InventedAdapter()
    config = {"aggregation": "native-mean"}
    m = replace(method(adapter), configuration=config)
    identity = m.fingerprint
    config["aggregation"] = "changed"
    assert m.configuration["aggregation"] == "native-mean"
    assert m.describe()["capabilities"]["functions"] == ("unregistered-example",)
    assert m.fingerprint == identity and adapter.calls == []
    assert (
        replace(m, configuration={"aggregation": "native-max"}).fingerprint != identity
    )
    with pytest.raises(TypeError):
        m.configuration["x"] = 1


def test_occurrences_negative_values_context_and_replay_are_preserved():
    result = execute()
    run = result.runs[0]
    assert [r.token for r in run.rows] == ["input-1", "input-0"]
    assert all(v.passes_checks for v in result.values)
    assert [v.value for v in result.values] == [-2.0, True, -2.0, True]
    assert (
        run.details["assessment_request"]["requested_context"]["requested_cell"]
        == "invented"
    )
    assert run.details["context_used"] == ()
    assert AssessmentSet.from_json(result.to_json()).to_json() == result.to_json()


def test_multiple_labels_and_long_sequences_need_no_global_amp_gate():
    profile = AssessmentProfile(
        "multi@1",
        tuple(
            OutputDefinition(
                f"function-{i}", f"native-{i}", "Invented independent output"
            )
            for i in range(21)
        ),
    )

    class Multi(InventedAdapter):
        def execute(self, request, execution):
            run = super().execute(request, execution)
            return replace(
                run,
                rows=tuple(
                    ProviderRow(t, {f"native-{i}": i - 10 for i in range(21)})
                    for t in request.requested_tokens
                ),
            )

    result = execute(("M" + "A" * 150, "AC"), method=method(Multi(), profile))
    assert len(result.values) == 42 and all(v.passes_checks for v in result.values)


def test_profile_specific_refusal_keeps_input_and_never_calls_empty_worker():
    adapter = InventedAdapter()
    profile = replace(
        method().profile,
        input_contract={"min_length": 6, "allow_explicit_chemistry": False},
    )
    m = method(adapter, profile)
    inputs = (SequenceRecord("AC", chemistry={"cap": "explicit"}),)
    result = execute(inputs, method=m)
    assert (
        adapter.calls == [] and result.inputs[0].proposal.chemistry["cap"] == "explicit"
    )
    assert "below_profile_minimum_length" in result.runs[0].failures["input-0"]
    assert result.runs[0].requested_tokens == ()


def test_partial_admission_and_explicit_mapping_preserve_all_occurrences():
    profile = replace(method().profile, input_contract={"min_length": 4})
    result = execute(("AC", "ACDE"), method=method(profile=profile))
    assert len(result.inputs) == 2 and result.runs[0].requested_tokens == ("input-1",)
    assert result.runs[0].rows[0].token == "input-1"
    changed = execute(("ACDE",), views={"input-0": {"sequence": "AAAA"}})
    assert all("unmapped_changed_view" in v.issues for v in changed.values)


@pytest.mark.parametrize(
    "invalid", ["raise", "wrong-id", "wrong-profile", "wrong-scope"]
)
def test_adapter_failure_never_becomes_success_or_fallback(invalid, monkeypatch):
    from peptidemt import _diagnostics

    events = []
    monkeypatch.setattr(_diagnostics.bundle, "warn", events.append)

    class Broken(InventedAdapter):
        def execute(self, request, execution):
            self.calls.append(request)
            if invalid == "raise":
                raise OSError("invented")
            run = InventedAdapter.execute(self, request, execution)
            return replace(
                run,
                **{
                    "wrong-id": {"run_id": "wrong"},
                    "wrong-profile": {"profile_id": "wrong"},
                    "wrong-scope": {"requested_tokens": ()},
                }[invalid],
            )

    adapter = Broken()
    data = execute(method=method(adapter))
    assert len(events) == 1 and isinstance(events[0], AssessmentFailureWarning)
    assert data.runs[0].operation_failure == "adapter_failure" and not data.runs[0].rows
    assert data.runs[0].details["retries"] == 0


def test_ids_empty_requests_and_interrupts():
    first, second = execute(()), execute(())
    assert first.runs[0].run_id != second.runs[0].run_id
    assert first.runs[0].rows == ()

    class Interrupt(InventedAdapter):
        def execute(self, request, execution):
            raise KeyboardInterrupt()

    with pytest.raises(KeyboardInterrupt):
        execute(method=method(Interrupt()))
    with pytest.raises(ValueError):
        execute(snapshot_id="")
    with pytest.raises(TypeError):
        execute(method="not-configured")


@pytest.mark.parametrize(
    "comparison,expected", [(">", False), (">=", True), ("<", False), ("<=", True)]
)
def test_profile_v2_native_boundary_comparisons(comparison, expected):
    data = execute(("ACDE",))
    p = replace(
        data.profiles[0],
        version=2,
        label_checks=(
            {
                "score": "signal",
                "label": "class",
                "threshold": 0.5,
                "positive": True,
                "negative": False,
                "operator": comparison,
            },
        ),
    )
    run = replace(
        data.runs[0], rows=(ProviderRow("input-0", {"signal": 0.5, "class": expected}),)
    )
    data = replace(data, profiles=(p,), runs=(run,))
    assert all(v.passes_checks for v in data.values)
    assert AssessmentSet.from_json(data.to_json()).to_json() == data.to_json()
    with pytest.raises(ValueError):
        replace(p, label_checks=({**dict(p.label_checks[0]), "operator": "eval"},))


def test_v2_conditional_output_does_not_erase_available_evidence():
    data = execute(("ACDE",))
    p = replace(data.profiles[0], version=2)
    run = replace(
        data.runs[0],
        rows=(ProviderRow("input-0", {"signal": -2.0}),),
        details={
            "output_status": {
                "input-0": {
                    "membership": {
                        "status": "condition_not_met",
                        "reason": "invented native conditional head",
                    }
                }
            }
        },
    )
    result = replace(data, profiles=(p,), runs=(run,))
    assert result.values[0].passes_checks
    assert not result.values[1].available
    assert (
        result.values[1].status == "condition_not_met"
        and result.values[1].status_reason
    )
    restored = AssessmentSet.from_json(result.to_json())
    assert restored.values == result.values
    with pytest.raises(ValueError, match="field scope"):
        replace(
            result,
            runs=(
                replace(run, details={"output_status": {"input-0": {"unknown": {}}}}),
            ),
        )


def test_replay_has_no_adapter_or_scientific_engine_dependency(tmp_path):
    data = execute()
    path = tmp_path / "data.json"
    path.write_text(data.to_json())
    script = """
import sys, pathlib
class Block:
 def find_spec(self, name, *args):
  if name.split('.')[0] in {'lightgbm','numpy','torch','optimization','peptides','sklearn'}:
   raise AssertionError('Unexpected provider '+name)
sys.meta_path.insert(0,Block())
from peptidemt import AssessmentSet
p=pathlib.Path(sys.argv[1]); r=AssessmentSet.from_json(p.read_text())
assert r.to_json()==p.read_text()
"""
    from pathlib import Path

    import peptidemt

    env = dict(os.environ, PYTHONPATH=str(Path(peptidemt.__file__).parent.parent))
    result = subprocess.run(
        [sys.executable, "-B", "-c", script, str(path)],
        env=env,
        capture_output=True,
        text=True,
        timeout=15,
    )
    assert result.returncode == 0, result.stderr
    assert "adapter" not in json.loads(data.to_json())["data"]["mapping"]


@pytest.mark.parametrize("inputs", ["ACDEFG", b"ACDEFG", {"sequence": "ACDEFG"}])
def test_single_string_or_mapping_is_not_split_into_occurrences(inputs):
    with pytest.raises(TypeError):
        execute(inputs)
