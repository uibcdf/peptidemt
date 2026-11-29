# Ramaker et al. HeLa FAM-conjugate uptake data

[Section index](README.md) · [Catalogue](../README.md) ·
[Earlier 37 °C source review](../../cpp_second_panel_review_2026_11_26.md#sources-for-a-37-c-follow-up).

- ID: `ramaker`
- Labels: `family:cpp`
- Source snapshot: 2026-11-26 review of the final 2018 article and Table TS1,
  PubMed Central version `PMC6058608.1`

## Measured endpoint and access

Ramaker et al. drew 474 linear peptide cores, 4–24 residues long, from an
early CPPsite release and assayed them as FAM conjugates in HeLa cells.
The conjugates carried N-terminal FAM and were synthesized on amide
resin. The shared condition was nominally 10 µM at 37 °C for 90 minutes.
The endpoint is fluorescence of the washed cell layer (RFU). The medium-only
control and FAM alone are distinct references. High or low RFU pertains to
this assay and these conjugates. The bulk readout leaves surface-associated
signal, molecular integrity and cytosolic delivery unresolved. The starting
collection was enriched for literature CPPs. [Primary article and methods](https://doi.org/10.1080/10717544.2018.1458921).

The NLM archive supplied the publisher supplement, article XML, official
Figure 3 and release metadata. Table TS1 on pages 1–10 contains a sequence,
two independent experimental RFU readings, mean RFU, calculated charge and
hydropathy for each numbered entry. The local audit recovered 474 distinct
canonical cores and all 948 readings, including five negative RFU values.
All 474 reported means agree with the two readings to within 0.005 RFU.
The 20 main Table 1 entries also agree on sequence, length, mean RFU, charge
and hydropathy. Figure 3 confirms the order used in TS1. Row-level values and
source checksums are in ignored custody. The archived article declares
CC BY 4.0. [PMC article](https://pmc.ncbi.nlm.nih.gov/articles/PMC6058608/) ·
[Official TS1 supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC6058608.1/IDRD_A_1458921_SM6422.pdf).

## Source overlap and matched comparison

The review reuses the 20 pinned text collections inspected for the prior
assay review. It checks whole-string identity and Levenshtein distance up
to two. Exact and nearby counts refer to distinct TS1 strings. Near-only
counts omit exact matches in the same source group. These associations
identify documented source overlap. Fitted-artifact exposure and
sequence-family separation remain unresolved.
[Earlier source-overlap method](../../cpp_second_panel_identity_followup_2026_11_26.md#documented-sequence-exposure).

| Inspected source | Exact out of 474 | Near only | Exact in the high-RFU stratum |
| --- | ---: | ---: | ---: |
| LightCPPgen training and shared independent FASTAs | 250 | 88 | 47 |
| PerseuCPP training and inspected validation files | 345 | 71 | 80 |
| May CPP2Vec reference training and two test files | 182 | 152 | 39 |
| CPP2Vec v2 GenSet | 404 | 24 | 112 |
| Historical CellPPD files | 59 | 74 | 29 |
| CPPsite3 context export | 466 | 4 | 112 |

Training or reference-training files alone have 204 exact matches for
LightCPPgen, 301 for PerseuCPP and 180 for the May CPP2Vec KELM reference
file. May CPP2Vec and v2 GenSet remain separately identified. GenSet
contains positive labels for all 112 high-RFU cores and for the 82 exact
matches among the 118 cores at or below the free-FAM mean at both readings.
Those GenSet labels are corpus annotations. The RFU values are separate
observations on the FAM conjugates. [CPP2Vec data collections](cpp2vec-data.md) ·
[PerseuCPP data collections](perseu-data.md) · [CPPsite versions](cppsite.md).

For a documentary sensitivity check, the low stratum requires both
readings to be at or below the published free-FAM mean of 14.3 RFU. The
study reports an 8.1 RFU standard error from two measurements of that
reference. The high stratum requires both readings above 100 RFU, a
descriptive separation chosen for this review. These thresholds define
strata for the review. They supply neither a statistical detection limit
nor functional class labels. The full table has 118 low rows, 112 high
rows and 244 other rows.

| Screen on canonical cores of at least six residues | Low | High | Other | Maximum same-length, same-charge pairs |
| --- | ---: | ---: | ---: | ---: |
| Shared sequence length filter only | 99 | 112 | 239 | 14 |
| Exclude exact matches in the three method reference groups | 12 | 20 | 27 | 1 |
| Exclude exact and near matches in the three method reference groups | 8 | 0 | 5 | 0 |
| Extend the preceding screen to all received collections | 1 | 0 | 1 | 0 |

The three groups in this feasibility check are the inspected
LightCPPgen, PerseuCPP and May CPP2Vec training and test references
listed above. The last row also screens v2 GenSet, historical CellPPD
and CPPsite3. Pair counts are upper bounds before grouping related
sequences or checking any additional artifact provenance. The
single exact-only pair still fails the near-match screen.

## Disposition

Table TS1 is received for source-backed assay context and retrospective
comparisons. Its quantitative endpoint could support a comparison of
score ordering against low and high FAM signal at the same condition.
Its extensive overlap leaves no high comparator after the conservative
source screen. An independent CPP-classification validation case remains
open. A new same-assay source should offer identified positive and negative
specimens with measured controls, residue-level provenance and enough
distinct families for a source-aware evaluation. This audit used zero
model calls. [CPP2Vec experimental-use review](../../cpp2vec_scientific_use_review_2026_11_26.md) ·
[Completed Sanders pilot](../../cpp_sanders_pilot_2026_11_26.md).
