# Interim recovery of PeptideMT issue context

**Study and proposed pilot, 2026-11-23.** The investigator requested a plan for
using the retained LMMV material while access to GitHub remains restricted.
The goal is to restore enough context to navigate active work in private
Forgejo, with a path to reconcile against the original records later. The
destination and text of any historical copies are proposals for review.
[Issue inventory](ISSUE_TRACKING.md) ·
[Forgejo continuity issue](https://git.uibcdf.org/MolI/peptidemt/issues/6) ·
[MolI-git recovery procedure](https://git.uibcdf.org/MolI/MolI-git/src/branch/main/devguide/migracion-progresiva.md#reanudar-la-recuperación).

## Recovery closeout, 2026-11-23

The investigator authorized Forgejo recovery of the PeptideMT issues with
verified opening text. The pilot for #32 and #33 passed before creating the
six additional summaries for #34, #38, #7, #28, #29 and #30. Forgejo readback
verified one record per historical identity and the expected text. The first
pass closed each summary under the proposed reference-only policy. After the
investigator questioned the closures, all eight were reopened and verified as
pending review. The source state at the capture was open for all eight. The
later GitHub state is unknown. The existing five imports and the Forgejo
continuity issue retain their identities.
See the [verified map](ISSUE_TRACKING.md#interim-recovery-from-local-captures).

The private receipt records the reviewed payloads, source hashes and verified
Forgejo responses. All 60 captured comments remain in local custody, with
original IDs and unavailable original timestamps. The published summaries
link to selected context. Seven issues still lacked a verified opening text
at that stage. Reconciliation against a fresh source export remains pending
under the procedure below.

## Follow-up comparison, 2026-11-23

The November 13 issue search capture adds opening texts for GitHub #6 and
#8. Four bodies shared with the November 10 capture match exactly, including
two issues mapped by the original migration. The Forgejo listing at that
comparison contained five original imports and eight interim summaries. Both
additional openings were absent from these mappings and from the two local
records without an import marker. The capture omits author, dates, state and
comments for #6 and #8. The investigator identifies the unmatched captured
issues as LMMV's.
The [issue map](ISSUE_TRACKING.md#additional-evidence-and-continuations) links
the project resolution records for both topics.

GitHub #60's opening and one clarification are also available in the
BindingMT archive. Forgejo #15 already follows that work. BindingMT's extended
PeptideMT inventory covers 50 Discussions texts and three Discussion comments,
which are tracked separately. The remaining known openings without verified
text are #2–#5. Five original comments associated with GitHub #1 are still
unavailable in the inspected sources. The unclassified #190 reference remains.

## Follow-up delivery and pause, 2026-11-23

The investigator authorized the two additional summaries. Forgejo readback
verified the exact text, unique original identity and open state for
[Forgejo #16](https://git.uibcdf.org/MolI/peptidemt/issues/16) (GitHub #6) and
[Forgejo #17](https://git.uibcdf.org/MolI/peptidemt/issues/17) (GitHub #8).
The summaries document the project resolutions under D37 and D41 and the
limits of the historical capture. The private receipt preserves the verified
mapping, body hashes and original capture identity.

Issue recovery is paused pending restoration of LMMV's access. Resume with
the reconciliation procedure below and the [current issue map](ISSUE_TRACKING.md).

## Targeted search for the earliest issues

A further read-only search checked the received archive inventory, local
captures, retained tool results and caches, Git history, and MolSysSuite's
rollout records. The search found the following contemporaneous context.

| Source issue | Context retained |
| --- | --- |
| #2 | Common contributor instructions and guide adoption. MolSysSuite preserves two original comment URLs and the source and gate evidence in its [instruction adoption receipt](https://git.uibcdf.org/MolI/MolSysSuite/src/commit/963f0466ac08591b4111164c32b777db3a68b716/devguide/rollouts/common_instructions_149_20261027.json) and [guide adoption receipt](https://git.uibcdf.org/MolI/MolSysSuite/src/commit/76021d96a70cd9b3678e384b818cc6558c6be6a2/devguide/rollouts/common_guide_150_20261027.json). |
| #3 | Maintainer confirmation and the categories received for [Discussions setup](https://git.uibcdf.org/MolI/MolSysSuite/src/commit/3a584fc535502751ba82756c9c86a769410a1478/devguide/rollouts/discussions_120_20261027.json). |
| #4 | Scope, implementation and resolution of the [engine-independent W1 core](archive/implement_w1.md). |
| #5 | Scope, implementation and resolution of [source-preserving FASTA delegation](archive/delegate_fasta_to_molsysmt.md). |

The checked records yielded no verified opening body for #2–#5 and no
additional original comment body for #1. Forgejo readback confirmed that the
[W0 import](https://git.uibcdf.org/MolI/peptidemt/issues/5) contains one original
comment (`6815118103`) of the six reported at migration. The search produced
no additions to the tracker. Use the project records for context while
awaiting an original-text capture.

## Evidence available for the initial pilot

| Evidence | What we can use during the restriction | Limit |
| --- | --- | --- |
| Pre-restriction issue capture, 2026-11-10 in Mexico City | Original opening text for eight PeptideMT issues by LMMV with 60 comments. The issue records preserve repository, number, URL, author, original issue timestamps and state at capture. | The capture reports all 60 comments at that cutoff. It leaves their `created_at` and `updated_at` fields empty. It preserves comment IDs, URLs, bodies, authors and capture order. The opening records lack the global issue IDs used by the normal importer. |
| Later local receipts and maintained records | Some later texts and links can supplement the captured work. The bounded review identified 26 openings and 219 comments with explicit LMMV attribution across the examined components, including the PeptideMT subset. | Verify each item against its source and distinguish a confirmed published comment, a draft and a local decision. The reviewed files cover selected work, with no account-wide completeness or live remote state claim. |
| Existing import and historical references | Five issues and five comments were carried to Forgejo. Seven other PeptideMT issue IDs are documented but lack verified opening text in this review. Git history and documentation can help trace work. | GitHub #1 already maps to Forgejo #5 and has five recorded comments pending. The seven reference-only issues are #2, #3, #4, #5, #6, #8 and #60. PR discussions and reviews lack comparable captures in the sources examined. |
| Discussions text backup and catalogue | The backup holds 50 thread texts and three comments. Their destinations are mapped to the local catalogue. | Keep the original backup in private custody and continue maintaining the catalogue under `scientific_resources/`. Preserve Discussion identities separately from issues and PRs. |

On November 23 a read-only check of the private PeptideMT Forgejo repository
found six issues and zero PRs. The three issues numbered #1–#3 in Forgejo are
the imports of GitHub #35–#37. They refer to GitHub #33 as context and track
distinct work. None of the six issues has a source mapping to GitHub #32 or #33.
Treat a mention as a link to context when checking for duplicates. Verify the
destination again immediately before any later import. The exact source files,
hashes and locators remain in the private recovery receipt.

## Interim representation

| Option | What it provides | Trade-off |
| --- | --- | --- |
| Private crosswalk and Markdown summaries | An immediate entry point for maintainers, portable with the checkout, and usable offline. | Does not give each topic a discussion and assignment surface. |
| One attributed continuity issue per selected topic in private Forgejo | A stable destination maintainers can link from current work, with a short historical digest and current documents. | Requires review of text and audience, a distinct origin marker, and reconciliation when the source returns. |
| Copy every original comment into Forgejo | More text directly browsable in the tracker. | Carries more disclosure and stale-status risk. Some dates are missing. It also adds 55 comments for the first two issues, before deduplication against later evidence. |

Use the first two options together. Keep the original captures and a per-item
crosswalk private. Prepare two short continuity summaries from #32 and #33,
with pointers to current maintained records. Create a Forgejo destination for
a summary only after the text is reviewed and the destination is confirmed.
Leave a continuity copy open pending review of its disposition. Record the
source state and capture date separately. Continue actionable work in the
existing or explicitly commissioned owning issue.
When an existing issue already serves the same purpose, link the summary to it
and record the association instead of creating a duplicate.

## Pilot and later candidates

The pilot is limited to **two PeptideMT issues**. Both were recorded open and
their openings identify LMMV as the author. These are the proposed scopes of
the summaries, for final review before use.

| Historical issue | Local evidence | Proposed continuity summary and current pointers |
| --- | --- | --- |
| [GitHub #32](https://github.com/uibcdf/peptidemt/issues/32) | Opening and 36 comments, all with native comment IDs. | Accepted HydrAMP resources, evidence boundaries and separately reviewed follow-up. Link [D41 de novo acceptance](hydramp_dev3_acceptance.md), [D44 analogue acceptance](hydramp_dev5_acceptance.md) and the [finite historical comparison](hydramp_historical_real_comparison.md). Keep source and consumer issues distinct. |
| [GitHub #33](https://github.com/uibcdf/peptidemt/issues/33) | Opening and 19 comments, all with native comment IDs. | Scientific capability audit, target-directed preparation and evaluation directions. Link the [maintained audit](pending_proposals/scientific_capability_audit.md), [D52 demonstrator](target_directed_demonstrator.md) and [current catalogue](scientific_resources/README.md). Link the three already imported tasks [Forgejo #1](https://git.uibcdf.org/MolI/peptidemt/issues/1), [#2](https://git.uibcdf.org/MolI/peptidemt/issues/2) and [#3](https://git.uibcdf.org/MolI/peptidemt/issues/3) as related work. |

The summaries should distinguish historical questions from decisions made after
the capture. Cite the work order or decision for claims about present status.
Keep spent scientific allowances, provider responsibilities, and confirmed,
proposed and deferred work explicit.

| Later group | Suggested disposition |
| --- | --- |
| GitHub #34 and #38 | Check the evidence for the delivered overflow and aggregate RSS fixes. Attach a concise recovery note to the appropriate guard or existing report where it adds context. Preserve the original snapshot state and current verified disposition separately. |
| GitHub #7, #28, #29 and #30 | Compare retained-resource ownership, dependency policy, distribution prerequisites and coverage follow-up against current policies and owning issues. Select only items that add needed context. |
| GitHub #2–#6, #8 and #60 | Keep the documented identifiers and missing-text status in the issue map. Add a dated reference to any exact source capture found later. |
| GitHub #1 comments and PR records | Use the existing Forgejo mapping for #1 and identify individual missing comments by their original keys. Treat PR references as PR evidence only after checking source type, branches, commit and available reviews. |
| Other repositories | Give each owner its own review of the relevant capture and destination. Reconcile known repository renames before treating distinct URLs as different records. |

## Procedure for an authorized pilot

1. **Prepare a private review package.** Freeze the source snapshot hash, the
   two source URLs, original issue author and available timestamps, and the
   ordered 55 comment IDs. Record which statements the summary takes from the
   original opening, retained comments or later versioned decisions. Mark
   unknown original comment dates as unknown. Textual or receipt dates can be
   identified as such with their own provenance.
2. **Review the proposed bodies.** Use a prefix such as `[Historical continuity]`
   and keep the original title and source metadata in the body. Include a
   brief scope, current pointers, captured coverage, and the missing data that
   affects interpretation. Use the normal Forgejo operator account. Record
   original authorship in the prose. Keep native receipts, attachments,
   private paths and any third-party or restricted content in their approved
   custody. The pilot publishes summaries with references to selected original
   comment IDs. A summary keeps its own identity.
3. **Check the destination and origin keys.** List private Forgejo issues and
   relevant mappings by original URL, canonical repository/number, title
   and markers. Use the original issue URL as the provisional key. Store an
   unmistakable marker such as
   `<!-- peptidemt:interim-github-issue:uibcdf/peptidemt#32 -->` in a summary
   issue. Keep the original global issue ID unset until verified. The
   `moli-git:github-issue:<id>` marker uses the verified global ID from the
   normal importer. Preserve original comment IDs in the crosswalk. Apply
   `moli-git:github-comment:<id>` only when importing an actual source comment.
4. **Apply in order after review.** First resolve #32, then #33. Reuse a match
   whenever possible. Cap the pilot at two new issue bodies. Leave these open
   for disposition review and record successful writes as they happen.
   On a timeout or partial result, read back by the origin key before retrying.
   Stop and review any duplicate, access discrepancy or unexpected destination.
5. **Verify and record.** Read back each published body, destination URL,
   marker and state. Compare against the reviewed payload and record its hash,
   source cutoff and omitted material in an ignored receipt. Add the
   historical-to-Forgejo mapping and scope to `ISSUE_TRACKING.md` only after
   verification. Keep the original cross-references intelligible. The pilot
   succeeds when both topics have one findable local destination, the
   original identities and gaps are visible, and a maintainer can trace the
   main decisions from each summary to their versioned sources.

## Reconciliation when access returns

Under the authorized MolI-git recovery route, receive a fresh paginated GitHub
export and compare it by canonical repository, issue type, number and global
ID. Recognize the provisional markers before the normal importer creates
anything. Verify the global IDs, current source state, dates and comment
coverage. Record each verified source ID against the existing Forgejo
destination. Preserve both captured and later evidence for changed text.
Where the importer supports it, add the normal source marker to the mapped
record after verification and keep the interim marker as provenance. Otherwise
retain an explicit mapping that prevents duplicate creation on reruns.

Compare comments by their original native IDs. Add only genuinely missing,
authorized original records, and preserve any newer Forgejo discussion and
local workflow state. Retain summaries as labelled historical context unless
the maintainers choose to supersede them with verified material. Update the
issue map and private receipt with the reconciled status and any remaining
gaps. Keep PRs and Discussions on their respective recovery routes. The
temporary arrangement ends when the pilot records have been verified against
the original source and the permanent mappings can be used for later updates.
