"""Verify saved redesign bindings from controlled analogue data."""

import json
from dataclasses import replace
from hashlib import sha256

import pytest
from analogue_fixtures import artificial_receipt
from test_assessment_methods import InventedAdapter, method
from test_round_assessment import _reuse_link

from peptidemt import (
    AssessmentExecution,
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    HydrAMPAnalogueReceipt,
    OutputDefinition,
    ProviderRow,
    SelectionReport,
    assess,
    assess_round_action,
    bind_round_redesign,
    prepare_round,
    prepare_sequences,
    receive_round_redesign_batch,
    redesign_round_action,
    reuse_round_assessments,
    review_round,
    select_assessments,
    verify_round,
    verify_round_redesign,
)
from peptidemt._analogue_receiving import _ARRAYS
from peptidemt._data import decode, encode


def _saved_round(receipt, parent_index, *other_parents, action="redesign"):
    inputs = prepare_sequences(parent.proposal for parent in reversed(receipt.parents))
    profile = AssessmentProfile(
        "technical-marker", (OutputDefinition("signal", "signal", "Invented marker"),)
    )
    occurrence = inputs[len(inputs) - parent_index - 1]
    run = AssessmentRun(
        "saved",
        profile.profile_id,
        (ProviderRow(occurrence.token, {"signal": 1.0}),),
        receipt.provenance,
        views={occurrence.token: {"sequence": occurrence.proposal.sequence}},
        requested_tokens=(occurrence.token,),
    )
    source = AssessmentSet("before-redesign", inputs, (profile,), (run,))
    report = select_assessments(
        source,
        policy={
            "purpose": "Exercise a controlled handoff",
            "checks": {
                "marker": {
                    "run": "saved",
                    "output": "signal",
                    "operator": ">",
                    "threshold": 0,
                }
            },
            "select_when": [{"marker": "met"}, {"marker": "unresolved"}],
        },
    )
    requests = [
        {
            "action": action,
            "token": inputs[len(inputs) - index - 1].token,
            "reason": "Test binding",
        }
        for index in (parent_index, *other_parents)
    ]
    sources = (source.to_json().encode(), report.to_json().encode(), _json(requests))
    return (*sources, _json(prepare_round(*sources)))


def _json(value):
    return json.dumps(value, indent=2).encode()


def _single_parent_receipt(original, status="candidates"):
    trace = decode(encode(original.original_trace))
    parent_count = len(original.submitted_parent_indices)
    for name, (rows, _, _) in _ARRAYS.items():
        trace[name] = trace[name][:1] if rows == "B" else trace[name][::parent_count]
    result = trace["results"][0]
    result["candidates"] = tuple(
        {**candidate, "trace_row": candidate["attempt_index"]}
        for candidate in result["candidates"]
    )
    trace["results"] = (result,)
    if status == "no_hit":
        trace["amp"] = (0.1,) * original.n_attempts
        for key in ("improves", "duplicate", "retained"):
            trace[key] = (False,) * original.n_attempts
        result["candidates"] = ()
    receipt = replace(
        original,
        parents=original.parents[:1],
        submitted_parent_indices=(0,),
        original_trace=trace,
    )
    if status == "interrupted":
        receipt = replace(
            receipt,
            completed=False,
            failures=("controlled_interruption",),
            progress={"attempted": {"native_analogue": True}},
        )
    return receipt


@pytest.mark.parametrize(
    ("status", "child_sequences"),
    [("candidates", ["", "KAAAA"]), ("no_hit", []), ("interrupted", [])],
)
def test_dispatch_and_saved_replay_keep_the_exact_round_parent(status, child_sequences):
    original = artificial_receipt()
    sources = _saved_round(original, 2, 0)
    receipt = _single_parent_receipt(original, status)

    calls = []

    def adapter(parent, snapshot_id):
        calls.append((parent, snapshot_id))
        return replace(receipt, snapshot_id=snapshot_id)

    raw, binding = redesign_round_action(
        *sources, action_index=1, snapshot_id="redesign-attempt", adapter=adapter
    )
    assert calls == [(original.parents[0].proposal, "redesign-attempt")]
    assert binding["round_parent_token"] == "input-4"
    assert binding["action_index"] == 1 and binding["receipt_parent_index"] == 0
    assert binding["outcome"]["status"] == status
    restored = HydrAMPAnalogueReceipt.from_json(raw)
    assert restored.parents == receipt.parents
    assert (
        restored.failures == receipt.failures and restored.progress == receipt.progress
    )
    saved_binding = _json(binding)
    assert verify_round_redesign(*sources, raw, saved_binding) == binding
    pool = receive_round_redesign_batch(
        *sources, raw, [saved_binding], snapshot_id="next-pool"
    )
    assert [item.proposal.sequence for item in pool.inputs] == child_sequences
    assert pool.runs == ()
    assert pool.details["redesign"]["bindings"][0]["outcome"]["status"] == status
    for item in pool.inputs:
        parent = item.proposal.context["redesign_action"]
        assert parent["parent_token"] == "input-4" and parent["action_index"] == 1
        assert item.proposal.context["generation"]["receipt_id"] == restored.content_id
    assert len(calls) == 1


def test_dispatch_refuses_an_assessment_action_before_calling_an_adapter():
    sources = _saved_round(artificial_receipt(), 0, action="assess")

    def unexpected(*args):
        raise AssertionError("Called an adapter for an assessment action")

    with pytest.raises(ValueError, match="requires a redesign action"):
        redesign_round_action(
            *sources, action_index=0, snapshot_id="redesign-attempt", adapter=unexpected
        )


def test_dispatch_refuses_a_receipt_for_a_different_equal_sequence_parent():
    original = artificial_receipt()
    receipt = _single_parent_receipt(original)
    sources = _saved_round(original, 2)
    assert (
        original.parents[0].proposal.sequence == original.parents[2].proposal.sequence
    )
    with pytest.raises(ValueError, match="differs from the selected round proposal"):
        redesign_round_action(
            *sources,
            action_index=0,
            snapshot_id="redesign-attempt",
            adapter=lambda parent, snapshot_id: replace(
                receipt, snapshot_id=snapshot_id
            ),
        )


@pytest.mark.parametrize("mismatch", ["snapshot", "parent_count"])
def test_dispatch_rejects_an_unscoped_receipt(mismatch):
    originals = artificial_receipt()
    sources = _saved_round(originals, 0)
    receipt = (
        _single_parent_receipt(originals)
        if mismatch == "snapshot"
        else replace(originals, snapshot_id="redesign-attempt")
    )
    with pytest.raises(
        ValueError, match="one receipt parent and the requested snapshot"
    ):
        redesign_round_action(
            *sources,
            action_index=0,
            snapshot_id="redesign-attempt",
            adapter=lambda parent, snapshot_id: receipt,
        )


def test_binding_keeps_receipt_indices_and_full_parent_identity():
    receipt = artificial_receipt()
    sources = _saved_round(receipt, 0)
    data = receipt.to_json().encode()
    binding = bind_round_redesign(*sources, data, action_index=0, parent_index=0)
    assert binding["round_parent_token"] == "input-4"
    assert binding["receipt_parent_index"] == 0
    assert binding["receipt_content_id"] == receipt.content_id
    assert binding["outcome"]["status"] == "candidates"
    assert [link["trace_row"] for link in binding["child_links"]] == [6, 0]
    assert verify_round_redesign(*sources, data, _json(binding)) == binding

    other = bind_round_redesign(
        *_saved_round(receipt, 2), data, action_index=0, parent_index=2
    )
    assert [link["child_occurrence"] for link in other["child_links"]] == [2, 3]
    assert other["outcome"]["provider_index"] == 1
    with pytest.raises(ValueError, match="differs from the selected round proposal"):
        bind_round_redesign(*sources, data, action_index=0, parent_index=2)


@pytest.mark.parametrize(
    ("status", "parent_index"),
    [
        ("incompatible", 1),
        ("not_attempted", 0),
        ("interrupted", 0),
        ("invalid_output", 0),
        ("no_hit", 0),
    ],
)
def test_saved_outcome_and_native_failures_remain_distinct(status, parent_index):
    receipt = artificial_receipt()
    sources = _saved_round(receipt, parent_index)
    if status in ("not_attempted", "interrupted"):
        receipt = replace(
            receipt,
            completed=False,
            failures=("controlled_failure",),
            progress={"attempted": {"native_analogue": status == "interrupted"}},
        )
    elif status == "invalid_output":
        receipt = replace(receipt, original_trace={})
    elif status == "no_hit":
        trace = decode(encode(receipt.original_trace))
        trace["amp"] = (0.1,) * 9
        for key in ("improves", "duplicate", "retained"):
            trace[key] = (False,) * 9
        for result in trace["results"]:
            result["candidates"] = ()
        receipt = replace(receipt, original_trace=trace)
    raw = receipt.to_json().encode()
    binding = bind_round_redesign(
        *sources, raw, action_index=0, parent_index=parent_index
    )
    assert binding["outcome"]["status"] == status
    assert binding["outcome"]["issues"] == list(receipt.outcomes[parent_index].issues)
    assert binding["child_links"] == []
    assert verify_round_redesign(*sources, raw, _json(binding)) == binding
    pool = receive_round_redesign_batch(
        *sources, raw, [_json(binding)], snapshot_id="next-pool"
    )
    assert pool.inputs == () and pool.runs == ()
    restored = AssessmentSet.from_json(pool.to_json())
    assert restored.details["redesign"]["bindings"][0]["outcome"]["status"] == status
    assert restored.to_json() == pool.to_json()


def test_verification_refuses_changed_scope_receipt_bytes_and_outcome():
    receipt = artificial_receipt()
    raw = receipt.to_json().encode()
    sources = _saved_round(receipt, 0)
    binding = bind_round_redesign(*sources, raw, action_index=0, parent_index=0)
    with pytest.raises(ValueError, match="receipt digest mismatch"):
        verify_round_redesign(*sources, raw + b"\n", _json(binding))
    with pytest.raises(ValueError, match="binding differs"):
        verify_round_redesign(*sources, raw, _json({**binding, "child_links": []}))
    with pytest.raises(ValueError, match="outside the analogue receipt"):
        bind_round_redesign(*sources, raw, action_index=0, parent_index=False)
    with pytest.raises(ValueError, match="outside the verified round"):
        bind_round_redesign(*sources, raw, action_index=True, parent_index=0)
    with pytest.raises(ValueError, match="requires a redesign action"):
        bind_round_redesign(
            *_saved_round(receipt, 0, action="assess"),
            raw,
            action_index=0,
            parent_index=0,
        )


def test_saved_children_reenter_assessment_and_selection_as_distinct_occurrences():
    receipt = artificial_receipt()
    sources = _saved_round(receipt, 0, 2)
    raw = receipt.to_json().encode()
    bindings = [
        _json(
            bind_round_redesign(*sources, raw, action_index=action, parent_index=parent)
        )
        for action, parent in ((1, 2), (0, 0))
    ]
    pool = receive_round_redesign_batch(
        *sources, raw, bindings, snapshot_id="next-pool"
    )
    restored = AssessmentSet.from_json(pool.to_json())
    assert [item.proposal.sequence for item in restored.inputs] == [
        "KAAAA",
        "LAAAA",
        "",
        "KAAAA",
    ]
    first, last = (restored.inputs[i].proposal.context for i in (0, 3))
    assert [
        (
            context["redesign_action"]["parent_token"],
            context["redesign_action"]["action_index"],
            context["generation"]["receipt_id"],
            context["generation"]["child_occurrence"],
            context["generation"]["trace_row"],
        )
        for context in (first, last)
    ] == [
        ("input-2", 1, receipt.content_id, 2, 1),
        ("input-4", 0, receipt.content_id, 1, 0),
    ]
    assert first["redesign_action"]["parent_snapshot_id"] == "before-redesign"
    assert restored.runs == ()

    adapter = InventedAdapter()
    configured = method(adapter)
    profile = replace(configured.profile, input_contract={"min_length": 1})
    assessed = assess(
        restored.inputs,
        method=replace(configured, profile=profile),
        execution=AssessmentExecution("controlled-fixture"),
        snapshot_id="child-assessment",
        run_id="test-children",
    )
    assert assessed.inputs == restored.inputs
    assert adapter.calls[0].requested_tokens == ("input-0", "input-1", "input-3")
    report = select_assessments(
        assessed,
        policy={
            "purpose": "Exercise new evidence on returned proposals",
            "checks": {
                "marker": {
                    "run": "test-children",
                    "output": "index",
                    "operator": ">",
                    "threshold": -3,
                }
            },
            "select_when": [{"marker": "met"}],
        },
    )
    assert report.selected == ("input-0", "input-1", "input-3")
    next_sources = (assessed.to_json().encode(), report.to_json().encode(), b"[]")
    assert verify_round(*next_sources, _json(prepare_round(*next_sources)))[
        "selected"
    ] == ["input-0", "input-1", "input-3"]

    with pytest.raises(ValueError, match="distinct actions and receipt parents"):
        receive_round_redesign_batch(
            *sources, raw, bindings[:1] * 2, snapshot_id="next-pool"
        )
    with pytest.raises(ValueError, match="Saved analogue receipt digest mismatch"):
        receive_round_redesign_batch(
            *sources, raw + b"\n", bindings, snapshot_id="next-pool"
        )


def _mixed_round_inputs():
    class PartialAdapter(InventedAdapter):
        def execute(self, request, execution):
            run = super().execute(request, execution)
            (token,) = request.requested_tokens
            if request.snapshot_id == "current-child":
                return replace(
                    run,
                    rows=(ProviderRow(token, {"signal": 3.0}),),
                    details={
                        "output_status": {
                            token: {
                                "membership": {
                                    "status": "condition_not_met",
                                    "reason": "Fixture omits the label",
                                }
                            }
                        }
                    },
                )
            if token == "input-1":
                return replace(run, rows=(ProviderRow(token, {"signal": -4.0}),))
            return run

    def saved_round(assessment, policy, requests):
        report = select_assessments(assessment, policy=policy)
        files = (
            assessment.to_json().encode(),
            report.to_json().encode(),
            _json(requests),
        )
        return (*files, _json(prepare_round(*files)))

    original = artificial_receipt()
    first = _saved_round(original, 0)
    initial = AssessmentSet.from_json(first[0])
    planning_policy = SelectionReport.from_json(first[1]).policy
    requests = json.loads(first[2]) + [
        {"token": token, "action": "assess", "reason": "Record the original result"}
        for token in ("input-2", "input-1")
    ]
    source = saved_round(initial, planning_policy, requests)
    adapter = PartialAdapter()
    configured = method(adapter, replace(method().profile, version=2))
    execution = AssessmentExecution("controlled-fixture")

    def assess_action(files, index, name):
        return assess_round_action(
            *files,
            action_index=index,
            method=configured,
            execution=execution,
            snapshot_id=name,
            run_id=name,
        )

    earlier = [assess_action(source, index, f"earlier-{index}") for index in (1, 2)]
    adapter.calls.clear()
    redesign_calls = []

    def redesign(parent, snapshot_id):
        redesign_calls.append((parent, snapshot_id))
        return replace(_single_parent_receipt(original), snapshot_id=snapshot_id)

    raw, binding = redesign_round_action(
        *source, action_index=0, adapter=redesign, snapshot_id="redesign-fixture"
    )
    binding_bytes = _json(binding)
    children = receive_round_redesign_batch(
        *source, raw, [binding_bytes], snapshot_id="new-children"
    )
    assert [item.proposal.sequence for item in children.inputs] == ["", "KAAAA"]
    child = children.inputs[1].proposal
    inputs = prepare_sequences(
        (initial.inputs[2].proposal, child, initial.inputs[1].proposal)
    )
    planning = replace(initial.runs[0], rows=(), views={}, requested_tokens=())
    pending = AssessmentSet("mixed-pool", inputs, initial.profiles, (planning,))
    destination = saved_round(
        pending,
        planning_policy,
        [
            {
                "token": "input-1",
                "action": "assess",
                "reason": "Assess the redesigned child",
            }
        ],
    )
    current = assess_action(destination, 0, "current-child")
    current_bytes = current.to_json().encode()
    current_result = {
        "action_index": 0,
        "result_bytes": current_bytes,
        "result_sha256": sha256(current_bytes).hexdigest(),
    }
    assert redesign_calls == [(initial.inputs[4].proposal, "redesign-fixture")]
    assert [call.requested_tokens for call in adapter.calls] == [("input-1",)]
    links = [_reuse_link(earlier[0], "input-0"), _reuse_link(earlier[1], "input-2")]
    options = {
        "method_fingerprint": configured.fingerprint,
        "execution_description": execution.describe(),
        "snapshot_id": "mixed-assessment",
        "run_id": "mixed-method",
    }
    return source, destination, links, current_result, options, raw, binding_bytes


def test_mixed_round_selects_with_one_check_and_preserves_both_origins(monkeypatch):
    from peptidemt import round_assessment

    source, destination, links, current, options, _, _ = _mixed_round_inputs()

    def unexpected(*args, **kwargs):
        raise AssertionError("Saved mixed-round receiving dispatched an evaluator")

    monkeypatch.setattr(round_assessment, "assess", unexpected)
    mixed = reuse_round_assessments(
        source, destination, links, destination_results=[current], **options
    )
    (run,) = mixed.runs
    assert [row.token for row in run.rows] == ["input-0", "input-1", "input-2"]
    assert [row.values["signal"] for row in run.rows] == [-2.0, 3.0, -4.0]
    assert run.views["input-0"]["provider_id"] == "input-2"
    assert run.views["input-2"]["provider_id"] == "input-1"
    assert (
        mixed.inputs[1].proposal.context["redesign_action"]["parent_token"] == "input-4"
    )
    report = select_assessments(
        mixed,
        policy={
            "purpose": "Apply one check to saved and new results",
            "checks": {
                "score": {
                    "run": "mixed-method",
                    "output": "index",
                    "operator": ">=",
                    "threshold": -2,
                }
            },
            "select_when": [{"score": "met"}],
        },
    )
    assert report.selected == ("input-0", "input-1")
    field = next(
        value
        for value in mixed.values
        if value.token == "input-1" and value.output_key == "membership"
    )
    assert field.value is None and field.status_reason == "Fixture omits the label"

    files = mixed.to_json().encode(), report.to_json().encode(), b"[]"
    round_bytes = _json(prepare_round(*files))
    review = review_round(*files, round_bytes, include_proposal_details=True)
    origin = review["candidates"][1]["context"]["redesign_action"]
    assert origin["parent_token"] == "input-4"
    assert origin == mixed.inputs[1].proposal.context["redesign_action"]
    saved, child, rejected = [item["checks"]["score"] for item in review["candidates"]]
    assert saved["round_reuse"]["saved_assessment_sha256"] == links[0]["result_sha256"]
    assert (
        child["round_assessment"]["saved_assessment_sha256"] == current["result_sha256"]
    )
    assert (
        rejected["round_reuse"]["saved_assessment_sha256"] == links[1]["result_sha256"]
    )
    assert verify_round(*files, round_bytes)["selected"] == ["input-0", "input-1"]


def test_mixed_round_refuses_unbound_duplicate_or_incompatible_results():
    source, destination, links, current, options, _, _ = _mixed_round_inputs()

    def receive(results, reuse=links):
        return reuse_round_assessments(
            source, destination, reuse, destination_results=results, **options
        )

    with pytest.raises(ValueError, match="distinct occurrences"):
        receive([current, current])
    with pytest.raises(ValueError, match="distinct occurrences"):
        receive([current], [{**links[0], "destination_token": "input-1"}, links[1]])
    with pytest.raises(ValueError, match="digest mismatch"):
        receive([{**current, "result_bytes": current["result_bytes"] + b" "}])
    with pytest.raises(ValueError, match="verified round candidate pool"):
        receive([{k: links[0][k] for k in current} | {"action_index": 0}])

    saved = AssessmentSet.from_json(current["result_bytes"])
    (run,) = saved.runs
    changed = replace(run, provenance=replace(run.provenance, bundle_id="other"))
    raw = replace(saved, runs=(changed,)).to_json().encode()
    with pytest.raises(
        ValueError, match="different provider, bundle or evidence scope"
    ):
        receive(
            [{**current, "result_bytes": raw, "result_sha256": sha256(raw).hexdigest()}]
        )
    failed = replace(
        run,
        rows=(),
        operation_failure="controlled_failure",
        details={"assessment_request": run.details["assessment_request"]},
    )
    raw = replace(saved, runs=(failed,)).to_json().encode()
    (mixed,) = receive(
        [{**current, "result_bytes": raw, "result_sha256": sha256(raw).hexdigest()}]
    ).runs
    assert [row.token for row in mixed.rows] == ["input-0", "input-2"]
    assert mixed.operation_failure is None
    assert mixed.failures == {"input-1": "operation_failure:controlled_failure"}
