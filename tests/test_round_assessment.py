"""Run, save and recover explicit actions using controlled adapters."""

import json
from dataclasses import replace
from hashlib import sha256

import pytest
from test_assessment_methods import InventedAdapter, method
from test_design_round_api import _manual_sources, _sources

from peptidemt import (
    AssessmentExecution,
    AssessmentSet,
    OutputDefinition,
    ProviderRow,
    SelectionReport,
    SequenceRecord,
    assess_round_action,
    compose_assessments,
    prepare_manual_round,
    prepare_round,
    prepare_sequences,
    reuse_round_assessment,
    reuse_round_assessments,
    review_round,
    select_assessments,
    verify_round,
    verify_round_assessment,
)


@pytest.fixture
def round_sources():
    source = _sources()
    return (*source, json.dumps(prepare_round(*source)).encode())


def _run(files, configured, **options):
    settings = {
        "action_index": 0,
        "method": configured,
        "execution": AssessmentExecution("controlled-fixture"),
        "snapshot_id": "round-result",
        "run_id": "follow-up",
    }
    return assess_round_action(*files, **{**settings, **options})


def test_only_requested_occurrence_is_evaluated_and_recovery_reuses_it(round_sources):
    adapter = InventedAdapter()
    configured = method(adapter)
    output = _run(round_sources, configured)
    source = AssessmentSet.from_json(round_sources[0])
    assert output.inputs == source.inputs
    assert len(adapter.calls) == 1 and adapter.calls[0].requested_tokens == ("input-1",)
    (run,) = output.runs
    assert (
        run.failures == {}
        and ("follow-up", "input-0", None, "not_requested") in output.findings
    )
    assert output.details["round_action"]["reason"] == "Review the saved occurrence"
    raw = output.to_json().encode()
    pin = sha256(raw).hexdigest()
    recovered = _run(round_sources, configured, reuse=(raw, pin))
    assert recovered.to_json().encode() == raw and len(adapter.calls) == 1
    combined = compose_assessments(
        [(source, ["saved"]), (recovered, ["follow-up"])], snapshot_id="next-round"
    )
    assert combined.runs[1] == run
    with pytest.raises(ValueError, match="digest mismatch"):
        _run(round_sources, configured, reuse=(raw + b" ", pin))
    with pytest.raises(ValueError, match="differs from the verified"):
        _run(round_sources, configured, action_index=2, reuse=(raw, pin))
    with pytest.raises(ValueError, match="differs from the verified"):
        _run(
            round_sources,
            configured,
            execution=AssessmentExecution("another"),
            reuse=(raw, pin),
        )
    assert len(adapter.calls) == 1


def test_manual_round_assessment_recovers_the_chosen_occurrence():
    source = _manual_sources()
    files = (*source, json.dumps(prepare_manual_round(*source)).encode())
    adapter = InventedAdapter()
    output = _run(files, method(adapter))
    assert [call.requested_tokens for call in adapter.calls] == [("input-1",)]
    assert output.details["round_action"]["reason"] == "Inspect the repeat"

    raw = output.to_json().encode()
    recovered = verify_round_assessment(
        *files, raw, action_index=0, result_sha256=sha256(raw).hexdigest()
    )
    assert recovered.to_json().encode() == raw
    assert len(adapter.calls) == 1


def test_incomplete_action_is_retained_without_dispatch(round_sources):
    adapter = InventedAdapter()
    configured = method(adapter)
    profile = replace(configured.profile, input_contract={"min_length": 1})
    output = _run(round_sources, replace(configured, profile=profile), action_index=1)
    assert not adapter.calls
    assert output.runs[0].requested_tokens == ()
    assert "input-2" in output.runs[0].failures
    assert "input-0" not in output.runs[0].failures


@pytest.mark.parametrize("unavailable", [True, False])
def test_recovery_preserves_refusal_or_failure_without_retry(
    round_sources, unavailable, monkeypatch
):
    from peptidemt import _diagnostics

    monkeypatch.setattr(_diagnostics.bundle, "warn", lambda _: None)

    class RefusingAdapter(InventedAdapter):
        def execute(self, request, execution):
            if not unavailable:
                self.calls.append(request)
                raise OSError("invented failure")
            run = super().execute(request, execution)
            return replace(run, rows=(), operation_failure="runtime_unavailable")

    adapter = RefusingAdapter()
    configured = method(adapter)
    outcome = _run(round_sources, configured)
    assert outcome.runs[0].operation_failure == (
        "runtime_unavailable" if unavailable else "adapter_failure"
    )
    raw = outcome.to_json().encode()
    assert (
        _run(round_sources, configured, reuse=(raw, sha256(raw).hexdigest()))
        .to_json()
        .encode()
        == raw
    )
    assert len(adapter.calls) == 1


def test_partial_return_stays_visible(round_sources):
    configured = method()
    profile = replace(
        configured.profile,
        outputs=(
            *configured.profile.outputs,
            OutputDefinition("absent", "absent", "Unreturned control field"),
        ),
    )
    output = _run(round_sources, replace(configured, profile=profile))
    actual = {value.output_key: value for value in output.values}
    assert actual["index"].value == -2.0 and actual["absent"].value is None


def test_saved_only_verification_uses_the_original_request_record(
    round_sources, monkeypatch
):
    from peptidemt import round_assessment

    output = _run(round_sources, method())

    def unexpected(*args, **kwargs):
        raise AssertionError("Saved verification dispatched or reconstructed a method")

    monkeypatch.setattr(round_assessment, "assess", unexpected)
    monkeypatch.setattr(round_assessment, "AssessmentMethod", unexpected)

    def check(result, **overrides):
        raw = result.to_json().encode()
        options = {"action_index": 0, "result_sha256": sha256(raw).hexdigest()}
        return verify_round_assessment(*round_sources, raw, **{**options, **overrides})

    assert check(output).to_json() == output.to_json()
    with pytest.raises(ValueError, match="digest mismatch"):
        check(output, result_sha256="0" * 64)
    with pytest.raises(ValueError, match="round action scope"):
        check(output, action_index=2)
    (run,) = output.runs
    request = run.details["assessment_request"]
    changed_method = {**request["method"], "method_id": "different-method"}
    forged = replace(
        run,
        details={
            **run.details,
            "assessment_request": {**request, "method": changed_method},
        },
    )
    with pytest.raises(ValueError, match="differs from the verified configuration"):
        check(replace(output, runs=(forged,)))

    unrequested = replace(run, requested_tokens=())
    with pytest.raises(ValueError, match="round action scope"):
        check(replace(output, runs=(unrequested,)))


def test_invalid_round_or_unhandled_operation_refuses_before_dispatch(round_sources):
    adapter = InventedAdapter()
    with pytest.raises(ValueError, match="Saved draft differs"):
        _run(
            (*round_sources[:2], round_sources[2] + b" ", round_sources[3]),
            method(adapter),
        )
    assessment, selection, requests, _ = round_sources
    entries = json.loads(requests)
    entries[0]["action"] = "redesign"
    request_data = json.dumps(entries).encode()
    new_round = json.dumps(prepare_round(assessment, selection, request_data)).encode()
    with pytest.raises(ValueError, match="requires an assess action"):
        _run((assessment, selection, request_data, new_round), method(adapter))
    assert not adapter.calls


def _destination_round(round_sources, proposals):
    original = AssessmentSet.from_json(round_sources[0])
    inputs = prepare_sequences(proposals)
    run = replace(
        original.runs[0],
        rows=tuple(ProviderRow(item.token, {"score": 0.8}) for item in inputs),
        views={item.token: {"sequence": item.proposal.sequence} for item in inputs},
    )
    destination = AssessmentSet("destination", inputs, original.profiles, (run,))
    policy = SelectionReport.from_json(round_sources[1]).policy
    selection = select_assessments(destination, policy=policy)
    sources = destination.to_json().encode(), selection.to_json().encode(), b"[]"
    return (*sources, json.dumps(prepare_round(*sources)).encode())


def _reuse(source, destination, prior, **overrides):
    raw = prior.to_json().encode()
    (run,) = prior.runs
    request = run.details["assessment_request"]
    action = prior.details["round_action"]
    arguments = {
        "result_sha256": sha256(raw).hexdigest(),
        "action_index": action["index"],
        "destination_token": "input-0",
        "method_fingerprint": request["method_fingerprint"],
        "execution_description": request["execution"],
        "expected_view": run.views.get(action["token"]),
        "snapshot_id": "reused-assessment",
        "run_id": "reused",
    }
    return reuse_round_assessment(
        source, destination, raw, **{**arguments, **overrides}
    )


def test_reuse_moves_a_partial_result_and_preserves_the_native_id(
    round_sources, monkeypatch
):
    from peptidemt import round_assessment

    class PartialAdapter(InventedAdapter):
        def execute(self, request, execution):
            run = super().execute(request, execution)
            (token,) = run.requested_tokens
            return replace(
                run,
                rows=(ProviderRow(token, {"signal": -2.0, "native_id": token}),),
                views={token: {"sequence": request.views[token]["sequence"]}},
                details={
                    **run.details,
                    "output_status": {
                        token: {
                            "membership": {
                                "status": "condition_not_met",
                                "reason": "invented conditional head",
                            }
                        }
                    },
                },
            )

    adapter = PartialAdapter()
    profile = replace(method().profile, version=2, id_field="native_id")
    configured = method(adapter, profile)
    prior = _run(round_sources, configured)
    destination = _destination_round(
        round_sources,
        (SequenceRecord("ACD", source="other-source"), SequenceRecord(None), "ACD"),
    )

    def unexpected(*args, **kwargs):
        raise AssertionError("Reuse ran or reconstructed an adapter")

    monkeypatch.setattr(round_assessment, "assess", unexpected)
    monkeypatch.setattr(round_assessment, "AssessmentMethod", unexpected)
    reused = _reuse(round_sources, destination, prior, destination_token="input-2")
    assert len(adapter.calls) == 1
    assert reused.values == tuple(
        replace(value, run_id="reused", token="input-2") for value in prior.values
    )
    assert reused.values[0].passes_checks
    assert reused.values[1].status_reason == "invented conditional head"
    (run,) = reused.runs
    assert run.provenance == prior.runs[0].provenance
    assert (
        run.rows[0].values["native_id"]
        == run.views["input-2"]["provider_id"]
        == "input-1"
    )
    assert run.details["source_run_details"] == prior.runs[0].details
    origin = run.details["round_reuse"]
    assert origin["source_action"]["token"] == "input-1"
    assert origin["source_evaluated_view"] == {"sequence": "ACD"}
    assert origin["destination_token"] == "input-2" and origin["status"] == "reused"
    assert origin["result_file_sha256"] == sha256(prior.to_json().encode()).hexdigest()

    pool = AssessmentSet.from_json(destination[0])
    combined = compose_assessments(
        [(pool, ["saved"]), (reused, ["reused"])], snapshot_id="combined"
    )
    policy = {
        "purpose": "Review saved functional evidence",
        "checks": {
            "index": {
                "run": "reused",
                "output": "index",
                "operator": ">=",
                "threshold": -2.0,
            },
            "label": {"run": "reused", "output": "membership", "equals": True},
        },
        "select_when": [{"index": "met", "label": "unresolved"}],
    }
    report = select_assessments(combined, policy=policy)
    assert report.selected == ("input-2",)
    raw = combined.to_json().encode(), report.to_json().encode(), b"[]"
    assert verify_round(*raw, json.dumps(prepare_round(*raw)).encode())["selected"] == [
        "input-2"
    ]


@pytest.mark.parametrize(
    ("proposal", "expected_view", "reason"),
    [
        (
            SequenceRecord("ACDA", context={"redesign_action": "input-1"}),
            {"sequence": "ACD", "provider_id": "input-1"},
            "linked_proposal_differs",
        ),
        (
            SequenceRecord("ACD", source="independent"),
            {"sequence": "ACD", "provider_id": "input-1"},
            "linked_proposal_differs",
        ),
        (
            "ACD",
            {"sequence": "ACD", "provider_id": "alternate"},
            "evaluated_view_differs",
        ),
    ],
)
def test_reuse_keeps_a_changed_proposal_or_view_unresolved(
    round_sources, proposal, expected_view, reason
):
    prior = _run(round_sources, method())
    destination = _destination_round(round_sources, (proposal, "ACD"))
    reused = _reuse(round_sources, destination, prior, expected_view=expected_view)
    assert reused.values == ()
    assert reused.runs[0].details["round_reuse"]["status"] == reason
    assert reused.runs[0].requested_tokens == ()
    assert reused.runs[0].views == {}
    assert ("reused", "input-0", None, "not_requested") in reused.findings


def test_reused_input_refusal_remains_attached_to_the_moved_occurrence(round_sources):
    configured = method(
        profile=replace(method().profile, input_contract={"min_length": 1})
    )
    prior = _run(round_sources, configured, action_index=1)
    destination = _destination_round(round_sources, (SequenceRecord(None),))
    reused = _reuse(round_sources, destination, prior)
    assert reused.runs[0].requested_tokens == () and reused.runs[0].rows == ()
    assert reused.runs[0].failures["input-0"] == prior.runs[0].failures["input-2"]


def test_reuse_requires_exact_configuration_and_verified_inputs(round_sources):
    configured = method()
    prior = _run(round_sources, configured)
    destination = _destination_round(round_sources, ("ACD",))
    changed_method = replace(configured, configuration={"setting": "other"})
    for change in (
        {"method_fingerprint": changed_method.fingerprint},
        {"execution_description": AssessmentExecution("other").describe()},
        {
            "execution_description": AssessmentExecution(
                "controlled-fixture", {"setting": True}
            ).describe()
        },
    ):
        with pytest.raises(ValueError, match="Intended method or execution differs"):
            _reuse(round_sources, destination, prior, **change)
    with pytest.raises(ValueError, match="digest mismatch"):
        _reuse(round_sources, destination, prior, result_sha256="0" * 64)
    with pytest.raises(ValueError, match="round action scope"):
        _reuse(round_sources, destination, prior, action_index=2)
    with pytest.raises(ValueError, match="Destination token"):
        _reuse(round_sources, destination, prior, destination_token="input-5")
    stale = (*destination[:2], b"[]\n", destination[3])
    with pytest.raises(ValueError, match="Saved draft differs"):
        _reuse(round_sources, stale, prior)


def test_reuse_refuses_evidence_outside_the_original_action(round_sources):
    prior = _run(round_sources, method())
    (run,) = prior.runs
    amended = replace(run, rows=(*run.rows, ProviderRow("input-2", {"signal": 4.0})))
    prior = replace(prior, runs=(amended,))
    destination = _destination_round(round_sources, ("ACD", "ACD", "ACD"))
    with pytest.raises(ValueError, match="outside its assessment action"):
        _reuse(round_sources, destination, prior, destination_token="input-2")


def _reuse_link(result, destination_token):
    raw = result.to_json().encode()
    action = result.details["round_action"]
    return {
        "action_index": action["index"],
        "destination_token": destination_token,
        "result_bytes": raw,
        "result_sha256": sha256(raw).hexdigest(),
        "expected_view": result.runs[0].views.get(action["token"]),
    }


def _controlled_batch(round_sources):
    class PartialAdapter(InventedAdapter):
        def execute(self, request, execution):
            run = super().execute(request, execution)
            (token,) = run.requested_tokens
            if token == "input-2":
                return replace(run, rows=(), operation_failure="runtime_unavailable")
            provenance = replace(run.provenance, details={"original_token": token})
            if token == "input-0":
                return replace(run, provenance=provenance)
            return replace(
                run,
                provenance=provenance,
                rows=(ProviderRow(token, {"signal": -2.0}),),
                details={
                    "output_status": {
                        token: {
                            "membership": {
                                "status": "condition_not_met",
                                "reason": "fixture condition",
                            }
                        }
                    }
                },
            )

    configured = method(PartialAdapter(), replace(method().profile, version=2))
    execution = AssessmentExecution("controlled-fixture")
    saved = [
        _run(
            round_sources,
            configured,
            execution=execution,
            action_index=index,
            snapshot_id=f"original-{index}",
            run_id=f"original-run-{index}",
        )
        for index in range(3)
    ]
    previous = AssessmentSet.from_json(round_sources[0]).inputs
    destination = _destination_round(
        round_sources,
        (
            previous[2].proposal,
            previous[0].proposal,
            SequenceRecord("ACD", source="new origin"),
            previous[1].proposal,
        ),
    )
    links = [
        _reuse_link(result, token)
        for result, token in zip(saved, ("input-3", "input-0", "input-1"), strict=True)
    ]
    options = {
        "method_fingerprint": configured.fingerprint,
        "execution_description": execution.describe(),
        "snapshot_id": "batch-reuse",
        "run_id": "batch",
    }
    return round_sources, destination, links, options


@pytest.fixture
def batch_inputs(round_sources, monkeypatch):
    from peptidemt import _diagnostics

    monkeypatch.setattr(_diagnostics.bundle, "warn", lambda warning: None)
    return _controlled_batch(round_sources)


def test_reused_batch_selects_multiple_candidates_and_scopes_failure(
    batch_inputs, monkeypatch
):
    from peptidemt import round_assessment

    def unexpected(*args, **kwargs):
        raise AssertionError("Batch reuse dispatched an evaluator")

    monkeypatch.setattr(round_assessment, "assess", unexpected)
    source, destination, links, options = batch_inputs
    result = reuse_round_assessments(source, destination, links, **options)
    (run,) = result.runs
    assert [row.token for row in run.rows] == ["input-1", "input-3"]
    assert run.requested_tokens == ("input-0", "input-1", "input-3")
    assert run.operation_failure is None
    assert run.failures == {"input-0": "operation_failure:runtime_unavailable"}
    assert (
        run.details["source_runs"]["input-0"]["operation_failure"]
        == "runtime_unavailable"
    )
    assert run.details["source_runs"]["input-3"]["provenance"]["details"] == {
        "original_token": "input-1"
    }
    assert [
        (value.token, value.value)
        for value in result.values
        if value.output_key == "index"
    ] == [
        ("input-1", -2.0),
        ("input-3", -2.0),
    ]
    assert result.values[-1].status_reason == "fixture condition"

    report = select_assessments(
        result,
        policy={
            "purpose": "Apply one check to the reused batch",
            "checks": {
                "score": {
                    "run": "batch",
                    "output": "index",
                    "operator": ">=",
                    "threshold": -2,
                }
            },
            "select_when": [{"score": "met"}],
        },
    )
    assert report.selected == ("input-1", "input-3")
    files = result.to_json().encode(), report.to_json().encode(), b"[]"
    review = review_round(*files, json.dumps(prepare_round(*files)).encode())
    checks = [candidate["checks"]["score"] for candidate in review["candidates"]]
    assert checks[0]["reasons"] == [
        "reported_failure:operation_failure:runtime_unavailable"
    ]
    assert checks[2]["outcome"] == "unresolved" and "round_reuse" not in checks[2]
    assert checks[1]["round_reuse"]["source_token"] == "input-0"
    assert checks[3]["round_reuse"]["source_token"] == "input-1"


def test_reused_batch_checks_all_links_and_preserves_unmatched_views(batch_inputs):
    source, destination, links, options = batch_inputs
    changed = [*links[:-1], {**links[-1], "expected_view": {"sequence": "AA"}}]
    (run,) = reuse_round_assessments(source, destination, changed, **options).runs
    assert [row.token for row in run.rows] == ["input-3"]
    assert (
        run.details["round_reuse_batch"]["input-1"]["status"]
        == "evaluated_view_differs"
    )
    with pytest.raises(ValueError, match="distinct source and destination"):
        reuse_round_assessments(source, destination, [*links, links[0]], **options)
    with pytest.raises(ValueError, match="distinct source and destination"):
        reuse_round_assessments(
            source,
            destination,
            [links[0], {**links[1], "destination_token": "input-3"}],
            **options,
        )
    with pytest.raises(ValueError, match="digest mismatch"):
        reuse_round_assessments(
            source,
            destination,
            [*links[:-1], {**links[-1], "result_sha256": "0" * 64}],
            **options,
        )


def test_reused_batch_refuses_a_different_bundle(batch_inputs):
    source, destination, links, options = batch_inputs
    saved = AssessmentSet.from_json(links[-1]["result_bytes"])
    (run,) = saved.runs
    amended = replace(
        saved,
        runs=(replace(run, provenance=replace(run.provenance, bundle_id="other")),),
    )
    incompatible = [*links[:-1], _reuse_link(amended, "input-1")]
    with pytest.raises(
        ValueError, match="different provider, bundle or evidence scope"
    ):
        reuse_round_assessments(source, destination, incompatible, **options)
