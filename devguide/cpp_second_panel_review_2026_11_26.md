# Second CPP panel source review

**2026-11-26. Documentary review for investigator discussion.** The
transportan series of Soomets et al. gives three measured negative outcomes
against four strong positives in one 0 °C assay stratum. All seven exact
sequence strings occur with positive labels in the published PerseuCPP
training matrix. The same three negatives have `+/−` readings at 37 °C.
Use this series as a retrospective context and label-disagreement control.
Prioritize a different source with matched 37 °C positives and negatives
for the next independent-comparison proposal. [Soomets et al., Table 1](https://doi.org/10.1016/S0005-2736(00)00216-9) ·
[Completed Sanders pilot](cpp_sanders_pilot_2026_11_26.md).

## Soomets transportan controls

Table 1 reports ordinal cellular uptake for Transportan and nine deletion
analogues in Bowes human melanoma cells. The synthesized specimens were
C-terminally amidated and biotinylated on an indicated lysine side chain.
The fluorescence assay uses streptavidin-FITC as a detection reagent after
washing, fixation and permeabilization. Keep these specimen identities
distinct from standalone canonical letter strings. The 0 °C column is a
cold condition for internalization. The numeric fluorescence detection limit
and replicate dispersion for its signs are unverified. The Results text
describes a 30-minute comparison across temperatures. Figure 1 shows a
selected 60-minute series at 37 °C. Keep that figure and the radiolabel
kinetic measurements as separate assay evidence. [Soomets et al., §§2.1,
2.4–2.5, 3.2, Table 1 and Figure 1](https://www.sciencedirect.com/science/article/pii/S0005273600002169).

| Table 1 specimens | At 0 °C | At 37 °C | Proposed use |
| --- | --- | --- | --- |
| TP, TP7, TP9, TP10 | `+++` | `+++` | Strong comparator group for the cold condition |
| TP8, TP13, TP15 | `−` | `+/−` | Cold negatives, with warm results retained as ambiguous |
| TP11 | `+` | `+` | Weak uptake, retained as an intermediate observation |
| TP12, TP14 | `++` | `++` | Intermediate uptake |

The text describes the uptake of TP8, TP13 and TP15 as lost or abolished.
The more specific temperature columns qualify that wording. Preserve the
`+/−` observations at 37 °C and avoid treating them as zeros or definite
negatives. TP13 also has avian uptake observations using a different labelled
specimen in Sanders. Together these reports show why organism, cell type,
temperature and specimen identity belong with each measurement.
[Soomets et al., §3.2 and Table 1](https://doi.org/10.1016/S0005-2736(00)00216-9) ·
[Sanders assay review](cpp_sanders_assay_panel_2026_11_26.md#proposed-panel-and-common-assay).

### Overlap with the received predictor sources

The ten Table 1 sequence views were checked against the same pinned corpus
set used for Sanders. This included 20 source collections reconstructed from
23 previously received text files. Dots identifying alignment gaps were
omitted in the standalone comparison views. All reported lengths and the
biotinylated lysine locators were checked. The study's sequence strings and
labels remain available in the private audit. The near-match screen uses
one or two whole-string edits. It leaves longer motifs, family-level
homology and actual fitted-artifact exposure unresolved.

| Inspected source | Exact matches out of ten | Result for the three cold negatives |
| --- | ---: | --- |
| LightCPPgen published training FASTA | 1 | TP11 is the training match. TP13 is positive in the shared independent FASTA. TP15 has a nearby sequence in the LightCPPgen or shared independent files. |
| PerseuCPP published training matrix | 9 | TP8, TP13 and TP15 all carry label `1`. All four high comparators also carry label `1`. |
| May CPP2Vec KELM reference training file | 4 | TP8, TP13 and TP15 all carry label `0`. The fourth match is the parent TP. |
| CPP2Vec v2 GenSet | 9 | All three carry label `1`. |
| CellPPD Sanders Table 8 release | 3 in the negative file | All three are present in the negative compilation. |

The underlying input to these classifiers is a sequence view. One fixed
score per view cannot encode both the 0 °C and 37 °C assay contexts. The
published data overlap also makes a comparison retrospective for the affected
methods. Any future use should explicitly ask about label discordance or
assay dependence, with per-method source labels and readouts alongside the
scores. Leave the seven-row series out of an independent discrimination
estimate. [Earlier corpus identity checks](cpp_sanders_assay_panel_2026_11_26.md#source-overlap-and-conflicting-labels).

## Sources for a 37 °C follow-up

| Source | Relevant evidence | Proposed role and missing evidence |
| --- | --- | --- |
| **Kohl et al. 2025** | At 37 °C, TX2 and TX3 showed uptake in HUVECs and the text reports no fluorescence uptake for either in Neuro-2a and BJ fibroblasts. Supplementary Figure S2A–D shows both negatives alongside a clear penetratin signal in each of those two cell lines. The principal assay uses N-terminal TAMRA, an acidic wash and cell imaging. | Best next context-specific lead. Use each cell line as its own stratum and count TX2/TX3 as two identities across both strata. Exact synthesized sequences and terminal chemistry remain needed for an exposure audit and a scoring input declaration. [Primary article, §§2.3–2.5, 4.13 and Figure 4](https://oulurepo.oulu.fi/bitstream/handle/10024/53260/nbnfioulu-202412167290.pdf?sequence=1) · [Publisher supplement](https://ars.els-cdn.com/content/image/1-s2.0-S0753332224016263-mmc1.docx). |
| **Ramaker et al. 2018** | 474 literature-derived CPP sequences were measured as FAM conjugates in a standardized HeLa assay. A subset produced signals comparable to free FAM. The article identifies the top 20 and links the TS1 sequence list to Figure 3 order. | Larger same-assay source for the endpoint of FAM delivery. Baseline-like fluorescence supports a comparison against the dye control, with limits on sensitivity, cargo effects and the CPPsite-derived sampling frame. A verified row-level table with linked readouts and control treatment is still needed. [Primary article, Figures 1 and 3 and Supplementary Table TS1](https://doi.org/10.1080/10717544.2018.1458921). |
| **Elmquist et al. 2006** | The authors report different uptake levels for pVEC analogues in live Bowes cells, with internalization across the tested analogues. | Useful for studying weaker versus stronger uptake within one family. The measured low readings belong to that graded endpoint. [Primary article](https://doi.org/10.1016/j.bbamem.2006.05.013). |

The Kohl paper and Supplementary Figure S2 agree on cell-type dependence.
The authors report a strong TX2 signal and weak TX3 signal in wild-type
HUVECs. At the same nominal dose and temperature, the two other cell lines
show near-background signals for TX2 and TX3. Figure S2D quantifies the
untreated and non-CPP–TAMRA controls alongside TX2 and TX3. Penetratin is a
visual positive control in the same image panels. WM9 is named in the main
article's mutant HUVEC assay. Keep the `non-CPP–TAMRA` label as published in
Figure S2 and preserve free dye as a separate control. Neither low trace
is a quantitative zero. The numeric detection limit, individual row
values and exact synthesized identities remain open. Figure 3B represents
the TX1 cluster. The paper explicitly distinguishes the synthesized TX2
representative from its cluster consensus. Supplementary Tables S1–S2 give
reagent names and the authors' similarity-search dispositions. They do not
resolve the tested sequence strings. [Primary article and late uptake
methods](https://doi.org/10.1016/j.biopha.2024.117740) ·
[Supplementary Figure S2 and Tables S1–S2](https://ars.els-cdn.com/content/image/1-s2.0-S0753332224016263-mmc1.docx).

The Kohl article is available through the University of Oulu, with a
CC BY-NC 4.0 notice. The publisher Word supplement passed format and figure
confirmation after the candidate PDF endpoint returned HTTP 404. Ramaker's
CC BY 4.0 article is accessible. The bounded Europe PMC supplement attempt
timed out and the publisher PDF endpoint returned HTTP 403, both with zero
received bytes. Exact overlap counts remain open for the 37 °C leads.
The Soomets article is available in Elsevier's open archive under its user
licence. These are source access and terms observations. Derived tables and
receipts are in private custody. [Kohl full text](https://oulurepo.oulu.fi/handle/10024/53260) ·
[Ramaker article and supplement listing](https://doi.org/10.1080/10717544.2018.1458921) ·
[Soomets article](https://www.sciencedirect.com/science/article/pii/S0005273600002169).

## Recommended continuation

Retain the ten Soomets specimens and their temperature-specific observations
as a matched historical control. Use Kohl first as a documented example of
cell-specific outcomes at 37 °C. A
scoring case needs exact specimen identities from a traceable source or a
comparable study with accessible data, several peptides per condition and
a documented negative or detection decision. Include the wash, readout,
controls, viability and raw outcomes in the exposure and suitability review.
Ramaker is a separate option if the question changes to relative delivery of
a model dye.
The remaining gaps are part of the research question. The current review
used zero model calls and establishes no new case or admission.
[CPP2Vec experimental-use proposal](cpp2vec_scientific_use_review_2026_11_26.md).
