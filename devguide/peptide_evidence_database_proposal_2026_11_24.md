# Peptide evidence database

**Scope agreed on 2026-11-24. Query contract proposed for review.** The
investigator agreed to design the first release around source records,
traceable annotations and experimental observations. Access to saved
PeptideMT predictions belongs to a later phase. The worked responses below
describe expected behavior for discussion. They use already reviewed evidence
and commission no implementation, dataset import or model execution.
[Earlier assessment](cpp_catalogue_data_portfolio_proposal_2026_11_15.md#2-searchable-peptide-evidence-resource)
· [Scientific catalogue](scientific_resources/README.md)
· [Design methodology](design_methodology.md).

## What a sequence lookup should answer

Given an exact residue sequence, show where it appears, what material each
source describes, and what was reported about that material. Report the source
versions covered by the lookup so that a result can be reproduced and an
empty result can be interpreted. Use the same scientific distinctions across
peptide families. AMP and CPP are the first cases for discussion.

| Part of the answer | Proposed behavior |
| --- | --- |
| Sequence match | Start with an exact, explicitly supplied canonical residue sequence. Preserve the original source notation. A documented core match can lead to a modified specimen and should display the basis of the match. |
| Material studied | Retain reported termini, modifications, stereochemistry, conjugates and other chemistry. Identify unknown or ambiguous details. Group results for navigation by sequence while preserving distinct specimens and unresolved identity. |
| Source membership | Retain the source, release or snapshot, accession or table and row locator, and a link to the record where available. Keep the primary reference and any derivative catalogue memberships independently traceable. |
| Experimental evidence | Retain the reported endpoint, value, unit, comparator and conditions. Keep repeated measurements and disagreements visible. A missing unit remains unknown. A censored value such as `>512 µg/mL` remains a lower bound. |
| Functional annotation | Retain the source's label, its context and its evidence when declared. A specimen can have several functional annotations. Map cross-family filters through the existing extensible function concepts and preserve the native labels. |

An annotation and an experimental observation may refer to the same material
and appear together with their respective provenance. A measured negative is
specific to the assay and its criteria. Absence of a source record or an
annotation conveys unknown evidence for that scope. Report a source that is
unavailable for the lookup separately from a searched source with zero hits.
[Functional concepts and family extensibility](functional_families.md).

Show one observation with several source memberships when a shared experiment
is demonstrated by its reported specimen, primary reference and assay
locator. When the relation is uncertain, preserve the records and their
possible shared origin. Agreement of two sequence strings is sufficient for a
sequence match. Experimental identity and independence require more evidence.

## CPP worked response

**Query** `RQIKIWFQNRRMKWKK` (penetratin). The retained CPP C1 review links this
core to the Antennapedia43–58 specimen in Wender et al., Table 1. That specimen
has N-terminal fluorescein–Ahx and a C-terminal amide. Show it as a source-linked
core match with the reported chemistry. In the observation, identify Jurkat
uptake measured by flow cytometry and retain apparent `Km = 427 µM` and
reported `Vmax = 0.41` with an unspecified unit. Record the difference between
the temperatures stated in the Methods and Results. The observation belongs
to the labelled specimen and the stated experimental context. The standalone
sequence and its saved model evaluations are already tracked under C1.
[Primary study](https://doi.org/10.1073/pnas.97.24.13003)
· [Reviewed Table 1 extraction](cpp_first_scientific_case_proposal_2026_11_15.md#experimental-anchor-and-source-limits)
· [C1 entities and evidence](cpp_C1_2026_11_15.md#frozen-queries-and-experimental-entities).

For a future source selection review, CPPsite3 offers records with chemistry,
cell and cargo fields. A matching sequence would establish a membership in
the indexed release. A particular row's connection to the Table 1 observation
would need source-level correspondence. [CPPsite3 catalogue record](scientific_resources/datasets/cppsite.md).

## AMP worked response

**Query** the exact residue string shared by the two retained Hydraganan-2
rows from the original HydrAMP study. The D46 review retains the reported
C-terminal amide and any unresolved chemistry. Display both reported
*E. coli* ATCC 25922 MIC observations, **16 µg/mL** from Table 1 and
**128 µg/mL** from Table 2, with their original table and row locators. The
shared sequence groups the hits for navigation. Each measurement keeps its
own occurrence, and information about whether the specimen and conditions
agree in all respects stays explicit. A lookup returns the reported values
and their contexts. The D47 classification rule belongs to its finite
comparison and has a separate interpretation record.
[Primary study](https://doi.org/10.1038/s41467-023-36994-z)
· [Reviewed table correspondence](hydramp_historical_view_proposal.md#evidence-and-exact-review-inventory)
· [D46 data receiving](hydramp_historical_data.md)
· [D47 endpoint](hydramp_historical_evaluation.md#authority-and-scientific-meaning).

## Proposed pilot sources and retention

Use five source records to exercise the lookup. This selection was checked
against the retained evidence on 2026-11-24. The archive identities and
comparison hashes are recorded in the private source receipt. The counts
below describe this pilot selection and the examined snapshots.

| Source and version | Proposed records | Material for the local lookup |
| --- | --- | --- |
| Wender et al. (2000), DOI `10.1073/pnas.97.24.13003`, PMID `11087855` | One Antennapedia43–58 record in Table 1, with the two uptake-kinetic values | A bibliographic link, table and row locator, and minimal curated specimen, assay and reported-value fields from the reviewed extraction. Retain the temperature discrepancy and unknown `Vmax` unit. The indexed source capture is in private custody. Full-text receiving and redistribution terms for this article are unverified. |
| CPPsite3 `cppsite3_main1.csv` at `f6cccf8b316720c43fbcbeee172c3db8fc512b35`, blob `dd1343a40d113ce214842258361e0b4fe4628af7` | Two literal-sequence hits, row IDs `2126` and `7932` | Preserve each selected source row with its accession, reference, native annotations and any unresolved conflict. The repository and Zenodo archive declare MIT. The `v1` archive contains the [verified byte-identical CSV](peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#cppsite3-distribution-check). |
| HydrAMP (2023), DOI `10.1038/s41467-023-36994-z`, version `PMC10017685.1` and the hash-verified D46 review | Two Hydraganan-2 occurrences, Table 1 XML row `3` and Table 2 XML row `40` | Retain the reported residue string, C-terminal amide, source locator, ATCC 25922 MIC fields and unresolved assay or chemistry details. The retained article XML declares CC BY 4.0. Use the two curated observations with attribution. Retain the original panel, supplied PDFs and native evidence in their existing custody. |

The frozen CPPsite3 CSV gives **160 literal matches** to the penetratin query.
None of the 160 records carries Wender's PMID. Treat the Wender observation
and CPPsite3 memberships as separately sourced. Row `2126` reports
L-Penetratin and lists insulin as cargo. Row `7932` has the exact query string
but reports D chirality and the name `nonaarginine (r9)`. Retain the literal
hit and flag the sequence/name conflict. Withhold a specimen assignment and
transfer of functional labels from that row until its primary source resolves
the correspondence. The pilot lookup covers the two selected CPPsite3 rows.
[Wender bibliographic record](https://pubmed.ncbi.nlm.nih.gov/11087855/)
· [CPPsite3 review and licence metadata](cpp_dataset_resources_2026_11_15.md#cppsite3-the-strongest-first-catalogue-candidate)
· [Associated deposit, Zenodo v1](https://doi.org/10.5281/zenodo.20065423)
· [HydrAMP primary article](https://europepmc.org/articles/PMC10017685).

The materialized pilot would be opt-in and local. Keep the source version,
accession or row locator, original values, declared chemistry, documented
normalizations and reuse notice together. Record the scope that was searched
in the result. Complete source exports and private receipts remain in their
approved custody. Maintained repository documentation can carry citations,
selected facts and the coverage report. Packaging and redistribution of a
data product need their own source-specific review.

## Proposed review checks

- A sequence match to a modified specimen exposes the match basis. The
  experimental result remains attached to its reported specimen.
- One lookup returns both AMP measurements with their distinct original
  locators. A censored control retains the comparator and a missing-unit
  control retains the unknown unit.
- A shared experiment copied into a derivative source keeps both source
  memberships and one demonstrated observation. Uncertain matches remain
  traceable to both records. Use an invented duplicate control for this
  behavior alongside the two real, separately sourced CPPsite3 examples.
- A hypothetical peptide annotated for AMP and CPP shows both annotations
  with their respective evidence. An assayed negative, an empty search and
  an unavailable source give distinguishable outcomes.
- Repeating a query against the same source snapshots yields the same
  identified material, observations and provenance. A later refresh has its
  own source identity.

## Design choices still open

The [public API and snapshot lifecycle proposal](peptide_evidence_public_api_proposal_2026_11_24.md)
develops these choices using the received multi-source SQLite pilot as a
reference for the public reader.

The [proposed pilot import and lookup contract](peptide_evidence_pilot_contract_2026_11_24.md)
specifies prepared records, import validation and the expected responses for
the proposed five-record subset. The earlier assessment recommends an
optional local index with explicit refresh. A versioned local snapshot can
support reproducible queries where data terms permit. A reference-only entry
can preserve a citation and source identity when a local copy is unavailable
or out of scope. Schema, storage backend, public API and distribution are
open design choices. Similarity and chemical searches can be evaluated after
the exact-sequence lookup is agreed.

PeptideMT owns the lookup, source-specific evidence mappings and interpretation.
Molecular representation and chemical identity operations belong to MolSysMT.
Physical quantities remain under PyUnitWizard's boundary when conversions or
typed interchange are needed. A later prediction view can link existing saved
assessment records under their own identities and applicability. The current
query design relies on the original source and experimental evidence.
[MolSysSuite ownership map](../MOLSYSSUITE_GUIDE.md#component-responsibility-map)
· [Saved assessment contract](common_assessment_receiving_implementation_2026_11_12.md).
