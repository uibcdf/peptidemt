(showcase)=
# Cookbook and tested cases

Start with the [development installation](../about/index.md) and run the
commands from the repository root. The examples below use invented data,
saved results or published observations. None needs a live predictor.

| I want to… | Start here | What I need |
| --- | --- | --- |
| Check which pose a note describes | [Read the evidence for a peptide](candidate_evidence.md) | The supplied invented assessment and Python example. |
| Follow a result back to a paper | [Which specimen did the MDM2–p53 paper measure?](mdm2_p53_review.md) | The supplied sheet and Python example. Jupyter is optional. |
| Understand why two identical inputs have different records | [Preparing inputs and selecting saved results](../user/quickstart.md) | PeptideMT alone for in-memory data. MolSysMT for FASTA. |
| See what a saved model result contains | [Replaying the Macrel case](macrel_replay.md) | The supplied JSON. The model stays unloaded. |
| Compare methods on the same observations | [Reading a benchmark](benchmark_report.md) | The checkout and its invented example. Scikit-learn supplies ROC-AUC. |
| Find what an earlier study established | [Reading the case studies](case_studies.md) | The study summaries. Some original files have restricted access. |

## First exercise · follow a missing result

Run the following two commands in separate processes. Choose a new directory
for the first one. Everything needed for replay stays in that directory.

```bash
python -B -I examples/design_round_workflow.py prepare saved-design
python -B -I examples/design_round_workflow.py replay saved-design
```

Read the printed JSON. There are four input occurrences. Only `input-1`
received a follow-up request. Its `optional_marker` is missing, yet the
occurrence remains visible. The final action is a saved request. Reopening
the files leaves it unexecuted.

- {ref}`Inspect the two rounds <run-two-rounds-with-saved-evidence>` to see
  what the second assessment reuses.
- {ref}`Record a manual choice <save-a-round-from-a-manual-selection>` using
  `saved-design/second/assessment.json`. The recipe also shows how to
  end the review without asking for an action.
- {ref}`Try a mixed round <run-a-mixed-design-round>` to track a reordered
  pool, an invented child and one missing label.

## Find a runnable example

All filenames below are relative to `examples/`. Each row links to the
instructions and the expected result. The first group includes its inputs.

| File | What to look for |
| --- | --- |
| `candidate_evidence.py` and `invented_evidence.json` | {ref}`Review two poses <candidate-evidence>` and a reported observation for a tagged specimen. |
| `w1_selection.py` | {ref}`Five repeated inputs <replay-invented-values>` have different recorded values. One lacks a required field. |
| `fasta_ingestion.py` | {ref}`FASTA ingestion <read-fasta-example>` preserves two identical entries and an empty record. Requires the MolSysMT reader. |
| `design_round_workflow.py` | {ref}`Two-round replay <run-two-rounds-with-saved-evidence>` shows which field was missing and who received a follow-up. |
| `mixed_design_round.py` | {ref}`Mixed-round replay <run-a-mixed-design-round>` shows which records come from earlier work. |
| `replay_macrel_qualification.py` | [Saved Macrel results](macrel_replay.md) retain all 17 occurrences, including 11 exclusions. |
| `mdm2_p53_review.py` and `mdm2_p53_review.ipynb` | [Paper review](mdm2_p53_review.md) keeps eight parent observations separate from four labelled specimens. |

## When you have the original files

These recipes need additional inputs. The historical studies remain readable
in the [case guide](case_studies.md) without those files.

| Recipe | Required input | What to check |
| --- | --- | --- |
| [HydrAMP workflow](../user/hydramp_workflow.md) · `replay_hydramp_workflow.py` | Matching generation and assessment files with both expected digests | Each assessment belongs to the recorded proposal occurrence. |
| [Analogue ancestry](../user/analogue_redesign.md) · `replay_analogue_workflow.py` | An analogue receipt and an optional matching assessment | Parent outcomes, missing children and ancestry survive replay. |
| [Experimental evidence](../user/peptide_evidence.md) | A local SQLite snapshot and its expected identity | The source, specimen, assay and search coverage travel with the finding. |
| {ref}`Functional and pose evidence <review-reused-functional-and-pose-evidence>` | Saved assessments and a BindingMT archive with its receipt | Each recorded result belongs to the intended occurrence and context. |

For a short exercise with **invented CSV data**, see
[common assessments](../user/common_assessments.md) and
[PerseuCPP duplicates and conditional outputs](../user/perseucpp_receiving.md).
The [assessment guide](../user/assessment_execution.md) explains the
meaning and limits of a CPP score.

```{toctree}
:maxdepth: 1
:hidden:

candidate_evidence
mdm2_p53_review
macrel_replay
benchmark_report
case_studies
```
