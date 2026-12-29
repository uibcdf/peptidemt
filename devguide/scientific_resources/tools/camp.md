# CAMP

[Section index](README.md) · [Catalogue](../README.md) ·
[Peptide model review](../literature/peptide_model_review_2026_12_28.md).

- ID: `camp`
- Labels: `role:prediction`
- Literature review: 2026-12-28
- Source: [Lei et al. (2021), Nature Communications](https://doi.org/10.1038/s41467-021-25772-4)

## Scope

CAMP takes a specified peptide and protein. The authors report a prediction
for the pair and separate predictions for residues along the peptide.
Those residue labels refer to the peptide. They cannot identify a region
on the protein without additional evidence.

## Evidence and limitations

The authors describe structural complexes from the [PDB](../datasets/pdb.md),
residue annotations from [PepBDB](../datasets/pepbdb.md), peptide drug
associations from DrugBank and sequence records from [UniProt](../datasets/uniprot.md).
The paper lists identifiers for the study in its supplementary data.
The exact partitions and overlap with other methods remain unverified here.

A predicted interaction is a hypothesis about a particular pair. It supplies
neither a measured affinity nor a list of possible partners for an unpaired
peptide. [Peptriever](peptriever.md) studies that separate question.

## Access, terms and evidence

This record covers the published article. The software revision, parameters,
reuse rights for each data source, runtime, support for modified materials
and numerical results have no local verification in this review.
