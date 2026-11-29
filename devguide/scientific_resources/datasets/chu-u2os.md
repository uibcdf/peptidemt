# Chu et al. U2OS peptide fluorescence screen

[Section index](README.md) · [Catalogue](../README.md).

- ID: `chu-u2os`
- Labels: `family:cpp`
- Source snapshot: 2026-11-27 review of Chu et al., MedChemComm 6, 111–119
  (2015, first published in 2014), Figure 2 and Supplementary Table S1,
  pages 12–13 of the supplement for peptide type 1

## Assay and availability

The study reports a common screen of over 200 FITC-labelled specimens
across linear, stapled and stitched peptide classes. The screen uses U2OS
cells, 1 µM nominal peptide concentration, 12 hours at 37 °C, and
epifluorescence imaging after washing and fixation. Table S1 reports two
fluorescence readings and a mean per row in the study's intensity scale.
The supplement describes the image segmentation and fluorescence
readout. Figure 2 uses vehicle-only wells for background and a stapled
positive reference. Numeric background by well, a peptide-level
detection rule and independent biological replicate identities remain
unverified. Relative fluorescence on the labelled specimens is the
available endpoint. It leaves molecular integrity, surface association
and free cytosolic concentration unresolved. [Article](https://doi.org/10.1039/C4MD00131A) ·
[Accepted manuscript, Figure 2 and Results](https://pubs.rsc.org/en/content/getauthorversionpdf/C4MD00131A) ·
[Publisher supplement](https://www.rsc.org/suppdata/md/c4/c4md00131a/c4md00131a1.pdf).

The local transcription covers all 23 type-1 rows. Each published mean
agrees with the two printed intensities within 0.0005 intensity units.
Twenty-two rows have canonical cores. J37 includes explicitly noncanonical
building blocks despite its type-1 assignment. A38 and A50 share a listed
core and linker and retain separate reported readings. J11 and J23 share
a core and have different linkers. Within the FITC–β-alanine linker
stratum there are 21 rows and 20 distinct canonical cores. The complete
conjugate remains distinct from the sequence view. Stapled and stitched
specimens fall outside this sequence-only comparison.

Table S1 and the accepted manuscript were accessible through the publisher
indexed copies. Direct file receiving returned HTTP 403 or 404 across the
routes tried. The row transcription and its checks are in ignored local
custody. The original PDF bytes were unavailable for hashing and no
explicit reuse grant was verified. Cite the publisher sources when using
the catalogue summary.

## Source overlap

The comparison reused the 20 pinned source collections from the
[Milech audit](milech-see.md#source-overlap-and-disposition). It checked
literal equality, global Levenshtein distance of at most two, and the
extended screen of at least 0.70 normalized global edit similarity or a
shared exact seven-residue stretch. Columns assign each of the 20 canonical
cores in the same-linker stratum to its strongest hit in the given group.

| Reference group | Exact | Within two edits, exact excluded | Extended screen only | No hit |
| --- | ---: | ---: | ---: | ---: |
| LightCPPgen training and independent references | 0 | 3 | 3 | 14 |
| PerseuCPP training and validation references | 2 | 3 | 1 | 14 |
| May 2025 CPP2Vec references | 0 | 5 | 1 | 14 |
| All inspected collections, including context | 3 | 2 | 1 | 14 |

The fourteen cores without hits include one 37-residue view and two
42-residue views beyond the 36-residue ceiling of the accepted May CPP2Vec
route. Eleven views remain within the shared technical length range. The
higher-signal rows R17, R20 and R22 and two lower-signal comparators among them
of similar lengths and negative reported formal charge support a
finite [proposal for review](../../cpp_matched_uptake_review_2026_11_27.md).
Sequence screening cannot resolve actual fitted-artifact exposure. A
published vehicle background and a low peptide signal are separate
evidence. This review assigns no CPP class labels to the rows.

The investigator subsequently approved the five-view case. The [pilot
results](../../cpp_chu_u2os_pilot_2026_11_28.md) retain the descriptive
within-assay comparisons and the exact replay of the saved predictions.
