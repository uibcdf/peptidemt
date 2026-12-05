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

(inspect-assessments-before-choosing-a-policy)=
## Inspect assessments before choosing a policy

Load the saved assessment for a candidate pool, or the assessment file from a
saved design round. Use `review_assessments` to read its evidence without
applying a selection policy.

```python
import json
from pathlib import Path

from peptidemt import AssessmentSet, review_assessments

assessments = AssessmentSet.from_json(Path("assessment.json").read_bytes())
review = review_assessments(assessments)
print(json.dumps(review, indent=2, allow_nan=False))
```

The review lists every candidate occurrence in order, including repeated
sequences and candidates with missing evidence. Use `review["runs"]` to look up
output meanings, provider identities and receiving findings by run ID.
Each candidate lists the evaluated view and field values for each run, with
native values and row indices. The review also shows declared field statuses
and reasons for missing rows. Finite scalar scores
appear as numbers. Compound values and non-finite floats use the detached
assessment encoding. Keep the original assessment for complete provenance
and replay. If you decide to select candidates, apply your own policy to that
same assessment.

## Apply your own selection policy

{func}`peptidemt.select_assessments` applies an explicit policy to an
`AssessmentSet`. Keep the policy reusable by supplying the evidence bindings
separately. The policy gives the purpose, the checks and the combinations of
outcomes that select a candidate. The bindings name the assessment run and
output for each check. Use `operator` and `threshold` for a numeric output or
`equals` with a JSON boolean for a declared boolean output. Each check reports
`met`, `not_met` or `unresolved`. All conditions in
an alternative must match, and any matching alternative selects the candidate
for the stated purpose. Occurrences stay in their original order.

```python
import json
from pathlib import Path

from peptidemt import AssessmentSet, SelectionReport, select_assessments

assessments = AssessmentSet.from_json(Path("assessments.json").read_text())
policy = json.loads(Path("review-policy.json").read_text())
bindings = json.loads(Path("batch-bindings.json").read_text())

report = select_assessments(assessments, policy=policy, bindings=bindings)
print(report.selected)
Path("selection.json").write_text(report.to_json())

saved = SelectionReport.from_json(Path("selection.json").read_text())
verified = saved.replay(assessments)
```

For example, this policy prioritizes missing hemolysis evidence among
candidates that meet the caller's chosen activity check.

```json
{
  "purpose": "Review missing hemolysis evidence",
  "checks": {
    "activity": {"operator": ">", "threshold": 0.5},
    "hemolysis": {"operator": "<=", "threshold": 0.5}
  },
  "select_when": [{"activity": "met", "hemolysis": "unresolved"}]
}
```

In `batch-bindings.json`, use the run IDs and output keys from your snapshot.

```json
{
  "activity": {"run": "my-macrel-run", "output": "amp_score"},
  "hemolysis": {"run": "my-macrel-run", "output": "hemolysis_score"}
}
```

Both report formats preserve the selected tokens, candidate checks, matching
alternatives, policy, bindings and exact values. Policies with numeric checks
use `peptidemt.selection_report@1`. Policies with a boolean check use
`peptidemt.selection_report@2`. The report fingerprints the assessment
serialized by `AssessmentSet.to_json()` and the canonical encoded policy and
binding data. Readback checks that the decisions and fingerprints agree with
the saved report. `replay` verifies the source assessment and reproduces the
complete decision. Keep the assessment alongside the report for verification.
These operations use existing data and make zero provider calls.

## Combine saved assessment runs

Use `compose_assessments` when separate saved assessments refer to the same
ordered candidate occurrences. Select the run IDs explicitly, in the order
you want them to appear, and give the result a new snapshot ID.

```python
from pathlib import Path

from peptidemt import AssessmentSet, compose_assessments

activity = AssessmentSet.from_json(Path("activity.json").read_bytes())
second = AssessmentSet.from_json(Path("second-method.json").read_bytes())
combined = compose_assessments(
    [(activity, ["activity-run"]), (second, ["second-run"])],
    snapshot_id="combined-review",
)
Path("assessments.json").write_text(combined.to_json(), encoding="utf-8")
```

Use the actual run IDs from your inputs. The complete proposals must match,
including order, source, chemistry and context. Each run keeps its own
evaluated views, outputs, diagnostics and configuration. Duplicate run IDs
and conflicting definitions of a shared profile ID are refused. A missing
definition remains unavailable unless the other selected runs expose a
conflicting definition, in which case composition is refused. The result
records the source snapshot IDs, canonical assessment digests and source
details. Inspect the combined evidence with `review_assessments`. You can apply
or revise a policy with explicit run/output bindings against the same saved file.

(save-and-verify-a-design-round)=
## Save and verify a design round

Use the installed library to prepare the next round from a saved assessment
and its selection report. Supply an ordered JSON list of explicit requests.
Each request has a selected occurrence `token`, an `action` of `assess` or
`redesign`, and a `reason`. The caller chooses which actions to include. An
empty list is valid, including when a policy selects no candidates.

```python
import json
from pathlib import Path

from peptidemt import prepare_round, verify_round

sources = tuple(
    Path(name).read_bytes()
    for name in ("assessments.json", "selection.json", "requests.json")
)
prepared = prepare_round(*sources)
path = Path("round.json")
path.write_text(json.dumps(prepared, ensure_ascii=False, indent=2), encoding="utf-8")

# In a fresh process, load the same three sources and verify the saved round.
verified = verify_round(*sources, path.read_bytes())
for action in verified["actions"]:
    print(action["source_occurrence"]["token"], action["action"], action["reason"])
```

The `peptidemt.design_round@1` document records the selection purpose, policy
and binding digests and pins the three source files by SHA-256. Each action
retains its original proposal, including context and ancestry, and the
checks that supported its selection. The assessment file retains the full
candidate batch. Keep the four files together when moving to another
directory. `verify_round` accepts reformatted round JSON and checks the exact
input file bytes, occurrence identities, evidence and requested action order.
An edited input can be used to prepare a new round with its own fingerprints.
Round preparation and verification operate on saved data.
{ref}`Inspect a saved round <inspect-a-saved-round-before-continuing>` to see
the check outcomes, recorded reuse links and requested actions together.

(save-a-round-from-a-manual-selection)=
## Save a round from a manual selection

Use `prepare_manual_round` after you review a saved assessment and choose
which occurrences to follow up. Start with the second assessment from the
{ref}`two-round example <run-two-rounds-with-saved-evidence>`, where
`input-1` has a reported marker and a missing optional field.

```python
import json
from pathlib import Path

from peptidemt import (
    AssessmentSet,
    prepare_manual_round,
    review_assessments,
    review_round,
)

raw = Path("saved-design/second/assessment.json").read_bytes()
review = review_assessments(AssessmentSet.from_json(raw))
choice = {
    "schema": "peptidemt.manual_selection@1",
    "assessment_sha256": review["assessment_sha256"],
    "purpose": "Investigate the missing follow-up marker",
    "selected": ["input-1"],
}
requests = [
    {
        "token": "input-1",
        "action": "assess",
        "reason": "Request evidence for the missing field",
    }
]
sources = (raw, json.dumps(choice).encode(), json.dumps(requests).encode())
round_data = prepare_manual_round(*sources)
folder = Path("saved-design/manual")
folder.mkdir()
names = ("assessment.json", "manual-selection.json", "requests.json", "round.json")
for name, content in zip(
    names, (*sources, json.dumps(round_data).encode()), strict=True
):
    (folder / name).write_bytes(content)

# Reopen the same four files in a fresh Python process.
report = review_round(*(folder.joinpath(name).read_bytes() for name in names))
print(report["selection_mode"], report["actions"])
```

Use occurrence tokens from the review, including for candidates with identical
sequences. List each chosen token once and give a reason for each requested
action. To record a completed review with no follow-up, save an empty request
list. An empty selection is valid too.

The manual round pins all three input files and records the selected
occurrences and requests. Use the same four files in that order for
`verify_round`, `review_round` and the assessment and redesign action
APIs. Review shows all saved assessments and the manual decision. To execute
an action, supply the explicit adapter and execution configuration for it.

## Run and recover a requested assessment

`assess_round_action` verifies the saved round and its three sources before
sending one explicit `assess` request to a configured assessment method.
Select the request by its zero-based position in the round. Supply the
method, execution settings and fresh IDs for the returned snapshot and run.
The method checks whether the occurrence can be evaluated. The returned
`AssessmentSet` keeps the complete ordered candidate pool, with other
occurrences marked as unrequested for this run.

```python
from hashlib import sha256
from pathlib import Path

from peptidemt import assess_round_action, verify_round_assessment

# Here method and execution are configured for the evaluator you intend to use.
options = dict(
    action_index=0,
    method=method,
    execution=execution,
    snapshot_id="follow-up-snapshot",
    run_id="follow-up-run",
)
round_bytes = Path("round.json").read_bytes()
result = assess_round_action(*sources, round_bytes, **options)
path = Path("follow-up.json")
saved = result.to_json().encode("utf-8")
path.write_bytes(saved)
saved_sha256 = sha256(saved).hexdigest()  # Keep this in the run record.

# Read with the original digest from the run record in a fresh process.
restored = verify_round_assessment(
    *sources, round_bytes, path.read_bytes(), action_index=0, result_sha256=saved_sha256
)
```

Recovery checks the saved file digest, its binding to the verified round
and action, and the recorded method and execution settings. The saved
settings are compared with each other using the stored fingerprints.
Use `assess_round_action(..., reuse=(saved_bytes, saved_sha256))` when you
also want to compare the result with a supplied method, execution settings
and run IDs. Both recovery paths preserve partial returns, unavailable
runtimes and recorded failures with zero adapter calls. Start a separate
attempt with fresh IDs to run the action again. Use `compose_assessments`
to combine the recovered run with selected runs on the same candidate pool.
[Configure a method and adapter](assessment_execution.md).

(reuse-a-saved-functional-assessment-in-another-round)=
## Reuse a saved functional assessment in another round

Use `reuse_round_assessment` to carry the saved result of one `assess` action
into another candidate pool. Supply the four files from each round in
`verify_round` order, the result file and its original SHA-256. The source
action index identifies the old occurrence. Choose its destination token
explicitly, even when two candidates have the same sequence.

```python
from pathlib import Path

from peptidemt import reuse_round_assessment

reused = reuse_round_assessment(
    previous_round,
    next_round,
    Path("follow-up.json").read_bytes(),
    result_sha256=saved_sha256,
    action_index=0,
    destination_token="input-2",
    method_fingerprint=intended_method_fingerprint,
    execution_description=intended_execution_description,
    expected_view={"sequence": "ACD", "provider_id": "input-1"},
    snapshot_id="reused-functional-evidence",
    run_id="previous-functional-run",
)
```

Use the intended method fingerprint and execution description. You can record
them from `method.fingerprint` and `execution.describe()` for later saved use.
Changing either makes the reuse request fail. Provide the exact intended
evaluated view in the provider's original identifiers. If the full proposal
or evaluated view differs, the assessment records the reason in
`run.details["round_reuse"]` and leaves the occurrence unresolved.

An exact match retains the original native values, field-local outcomes,
failures and provenance. The new token addresses the candidate in the
destination round and the native identifier still addresses the original
observation. The run references both rounds and the original result file.
The destination's full candidate pool is preserved, so you can compose the
reused run with local runs and apply your own selection policy. Reuse and
replay use saved data without dispatching the evaluator.

(reuse-functional-assessments-as-one-run)=
## Reuse functional assessments as one run

Use `reuse_round_assessments` when several saved `assess` actions from one
round enter a new pool and share the same method and execution settings.
Each link identifies the original action and its destination occurrence.
Keep the digest and intended view for each result.

```python
from pathlib import Path

from peptidemt import reuse_round_assessments

reused = reuse_round_assessments(
    previous_round,
    next_round,
    [
        {
            "action_index": 0,
            "destination_token": "input-3",
            "result_bytes": Path("assessment-a.json").read_bytes(),
            "result_sha256": assessment_a_sha256,
            "expected_view": {"sequence": "ACD", "provider_id": "input-1"},
        },
        {
            "action_index": 2,
            "destination_token": "input-1",
            "result_bytes": Path("assessment-b.json").read_bytes(),
            "result_sha256": assessment_b_sha256,
            "expected_view": {"sequence": "ACD", "provider_id": "input-0"},
        },
    ],
    method_fingerprint=intended_method_fingerprint,
    execution_description=intended_execution_description,
    snapshot_id="reused-functional-batch",
    run_id="previous-method",
)
```

Bind a selection check to `previous-method` to apply it across the pool.
Linked rows retain their native values and field-local outcomes. They must
share the same provider, bundle and evidence scope. A source operation failure
applies to its linked candidate. Its original diagnostic and provider record
stay attached in `run.details["source_runs"]`. A changed proposal, different
view or missing link leaves the candidate unresolved. `review_round` shows
each recorded link alongside the candidate's check outcomes.

(include-new-results-in-the-same-selection-run)=
### Include new results in the same selection run

When the destination pool also contains new proposals, prepare a round with
an explicit `assess` action for each proposal you want to evaluate. For
example, receive children from a saved [redesign
receipt](analogue_redesign.md#dispatch-a-redesign-action) and include the
chosen child with the unchanged proposals in the destination pool.
Execute the child's action with `assess_round_action` using the same method
and execution settings as the saved results. Save the returned assessment
and record its digest. Pass it to `reuse_round_assessments` alongside the
links to the earlier round.

```python
mixed = reuse_round_assessments(
    previous_round,
    next_round,
    reuse_links,
    destination_results=[
        {
            "action_index": child_assessment_action,
            "result_bytes": Path("child-assessment.json").read_bytes(),
            "result_sha256": child_assessment_sha256,
        },
    ],
    method_fingerprint=intended_method_fingerprint,
    execution_description=intended_execution_description,
    snapshot_id="mixed-functional-results",
    run_id="combined-method",
)
```

Bind one check for the desired output to `combined-method`. The result
retains the full destination pool in its original order. Each occurrence
may have one source action in this run. `review_round` shows the saved
source under `round_reuse` for a carried result and under `round_assessment`
for a result of a destination action. Missing values and failures remain
visible. The combined run and its selection can be reproduced from the
saved inputs with zero evaluator calls.

## Review a saved docking pose alongside functional evidence

Use `bind_round_docking` to attach a pose from a saved BindingMT H5BDM to one
selected occurrence in a verified round. Supply the candidate token even
when several occurrences share the same sequence. BindingMT verifies the
ligand-to-structure mapping and MolSysMT supplies the sequence of the
complete mapped peptide chain. This path requires an exact sequence match
to a canonical sequence-only proposal. Keep chemical-state identity,
ligand atom indices and the original pose and carrier positions with the
result.

```python
import json
from pathlib import Path

from peptidemt import bind_round_docking, verify_round_docking

archive = Path("docking.h5bdm")
round_bytes = Path("round.json").read_bytes()
binding = bind_round_docking(
    *sources,
    round_bytes,
    archive,
    archive_sha256=expected_archive_sha256,
    candidate_token="input-0",
    pose_index=0,
    target="Example target",
    target_reference="Source identifying the target",
)
path = Path("docking-binding.json")
path.write_text(json.dumps(binding, indent=2), encoding="utf-8")

reopened = verify_round_docking(*sources, round_bytes, archive, path.read_bytes())
print(reopened["declared_target"], reopened["native"]["scores"])
```

Use the archive checksum recorded by its producer. Specify `entry` for a
named H5BDM study and use the original zero-based pose position within that
entry. An uncovered pose raises BindingMT's verification error. Give
`site` when the source documents it. The target declaration stays separate
from the owner's native problem, protocol and provenance. Native scores,
rank and score definitions retain their original meaning and missing fields.

Keep the binding with the archive and the round sources. Review it alongside
the functional outputs in the original `AssessmentSet`. Reopening the
binding reads saved data through the installed BindingMT and MolSysMT
APIs, with zero docking calls.

(target-evidence-in-selection)=
## Use a saved pose in a later selection

`import_round_docking_assessment` verifies one saved binding and returns
a boolean availability assessment on the exact source candidate pool.
Supply the digest recorded for the original binding file, the target and
its source as declared in that binding, and new snapshot and run IDs.
The resulting `verified_ligand_pose` field measures whether this
occurrence has a verified ligand mapping for the requested declaration.
An occurrence without a received binding stays unresolved. If you
require a declared site, pass `site`. Missing or different declarations
stay unresolved with their reason in the check evidence.

```python
from peptidemt import (
    AssessmentSet,
    compose_assessments,
    import_round_docking_assessment,
    select_assessments,
)

pose_evidence = import_round_docking_assessment(
    *sources,
    round_bytes,
    archive,
    path.read_bytes(),
    binding_sha256=expected_binding_sha256,
    target="Example target",
    target_reference="Source identifying the target",
    snapshot_id="pose-evidence",
    run_id="saved-pose",
)
baseline = AssessmentSet.from_json(sources[0])
combined = compose_assessments(
    [(baseline, ["my-functional-run"]), (pose_evidence, ["saved-pose"])],
    snapshot_id="combined-review",
)
policy = {
    "purpose": "Review functional evidence with a verified ligand pose",
    "checks": {
        "function": {
            "run": "my-functional-run",
            "output": "my-score",
            "operator": ">=",
            "threshold": 0.5,
        },
        "pose": {
            "run": "saved-pose",
            "output": "verified_ligand_pose",
            "equals": True,
        },
    },
    "select_when": [{"function": "met", "pose": "met"}],
}
report = select_assessments(combined, policy=policy)
```

Use the run, output and threshold chosen for your functional question.
Add an explicit `select_when` alternative with `pose: unresolved` if
your review admits candidates with pending pose evidence. The check's
evaluated view retains the exact binding digest, archived pose and
frame references and original scores. Save the combined assessment with
the selection report to replay both checks from detached data.

## Use several saved poses in one assessment

`import_round_docking_assessments` accepts a list of pose sources from
one verified round. Each entry gives the archive path, binding bytes
and the digest of the original binding file. All entries are checked
against the same round and declared target requirement.

```python
from peptidemt import import_round_docking_assessments

pose_evidence = import_round_docking_assessments(
    *sources,
    round_bytes,
    [
        (archive_a, binding_a.read_bytes(), expected_binding_a_sha256),
        (archive_b, binding_b.read_bytes(), expected_binding_b_sha256),
    ],
    target="Example target",
    target_reference="Source identifying the target",
    snapshot_id="pose-evidence",
    run_id="saved-pose",
)
```

Compose this snapshot with the functional runs and use the same
`verified_ligand_pose` check. Each occurrence gets one result. Any
verified pose that matches the requested context makes the check
available. The evaluated view keeps every pose supplied for that
occurrence and the reason for each context mismatch. Candidates with
missing or unmatched evidence stay unresolved. An empty list leaves
every occurrence unresolved. A repeated native pose for the same
occurrence raises an error. The input pool keeps its original order.

(reuse-saved-poses-in-another-round)=
## Reuse saved poses in another round

Use `reuse_round_docking_assessment` when the candidate pool changes between
rounds. Supply the four files from each round in `verify_round` order
and the saved single-pose or batch assessment. The original pose run may
also be part of a saved composition. Use the SHA-256 recorded when you
verified and saved that assessment.

```python
from pathlib import Path

from peptidemt import reuse_round_docking_assessment


def round_files(folder):
    return tuple(
        (folder / name).read_bytes()
        for name in ("assessment.json", "selection.json", "requests.json", "round.json")
    )


reused = reuse_round_docking_assessment(
    round_files(Path("previous-round")),
    round_files(Path("next-round")),
    Path("saved-pose-assessment.json").read_bytes(),
    pose_assessment_sha256=expected_pose_assessment_sha256,
    pose_run_id="saved-pose",
    occurrence_links=[("input-1", "input-2")],
    snapshot_id="reused-pose-evidence",
    run_id="previous-pose",
)
```

Each link declares that the source occurrence continues at the destination
token. Both addresses must exist and each can appear once. PeptideMT checks
the entire proposal, including its source, raw record, chemistry and ancestry.
A changed proposal, a missing link or absent source evidence leaves availability
unresolved. An unchanged linked candidate keeps its original pose references
and target, reference and site requirement. Any unresolved context outcome
carries over with its reason.
The evaluated view records both round digests, both tokens and the original
assessment file and run. The archive is only needed for the original receiving.

The returned assessment follows the full destination pool, so it can be
composed with that pool's functional runs. Point a `verified_ligand_pose`
check at `previous-pose` to prepare a new selection. Repeat from the original
saved run for each destination round.
