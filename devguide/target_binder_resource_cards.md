# Target-directed binder and peptide resource cards

Status: **twenty-one discovery records published and API-read back**, 2026-11-10.
The investigator asks to update PeptideMT Discussions with the two named lists
and reiterates publication authority. This commissions catalogue curation in
PeptideMT; no scientific model adoption, execution, author contact, source
commit/push or other-repository publication follows.

Navigation: [catalogue](tools_catalog.md) · [general binder review](binder_model_shortlist_2026_11_10.md)
· [peptide specialists](peptide_specialist_shortlist_2026_11_10.md) ·
[public navigation reply](https://github.com/uibcdf/peptidemt/discussions/9#discussioncomment-19534961).
The [metadata-only publication receipt](evidence/target_binder_discussions_2026_11_10.json)
records identities, hashes, categories, labels and native readback.

Before publication, all twenty existing Discussions were inspected. None of
these resources had its own record. Twenty-one distinct records were added in
**Models and Tools**, separating RFdiffusion2/RFdiffusion3 and RFantibody/DiffAb,
while keeping AF2/Multimer profiles in one source-family conversation. The
existing catalogue #9 receives a navigation reply. All twenty older opening
posts, titles, categories, labels and pre-existing comments remain unchanged.
No category or label vocabulary was added; only supported existing role labels
were applied. No AMP/CPP family is inferred from a generic binder or a property
scorer. The resource list is nonexclusive, not a scientific ranking or release.

Each card below mirrors its published opening text. Its detailed working review
is also linked locally, while the public thread accurately states that this
new source record awaits separate source publication. Public cards contain
primary sources and scientific summaries; host inventory, private native
receipts, raw outputs, attachments and absolute local paths were excluded.

## Navigation

| Resource | Public conversation | Reviewed roles |
| --- | --- | --- |
| RFdiffusion | [#39](https://github.com/uibcdf/peptidemt/discussions/39) | `role:generation` |
| BindCraft | [#40](https://github.com/uibcdf/peptidemt/discussions/40) | `role:generation`, `role:search` |
| ProteinMPNN | [#41](https://github.com/uibcdf/peptidemt/discussions/41) | `role:generation` |
| AlphaFold2 / Multimer | [#42](https://github.com/uibcdf/peptidemt/discussions/42) | `role:prediction` |
| BoltzGen | [#43](https://github.com/uibcdf/peptidemt/discussions/43) | `role:generation` |
| RFdiffusion2 | [#44](https://github.com/uibcdf/peptidemt/discussions/44) | `role:generation` |
| RFdiffusion3 | [#45](https://github.com/uibcdf/peptidemt/discussions/45) | `role:generation` |
| AlphaProteo | [#46](https://github.com/uibcdf/peptidemt/discussions/46) | `role:generation` |
| BoltzDesign1 | [#47](https://github.com/uibcdf/peptidemt/discussions/47) | `role:generation`, `role:search` |
| Chroma | [#48](https://github.com/uibcdf/peptidemt/discussions/48) | `role:generation` |
| RFantibody | [#49](https://github.com/uibcdf/peptidemt/discussions/49) | `role:generation` |
| DiffAb | [#50](https://github.com/uibcdf/peptidemt/discussions/50) | `role:generation`, `role:prediction` |
| PepMLM | [#51](https://github.com/uibcdf/peptidemt/discussions/51) | `role:generation` |
| PepPrCLIP | [#52](https://github.com/uibcdf/peptidemt/discussions/52) | `role:generation`, `role:search` |
| EvoBind2 | [#53](https://github.com/uibcdf/peptidemt/discussions/53) | `role:generation`, `role:search` |
| DiffPepBuilder | [#54](https://github.com/uibcdf/peptidemt/discussions/54) | `role:generation` |
| RFpeptides | [#55](https://github.com/uibcdf/peptidemt/discussions/55) | `role:generation` |
| PepGLAD | [#56](https://github.com/uibcdf/peptidemt/discussions/56) | `role:generation`, `role:prediction` |
| PepFlow (Li et al., ICML 2024) | [#57](https://github.com/uibcdf/peptidemt/discussions/57) | `role:generation` |
| BOND-PEP | [#58](https://github.com/uibcdf/peptidemt/discussions/58) | `role:generation` |
| PepTune | [#59](https://github.com/uibcdf/peptidemt/discussions/59) | `role:generation`, `role:search` |

## RFdiffusion

Discussion: [#39](https://github.com/uibcdf/peptidemt/discussions/39). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate structural backbones subject to target, motif or site constraints; sequence assignment and refolding are separate stages. Flexible-peptide and RFpeptides examples are documented, with task-specific model/profile choices.

**Official sources.** [Official source](https://github.com/RosettaCommons/RFdiffusion/tree/86507b6538f51fce57b5a72477165f03999ed7ae) · [Primary paper](https://doi.org/10.1038/s41586-023-06415-8).

**Evidence and limitations.** General protein-binder results do not establish accuracy or binding for short, flexible linear peptides. Preserve training/interface exposure and permitted site information; a known reference is not an independent prospective benchmark.

**Availability and conditions.** BSD source notice covers referenced weights. Exact checkpoint, SE(3)/DGL/CUDA environment, sampling and case-specific RAM/VRAM/time remain to receive. Source examples and hardware compatibility are not local qualification.

**Disposition and revisit condition.** Complementary structure-first generation candidate. Revisit for one explicit peptide profile with received molecular maps, sequence-assignment stage and bounded resources.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## BindCraft

Discussion: [#40](https://github.com/uibcdf/peptidemt/discussions/40). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Target-guided sequence/structure design using AlphaFold optimization, ProteinMPNN redesign and structural filtering. BindCraft2 is a separately reviewed implementation with additional modalities and different terms.

**Official sources.** [Original implementation](https://github.com/martinpacesa/BindCraft/tree/7713aa0d0d351e4117a8befeb8541f3a8ebd3368) · [Short-peptide MDM2 study](https://doi.org/10.1021/acschembio.5c00774) · [BindCraft2 comparison](https://github.com/PacesaLab/BindCraft2/tree/8c1a858fdc1bfc94c60846ff11a0d01c9aa44136).

**Evidence and limitations.** The MDM2 study provides directly relevant short-peptide experimental evidence. Labelled screening specimens, unlabelled competition specimens, assay endpoints and predicted complex models remain distinct; no experimental designed-complex pose or exact reproduction is received here.

**Availability and conditions.** Original code is MIT; AF2 parameters and PyRosetta/dependency terms are separate. The original README recommends 32 GB GPU memory for larger complexes; small-case fit is unmeasured. BC2 is source-available/hosting-restricted and its automatic workers need explicit caps.

**Disposition and revisit condition.** Priority scientific/provider review for a finite short-peptide case. Revisit after exact chemistry, target view, sampling, native filters, artifact terms and one-worker resource profile are reviewed.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## ProteinMPNN

Discussion: [#41](https://github.com/uibcdf/peptidemt/discussions/41). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Assign sequences to a supplied backbone/complex with explicit designed versus fixed chains/positions. A supporting inverse-folding component, rather than a standalone binding-site search or complex predictor.

**Official sources.** [Official source](https://github.com/dauparas/ProteinMPNN/tree/8907e6671bfbfc92303b5f79c4b5e6ce47cdef57) · [Primary paper](https://doi.org/10.1126/science.add2187).

**Evidence and limitations.** Sequence likelihood and structural compatibility do not establish experimental affinity, binding specificity or an improved peptide. Backbone provenance and information supplied by the receptor must be declared.

**Availability and conditions.** MIT repository with several weight variants; the official runner has CUDA and CPU routes. Receive the selected artifact, environment, chain/position maps and actual resource footprint; do not assume all variants are equivalent.

**Disposition and revisit condition.** Practical supporting candidate for a reviewed structure-first generator or fixed-backbone redesign question. Revisit once an admitted backbone and exact sequence-design contract exist.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## AlphaFold2 / Multimer

Discussion: [#42](https://github.com/uibcdf/peptidemt/discussions/42). Detailed review: [working record](complex_prediction_infrastructure_review_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Predict structures and complexes from fixed sequences with declared MSAs/templates. Gradient-based sequence design in tools such as BindCraft is a separate use of these models.

**Official sources.** [Official AlphaFold source](https://github.com/google-deepmind/alphafold/tree/c77e5d2a8961d1a353632c462914ff0a32a950f6) · [ColabFold](https://github.com/sokrypton/ColabFold/tree/eb061aa6706959fdffe15e86d27ca08083d6ed8d) · [Peptide-specific training/MSA benchmark](https://doi.org/10.1002/pro.70331).

**Evidence and limitations.** Peptide-specific studies support investigation while showing training-site/MSA dependence. pLDDT, PAE and ipTM are confidence outputs, not measured affinity. Exposed holo-assisted cases qualify technical transport, not generalization.

**Availability and conditions.** AF2 code Apache-2.0, parameters CC-BY-4.0; ColabFold code MIT. Exact model version, MSA/template rights, exclusions and acquisition need receiving. Local MSA databases can exceed modest-node RAM/storage; service submission is a separate choice.

**Disposition and revisit condition.** Priority conditional fixed-sequence pose candidate. Revisit after molecular representation, receptor-only information, exact model/MSA profile and a bounded numerical/resource prescription are agreed.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/complex_prediction_infrastructure_review_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## BoltzGen

Discussion: [#43](https://github.com/uibcdf/peptidemt/discussions/43). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Target/geometry-conditioned all-atom binder generation with peptide-oriented protocols and downstream inverse-folding, refolding and filtering.

**Official sources.** [Official source](https://github.com/HannesStark/boltzgen/tree/6472b44e8072187e6eaa51271ae6838245206013) · [Received preprint version](https://pmc.ncbi.nlm.nih.gov/articles/PMC12697729/) · [Current refolding integration](https://github.com/HannesStark/boltzgen/blob/6472b44e8072187e6eaa51271ae6838245206013/docs/esmfold2.md).

**Evidence and limitations.** Received preprint evidence includes linear and disulfide peptide experiments. Different binder modalities, paper versions and current pipeline revisions must remain separate; broad protein-binder successes are not universal short-peptide affinity evidence.

**Availability and conditions.** MIT code/weight statement does not settle every dependency. Current source adds SolubleMPNN and a separately received ESMFold2 CUDA/BF16 runtime. Generator-only feasibility does not qualify the whole pipeline; download sizes are not peak VRAM.

**Disposition and revisit condition.** Scientifically relevant second-stage peptide candidate. Revisit after exact peptide modality, full stage identities/terms, chemistry and measured bounded resource fit are received.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## RFdiffusion2

Discussion: [#44](https://github.com/uibcdf/peptidemt/discussions/44). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate scaffolds around atomic/catalytic motifs, including unindexed motif constraints; sequence fitting and structure checking are additional operations.

**Official sources.** [Official source](https://github.com/RosettaCommons/RFdiffusion2/tree/d365cbf4db3958814a9f8e4f6f94fa309dfebc2b) · [Official scope guidance](https://rosettacommons.github.io/RFdiffusion2/) · [Primary paper](https://doi.org/10.1038/s41592-025-02975-x).

**Evidence and limitations.** Enzyme/active-site results concern a different question from short linear peptide binding. Official documentation recommends original RFdiffusion for binder design.

**Availability and conditions.** BSD-3-Clause source. README reports a design-stage demo on RTX 2060; this is published example hardware, not local measurement or a full-pipeline guarantee. Downstream LigandMPNN/Chai-1 and exact weights/container terms have independent gates.

**Disposition and revisit condition.** Keep as a scoped research resource, with lower priority for the current peptide question. Revisit if an atomic-motif/scaffolding question is explicitly commissioned.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## RFdiffusion3

Discussion: [#45](https://github.com/uibcdf/peptidemt/discussions/45). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate biomolecular structures with richer atom/motif/target constraints. RFD3 generation and RF3 structure prediction are distinct models and operations.

**Official sources.** [Official RFD3 source](https://github.com/RosettaCommons/foundry/tree/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/models/rfd3) · [Inference options](https://github.com/RosettaCommons/foundry/blob/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/models/rfd3/docs/input.md) · [Execution compatibility](https://github.com/RosettaCommons/foundry/blob/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/models/rfd3/docs/inference_acceleration.md).

**Evidence and limitations.** Atom-level and general protein-design capability does not establish short-linear-peptide binding, arbitrary chemistry support or calibrated affinity.

**Availability and conditions.** Foundry BSD-3-Clause explicitly covers source/referenced weights; dependency/kernel and optional HBPLUS conditions remain separate. Native-Torch and low-memory paths are documented; current Torch/AtomWorks, precision, checkpoint and case footprint still need receiving.

**Disposition and revisit condition.** Conditional specialist generation candidate. Revisit when a concrete peptide input/chemistry profile and full downstream sequence/refolding contract can be assessed without assuming new GPUs are mandatory or sufficient.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## AlphaProteo

Discussion: [#46](https://github.com/uibcdf/peptidemt/discussions/46). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Design protein binders to target structures and specified regions.

**Official sources.** [Primary model report](https://arxiv.org/abs/2409.08022) · [Official announcement](https://deepmind.google/blog/alphaproteo-generates-novel-proteins-for-biology-and-health-research/) · [Public input-preparation repository](https://github.com/google-deepmind/ap_trusted_testers/tree/64e334f0ecdcf1e8dc86af4b0768ff87549ea3d1).

**Evidence and limitations.** Reported protein-binder experimental results warrant landscape review; they do not qualify short flexible peptide generation or an MDM2 affinity evaluator in PeptideMT.

**Availability and conditions.** The inspected archived public repository contains trusted-tester input preparation, not a received local generator/weight bundle. Its notebook/software licences do not grant rights to absent model assets. No service access, target submission or contact has been made.

**Disposition and revisit condition.** Access-dependent watch-list resource. Revisit when an actual permissible executable/weight route becomes available; hardware upgrades alone do not supply that missing access.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## BoltzDesign1

Discussion: [#47](https://github.com/uibcdf/peptidemt/discussions/47). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate/optimize molecular binder candidates using a Boltz-based pipeline and additional sequence/assessment stages. This is distinct from BoltzGen.

**Official sources.** [Official source](https://github.com/yehlincho/BoltzDesign1/tree/31aeedd7f187ba88dd9e92514070aee13381cb93) · [Primary preprint](https://doi.org/10.1101/2025.04.06.647261).

**Evidence and limitations.** Generation losses, distograms and predicted complexes do not establish measured affinity. No comparable independently received short-peptide MDM2 evidence is claimed here.

**Availability and conditions.** README claims MIT but the referenced root LICENSE file was not supplied by the inspected listing/path; complete terms remain to receive. The documented pipeline includes additional MPNN/AF3 and optional PyRosetta components. CUDA/CPU selection is not measured resource suitability.

**Disposition and revisit condition.** Exploratory optimization candidate. Revisit after source-fork/checkpoint identity, licence closure, independent assessment and full-pipeline bounded resources are resolved.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## Chroma

Discussion: [#48](https://github.com/uibcdf/peptidemt/discussions/48). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate protein structures/sequences under composable constraints, with additional fixed-backbone sequence and side-chain operations.

**Official sources.** [Official source](https://github.com/generatebio/chroma/tree/501f474a7e99ff3b359eb93f988665024c4e1493) · [Primary paper](https://doi.org/10.1038/s41586-023-06728-8).

**Evidence and limitations.** General protein-generation and structural validation do not establish short-peptide target binding. Any proposed conditioner must preserve its actual scientific meaning.

**Availability and conditions.** Apache-2.0 code; weights require a key and separate academic/nonprofit parameter terms. No registration/download/contact occurred. Exact model, compatible environment and peptide-case RAM/VRAM/runtime remain unknown.

**Disposition and revisit condition.** Secondary general-generation candidate. Revisit when a distinct peptide-specific question and permissible weight access justify comparison with directly relevant peptide methods.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## RFantibody

Discussion: [#49](https://github.com/uibcdf/peptidemt/discussions/49). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Design antibody/VHH CDRs in framework and antigen context, combining RFdiffusion, sequence assignment and structure checking.

**Official sources.** [Official source](https://github.com/RosettaCommons/RFantibody/tree/947fd3dde58947b4fa64b38e79b744223974d53a) · [Primary study](https://doi.org/10.1038/s41586-025-09721-5).

**Evidence and limitations.** Antibody experimental/structural evidence supports this modality. A CDR functioning within its framework is not proof the isolated sequence is a free peptide binder.

**Availability and conditions.** MIT notice explicitly covers source/referenced weights; CUDA/DGL/container, data and stage identities still need receiving. No small-case memory or runtime qualification has been performed.

**Disposition and revisit condition.** Separate antibody-modality research branch. Revisit only with an explicitly reviewed antibody question, framework/epitope contract and bounded full-pipeline prescription.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## DiffAb

Discussion: [#50](https://github.com/uibcdf/peptidemt/discussions/50). Detailed review: [working record](binder_model_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate/optimize CDR sequence and structure in antigen–antibody context, with separate fixed-sequence structure and fixed-backbone sequence modes.

**Official sources.** [Official source](https://github.com/luost26/diffab/tree/c3e2966601bf8025025ab87717b31b08fdd4834e) · [Primary preprint](https://doi.org/10.1101/2022.07.10.499510).

**Evidence and limitations.** Antibody-specific results and scaffold assumptions do not transfer to free linear peptide design or generic complex docking.

**Availability and conditions.** Archived Apache-2.0 source with public weight links; actual weight/data terms remain separate. Legacy CUDA environment and optional HDOCK, PyRosetta/Ray stages require exact isolated receiving.

**Disposition and revisit condition.** Historical/specialist antibody comparator. Revisit for a separately approved antibody-mode question with a maintained, permissible and bounded executable profile.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/binder_model_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## PepMLM

Discussion: [#51](https://github.com/uibcdf/peptidemt/discussions/51). Detailed review: [working record](peptide_specialist_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate linear peptide sequences from target sequence context through masked language modelling; separate structure/experimental assessment is still needed.

**Official sources.** [Official source](https://github.com/programmablebio/pepmlm/tree/3169c4920f8c383948e0a5d3a7c8f87e5e7d2436) · [Published paper](https://doi.org/10.1038/s41587-025-02761-2) · [Current 650M model record](https://huggingface.co/ChatterjeeLab/PepMLM-650M).

**Evidence and limitations.** Binding/functional experiments merit review, with free-peptide and fusion-mediated outcomes kept distinct. Perplexity and cofolding confidence are not calibrated Kd or general target specificity.

**Availability and conditions.** Current 650M HF metadata labels MIT, whereas an older received preprint described academic-only use; freeze actual artifact/revision and terms. Raw FP32 parameter storage is only an arithmetic lower component of memory, not peak VRAM. Context length, sampling and scoring costs remain unmeasured.

**Disposition and revisit condition.** Priority sequence-only receiving candidate, initially the 650M variant. Revisit after target view, tokenizer/length policy, exact assets and bounded generation/assessment are specified.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/peptide_specialist_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## PepPrCLIP

Discussion: [#52](https://github.com/uibcdf/peptidemt/discussions/52). Detailed review: [working record](peptide_specialist_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate peptide candidates through ESM-derived perturbations, then prioritize them against target sequence using a contrastive discriminator.

**Official sources.** [Accessible author source](https://github.com/SuhaasBhat/PepPrCLIP/tree/b64e14ec80be9d153f48303f9c4ccdf980277567) · [Primary paper](https://doi.org/10.1126/sciadv.adr8638).

**Evidence and limitations.** Primary study includes inhibitory-peptide and fusion experimental outcomes. CLIP compatibility, computational ipTM comparisons and experimental activity are separate endpoints; generator/discriminator ancestry and data exposure matter.

**Availability and conditions.** The author repository is accessible while former programmablebio paths returned 404. Exact embedding/generator/discriminator assets, licence continuity, library identity and runtime/memory still need receiving; notebook availability does not qualify a complete bundle.

**Disposition and revisit condition.** Useful sequence-generation/ranking comparator. Revisit when the full candidate-library and model identities and their native score/use conditions are received.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/peptide_specialist_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## EvoBind2

Discussion: [#53](https://github.com/uibcdf/peptidemt/discussions/53). Detailed review: [working record](peptide_specialist_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Optimize peptide sequence and structural hypotheses from target sequence information, with separate AF-Multimer checking; linear and cyclic routes are distinct.

**Official sources.** [Official source](https://github.com/patrickbryant1/EvoBind/tree/e8f77170d65dd079f29c35cc74e5d98a453f88a2) · [Primary study](https://doi.org/10.1038/s42004-025-01601-3).

**Evidence and limitations.** SPR supports finite short-peptide examples. Initial single-target/fusion-construct limitations and failed/selected outcomes constrain generalization. Agreement among related AF-derived models is not independent proof of binding or transferable affinity calibration.

**Availability and conditions.** Protocol CC-BY-NC-4.0, AF2 code Apache-2.0 and AF2 parameters CC-BY-4.0. Repeated model evaluations, MSA acquisition, exact JAX/CUDA composition and resource footprint need receiving.

**Disposition and revisit condition.** High scientific-priority short-peptide candidate. Revisit with a finite linear profile, explicit optimization/assessment call limits and independent endpoint/selection policy.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/peptide_specialist_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## DiffPepBuilder

Discussion: [#54](https://github.com/uibcdf/peptidemt/discussions/54). Detailed review: [working record](peptide_specialist_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate peptide sequence/structure proposals from receptor and binding-site information, with optional disulfide stabilization. DiffPepDock in the same repository is a different fixed-sequence operation/checkpoint.

**Official sources.** [Official source](https://github.com/YuzheWangPKU/DiffPepBuilder/tree/c19eb4f0cd2419d3bcc116184c0868243b6c4169) · [Primary preprint version](https://arxiv.org/abs/2405.00128v2) · [Generator checkpoint metadata](https://zenodo.org/records/12794439).

**Evidence and limitations.** Received paper describes computational recovery of known binders, new-target studies and MD; these are not prospective experimental validation of the new proposals. Synthetic-interface training/exposure must be audited.

**Availability and conditions.** MIT code; generator weight deposit CC-BY-4.0. Published defaults include extensive multi-GPU sampling and disulfide construction; these are neither minimum hardware requirements nor an admitted linear single-sample profile.

**Disposition and revisit condition.** Priority peptide-structural candidate for review. Revisit after receptor-only priors, linear/disulfide chemistry, exact checkpoint/environment and bounded generation/postprocessing are specified.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/peptide_specialist_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## RFpeptides

Discussion: [#55](https://github.com/uibcdf/peptidemt/discussions/55). Detailed review: [working record](peptide_specialist_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate macrocyclic peptide backbones conditioned on protein targets/sites, with explicit downstream sequence, closure/refinement and assessment stages.

**Official sources.** [Primary paper](https://doi.org/10.1038/s41589-025-01929-w) · [Archived protocol](https://doi.org/10.5281/zenodo.15264344) · [Current RFdiffusion implementation](https://github.com/RosettaCommons/RFdiffusion/tree/86507b6538f51fce57b5a72477165f03999ed7ae).

**Evidence and limitations.** Prospective binding and crystal structures are strong modality-specific evidence. They do not qualify unrelated linear peptides, arbitrary cyclizations or additional pharmacological properties.

**Availability and conditions.** Current RFdiffusion BSD notice covers referenced weights, while exact archived/current protocol, chemistry, dependency and dataset identities remain separate receiving. Published examples do not establish local model fit.

**Disposition and revisit condition.** Strong candidate for a future macrocycle branch. Revisit only with explicit cyclic molecular/chemical admission and a bounded independent evaluation; the existing linear reference is not automatically extended.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/peptide_specialist_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## PepGLAD

Discussion: [#56](https://github.com/uibcdf/peptidemt/discussions/56). Detailed review: [working record](peptide_specialist_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Two separately documented operations: receptor-site-conditioned peptide sequence/structure co-design, and conformation generation for a supplied peptide sequence.

**Official sources.** [Official source](https://github.com/THUNLP-MT/PepGLAD/tree/bad015ca50c312a89482adb5220c3d907f13df5c) · [Primary paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/88ad9774ffcb7a272457e9396f793a07-Abstract-Conference.html) · [Released checkpoints](https://github.com/THUNLP-MT/PepGLAD/releases/tag/v1.0).

**Evidence and limitations.** Peptide-specific computational benchmarks are useful; energies and benchmark success are not experimental affinity. Native-contact pocket examples must not leak evaluation-only peptide information into a new pilot.

**Availability and conditions.** MIT code; actual checkpoint/data terms and native mapping need receiving. A small release archive and single-GPU API are encouraging, not peak-memory proof. Main and newer beta environments/chemistry parsing capabilities must remain distinct.

**Disposition and revisit condition.** Priority specialist receiving candidate, including a possible DockingMT-owned fixed-sequence pose profile. Revisit after exact mode/checkpoint, chemistry, permitted pocket inputs and bounded resources are agreed.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/peptide_specialist_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## PepFlow (Li et al., ICML 2024)

Discussion: [#57](https://github.com/uibcdf/peptidemt/discussions/57). Detailed review: [working record](peptide_specialist_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Receptor-pocket-conditioned sequence/structure generation with partial tasks such as fixed-backbone sequence assignment and side-chain packing. This record refers specifically to Li et al.'s ICML 2024 model.

**Official sources.** [Official source](https://github.com/Ced3-han/PepFlowww/tree/16e0d267c2dbd96cdacbe5ac07c4dada0d61169b) · [Primary paper](https://arxiv.org/abs/2406.00735).

**Evidence and limitations.** Relevant peptide computational benchmarks; no prospective experimental binding qualification is received here. Different checkpoint datasets can change training/interface exposure and benchmark independence.

**Availability and conditions.** MIT code with linked weight/data assets; actual artifact terms, preprocessing, mappings and environment need receiving. Advertised checkpoint disk sizes are not peak VRAM. Source recommends different benchmark and broader-data models.

**Disposition and revisit condition.** Useful structural research comparator alongside PepGLAD. Revisit when the exact checkpoint, allowed receptor-site information and faithful native output/resource profile are received.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/peptide_specialist_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## BOND-PEP

Discussion: [#58](https://github.com/uibcdf/peptidemt/discussions/58). Detailed review: [working record](peptide_specialist_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Retrieve target-relevant peptide exemplars and use bipartite evidence alignment to condition sequence decoding. This evidence graph is not a molecular-topology operation.

**Official sources.** [Primary paper](https://doi.org/10.1002/advs.77125) · [Cited data deposit](https://doi.org/10.5281/zenodo.19841318).

**Evidence and limitations.** Reported improvement is reference-beating AF-Multimer ipTM, not measured affinity or an observed binding hit rate. Audit both training and retrieval-library exposure rather than relying solely on a held-out target split.

**Availability and conditions.** Inspected deposit metadata lists embedding-array shards plus README/manifest, with MIT metadata. An identified complete inference program and generator checkpoint were not received from those materials. No arrays/model assets were downloaded or loaded.

**Disposition and revisit condition.** Promising research/watch-list candidate. Revisit when a permissible reproducible inference/checkpoint bundle and independent endpoint/exposure assessment are available.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/peptide_specialist_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.

## PepTune

Discussion: [#59](https://github.com/uibcdf/peptidemt/discussions/59). Detailed review: [working record](peptide_specialist_shortlist_2026_11_10.md).

Reviewed: **2026-11-10**. Status: **discovery/review candidate; no PeptideMT adoption or execution qualification**.

**Role and relevance.** Generate peptide SMILES through discrete diffusion with Monte Carlo tree guidance over several learned property objectives.

**Official sources.** [Official source](https://github.com/sophtang/PepTune/tree/ce4daf00ade848cca7007b04b70ae9fe54ed2268) · [Primary ICML paper](https://proceedings.mlr.press/v267/tang25n.html).

**Evidence and limitations.** Optimized affinity, permeability, hemolysis or other model rewards remain predictions; optimizing them does not establish experimental binding, cellular delivery or safety. Reward domains, dependence and exploitation risk need explicit assessment.

**Availability and conditions.** Current code Apache-2.0; linked generator/scorer/data assets have separate unreceived terms and identities. Multiple scorers and branching search require complete call/resource accounting; training precision is not an inference-footprint guarantee.

**Disposition and revisit condition.** Future modified-chemistry/multiobjective research branch. Revisit with an approved molecular domain, qualified evaluator semantics and a bounded selection/search contract; no accepted AMP/CPP capability is inherited.

**Related records.** [Published catalogue](https://github.com/uibcdf/peptidemt/blob/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e/devguide/tools_catalog.md) · [Scientific preparation #33](https://github.com/uibcdf/peptidemt/issues/33). Detailed working review: `devguide/peptide_specialist_shortlist_2026_11_10.md` (local; source publication pending).

Catalogue membership and role labels do not authorize installation, model/GPU execution, new chemistry or scientific acceptance.
