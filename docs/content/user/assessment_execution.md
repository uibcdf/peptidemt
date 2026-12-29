(assessment-execution)=
# Configured functional assessment

The provisional development API separates the scientific method from execution
settings. `assess` returns an `AssessmentSet`; it does not select peptides or
combine scores. Functions remain extensible, and one method can return several
outputs. Existing `assess_macrel`, readers and selectors retain their contracts.

## Interpreting CPP class scores

**What does a high CPP score tell me about a binder?** It describes how
strongly the model associates the supplied sequence with the CPP class.
The percentage cannot tell you what fraction of the intact peptide
reaches the cytosol, whether it binds a target or whether it disrupts
an interaction.

| Recorded result | Meaning in the accepted experimental profiles |
| --- | --- |
| LightCPPgen `cpp_score` | Native classification score. PeptideMT has established no binary cutoff. |
| PerseuCPP `cpp_score` | Native classification score. The conditional efficiency output is a separate model result. |
| CPP2Vec `cpp_probability` | Class-1 score from the accepted May 2025 resource. Biological calibration remains unestablished. |

For these outputs a finite native value within [0, 1] may be displayed
as `100 * score` percent while preserving the raw value. Keep the methods
separate. Rounding to 100% does not establish certainty.

To read the qualifications stored alongside a result, request
{ref}`the saved profile notes <read-saved-profile-notes>`. For example,
the LightCPPgen receiving profile describes the limits of interpreting an
imported file. That text alone cannot establish which model produced it.

For example, in the [C1 study](https://git.uibcdf.org/MolI/peptidemt/src/commit/b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e/devguide/cpp_C1_2026_11_15.md)
the prediction described a sequence and the experiment measured a labelled
specimen. The score cannot establish exposure of the unlabelled parent.
The [CPP2Vec acceptance record](https://git.uibcdf.org/MolI/peptidemt/src/commit/4d4ea8ac37b31711be85833c5ea8d6f664f838a3/devguide/cpp2vec_experimental_acceptance_2026_11_27.md)
documents the same distinction for the May resource.

## A complete model-free example

All values below are **invented fixture data**, not biological predictions. The
example demonstrates a user-supplied adapter without installing an engine.

```python
from peptidemt import (
    AssessmentExecution,
    AssessmentMethod,
    AssessmentProfile,
    AssessmentRun,
    OutputDefinition,
    Provenance,
    ProviderRow,
    assess,
)


class InventedAdapter:
    def execute(self, request, execution):
        if execution.route != "in-process-fixture" or execution.settings:
            raise ValueError("Unsupported fixture execution settings")
        return AssessmentRun(
            request.run_id,
            request.method.profile.profile_id,
            tuple(
                ProviderRow(token, {"native_index": -2.0})
                for token in request.requested_tokens
            ),
            Provenance("invented", "no-model", "controlled-fixture"),
            views=request.views,
            requested_tokens=request.requested_tokens,
            details={"scientific_data": False, "context_used": ()},
        )


method = AssessmentMethod(
    "invented-example",
    "invented",
    AssessmentProfile(
        "invented-index@1",
        (OutputDefinition("index", "native_index", "Invented signed index"),),
    ),
    InventedAdapter(),
    adapter_id="example-only@1",
)
description = method.describe()  # Data only; does not invoke the adapter.
results = assess(
    ["MACD", "MACD"],
    method=method,
    execution=AssessmentExecution("in-process-fixture"),
)
assert len(results.inputs) == 2  # Equal sequences remain distinct occurrences.
assert [value.value for value in results.values] == [-2.0, -2.0]
assert all(value.passes_checks for value in results.values)
```

`passes_checks` reports receiving checks, not biological applicability. A method
fingerprint identifies its declared description, not the truth of that description
or the implementation of arbitrary user code. Adapters are trusted explicit code;
they are never reconstructed or imported from a saved profile.

## Inputs, views and context

Supply sequence strings, `SequenceRecord` objects or already prepared
`InputRecord` occurrences. Use a collection even for one sequence. Default views
record the unchanged supplied sequence and a unique occurrence token. Optional
`views` maps tokens to explicit evaluated representations/correspondence; changed
representations without correspondence retain findings. Profile-specific admission
keeps unsupported inputs and their reasons without invoking an empty worker.
There is no global leading-M, AMP-length, probability or family filter.

Optional `snapshot_id`/`run_id` values are bookkeeping; omitted IDs are generated.
`context` is preserved as requested context. The adapter must separately state
what the method actually used. A supplied condition does not condition a model
that cannot use it. General molecular conversion and mappings belong to MolSysMT.

## Optional PerseuCPP execution and native receiving

`perseucpp_method(bundle=PerseuCPPBundle(...))` supplies the isolated native CPU
adapter with exact source/model/runtime identities and the existing
`PythonAssessmentExecution`/`AssessmentLimits`. It preserves complete occurrences,
conditional efficiency, separate stage ledgers/checkpoints and bounded diagnostics.
The [PerseuCPP guide](perseucpp_receiving.md) explains limits, attribution and the
retained explicit trusted-adapter extension. Construction/saved reading execute
no engine; finite technical receiving is distinct from scientific admission.

## Optional LightCPPgen execution

`LightCPPBundle` describes explicit local source/model paths, safe relative source
hashes, model SHA-256, source revision, exact Python/distribution versions and a
use reference. `lightcpp_method(bundle)` configures the native twenty-feature
refit/547, no-anomaly route. Its construction/description loads no engine or model.
Artifact locations can move without changing the method fingerprint.

`PythonAssessmentExecution(worker_python, limits)` selects one absolute installed
interpreter. `AssessmentLimits` supplies record/input-byte/evaluation, wall/CPU,
virtual-memory, sampled aggregate RSS, output/disk-reserve and thread/CPU bounds.
Record actual scientific/use authority separately; these limits do not grant it.
No acquisition, retry, training, anomaly fitting, GPU or environment repair is
performed. One started native prediction remains spent if it fails.

The worker must contain the **same PeptideMT Python source** and selected runtime
dependencies. The separate D62 worker now has [D63 finite numerical receiving](https://git.uibcdf.org/MolI/peptidemt/src/commit/b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e/devguide/lightcpp_installed_adapter_qualification_2026_11_14.md):
three original D59 views produce exactly the saved native CSV and binary64 values.
The original D55 worker remains unchanged. D60 resource admission and the exhausted
D59/D63 three-call ledgers retain their separate scope; this is not an independent
accuracy benchmark or permission for another model run.

The host never imports LightGBM or native features. The worker checks identities,
applies resource limits and uses the native feature/prediction/CSV functions.
Original native CSV survives receiving. On a later prediction failure, a completed
native prefix survives and the remaining occurrences fail explicitly. A timeout
retains the last atomic call ledger and incomplete-ledger status. Loading uses a
reviewed pickle-global restriction on explicitly identified local artifacts;
this is not a general untrusted-pickle sandbox.

A [separate installed worker is now received](https://git.uibcdf.org/MolI/peptidemt/src/commit/b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e/devguide/lightcpp_installed_worker_receiving_2026_11_14.md)
from frozen artifacts/source wheels. Package origins, exact Python source, actual
availability guards, controlled identity rejection and engine-free replay pass.
The later [D63 qualification](https://git.uibcdf.org/MolI/peptidemt/src/commit/b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e/devguide/lightcpp_installed_adapter_qualification_2026_11_14.md)
adds the finite real public-route comparison and fresh engine-free replay, with
actual optional attribution and no change to the original runtime.

The [D64 source correction](https://git.uibcdf.org/MolI/peptidemt/src/commit/b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e/devguide/lightcpp_worker_hygiene_2026_11_14.md)
adds `run.details["diagnostics"]` for invoked workers: start/exit/termination facts
and separate stdout/stderr prefixes with byte counts, base64, derived UTF-8 text
and truncation flags. Retention is at most 64 KiB per stream, reduced by the
output ceiling. Preserve the byte payload when exact diagnostics matter; logs
can contain local/native input details.

D64 has model-free regression and temporary installed-layout evidence. The frozen
D62 worker and D63 numerical case retain their original source identity. Receive
a matching worker for revised source before future native use; the identity
guard rejects an updated host paired with older source. Existing results remain
readable without engines or new attribution.

## Multiple and conditional outputs

Use multiple `OutputDefinition` entries for ordinary multi-label/scalar results.
Preserve source label vocabularies, meaning, scale and native ordering. Unknown
or unassessed functions need not acquire fabricated values.

Profile version 1 keeps its original behavior. Version 2 adds declarative native
label comparisons (`>`, `>=`, `<`, `<=`) through an explicit `operator` in each
label check. It also interprets run metadata `output_status`, shaped as
`token -> output_key -> {status, reason}`. Supported statuses are `not_requested`,
`condition_not_met`, `unsupported`, `abstained` and `failed`; reasons are required.
`AssessmentValue.status/status_reason` expose that declaration. Unavailable outputs
keep raw fields/findings, and do not invalidate another available output.

This does not add quantities, censoring, distributions or residue-axis interpretation.
Such payloads can retain raw metadata/artifact references, with explicit unsupported
interpretation until their owner contract is implemented. Multiclass or multilabel
relationships can be declared in definitions/capabilities; no global normalization,
hierarchy inference, calibration or consensus is performed.

Saved [common assessments](common_assessments.md) retain exact values and replay
without engines, adapters, network or new scientific credit. Method/execution
descriptions are saved as detached request data. Actual native observations remain
separate. Other providers can implement the public `AssessmentAdapter` protocol;
they own execution validation, mapping, diagnostics, resources and actual provenance.
