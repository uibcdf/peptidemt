# Additional peptide-specialist generators: evidence and receiving priorities

Status: **D52 documentary review; no generation, model adoption or execution**,
2026-11-10. Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
This extends the [general binder shortlist](binder_model_shortlist_2026_11_10.md)
and [destination method review](complex_prediction_infrastructure_review_2026_11_10.md).
The investigator adds PepMLM, PepPrCLIP, EvoBind2, DiffPepBuilder, RFpeptides,
PepGLAD, PepFlow, BOND-PEP and PepTune for consideration. Some already appeared
in the earlier survey; this record gives their concrete receiving priorities.

## Disposition by question and evidence

**Include these methods in the research catalogue with different priorities.**
Peptide-specific evidence can be more relevant than results for folded protein
binders. Catalogue inclusion, feasibility review, implementation, executed
receiving and scientific acceptance remain separate states. None is newly
accepted or commissioned here.

| Method | Inputs → outputs and relevant evidence | Recommendation for this programme |
| --- | --- | --- |
| **PepMLM-650M** | Target sequence → proposed linear peptide sequences, using a masked language model. Experimental binding/functional evidence exists, including distinct free-peptide and fusion contexts; likelihood/perplexity and cellular fusion outcomes are not general free-peptide Kd | **Priority sequence-only candidate**, complementary to BindCraft's structure-guided route. Prefer receiving the 650M variant first; no evidence here that a larger variant is necessary |
| **PepPrCLIP** | ESM-derived candidate generation followed by contrastive target–peptide ranking. Primary study includes experimental inhibitory-peptide and fusion outcomes | **Worth retaining as a generation/ranking comparator**. Separate generation-library, encoder and discriminator identities; CLIP compatibility is not calibrated affinity. Some former canonical links are unavailable, so source/artifact continuity needs receiving |
| **EvoBind2** | Target sequence/evolutionary inputs → jointly optimized peptide sequence and complex hypothesis, followed by AF-Multimer checking. Published SPR supports finite linear/cyclic examples | **High scientific priority among short-peptide generators**. Repeated AF2 design/evaluation can be costly. Initial single-target/fusion-construct evidence and selection/failure outcomes limit generalization; the linear route fits the current question better than a new cyclic branch |
| **DiffPepBuilder** | Receptor/site information → peptide sequence/structure proposals; optional disulfide construction. Synthetic-interface training and computational/MD studies support a specialist research baseline | **Priority structural-generation candidate for review**. Different operation and weights from DiffPepDock in the same repository. Its published defaults permit disulfides and extensive multi-GPU sampling; do not use them as a linear one-sample pilot |
| **RFpeptides** | Target/site constraints → macrocyclic binder backbones, with downstream sequence assignment/assessment. Prospective binding and crystal structures support a substantive macrocycle route | **Strong future macrocycle candidate**, scientifically separate from the current linear 1YCR view. Cyclization changes topology/chemical identity and preparation/evaluation requirements; it is not an automatic extension of the accepted reference |
| **PepGLAD** | Receptor binding site → sequence–structure co-design; separate fixed-sequence binding-conformation checkpoint/API | **Useful specialist to receive**, potentially for both later generation and a DockingMT-owned pose profile. Public single-GPU CLI and small released checkpoint archive help technical review. Computational energies/benchmark success are not experimental affinity |
| **PepFlow, Li et al., ICML 2024** | Receptor pocket → full-atom sequence/structure proposals; partial tasks include fixed-backbone sequence design and side-chain packing | **Relevant structural research comparator**, alongside PepGLAD. Specify this exact PepFlow identity; unrelated software uses the same name. Receive pocket information, native data preprocessing and the selected checkpoint before comparison |
| **BOND-PEP** | Target sequence plus retrieved peptide exemplars → conditioned sequence decoding | **Promising research/watch-list entry, not first executable candidate**. Published improvement is primarily reference-beating AF-Multimer ipTM, not a measured binding hit rate. Retrieval-library independence and an available inference/checkpoint bundle remain material gates |
| **PepTune** | Peptide SMILES generator plus MCTS and several learned property scorers → multiobjective candidate set | **Future chemistry/multiobjective branch**, rather than first fixed-sequence pose or canonical-linear generation pilot. Modified chemistry, target scorer, property domains and search objectives need separate review. Predicted affinity/permeability/hemolysis do not acquire acceptance from other providers |

## Primary evidence and its practical limits

- **PepMLM:** [Chen et al., published paper](https://doi.org/10.1038/s41587-025-02761-2),
  [received preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC10593082/) and
  [official implementation](https://github.com/programmablebio/pepmlm).
  Sequence generation without a supplied target structure is complementary to
  structure-conditioned methods. Distinguish tested binding, fusion-mediated
  functional outcomes, model perplexity and proposed complex confidence. No
  independent MDM2 or calibrated affinity capability is received here.
- **PepPrCLIP:** [Bhat et al., Science Advances 2025](https://doi.org/10.1126/sciadv.adr8638)
  supplies directly relevant linear-peptide experimental evidence. The
  generator/discriminator and their shared embedding/data history are not
  independent experimental validation of one another. Its computational ipTM
  comparison is a different observable from its experimental assays.
- **EvoBind2:** [Li et al., Communications Chemistry 2025](https://doi.org/10.1038/s42004-025-01601-3)
  reports SPR and acknowledges a fusion-construct limitation and the small
  target/data scope. AF2 design plus AF-Multimer checking can reduce some
  adversarial proposals, but shared model ancestry/data prevent treating that
  agreement as independent proof of binding or a transferable Kd regression.
- **DiffPepBuilder:** [Wang et al., paper/preprint v2](https://arxiv.org/abs/2405.00128v2)
  describes computational recovery of known experimentally supported binders,
  new-target case studies and MD/disulfide stabilization. Evaluating against
  known experimental binders is not prospective experimental validation of
  the new generated sequences. PPI-fragment training can overlap familiar
  peptide interfaces even when literal peptide entries differ.
- **RFpeptides:** [Rettie et al., 2025](https://doi.org/10.1038/s41589-025-01929-w)
  and the [archived code record](https://doi.org/10.5281/zenodo.15264344)
  support macrocycle-specific investigation. Complex crystal structures are
  stronger structural evidence than confidence alone; their success cannot
  be transferred to unrelated linear peptides or different cyclization chemistry.
- **PepGLAD / PepFlow:** [NeurIPS 2024 PepGLAD](https://proceedings.neurips.cc/paper_files/paper/2024/hash/88ad9774ffcb7a272457e9396f793a07-Abstract-Conference.html)
  and [ICML 2024 PepFlow](https://arxiv.org/abs/2406.00735) provide peptide-specific
  computational benchmarks. Preserve split, pocket, reference, energy/refinement
  and sequence-exposure definitions. No prospective experimental binding
  qualification is received for these routes in this review.
- **BOND-PEP:** [Advanced Science 2026](https://doi.org/10.1002/advs.77125)
  reports a retrieval-conditioned sequence generator with a held-out computational
  comparison. Its best-of-candidates, reference-beating ipTM measure is a confidence
  comparison, not experimental affinity or an observed binder fraction. Audit
  both model-training and retrieval-corpus exposure; a nonhomologous target split
  alone does not prove all relevant evidence is independent. The bipartite
  alignment graph is a learned evidence relation, not molecular topology.
- **PepTune:** [ICML 2025](https://proceedings.mlr.press/v267/tang25n.html)
  describes SMILES diffusion with multiobjective tree guidance. Learned rewards
  can be exploited outside their training domain; optimizing them does not
  validate affinity, selectivity or cellular behaviour. Its scientific chemistry/
  evaluator/selection contract is broader than the present linear reference.

## Present 2080 Ti feasibility: published facts versus inference

No model was installed, loaded or evaluated; no local RAM/VRAM/time measurement
was made. Published checkpoint sizes below are **disk artifacts**, not peak
memory. Small checkpoint files, a Colab demo or CUDA visibility are not complete
11 GiB qualification. An exact isolated environment, resource profile and model
authority remain necessary; copied historical environments are not reused.

| Method / inspected source | Published source/artifact information | Conditional hardware assessment / receiving gap |
| --- | --- | --- |
| [PepMLM `3169c492`](https://github.com/programmablebio/pepmlm/tree/3169c4920f8c383948e0a5d3a7c8f87e5e7d2436) | Current official HF model revision `898fca941a9057aebdd1a6164b5ee09a1a71780e`; 650M architecture. Metadata only received | Strong practical small-batch candidate. Approximate FP32 raw parameter storage is 650M ×4 bytes =2.6 GB, **an arithmetic estimate, not measured VRAM**. Activations, sequence context, tokenization and perplexity evaluation add cost. Do not extrapolate from 650M to 3B or truncate targets silently |
| [PepPrCLIP `b64e14ec`](https://github.com/SuhaasBhat/PepPrCLIP/tree/b64e14ec80be9d153f48303f9c4ccdf980277567) | Accessible author repository after former `programmablebio/pepprclip` links returned 404; training/tutorial material available | ESM generation/embedding and contrastive ranking may be separable. Exact encoder/checkpoint, candidate-library size, model terms, RAM/VRAM and runtime unreceived. Do not infer a complete current runnable bundle from notebook availability |
| [EvoBind2 `e8f77170`](https://github.com/patrickbryant1/EvoBind/tree/e8f77170d65dd079f29c35cc74e5d98a453f88a2) | Linux/NVIDIA/AF2 setup; original installer also acquires AF2 parameters and a receptor-MSA database | Turing is a reasonable compatibility candidate for a small explicit profile; repeated optimization and checking can dominate cost. MSA acquisition, exact evaluation counts, JAX/CUDA stack and 11 GiB fit unknown; no full campaign implied |
| [DiffPepBuilder `c19eb4f0`](https://github.com/YuzheWangPKU/DiffPepBuilder/tree/c19eb4f0cd2419d3bcc116184c0868243b6c4169) | Generator weight metadata: 1,242,313,672 bytes. Source inference config defaults to eight GPUs/DDP, batch eight and eight samples per length over a length range; disulfide construction enabled | Plausible one-GPU research candidate after receiving a separately reviewed bounded profile. Default multi-GPU sampling is not a minimum hardware requirement. It also is not a one-sample linear-only experiment. Optional postprocessing/chemistry require their own terms/maps/resources |
| RFpeptides in [RFdiffusion `86507b65`](https://github.com/RosettaCommons/RFdiffusion/tree/86507b6538f51fce57b5a72477165f03999ed7ae) | Current official source documents macrocyclic design examples and task-specific model selection | Conditional small-case Turing candidate using received RFdiffusion/SE(3)/DGL stack. Macrocycle generation, sequence assignment and closure/refinement are distinct stages; no local footprint or current chemical admission |
| [PepGLAD `bad015ca`](https://github.com/THUNLP-MT/PepGLAD/tree/bad015ca50c312a89482adb5220c3d907f13df5c) | CUDA 11.7/Torch 1.13.1 source; optional newer beta environment. Release v1.0 lists a 64,841,715-byte checkpoint ZIP; single-GPU API has co-design and fixed-sequence structure modes | Attractive bounded specialist receiving candidate; small assets are encouraging but not a memory guarantee. Receive exact mode/checkpoint, atom maps and permitted pocket inputs. Beta noncanonical pocket detection does not establish general modified-peptide generation |
| [PepFlow `16e0d267`](https://github.com/Ced3-han/PepFlowww/tree/16e0d267c2dbd96cdacbe5ac07c4dada0d61169b) | CUDA >=11.7 documented; two advertised ~80 MB checkpoints. Benchmark model1 and larger-data model2 are different | Plausible small-case Turing candidate; native preprocessing/site carriers and environment need receiving. Model2 does not inherit model1's benchmark independence. Exact RAM/VRAM/runtime unknown |
| BOND-PEP [Zenodo v1](https://doi.org/10.5281/zenodo.19841318) | Metadata lists **52 files /30,509,503,542 bytes**: fifty embedding `.npz` shards, README and manifest. Only metadata and the two small text files were retrieved | That inspected deposit does not supply an identified inference program or trained generator checkpoint. No such complete public bundle was received in this search. Do not reconstruct/train one or download 30.5 GB as a first feasibility test; model footprint/runtime unknown |
| [PepTune `ce4daf00`](https://github.com/sophtang/PepTune/tree/ce4daf00ade848cca7007b04b70ae9fe54ed2268) | Python 3.10/CUDA 12.1 environment and multiple linked model assets. MCTS defaults include 50 children, 128 iterations and diffusion sampling; README's fp64 entry concerns training | A reduced one-device profile might be feasible, but full multi-scorer/MCTS RAM/VRAM/time is unreceived. Training precision is not proof of inference requirements. Search calls, scorer domains and modified chemistry prevent treating it as a cheap standalone generator |

Before any future site-conditioned run, preserve the approved information split:
reference peptide coordinates are evaluation-only. A native-contact pocket
extraction example in an upstream README is not permission to use answer-derived
information in our pilot. MolSysMT owns molecular preparation/maps and DockingMT
the received fixed-sequence pose operation. PeptideMT does not implement a new
molecular parser, pocket builder, chemical graph or generic provider adapter.

## Licence and data closure

Current [PepMLM HF metadata](https://huggingface.co/ChatterjeeLab/PepMLM-650M)
labels the model MIT; an older received preprint described academic-only use.
Freeze and receive the actual artifact/current terms rather than assigning the
old or new statement indiscriminately to every version. No standalone root
licence was found at the inspected PepMLM/PepPrCLIP source paths; source,
notebook, model and dataset conditions still need their actual receiving.

EvoBind2 declares CC-BY-NC-4.0 for its protocol, separate from Apache-2.0 AF2
code and CC-BY-4.0 AF2 parameters. DiffPepBuilder source is MIT and its generator
weight deposit declares CC-BY-4.0; those weights differ from DiffPepDock's.
RFdiffusion's BSD notice explicitly covers referenced weights. PepGLAD and the
specified PepFlow code are MIT; their release/Drive weight and dataset terms
must accompany the actual artifacts. Optional PyRosetta/OpenMM or other
evaluation stages are separate dependencies, not covered by a model's headline.

BOND-PEP's inspected embedding deposit labels itself MIT; that does not supply
or license a missing inference implementation/checkpoint. PepTune's current
repository has an Apache-2.0 licence file; individual Drive assets, data and
property-model terms remain unreceived. No data or model permissions are inferred
from paper access, and no registration, third-party contact or publication occurred.

## Updated small shortlist and authority

For a first **sequence-only** generator review, add **PepMLM-650M** alongside
the already recorded High-PepBinder; keep PepPrCLIP as a useful comparator.
For **short-peptide sequence/structure optimization**, add **EvoBind2** alongside
BindCraft. For a **peptide-specialist structural route**, prioritize receiving
PepGLAD or DiffPepBuilder, retaining PepFlow as a research comparator. Do not
run all of them merely because they are listed.

RFpeptides deserves a serious separately commissioned macrocycle branch.
PepTune belongs to later reviewed chemistry/multiobjective optimization.
BOND-PEP remains a promising research entry with concrete artifact/exposure and
endpoint limitations. These are recommendations, not fresh accepted decisions.

The fixed-sequence 1YCR pose pilot remains distinct from new-sequence generation.
A later technical proposal would use one admitted input, one seed/sample and
explicitly bounded model/scorer/optimization calls, preserving failures and
empty outputs; it would qualify transport/resources only, not useful design.
Actual chemistry, templates/MSAs/pockets, exact bundles, criterion and GPU/resource
authority must be resolved before implementation/execution. No model/weights/
PCA/pickle was loaded, no GPU compute or scientific campaign ran, no engine was
installed and no commit/push or external issue/contact occurred. Existing
acceptances, historic budgets and original custody receipts remain unchanged.
