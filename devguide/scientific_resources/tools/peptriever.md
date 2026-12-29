# Peptriever

[Section index](README.md) · [Catalogue](../README.md) ·
[Peptide model review](../literature/peptide_model_review_2026_12_28.md).

- ID: `peptriever`
- Labels: `role:search`
- Literature review: 2026-12-28
- Source: [Gurvich et al. (2024), Bioinformatics](https://doi.org/10.1093/bioinformatics/btae303)

## Scope

Given a peptide, which proteins in a collection might interact with it?
The authors describe a bi-encoder and report a ranked list of possible
partners. The list depends on the collection searched. A model suggestion
alone cannot establish a biological target, affinity or selectivity.
[CAMP](camp.md) addresses a supplied pair.

## Evidence and limitations

The paper names [PepBDB](../datasets/pepbdb.md), [Propedia](../datasets/propedia.md)
and YAPP-Cd as sources of pairs for supervised learning. The identity of the
training records, the collection searched and any independent observations
are separate questions. A shared source name alone cannot establish the
amount of overlap. Applicability to a chemically modified query is unresolved.

## Access, terms and evidence

The open-access article describes an online service. This review used the
paper only. Service availability, source and parameter revisions, versions
of the protein collections, reuse terms and local execution remain unverified.
No peptide was submitted.

[PeptideMT #23](https://git.uibcdf.org/MolI/peptidemt/issues/23) tracks the
scientific question. [ModelMT #12](https://git.uibcdf.org/MolI/modelmt/issues/12)
tracks catalogue coverage. See the [example of reverse lookup](../literature/peptide_model_review_2026_12_28.md#given-a-peptide-which-proteins-might-bind-it).
