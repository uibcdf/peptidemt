# Can the saved CPP predictions be checked against MDM2 binding and cell access?

**Evidence review, 2026-12-26.** None of the 22 core sequences with a
saved CPP assessment in the four panels has a paired MDM2 binding and
cytosolic exposure measurement in the records reviewed. One additional
published compound, **MP-081**, has both measurements under the same
identifier. It has no corresponding CPP assessment here. We cannot yet
estimate how many useful binders a CPP filter would retain or discard.

[Specimen table](evidence/cpp_binder_coverage_2026_12_26.csv) ·
[Comparison proposal](design_pilot_plan_2026_12_26.md#what-would-answer-the-question) ·
[Original two-compound brief](mdm2_cpp_pilot_feasibility_2026_12_26.md#design-brief)

**Follow-up, 2026-12-27.** The [full workbook review](cpp_mdm2_supplement_2026_12_27.md)
found 206 MP-IDs with paired endpoints, including MP-081. The original
32 records below remain a separate sample. The [independence review](cpp_reference_coverage_2026_12_27.md)
checks the Li 2010 reference and the classifiers' published data.
The CSV now uses the exact [C1 query ID](evidence/cpp_C1_qualification_2026_11_15.json)
`C1-Tat49-57` for the specimen displayed as `Tat49–57`. The earlier
query field used an en dash. No specimen, measurement or count changed.

## What was measured

The unit is one **study and reported specimen**. The 32 rows include nine
records from the [original source sheet](evidence/mdm2_cpp_pilot_2026_12_26.json),
one reference compound from a later paper and 22 experimental specimens
linked to the four CPP panels. The same name can occur in several studies.
Repeat measurements, doses, contrasts and model calls add no rows.
The counts describe this sample only. The number of distinct chemical
entities across publications remains unresolved.

Binding means a reported biochemical MDM2 Ki or KD. Each row
of the following table asks a different question about the second measurement.
**Both** requires the same study and specimen. **Neither** means that the
two specified measurements are missing in the selected panels. A measured
absence of signal still counts as a measurement.

| Second measurement | Both | Binding only | Second only | Neither |
| --- | ---: | ---: | ---: | ---: |
| Access of the intact unlabelled parent in SAOS-2 | 0 | 3 | 0 | 29 |
| Target-independent quantitative cytosolic exposure proxy | 1 | 2 | 0 | 29 |
| Proxy or compartment localization by microscopy | 1 | 2 | 2 | 27 |

The second row counts the NanoClick readout. The third also counts both
Wachter FITC localization observations, including the one with no nuclear
accumulation. The added observations come from different specimens and
cells than the SAOS-2 reporter. Adding microscopy to the second row
therefore leaves the paired count unchanged. All three rows count binding
regardless of strength or construct equivalence. None establishes placement
in the specified region.

For example, joining Chang's ATSP-7041 affinity to Wachter's
FITC-ATSP-7041 localization would create an apparent pair by ignoring
both the change of material and the change of study. Doing the same
for ATSP-7342 would turn a negative localization observation on its
derivative into an unsupported conclusion about the parent.

### The one matched identifier

[Chandramohan et al., Figs. 1b, 2a and 3a](https://doi.org/10.1038/s41467-023-43346-4)
report an Mdm2 KD and a four-hour NanoClick measurement for **MP-081**,
an azide-labelled stapled derivative of ATSP-7041. The [NanoClick assay](https://doi.org/10.1021/acschembio.0c00804)
measures relative cumulative cytosolic exposure independently of MDM2
binding. This describes the signal from the tagged material. Molecular
integrity, nuclear access, equivalence to the unlabelled parent and the
SAOS-2 context remain unresolved. Agreement on the identifier does not
establish a common physical batch.

The cell activity to affinity ratio in Fig. 3b **reuses KD** and was
reported for a selected subset. Counting it as an independent second
measurement would make affinity part of both outcomes. The earlier ReBiL
assays report changes in a protein interaction. Such a change alone cannot
distinguish cellular access from binding or other causes.

The paper describes over 350 analogues. Only the shared reference was
abstracted in this figure review. The [subsequent supplement count](cpp_mdm2_supplement_2026_12_27.md#coverage-by-peptide-id)
resolves coverage at the reported ID level. The [original shortlist](mdm2_cpp_pilot_feasibility_2026_12_26.md#two-proposed-decisions)
remains empty under its stated requirements.

## How to read the specimen table

`study` and `specimen` form the key. `locator` gives figure panels unless
it names a table. A vertical bar separates entries in source order.
`unresolved` means the reviewed evidence does not supply that field.
`none` indicates no linked assessment in these pilots. `form` records
known distinctions relevant to the comparison and leaves other chemistry
open. A record with `scored_core` links the specimen to a **separate**
canonical sequence query, even when both use the same local name.
`core_methods` lists only the classifiers applied to that query.

| Study and primary source | Rows | What the locators cover |
| --- | ---: | --- |
| [Chang](https://pmc.ncbi.nlm.nih.gov/articles/PMC3767549/) | 4 | Two binding records and two FAM derivatives. ATSP-7342 has a measured Ki. The fluorescent control is named FAM-mt-7041. |
| [Li](https://pmc.ncbi.nlm.nih.gov/articles/PMC4269221/) | 1 | Delayed inhibition of the preformed reporter complex. |
| [Wachter](https://pmc.ncbi.nlm.nih.gov/articles/PMC5386833/) | 4 | For each parent, the first ReBiL panel concerns p53–HDM2 and the second BRCA1–BARD1. The two FITC derivatives retain the [figure assignment caveat](mdm2_cpp_pilot_feasibility_2026_12_26.md#evidence-that-must-stay-separate). |
| [Chandramohan](https://doi.org/10.1038/s41467-023-43346-4) | 1 | MP-081 identification, affinity and cytosolic exposure. No conversion to a canonical sequence. |
| [Wender, Table 1](https://doi.org/10.1073/pnas.97.24.13003) | 3 | [C1](cpp_C1_2026_11_15.md#frozen-queries-and-experimental-entities) links three modified specimens to core queries. The uptake fit is distinct from MDM2 binding. The Tat naming and temperature discrepancies remain open. |
| [Sanders, Table 10](https://doi.org/10.1371/journal.pcbi.1002101) | 6 | [Sanders pilot](cpp_sanders_pilot_2026_11_26.md) and [assay review](cpp_sanders_assay_panel_2026_11_26.md#proposed-panel-and-common-assay). Peptide-5 retains the reported negative result in that assay. Peptides 3 and 4 have known reference-set matches. |
| [BaggingCPP, Table 4](https://openreview.net/attachment?id=teu3GAjqLi&name=pdf) | 8 | [Base pilot](cpp_baggingcpp_pilot_2026_11_27.md) and [CPP2Vec extension](cpp2vec_experimental_acceptance_2026_11_27.md#baggingcpp-comparison). Both doses belong to the same eight model-selected candidates. Rows 9–12 are assay controls. Low means leave CPP class unresolved. |
| [Chu, Table S1](https://www.rsc.org/suppdata/md/c4/c4md00131a/c4md00131a1.pdf) | 5 | [U2OS pilot](cpp_chu_u2os_pilot_2026_11_28.md#declared-comparison). The six contrasts share five specimens chosen with knowledge of the fluorescence results. |

LightCPPgen and PerseuCPP each cover 22 linked queries. CPP2Vec covers
the eight BaggingCPP and five Chu queries. These **57 method–query links**
include reused observations. None describes the full modified specimen.
Bulk uptake, internalization and fixed-cell fluorescence leave cytosolic
exposure unresolved. The comparison therefore lacks the overlap needed
to test a predictor even if we relax the compartment requirement.

## What would change the conclusion

**Priority for the predictive question.** Look first for an existing
panel with both measurements on materials the classifiers can represent.
Check the reported chemistry before investing in a full transcription.
Keep a separate count for records that answer only the assay question.
Adding hundreds of such records could still leave zero cases for testing
the predictors.

1. **Can this series support a paired measurement review?** Yes, for
   [published coverage by ID](cpp_mdm2_supplement_2026_12_27.md). Keep
   repeated names, bounds, unreported fields and exclusions separate.
   A stronger claim would require confirmation of the chemical form
   across assays, receptor construct, tag and cell context.
2. **Can it assess the CPP methods?** Check whether any paired materials
   have a supported input representation for the question. More pairs of
   tagged stapled compounds could inform the assay comparison while leaving
   all three sequence classifiers unevaluable. If so, keep the series as
   an attribution case. Removing the tag or staple changes the subject.
3. **Can it measure selection errors?** A credible [fixed-pool comparison](design_pilot_plan_2026_12_26.md#4-test-selection-on-the-fixed-pool)
   needs independent outcomes on candidates that would be excluded as well
   as retained, with training overlap and prior selection accounted for.
   Until that evidence exists, retain the disagreement between predictors
   and leave the benefit, loss rate and joint probability unestimated.

This review adds no scientific decision, classifier evaluations, new
selector or change to D52 or the accepted CPP cases.

## Offline checks

The [coverage tests](../devtools/tests/test_cpp_binder_coverage.py) check
unique study–specimen keys, the original nine records against their
source sheet, the four core panels, assay attribution and the counts
above. The following nine tests passed on the local changes over
[f2a0d16](infrastructure_review_2026_12_01.md#reviewing-candidate-identity-and-saved-pose-scope)
using Python 3.14.10 in `MolI_dev@3.14` under the [same bounded D49 profile](design_pilot_plan_2026_12_26.md#validation-and-handoff).
The supervised process blocked network connections, subprocesses,
private data and scientific provider imports. The checks verify internal
consistency. They cannot independently verify a publication or qualify
a predictive method.

```bash
python -m pytest --receptor=llm devtools/tests/test_cpp_binder_coverage.py \
  devtools/tests/test_mdm2_cpp_pilot.py devtools/tests/test_cpp_review_choices.py
```
