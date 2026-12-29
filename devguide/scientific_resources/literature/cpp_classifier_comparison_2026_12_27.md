# What would more CPP classifiers tell us?

**Literature review · 2026-12-27.** The investigators want coverage of
graph models, language models and chemically modified peptides beyond the
three classifiers already in PeptideMT. This review covers **18 additional
classifier records**. Nine already had cards and nine are new. The two
publications called DeepCPP have different authors and methods. CellPPD-Mod
and its successor share one card with separate versions. POSEIDON addresses
a different question and sits outside the count.

**The biggest gap is evidence for the molecule that was measured.** A
classifier may distinguish two molecular structures that share a sequence.
That ability alone cannot tell us whether its scores distinguish their
cytosolic exposure. A second gap concerns shared examples across studies.
Adding classifiers from several research groups can leave both gaps open.

[Design question](../../design_pilot_plan_2026_12_26.md#can-cpp-predictions-narrow-a-search-for-binders) ·
[CPP catalogue](../README.md#cpp) · [Reading index](README.md)

## What PeptideMT already knows

[LightCPPgen (D60)](../../lightcpp_experimental_acceptance_2026_11_13.md),
[PerseuCPP (D71)](../../perseucpp_experimental_acceptance_2026_11_15.md)
and the [May CPP2Vec route (D73)](../../cpp2vec_experimental_acceptance_2026_11_27.md)
provide exploratory evidence for compatible sequence views. PerseuCPP's
conditional efficiency remains auxiliary. None of these acceptances
establishes delivery of an intact modified molecule, binding at a particular
site or inhibition of an interaction.

The [reference audit](../../cpp_reference_coverage_2026_12_27.md#what-do-the-predictor-reference-files-share)
found **289 literal sequences** in all three training reference collections.
Of 425 sequences found in both training and evaluation files, 298 crossed
those roles only between methods. These counts establish file overlap.
They leave the fit history of each exact model partly unresolved.
[Guerrero-Vázquez et al. (2023)](https://doi.org/10.1002/minf.202300104)
also found that the construction of the negative class and sequence
similarity materially affected comparisons. In particular, CPP924 was
easy to separate using sequence information alone.

## Which methods represent modified peptides?

| Classifier and source | Reported evidence | Limit for interpretation |
| --- | --- | --- |
| [CellPPD-Mod](../tools/cellppdmod.md) · [Kumar et al. (2018)](https://doi.org/10.3389/fmicb.2018.00725) | 732 modified CPPs and 732 SATPdb examples, with 150 per class held out. The main model uses structure. | Other annotated functions supplied negative labels. A separate sequence model replaces modified residues with natural counterparts. |
| [BChemRF-CPPred](../tools/bchemrf-cppred.md) · [de Oliveira et al. (2021)](https://doi.org/10.1038/s41598-021-87134-w) | The structural analysis tests 150 examples. The natural-only comparison tests 135. | Different denominators change the comparison. The mixed set gives no separate estimate for a particular modification. |
| [ConvBoost-CPP](../tools/convboost-cpp.md) · [Seixas Feio et al. (2024)](https://doi.org/10.1371/journal.pone.0305253) | Both its 600 training and 150 test structures include natural and modified material. | It cites BChemRF-CPPred and uses related descriptors. The degree of reuse of individual structures is unresolved. |
| [GraphCPP](../tools/graphcpp.md) · [Imre et al. (2025)](https://doi.org/10.1111/bph.17388) | Molecular graphs on CPP1708. The authors report corrections to structures labelled cyclic that were represented as linear. | Accepting molecular input does not show that the experimental form was represented correctly. The [local technical review](../../graphcpp_readiness_2026_11_26.md) also found a checkpoint mismatch and an unresolved score scale. |
| [SSEL-CPP](../tools/ssel-cpp.md) · [Kwon et al. (2026)](https://doi.org/10.1002/pro.70704) | Molecular descriptors on CPP1708, including cyclic and modified material. | The benchmark is shared with GraphCPP. The overall result leaves each chemistry subgroup open. |
| [Bi-TEAM](../tools/bi-team.md) · [Gu et al. (2026)](https://doi.org/10.1002/advs.79010) | The paper covers modified biomolecules, CPP classification and a computational cyclic binder example. | The authors explicitly identify the penetration rate of their proposals as an internal model result. The CPP task and the modified-peptide permeability tasks have different evidence. |

**CellPPDMod2 merits a separate version review.** The
[IIIT-Delhi documentation](https://webs.iiitd.edu.in/raghava/cellppdmod2/help.html)
describes annotated sequence, chemical and tertiary structure inputs.
According to the [2.0.0 release description](https://pypi.org/project/cellppdmod2/2.0.0/),
the sequence model retains categories of modifications and discards the
specific values in the annotations. Two chemically distinct annotations
can therefore yield the same model input. The release describes a
manuscript in preparation. The 2018 study cannot validate version 2.

### What the CPP1708 comparison establishes

[Kwon et al., Table 3](https://doi.org/10.1002/pro.70704) report a Matthews
correlation coefficient of **0.6335 for SSEL-CPP and 0.5787 for GraphCPP**
on the named CPP1708 test set. The table supports a comparison under
the authors' protocol. It does not measure either method on the MDM2
materials or constitute a second experimental cohort.

There is a possible explanation for the [split discrepancy](../datasets/cpp1708.md).
[Imre et al., §2.1](https://doi.org/10.1111/bph.17388) give 1,586 training,
122 validation and 121 test records, totalling 1,829. Kwon et al., §5.1
give 1,465, 121 and 122, totalling 1,708. Their combined training and
validation count is exactly 1,586. Pooling explains that number
arithmetically, while the validation and test counts appear exchanged.
The original partitions and row membership remain unresolved.

## What do graph and language models actually compare?

| Classifier and source | Representation and reported evaluation | What remains open |
| --- | --- | --- |
| [DeepCPP, Guan et al.](../tools/deepcpp-guan.md) · [2026 abstract](https://doi.org/10.1109/JBHI.2026.3709844) | Residue graphs plus ESM-2. The authors report cluster-based splits on a CPPsite3-derived benchmark. | The graph represents relationships among residues. Exact chemical coverage, negative labels and cross-study overlap require the underlying records. |
| [DeepCPP, Njimbouom et al.](../tools/deepcpp-njimbouom.md) · [2026 article](https://doi.org/10.1002/aisy.70596) | Molecular graphs and evolutionary information. The main 2,914-sequence collection excludes nonstandard residues. | The CPP1708 result in Table 5 belongs to a separately trained variant. Its comparison also includes a PerseuCPP variant distinct from the received D71 resource. |
| [pLM4CPPs](../tools/plm4cpp.md) · [Kumar, Du and Li (2025)](https://doi.org/10.1021/acs.jcim.4c01338) | Protein language models and a convolutional classifier. The authors exclude modified residues and compare on KELM data. | Their negative examples include computational assignments. The KELM lineage also appears in CPP2Vec reference material. |
| [FusPB-ESM2](../tools/fuspb-esm2.md) · [Zhang et al. (2024)](https://doi.org/10.1016/j.compbiolchem.2024.108098) | Combines two language models. Negative sampling draws on SATPdb records without a CPP annotation. | Two representations still describe one sequence. The assay status of those negative examples remains unclear. |
| [CPPpred-En](../tools/cpppred.md) · [Jang et al. (2025)](https://doi.org/10.1016/j.compbiomed.2025.110590) | Combines protein language features and conventional descriptors. Reports results on CPP924 and MLCPP 2.0. | Both benchmark lineages occur in the existing portfolio. Reuse of their names leaves exact split overlap open. |
| [PepOSX-AI: CPP](../tools/peposx-ai-cpp.md) · [Chen et al. (2026)](https://doi.org/10.1016/j.aca.2026.345991) | Sequence transformer and physicochemical features. The abstract reports 91% accuracy on an application test set. | The accessible abstract does not establish the composition of that set, chemical coverage or independence. |

**A common data source matters more than a change in architecture.**
[Bi-TEAM §2.3.2](https://doi.org/10.1002/advs.79010) follows the
[pLM4CPPs data protocol](https://doi.org/10.1021/acs.jcim.4c01338).
Both report 1,399 positives and 4,080 negatives. The earlier paper
explicitly includes some computational negative assignments. The later
description mentions experimental and literature negatives. Resolving
that distinction requires record-level provenance. Equal counts establish
neither identical files nor independent validation.

## What do the labels and experiments measure?

| Classifier and source | Question addressed | Main caveat |
| --- | --- | --- |
| [PractiCPP](../tools/practicpp.md) · [Shi et al. (2024)](https://doi.org/10.1093/bioinformatics/btae058) | What changes when positives are scarce? The authors compare CPP924 with a constructed set of 649 positives and 649,000 unlabelled sequences. | The 1-in-1,001 proportion describes the study. The frequency of CPPs among measured binders is unknown. Unlabelled examples can include positives. |
| [MLCPP 2.0](../tools/mlcpp.md) · [Manavalan and Patra (2022)](https://doi.org/10.1016/j.jmb.2022.167604) | The study separates CPP class from conditional uptake efficiency. | The layers have different populations. Some [files are shared](../../cpp_dataset_resources_2026_11_15.md#known-exposure-to-our-predictors) with the current portfolio. |
| [TriplEP-CPP](../tools/triplep-cpp.md) · [Serebrennikova et al. (2024)](https://doi.org/10.3390/ijms25136869) | The authors report intracellular fluorescence in one of seven selected candidates. Six were negative under their conditions. | Selection occurred before microscopy. The [seven observations](../../cpp_matched_uptake_review_2026_11_27.md#triplep-cpp-microscopy-panel--2026-11-28) cannot measure the fraction missed among unselected peptides. |
| [LLM-CPP-prediction](../tools/llm-cpp.md) · [Yu et al. (2026)](https://doi.org/10.3389/fphar.2026.1845913) | Classifiers use fixed features based on rules proposed by language models. The paper reports a CPP924 split of 739 and 185. | This is a different use of language models from sequence embeddings. The CPP924 background limits interpretation of the labels. |
| [StackCPPred](../tools/stackcppred.md) · [Fu et al. (2020)](https://doi.org/10.1093/bioinformatics/btaa131) | Reports separate classification and efficiency experiments, including CPP924 classification. | Its historical dataset name “CPPsite3” predates the [modern database release](../datasets/cppsite.md). A matching name is insufficient to establish identity. |
| [CellPPD](../tools/cellppd.md) · [Gautam et al. (2013)](https://doi.org/10.1186/1479-5876-11-74) | The original sequence and motif study includes 708 CPPs and 708 random comparison sequences in the first dataset. | Its [classification and uptake partitions](../datasets/cellppd-sets.md) pose different questions. Low uptake and random background are distinct comparison classes. |

The [original CPP924 methods](https://doi.org/10.1186/s12864-017-4128-1)
describe randomly generated, length-matched negatives. This matters when
a later article calls the benchmark experimentally validated. A random
background sequence, a peptide annotated for a different function, an
unlabelled sequence and a measured negative under a given assay have
different evidential value. A high score against the first three cannot
establish specificity against the fourth.

[POSEIDON](../datasets/poseidon.md) provides an instructive contrast.
[Preto et al. (2024)](https://doi.org/10.1186/s13321-024-00810-7) report
2,371 uptake records for 1,315 distinct CPPs. The same peptide can recur
under different conditions. Their quantitative outcome depends on the
assay. Total fluorescence, cytosolic exposure and binding remain separate
observations.

## Implications for the PeptideMT plan

The [Chandramohan et al. supplement review](../../cpp_mdm2_supplement_2026_12_27.md)
identified 206 IDs with binding and four-hour NanoClick results, including
34 pairs with a limit. There are 202 distinct name strings among those
206 IDs. The [NanoClick assay](https://doi.org/10.1021/acschembio.0c00804)
concerns tagged material. Neither those counts nor the presence of a
molecular graph establishes correspondence to the intact unlabelled
molecule. **This review found no independent comparison on the same
MDM2 specimens that establishes the joint outcome.**

The following questions define a proposed order for the documentary review.

1. **What chemical information survived in each published comparison?**
   Start with CellPPD-Mod and CellPPDMod2, GraphCPP and SSEL-CPP. Contrast
   the structure and sequence studies of BChemRF-CPPred and ConvBoost-CPP.
   Record which reported examples actually preserve the modification and
   which studies give results separately for that chemical class.
2. **Which comparisons have independent data?** Resolve the CPP1708
   partitions and the pLM4CPPs and Bi-TEAM negative labels. Keep both
   DeepCPP identities distinct. The [PerseuCPP paper, Table 3](https://doi.org/10.1093/bioadv/vbaf213)
   distinguishes its original method, a CPP1708 refit and two PerseuESM
   language-model variants. D71 covers only the received resource.
3. **Which observations could contradict a classifier?** The microscopy
   results include selected failures. POSEIDON records assay context.
   Neither source supplies both outcomes for all the candidates in the
   [MDM2 question](../../design_pilot_plan_2026_12_26.md#which-molecule-does-the-prediction-describe).
   Keep measured negatives, missing observations and unsupported forms
   separate. A majority across related classifiers has no established
   biological interpretation here.

## Review scope and evidence

This focused narrative review used PubMed, PubMed Central, journal articles,
author-hosted papers and project documentation on 2026-12-27. Search terms
combined *cell-penetrating peptide prediction* with *graph*, *language model*,
*modified*, *cyclic*, *negative*, *imbalance*, *experimental validation* and
the names of tools and datasets. The tables cover CPP classification studies
with identifiable sources, plus separate context for quantitative uptake.
Generic permeability, subcellular localisation and binding-only studies
do not enter the classifier count. The review is selective.

The linked cards distinguish article, abstract, release description and
earlier local evidence. The paper comparisons have not been reproduced
here. No new provider, model run, benchmark, chemistry mapping, consensus
or scientific acceptance follows from catalogue inclusion.
