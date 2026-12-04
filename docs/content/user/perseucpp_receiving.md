(perseucpp-receiving)=
# Receive PerseuCPP assessments

The provisional source API receives saved native PerseuCPP CPP and conditional
efficiency results into the same `AssessmentSet` used for other peptide functions.
It preserves complete input occurrences, evaluated views, native values and
failures. Reading results does not run a predictor or calibrate its scores.

## Scientific-use status

D71 accepts the exact received native resource for **experimental CPP supporting
evidence**, with conditional efficiency retained as an **auxiliary unvalidated
hypothesis**. Preserve the native fields, thresholds, evaluated views and
conditions. Efficiency supplies no primary scientific eligibility gate or
optimization objective. Scores are not calibrated biological probabilities or
quantitative uptake/cytosolic delivery, and full chemistry remains unassessed.

The repository importance table and source agree exactly with the received
546-feature classifier; its relation to the paper's 522-feature main variant
remains unresolved. No published benchmark metric is inherited. Future bounded
cases are not limited to the technical controls, but retain their concrete
question, input/interpretation scope and actual load/unique-sequence-stage ledger.
Original qualification identities and spent ledgers stay unchanged.

## CPP probability and percentage display

Native `prob_cpp` addresses CPP class membership according to the model. A finite
value within [0,1] may be shown as `100 * prob_cpp` percent, retaining its original
value and provenance. Biological calibration remains unestablished: this is not a
measured uptake fraction or quantitative physicochemical property. `prob_eff`
retains its separate conditional High/Low-class meaning and is not another CPP
probability or quantitative uptake. No selector/calibrator or new output field
is introduced. The [D72 case](https://git.uibcdf.org/MolI/peptidemt/src/commit/b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e/devguide/cpp_C1_2026_11_15.md) completes a
finite three-core example; its raw scores and detailed receipts stay private.

## Receive a saved result with duplicates

All sequences/values below are **invented example data**. No model runs.
The native CSV has two unique sequence rows; the input has three occurrences.
Because this CSV has no occurrence IDs, supply the row correspondence explicitly:

```python
from peptidemt import (
    AssessmentSet,
    Provenance,
    import_perseucpp_assessments,
    prepare_sequences,
)

inputs = prepare_sequences(["RRR", "AAA", "RRR"])
csv_text = (
    "seq,prob_cpp,Classification_cpp,prob_eff,Classification_eff\n"
    "AAA,0.2,0,,-\n"
    "RRR,0.5,1,0.5,High\n"
)
result = import_perseucpp_assessments(
    csv_text,
    inputs,
    snapshot_id="invented-perseucpp-example",
    run_id="invented-saved-result",
    provenance=Provenance("invented-provider", "no-model", "controlled-fixture"),
    views={item.token: {"sequence": item.proposal.sequence} for item in inputs},
    row_tokens={0: ("input-1",), 1: ("input-0", "input-2")},
)
assert len(result.inputs) == len(result.runs[0].rows) == 3
assert len(result.runs[0].details["perseucpp_csv"]["records"]) == 2
assert result.runs[0].details["perseucpp_csv"]["csv_text"] == csv_text
assert any(value.status == "condition_not_met" for value in result.values)
saved = result.to_json()
assert AssessmentSet.from_json(saved).to_json() == saved
```

`row_tokens` indexes zero-based CSV **data records**, excluding the header and
including blank records. It declares correspondence; the reader cannot certify
it from CSV alone. Declare views independently of the output. Unmapped records
remain unmatched evidence, even when a sequence matches an input. Duplicate
headers/sequences never replace occurrence tokens. One row representing several
occurrences creates no new prediction, scientific observation or attribution.

The four outputs are `cpp_score`, `cpp_label`, `uptake_score` and `uptake_label`.
Scores retain native classifier meaning; efficiency is a conditional High/Low
classification, not measured uptake, cytosolic delivery or affinity. Native CSV
strings and typed values coexist. A positive CPP label uses the original inclusive
0.5 threshold. No global AMP preprocessing or combined score is applied.

## Conditional outputs and partial failure

Consistent CPP-negative rows have conditionally unavailable efficiency fields;
absence does not mean Low. Positive rows with missing efficiency retain an unknown
cause unless the producer reports it. Unexpected efficiency values in a negative
branch remain raw evidence with failed receiving. Header-only CSV alone proves
no scientific evaluated-empty operation.

For a known efficiency-only failure, preserve the cause and declare field-local
status through the existing profile-version-2 `details["output_status"]` mapping:

```python
partial_details = {
    "operation_outcome": "partial",
    "native_operation_failure": "reported_efficiency_failure",
    "output_status": {
        "input-0": {
            "uptake_score": {
                "status": "failed",
                "reason": "Producer reports efficiency failure",
            },
            "uptake_label": {
                "status": "failed",
                "reason": "Producer reports efficiency failure",
            },
        }
    },
}
```

Pass that mapping as `details=partial_details` when receiving the matching saved
operation. Completed CPP fields keep their independent checks. Explicit statuses
are retained. Use `operation_failure` for a failure applying to the whole operation;
it invalidates all returned fields. Original malformed/ambiguous/extra CSV cells,
missing rows and genuine zero remain visible rather than silently repaired.

Technical canonical-view checks are not biological applicability. Explicit parent
chemistry is retained as unassessed; a sequence match alone does not establish
full chemical identity. General conversions and verified mappings belong to
MolSysMT. `passes_checks` describes receiving consistency, not scientific admission.

## Run the built-in isolated CPU adapter

`perseucpp_method(bundle=...)` now supplies the native CPU adapter. Explicitly
receive trusted local source/model bytes and a matching installed worker before
execution. There is no automatic acquisition, installation or scientific admission.
The bundle requires absolute `source_root`, `cpp_model_path` and
`efficiency_model_path`; exact SHA-256 identities for source files, both models
and their ordered features; `source_commit`, `python_version`, all selected
`expected_versions` and a `use_reference`. Construction performs no file I/O.

The following is an execution template, not a model-free example. The caller
must supply `received_bundle` and `received_worker_python` from its actual
receiving record; neither placeholder declares a resource accepted:

```python
from peptidemt import (
    AssessmentLimits,
    PerseuCPPBundle,
    PythonAssessmentExecution,
    assess,
    perseucpp_method,
)

bundle = PerseuCPPBundle(**received_bundle)
method = perseucpp_method(bundle=bundle)
execution = PythonAssessmentExecution(
    received_worker_python,
    AssessmentLimits(
        max_records=6,
        max_model_evaluations=8,
        cpu_ids=(0,),
        threads=1,
        wall_seconds=90,
        cpu_seconds=60,
        address_space_bytes=8 * 1024**3,
        rss_stop_bytes=2 * 1024**3,
        min_available_memory_bytes=8 * 1024**3,
        max_output_bytes=16 * 1024**2,
    ),
)
result = assess(inputs, method=method, execution=execution)
saved = result.to_json()
```

Here `max_model_evaluations` bounds unique **sequence-stage rows**: CPP plus
conditional efficiency. Duplicate occurrences share evaluations. It does not
count batches. The original native function loads both artifacts first; loads
are recorded separately even when efficiency has no positive subset. Limits
are resource bounds, not scientific execution authority or applicability.

The worker verifies exact consumer/native source, artifact and runtime identity
before loading. It keeps native preprocessing/thresholds, independently maps
the feature-table order, and preserves completed CPP if later efficiency fails.
Separate stage checkpoints support bounded-process recovery. Native-negative
efficiency remains `condition_not_met`; no Low score is fabricated. The known
no-positive source error is handled only with explicit completed-stage evidence.
Warnings/diagnostics, native feature/output data and started/completed counters
are retained in run details. Optional host attribution describes only completed
branches; capture failure preserves scientific output. Fresh `AssessmentSet`
reading needs no source, pickle, runtime engine, worker or live Ackredit provider.

The exact modern case has finite technical qualification. Cross-version sklearn
persistence warnings remain; the adapter does not repair descriptors, calibrate
uptake, support full chemistry or establish independent predictive accuracy.

## Configure an explicit adapter

`perseucpp_method(adapter, configuration=..., adapter_id=...)` creates an inspectable
method with the native profile for the existing [configured `assess` API](assessment_execution.md).
Supply trusted adapter code implementing `execute(request, execution)`; it can
reuse `import_perseucpp_assessments(...).runs[0]` to receive its actual output.
Method construction/inspection never invoke the adapter or discover an engine.

The explicit-adapter extension remains available alongside the built-in bundle
route. Execution settings, exact identities, views, branch/call accounting,
failure handling and attribution belong to each adapter and its actual
qualification. Do not combine `adapter=` and `bundle=` or silently override the
built-in native configuration. Saved results contain description data, not
executable adapter code; fresh reading requires no PerseuCPP engine or model.
