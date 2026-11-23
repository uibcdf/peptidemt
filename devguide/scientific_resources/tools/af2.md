# AlphaFold2 / Multimer

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `af2`
- Labels: `role:prediction`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Predict structures and complexes from fixed sequences with declared
MSAs/templates. Gradient-based sequence design in tools such as BindCraft is a
separate use of these models.

## Access, terms and evidence

AF2 code Apache-2.0, parameters CC-BY-4.0; ColabFold code MIT. Exact model
version, MSA/template rights, exclusions and acquisition need receiving. Local
MSA databases can exceed modest-node RAM/storage; service submission is a
separate choice.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional fixed-sequence structure/complex predictor. ColabFold route has its
own workflow record; confidence, data exposure, model/MSA/template versions and
chemistry remain separate.

## Sources

- [Official AlphaFold source](https://github.com/google-deepmind/alphafold/tree/c77e5d2a8961d1a353632c462914ff0a32a950f6)
- [ColabFold](https://github.com/sokrypton/ColabFold/tree/eb061aa6706959fdffe15e86d27ca08083d6ed8d)
- [Peptide-specific training/MSA benchmark](https://doi.org/10.1002/pro.70331)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [Protein Data Bank structural archive](../datasets/pdb.md)
- [UniProt / SwissProt sequence background](../datasets/uniprot.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #42](https://github.com/uibcdf/peptidemt/discussions/42).
