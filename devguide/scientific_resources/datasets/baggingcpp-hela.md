# BaggingCPP HeLa experimental panel

[Section index](README.md) · [Catalogue](../README.md).

- ID: `baggingcpp-hela`
- Labels: `family:cpp`
- Source snapshot: 2026-11-26 review of Yakir, Chang, Gal and Tubiana,
  NeurIPS 2025 FM4LS workshop paper, OpenReview `teu3GAjqLi`, Tables 3–4 and
  Appendix A.5

## Assay, identity and access

The source reports eight computationally selected candidate peptides,
two known CPP controls and two peptide negative checks. All twelve
have identified cores of 10–15 residues and N-terminal FITC specimens.
Table 4 reports per-peptide means and standard deviations for two separate
conditions in HeLa cells at 37 °C. The incubation time is 60 minutes and
the nominal concentrations are 12 and 24 µM. The readout is integrated
green fluorescence in washed, fixed cell layers. The table refers to
confluency normalization and the methods to cell counts. The exact
relationship between those normalizations is unspecified. Complete
specimen chemistry, independent replicate counts, raw measurements, a
detection limit and control distributions are unverified. Fixed-layer
fluorescence leaves molecular integrity, cell-surface signal and cytosolic
access unresolved. The public PDF text supplied the table and assay
descriptions. Direct PDF downloads returned HTTP 403. Reuse terms for the
assay table remain unverified. The table transcription and row-level
matching evidence are kept locally. [Workshop paper](https://openreview.net/attachment?id=teu3GAjqLi&name=pdf).

## Source-overlap screen

The twelve core strings were screened against the same 20 pinned
collections used for the previous reviews, plus the received Ramaker
TS1 context table. The screen used exact strings and whole-string
Levenshtein distances of one or two. A second pass checked for an exact
shared seven-residue stretch or global edit similarity of at least 0.70,
calculated as one minus edit distance divided by the longer length.
These are descriptive source screens. Fitted-artifact exposure and
complete family-level separation remain unresolved. [Previous source
review and Ramaker context](ramaker.md#source-overlap-and-matched-comparison).

| Source group in Table 4 | Rows | Exact or within two edits | Extended screen |
| --- | ---: | ---: | --- |
| Model-selected candidates | 8 | 0 | The cortistatin fragment has four distinct hits. Three have four edits over 14 residues and at least one shared seven-residue stretch. The fourth shares a stretch and has five edits. The other seven candidates have no hit. |
| Negative checks | 2 | 0 | Neither has an external hit. The SIFamide check is one edit from a tested candidate in the same panel. |
| Known CPP controls | 2 | 2 | Both have exact source matches in at least one method reference collection. |

The four cortistatin-fragment matches carry negative labels in the
matching reference files. These include the shared MLCPP2 independent
FASTA, PerseuCPP MLCPP validation negatives, and the May CPP2Vec KELM
reference training or MLCPP test sets. Matches also occur in the
historical Sanders compilation and the separate v2 GenSet. Preserve
the family-sensitive signal and those source labels in interpretation.
The two known CPPs anchor the assay. At least one exact control appears
in each of the three methods' inspected reference groups. [CPP2Vec
data](cpp2vec-data.md) · [PerseuCPP data](perseu-data.md) · [Historical
Sanders release](sanders.md).

## Proposed comparison for review

The authors report clear uptake for the cortistatin fragment and
angiotensin I. Two other candidates, the immunomodulating peptide and
the antifungal peptide, have means below **both** negative-check means at
**both** reported concentrations. This is a descriptive relationship
between means. The source supplies no detection decision for those two
rows. Angiotensin I has a mean between the two negative checks and the
known CPP controls at each dose, with substantial dispersion. The
cortistatin-fragment mean is markedly higher and its related sequences
limit its use as a source-separated example. The other four candidates
retain their measured values and uncertainty. [Table 4 and Appendix
A.5](https://openreview.net/attachment?id=teu3GAjqLi&name=pdf).

A proposed finite follow-up uses the eight tested candidate cores as
standalone sequence views, with the four measured controls as assay
references. Use the 12 µM readout for the primary descriptive comparison
and retain 24 µM as a second condition for the same specimens. Show the
two author-detected rows against the two below-control rows, with
separate interpretation for the source-related cortistatin fragment,
and report all eight native scores if a case is approved. The main
low-overlap contrast is angiotensin I against the two below-control
candidates. Each labelled specimen remains a separate chemical entity.
The original model-based candidate selection and uncertain experimental
labels limit population-level performance and calibration claims. The
low-overlap contrast has one author-detected candidate. A multi-family
independent validation panel remains open.

The source review used zero model calls. The pilot compared the eight
candidate scores from LightCPPgen and PerseuCPP. D73 subsequently added
the accepted May CPP2Vec route to the same eight views. [Base pilot](../../cpp_baggingcpp_pilot_2026_11_27.md) ·
[D73 comparison](../../cpp2vec_experimental_acceptance_2026_11_27.md) ·
[Completed Sanders pilot](../../cpp_sanders_pilot_2026_11_26.md).

## Related endpoint

Bhandari et al. provide a 2026 cytosolic accumulation study with
source-data links. Its linear CPP example is a four-length polyarginine
series, including an R5 core shorter than the common six-residue input
filter. This single-family series addresses an orthogonal endpoint
and supplies limited family diversity for CPP-classification review.
[CHAMP primary study, Figure 5](https://doi.org/10.1038/s42004-026-01898-8) ·
[Linked data deposit](https://doi.org/10.6084/m9.figshare.30935729).
