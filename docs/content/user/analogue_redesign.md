(analogue-redesign)=
# Analogue proposals and their ancestry

PeptideMT's provisional redesign boundary preserves ordered prototype proposals,
native HydrAMP analogue results and the relationship of every returned candidate
to its parent and attempted row. **R1/R2 have artificial-parameter evidence; R3
now passes one bounded real installed-consumer case.** That structural case
produces one candidate with improved HydrAMP scores but worse Macrel AMP and
hemolysis scores than its parent. It establishes receiving and reproducibility;
scientific utility, activity and safety remain unqualified. The accepted
experimental HydrAMP dev5 method and its numerical limits are separate from this
new consumer qualification; dev6 adds its reusable sequence codec.

## Inspect and replay saved data

The data API needs no HydrAMP, Torch, Macrel or model assets:

```python
from pathlib import Path
from peptidemt import HydrAMPAnalogueReceipt, ResultSet, select

receipt = HydrAMPAnalogueReceipt.from_json(
    Path("analogue-receipt.json").read_text(encoding="utf-8")
)
print(receipt.outcomes)  # Every original parent, including incompatible/no-hit.
print(receipt.issues)  # Receiving failures are recomputed.
children = receipt.proposals()  # Requires complete, consistent evidence.

assessment = ResultSet.from_json(
    Path("analogue-assessment.json").read_text(encoding="utf-8")
)
if assessment.inputs != children:
    raise ValueError("Assessment belongs to different proposals or ancestry")
amp_first = select(assessment, policy="amp-first", k=4)
hemolysis_first = select(assessment, policy="hemolysis-first", k=4)
```

Use `examples/replay_analogue_workflow.py RECEIPT --assessment ASSESSMENT --k 4`
for the same check and an ancestry report. It performs no new model/assessment
call. Content identifiers detect changed data/relationships; they do not
authenticate a producer or prove that caller-declared native work occurred.
Controlled evidence stays labelled controlled. Replay creates no fresh credit.
An unsupported schema or changed content digest raises an error at loading;
supported envelopes retain malformed native fields with recomputed issues.

(dispatch-a-redesign-action)=
## Dispatch a redesign action from a verified round

Use `redesign_round_action` to pass one selected proposal to an explicit
adapter. The four files are the same as for `verify_round`. The action
index identifies the saved `redesign` request. The adapter accepts the
complete proposal and new snapshot ID as positional arguments and returns
a `HydrAMPAnalogueReceipt` for that one parent and snapshot.

```python
import json
from pathlib import Path

from peptidemt import redesign_round_action, verify_round_redesign

names = ("assessments.json", "selection.json", "requests.json", "round.json")
sources = tuple(Path(name).read_bytes() for name in names)
receipt, binding = redesign_round_action(
    *sources,
    action_index=0,
    snapshot_id="redesign-attempt-1",
    adapter=controlled_adapter,
)
Path("analogue-receipt.json").write_bytes(receipt)
binding_bytes = json.dumps(binding, indent=2).encode("utf-8")
Path("redesign-binding.json").write_bytes(binding_bytes)

verified = verify_round_redesign(*sources, receipt, binding_bytes)
print(verified["outcome"]["status"])
```

The controlled example calls the adapter once. The receipt and binding keep
the original candidate and outcome, including a completed empty return or
an interruption reported by the adapter. Unhandled adapter exceptions reach
the caller. Save the returned receipt bytes directly so their digest matches
the binding. Reopen the saved files with `verify_round_redesign` and use
{ref}`batch receiving <review-proposals-in-the-next-round>` to prepare the next
pool. Those readers use the saved data alone.

## Bind a saved receipt to a design round

When you have a verified round with a `redesign` action and a saved analogue
receipt, use `bind_round_redesign` to record which receipt parent corresponds to
the action. Indices start at zero. The round and receipt number their
occurrences independently. Specify the parent index from the recorded
correspondence, especially when the same proposal appears more than once.
The complete proposal must match, including its context and chemistry.

```python
import json
from pathlib import Path

from peptidemt import HydrAMPAnalogueReceipt, bind_round_redesign, verify_round_redesign

files = ("assessments.json", "selection.json", "requests.json", "round.json")
sources = tuple(Path(name).read_bytes() for name in files)
saved_receipt = Path("analogue-receipt.json").read_bytes()
binding = bind_round_redesign(*sources, saved_receipt, action_index=0, parent_index=0)
path = Path("redesign-binding.json")
path.write_text(json.dumps(binding, indent=2), encoding="utf-8")

# Open the same sources and binding in a fresh process.
verified = verify_round_redesign(*sources, saved_receipt, path.read_bytes())
print(verified["outcome"]["status"])
if verified["child_links"]:
    proposals = HydrAMPAnalogueReceipt.from_json(saved_receipt).proposals()
    for link in verified["child_links"]:
        child = proposals[link["child_occurrence"]]
        print(child.token, link["attempt_index"], link["trace_row"])
```

Keep the binding, receipt and round sources together. The binding remembers
the exact receipt bytes and the declared parent correspondence. Its status
distinguishes a completed result with no candidates, an incompatible parent,
a native analogue operation with no recorded attempt, an interruption and
invalid output. The original receipt retains the native data, failures and progress.
Binding and verification make zero provider calls. They verify consistency
with the declared correspondence. Retain the execution record for the
provenance of that declaration.
{ref}`Prepare a verified round <save-and-verify-a-design-round>`.

(review-proposals-in-the-next-round)=
## Review proposals in the next round

Use `receive_round_redesign_batch` to build the next candidate pool from one
analogue receipt and the saved bindings you choose to carry forward. The
binding order determines the order of parents in the batch. Each parent keeps
the native order of its proposals. Supply distinct action indices and receipt
parent indices. Equal sequences with distinct origins remain separate
occurrences and receive their own batch-local tokens.

```python
from peptidemt import AssessmentSet, receive_round_redesign_batch

batch = receive_round_redesign_batch(
    *sources,
    saved_receipt,
    [Path("redesign-binding.json").read_bytes()],
    snapshot_id="next-candidates",
)
path = Path("next-candidates.json")
path.write_text(batch.to_json(), encoding="utf-8")
restored = AssessmentSet.from_json(path.read_bytes())
for candidate in restored.inputs:
    print(candidate.token, candidate.proposal.context["redesign_action"])
```

The result is an `AssessmentSet` with proposals and zero assessment runs.
Its candidate context keeps the source snapshot, action and parent token
alongside the receipt ID, native child occurrence and attempt row. Pass
`restored.inputs` to an explicitly configured evaluator, then select with your
policy. Inspect `restored.details["redesign"]["bindings"]` for each original
outcome, including a completed result with no candidates or an interrupted
execution. Keep the original round files, bindings and receipt to verify
and reproduce the batch. Batch receiving makes zero provider calls.
{ref}`Configure an evaluator <assessment-execution>`.

## Input compatibility and returned views

Use the existing prepare_sequences, parse_fasta or read_fasta tools. FASTA
interpretation remains MolSysMT-owned. HydrAMP's first prototype route admits
nonempty canonical uppercase sequences of length 1–25, including initial M,
without explicit chemical annotation. Preserve all other inputs and their
incompatibilities rather than altering chemistry, case, length or symbols.
Unknown chemistry stays unknown; technical compatibility is not biological
applicability. HydrAMP-owned encode_sequences supplies the native model tokens.

Equal parent strings keep separate occurrences. Native attempts remain in
attempt-major order, with explicit provider-to-original-parent mapping. The
returned proposal pool follows original parent order then native lexical bucket
order, and retains equal candidates from different parents. Exact selector
ties favor the earlier proposal occurrence; no global deduplication follows.

Children inherit no measured parent properties or chemical annotations. Raw
model tokens and zero-removed projected strings remain separate views; native
scores are not copied to a re-encoded representation. An empty/initial-M child
remains recorded with its current Macrel incompatibility. Incomplete/malformed
generation data remain inspectable but cannot silently yield usable proposals.

## Explicit execution and interpretation

The provisional redesign_hydramp operation uses an explicit installed worker,
HydrAMPAnalogueBundle and HydrAMPLimits. The bundle pins encoder/decoder/heads,
source/runtime identity and use conditions; it requires neither PCA nor modlAMP.
One call makes two encoder, one decoder and four classifier evaluations.
It does not call Macrel, select, retry or refill. R3's exact separately authorized
allowance is exhausted. Further real use needs its own bundle/host/call review;
package availability alone is
insufficient. Host and worker must contain the same PeptideMT source and
installed version; the qualified local wheel and an unchanged shared editable
metadata label are not interchangeable. There is no public automatic
installation/acquisition route.

Assessing `receipt.proposals()` uses the existing assess_macrel operation with
its own explicit limits and qualification reference. Native HydrAMP AMP/low-MIC-
class improvement, Macrel AMP/hemolysis predictions and measured biological
effects are distinct. The two existing selectors are unchanged. Parent baseline
assessment is a separate explicit operation; parents are not automatically
added to the candidate pool. Higher native reward is not independent predictive
or biological improvement over the parent.

The implementation record, `devguide/hydramp_redesign_implementation.md`, retains
exact artifacts, artificial tests, failures and limits. The maintained
[PeptideMT #32 handoff](https://github.com/uibcdf/peptidemt/issues/32) tracks this
consumer work and its evidence.
