# Requested binder-model list: roles and present-hardware priorities

Status: **D52 documentary extension; candidates for review, no engine/model
adoption or execution**, 2026-11-10. Parent:
[PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
Read the [destination comparison](complex_prediction_infrastructure_review_2026_11_10.md),
[Turing clarification](boltz2_pepbinder_turing_review_2026_11_10.md) and
[received BindCraft–MDM2 evidence](bindcraft_mdm2_source_review_2026_11_10.md).
This answers the investigator's additional named list without commissioning a
generation campaign or changing the fixed-sequence pose question.

The subsequent [peptide-specialist shortlist](peptide_specialist_shortlist_2026_11_10.md) assesses the investigator's
additional PepMLM/PepPrCLIP/EvoBind2/DiffPepBuilder/RFpeptides/PepGLAD/PepFlow/
BOND-PEP/PepTune list. It adds conditional receiving priorities, evidence and
chemistry/access distinctions without commissioning a model.

## What the components actually contribute

The measured destination has separate RTX 2080 Ti cards with 11 GiB each.
**No local model footprint, runtime or numerical qualification is available for
these candidates.** Hardware judgements below are inferences from source and
published documentation. No card's VRAM is assumed to pool with another.
Inference, gradient-based design and a complete generation/refolding/filtering
pipeline can have substantially different footprints.

| Requested method | Scientific role / input → output | Present-Turing disposition and relevance to short peptides |
| --- | --- | --- |
| **RFdiffusion, original** | Target/motif/site constraints → proposed protein/peptide backbones; sequence assignment commonly follows with ProteinMPNN | Conditional small-case GPU candidate. Official source has flexible-peptide and macrocycle examples; checkpoint/protocol matters. General folded-binder results do not qualify a free 10–20-residue linear peptide. Useful complementary structural-generation route |
| **BindCraft** | Target coordinates/site/length and design policy → sequence/complex proposals through AF2 optimization, MPNN and filtering | **Priority generator to receive for this question**, with a small target/design and one trajectory. CUDA-compatible Turing is not excluded by architecture; original README recommends >=32 GB for larger complexes, so 11 GiB fit remains unmeasured. Separate short-peptide MDM2 experimental evidence is directly relevant, with the recorded specimen/endpoint limitations |
| **ProteinMPNN** | Supplied backbone/complex, fixed/designable chains/positions → sampled sequences and model likelihoods | **Simplest technical candidate**, including an explicit CPU fallback and small GPU jobs. Does not locate a binding site, generate its own docking pose or estimate Kd. It complements a structural generator or a reviewed fixed-backbone redesign question |
| **AlphaFold2 / Multimer** | Sequences, MSAs and optional templates → monomer/complex predictions and native confidence | Priority conditional small-case Turing predictor; already in the pose shortlist. Not intrinsically a sequence generator, though BindCraft uses AF2 gradients for design. MSA/template exposure, chemistry representation and 11 GiB fit need receiving |
| **BoltzGen** | Target/geometry and modality constraints → all-atom binder proposals plus sequence/refolding/filtering stages | Scientifically interesting peptide-specific alternative. Current full pipeline is heavier than one Boltz model: ESMFold2 and SolubleMPNN add requirements. Conditional generation-stage feasibility is not proof the current complete pipeline fits Turing/11 GiB. Do not silently substitute its refolder |
| **RFdiffusion2** | Atomic catalytic/molecular motifs → scaffold structures, followed by sequence-fitting/refolding | Published README explicitly reports a 150-residue atomized demo taking up to ten minutes per case on **RTX 2060**. Positive older-GPU evidence, not our measurement. Main specialty is enzyme scaffolding; official documentation recommends original RFdiffusion for binder design. Low scientific priority for this short-peptide question |
| **RFdiffusion3** | Atomic/motif/target constraints → biomolecular structures with richer conditioning; downstream sequence/refolding policy still explicit | Conditional candidate worth receiving, not restricted a priori to new GPUs. Source documents low-memory tokenization and native-Torch fallbacks. Published memory guidance is ambiguous; no reliable 11 GiB guarantee. All-atom/large-protein performance does not establish short-linear-peptide success |
| **AlphaProteo** | Target structure/site → newly designed protein binders | No reproducible downloadable local inference/weight bundle was identified in the official material inspected. The archived public repository supplies trusted-tester input preparation, not the generator. **Availability/access is the present obstacle**, rather than a demonstrated failure of our GPU. No access request or target submission made |
| **BoltzDesign** | Here identified as **BoltzDesign1**, target plus optimization policy → design candidates using a Boltz-based pipeline | Separate project from BoltzGen. Generation-stage small-case Turing fit unknown; source selects CUDA or CPU but that is not a footprint guarantee. Complete documented setup includes MPNN and separate AF3 receiving; it does not inherit Boltz-1-only feasibility. Short-peptide evidence and complete licence/pipeline closure unreceived |
| **Chroma** | Geometric/semantic conditioners → protein structures/sequences; fixed-backbone sequence/side-chain design also possible | Generic small-case GPU candidate in principle; no measured 11 GiB peptide-binder profile. Weights require a key and separate parameter terms. Broad protein generation is not demonstrated MDM2 short-peptide binding; lower priority than directly relevant peptide routes |
| **RFantibody** | Antigen plus antibody/VHH framework, epitope and CDR specification → antibody designs through RFdiffusion/MPNN/RoseTTAFold stages | CUDA 11.8+ documented; small-case Turing fit still unmeasured. Real antibody-design evidence is valuable, but **antibody/VHH design is a separate modality** from free peptide design. Framework/CDR binding does not validate the isolated CDR as a peptide |
| **DiffAb** | Antigen–antibody context/framework → CDR sequence/structure design or optimization | Legacy CUDA 11.3 environment; repository is **archived**. Optional HDOCK/PyRosetta/Ray stages add terms and resources. A separate antibody research branch, not a preferred short-linear-peptide method or a general docking replacement |

## Particularly useful primary observations

**BindCraft has the strongest direct relevance in this list to our particular
short-peptide MDM2 discussion.** The
[Filius et al. study](https://doi.org/10.1021/acschembio.5c00774) reports tested
10–20-residue designs and failures on other targets. The received source review
keeps labelled screening specimens, unlabelled competition specimens, assay
endpoints and predicted complexes distinct. This supports investigation, not
an independently received benchmark or automatic reproduction. The
[original BindCraft paper](https://doi.org/10.1038/s41586-025-09429-6) is broader
protein-binder evidence. BindCraft2's newer short-peptide modes are a separately
received implementation, not experimentally validated by those original studies.

The [original BindCraft README](https://github.com/martinpacesa/BindCraft/blob/7713aa0d0d351e4117a8befeb8541f3a8ebd3368/README.md)
recommends 32 GB GPU memory for larger complexes and trimming the target. These
are published recommendations, not a universal minimum nor permission to crop
away scientific context. Our already proposed observed-fragment view is a
reviewed-input question; memory convenience alone cannot change it. Reverse-mode
AF2 design can consume more memory than predicting the same number of residues.

[BindCraft2 installation/resource documentation](https://github.com/PacesaLab/BindCraft2/blob/8c1a858fdc1bfc94c60846ff11a0d01c9aa44136/docs/source/installation.md)
has CUDA routes including capability 7.5, chunked attention, explicit worker
caps and trajectory-only execution. It also defaults to using all visible GPUs
and multiple workers. Its conservative memory planner uses padded length and
headroom, so neither its formula nor raw chain length guarantees an 11 GiB run.
Receive a one-card/one-worker candidate; do not launch its defaults. Original
BindCraft and BC2 have different terms and configuration contracts.

[RFdiffusion2 documentation](https://rosettacommons.github.io/RFdiffusion2/)
explicitly recommends original RFdiffusion for binders. Its
[RTX 2060 demo description](https://github.com/RosettaCommons/RFdiffusion2/blob/d365cbf4db3958814a9f8e4f6f94fa309dfebc2b/README.md)
concerns the design stage; the later LigandMPNN/Chai-1 pipeline has independent
compatibility gates. It is incorrect to transfer that demo's feasibility or
enzyme evidence to the complete pipeline or to short-peptide binding.

For **RFD3**, the
[installation tutorial](https://github.com/RosettaCommons/foundry/blob/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/models/rfd3/docs/tutorials/RFdiffusion3_installation_tutorial.md)
mentions about 3 GB for checkpoints, about 3 GB GPU memory in one recommendation,
and about 16 GB RAM in another GPU recommendation without clearly resolving
host/device meaning. Do not report this as a verified 3 GB minimum. The
[execution documentation](https://github.com/RosettaCommons/foundry/blob/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/models/rfd3/docs/inference_acceleration.md)
uses native Torch on other/low-memory devices, with Ampere-specific acceleration
chosen separately. The current stack requires Torch >=2.11 and AtomWorks 3;
precision, wheel support, exact checkpoint and real footprint still need receiving.
The [input reference](https://github.com/RosettaCommons/foundry/blob/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/models/rfd3/docs/input.md)
distinguishes input batch size from diffusion samples; defaults include eight
samples. A future one-sample technical profile is not the full scientific study.

[Current BoltzGen source](https://github.com/HannesStark/boltzgen/blob/6472b44e8072187e6eaa51271ae6838245206013/README.md)
advertises about 6 GB Boltz downloads plus about 33 GB ESMFold2 weights/runtime.
Its [ESMFold2 integration](https://github.com/HannesStark/boltzgen/blob/6472b44e8072187e6eaa51271ae6838245206013/docs/esmfold2.md)
has a separate CUDA-13 runtime and fused Triton/BF16 path. Disk sizes are not
VRAM requirements; neither a small generation sample nor a responding driver
qualifies the refolding stage. Original-paper and current-pipeline evidence stay
separate. Its peptide protocols make it scientifically more interesting than
generic protein generation, while these technical gaps remain real.

## Availability, terms and inspected coordinates

| Source pin / primary implementation | Code, weights and material receiving |
| --- | --- |
| [RFdiffusion `86507b65`](https://github.com/RosettaCommons/RFdiffusion/tree/86507b6538f51fce57b5a72477165f03999ed7ae) | BSD licence explicitly covers source and referenced weights; exact checkpoint/SE(3)/DGL environment and data provenance still to receive |
| [BindCraft `7713aa0d`](https://github.com/martinpacesa/BindCraft/tree/7713aa0d0d351e4117a8befeb8541f3a8ebd3368) | MIT source; AF2 parameters, ProteinMPNN and PyRosetta terms separate. BC2 `8c1a858f` is source-available/hosting-restricted, not the same licence |
| [ProteinMPNN `8907e667`](https://github.com/dauparas/ProteinMPNN/tree/8907e6671bfbfc92303b5f79c4b5e6ce47cdef57) | MIT repository, bundled weight variants; receive the selected artifact and data/use conditions. Official runner explicitly selects CPU if CUDA is absent |
| AF2/ColabFold | Exact pins and Apache-2.0/MIT code versus CC-BY-4.0 AF2 parameters recorded in the main comparison; MSA/template data terms and service permissions separate |
| [BoltzGen `6472b44e`](https://github.com/HannesStark/boltzgen/tree/6472b44e8072187e6eaa51271ae6838245206013) | MIT code/weight statement; SolubleMPNN, ESMFold2 and databases/assets require separate receiving |
| [RFdiffusion2 `d365cbf4`](https://github.com/RosettaCommons/RFdiffusion2/tree/d365cbf4db3958814a9f8e4f6f94fa309dfebc2b) | BSD-3-Clause source; exact downloaded weights/container terms and optional downstream models remain bundle receiving |
| [RFD3/Foundry `0d0b0ba4`](https://github.com/RosettaCommons/foundry/tree/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284) | BSD-3-Clause explicitly covers source and referenced weights; AtomWorks, kernel notices and optional HBPLUS retain their conditions |
| [AlphaProteo input notebooks `64e334f0`](https://github.com/google-deepmind/ap_trusted_testers/tree/64e334f0ecdcf1e8dc86af4b0768ff87549ea3d1) | Archived; Apache-2.0 software/CC-BY other materials in this repository do not license absent model weights. No public local generator was received. Primary model: [Zambaldi et al., 2024](https://arxiv.org/abs/2409.08022) |
| [BoltzDesign1 `31aeedd7`](https://github.com/yehlincho/BoltzDesign1/tree/31aeedd7f187ba88dd9e92514070aee13381cb93) | README claims MIT and points to LICENSE, but root listing/that path supplied no licence file in this inspection. Treat complete licence closure as unresolved. Boltz fork, AF3/MPNN/PyRosetta and data have independent conditions |
| [Chroma `501f474a`](https://github.com/generatebio/chroma/tree/501f474a7e99ff3b359eb93f988665024c4e1493) | Apache-2.0 code; weights separately gated by key and academic/nonprofit parameter terms. No registration, download or contact occurred |
| [RFantibody `947fd3dd`](https://github.com/RosettaCommons/RFantibody/tree/947fd3dde58947b4fa64b38e79b744223974d53a) | MIT explicitly covers source/referenced weights. CUDA 11.8+, DGL/container and training/data snapshots still need exact receiving; container size is not peak memory |
| [DiffAb `c3e29666`](https://github.com/luost26/diffab/tree/c3e2966601bf8025025ab87717b31b08fdd4834e) | Archived Apache-2.0 code; public weight links do not by themselves settle all artifact/data terms. SAbDab, optional HDOCK/PyRosetta and old environment separate |

No model/data redistribution rights are inferred from source visibility.
Unavailable full papers, numerical resources and complete dataset/weight terms
remain unknown. Existing owning issues suffice for this review; no third-party
issue/comment or author contact was made.

## Shortlist and reviewable continuation

Recommend a **small complementary set**, rather than adopting the whole list:

1. **Pose prediction with fixed sequences:** AF2-Multimer and conditional Boltz-2
   on present Turing, as already proposed. Keep reference geometry separate from
   confidence and experimental affinity.
2. **First generator candidate:** receive original BindCraft and assess BC2
   separately, because of the directly relevant short-peptide MDM2 evidence.
   A later technical proposal is one target view, one card, one worker, one
   trajectory/attempt with bounded design iterations and no retry-until-success
   loop. It must declare all internal forward/backward evaluations, MPNN and
   filtering operations. This is not a commissioned campaign.
3. **Complementary structure-first generation:** original RFdiffusion plus
   ProteinMPNN, retaining backbone/sequence/refolding stages independently.
   The first technical sample would be one backbone and one sequence, not a
   claim of useful binding or a benchmark. New inputs/lengths/site constraints
   and complete resource budgets require review.
4. **Second-stage alternatives:** BoltzGen or RFD3 after whole-pipeline and
   peptide-specific capability receiving; High-PepBinder remains a separate
   sequence-conditioned generator candidate. Choose based on the unresolved
   scientific question, not model novelty alone.

Defer RFdiffusion2 for this peptide question, Chroma until access/relevance is
resolved, and AlphaProteo until a usable local route exists. RFantibody/DiffAb
belong to a separately reviewed antibody modality. Extra GPU capacity can help
larger cases but does not fix data access, licences, evidence or modality mismatch.

The already authorized work remains documentary resolution of contracts and
pilots. No engine installation, model/weights/PCA/pickle load, GPU compute,
training, scientific campaign, source commit/push or external publication was
performed. Preparation/molecular maps belong to MolSysMT, complex providers to
DockingMT, and peptide scientific intent/orchestration/selection/interpretation
to PeptideMT. Existing acceptances and original receipts remain unchanged.
