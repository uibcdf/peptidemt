# Issue tracking

Use the [private Forgejo tracker](https://git.uibcdf.org/MolI/peptidemt/issues) for internal work.
GitHub holds [historical public reports](https://github.com/uibcdf/peptidemt/issues);
its account restriction persists and no GitHub interaction is currently authorized. Cite internal work as `MolI/peptidemt#number` or use the
full Forgejo URL. Retain `uibcdf/peptidemt#number` in existing source records.
Numbers cited in the imported source text retain their GitHub meaning.

## GitHub to Forgejo

The 2026-11-19 export yielded **5 internal issues** (4
open and 1 closed) and **5 comments**
verified in Forgejo. The table records the state at import. Imported
threads include the original author, dates and links. The comment column
shows the number copied and the count reported by GitHub.

| GitHub | Forgejo | Imported state | Comments copied / reported |
| --- | --- | --- | ---: |
| [#1](https://github.com/uibcdf/peptidemt/issues/1) | [#5](https://git.uibcdf.org/MolI/peptidemt/issues/5) | closed | 1 / 6 |
| [#35](https://github.com/uibcdf/peptidemt/issues/35) | [#1](https://git.uibcdf.org/MolI/peptidemt/issues/1) | open | 0 / 0 |
| [#36](https://github.com/uibcdf/peptidemt/issues/36) | [#2](https://git.uibcdf.org/MolI/peptidemt/issues/2) | open | 0 / 0 |
| [#37](https://github.com/uibcdf/peptidemt/issues/37) | [#3](https://git.uibcdf.org/MolI/peptidemt/issues/3) | open | 0 / 0 |
| [#61](https://github.com/uibcdf/peptidemt/issues/61) | [#4](https://git.uibcdf.org/MolI/peptidemt/issues/4) | open | 4 / 4 |

## Interim recovery from local captures

On 2026-11-23, PeptideMT created and verified eight attributed continuity
summaries in private Forgejo from the local November 10 capture. Each source
issue was open at capture. Its later GitHub state is unknown. The eight
Forgejo issues are open pending review of their disposition. The pilot covered
#32 and #33 and was verified before the other six summaries were created.
See the [recovery study and closeout](interim_issue_recovery_plan_2026_11_23.md).

| GitHub source | Forgejo continuity summary | Comments held in the local capture |
| --- | --- | ---: |
| [#7](https://github.com/uibcdf/peptidemt/issues/7) | [#11](https://git.uibcdf.org/MolI/peptidemt/issues/11) | 1 |
| [#28](https://github.com/uibcdf/peptidemt/issues/28) | [#12](https://git.uibcdf.org/MolI/peptidemt/issues/12) | 0 |
| [#29](https://github.com/uibcdf/peptidemt/issues/29) | [#13](https://git.uibcdf.org/MolI/peptidemt/issues/13) | 1 |
| [#30](https://github.com/uibcdf/peptidemt/issues/30) | [#14](https://git.uibcdf.org/MolI/peptidemt/issues/14) | 1 |
| [#32](https://github.com/uibcdf/peptidemt/issues/32) | [#7](https://git.uibcdf.org/MolI/peptidemt/issues/7) | 36 |
| [#33](https://github.com/uibcdf/peptidemt/issues/33) | [#8](https://git.uibcdf.org/MolI/peptidemt/issues/8) | 19 |
| [#34](https://github.com/uibcdf/peptidemt/issues/34) | [#9](https://git.uibcdf.org/MolI/peptidemt/issues/9) | 1 |
| [#38](https://github.com/uibcdf/peptidemt/issues/38) | [#10](https://git.uibcdf.org/MolI/peptidemt/issues/10) | 1 |

The 60 original comments remain in local custody. The capture preserves their
IDs and author names and has no original comment timestamps. The summaries
cite selected comments where they provide context. The source repository and
issue number in each interim marker are the reconciliation keys until the
original global issue IDs can be verified. Consult this map before recreating
any of these records through a future import.

## Additional evidence and continuations

The November 23 follow-up matched the available opening texts against the
private tracker, including the issues without an import marker. Two further
opening texts are available in a November 13 search capture. Its hash matches
the [source receipt](evidence/lightcpp_admission_api_review_2026_11_13.json).
The capture leaves author, state and date fields empty. The investigator
identifies the locally retained issues missing from the original migration as
LMMV's work. This attribution comes from the investigator and the migration
comparison. The archived reports below record the project's disposition.

| GitHub source | Evidence and project disposition | Forgejo disposition |
| --- | --- | --- |
| [#6](https://github.com/uibcdf/peptidemt/issues/6) | Opening text retained. [The W2–W4 record](archive/implement_w2_macrel.md) records resolution under D37. | [#16](https://git.uibcdf.org/MolI/peptidemt/issues/16) is open for review. |
| [#8](https://github.com/uibcdf/peptidemt/issues/8) | Opening text retained. [The increment-2 record](archive/qualify_hydramp_increment_2.md) records resolution under D41. | [#17](https://git.uibcdf.org/MolI/peptidemt/issues/17) is open for review. |
| [#60](https://github.com/uibcdf/peptidemt/issues/60) | [BindingMT's private archive](https://git.uibcdf.org/MolI/bindingmt/src/commit/e0f4c8380d43c8c51f4bdd48b1f6718a6b4515b2/owner-requests.txt) retains the LMMV opening and a published clarification. | [#15](https://git.uibcdf.org/MolI/peptidemt/issues/15) continues the owner work and links the archive. |

Forgejo #6 tracks migration continuity and has its own identity. The team's
resolution records for GitHub #6 and #8 describe the work delivered. Their
GitHub state remains unverified. The two summaries were created and verified
on November 23. Issue recovery is paused pending restoration of LMMV's access.
See the [follow-up assessment](interim_issue_recovery_plan_2026_11_23.md#follow-up-comparison-2026-11-23).

## Technical dispositions — 2026-12-05

The four Forgejo records retain their open continuity state and original
capture identities. The current technical dispositions are grounded in
the delivered source and the earlier acceptance records.

| Forgejo issue | Technical disposition |
| --- | --- |
| [#9](https://git.uibcdf.org/MolI/peptidemt/issues/9#issuecomment-13749) | The delivered HydrAMP numeric overflow fix passes all 14 focused cases on main. [Archived report](archive/hydramp_receipt_numeric_overflow.md). |
| [#10](https://git.uibcdf.org/MolI/peptidemt/issues/10#issuecomment-13750) | The package counts subprocesses from secondary threads. The H4 runner and its RSS sampling limit belong to the completed qualification. [Archived report](archive/thread_children_rss.md#forgejo-verification-and-h4-disposition--2026-12-05). |
| [#16](https://git.uibcdf.org/MolI/peptidemt/issues/16#issuecomment-13751) | The finite Macrel W2 scope is resolved under D37. [Archived record](archive/implement_w2_macrel.md). |
| [#17](https://git.uibcdf.org/MolI/peptidemt/issues/17#issuecomment-13752) | The finite HydrAMP increment-2 scope is resolved under D41. Subsequent work is tracked in [Forgejo #7](https://git.uibcdf.org/MolI/peptidemt/issues/7). [Archived record](archive/qualify_hydramp_increment_2.md). |

## Historical references awaiting recovery

These references occur in versioned documents or commits and were absent
from the November 19 authenticated GitHub listing. The table preserves that
historical gap and the source of each reference. Ten entries have interim
summaries, and GitHub #60 has a separate continuation. The local review found
no verified opening text for #2–#5. Verify their authorship and availability
when the source becomes accessible. The [targeted search record](interim_issue_recovery_plan_2026_11_23.md#targeted-search-for-the-earliest-issues)
points to surviving project evidence for these issues. #190 remains
unclassified.

| GitHub | Type | Evidence |
| --- | --- | --- |
| [#2](https://github.com/uibcdf/peptidemt/issues/2) | Issue | [molsyssuite, common_guide_150_20261027.json:1272](https://git.uibcdf.org/MolI/molsyssuite/src/commit/76021d96a70cd9b3678e384b818cc6558c6be6a2/devguide/rollouts/common_guide_150_20261027.json#L1272) |
| [#3](https://github.com/uibcdf/peptidemt/issues/3) | Issue | [peptidemt, tools_catalog.md:205](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/tools_catalog.md#L205) |
| [#4](https://github.com/uibcdf/peptidemt/issues/4) | Issue | [peptidemt, decisions.md:892](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/decisions.md#L892) |
| [#5](https://github.com/uibcdf/peptidemt/issues/5) | Issue | [peptidemt, w1_core.md:5](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/w1_core.md#L5) |
| [#6](https://github.com/uibcdf/peptidemt/issues/6) | Issue | [peptidemt, increment_1_review.md:4](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/increment_1_review.md#L4) |
| [#7](https://github.com/uibcdf/peptidemt/issues/7) | Issue | [peptidemt, migration_checkpoint_2026_11_10.md:163](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/migration_checkpoint_2026_11_10.md#L163) |
| [#8](https://github.com/uibcdf/peptidemt/issues/8) | Issue | [peptidemt, README.md:456](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/README.md#L456) |
| [#28](https://github.com/uibcdf/peptidemt/issues/28) | Issue | [peptidemt, migration_checkpoint_2026_11_10.md:163](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/migration_checkpoint_2026_11_10.md#L163) |
| [#29](https://github.com/uibcdf/peptidemt/issues/29) | Issue | [peptidemt, migration_checkpoint_2026_11_10.md:163](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/migration_checkpoint_2026_11_10.md#L163) |
| [#30](https://github.com/uibcdf/peptidemt/issues/30) | Issue | [peptidemt, migration_checkpoint_2026_11_10.md:163](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/migration_checkpoint_2026_11_10.md#L163) |
| [#32](https://github.com/uibcdf/peptidemt/issues/32) | Issue | [peptidemt, README.md:43](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/README.md#L43) |
| [#33](https://github.com/uibcdf/peptidemt/issues/33) | Issue | [peptidemt, README.md:76](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/README.md#L76) |
| [#34](https://github.com/uibcdf/peptidemt/issues/34) | Issue | [peptidemt, README.md:81](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/README.md#L81) |
| [#38](https://github.com/uibcdf/peptidemt/issues/38) | Issue | [peptidemt, mdm2_t0_qualification.md:106](https://git.uibcdf.org/MolI/peptidemt/src/commit/2d4a584cc27ff5d7b4b8190ffd6e1fffd68b4955/devguide/mdm2_t0_qualification.md#L106) |
| [#60](https://github.com/uibcdf/peptidemt/issues/60) | Issue | [bindingmt, MACHINE_HANDOFF.md:585](https://git.uibcdf.org/MolI/bindingmt/src/commit/0dd6ff61b6ec99619e92d3044f4bd7ad74ff1315/devguide/MACHINE_HANDOFF.md#L585) |
| #190 | Unclassified | [peptidemt@b115860](https://git.uibcdf.org/MolI/peptidemt/commit/b11586022a24c97edf71ae8254a02ecfa59b6d73) |

### Discussion identities recovered from local custody

The 41 numbers #9–#27, #31 and #39–#59 are **Discussions**, not
unclassified missing issues or pull requests. The retained native
Discussion inventory/text backup documents those identities. Nine
later successful create responses cover #62–#70; the private backup
contains 50 discussion texts and three comments. Final live readback
was interrupted; investigator test #71 is outside that captured
native inventory. This is local evidence, not a fresh GitHub check.

Keep these records distinct from issue recovery and do not recreate
them as issues automatically. The [local catalogue provenance map](scientific_resources/provenance.md)
records the destination of every backed-up Discussion. See the [catalogue access review](catalogue_access_review_2026_11_15.md)
and [Forgejo continuity receiving](forgejo_continuity_2026_11_19.md).
New [Forgejo #6](https://git.uibcdf.org/MolI/peptidemt/issues/6) tracks
this receiving; it is unrelated to historical GitHub #6 above.

5 comments remain pending across 1 imported threads.
Append recovered comments to the mapped thread using their original IDs and
provenance. Extend the table with the source ID and Forgejo number when a
missing issue is recovered.
