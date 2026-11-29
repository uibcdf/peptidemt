# PeptideMT restart checkpoint — 2026-11-28

Start here after the November 28 source handoff. The [design guide](README.md),
[decision history](decisions.md), [scientific catalogue](scientific_resources/README.md)
and [issue identity map](ISSUE_TRACKING.md) provide the detailed work records.
The [November 20 checkpoint](restart_checkpoint_2026_11_20.md) preserves
migration and retirement evidence.

## Resume the checkout

Use the private [PeptideMT Forgejo repository](https://git.uibcdf.org/MolI/peptidemt)
and operator profile **`MolI_dev@3.14`**. Verify the interpreter and editable
import origin. This machine uses Python 3.14.10 with PeptideMT editable from
this checkout. Check the actual local and remote heads before changing files.
The ignored `local_data/DEVELOPMENT_CONTEXT.json` and
`local_data/RESTART_CHECKPOINT_2026_11_28.json` identify local custody.
GitHub access remains paused. OpenCASTp remains a global-profile gap.

The incoming Forgejo head `688299f` includes the accepted P2/P3 merge and
contributor guide updates. The handoff carries the development overlay and
integrates those upstream changes. Use the local handoff receipt for
exact source and test identities. Retain historical worktrees, original
receipts, environment snapshots, raw captures, weights and experimental
data in private custody. The tracked tree carries curated evidence,
source code and tests.

## Handoff validation

On Linux x86_64 with Python 3.14.10, 105 focused tests passed. They cover
the CPP2Vec adapter and synthetic contract, peptide evidence reader and
ingestion/refresh tools, Interface P1/P2/P3 and the reporting protocol.
The 13 warnings are expected negative controls. Ruff lint and format,
the generated index and relative file destinations also passed.
This check set used no learned artifacts or scientific calls.

The full manual suite awaits the coordinated Ixtlilton turn. This source
handoff uses an explicit skip marker to hold the inherited hosted
workflows during the current pause. The marker applies to this handoff.
Recovery follows the interim manual policy and the Forgejo CI transition
record below. Installed-package, multi-interpreter and release gates
remain pending.

## Work received

| Front | State |
| --- | --- |
| Catalogue and continuity | The catalogue lives under `devguide/scientific_resources/`. Interim issue summaries preserve part of the inaccessible history. Exact issue reconciliation awaits account recovery. [Catalogue provenance](scientific_resources/provenance.md) · [Issue recovery](interim_issue_recovery_plan_2026_11_23.md). |
| Peptide evidence reader | Reader, maintainer ingestion and refresh tools, documentation and invented-data tests are available. Local multisource receiving and exact replay are recorded. The separate CPPsite3-only ZIP was rebuilt and checked with the installed reader. Distribution terms, attribution and the delivery route await review. [Reader and integration](peptide_evidence_public_api_proposal_2026_11_24.md) · [Distribution](peptide_evidence_distribution.md). |
| D52 and BindingMT | P2, P3, both P1 exchanges and the independent K/N pre-provider exchange have finite joint acceptance. The full 1YCR chemistry and effective provider operations remain separate owner work. [Exchanges](d52_bindingmt_consumer_case_disposition_2026_11_24.md) · [Demonstrator](target_directed_demonstrator.md). |
| CPP predictors | D60 LightCPPgen, D71 PerseuCPP and the exact D73 May CPP2Vec route are exploratory sequence-level resources. C1, Sanders, BaggingCPP and Chu have completed case ledgers. Chu yielded concordance in 1/6, 2/6 and 5/6 contrasts for those three methods, with exact saved replay. Independent classification and calibration remain open. [D73 and BaggingCPP](cpp2vec_experimental_acceptance_2026_11_27.md) · [Chu case](cpp_chu_u2os_pilot_2026_11_28.md). |
| Other received science | Keep exact Macrel, HydrAMP, T0 and T1a acceptances and original ledgers. GraphCPP awaits artifact, reuse and score-contract review. [Decisions](decisions.md) · [GraphCPP](graphcpp_readiness_2026_11_26.md). |

## Next work

1. Recover the primary Lundberg–Langel assay crosswalk for the two
   CPP-labelled and two negative-labelled fragments that survived the
   received reference screen. Confirm chemistry, matched conditions
   and evidence for the negative descriptions. Resolve the missing PL1
   identity and the APH-1 sequence/name discrepancy before proposing a
   new finite case. Continue seeking matched observations across
   multiple sequence families for independent validation.
   [Source lineage](scientific_resources/datasets/stalmans-cp-response.md).
2. Review the distribution of the CPPsite3-only evidence bundle on its
   own terms before any deposit or integration into a package.
   [Distribution assessment](peptide_evidence_distribution.md).
3. Resume the D52 molecular and provider fronts with their owners when
   the required public capabilities are received. Keep the independent
   K/N contracts and C15 scope. HADDOCK3 and Boltz-2 remain proposals.
   [D52 work](target_directed_demonstrator.md).

Select local technical checks for the affected source. The full interim
manual suite has a separately coordinated Ixtlilton turn. Record the
tested head, environment and results in the owning record. Hosted CI
and release gates retain their own evidence requirements. This handoff
is private source continuity. [Interim MolI validation policy](https://git.uibcdf.org/MolI/MolI/src/branch/main/devguide/policies/interim_linux_validation_and_conda.md) ·
[Site coordination](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1) ·
[Forgejo CI transition](https://git.uibcdf.org/MolI/MolI-git/issues/9).
