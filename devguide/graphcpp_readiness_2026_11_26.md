# GraphCPP documentary readiness review

**2026-11-26.** GraphCPP remains a candidate for graph-based CPP classification.
Defer a technical pilot until the executable model, its score contract and the
applicable reuse terms can be identified. Review one CPP2Vec classification
pipeline next. This is a portfolio recommendation for review.
[Portfolio proposal](cpp_catalogue_data_portfolio_proposal_2026_11_15.md) ·
[GraphCPP card](scientific_resources/tools/graphcpp.md) ·
[CPP2Vec card](scientific_resources/tools/cpp2vec.md).

## Input and scope

The frozen source at `628c4fb9b9fc345f37bc2844ea2ed63efef6eea8` has two
entry routes. The native FASTA route uses RDKit `MolFromFASTA` with the default
L-amino-acid convention. The SMILES route uses RDKit `MolFromSmiles` on explicit
molecular input. Both produce an atom/bond graph via DeepChem
`MolGraphConvFeaturizer(use_edges=True, use_chirality=True)`. The dashboard
adds a fingerprint when configured by `model/hparams.yaml`. The paper
describes a GraphSAGE model with topological torsion fingerprints.
[Frozen featurizer](https://github.com/attilaimre99/GraphCPP/blob/628c4fb9b9fc345f37bc2844ea2ed63efef6eea8/graphcpp/dataset.py) ·
[Original paper, §§2.2–2.3](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/bph.17388).

The graph representation could distinguish chemical views sharing a sequence
when their graphs and features differ. Coverage across terminal chemistry,
stereochemistry, cycles, ionization states and conjugates remains open. Record
the submitted view and represented chemical form per occurrence. MolSysMT
owns general molecular preparation. The provider owns its trained graph and
fingerprint transforms. PeptideMT owns input admissibility, result receiving
and interpretation for the CPP classification question.

## Checkpoint and output

The retained text of `dashboard.py`, `graphcpp/dataset.py` and `predict.yml`
matches the respective Git blob IDs and sizes in the untruncated frozen tree.
Historical source links identify that capture.

| Item | Evidence and disposition |
| --- | --- |
| Checkpoint requested by dashboard | `model/checkpoints/epoch=50-step=1173.ckpt` is absent from the frozen listing. |
| Checkpoint listed in tree | `model/checkpoints/epoch=22-step=69.ckpt`, 4,010,630 bytes, Git blob `1276a57d80dbf4756b64436c4e3b06009f06fc13`. The capture identifies the Git entry. Artifact bytes, SHA-256, trust and association with the dashboard, selected model or paper results remain unverified. |
| Model configuration | `model/hparams.yaml` and the model, Lightning, fingerprint and configuration modules are listed. The reviewed blobs do not establish which exact configuration belongs with either checkpoint or what the model's forward method returns. |
| Dashboard label | `Yes` when the scalar returned by the model is at least `0.5`, inclusive. |
| Dashboard display | `sigmoid(raw)` under `Probability`. The same raw cutoff maps to about `0.6224593312` on the display scale. This describes the captured code and leaves the intended model output domain and scientific decision threshold open. |
| Paper uncertainty | The paper describes repeated stochastic passes with MC dropout. The captured dashboard freezes the model in evaluation mode and takes a single score per graph. Preserve the protocol identity for each result. |

[Frozen dashboard and its label expression](https://github.com/attilaimre99/GraphCPP/blob/628c4fb9b9fc345f37bc2844ea2ed63efef6eea8/dashboard.py#L100-L111) ·
[Original paper, §2.9](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/bph.17388).

A future receiver should retain the reported score, transform, label, cutoff
scale and comparison rule alongside the applicable method, source and
artifact identities. Preserve parse failures and per-occurrence dispositions.
The displayed score can express the classification output as a percentage.
Biological probability calibration, uptake magnitude and delivery remain
separate evidence questions.

## Data provenance and reported evidence

CPP1708 is a pooled corpus of 854 CPP and 854 non-CPP labels. It includes
synthetic and cyclic peptides. The authors report sequence clustering for
natural peptides and molecular-weight stratification. CPPsite 1/2, CellPPD,
KELM and MLCPP 1/2 are among the documented source lineages. Shared ancestry
creates possible exposure when evaluating GraphCPP against those resources,
their derivatives or peers trained on the same collections. CPPsite3 also
includes historical records. Exact exposure in any of these comparisons
requires versioned sequence and chemical-entity mappings.
[Original paper, §2.1 and Figure 1](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/bph.17388) ·
[CPP data-resource review](cpp_dataset_resources_2026_11_15.md).

The paper reports MCC 0.5787 and ROC-AUC 0.8459 on its reserved CPP1708 test
partition (Table 2). Sections 2.1 and 2.10.1 give partition counts of 1,586,
122 and 121, which sum to 1,829 despite the stated total of 1,708 and
the stated 80/10/10 split. The source lists train, validation and test CSVs
plus an MLCPP2 independent CSV. Membership, actual counts, checkpoint exposure
and comparator-specific coverage are unverified. Keep the reported metrics
attributed to the paper. Resolve the discrepancy using exact split files and
provenance before attempting a comparison. The availability statement gives no
specific dataset DOI that was verified in this review. The supplementary
file contents remain unverified.
[Original paper, §§2.1, 2.8, 2.10.1 and Table 2](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/bph.17388) ·
[CPP1708 card](scientific_resources/datasets/cpp1708.md).

For subsequent scientific evaluation, retain how each negative was defined,
including the assay, specimen and detection limit where available. Treat
background and assumed labels according to their original definition. Resolve
exact matches, near neighbours and shared source membership against training
and model selection inputs before declaring a cohort independent.

## CPU route and reuse terms

The captured `predict.yml` pins Python 3.9.16, CPU PyTorch 1.13.1, RDKit
2023.09.5, DeepChem 2.7.1, Lightning 2.0.1.post0, PyG 2.3.0 and CPU extension
wheels for `torch_scatter` and `torch_sparse`. This provides a documented
historical CPU route. A metadata-only check in `MolI_dev@3.14` finds Python
3.14.10 and RDKit 2026.9.2. It finds no distribution metadata for PyTorch,
DeepChem, Lightning, PyG, `torch-scatter` or `torch-sparse`. A modern isolated
worker would require its own dependency and feature receiving. Any historical
interpreter route requires review under the existing environment policy.
The checkpoint's listed size describes the artifact entry. Disk footprint,
peak RAM and CPU time remain unmeasured.
[Frozen CPU recipe](https://github.com/attilaimre99/GraphCPP/blob/628c4fb9b9fc345f37bc2844ea2ed63efef6eea8/predict.yml).

The paper is CC BY-NC-ND 4.0. The retained GraphCPP repository metadata has a
null licence field and the untruncated tree contains no licence file. Code
adaptation, checkpoint use and distribution, and reuse of the exact dataset
release require their own terms review. The publisher links source and data
repositories. The availability statement and historical listings supply
discovery evidence.
[Publisher article and licence notice](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/bph.17388).

## Proposed route after review

1. Identify one permitted, immutable code/configuration/checkpoint combination.
   Establish the forward-output domain, positive class and native decision
   rule. Treat any decision-rule change as a separate scientific proposal.
2. If the route is identified and commissioned, first test the input/output
   contract model-free. Use invented occurrences to cover an explicit canonical
   sequence view, an explicit graph view and a rejected input. Check mapping and
   saved replay. Use artificial scalars below, at and above the captured cutoff
   to check raw/display/label preservation. Evaluate any later use of the native
   featurizer in an isolated CPU worker with recorded dependency versions.
3. Review exact-byte receiving, a safe loader and a separate bounded CPU
   qualification order. Define a small parity question and expected observations
   first. Leave scientific validation to a later work order with a verified
   cohort and exposure policy.

CPP2Vec offers complementary sequence embeddings and a better documented
starting point for identifying a classifier. The frozen snapshot
`49c8f058ca6d8b95b1fc005ad7d38fda281ed3df` lists a root licence, separate
Word2Vec and ML model directories and task-specific tutorial notebooks.
The paper documents classification, uptake efficiency and PMO delivery as
distinct tasks. Audit one CPP classification chain for tokenization, embedding,
estimator, class order, artifact terms and CPU/modern Python compatibility.
[CPP2Vec card](scientific_resources/tools/cpp2vec.md) ·
[CPP2Vec paper](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014118).

The review used frozen metadata, source text and documentary references.
Model files acquired or loaded, native predictions, training and GPU use were
all zero. [C1](cpp_C1_2026_11_15.md) retains its exact LightCPPgen and PerseuCPP
evidence and spent ledgers. Any future integration uses the existing configured
assessment boundary and an optional provider adapter.
