(case-study-guide)=
# Reading the case studies

Start with a question about a result. The exercises below use the counts
and conclusions in the study records. You can work through them without
the original model files, assay tables or structural archives.

**Where to find the records.** The study links point to a fixed revision
in the private Forgejo repository. In a local checkout, open
`devguide/implemented_workflows_2026_12_05.md` for the same study names,
source links and tests. The [cookbook](index.md) identifies the files
needed for each runnable example.

## How many observations are there?

Start with the [MDM2–p53 notebook](mdm2_p53_review.md). Find the control
in the second parent table. One assay reports no disruption. Another
has no paired control measurement in the sheet. **Which of these two
can you quote as an observed negative result?** Only the first, and only
for the interaction and cells in the cited figure.

Now read three other records with the same question in mind.

| Record | Try this check | What explains the count |
| --- | --- | --- |
| [MDM2 and MDMX affinity tables (T1a)](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/mdm2_t1a_qualification.md) | Reconcile 36 displayed rows with 70 evidence records. | Two target columns give 72 occurrences. A repeated display accounts for two links to earlier evidence. Of the 70 records, 66 are quantified and four remain unquantified. |
| [Historical HydrAMP comparison](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/hydramp_historical_real_comparison.md) | Compare the primary row with the two sensitivity rows. | Both versions have ROC-AUC about 0.654 on 38 stable groups. The other rows assign the same ambiguous group in opposite ways. They describe two readings of the same data. |
| [Peptide evidence snapshot](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/amp_hemolysis_reference_review_2026_12_01.md) | Distinguish a database match from an assay observation. | Several catalogue records can point to one measurement. The [snapshot reader](../user/peptide_evidence.md) keeps source coverage and observation links separate. |

For another example in the checkout, read
`devguide/cpp_mdm2_supplement_2026_12_27.md`. Of 413 reported IDs, 206
have both measurements. The 172 pairs of numerical values and 34 pairs
with an inequality explain the total. The count describes measurement
coverage. It cannot tell us how many compounds met a scientific objective.

## Are comparisons independent?

A *cell-penetrating peptide* (CPP) score refers to the input a classifier
received. A paper may describe a chemically modified specimen. Follow the
unit of observation through the four studies below.

| Study | What was compared | What to watch for |
| --- | --- | --- |
| [C1](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/cpp_C1_2026_11_15.md) | Three sequence queries and separately described experimental specimens | The recorded scores refer to the sequence views. A displayed percentage cannot measure uptake of the modified material. |
| [Sanders](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/cpp_sanders_pilot_2026_11_26.md) | Six views and five comparisons with one reported negative specimen | The same negative appears in every comparison. The five comparisons share evidence. |
| [BaggingCPP](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/cpp_baggingcpp_pilot_2026_11_27.md) | Eight views, two assay conditions and a [later method comparison](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/cpp2vec_experimental_acceptance_2026_11_27.md) | The same specimens contribute under both conditions. The later method used the original eight views. |
| [Chu U2OS](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/cpp_chu_u2os_pilot_2026_11_28.md) | Five views and six contrasts in one fluorescence assay | The contrasts reuse specimens. A lower signal alone supplies no negative class label. |

**Try counting again.** These four panels contain 3 + 6 + 8 + 5 = 22
scored views. The historical appendix in the [benchmark tutorial](benchmark_report.md)
covers the last three studies only. Its eight operations count executions,
including the BaggingCPP follow-up. Neither count gives the number of
independent experiments. See `devguide/cpp_reference_coverage_2026_12_27.md`
for the separate review of records shared across sources.

## What did a successful software check establish?

| Case | What the record establishes | How to inspect it |
| --- | --- | --- |
| Macrel W3/W4 | Six of 17 supplied occurrences have recorded model rows. The other eleven remain traceable. | [Replay the supplied assessment](macrel_replay.md). |
| [HydrAMP H4](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/hydramp_h4_qualification.md) | Each of two batches has 16 proposals and 15 compatible assessment views. The same token can occur in both batches. | [Read the two batch summaries](../user/hydramp_workflow.md). Replaying them requires the original paired files and digests. |
| [Analogue case R3](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/hydramp_redesign_R3_qualification.md) | A saved child has verifiable parentage. The two methods disagree on the direction of the change. | [Inspect the ancestry example](../user/analogue_redesign.md). Its original receipt is separate. |
| [Later H4 comparison](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/evaluation_and_selection.md) | Eight attempts returned zero children. A later assessment of two saved views has its own record. | Compare the sections on the executed H4 comparison and the assessment of saved views. An attempt and a returned child count different things. |
| [Human MDM2–p53 reference (T0)](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/mdm2_t0_qualification.md) | The recorded 1YCR pair describes a reference structure. | Compare the participants with the [three structures in the notebook](mdm2_p53_review.md). The reference alone supplies no observation for either parent. |
| [BindingMT exchanges](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/d52_bindingmt_consumer_case_disposition_2026_11_24.md) | P1–P3 check that identities, atom mappings and saved values survive exchange. | Look for which examples use artificial data and which checks concern correspondence. |
| [3PTB, 5X72 and the HADDOCK3 tutorial](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/target_directed_demonstrator.md) | The archives preserve result identity. The tutorial complex uses mouse MDM2. | Distinguish the archive checks from the human reference above. Reading an archive supplies no new experiment. |

## Which cases are proposals?

The [five design problems](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/design_examples.md) describe four conceptual
cases (A–D) and one published reference (E). The
[twelve CPP briefs](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/cpp_guided_projects.md) and
[four supplementary questions](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/cpp_case_portfolio.md) are planning
material. A published example can also appear in a brief. Count the
original study once, regardless of how many documents discuss it.
