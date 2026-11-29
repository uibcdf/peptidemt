# Catalogue, peptide evidence search and CPP portfolio: proposal assessment

**Current Forgejo continuation — 2026-11-19:** The investigators resume local development in the Forgejo checkout using `MolI_dev@3.14`. Read [continuity receiving](forgejo_continuity_2026_11_19.md) and the [issue identity map](ISSUE_TRACKING.md) first. GitHub remains unavailable and must not be contacted. The November 15 pause and old paths below are historical; exact scientific acceptances, original workers, receipts and spent allowances are preserved. Catalogue first, database discussion next, then additional predictors remains the investigator-selected order.

Status: **investigator proposals assessed for discussion**, 2026-11-15 local
date. Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Source/status record](evidence/cpp_catalogue_data_portfolio_review_2026_11_15.json)
· [dataset investigation](cpp_dataset_resources_2026_11_15.md)
· [existing catalogue](tools_catalog.md)
· [CPP portfolio review](cpp_ml_portfolio_review_2026_11_13.md).

The investigators ask to assess (1) a comprehensive documentary Discussions
catalogue, (2) an incorporated searchable peptide database across supported
functional families, and (3) four to six additional CPP predictors. This review
supports the directions with the distinctions below. It does not approve a data
architecture/schema/API, a named model, publication, installation, inference,
calibration or training. D60/D71/D72, completed C1 and spent ledgers are unchanged.

## 1. Documentary resource catalogue

**Recommendation: high priority; extend the accepted organization.** The existing
[catalogue policy](tools_catalog.md#accepted-structure-and-resource-ownership)
already separates Models and Tools, Datasets and Benchmarks, and Literature and
Resources. Keep one resource identity and cross-link families, tools, their
training/evaluation datasets and primary articles. Search for existing threads
before creating another; versions and follow-up observations usually belong in
the existing resource conversation. A short discovery entry can record unknowns
without pretending to be a completed integration audit.

The maintained inventory should cover all resources discovered in the reviewed
surveys, including inaccessible, deferred or unsuitable candidates. Coverage
means a traceable record and disposition, not identical implementation effort.
CPPsite3 already has discussion #27; LightCPPgen #22, MLCPP2 #23, pLM4CPPs #24 and
CPPpred-En #25 also have recorded identities. These are historical publication
records, not a fresh live inventory or permission to rewrite their bodies.

For each tool, recommend purpose/native endpoint, supported input chemistry,
outputs, original article, versioned code/weights, terms, runtime/access route,
known resources and actual qualification state. Link the exact training,
selection, calibration and test sources when known; unknown ancestry stays
unknown. Dataset records should explain record/sequence/entity counts, assay and
chemistry coverage, measured versus assumed negatives, versions, partitions,
access/terms, conflicts and provider reuse. Tool-to-dataset relations are
many-to-many; reused data is not a new independent dataset for each predictor.

Discussions provides discovery and deliberation; versioned devguide records
provide maintained scientific state. Concrete integration/defects retain owning
issues. Detailed host inventory, raw native receipts, private material and
restricted corpora are excluded from public cards. A later publication batch
needs a concrete deduplicated set and the applicable publication authority.
No Discussions write or fresh remote completeness count occurs in this review.

## 2. Searchable peptide evidence resource

The [November 24 query proposal](peptide_evidence_database_proposal_2026_11_24.md)
records the agreed first-release scope and two worked responses for review.
The assessment below retains its original design reasoning.

**Recommendation: useful product capability; design a small optional evidence
index first.** A sequence query should retrieve source memberships and reported
observations across families. It must not imply one authoritative property row
per sequence, a universal positive/negative label or biological agreement across
conditions. Existing [D17–D20 functional semantics](functional_families.md) and
[common assessment receiving](common_assessment_receiving_implementation_2026_11_12.md)
are relevant constraints, not an already implemented database contract.

Recommend an optional local versioned index with source-specific receiving and
explicit refresh. Some sources may remain linked/queried references and others
locally cached snapshots, according to access, licence and reproducibility.
Do not bundle all literature corpora/embeddings into every PeptideMT installation
or require a continuously available central server. Storage technology, exact
public classes and APIs remain open; a small embedded store is a candidate, not
an adopted architectural decision. An index alone is not a training-ready corpus.

The minimum scientific distinctions to discuss are:

- Sequence identity versus complete chemical entity: termini, modifications,
  chirality, cyclization, conjugates/cargo and unresolved chemistry. Sequence
  matches can return several entities; they do not establish chemical identity.
- Immutable source record/version/accession versus an assertion extracted from
  it. Membership in three derivative databases does not create three experiments.
- Experimental observation versus database annotation, derived label or model
  prediction. Preserve quantitative values/units, censored/missing outcomes and
  model/source identities in their appropriate records.
- Functional annotations as nonexclusive, extensible associations with context;
  absence of a CPP/AMP/other annotation means unknown evidence, not inactivity.
- Assay/cell/organism, concentration/time, cargo and detection criteria. Preserve
  contradictory/context-dependent observations and original wording.
- Training/selection/calibration/test exposure and duplicate/homology/source
  groups. Search results do not establish an independent evaluation cohort.
- Dataset-specific terms, distribution limits, provenance and explicit updates;
  refreshing a source must not silently change a saved scientific case.

Exact sequence search and filters by source/function/chemistry/context are the
first useful question. Similarity and chemical/substructure searches are later
operations with different meanings and provider requirements. Do not silently
uppercase/project modified material into a canonical molecule. A concrete
conceptual test should include one sequence with different terminal chemistry,
two conditions with conflicting outcomes, a CPP/AMP multifunctional entry,
duplicate derivative source records and an unannotated function. These are
proposed design examples, not commissioned implementation tests or an adopted
schema.

PeptideMT owns peptide-function evidence interpretation, scientific mappings and
the investigator-facing search/orchestration. MolSysMT owns reusable molecular
representation, identity/preparation and chemical interoperability; reuse its
actual contracts and report gaps. Portable result attribution and quantities
retain Ackredit/Recorda/PyUnitWizard ownership as applicable. A new general data
infrastructure or suite-wide contract would require owner review; neither a new
component nor a universal AI manager follows from this proposal.

## 3. Four to six additional CPP predictors

**Recommendation: support the portfolio goal, with staged admission and
complementarity as the criterion.** With LightCPPgen and PerseuCPP already
accepted for limited experimental use, the new request implies approximately
six to eight total, rather than the earlier six-total planning basket. This is
a requested planning scale, not acceptance of six named additions. No majority
vote, average probability or automatic selection/optimization objective follows.
Scores are model-assigned evidence; experimental calibration and quantitative
uptake/delivery are distinct questions.

| Candidate | Contribution | Recommended preparation / unresolved condition |
| --- | --- | --- |
| **GraphCPP** | Graph/SMILES representation, complementary to canonical sequence descriptors. | First-priority documentary readiness. The received source review has a CPU recipe but checkpoint/dashboard and score/threshold questions remain. Retained chemistry and applicability to modified peptides need evidence; no general full-chemistry qualification follows. |
| **CPP2Vec** | Word2Vec representations with task-specific classification, uptake and PMO-delivery models. | First-priority documentary readiness alongside GraphCPP, executed sequentially if commissioned. Current repository lists pretrained ML/Word2Vec directories and notebooks. Receive one exact classification pipeline first; artifacts, preprocessing, terms and Python 3.14 compatibility are unqualified. Other heads remain separate tasks. |
| **pLM4CPPs** | Protein-language-model embeddings with CPP classification. | Conditional candidate. Resolve native scaler/batching and pooling/padding, one exact embedding/scaler/CNN chain and usable artifacts. Existing issues #1/#2 are still open; their reports do not establish one shared cause. |
| **CPPpred-En** | Conventional plus several PLM feature streams and an ensemble. | Later conditional candidate. Arbitrary-sequence feature/scale/order/ensemble closure, artifacts/terms and complete resources remain unreceived. Shared training data and additional complexity reduce its value as the next integration. |
| **MLCPP2.0** | Explicit CPP classification followed by conditional high/low uptake. | Reserve/reference candidate until a reproducible permitted inference route is established. Actual downloadable datasets do not supply an executable model distribution. No sequences are submitted to its service. |
| **PractiCPP** | Explicit treatment of severe imbalance with ESM2/Morgan representations. | Reserve/research candidate. Current README describes feature preparation and training; the inspected root supplies no ready inference checkpoint. Locate and receive an exact pretrained route before considering adoption; training is separate work. |

CellPPD can also be a useful historical SVM/motif baseline if it adds a
recoverable inference contract; its accessible datasets do not themselves
qualify an executable provider. StackCPPred remains another historical lead,
with the earlier mixed MATLAB/Python and missing-ready-artifact questions.
Alternative methods stay in the catalogue even if not selected for integration.

The main four above are a provisional investigation list, not a promise that
each can or should be adopted. GraphCPP and CPP2Vec currently offer the clearest
complementary next questions. Select later additions using demonstrated usable
artifacts, supported chemistry/endpoints, reproducibility, data exposure, terms,
measured operational cost and scientific utility. Six correlated programs do not
create six independent biological votes. Do not rank tools by headline paper
accuracy across different datasets.

The existing D54/D61 common result/configured-method boundary should support
individual optional adapters. Keep native descriptors, embedding/scaling and
trained preprocessing with their provider; do not duplicate generic chemistry
in PeptideMT or eagerly install all engines. Whether to modernize a provider
fork or keep an isolated compatible worker needs source-level review; the named
Python 3.14 operator is not evidence that every external model already supports
that minor. No framework or GPU fit is inferred here.

## Order proposed for discussion

**2026-11-26 follow-up.** The [GraphCPP audit](graphcpp_readiness_2026_11_26.md)
defers a technical pilot pending checkpoint identity, score semantics and
terms. The [CPP2Vec audit](cpp2vec_readiness_2026_11_26.md) proposes passive
receiving for the historical classification pair from one versioned deposit.
Its later tutorial and other tasks remain separate.

The historical CPP2Vec classification pair subsequently passed
[finite CPU transport and replay](cpp2vec_readiness_2026_11_26.md#executed-first-cpu-inference-pilot).
The [optional adapter proposal](cpp2vec_adapter_proposal_2026_11_26.md)
defines a model-free integration candidate and keeps installed-worker parity
and scientific use open for review.

First reconcile the existing resource inventory with the reviewed database and
tool records, preparing a bounded catalogue update. In parallel at the design
level, agree a small cross-family evidence-search use case and its scientific
identity/context obligations. Then prepare one finite source/artifact/terms
readiness order for GraphCPP, followed by CPP2Vec or the reverse if its exact
pipeline is more recoverable. Data-only controls, isolated technical receiving,
finite native qualification and scientific acceptance remain distinct stages.
Use the negative-data dossier discussion before defining further discrimination
tests; no cohort or model execution is commissioned by this sequence.

Future calibration/retraining must protect training/selection/calibration/final
test roles, account for deployment prevalence and experimental label quality,
and retain original accepted models beside new candidates. More catalogue
entries or fitting on assumed negatives does not establish improved accuracy.

## Sources and evidence limits

Primary implementation/documentation read again for this assessment:
[GraphCPP](https://github.com/attilaimre99/GraphCPP/tree/628c4fb9b9fc345f37bc2844ea2ed63efef6eea8),
[CPP2Vec](https://github.com/SSvolou/CPP2Vec/tree/49c8f058ca6d8b95b1fc005ad7d38fda281ed3df)
and its [original paper](https://doi.org/10.1371/journal.pcbi.1014118),
[pLM4CPPs](https://github.com/drkumarnandan/pLM4CPPs),
[issue 1 and its comment](https://github.com/drkumarnandan/pLM4CPPs/issues/1),
[issue 2](https://github.com/drkumarnandan/pLM4CPPs/issues/2),
[CPPpred-En](https://github.com/YE-MJ/CPPpred-En),
[PractiCPP README](https://github.com/kexin21/PractiCPP/blob/main/readme.md),
[CellPPD](https://github.com/raghavagps/CellPPD) and
[MLCPP2 official output help](https://balalab-skku.org/mlcpp2/help/).
Exact retrieved README blobs and metadata are retained privately. CPP2Vec model
directory listings are metadata only; no model or embedding bytes are acquired.
An initial case-mismatched directory/README request and a comment-parameter
validation error are corrected using the actual listings/schema; these are not
provider defects or runtime failures.

The current canonical guide blob `69704d02047b9126505884e11e18756cd47d1525`
is read against the prior reviewed guide; its added MolSysSketcher ownership and
TypeScript index do not change this documentation-only Python/domain review.
No synchronized guide or policy pin is edited; #61/#201 adoption remains separate.
Detailed host/source/control records stay in ignored local custody. No model,
feature, metric, calibration, training or GPU operation, source/runtime change,
installation, remote publication/contact, commit/push or release occurs.
