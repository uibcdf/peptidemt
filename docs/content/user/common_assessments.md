(common-assessments)=
# Common assessment receiving

The provisional development API can preserve assessments of different peptide
functions in one representation. AMP and CPP are its first data-profile cases;
the function catalogue is extensible. This page describes saved-data receiving,
not a live CPP predictor or a new selection policy.

An assessment keeps the input occurrence and evaluated view, original provider
fields, output meaning, provenance, applicability metadata and failures. Several
providers/functions may refer to the same peptide. Values retain their individual
meanings and scales; the API computes no combined activity probability.

The separate [configured assessment API](assessment_execution.md) now supplies
explicit method/execution contracts and a source LightCPPgen adapter. Its
model-free controls do not qualify real inference through that new route. This
page continues to describe receiving and saved replay.

The [PerseuCPP native reader](perseucpp_receiving.md) now receives CPP plus
conditional efficiency CSV with explicit occurrence mappings. Its method factory
supports an explicit trusted adapter or the received built-in CPU bundle route.
Complete occurrences and independent native stage meanings remain explicit.

## Receive invented CPP-shaped data

Every number below is **invented, non-scientific test data**. No provider runs.

```python
from peptidemt import (
    AssessmentRun,
    AssessmentSet,
    Provenance,
    ProviderRow,
    lightcpp_assessment_profile,
    prepare_sequences,
)

inputs = prepare_sequences(["RRRRRRRR"])
profile = lightcpp_assessment_profile()
run = AssessmentRun(
    run_id="invented-example",
    profile_id=profile.profile_id,
    rows=(
        ProviderRow(
            "input-0",
            {
                "id": "input-0",
                "sequence": "RRRRRRRR",
                "length": "8",
                "penetration_score": "0.2",
                "anomaly_score": "",
            },
        ),
    ),
    provenance=Provenance(
        "invented-provider",
        "no-model-test-data",
        "controlled-fixture",
        details={"scientific_data": False, "provider_executed": False},
    ),
    views={"input-0": {"sequence": "RRRRRRRR"}},
    requested_tokens=("input-0",),
)
result = AssessmentSet("invented-snapshot", inputs, (profile,), (run,))
score, anomaly = result.values
assert score.native_value == "0.2" and score.value == 0.2
assert score.passes_checks
assert anomaly.present and not anomaly.available
saved = result.to_json()
assert AssessmentSet.from_json(saved).to_json() == saved
```

`passes_checks` means consistency with declared receiving rules. It does not
establish empirical applicability, a qualified bundle, cytosolic delivery or
eligibility for a scientific action. Profiles and their IDs are declarations
retained for audit. Provide actual source/asset/environment/terms evidence
separately; a qualification reference is not automatic certification.

## Import saved native CSV

`import_lightcpp_assessments` receives already captured LightCPPgen
`score --no-anomaly` CSV text. It runs no command or model. The following CSV
and its score are **invented test data**, not a prediction or qualified bundle:

```python
from peptidemt import (
    AssessmentSet,
    Provenance,
    import_lightcpp_assessments,
    prepare_sequences,
)

csv_text = (
    "id,sequence,length,penetration_score,anomaly_score\n"
    "seq_1,ACDEFG,6,0.20000000000000001,\n"
)
imported = import_lightcpp_assessments(
    csv_text,
    prepare_sequences(["ACDEFG"]),
    snapshot_id="invented-csv-snapshot",
    run_id="invented-csv-run",
    provenance=Provenance(
        "invented-provider",
        "no-model-test-data",
        "controlled-fixture",
        details={"scientific_data": False, "provider_executed": False},
    ),
    views={"input-0": {"sequence": "ACDEFG", "provider_id": "seq_1"}},
)
score, anomaly = imported.values
assert score.native_value == "0.20000000000000001"
assert score.value == 0.2 and score.passes_checks
assert anomaly.present and not anomaly.available
assert imported.runs[0].details["lightcpp_csv"]["csv_text"] == csv_text
saved = imported.to_json()
assert AssessmentSet.from_json(saved).to_json() == saved
```

Declare each evaluated view independently of the output rows. Its `provider_id`
maps the native ID to the input occurrence; if omitted, the occurrence token is
the expected native ID. IDs must be unique across occurrences, including duplicate
input sequences. Rows are never joined by sequence or output position. Unknown
IDs stay on unmatched rows, even when their text happens to equal another input
token. The decoder does not invent a view or run native sequence cleaning.

The reserved run-details key `lightcpp_csv` retains the exact original text,
header, decoded records, row correspondence and transport `findings`. Inspect
these alongside common field checks and `result.findings`. Unique extra columns
stay on the original rows. Duplicate or unnamed columns remain in the raw text
and records; ambiguous columns are omitted from the named projection rather than
choosing the first or last value. An unrelated duplicate column does not erase a
separately interpretable score. Blank records remain transport evidence without
creating false provider rows.

Short/long records retain their cells and mark the affected known occurrence
with a transport failure. A CSV syntax error preserves parsed rows and complete
source text, with an operation failure. Missing fields, unavailable anomaly
values and unknown/duplicate/missing output occurrences remain distinct facts.
No probability bound, biological label or calibration is added by this decoder.

Use `requested_tokens`, `failures` and `operation_failure` to preserve request and
execution facts. A reported unsupported execution that emitted zero must remain
failed; a genuine zero is still a value. CSV alone cannot diagnose a concealed
provider failure or certify the caller's provenance. No live execution API,
prediction qualification or new scientific acceptance follows from importing it.

## Preserve partial evidence and identity

`result.values` recomputes checks per original output; no stored validity flag is
trusted. It distinguishes a missing field, an unavailable native value, an invalid
value and a genuine zero. Rows and original native values remain on each run,
including extra/unmatched/duplicate data. `result.findings` reports operation,
request-scope and occurrence correspondence facts. There is no global candidate
eligibility flag.

Set `requested_tokens` explicitly when a provider assesses a subset. `None`
declares the whole snapshot input scope; an empty tuple requests none. This is
receiving metadata, not proof of execution. Match returned `ProviderRow.token`
to occurrences, retaining native IDs in the original fields; do not join by
sequence or repeated biological headers. CPP profiles also check the native `id`
against the declared `provider_id` in the view, or the token when omitted.

Views retain the representation actually declared for evaluation. If a sequence
differs from the source, provide explicit `correspondence` metadata/reference.
MolSysMT owns molecular conversions and validated maps. Neither a sequence match
nor a declared map establishes complete chemical identity or model applicability.
Original chemistry/context stays on `SequenceRecord`.

## Add functions and reuse AMP results

`OutputDefinition` describes a native field's meaning, supported scalar/categorical
kind, optional bounds/categories/missing values and qualified function bindings.
`AssessmentProfile` groups these data definitions and scoped input/label checks.
No code is evaluated from the record. Unknown profile IDs/versions remain raw
evidence with unavailable checks; unknown kinds cannot pass interpretation.
Do not silently fetch profiles or infer missing biological values.

The common core has no fixed AMP/CPP enum, required AMP/hemolysis fields,
probability range, alphabet, length ceiling or activity threshold. A function
without a provider can remain a declared unassessed requirement in snapshot
metadata. A new scientific profile, quantity interpretation or selector still
needs its own review.

Use `import_macrel_assessments(legacy_result)` to project a previously saved
`ResultSet` into this common representation. It retains the original saved data;
the old reader, validation and `select` behavior stay unchanged. Partial AMP
evidence may be retained here while the old two-score selectors still exclude it.
No AMP campaign needs to be rerun for this conversion.

Save/read uses `peptidemt.assessments@1`, reusing the exact detached-float encoding
and duplicate-key refusal of the existing data layer. It needs no scientific
engine, model, network or new environment. No package release or installed-artifact
qualification is implied by this source API.
