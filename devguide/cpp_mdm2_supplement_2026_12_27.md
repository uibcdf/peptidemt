# How many MDM2 records also have a cytosolic exposure measurement?

**Supplementary Data 1 reviewed, 2026-12-27.** In the workbook published
by [Chandramohan et al.](https://doi.org/10.1038/s41467-023-43346-4),
**206 of 413 peptide IDs** have both a binding KD and a four-hour
NanoClick EC50 on the same row. Of these, **172** have two numerical
values and **34** have one inequality. These are counts of reported
measurements. They say nothing about how many compounds succeeded or how
often a CPP classifier would have identified them.

[Original workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10786919.1/41467_2023_43346_MOESM4_ESM.xlsx) ·
[First figure review](cpp_binder_coverage_2026_12_26.md#the-one-matched-identifier) ·
[Independent evidence question](design_pilot_plan_2026_12_26.md#what-would-answer-the-question)

## Coverage by peptide ID

Use sheet `Supp Data 1`, column A for the reported MP-ID, AG for the
fluorescence polarization binding KD and AE for the four-hour NanoClick
EC50. Both endpoint headers specify nM. The article's [binding methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10786919/)
describe a competitive fluorescence anisotropy assay with Mdm2(1–125).
The sheet labels AG by assay and quantity. It does not identify a
construct separately for every row.

| Workbook block and inclusive rows | Peptide IDs | Both numeric | Both, one limit | KD only | NanoClick EC50 only | Neither field |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ATSP analogues, 4–366 | 363 | 143 | 24 | 86 | 12 | 98 |
| C-terminal tail analogues, 371–412 | 42 | 29 | 6 | 7 | 0 | 0 |
| D-peptide analogues, 417–424 | 8 | 0 | 4 | 4 | 0 | 0 |
| **Total** | **413** | **172** | **34** | **97** | **12** | **98** |

The KD column contains 303 results and the EC50 column contains 218,
including limits. Of the 34 pairs with a limit, 18 have a lower bound
on EC50, nine a lower bound on KD and seven an upper bound on KD. Eight
of the 97 KD-only entries have an upper bound. The workbook supplies
neither an exact number at those limits nor a biological class for
missing cells.

- Repeated headers, empty separators, the two small molecules on rows
  428–429 and trailing formatting stay outside the peptide denominator.
  The first range check included blank rows 367 and 413. Inspecting the
  stored cells resolved both discrepancies. Row 410 has a blank AE field.
- AF holds percent effect. There are 24 rows with AF and no AE. The
  cellular activity to affinity ratio used in the article also cannot
  replace AE because it already uses binding affinity.
- MP-081 on row 4 is the reference from Figs. 2a and 3a. It contributes
  once to the 172 numeric pairs. The [earlier 32-row table](evidence/cpp_binder_coverage_2026_12_26.csv)
  retains its original scope. Adding its MP-081 record would double count
  this observation.

## What constitutes one observation?

The 413 MP-IDs are distinct. Column B contains 407 distinct chemical name
strings. Counting complete pairs **before** comparing the names gives
202 distinct names among the 206 pairs, including 168 among the 172
numerical pairs. Four names each occur on two paired rows. Preserve the
individual records. A shared name alone cannot establish identical
material, batch or replication.

[NanoClick](https://doi.org/10.1021/acschembio.0c00804) gives a relative
cumulative cytosolic exposure readout for tagged material. The original
brief concerns the intact, unlabelled compound in a particular cell
context. Neither MP-ID nor chemical name establishes that correspondence.
This workbook also supplies no validated mapping from the modified
specimens to the canonical sequence views required by the three
classifiers. The number of pairs with a validated CPP prediction remains
unestablished. We have no basis here for a joint probability, eligibility
threshold or a claim of improved selection.

## Do the two measurements and the CPP score refer to the same material?

**First documentary check, 2026-12-27.** The workbook establishes 206
pairings by reported ID. It does not establish a third observation from
a CPP classifier on each of those materials. The distinction matters for
the [target-directed design question](design_pilot_plan_2026_12_26.md#which-molecule-does-the-prediction-describe).

| Question | Evidence in the reviewed records | What remains unresolved |
| --- | --- | --- |
| Can we identify each row? | Columns A and C each have 413 distinct, nonempty labels. Column B has 407 distinct names. | A unique label identifies a record. Batch identity requires separate evidence. |
| Do both assays identify their specimens independently? | In all three peptide blocks, one set of identity columns A–C accompanies both results. Neither assay has a separate specimen or batch identifier column. | Whether the exact same chemical form was used in both assays cannot be counted from these columns alone. |
| Does the tagged reference establish exposure of the parent? | [MP-081](cpp_binder_coverage_2026_12_26.md#the-one-matched-identifier) has a single row and an explicit derivative identity. | The parent compound's exposure remains unresolved. |
| Is there a CPP class score for the measured form? | The [three accepted resources](design_pilot_plan_2026_12_26.md#which-molecule-does-the-prediction-describe) describe sequence views. The workbook gives no validated correspondence to those views. | The number of supported full-specimen predictions is unknown. Missing support gives no negative class label. |

### What a name-only match would change

Across the full sheet, 402 chemical names occur once, four twice and one
three times. Among the 172 rows with two numerical results, four names
each occur twice. **Both reported values differ within every one of those
four pairs of rows**, even after ignoring differences in decimal formatting.
Those differences cannot identify a cause or establish replication.

Counting all possible matches by chemical name would yield **216 pairs**
of reported fields, including bounds. Only **206** share an MP-ID. The
other **10** would associate results across IDs. The check counted the
possible matches from the frequencies of each name in the two columns.
It created no extra records and retained all eight paired IDs with
repeated names.

Two other records illustrate the limits of matching by sequence. The
[Chu records J11 and J23](scientific_resources/datasets/chu-u2os.md#assay-and-availability)
share a core but differ in linker. In [C1](cpp_C1_2026_11_15.md#frozen-queries-and-experimental-entities),
the score describes the recorded sequence while the uptake experiment
used a labelled specimen. Neither example licenses transferring an
observation between materials.

## Verification and custody

The investigator authorized the public supplement lookup and download.
The [PMC archive index](https://pmc-oa-opendata.s3.amazonaws.com/PMC10786919.1/PMC10786919.1.json)
identifies the paper, version 1, the CC BY designation and the workbook.
The workbook matches the archive MD5. Both files were copied to
`local_data/cpp-mdm2-chandramohan-2026-12-27/` under the [shared data procedure](README.md#shared-development-data)
and verified byte for byte. Only the aggregate analysis and checks are in
the checkout. No authors were contacted.

| Private local copy of public source | Bytes | SHA-256 |
| --- | ---: | --- |
| `PMC10786919.1.json` | 2,137 | `dc66723e4b833ec86aa236102d638dd8113740ae1d3a2408f3f656302751694f` |
| `41467_2023_43346_MOESM4_ESM.xlsx` | 104,925 | `cc814db9acd610018f8cf4d6b030a95fb5a3659aa49bb3644c0883700a637553` |

The [checks](../devtools/tests/test_chandramohan_coverage.py) read literal
worksheet cells after verifying both digests. A separate DOM readback
classified cell addresses by column and intersected their row sets. Both
reads agreed on the totals, limits and repeated names. This verifies the
count on one publication. An independent biological replication remains
outside this review.

```bash
PEPTIDEMT_CPP_REVIEW_DATA="$peptidemt_local_data" \
  python -m pytest --receptor=llm devtools/tests/test_chandramohan_coverage.py
```

All three tests passed in the editable `MolI_dev@3.14` profile on Python
3.14.10 over [f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28).
The run used the [bounded D49 profile](design_pilot_plan_2026_12_26.md#validation-and-handoff)
and took 0.82 seconds with a sampled aggregate peak of 81.4 MiB. No
model, molecular preparation, training, installation or GPU was used.

**Correspondence follow-up, 2026-12-27.** The extended check
(`test_chandramohan_coverage.py`, SHA-256
`a6b7fb5fdefbd78c98efb3ed182879fc081a7c99a2b2c15b4dbdfbc96d3d69c2`)
read the same verified workbook. Five worksheet tests and the reporting
protocol test passed together under the same local profile. The
supervised run took 13.34 seconds with a sampled aggregate peak of 93.6 MiB.
The scope was limited to published record identity and aggregate counts.
