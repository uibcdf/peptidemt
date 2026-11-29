# Restart checkpoint — Forgejo pause, 2026-11-20

For current development, start with the [November 28 restart checkpoint](restart_checkpoint_2026_11_28.md).

**Resumed on 2026-11-23.** The investigator directed resuming the local
catalogue phase and approved migrating the Discussions material into
`scientific_resources/`. The catalogue holds the curated cards, local indexes
and historical identity map. This checkpoint records the previous pause,
source baseline and local custody. GitHub access remains prohibited.
[Current scientific catalogue](scientific_resources/README.md).

**Later investigator-authorized custody maintenance — 2026-11-20:** The redundant
old reception clone has now been removed after clean-tree/ref checks and fresh
verification of its 126 private files against the received copies. This explicit
instruction supersedes the old-clone preservation/retirement hold below; those
paragraphs describe the initial checkpoint state. The current checkout and
separate historical scientific worktrees/qualified workers remain intact. The
legacy `molsyssuite@uibcdf_3.14` profile is no longer used for development; its
prefix itself is not removed. `MolI_dev@3.14` still imports this checkout and
passes `pip check` after retirement.
[Sanitized retirement record](evidence/old_reception_retirement_2026_11_20.json).

The migration archive survives at its received location with **one remaining
hard link**. Its bytes, checksum, manifests, bundles, native logs/receipts and
required data are retained. Five disposable historical pytest input files,
four fixture aliases and their scratch directories were also removed from the
received metadata copy. The old previous-development receiving alias is left
unchanged and is now a retired/dangling historical reference; consult the new
private relocation record and the current checkout's receiving alias instead.
No native receipt or exact other worker prefix is rewritten. The deletion saves
approximately 132 MiB, not the shared archive's apparent 9.6 GB.

This is custody maintenance during the pause, not a scientific/development
resumption. The documentation-only follow-up re-evaluates and defers inherited
GitHub-dependent/publication CI for this operation, under Forgejo issue #6;
it does not extend a routine skip or waive gates. The original `13ef2f7` source
checkpoint and its test evidence remain unchanged. The updated source identity
and local retirement receipt are in the current ignored pause/context locators.


Status: **paused at investigator request after checkpoint closure**. This is the
first reading for the next session. The investigator requests a reviewable
checkpoint, received private material, safe old-cache cleanup and a clean local
clone whose authorized source changes are committed and pushed to **private
Forgejo**. Closing those tasks is authorized; further scientific, provider or
catalogue work waits for explicit resumption. GitHub remains unavailable and
must not be contacted. Account recovery is not a prerequisite for later authorized
internal Forgejo development.

Owner: [Forgejo MolI/peptidemt#6](https://git.uibcdf.org/MolI/peptidemt/issues/6).
[Sanitized closure record](evidence/restart_checkpoint_2026_11_20.json) ·
[continuity receiving](forgejo_continuity_2026_11_19.md) ·
[historical November 15 checkpoint](restart_checkpoint_2026_11_15.md) ·
[issue identity map](ISSUE_TRACKING.md).

## Entry point and source identity

Continue in this Forgejo clone using **`MolI_dev@3.14`**. PeptideMT is installed
editable from this checkout. Shells may inherit an older profile: verify the
interpreter and editable import origin before running checks. The current
machine's exact paths, pause receipt, source commit and verified Forgejo identity
are in ignored **`local_data/PAUSE_CHECKPOINT_2026_11_20.json`** and
**`local_data/DEVELOPMENT_CONTEXT.json`**. Their paths are local locators, not
portable worker/runtime qualifications or public inventories.

Read root `AGENTS.md`, the local reporting protocol, governance and decisions,
then the sibling `../MolI-git/MOLI_GIT_GUIDE.md`. Use full Forgejo URLs for new
internal work. Historical GitHub numbers and URLs retain their original meaning;
neither their existence nor this source push authorizes a GitHub access probe.

The source checkpoint preserves the 200-file paused development overlay on top
of Forgejo base `6d633d9c83f72f9c7481b3b0e24f49048ac9fdf8`, with operational
receiving and pause documentation. The old reception and scientific source bases
at `359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e` remain historical. The source
publication is a **backup/development checkpoint**, not a release, a new accepted
scientific bundle or permission to replace exact qualified workers with main.
The final source SHA is recorded outside this self-referential document, in the
private pause locator and native Forgejo issue comment. Check it against local
HEAD and the server before updating anything; preserve concurrent changes.

## Files, local custody and the old clone

All required old reception private regular files have matching received content:
126 files, verified by SHA-256/size or by shared ZIP inode/size. The active
development private tree was also received with complete checksum comparison.
The current working alias **`local_data/destination-receiving` now points to the
received metadata directory inside this checkout**. Its previous target and
the new relative target are in a new relocation record; no historical receipt
is rewritten. The old original alias and copied historical pytest aliases retain
their old meanings. They are not newly relocated runtime dependencies.

The migration ZIP/checksum, metadata/manifests, bundles, source overlays, native
receipts, models and worker evidence remain ignored/private. The ZIP has two
same-filesystem hard links to one immutable file; neither alias may be edited.
This is not an independent physical backup, and removing one archive name would
not release its allocation. Original historical worktrees and exact executable
prefixes on the separate historical volume remain required for their qualified
native uses. Copied environments are evidence, not newly runnable relocations.
The active development checkout therefore has the received material but is not
a self-contained replacement for that separate custody.

**Only source, tests and maintained sanitized documentation/evidence go to
Forgejo.** No private inventory, native H4 record, model/data attachment or
credential is added. A clean `git status` says nothing about ignored-data backup;
keep local custody and its hash manifests available when moving machines.

The investigator-authorized safe cleanup removed five ignored cache files and
three empty directories from the old clone, about **40 KiB**. Its code, Git
metadata, original receipts, archive and historical aliases remain intentionally
preserved. This is not a full old-clone retirement. Do not infer that every
duplicate is deletable or remove that clone wholesale; remaining historical
references and the original-preservation instruction still apply.

## Engineering evidence and honest limits

The current operator profile is Python **3.14.10**, with the editable import
verified at this checkout and `pip check` reporting no broken requirements.
The complete default source test selection passes: **460 passed**, zero
failures/errors/skips, with four retained controlled-warning observations.
The first attempt exceeded a directory-output guard because artificial
interpreter fixtures count followed aliases; a subsequent attempt passed
458 tests and exposed two fixture/outer-affinity mismatches. The final
serial run admits CPUs 0/1, one numerical thread and the original bounded
RAM reserve/RSS stop; it passes all 460 without changing project code.
Ruff, format, reporting index, relative-link/JSON/whitespace and staged
privacy checks are recorded in the closure receipt. These are local
source/controlled integration checks, not the multi-interpreter CI or
scientific acceptance gates. Original received Python source/test bytes
and historical evidence remain unchanged. The installed version metadata
still names the previous base; no version bump, reinstall or release is
performed by this source checkpoint.

All checks are model-free. No accepted learned campaign, feature/model
evaluation, calibration, molecular preparation, training, GPU use, engine
installation or model/PCA/weight loading is repeated. Original scientific
acceptances and spent allowances remain unchanged. Check-script failures and
diagnosed resource-profile retries are retained; they are not relabeled as
successful earlier runs.

Forgejo publication uses the authorized internal direct-push route, with the
origin/private repository and absence of push mirrors checked before publishing.
This one backup checkpoint carries `[skip ci]` to prevent the retained
GitHub-dependent/publication workflows from starting while GitHub interaction
is prohibited. Forgejo's native prior-run inventory shows the inherited
workflows are recognized; their previous failure/cancellation is preserved,
not repaired or relabeled by this source publication. This bounded exception
belongs to issue #6 and expires on explicit resumption or before any later
integration/release requiring those gates. Do not carry the skip into routine
pushes automatically. Existing workflow pins are retained. Required hosted
matrices, installed-artifact gates and scientific deferrals are **not certified
by local tests or by a successful push**. The native Forgejo Actions observation,
missing evidence and recovery route are recorded in issue #6 and the local
closure receipt. Before a later integration/release requiring those gates,
complete them through an authorized CI route; do not waive them silently.

OpenCASTp remains pending for the global profile. It is not needed for the
examined source/saved-data checks or documentary catalogue reconciliation.

## Preserved science and next authorized work

D35/M1–M8, exact Macrel/HydrAMP acceptances, finite MDM2 T0/T1a receiving and
D52 preparation contracts are unchanged. HydrAMP technical candidates and
historical comparisons retain their limits; no new useful-optimization or bundle
acceptance follows. D60 LightCPPgen and D71 PerseuCPP remain experimental
canonical-sequence CPP resources. Their percentages are native model-assigned
scores, not established biological calibration, quantitative uptake, affinity
or physicochemical measurements. Conditional efficiency remains auxiliary.
D72 C1 is complete; its three artifact-file loads and seven sequence-stage
evaluations are spent, with two older LightCPP observations reused. There is no
new inference allowance here.

The family-extensible API direction supports peptide functions beyond AMP/CPP;
those pilots do not define a closed family list. Typed physical quantities,
residue outputs, new selectors/consensus and further provider/model adoption
retain their own review. The CPP data review preserves chemistry/assay gaps,
known training overlap and the unresolved LightCPP label/header discrepancy.
No independent benchmark, calibration or training cohort has been adopted.

The investigator-selected sequence remains:

1. **Catalogue first:** resume local reconciliation of the sealed 123-resource
   inventory (77 tools/workflows, 46 datasets/benchmarks), including the retained
   50 Discussion texts and three comments. The catalogue is not complete remotely.
   Decide its Forgejo presentation before publishing or converting historical
   Discussions. Preserve native IDs, partial write/label outcomes, attribution
   and the original final-readback gap; do not replay the old publisher.
2. **Discuss the multi-family peptide evidence database** after catalogue work;
   no schema, ingestion API or implementation is yet accepted.
3. **Then review additional CPP predictors**; the requested four to six additions
   are not an open installation, training or inference commission.

MDM2/1YCR molecular completion still belongs to the MolSysMT team. BindingMT owns
binding-site/interface contracts and provider integration; TopoMT retains
topography. HADDOCK3/Boltz-2 are not executed by this checkpoint. Missing historical
GitHub issues/comments remain pending and must not be fabricated from summaries.

On explicit resumption, verify this checkpoint's Git identity, private locators,
current operator environment and shared-host pressure. Then continue the local
catalogue reconciliation. No model execution or new scientific decision resumes
automatically because the checkpoint has been pushed.
