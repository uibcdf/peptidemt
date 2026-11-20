# PerseuCPP: static artifact, publication and label provenance

Status: **first documentary continuation delivered; provenance remains partial**,
2026-11-15 local date. Existing owner:
[PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[D71 experimental acceptance](perseucpp_experimental_acceptance_2026_11_15.md) ·
[Source/status record](evidence/perseucpp_provenance_review_2026_11_15.json) ·
[Original scientific-use review](perseucpp_scientific_use_review_2026_11_15.md).

## Question and scope

After accepting experimental CPP supporting evidence with auxiliary efficiency,
the investigator directs continuing. This step asks which links between the
received artifact, native source, published feature lists, study metrics and
efficiency labels can be established **without new model execution**.

Six small text tables/records are received at pinned commit
[`e838b63`](https://github.com/goalmeida05/PERSEU/tree/e838b63fdb8125ac155048e75ef7df00b03e059b/PERFORMANCE),
with original Git-blob and independent SHA-256 checks. Existing D67 static model
feature tokens and D68 qualified source are reused. AST/literal/CSV inspection
imports no provider, reconstructs no serialized object, computes no peptide
features and repeats no scientific benchmark. Dataset directory metadata is
read; dataset/sequence-prediction contents and additional model bytes are not
acquired. Detailed snapshots and identities stay in the ignored receipt.

## Correspondence now established

| Relationship | Observed fact | Meaning and limit |
| --- | --- | --- |
| Root CPP artifact ↔ native `top_features` | All 546 names match in exact order after removing sequence/label fields. | Existing source/model agreement is retained. It does not establish physical feature correctness. |
| Root CPP artifact ↔ [classification importance table](https://github.com/goalmeida05/PERSEU/blob/e838b63fdb8125ac155048e75ef7df00b03e059b/PERFORMANCE/Classification/all-features.csv) | The table contains 546 names, exactly equal in order to the received artifact list. | The 546-feature candidate is coherent with this pinned repository record. The published 522-feature variant remains unmapped. |
| Root efficiency artifact ↔ [efficiency importance table](https://github.com/goalmeida05/PERSEU/blob/e838b63fdb8125ac155048e75ef7df00b03e059b/PERFORMANCE/Efficiency/all-features.csv) | Both contain the same five elemental features; ranked table order differs from model input order. | Ranking order must not replace trained input order. Importance values are owner-provided records, not recomputed measurements. |
| Root efficiency artifact ↔ performance-folder copy | Both paths list Git blob `c0d38ba40272950f4d6913fc147ebb6049160ebd`. | Exact Git content identity is established from pinned metadata, without another artifact download/load. It does not identify a benchmark run. |
| Native training helper ↔ root artifacts | The helper evaluates a supplied feature subset with repeated 10×10 KFold, fits all supplied data and saves `Your-New-Model.pkl`. | This is a possible source recipe, not a received build/provenance record for either root artifact. No training executes. |

The efficiency model order remains C/H/N/O/S; its importance table is ranked
O/S/N/H/C. This difference is expected for a ranked table and is not an order bug
in the received inference route, which uses the model's own ordered names.

The new classifier match narrows the uncertainty: the artifact and its pinned
repository describe the same 546-column candidate. The unresolved link is to
the final paper's 522-feature main configuration. Extra columns are not removed,
variants substituted or benchmark claims transferred by assumption.

## Repository metrics are distinct source records

The following are scalar records published in the upstream repository, **not
new local performance measurements**:

| Pinned repository record | Recorded accuracy | Recorded recall | Recorded specificity | Recorded AUC |
| --- | --- | --- | --- | --- |
| [CPP924 classification CSV](https://github.com/goalmeida05/PERSEU/blob/e838b63fdb8125ac155048e75ef7df00b03e059b/PERFORMANCE/Classification/performance-resultado_final-cpp924.csv) | 0.964497 | 0.934211 | 0.989247 | 0.994482 |
| [MLCPP classification CSV](https://github.com/goalmeida05/PERSEU/blob/e838b63fdb8125ac155048e75ef7df00b03e059b/PERFORMANCE/Classification/performance-resultado_final-mlcpp.csv) | 0.985418 | 0.870968 | 0.990323 | 0.976463 |
| [Efficiency CSV](https://github.com/goalmeida05/PERSEU/blob/e838b63fdb8125ac155048e75ef7df00b03e059b/PERFORMANCE/Efficiency/EFFICIENCY-performance-results.csv) | 0.645161 | 0.608696 | 0.750000 | 0.692935 |

Values are rounded here; original cells and exact files remain private source
snapshots. These records differ from the corresponding final-paper tables.
The [efficiency CV text](https://github.com/goalmeida05/PERSEU/blob/e838b63fdb8125ac155048e75ef7df00b03e059b/PERFORMANCE/Efficiency/cross_validation_scores.txt)
also records test accuracy 0.6121 and test AUC 0.6926, with its own reported
dispersion. A CV summary, independent evaluation and paper table are different
records; proximity of one AUC does not establish shared inputs/model/run identity.

Differences could reflect variants, filtering, splits or other revisions; their
cause is **unknown**. No discrepancy is diagnosed as corruption, no denominator
is reverse-engineered into a received cohort and no source record is selected
as the authoritative performance of our accepted artifact without a run manifest.
The accepted experimental resource still inherits none of these metrics.

## Supplementary text and efficiency labels

The full final article received in the previous review remains available with
its original SHA-256. The official Europe PMC supplementary-archive endpoint is
not rendered by the web tool. Two bounded direct attempts time out during read:
the original 20-second socket bound and one diagnosed retry at 45 seconds, with
the same 8 MiB byte cap. Both failures are retained. The alternative public
Europe PMC PDF URL is also unavailable through the web tool. No archive/PDF is
received, extracted or claimed read; no new parser/engine is installed.

The pinned `Datasets/Second-layer` listing shows a `training.csv` file of
1,048,848 bytes. Only metadata is inspected. Its contents, label distribution,
chemical identities and assay provenance are not inferred from its name/size.
The ordinary native training helper labels supplied positive/negative sets 1/0;
that alone does not establish the root efficiency artifact's High/Low assay map.

The following therefore remain unknown at record level: original experimental
reference/control, High/Low definition, treatment of intermediate measurements,
cell type, concentration/exposure, cargo/label chemistry, assay readout and
aggregation/exclusion rules. Native High/Low transport is implemented, but an
experimental endpoint correspondence is not qualified by this inspection.

## Disposition and next useful evidence

D71's accepted experimental use remains exactly as adopted. The new source
matches improve provenance without upgrading efficiency, inheriting benchmark
metrics or erasing the known descriptor/chemistry/runtime limitations. No new
scientific decision is inferred from the failed SI lookup.

A sanitized upstream question draft is retained locally, refining the earlier
D65 questions: identify the root artifact versus the published 522-feature
variant, the relevant source/features/run manifest, intended normalization/header
conventions, efficiency assay map and separate permissions. It contains no
private native outputs or host inventory. No author contact or upstream issue
is published; external-publication authority and current issue inspection still
precede any future post. No exhaustive upstream issue-absence claim is made.

Further useful documentary evidence is the actual SI and the artifact/label
provenance map, rather than repeating the successful D70 controls. A first
scientific-use panel can be prepared as a separate concrete question with
explicit assay/chemistry/overlap conditions. It is not selected or executed by
this static step. Source/weights/environments/accepted science and spent ledgers
remain intact; all new model/feature/prediction/training/GPU counts are zero.
