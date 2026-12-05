(showcase)=
# Cookbook and tested cases

Use the development installation of PeptideMT. The examples below identify
the input files, the operation you can repeat and the evidence to look for.

## Try a design workflow

| Recipe | Input | What to check |
| --- | --- | --- |
| {ref}`Prepare candidates and review saved scores <user-quickstart>` | Ordered sequence proposals or the bundled Macrel result | Repeated, incomplete and excluded occurrences retain their identities and reasons. |
| {ref}`Run two rounds with saved evidence <run-two-rounds-with-saved-evidence>` | Invented candidates and markers supplied by the example | A follow-up evaluates one occurrence, leaves a field missing and can be recovered in a fresh process. |
| {ref}`Continue with a manual choice <save-a-round-from-a-manual-selection>` | The second assessment from the two-round example | Select an occurrence, record the reason for an action and reopen the exact saved decision. An empty request list records a review that ends there. |
| {ref}`Run a mixed design round <run-a-mixed-design-round>` | Invented parent, child and functional evidence supplied by the example | Carry forward exact matches, receive the child's result and compare user-supplied thresholds on the saved evidence. |
| {ref}`Review functional and pose evidence together <review-reused-functional-and-pose-evidence>` | Saved functional assessments and an owner-format BindingMT archive | Check which evidence belongs to each candidate and which outcomes remain unresolved. |

Run the two-round recipe from the repository root with a new output directory.

```bash
python -B -I examples/design_round_workflow.py prepare saved-design
python -B -I examples/design_round_workflow.py replay saved-design
```

The replay reports four occurrences, the follow-up for `input-1`, and a missing
`optional_marker`. Continue from its `second/assessment.json` in the manual
selection recipe.

## Reopen existing results

| Case | Where to get the inputs | What it exercises |
| --- | --- | --- |
| {ref}`Accepted Macrel assessment <macrel-saved-case>` | Bundled result JSON | Replay two ordering policies against the 17 original occurrences with native values and exclusions intact. |
| {ref}`HydrAMP generation and Macrel assessment <hydramp-workflow>` | Two original H4 batches in shared development data | Verify exact correspondence between generated proposals and assessed views before ranking. |
| {ref}`Saved analogue results <analogue-redesign>` | An analogue receipt and optional matching assessment | Review parent outcomes, child ancestry and the evidence from each method. |
| {ref}`Look up reported peptide evidence <peptide-evidence-reader>` | A verified SQLite snapshot | Find an exact sequence or native source record with specimen, assay and source coverage. |
| {ref}`Receive saved CPP outputs <common-assessments>` | Saved native results and occurrence mappings | Preserve raw scores, conditional fields and explicit failures in a common assessment. |

The [tested workflow and study inventory](https://git.uibcdf.org/MolI/peptidemt/src/branch/main/devguide/implemented_workflows_2026_12_05.md)
covers provider qualification, experimental reference comparisons and
structural exchanges. It gives their original records and reuse limits.

```{toctree}
:maxdepth: 1

macrel_replay
```
