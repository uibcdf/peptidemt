(evaluator-catalog)=
# Evaluators and functional evidence

An evaluator contributes method-specific evidence about a supplied peptide view.
PeptideMT preserves that view, the resource's identity and original outputs.
You can inspect the evidence before making a decision.

| Resource | What a saved result describes | Where to start |
| --- | --- | --- |
| Macrel | Native antimicrobial peptide and hemolysis labels and scores for compatible sequence views | [Replay the bundled assessment](../../showcase/macrel_replay.md) and read the [qualification record](macrel_qualification.md). |
| LightCPPgen | A cell-penetrating peptide (CPP) class score for the recorded sequence view | [Read the invented CSV example](../common_assessments.md) and inspect missing output fields. |
| PerseuCPP | A CPP class score and a separate conditional efficiency result | [Trace duplicate occurrences](../perseucpp_receiving.md) and see when the extra result is absent. |
| CPP2Vec | A class-1 score from the May 2025 resource | [Check the score interpretation](../assessment_execution.md) and the [BaggingCPP follow-up](../../showcase/case_studies.md). |

Each resource has its own supported inputs and experimental use limits.
Class scores alone establish neither measured uptake nor comparability
across methods. The [benchmark tutorial](../../showcase/benchmark_report.md)
uses invented data to show why the set of observations matters.

```{toctree}
:maxdepth: 1

macrel
macrel_qualification
```
