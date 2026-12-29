# What do the fifteen peptide and protein methods report?

[Reading index](README.md) · [Tool catalogue](../tools/README.md) ·
[ModelMT request](https://git.uibcdf.org/MolI/modelmt/issues/12) ·
[Reverse target search](https://git.uibcdf.org/MolI/peptidemt/issues/23)

**Review of 28 December 2026.** The investigators requested individual
review of these fifteen methods and asked ModelMT to manage their common
model records. Thirteen already had PeptideMT cards. This review adds CAMP
and Peptriever. The list includes complete workflows, models and individual
operations. Counting the entries gives no estimate of independent evidence.

## What is known and what still needs review?

Each row links the resource record, primary publication and ModelMT's
decision on catalogue coverage. The questions for PeptideMT remain open
even if the software becomes available. The order is alphabetical.

| Method and source | What the publication describes | What needs checking in an individual study? | ModelMT decision |
| --- | --- | --- | --- |
| [AlphaFold 3](../tools/af3.md) · [Abramson et al., 2024](https://doi.org/10.1038/s41586-024-07487-w) | Predicted coordinates and confidence for supplied molecular partners. | Which partners and residues does the reported confidence cover? | [Awaiting evidence](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#alphafold-3) |
| [BindCraft](../tools/bindcraft.md) · [Pacesa et al., 2025](https://doi.org/10.1038/s41586-025-09429-6) and [Filius et al., 2025](https://doi.org/10.1021/acschembio.5c00774) | A protein design workflow and a separate experimental study of short peptides. | Which results describe the tested short peptides, and which concern larger folded proteins? | [Workflow](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#bindcraft) |
| [Boltz-2](../tools/boltz.md) · [Passaro et al., 2025, preprint](https://doi.org/10.1101/2025.06.14.659707) | Structure prediction and an affinity study for small molecules. | What molecule class and endpoint does each field describe? Peptide affinity requires its own evidence. | [Profiles](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#boltz-2) |
| [BoltzGen](../tools/boltzgen.md) · [Stark et al., 2025, preprint](https://doi.org/10.1101/2025.11.20.689494) | An all-atom generative model covering multiple classes of binders. | Which results concern peptides, and which refer to other binder classes? | [Awaiting evidence](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#boltzgen) |
| [CAMP](../tools/camp.md) · [Lei et al., 2021](https://doi.org/10.1038/s41467-021-25772-4) | Interaction prediction for a supplied pair and labels on the peptide. | Which observations support a pair-level claim and which locate residues on the peptide? | [Awaiting evidence](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#camp) |
| [DiffPepBuilder](../tools/diffpepbuilder.md) · [Wang et al., 2024](https://doi.org/10.1021/acs.jcim.4c00975) | Joint sequence and structure proposals. The paper describes a synthetic data collection derived from protein interfaces. | Which examples originate in synthetic data and which describe observed peptide complexes? | [Awaiting evidence](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#diffpepbuilder) |
| [EvoBind2](../tools/evobind2.md) · [Li et al., 2025](https://doi.org/10.1038/s42004-025-01601-3) | An evolutionary design study covering linear and cyclic peptides. | Which molecular form was measured, and how broadly were the experimental observations replicated across proteins? | [Workflow](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#evobind2) |
| [PepFlow](../tools/pepflow.md) · [Li et al., ICML 2024](https://proceedings.mlr.press/v235/li24o.html) | Multimodal flow matching for full-atom peptide design. | Which identity and geometry were supplied in each reported task, and which were predicted? | [Awaiting evidence](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#pepflow) |
| [PepGLAD](../tools/pepglad.md) · [Kong et al., NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/88ad9774ffcb7a272457e9396f793a07-Abstract-Conference.html) | Joint sequence and structure design and a distinct fixed-sequence conformation task. | Does a reported result refer to a new identity or another conformation of an existing one? | [Awaiting evidence](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#pepglad) |
| [PepMLM](../tools/pepmlm.md) · [Chen et al., online 2025](https://doi.org/10.1038/s41587-025-02761-2) | Masked language modelling of peptide sequences in protein sequence context. | Which observations refer to the isolated peptide, and which require a larger construct? | [Awaiting evidence](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#pepmlm) |
| [PepPrCLIP](../tools/pepprclip.md) · [Bhat et al., 2025](https://doi.org/10.1126/sciadv.adr8638) | A workflow reporting peptide proposals, contrastive compatibility and experiments on selected examples. | Which results are model estimates, and which are measurements on an identified specimen? | [Workflow](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#pepprclip) |
| [Peptriever](../tools/peptriever.md) · [Gurvich et al., 2024](https://doi.org/10.1093/bioinformatics/btae303) | Retrieval of possible protein partners for a supplied peptide. | Which proteins could have appeared in the search, and which pairs have independent observations? | [Awaiting evidence](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#peptriever) |
| [ProteinMPNN](../tools/proteinmpnn.md) · [Dauparas et al., 2022](https://doi.org/10.1126/science.add2187) | Inverse folding relates a supplied backbone to possible sequences. | Does the study measure sequence recovery, structural agreement or binding? | [Awaiting evidence](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#proteinmpnn) |
| [RFdiffusion](../tools/rfdiffusion.md) · [Watson et al., 2023](https://doi.org/10.1038/s41586-023-06415-8) | Generative modelling of protein structures. | Which claims concern backbone geometry, and which have experimental evidence for a particular molecule? | [Awaiting evidence](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#rfdiffusion) |
| [RFpeptides](../tools/rfpeptides.md) · [Rettie et al., 2025](https://doi.org/10.1038/s41589-025-01929-w) | Design and experimental study of peptide macrocycles. | What ring chemistry and molecular identity did the structural and binding observations cover? | [Workflow](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md#rfpeptides) |

## Given a peptide, which proteins might bind it?

[PeptideMT #23](https://git.uibcdf.org/MolI/peptidemt/issues/23) asks about
a known peptide and unknown protein partners. The [evidence database proposal](../../peptide_evidence_database_proposal_2026_11_24.md)
covers source records, annotations and experiments. A retrieval model adds
a different kind of statement. It can suggest an association for which no
experiment appears in the record.

For example, consider a fictitious peptide P and a collection containing
proteins A and B. The source of the measurement for B is independent of
the retrieval record. C belongs to a different collection.

| Protein | Available record | What a reader can conclude |
| --- | --- | --- |
| A | The model lists A. There is no assay record. | A is a suggested partner. Binding is unknown. |
| B | A study reports no binding detected under its stated conditions. | That experiment was negative under those conditions. |
| C | The collection omits C. | The search provides no information about C. |

A result may also be absent for a protein in the collection. Absence from
a returned list alone leaves binding unresolved. An annotation referring
to the same experiment is a second source for that observation. It does
not supply replication. For a real record, the peptide material, protein
accession and isoform, collection edition and assay context determine which
claims can be compared.

## What has ModelMT received?

**Initial request, 28 December 2026.** [ModelMT #12](https://git.uibcdf.org/MolI/modelmt/issues/12)
requested an inventory entry or a reasoned disposition for every row. At
[revision 5fdd053](https://git.uibcdf.org/MolI/modelmt/src/commit/5fdd05350e180c2fbe4443633889e244deba1e76/devguide/model_catalogue.md)
the five experimental profiles cover three saved-result cases and two
Boltz distributions. A saved AlphaFold DB entry leaves the producing model
unresolved. The Boltz-2 profiles establish no BoltzGen capability.
The [request checker](https://git.uibcdf.org/MolI/modelmt/src/commit/5fdd05350e180c2fbe4443633889e244deba1e76/devguide/requests.md)
reported no execution adapter. The inventory request was pending at that revision.

**Provider review, 28 December 2026.** [ModelMT revision e66304a](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md)
records a decision for all fifteen methods. Each row above links to its
corresponding entry. Boltz-2 retains three experimental profiles covering
one saved single-chain archive format and two software distributions.
Ten methods await evidence for a specific operation. ModelMT keeps four
workflow names for provenance outside its current profile catalogue.
The [request documentation at 6812ac9](https://git.uibcdf.org/MolI/modelmt/src/commit/6812ac92bf38fd64eea6ee506b05e7205115844f/devguide/requests.md)
still reports `ready=False` for all profiles. None of the fifteen methods
has an execution adapter in this revision.

This review concerns the literature and existing documentation. It
includes no model run, source modification or new scientific acceptance.
The [investigator's questions](../../design_pilot_plan_2026_12_26.md#questions-about-the-evidence)
about functional evidence remain open.
