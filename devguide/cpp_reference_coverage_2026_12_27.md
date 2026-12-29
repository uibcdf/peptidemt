# How independent are the available CPP comparisons?

**Local evidence review, 2026-12-27.** The four CPP panels and the saved
MDM2 affinity reference have **zero exact sequence matches**. We cannot
estimate the number of binders a CPP filter would miss from these records.
The reference files also share many sequences across methods. Agreement
among the classifiers alone cannot establish independent support.

[Design question](design_pilot_plan_2026_12_26.md#can-cpp-predictions-narrow-a-search-for-binders) ·
[Specimen review](cpp_binder_coverage_2026_12_26.md) ·
[Published MDM2 measurement pairs](cpp_mdm2_supplement_2026_12_27.md) ·
[Reproduction](#reproduction)

## Do any MDM2 records have matching CPP evidence?

We compared the unchanged sequence displays in the [Li 2010 affinity
reference](mdm2_t1a_qualification.md#delivered-behavior-and-source-reconciliation)
with two sources of CPP evidence. The MDM2 column has 36 occurrences,
including one explicit repeated display. Its **35 reported identities**
have 35 distinct literal strings. We retained all 33 quantified records
and both unquantified outcomes. The MDMX column describes another target.
See [Li et al., Tables 1 and 3](https://doi.org/10.1016/j.jmb.2010.03.005)
and the [source population](mdm2_p4_cohort_eligibility_matrix_2026_11_12.md#population-matrix).

| Comparison against all 35 | Scope | Identities with an exact match |
| --- | --- | ---: |
| Four [CPP panels](evidence/cpp_binder_coverage_2026_12_26.csv) | 22 distinct scored cores | 0 |
| [CPPsite3](https://doi.org/10.5281/zenodo.20065423) | 4,857 indexed records out of 6,788 | 0 |
| [Wender](https://doi.org/10.1073/pnas.97.24.13003) | One curated Table 1 record in the snapshot | 0 |

The last two rows use the [combined snapshot](amp_hemolysis_reference_review_2026_12_01.md#combined-local-evidence-snapshot)
with only those two sources selected. The reader reported both sources
searched on all 35 queries. As a positive control, the C1 penetratin
query returned 160 CPPsite3 records and one Wender record, with **one**
linked uptake observation. That observation concerns a modified specimen.

CPPsite3 retains 1,931 records without a literal index key. They remain
outside this comparison. No missing match supplies a negative CPP label.
The [earlier name search](mdm2_cpp_pilot_feasibility_2026_12_26.md#what-the-current-tools-could-verify)
addressed two different compounds. Neither search establishes full
chemical identity, binding at the requested site or cellular access.
This review leaves the [PMI comparison](mdm2_pmi_retrospective_question_2026_11_12.md)
deferred.

## What do the predictor reference files share?

We compared the published training and evaluation files already in local
custody. Each cell counts **distinct literal strings** in the intersection
of one row and one column. A string may occur in several cells. The
denominators in parentheses count distinct strings within that file group.

| Evaluation files | LightCPPgen training (1,146) | PerseuCPP training (1,934) | May CPP2Vec KELM reference training (823) |
| --- | ---: | ---: | ---: |
| LightCPPgen independent (2,341) | 4 | 77 | 4 |
| PerseuCPP validation (2,523) | 116 | 91 | 76 |
| May CPP2Vec reference tests (814) | 120 | 220 | 37 |

Across the three columns there are 2,667 distinct strings. **289 occur
in all three.** Across the rows there are 3,024 distinct strings, with
301 shared by all three. Of the **425** strings present on both sides,
127 appear in at least one diagonal cell. The remaining **298** appear
only across different methods. Checking each method in isolation misses
those 298. Summing matrix cells would count some strings repeatedly.

- [LightCPPgen](cpp_dataset_resources_2026_11_15.md#known-exposure-to-our-predictors)
  uses the archived MLCPP2 training and independent FASTAs in this
  comparison. The unresolved target disagreement does not affect string
  membership. No label was reassigned.
- [PerseuCPP](scientific_resources/datasets/perseu-data.md) contributes its
  first-layer matrix and four CPP924 and MLCPP2 validation files. The
  MLCPP2 negative file has no header. All 2,184 rows count. The four files
  total 2,524 rows and 2,523 distinct strings.
- [May CPP2Vec](scientific_resources/datasets/cpp2vec-data.md) contributes
  the [May deposit](https://zenodo.org/records/15401029) KELM training
  reference and the KELM and MLCPP test texts. The 826 training rows
  contain 823 distinct strings. The later [v2 GenSet](https://zenodo.org/records/17884470)
  stays outside the matrix.

File membership cannot establish which examples a particular stored model
saw during fitting, whether they influenced tuning, or how strongly two
models' errors correlate. The diagonal counts also combine different
published collections within a method. They do not establish leakage in
any specific run.

## What about the 22 pilot queries?

None of the 22 CPP cores or 35 MDM2 strings occurs literally in the ten
files used for the matrix. The separate v2 GenSet matches five CPP cores
and zero MDM2 strings. All five matches are outside the 13 queries on
which the accepted May CPP2Vec route was used.

| CPP panel | Queries | Exact matches in v2 GenSet | Remaining limits on independence |
| --- | ---: | ---: | --- |
| [C1](cpp_C1_2026_11_15.md#frozen-queries-and-experimental-entities) | 3 | 3 | Known examples. Two earlier LightCPPgen results were reused. |
| [Sanders](cpp_sanders_assay_panel_2026_11_26.md#source-overlap-and-conflicting-labels) | 6 | 2 | Peptides 3 and 4 match. The investigators in the original study selected the panel using a classifier. |
| [BaggingCPP](scientific_resources/datasets/baggingcpp-hela.md#source-overlap-screen) | 8 | 0 | Model-selected panel. The earlier extended screen found relatives of the cortistatin fragment. |
| [Chu](cpp_matched_uptake_review_2026_11_27.md#the-proposed-five-view-comparison) | 5 | 0 | The panel was chosen after seeing fluorescence. Six contrasts share the five specimens. |

## What changes when we include six archived studies?

**Extended review, 2026-12-27.** We checked six primary studies with
retrievable, previously reviewed sequence fields and source comparisons.
The 528 rows include one noncanonical display, Chu J37, which remains
outside the literal comparison. The other 527 rows contain **521 distinct
strings** across the studies. None matches the 35 MDM2 displays.

Training, evaluation only and neither partition the strings against the ten
files above. The separate GenSet column can overlap any of those three.
Counts are independent of the assay outcome and the source's class labels.

| Reviewed source | Comparable rows | Distinct | Training | Evaluation only | Neither | GenSet v2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ramaker, TS1](scientific_resources/datasets/ramaker.md#measured-endpoint-and-access) | 474 | 474 | 395 | 13 | 66 | 404 |
| [Chu, S1 type 1](scientific_resources/datasets/chu-u2os.md#assay-and-availability) | 22 | 20 | 2 | 0 | 18 | 3 |
| [BaggingCPP, Table 4 including controls](scientific_resources/datasets/baggingcpp-hela.md#assay-identity-and-access) | 12 | 12 | 2 | 0 | 10 | 1 |
| [Gronewold, Table 1](cpp_second_panel_identity_followup_2026_11_26.md#identified-37-c-panel) | 5 | 5 | 1 | 0 | 4 | 5 |
| [Guo, Fig. 3](cpp_matched_uptake_review_2026_11_27.md#other-source-dispositions) | 2 | 2 | 0 | 0 | 2 | 2 |
| [Milech, Supplementary Table 2](scientific_resources/datasets/milech-see.md#assay-identity-and-access) | 12 | 12 | 2 | 0 | 10 | 4 |
| **All six, repeated strings counted once across studies** | **527** | **521** | **400** | **13** | **108** | **415** |

Two pairs of Chu rows share a core, one pair with different linkers.
Four strings occur in two primary studies. The [Stalmans compilation](scientific_resources/datasets/stalmans-cp-response.md#negative-records-and-source-separation)
stays separate. Two of its nine previously audited canonical strings
already occur in the primary tables. None of the nine matches T1a.

**What an exact lookup misses.** For 60 of the 108 strings absent from
the ten files, the earlier source screens had already recorded a nearby
sequence in those files. The smallest recorded whole-string edit distance
was one for 46 and two for 14. The other 48 lack such a hit. Of the 108,
58 occur in GenSet v2, including 43 of the 60 with a nearby match. These
are overlapping observations. Neither distance nor file membership can
prove what a fitted model saw.

**Same core, different experiment.** Thirteen of the original 22 queries
come directly from the Chu and BaggingCPP tables. Looking only at other
studies, three queries recur. All three Wender cores occur in Ramaker,
and penetratin also occurs in Chu. Wender reports an uptake fit in Jurkat,
Ramaker measures FAM conjugate fluorescence in HeLa and Chu measures
fixed-cell fluorescence in U2OS. These do not replicate one endpoint.
Milech measures cargo complementation and preserves the published fragment
within its fusion context.

**Implication for the pilot.** Keep the four panels as retrospective
comparisons. An independent assessment needs evidence on the same
material for both outcomes and a record of how candidates entered the
panel. Record exposure across all participating methods and keep unknown
fit histories visible. The [supplementary series](cpp_mdm2_supplement_2026_12_27.md)
has 206 paired records. It supplies no validated classifier representation
for the modified materials. This review establishes no joint probability,
classifier ranking or rule for excluding candidates.

## Reproduction

The [seven opt-in tests](../devtools/tests/test_cpp_reference_coverage.py)
use the [shared PeptideMT data directory](README.md#shared-development-data).
The environment variable below points to that directory. The checks read
only existing files. The [November checkpoint](restart_checkpoint_2026_11_28.md)
pins the case receipts through `RESTART_CHECKPOINT_2026_11_28.json`
(SHA-256 `893e8e76e068da98a0b6db7867782b6c25215b324908486620b24ad631032a00`).
The external validation receipt leads to the assay panel receipt and
its text file hashes. T1a, the snapshot and its readback use the pins
in the linked receiving records. The snapshot reader also verifies the
logical ID. The [original data terms](peptide_evidence_distribution.md)
and private custody remain unchanged.

For C1 the [qualification record](evidence/cpp_C1_qualification_2026_11_15.json)
supplies all three queries. For Sanders, BaggingCPP and Chu, the test
resolves each saved report's occurrence token in its original assessment
and checks that the methods agree on the input. The specimen table uses
`Peptide-N` for the Sanders `peptide-N` key and `row-N` for the BaggingCPP
row number. No comparison uses row position or sequence normalization.

```bash
PEPTIDEMT_CPP_REVIEW_DATA="$peptidemt_local_data" \
  python -m pytest --receptor=llm devtools/tests/test_cpp_reference_coverage.py \
  devtools/tests/test_cpp_binder_coverage.py devtools/tests/test_mdm2_cpp_pilot.py \
  devtools/tests/test_cpp_review_choices.py
```

The initial 12-test run passed before the six-study extension. The four
additional checks use the original receipt hashes and verified local
transcriptions. All five archived comparisons cover the same set of 23
file digests. The first inspection encountered missing distances in the
extended-match category. The corrected tally uses only the recorded
exact and near groups and verifies the exact hits against the ten files.
It leaves the extended category separate. No distances were recomputed.

All **16 tests passed** with the review changes over
[f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28).
In a separate run without private data, all four specimen checks passed
and the seven opt-in checks skipped. Both used the editable
`MolI_dev@3.14` installation on Python 3.14.10 under the
[bounded D49 profile](design_pilot_plan_2026_12_26.md#validation-and-handoff).
The 16-test run took 1.74 seconds with a sampled aggregate peak of
111.7 MiB. Network connections, provider imports and subprocesses were
blocked in the test process. No model ran and no scientific allowance
or result changed.
