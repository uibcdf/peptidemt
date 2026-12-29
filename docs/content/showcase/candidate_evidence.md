(candidate-evidence)=
# Which pose does this observation describe?

A saved assessment says that the ligand is available for site A. A separate
report mentions A. **Do the two statements refer to the same pose?**
This exercise uses invented records and gives you all the files needed
to answer the question.

## Run the example

From the checkout root, run either command with PeptideMT installed.
For a standalone copy, keep the {download}`Python example <../../../examples/candidate_evidence.py>`
and {download}`invented assessment <../../../examples/invented_evidence.json>`
in the same directory. The script needs no structural archive, model,
network connection or local evidence database.

```bash
python -B -I examples/candidate_evidence.py
python -B -I examples/candidate_evidence.py --json
```

The first command prints a short reading of the example.

```text
Invented evidence
input-0 ACD · estimate 0.8 · 0 poses
input-1 ACD · estimate 0.7 · 2 poses
  Source sheet-1/row-4 reported <2 for a sample with tag blue
  Pose 0 declared B · reported · A
  Pose 1 declared A · unevaluated · No observation was made
input-2 (missing sequence) · estimate unavailable · 0 poses
```

Both complete inputs spell the same sequence. Only the second occurrence
has a supplied lookup and saved poses. Its file came from a mock archive
reader. The estimates are invented numbers with no physical units or
interpretation as probabilities.

## Read the evidence for one occurrence

The second command prints the complete review. In Python from the checkout
root, you can inspect the same fields directly.

```python
from examples.candidate_evidence import review

result = review()
first, second, incomplete = result["candidates"]
print(result["runs"]["saved"]["provider"])
print(second["runs"]["saved"]["outputs"][0]["value"])
print(first["sequence_evidence"])  # None, no lookup supplied
report = second["sequence_evidence"]
reading = report["observations"][0]
print(report["match_scope"], reading["reported_specimen"])
print(reading["measurements"][0])
```

The lookup matches a residue core. The reported material has a tag and
unknown termini. The proposal has no chemical annotations. The measurement
retains its original inequality and missing unit. Its source cannot
establish what an untagged sample would have measured.

```python
run = second["runs"]["saved-poses"]
print(run["outputs"][0]["value"])  # True for ligand availability
context = run["pose_context"]
print(context["target_requirement"]["site"])
for pose in context["poses"]:
    print(pose["pose_index"], pose["declared_target"]["site"])
    print(pose["verified_scope"], pose["context_issue"])
    print(pose["region_observations"])
```

**The answer is no.** Pose 0 carries the observation of A and a different
site declaration. Pose 1 declares A and has no completed observation. The
availability field retains its original meaning. Neither record establishes
binding, inhibition or measured contacts.

## Interpret incomplete records

| What you see | What the source establishes |
| --- | --- |
| `sequence_evidence` is `None` | No lookup was supplied for this occurrence. |
| A searched source has `hit_count=0` | The lookup found no indexed match within that source's scope. |
| `observation_references` contains a link | The observation belongs to a source outside the query. The link carries provenance only. |
| `region_observations` is empty | No note was supplied for that pose. |
| A `reported` note has `regions=[]` | The source explicitly listed no regions. |
| A `partial` note has a reason | The source recorded a list with limited coverage. |
| An `unevaluated` or `unresolved` note has `regions=None` | Read the reason. No region list is available. |

## Review your own saved records

Use {func}`peptidemt.review_candidate_evidence` with a saved
{class}`peptidemt.AssessmentSet`. Supply the detached results of
{ref}`an exact sequence lookup <peptide-evidence-reader>` by occurrence token.
The example creates its own synthetic equivalent in `invented_lookup()`.

```python
from peptidemt import review_candidate_evidence

result = review_candidate_evidence(
    assessment,
    lookups={"input-1": lookup},
    pose_observations=notes,
    include_proposal_details=True,
)
```

Each {class}`peptidemt.PoseObservation` uses the run and token in the
current assessment. Its binding digest, structure index and chemical state
index must come from the observation's source. The example supplies its
notes in reverse order. Changing a digest or a state breaks the link.
Use a distinct source locator for each statement on a pose. Disagreements
remain separate. PeptideMT treats region names as supplied text and
performs no coordinate analysis or chemical identity inference.

The review reads the supplied records in memory. Keep the original
assessment, lookup provenance and observation sources for replay. The
assessment digest covers only the assessment. Source annotations, assay
context and evaluated views may contain private information. Inspect
these fields before sharing a review. Proposal headers, sources,
chemistry and context are opt-in.
