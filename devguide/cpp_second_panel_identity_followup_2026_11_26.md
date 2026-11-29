# CPP assay identity and source-overlap follow-up

**2026-11-26. Documentary review.** Gronewold et al. report an assay with
five identified specimens in HeLa cells at 37 °C. The contrast between two
fusion peptides and three shorter peptides supports a retrospective
control. The five canonical cores all occur with a positive label in
CPP2Vec v2 GenSet. The exact synthesized identities of Kohl's TX2 and TX3
remain unresolved. [Previous panel source review](cpp_second_panel_review_2026_11_26.md).

## Kohl TX2 and TX3

The University of Oulu record and main article, publisher supplement,
Karolinska publication listing and targeted public deposit and patent
searches yielded no verified mapping from the tested TX2 and TX3 specimens
to exact residue strings. In §2.3 the tested TX2 is a cluster representative
distinct from the consensus. Figure 3B shows a sequence logo for TX1.
Tables 1–2 and Supplementary Tables S1–S2 supply clustering, properties,
reagent names and similarity-search information. The assay used
N-terminal TAMRA. The exact peptide cores and remaining terminal details
are unresolved. Retain the BJ and Neuro-2a near-background observations and
the HUVEC observations as different cell contexts for the same two
specimens. Sequence matching awaits a traceable specimen-to-sequence
record. [Oulu repository and full text](https://oulurepo.oulu.fi/handle/10024/53260) ·
[Publisher supplement](https://ars.els-cdn.com/content/image/1-s2.0-S0753332224016263-mmc1.docx) ·
[Karolinska publication listing](https://ki.se/en/people/lars-jakobsson).

## Identified 37 °C panel

Gronewold, Horn and Neundorf (2018) report five C-terminally amidated
peptides with 5(6)-carboxyfluorescein-labelled versions for uptake work.
Table 1 identifies each core. The matched comparison uses HeLa cells,
1 µM peptide and 37 °C, with confocal fluorescence after extracellular
quenching and washing. The Results report detection for the two fusions
and no detected uptake for the three shorter peptides. Figure S7 shows
both fusions at both time points. The three shorter-peptide observations
at 1 µM are reported only in prose. Raw images, detection limits and
replicate-level readings for those controls were unavailable in the
material reviewed. [Primary article, Table 1 and Cellular uptake studies](https://www.beilstein-journals.org/bjoc/articles/14/116) ·
[Publisher supplement, Figure S7](https://www.beilstein-journals.org/bjoc/content/supplementary/1860-5397-14-116-S1.pdf).

| Specimen core | Residues | HeLa, 30 min | HeLa, 120 min | Evidence |
| --- | ---: | --- | --- | --- |
| `sC18*` | 12 | Reported undetected | Reported undetected | Results |
| `N50` | 10 | Reported undetected | Reported undetected | Results |
| `NrTP` | 14 | Reported undetected | Reported undetected | Results |
| `N50-sC18*` | 22 | Intracellular fluorescence | Intracellular fluorescence | Results and Figure S7 |
| `NrTP-sC18*` | 26 | Intracellular puncta | Intracellular puncta | Results and Figure S7 |

Record each time point with its own observation and the same specimen
identity. The two fusions are exact concatenations of their corresponding
shorter targeting core and the shared `sC18*` core. All five strings meet the
declared alphabet and length filters of LightCPPgen, PerseuCPP and the
candidate CPP2Vec adapter. The tested dye-labelled amides and the canonical
sequence views have separate identities. Fluorescence detection provides
evidence of internalization under this condition. It leaves intact-molecule
uptake, cytosolic delivery and quantitative calibration unresolved. The
10 µM flow-cytometry series in Figure 4 and the MCF-7 images in Figure S7
provide observations for separate conditions. [Primary article,
Experimental and Cellular uptake studies](https://doi.org/10.3762/bjoc.14.116) ·
[CPP2Vec input boundary](cpp2vec_scientific_use_review_2026_11_26.md).

## Documented sequence exposure

The five Table 1 cores were matched against the 20 pinned text collections
used in the previous source review. Each of the 23 source files passed a
checksum comparison. The search used literal identity and whole-string
Levenshtein distances of one and two. Here, a match establishes presence in
a particular received file. The fitted artifact's full exposure, longer
shared motifs and family-level similarity remain outside this screen.
[Previous corpus review](cpp_second_panel_review_2026_11_26.md#overlap-with-the-received-predictor-sources).

| Source | Exact matching cores | Relevant nearby records or labels |
| --- | --- | --- |
| LightCPPgen training and shared independent FASTAs | 0 of 5 | One positive training record one edit from `NrTP`. |
| PerseuCPP training and inspected validation files | 1 of 5 | The training matrix has exact `NrTP` with label `1` and positive neighbours at distances one and two. |
| May 2025 CPP2Vec reference training and two test files | 0 of 5 | `NrTP` has positive neighbours at distance one in the reference training and KELM test files, and at distance two in the MLCPP test file. |
| CPP2Vec v2 GenSet | 5 of 5 | Every exact match has label `1`, including the three undetected in the HeLa condition. GenSet has a different identity from the May reference files. |
| CPPsite3 context export and historical CellPPD files | 5 of 5 in CPPsite3, 1 of 5 in CellPPD | CPPsite3 context rows supply no binary labels for this screen. CellPPD Dobchev includes exact `N50` in its positive file. |

The GenSet labels and the single HeLa condition answer different questions.
The retrospective control would test whether sequence-level scores give
the two fusions higher scores than the three shorter controls in this
condition, with the source exposures shown per method. The six pairwise
contrasts share specimens and related sequences. A report could show each
score difference or tie without pooling time points, interpreting the
magnitude as fluorescence, or using it to tune a cutoff. The main value
here is inspecting conditional outcomes and sequence-family behaviour.
An independent performance study still needs verified assay-matched
observations with stronger source separation and less sequence dependence.

The review used zero model calls. The proposed panel and CPP2Vec
experimental-use disposition remain pending investigator review. The
publisher HTML, supplementary PDF, Figure S7 image and row-level overlap
audit are held in local custody. The article declares CC BY 4.0.
[CPP2Vec experimental-use proposal](cpp2vec_scientific_use_review_2026_11_26.md) ·
[Completed Sanders pilot](cpp_sanders_pilot_2026_11_26.md).
