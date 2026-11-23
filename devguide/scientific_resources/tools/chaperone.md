# Chaperone

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `chaperone`
- Labels: None assigned
- Source snapshot: 2026-11-15 catalogue review

## Scope

Container/block orchestration of protein/peptide design procedures, rather than
a standalone predictor.

## Access, terms and evidence

Source/documentary candidate only. Exact executable, code/weight/data terms,
environment, full inputs/outputs and measured resources need receiving; no
PeptideMT inference or scientific admission follows.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

A procedure can schedule its own work and invoke several providers; avoid
nested automatic resubmission and double budget accounting. Block/data/worker
boundaries and model/data identities remain independent. No new suite manager
adopted.

## Sources

- [Primary implementation/documentation](https://github.com/RosettaCommons/chaperone/tree/a86eb8355c6e362590238c381de13dcba9bef0e0)
- [Maintained PeptideMT review](../../protein_peptide_design_engines.md)

## Historical provenance

The sealed 2026-11-15 plan contains this entry without a recorded historical resource thread.
