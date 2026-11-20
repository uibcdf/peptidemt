# Peptide–protein complex prediction: destination and method review

Status: **D52 documentary review and pilot proposals; no method adopted**, 2026-11-10.
Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33), with
[DockingMT #33](https://github.com/uibcdf/dockingmt/issues/33) for providers.
Read [destination receiving](destination_receiving_2026_11_10.md), the
[1YCR recipe proposal](mdm2_1ycr_preparation_proposal_2026_11_10.md) and the
[earlier scientific survey](peptide_protein_binding_survey_2026_11_10.md).
This phase installed no engines, acquired no learned weights, ran no models,
submitted no sequences and performed no GPU computation. Source and licence
inspection does not qualify a runnable bundle.

Follow-up: the [Boltz-2/High-PepBinder Turing clarification](boltz2_pepbinder_turing_review_2026_11_10.md) corrects the earlier
preference to postpone Boltz-2: present-hardware feasibility is open. It also
receives the identity, published source and weight metadata of High-PepBinder
as a separate generator candidate. No execution is commissioned.

The later [requested binder-model shortlist](binder_model_shortlist_2026_11_10.md) expands BindCraft, RFdiffusion,
ProteinMPNN, BoltzGen/RFD3 and other named candidates, with actual roles,
source/access/licence gaps and conditional Turing priorities. It does not
commission sequence generation or model execution.

The subsequent [peptide-specialist shortlist](peptide_specialist_shortlist_2026_11_10.md) prioritizes PepMLM-650M,
EvoBind2 and selected peptide-structural alternatives for review, while keeping
macrocycles and SMILES/multiobjective optimization separate. No new engine,
model, chemical state or selection policy is accepted by catalogue inclusion.

## Questions and evidence standard

For a **given peptide sequence**, docking asks where and how it binds a supplied
receptor structure; cofolding predicts both chains/complex from sequence and
optional structural/evolutionary information. Template methods transfer an
interaction hypothesis from known complexes. Hybrid refinement explores a
local neighbourhood of an initial prediction. **Binder design changes the
sequence** and requires a separate scientific commission. None directly measures
solution affinity, selectivity, inhibition or useful design.

The relevant primary evidence includes:

- [Tsaban et al., 2022](https://www.nature.com/articles/s41467-021-27838-9):
  AF2-derived peptide docking, rather than evidence that every modern cofolder
  is equally good for flexible short peptides.
- [Johansson-Åkhe and Wallner, 2022](https://doi.org/10.3389/fbinf.2022.959160):
  AF-Multimer produced acceptable-or-better first-ranked structures for 66/112
  complexes; forced sampling improved coverage but left ranking unresolved.
  Versions, MSAs, sampling and the selected panel matter.
- [Guan and Keating, 2025](https://doi.org/10.1002/pro.70331): a 509-complex
  peptide benchmark finds strong training-site similarity and MSA effects across
  AF2-Multimer, AF3, Boltz-1 and Chai-1. Date separation alone does not remove
  homologous-interface exposure. Flexible/irregular and novel interfaces remain
  difficult. These findings do not establish equal current-version performance.
- [FoldBench, 2025](https://www.nature.com/articles/s41467-025-67127-3):
  includes 51 protein–peptide interfaces within a much broader benchmark and
  applies sequence/structure filters. Its older model versions cannot benchmark
  later checkpoints trained through 2025 on a 2023–2024 test window.
- A [2026 cyclic-peptide ranking preprint](https://doi.org/10.64898/2026.08.20.746104)
  examines Boltz-2/Protenix with extensive sampling. It supports caution about
  confidence-based selection; cyclic canonical peptides, a Blackwell workstation
  and 100 poses per method/target are not this linear-peptide pilot or its budget.

An exposed, holo-assisted 1YCR reconstruction is a **technical reference case**.
It is not independent of training/templates and cannot establish prospective
prediction accuracy or binding. A later benchmark needs version-specific
training dates, homologous-site/structure checks, construct/chemistry admission,
negatives and declared selection. Existing MolSysMT
[#447](https://github.com/uibcdf/molsysmt/issues/447) owns reusable identity/
exposure annotations; sequence identity alone is not chemical equivalence.

## Hardware and resource interpretation

**Measured locally:** twenty CPU cores, about 60.5 GiB RAM total/about 55 GiB
available at inspection, three separate RTX 2080 Ti with 11 GiB each, capability
7.5 and responding driver 580.178.04. About 410 GiB is free on the candidate
user-owned data volume. No local model RAM, VRAM or inference time was measured.
Shared-host inspection used CPUs 0/1 and one thread, not all twenty cores.
Cluster nodes are configured/reachable but not received for jobs; authenticated
remote GPU inventories are unavailable. Detailed identities remain private.

**Planned only:** two 16 GB RTX 5070 Ti and three 12 GB RTX 5070, with placement
unverified. NVIDIA documents their Blackwell capability and capacities in the
[GPU table](https://developer.nvidia.com/cuda/gpus) and
[5070 specifications](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5070-family/).
Turing lacks native BF16; native BF16-oriented profiles are not qualified merely
because CUDA is present. Conversely, lack of native BF16 is not proof that all
FP32 fallback paths are impossible. Blackwell needs compatible framework/kernels;
the [CUDA compatibility guide](https://docs.nvidia.com/cuda/blackwell-compatibility-guide/)
and [PyTorch 2.7 announcement](https://pytorch.org/blog/pytorch-2-7/) explain why
an old CUDA/Torch environment cannot simply be copied onto a new architecture.

Every resource statement below is **published (P)**, **inferred (I)** or
**unknown (U)**; only the preceding inventory is a **local measurement (L)**.
Published test hardware is not a minimum requirement. A small residue count is
not a memory guarantee: padding, MSA depth, compilation, precision, recycling,
diffusion samples and postprocessing change the footprint. No multiple-GPU
claim here assumes one model can combine per-card VRAM.

## Fixed-sequence alternatives and scientific contracts

| Alternative / source | Inputs, prior information → outputs | Peptide-specific evidence and principal limitation |
| --- | --- | --- |
| [HADDOCK3 peptide workflow](https://www.bonvinlab.org/haddock3-user-manual/bpg/peptides.html) | Receptor, declared-state peptide ensemble, optional reviewed site/restraints → sampled/refined complexes, clusters and native energies | Explicit peptide protocol; ensemble/site dependence and flexible sampling must be declared. The current v3 software workflow does not itself validate MDM2 affinity or every historical HADDOCK benchmark |
| [Rosetta FlexPepDock](https://docs.rosettacommons.org/docs/latest/application_documentation/docking/flex-pep-dock) / PIPER-FlexPepDock | Suitable near-site pose for refinement, or separately generated fragments/global search → refined poses/energy ranks | Original peptide evidence; local refinement assumes a useful starting neighbourhood. Global PIPER/fragment sampling is a different, more costly protocol, not a flag that makes refinement blind |
| [ADCP 1.1](https://sannerlab.github.io/software/adcp/index.html) | Receptor grid/site and peptide identity/conformation → Monte Carlo poses and native/reranked scores | Peptide-specific physical sampling; supported chemistry and 1.1 distribution must match. Unsupported-residue substitution in optional reranking cannot be silently admitted |
| [CABS-dock standalone](https://pmc.ncbi.nlm.nih.gov/articles/PMC6792116/) | Receptor structure and peptide sequence, optional restraints → coarse-grained flexible docking and reconstructed all-atom models | Peptide-specific global search, with a separate reconstruction stage. Legacy runtime and reconstruction assumptions require receiving; coarse-grained scores are not affinity |
| [InterPep2](https://doi.org/10.1093/bioinformatics/btaa005), [GalaxyPepDock](https://doi.org/10.1093/nar/gkv495) | Receptor structure, peptide sequence, interaction-template libraries and sequence/fragment information → transferred/refined poses and ranks | Direct peptide benchmarks. InterPep2 reports 67/252 top-ten poses within 4 Å on its later bound set and hybrid gains with PIPER-FlexPepDock. Library/homologue filtering and template dates are central; 1YCR can be a remembered answer |
| [AF2-Multimer via ColabFold](https://github.com/sokrypton/ColabFold/tree/eb061aa6706959fdffe15e86d27ca08083d6ed8d) | Two sequences, declared paired/unpaired MSAs and optional filtered templates → complex coordinates, pLDDT/PAE/ipTM-derived ranks | Strong directly relevant published peptide studies above; version/MSA/exposure/sampling dependence. AF2 is not AF3, and native confidence is not a peptide-Kd endpoint |
| [Boltz-1 / Boltz-2](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/docs/prediction.md) | Sequences, MSAs, optional receptor-only templates/pocket/contact constraints → structures and native confidence | Boltz-1 appears in the peptide benchmark; that evidence does not automatically qualify Boltz-2. Its small-molecule affinity head is not a peptide affinity measurement |
| [Chai-1](https://github.com/chaidiscovery/chai-lab/tree/c691da74d6f348b19bc9f931abe95d66d0b88e78) | Sequences, optional MSAs/templates/restraints → sampled complexes/confidence | Direct peptide comparison in Guan/Keating and FoldBench, with training-site bias. Single-sequence support does not establish parity with an MSA-rich input |
| [AlphaFold 3](https://github.com/google-deepmind/alphafold3/tree/54a34137824b74525f5d4baed916109814044562) | Sequences/entities, evolutionary features, templates and chemical definitions → all-atom complex samples/confidence | Direct peptide benchmarks, not universal prediction of flexible/modified peptides. Weight/output terms, data footprint and old-GPU numerical receiving are material |
| [Protenix v1 / Mini / Tiny](https://github.com/bytedance/Protenix/tree/85767b811c40ed46e73a9b39519cf6bfca8701ba) | Entity sequences/chemistry, model-specific MSAs/templates/constraints → complexes/confidence | FoldBench tests an older version. Smaller models trade architecture/sampling for cost; broad complex results do not prove unchanged short-peptide quality. A June-2025 checkpoint compromises later-date independence claims |
| [OpenFold3 / OpenBind-0](https://github.com/aqlaboratory/openfold-3/tree/260797e6121d99f55aace88bbb828865c3f94acb) | Sequence/chemical entities plus prepared data → cofolded complexes/confidence | Default parameters changed to OpenBind-0 in >=0.5.0; preview-2 findings are not evidence for that default. Specific short-flexible-peptide accuracy remains unreceived here |
| [RF3 in Foundry](https://github.com/RosettaCommons/foundry/blob/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/models/rf3/README.md) | Sequences, supplied MSAs and optional atom/geometric conditioning → all-atom structures and native confidence | Official 2025 preprint/general-complex evidence; no independently received short-peptide benchmark here. Latest/preprint January-2024 and benchmark September-2021 checkpoints are distinct; inference API is still stabilizing |
| [DiffPepDock](https://doi.org/10.1002/pro.70338) | Receptor coordinates, **given peptide sequence**, optional pocket/motif/reference-ligand prior → diffusion poses; optional Amber/Rosetta relaxation and scores | Dedicated peptide model, synthetic-fragment pretraining then experimental-complex fine-tuning, time-split test. Sequence generation in the same repository is a different operation. A native reference ligand would leak the answer in this case |
| Hybrid cofolding/template/diffusion → FlexPepDock or HADDOCK refinement | Exact upstream pose and provenance plus declared physical state → locally refined pose/energy | Complementary search/repair hypothesis; cannot recover a missing global mode reliably. Refining an exposed pose is not independent confirmation; a better energy is not demonstrated affinity improvement |

## Code, weights, data and isolated execution

These are source observations, not legal certification of a future assembled
distribution. Pin the actual executable, weight hash, configuration, data
snapshot, dependencies and applicable terms before any acquisition/use. Model
code licences do not grant rights to every database, training set, dependency
or remotely hosted service. No training data were copied by this review.

| Alternative | Code / weights | Data, dependencies and reproducibility disposition |
| --- | --- | --- |
| HADDOCK3 | [Apache-2.0 code](https://github.com/haddocking/haddock3/tree/29a37103bb4648f3e4c3245cefa8c7ffadc1c431); no learned weights | CNS has separate use/distribution terms in the upstream disclaimer. Python 3.10–3.14 and compiled binaries can be isolated. Actual CNS/profile/topology and peptide-ensemble provenance unreceived |
| FlexPepDock / global hybrid | [Rosetta non-commercial agreement](https://github.com/RosettaCommons/rosetta/blob/eddc15bbac60cf91302d3faf76895bd6d215cc50/LICENSE.md); no learned weights in refinement | PyRosetta, PIPER and fragment/database terms separate. Pin compiled build/score function/fragment library; no bundle received here |
| ADCP | Public source/distribution; BSD/LGPL headers and current distribution correspondence need resolution | No learned weights; legacy launcher/dependencies and optional OpenMM chemistry need an isolated received 1.1 bundle. Do not conclude every distribution is Python-3.14-incompatible from one Python-2 launcher |
| CABS-dock | Standalone source documented; complete distribution licence not verified here; no neural weights | Python 2.7/Fortran legacy environment; MODELLER reconstruction has separate terms. Template/parameter/data redistribution and modern execution unknown |
| InterPep2 / GalaxyPepDock | Public method/server availability; exact redistributable code/model/library terms unreceived | InterPep2 includes a trained random forest, structural templates, TM-align, PSI-BLAST/PSIPRED and Rosetta steps. Galaxy web access is not an isolated reproducible local bundle. No service submission authorized |
| ColabFold / AF2-Multimer | ColabFold MIT; [AF2 code Apache-2.0 and parameters CC-BY-4.0](https://github.com/google-deepmind/alphafold/tree/c77e5d2a8961d1a353632c462914ff0a32a950f6) | Isolate JAX/AF2/MMseqs; do not install into the daily profile. Default public-MSA acquisition sends sequences; requires a separate approved data route. Pin MSAs/templates with library licences and exclusions |
| Boltz-1/2 | MIT code and model weights stated by upstream | PyTorch and optional cuEquivariance; versioned CCD/MSA/template inputs and assets need their own receiving. Server vs precomputed vs empty MSA changes information/accuracy; none selected here |
| Chai-1 | Apache-2.0 code and weights stated by upstream | Linux CUDA/BF16-specific environment, asset/cache versions, MSA/template sources and service terms must be received separately |
| AF3 | Current code Apache-2.0; [weights/output terms are separately restricted, including noncommercial use](https://github.com/google-deepmind/alphafold3/blob/54a34137824b74525f5d4baed916109814044562/WEIGHTS_TERMS_OF_USE.md) | Weight access is not automatic. JAX/HMMER/CCD/genetic databases need pinned isolated receiving; no redistribution permission inferred from source licence |
| Protenix | Apache-2.0 code; v1 public parameter statement; **v2 explicitly proprietary/confidential** in the current README | Exact v1 checkpoint terms must accompany admission; do not let the general Apache footer override the v2 notice. ESM variants need extra ESM assets; Mini/Tiny are different models. Data/cutoff/licences recorded per variant |
| OpenFold3 | Apache-2.0 code; receive the actual OpenBind-0 weight/model-card terms before adoption | Separate prepared-MSA/template sources and parameter cache. Default-changing packages must be pinned, not installed against an assumed preview model |
| RF3 | [Foundry BSD-3-Clause explicitly covers source and referenced weights](https://github.com/RosettaCommons/foundry/blob/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/LICENSE.md) | AtomWorks/Torch/CUDA and each checkpoint hash/date must be fixed. Supplied MSAs required for an MSA-based run; full data-library terms not received |
| DiffPepDock | [MIT repository](https://github.com/YuzheWangPKU/DiffPepBuilder/tree/c19eb4f0cd2419d3bcc116184c0868243b6c4169); [Zenodo checkpoint CC-BY-4.0](https://zenodo.org/records/15398020) | Checkpoint metadata advertises 1,242,313,736 bytes; only metadata read. Python 3.9/Torch 2.1/CUDA 11.8-era environment, ESM features and optional PyRosetta/Amber introduce separate dependencies/terms. PepPC/PepPC-F/split metadata public; full dataset-rights closure unreceived |
| Hybrid | Union of both selected bundles' terms | Preserve stage inputs, maps, score meanings, failures and budget; no hidden re-encoding, sequence/chemistry change or native-pose seed |

All surveyed modern predictor repositories were accessible and unarchived at
inspection; that is not a support guarantee. Legacy tools/web services have
weaker reproducibility/maintenance evidence. Source pins and text/blob snapshots
are retained privately; no current source was installed. Data terms still
unknown are a receiving task, not a claim of unrestricted reuse.

## Published resources and destination fit

For each row, **RAM/VRAM/CPU/time/storage not stated below are U for this exact
98-group case**. No published example was converted into a local guarantee.
Weights alone do not describe cache, compiler or result storage. All model
workers need isolated environments; Python 3.14 routine development imposes no
requirement to rewrite older scientific engines.

| Alternative | Published resource information (P) | Destination interpretation (I/U) |
| --- | --- | --- |
| HADDOCK3 | CPU execution; documented worker/core limits and peptide ensembles | Best CPU receiving candidate after CNS/profile admission. Serial `ncores=1` and module caps required. Case RAM/time/disk U; the old 2 GiB task envelope is not a demonstrated fit |
| FlexPepDock / ADCP | CPU protocols, often many conformers/trajectories; launcher defaults can use many cores | CPU candidates with bounded sampling and explicit thread/process caps. Full search cannot be equated to one short command. Exact resource use U |
| CABS-dock | CPU coarse-grained workflow plus reconstruction | Conditional legacy CPU option, with installation/licence/modern-runtime gaps; not first adoption recommendation |
| InterPep2 | Paper: roughly 4 h for a 100-residue receptor on **32 Xeon Gold 6130 cores** | Not a four-hour prediction on our allowed one-thread profile. Random forest/template library and fragment pipeline storage/RAM U. Galaxy local fit U |
| ColabFold | README: about 2,000 residues on a 16 GB GPU; local MMseqs databases about 940 GB, batch MSA about 128 GB RAM, indexed server >1 TB RAM. AF2 parameters about 5.3 GB | FP32/Turing candidate with prepared inputs; 98 groups does not prove 11 GiB fit. Full local MSA route exceeds this node's RAM/disk; GPU upgrades alone do not solve it. Public server use not silently selected |
| Boltz-1 | Current CLI sets FP32; CPU path documented as much slower | Conditional present-Turing fallback; `--no_kernels` may avoid optional unsupported kernels. 11 GiB/RAM/time fit U; CPU is not an economical qualified route under current envelope |
| Boltz-2 | [Current CLI](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/src/boltz/main.py) sets **BF16 mixed precision**; `--no_kernels` disables optional kernels, not that precision setting | Official docs describe `--no_kernels` for older GPUs. Present-Turing kernel/precision and 11 GiB fit remain unreceived; a reviewed FP32/fallback profile may be investigated. A 5070 Ti is not a demonstrated prerequisite. CPU/fallback support is not numerical/resource qualification |
| Chai-1 | README requires CUDA/BF16; recommends A100/H100 80 GB or L40S 48 GB, cites smaller A10/A30 and user 4090 reports | Current Turing fails the stated native precision profile. Planned 12/16 GB cards improve precision support but do not satisfy a demonstrated small-card footprint |
| AF3 | [Install](https://github.com/google-deepmind/alphafold3/blob/54a34137824b74525f5d4baed916109814044562/docs/installation.md): recommends >=64 GB RAM, capability >=8, validated A100/H100 80 GB; databases about 252 GB compressed/630 GB expanded. [Performance](https://github.com/google-deepmind/alphafold3/blob/54a34137824b74525f5d4baed916109814044562/docs/performance.md) documents V100/P100/7.x workarounds | Do not claim absolute impossibility on 7.x: numerical flags/offload paths exist, but 2080 Ti/11 GiB and shared RAM are unqualified. Current full databases exceed candidate storage. CPU-only documented as unsupported for rigorous accuracy testing and roughly 100× slower. Not a first local pilot |
| Protenix v1/Mini/Tiny | Default BF16 but documented FP32 option; Mini/Tiny reduce model size and recycling/diffusion work | FP32 Turing candidate only after exact variant and kernels are received; RAM/11 GiB fit U. Blackwell requires newer compatible stack; old environment is not automatically portable. v2 unavailable under open-weight assumption |
| OpenFold3 | [Install](https://openfold-3.readthedocs.io/en/latest/Installation.html): minimum 32 GB GPU, CUDA >=12.1, tested A100 40 GB; CPU/base environment exists | Neither measured 11 GiB nor planned 12/16 GB meets published GPU profile. Multi-GPU query distribution is not single-model memory pooling. CPU inference resource/numerical suitability U |
| RF3 | Reference/SDPA fallback paths; optimized kernels tested on H200/Torch 2.11/CUDA 12.8; supports distributed prediction jobs | These are test-stack facts, not a required H200 nor proof of Turing/16 GB fit. Per-case RAM/VRAM/storage/time U; lower priority until measured resource documentation is received |
| DiffPepDock | Paper runs on **V100 32 GB**; checkpoint about 1.24 GB. Shipped docking config: eight GPUs/DDP, batch 128 per GPU, 32 repeats, 200 time steps and optional Amber/Rosetta postprocessing | Published test GPU has much more VRAM. A one-GPU/batch-one/repeat-one profile is an unqualified proposal, not the published benchmark; review prior/pocket and sampling changes. Legacy CUDA stack is more plausible on Turing than Blackwell but fit U |
| Hybrid | Combined upstream inference/search plus refinement | Sequential stages may reuse one GPU and CPU rather than pool memory. Refinement CPU/time and chemistry handoff add costs and must be budgeted separately |

## Practical classification

“Candidate” means technically worth **receiving after review**, not installed,
authorized or locally qualified. Only documentary and existing saved-data work
is ready now within this commission.

| Category | Candidates and limits |
| --- | --- |
| **CPU now, after finite provider/chemical receiving** | HADDOCK3 first; FlexPepDock for a declared local refinement question. ADCP conditional on distribution/chemistry terms; template/CABS routes have additional legacy/library gaps. Full protocols need measured bounded resource admission |
| **Measured 2080 Ti GPUs, conditional future admission** | AF2-Multimer/ColabFold and Boltz-2 are conditional cofolding candidates with prepared/approved MSAs; Boltz-2 additionally needs old-GPU kernel/precision receiving. Boltz-1 FP32 or Protenix-v1 FP32 are alternatives; DiffPepDock is the specialist follow-up. None has local 11 GiB fit or GPU authority yet |
| **Planned GPU additions** | Boltz-2 on one 5070 Ti is the preferred later candidate after Blackwell/software/resource receiving. Chai-1 may become precision-compatible but memory fit remains unknown. DiffPepDock's old environment needs modernization/compatibility review |
| **Pending information or beyond documented resources** | AF3 full local stack (licence/access, databases, shared RAM and GPU receiving); OpenFold3 published >=32 GB profile exceeds both installed/planned per-card capacity. RF3 small-card fit and peptide-specific advantage unknown; remote cluster capacity unavailable for scheduling |

## Future binder design is a separate branch

| Candidate | Scientific evidence / inputs → outputs | Terms, dependencies and resources / disposition |
| --- | --- | --- |
| Original BindCraft | Target structure/hotspots → new sequences and predicted complexes. The [received MDM2 paper/supplement review](bindcraft_mdm2_source_review_2026_11_10.md) contains short-peptide experimental evidence, with specimen/endpoint gaps and no experimental designed-complex poses | [Pinned source](https://github.com/martinpacesa/BindCraft/tree/7713aa0d0d351e4117a8befeb8541f3a8ebd3368): MIT code; AF2/ProteinMPNN/PyRosetta terms separate. Official wiki recommends >=40 GB host RAM, about 5.3 GB AF weights, GPU examples 32 GB for ~550 total residues; case VRAM/time U. Does not combine VRAM across GPUs |
| BindCraft2 | Named short-peptide/cyclic/scaffold/miniprotein and multistate modes → designed sequences/ranked complexes; newer modes do not inherit every original experiment | [Pinned source](https://github.com/PacesaLab/BindCraft2/tree/8c1a858fdc1bfc94c60846ff11a0d01c9aa44136): source-available, hosting-restricted licence; dependencies/weights separate. [Installation](https://github.com/PacesaLab/BindCraft2/blob/8c1a858fdc1bfc94c60846ff11a0d01c9aa44136/docs/source/installation.md) publishes ~20 GB setup space, 5.3 GB AF parameters and a worker-planning memory formula, not a measured 1YCR footprint. GPU-only, all-visible-GPU/worker defaults and accepted-design stopping require explicit caps. Small-card fit/time/data rights unreceived |
| BoltzGen | Target/geometry/chemical constraints → sequence/structure designs. Earlier received preprint v1 includes linear and disulfide peptide experiments, not a universal nanomolar-peptide claim | [Pinned source](https://github.com/HannesStark/boltzgen/tree/6472b44e8072187e6eaa51271ae6838245206013): MIT code/weights statement; current default pipeline's SolubleMPNN/ESMFold2 and datasets require separate terms. GPU/multi-GB assets; current/planned 11/12/16 GB case fit and time U |
| RFdiffusion3 / RFpeptides lineage | Target/motif constraints → new backbones/atom-level designs, with sequence assignment/filtering as separate stages. [RFpeptides experiments](https://www.nature.com/articles/s41589-025-01929-w) support a macrocycle branch; that is not linear MDM2 validation or validation of every RFD3 variant | Foundry BSD-3-Clause covers referenced code/weights; downstream sequence/structure models and data have independent conditions. Current RF3 predictor and RFD3 generator must not be conflated. Case resource/chemistry support U; future separate review |

No binder generator is included in the first fixed-sequence pilots. Using an
AlphaFold-derived generator and another AlphaFold-derived filter does not
provide independent experimental validation. Experimental affinity data and
nonbinding controls require their own chemical/assay qualification.

## Reviewable pilots

Recommend **one CPU physical baseline plus one learned fixed-sequence route**,
then a peptide-specialist follow-up if it answers an unresolved question:

1. **P0 — technical receipt of the fixed 1YCR case.** Resolve the
   [chemical/information contract](mdm2_1ycr_preparation_proposal_2026_11_10.md)
   and owner result/refusal schema first. Select one exact backend/variant, one
   seed and one returned final pose, with all internal conformers, recycles,
   diffusion steps, subprocesses and calls declared. The output limit alone
   is not a computation budget. No quality threshold or binding claim: check
   source/maps, unchanged observed-heavy preparation coordinates, explicit
   unsupported states, faithful native ranks/confidence, resource accounting and saved replay. Report
   continuous receptor-aligned peptide-backbone RMSD against evaluation-only
   T0, with coverage and units. Do not tune to that answer.
2. **P1 — CPU physical candidate, HADDOCK3.** After CNS/provider receiving,
   use a reviewed non-native peptide conformer and receptor-only site. For a
   **technical smoke profile**, propose seed 0, at most twenty rigid placements,
   five flexible refinements and one final energy-minimized pose, preserving
   every native rank/failure. DockingMT must confirm these stage caps can be
   expressed without silently invoking larger sampling; this is not the full
   ensemble-based scientific protocol. Propose one serial worker on CPUs 0/1,
   one thread, 2 GiB aggregate RSS stop, >=8 GiB
   host reserve, 8 GiB address space, 1,800 s wall/1,200 s CPU and <=1 GiB case
   output. These are proposed admission ceilings, **not measured requirements**;
   a diagnosed inability to fit returns to review. Exact native module
   configuration and CNS subprocess limits remain mandatory receiving fields
   before authorizing this pilot. FlexPepDock would answer a different local
   refinement question and should not be called the same baseline.
3. **P2 — present-hardware cofolding candidate, AF2-Multimer/ColabFold.**
   First receive the exact model, receptor/peptide MSA provenance and template
   exclusions; no public MSA submission by default. Propose one GPU with
   `model_1_multimer_v3`, seed 0, one output, batch one, three recycles, dropout
   off and relaxation off, subject to actual owner configuration receiving.
   The receptor-only template must be demonstrated or explicitly refused;
   a template-free alternative is a different information stratum, not a
   silently equivalent holo-assisted comparison. A review envelope could be
   9 GiB device allocation, 16 GiB aggregate host RSS, >=8 GiB host reserve, 1,800 s wall/
   1,200 s CPU and <=1 GiB output, after reserving compiler/cache storage.
   A GPU framework needs a separately reviewed virtual-address-space profile;
   the old 8 GiB address ceiling cannot be assumed adequate. These proposed
   limits require explicit GPU/resource authorization and may prove too small.
   Failure is an admission result, not permission to silently increase limits.
4. **P3 — later alternative.** Either DiffPepDock for a fixed-receptor,
   peptide-specific hypothesis (receive CC-BY weight identity, single-GPU
   profile and postprocessing chemistry first). A technical DiffPepDock proposal
   is one GPU, batch one, one repeat, 200 time steps, DDP off and postprocessing
   off, with fixed sequence and reviewed receptor-only pocket information;
   this differs from its published larger-sampling benchmark.
   Alternatively, consider Boltz-2 on a received 5070 Ti
   for modern cofolding. Their exact resources/configuration require a fresh
   review; no current allowance transfers. Do not run both merely to enlarge
   a catalogue. A cofolded pose → physical refinement can be a later explicitly
   paired experiment, retaining pre/post geometry and native scores.

P0–P3 are **proposals**, not newly commissioned executions. The earlier
three-seed/five-output comparison and 0.2 nm in two-of-three criterion remain
unapproved and are not replaced by an implied acceptance threshold here. A
scientific comparison would need its own complete matched-information protocol,
method-specific sampling accounting and predeclared ranking/coverage/failure
policy. Confidence (pLDDT/PAE/ipTM), actual reference geometry (RMSD/DockQ) and
reported experimental affinity remain different observables. No current route
is a qualified MDM2 affinity evaluator or useful-design demonstrator.

MolSysMT owns molecular preparation/maps; DockingMT owns providers, isolated
operations and faithful native outputs; PeptideMT owns the question, permitted
information, orchestration/selection and interpretation. Existing owning issues
are sufficient for this preparation. No issue/comment was published, source
updated, new adapter implemented or historical campaign repeated. The next
authorized action is documentary resolution with the investigators; adoption,
chemistry and execution await their specific decision.
