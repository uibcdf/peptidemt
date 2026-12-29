(benchmark-report-recipe)=
# Reading a benchmark with incomplete results

Three methods report results on nine records. All nine have at least one
usable result. How many **labelled observations** can we use to compare all
three methods on exactly the same evidence?

This exercise uses invented records, scores and times. The development
command lives in `devtools/` in the source checkout. Run the commands from
the repository root with PeptideMT installed. No predictor or private data
is needed. Without scikit-learn the report keeps the coverage and gives
a reason for the unavailable ROC-AUC.

## Read the report before comparing numbers

```bash
python -m devtools.benchmark_report --example
```

1. **Check independence.** One reference was used to tune C. Seven
   documentation gaps remain. Replaying the files reproduces these
   findings and leaves the independence question open.
2. **Count usable results.** A and B each have seven. C has five.
   Only one occurrence has usable results for all three. That occurrence
   has no measured label, so the answer to the opening question is **zero**.
3. **Check the denominator for each pair.** In the saved example below,
   “Both passed” counts occurrences. Add the positive and negative counts
   to get the number of observations used for each comparison.

```{include} ../../../devguide/evidence/benchmark_report_example_2026_12_27.md
:start-after: Paired comparisons
:end-before: “Both passed”
```

A and B share five usable results. Four have labels. ROC-AUC measures
how often a positive ranks above a negative, with half credit for a tie.
A scores higher than B on those four observations. C scores higher than
A on a different pair of labelled observations, and B scores higher than
C on yet another pair. These comparisons give no overall winner.

**Read costs separately.** Two recorded times add up to 3.75 seconds.
A third time is missing. Eight links reuse saved evidence. The total
describes the invented operations in this report. It will stay the same
even if your computer prints the report more quickly.

## Reopen a saved plan and check the results

Use a fresh directory for the two JSON files. If `benchmark-demo` already
exists, choose a new name throughout. Run each command only after the
previous one succeeds.

```bash
mkdir benchmark-demo
python -m devtools.benchmark_report --example costs --plan --json > benchmark-demo/plan.json
python -m devtools.benchmark_report --example costs --plan-report benchmark-demo/plan.json \
  --archive-costs --json > benchmark-demo/results.json
python -m devtools.benchmark_report --example costs --plan-report benchmark-demo/plan.json \
  --archive-costs --verify-report benchmark-demo/results.json
```

The last command checks the plan, reproduces the results and prints
Markdown. Compare it with the
{download}`worked report <../../../devguide/evidence/benchmark_report_example_2026_12_27.md>`.
With the recorded statistics backend, the report includes the table above.
A changed result or a plan from another example stops verification.
Keep both JSON files. Markdown leaves out some details needed for replay.

The optional `--archive-costs` appendix reads a supplied summary of eight
historical operations in [three earlier studies](case_studies.md).
Its 21.46 seconds belong to those studies alone. The command never opens
their private files. Omit the option from **both** results commands to
keep the exercise entirely synthetic.

## Try a case with no usable contrast

```bash
python -m devtools.benchmark_report --example xy
```

X and Y both pass three occurrences. Find the repeated reference,
unlabelled observation, missing pair and assumed background in the
exclusions. No paired positive or negative observation remains. The
report displays **Unavailable**. A zero ROC-AUC would make a different
claim about an observed ordering.

For the underlying records in the checkout, open
`devguide/benchmark_report_2026_12_27.md`. It explains the study
register, the empty planned assessment and the saved results.
The example can reconstruct its own plan in memory. It cannot establish
when anyone first saw the results.
