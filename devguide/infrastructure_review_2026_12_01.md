# PeptideMT infrastructure review and proposed work order

**2026-12-01. Product review.** The investigator asks to put the next development
effort into PeptideMT's reusable infrastructure. The milestones below are
proposals for review. This inventory describes the current local checkout,
including local developments on top of `b2843be`.

## What the library should let a researcher do

PeptideMT should support a reproducible peptide design campaign. A researcher
should be able to supply candidates, generate proposals de novo or ask for
redesigns, evaluate the relevant functions and liabilities, choose candidates
for a stated purpose, and continue from a saved decision. The problem can
specify a molecular target, one or more functions, chemical requirements and
other constraints. Joint target and function design is central to the vision.
Design questions defined by function alone are also in scope.
[Scientific vision](vision_scope.md) · [V0.1 direction](v0_1_scope.md#1-accepted-direction-and-its-limits).

A scientific requirement, the computational plan that addresses it and the
evidence produced by running that plan have different lifecycles. A user can
change an evaluator or selection policy and retain the original question and
observations. Each proposal keeps its occurrence and ancestry. Each result
keeps the actual molecular or sequence view used by the method, its context,
its applicability and the reason for any missing output. An experimental
record can inform the decision with its own specimen and assay provenance.
The user defines the purpose, requirements and operational checks.
[Accepted conceptual architecture](decisions.md#accepted-conceptual-architecture) ·
[Functional capabilities and composition](capabilities_and_composition.md) ·
[Evaluation and selection](evaluation_and_selection.md).

## Available foundations and product gaps

| Research capability | Available in the checkout | Infrastructure to advance |
| --- | --- | --- |
| Define the problem and receive candidates | Scientific intent is described in the design guide. `SequenceRecord`, `prepare_sequences` and delegated FASTA reading retain original input, chemistry and occurrence order. | Carry the research purpose, candidate references and configured methods through one documented user workflow. Preserve relationships between views and proposals across rounds. |
| Generate and redesign | HydrAMP provides a bounded de novo and analogue route with saved receipts and retained ancestry. | Receive those existing outputs and researcher-supplied candidate batches into the same workflow. Make the origin, accepted input view and applicable provider capabilities visible at the handoff. |
| Assess several properties | `AssessmentSet` saves original results, views and diagnostics. `assess` accepts explicitly configured adapters. `import_macrel_assessments` brings saved Macrel results into the common representation. | Define and verify how callers assemble several runs for the same ordered candidates. Use exact occurrence and view correspondence, distinguish missing results per output and preserve each method's scale and meaning. |
| Select and compare | `select_assessments` and `SelectionReport` apply and replay user-supplied policies. The developer path can calculate saved parent-relative Macrel differences. | Make a public, repeatable path from a selection to explicit next actions. Keep purpose, policy, bindings, reasons and ancestry attached. |
| Save, reopen and continue a round | Assessment and selection formats are versioned. `devtools.design_round` prepares and verifies a saved draft using the original assessment, report and requests. | Bring preparation and verification into the supported package. Define the smallest portable, versioned round representation that can reopen through the installed library. |
| Consult reported evidence | `peptidemt.evidence.open_snapshot` can query the combined four-source SQLite artifact by exact sequence or native locator. | Keep experimental references available at the user's point of decision. Use fixed snapshots for infrastructure tests and carry source coverage and specimen correspondence. |
| Add target information | PeptideMT exports scoped interface inputs and context. Existing D52 work demonstrates local readback of BindingMT archives through the owner API. | Place a saved target result alongside the functional evidence in the same candidate workflow, with explicit target/site, input view and provider provenance. |

The corresponding programmatic routes and examples are in the
[public API](../docs/api/public.rst), [saved HydrAMP workflow](../docs/content/user/hydramp_workflow.md),
[common assessment guide](../docs/content/user/common_assessments.md),
[configured assessment guide](../docs/content/user/assessment_execution.md) and
[evidence reader guide](../docs/content/user/peptide_evidence.md). The present
quickstart covers input preparation and saved selection. It leaves the next
round to the developer workflow. [Current quickstart](../docs/content/user/quickstart.md) ·
[Round preparation prototype](../devtools/design_round.py).

## First gap verified on the current checkout

An isolated Python 3.14.10 process, launched outside the checkout with the
editable `MolI_dev@3.14` installation, verified the saved parent-relative H4
assessment and three selections against their recorded file hashes. It used
`AssessmentSet`, `SelectionReport.replay` and `select_assessments` to reproduce
all three reports. Their saved drafts describe one assessment action, one
redesign action and an empty action list, respectively. The JSON drafts have
no schema identifier. The library API exposes selection replay, while draft
preparation and verification are available in `devtools.design_round` from
the checkout. The isolated process could not import that developer module.
This check made zero model calls. Forty focused tests passed for selection,
round preparation, comparison and the evidence reader.
[Saved draft verification](evaluation_and_selection.md#verifying-a-saved-design-draft--2026-11-30) ·
[Package discovery](../pyproject.toml).

## Proposed order of work

1. **Make one design round usable from the installed package.** Reuse the
   current selection report and the verified draft logic. Start with an ordered
   candidate batch and saved assessments, a caller-supplied policy and explicit
   requests to assess or redesign selected candidates. Agree the minimal
   versioned contract for saving and verifying the round. The first acceptance
   case should run from a local wheel in another directory with the base
   dependencies. It should reopen and reproduce the actions and their reasons,
   preserve incomplete and repeated occurrences, handle an empty selection,
   and detect a changed input or a mismatched reference. An investigator-facing
   example should show the entire path. Use held H4 artifacts and invented
   failure controls for this check.
2. **Make the assessment handoff reusable across methods.** Review a small
   composition contract for a fixed candidate pool and explicitly selected
   runs. Demonstrate it with saved or controlled fixtures exercising two
   different assessment profiles and with a batch received from an existing
   generation receipt. Keep the exact method configuration, input view, native
   outputs and scoped failures. The acceptance case should change the policy
   without recomputing the evaluations and expose which evidence each check
   uses. Decide the API from that case.
3. **Connect a prepared action to a configured provider and its returned
   result.** Use the existing adapters and worker boundaries. Verify the
   required operation, applicability and local runtime and artifacts before
   invoking it. Save actual outcomes, including unavailable, failed and partial
   actions, and make the next round recoverable from those outcomes. Exercise
   this contract first with controlled workers and held returns. This supplies
   the operational basis for later feedback, where previous evaluations can
   inform the next proposal actions under user-selected criteria.
4. **Exercise extension with a saved target result.** Once the path is usable,
   admit a single held BindingMT result into the same review workflow. Verify
   that a researcher can inspect the target or site context, the evaluated
   structure or chemical view, and the origin of the binding report alongside
   functional outputs. This is a technical integration check of the owner
   format. [D52 saved result receiving](target_directed_demonstrator.md#saved-docking-result-receiving--2026-11-29).

PeptideMT owns peptide design, functional requirements, the candidate and
assessment mappings and the user's decision flow. Reuse MolSysMT for chemical
identity, formats and molecular transformations, BindingMT for binding and
interface science, and PyUnitWizard for physical quantities. Use the suite's
existing diagnostics, optional dependency handling and attribution where the
operation needs them. Keep generic workflow coordination with its MolI owner.
[MolSysSuite responsibility map](../MOLSYSSUITE_GUIDE.md#component-responsibility-map) ·
[PeptideMT governance](governance.md#local-work-and-common-owners).

Existing generated batches, native assessments, experimental observations and
structural results supply engineering fixtures. Grow the scientific portfolio
when a concrete new capability or validation question needs it. The immediate
success measure is an installable, reproducible design workflow that a second
researcher can use with a different batch and an explicit policy.

## Installed design-round workflow

**2026-12-01. First milestone implemented and checked locally.** The public
`prepare_round` and `verify_round` functions reuse the existing draft logic.
A `peptidemt.design_round@1` document can be written as JSON and reopened with
its original assessment, selection report and action requests. It keeps the
canonical assessment fingerprint and adds a pin for the exact assessment file
bytes. The selection report and requests also have exact byte pins. The legacy
developer command continues to prepare and verify its existing draft format.
[User example](../docs/content/user/common_assessments.md#save-and-verify-a-design-round) ·
[API reference](../docs/api/public.rst) · [Source](../src/peptidemt/design_round.py).

The focused source suite passed 42 tests. An initial test run rejected the
invented fixture's provenance label. Replacing it with the existing controlled
fixture kind resolved the failure. A local wheel was then built offline from a
staged copy of the checkout package and installed in a fresh Python 3.14.10
environment with the retained DepDigest and SMonitor wheels alone. Dependency
checking passed. An isolated process outside the checkout prepared the three
saved H4 cases and an invented case with repeated and incomplete proposals.
Another process reopened copies in a different directory, matched the original
H4 draft content, and reproduced action counts of one, one, zero and three.
It refused edits to each of the three source files, including whitespace-only
changes. The run made zero model calls.

Checks ran serially on CPU 0 with one numerical thread and bounded wall times.
The package fallback version `0.1.0+unknown` reflects the staged source copy.
The wheel, rounds and readback receipt are in
`local_data/design-round-wheel-2026-12-01`. The next proposed milestone is
assessment composition from explicit runs on a fixed candidate pool.

- Wheel SHA-256 `95eac38a419f2f55e12b18c5651b0749c7fee245ed5c6970b61c2b43a1d8dee9`
- Readback receipt SHA-256 `88467ed419e2ee87ffd39d20d8adf77157c3bcc9a0b110f004fb7b8a92e64b53`

## Saved assessment composition

**2026-12-01. Second milestone implemented and checked locally.**
`compose_assessments` combines explicitly selected runs into a new
`AssessmentSet`. It checks the complete ordered candidate records, including
chemistry, context and ancestry. Each run retains its recorded views,
configuration, rows and failure or missing-output states. The result keeps
source snapshot IDs, canonical digests, selected run IDs and original source
details. A duplicate run ID or a conflicting profile definition prevents
composition. [User example](../docs/content/user/common_assessments.md#combine-saved-assessment-runs).

Seventy focused source tests passed. A local offline wheel installed with
DepDigest and SMonitor verified the exact correspondence of the sixteen H4
seed 1001 proposals from the held `HydrAMPReceipt` and its saved Macrel
assessment. The case combined that Macrel run with an invented technical
marker on the same occurrences. The isolated installed reader reopened
the relocated file and replayed two policies bound to both runs. The two
policies selected one and zero occurrences, respectively. This uses an
invented marker to check policy changes and source binding. The run made
zero model calls. The wheel, composed assessment and replay are in
`local_data/assessment-composition-2026-12-01`.

- Wheel SHA-256 `983031710c295df549d28b9b747f2fd050141f0644d0bb3acf4236858b8b2cd3`
- Readback receipt SHA-256 `4ba4b729c710cc1647a8a55fe7c8980c99c23d687024603bb206f31e9177fef8`

### Locating incompatible inputs and tracing saved runs

**2026-12-27. Local source checks.** When two sources disagree,
`compose_assessments` reports the source position, first differing token,
field names and counts. The error omits record values and nested keys.
The [composition example](../docs/content/user/common_assessments.md#combine-saved-assessment-runs)
uses `include_composition_sources=True` independently of proposal details.
Assessment and round reviews show direct sources only when the declared
run groups cover the saved runs exactly in order. Checking the originals
requires recomposing them. Default reviews and saved formats are unchanged.

On the working tree based on [f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28),
123 focused tests passed in two serial `python -m pytest --receptor=llm`
runs under D49 in `MolI_dev@3.14` (Python 3.14.10). These covered
[composition](../tests/test_assessment_composition.py), receiving, imports,
diagnostics, reporting, [both round modes](../tests/test_design_round_api.py)
and saved assessment and pose reuse. The guide example reproduced the
combined file from invented inputs. Changing a source's details changed
only that source's digest in the list. The checks used no models or GPU.

| Local runtime file | SHA-256 |
| --- | --- |
| [assessments.py](../src/peptidemt/assessments.py) | `5049887b2adc4f4d145a8d4d1565c8010c1c64e24cbdc5825b5f2879659c11c4` |
| [design_round.py](../src/peptidemt/design_round.py) | `6db79fb369750dfc18c3b4d00af8ca71abcaec1a70a610c0fe834368882df34d` |
| [_diagnostics.py](../src/peptidemt/_diagnostics.py) | `333e964c9399d946b476c81072b25eaed5306947679940f2e454bdab5f1b2462` |
| [catalog.py](../src/peptidemt/_private/smonitor/catalog.py) | `b66c38f8cba0429345afc65b8daec207581b613933db55973616683735359646` |

### Verifying a composition against its original assessments

**2026-12-27. Local source implementation.** The
[two-round example](../examples/design_round_workflow.py) now calls
[`verify_assessment_composition`](../docs/content/user/common_assessments.md#verify-a-saved-composition).
The caller supplies the original pairs and expected snapshot ID independently.
The function rebuilds the composition and compares the complete file bytes
or the serialized assessment. Source digests cover unselected runs too.
Verification checks agreement with the supplied direct originals. Their
authenticity and any earlier compositions remain separate questions.

On the working tree based on [f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28),
136 focused tests passed in two serial `python -m pytest --receptor=llm`
runs in `MolI_dev@3.14` under D49. The [composition controls](../tests/test_assessment_composition.py)
cover changed data with intact references, forged references, run order
and changed source content. A [fresh process](../tests/test_assessment_receiving.py)
verified a composition with provider, support and network access blocked.

The first example comparison stopped before execution because it used
the December 1 example hash. Using the script from the base revision
and the revised script with the current editable package produced ten
byte-identical files and identical replay output, including after relocation.
The new replay rejected a changed row and a trailing newline.

The first Sphinx builds stopped on missing MyST. With hash-checked copies
of cached documentation packages in scratch, strict HTML and 11 doctests
passed. The download matched the example. PyData 0.24.0 was available
locally, while the [clean fixture](../devtools/conda-envs/docs_env.yaml)
specifies 0.22.x. The shared environment stayed unchanged. These were
focused source checks with invented data and zero model calls.

| Local file | SHA-256 |
| --- | --- |
| [assessments.py](../src/peptidemt/assessments.py) | `9586113b3f6922d37d3dfbe8c242cc64bbe8a680308b5b84ec115304c359bbd7` |
| [__init__.py](../src/peptidemt/__init__.py) | `52f899c7b68859f2f8e568f4019f2de84603a8d596bcba6c53e2d94f456e38f1` |
| [_diagnostics.py](../src/peptidemt/_diagnostics.py) | `dcca0ee753899feab93359df6cea4625c8dbb13d1cf5d3bf994a72a9a66e7f60` |
| [catalog.py](../src/peptidemt/_private/smonitor/catalog.py) | `2bed633bd0abbf3299e8a09a1629089d9c692cc50f99863c4cbcf8262c53b4a0` |
| [design_round_workflow.py](../examples/design_round_workflow.py) | `486901715c9a02a35a07ba5546d82cb0699729caf49ff83e171b509f74061ead` |

### Reading the scope of a saved result

**2026-12-27. Local reporting change.** The compact review preserved the
output meaning but omitted the recorded relationship to a concept. For
example, a classifier's original note about calibration remained in its
profile. The [profile notes example](../docs/content/user/common_assessments.md#read-the-notes-behind-an-output)
shows that note even in the absence of a measurement.

`include_profile_notes=True` in `review_assessments` and `review_round`
exposes selected text fields from the saved declarations. Policy rounds
limit the notes to referenced runs and outputs. A missing profile stays
explicit. Historical text, including an earlier qualification caveat,
stays separate from current resource acceptance. The default summary,
saved data and policy decisions retain their previous form.

Under D49, 138 focused tests passed in `MolI_dev@3.14` on Python 3.14.10
over [f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28).
The [review controls](../tests/test_design_round_api.py) cover both round
modes and omitted metadata. A [fresh reader](../tests/test_assessment_receiving.py)
recovered the original wording with network and engine imports blocked.
An invented record kept the same assessment and default summary digests
before and after the change. The local [review module](../src/peptidemt/design_round.py)
had SHA-256 `a2d05874650aa14eaf7b26fbc95a7ca92aa5d2181f46faad6537f251bcdc4c3a`.
Strict HTML and 20 doctests passed with the same temporary documentation
dependencies as the composition check above. No model or GPU ran.

## Verified round assessment and recovery

**2026-12-01. The assessment path of the third milestone is implemented and
checked locally.** `assess_round_action` verifies the original files and
executes one explicit `assess` request through the existing configured
assessment API. Only that occurrence enters the method's applicability check
and, if eligible, its execution scope. The complete ordered pool stays attached
so a later composition can use the same candidate identities. The saved
assessment binds the canonical round digest, action index and reason, occurrence
token, method fingerprint and recorded execution settings. Reading a pinned
saved result checks these bindings and makes no adapter call. A new attempt
requires an explicit invocation with fresh IDs. Redesign requests remain
valid round data and require their own execution path.
[User example](../docs/content/user/common_assessments.md#run-and-recover-a-requested-assessment) ·
[Source](../src/peptidemt/round_assessment.py).

Seventy-six focused source tests passed, including incomplete input, partial
output, unavailable runtime, adapter failure and changes to the digest or
action binding. The first source check assumed a sequence requirement in a
generic invented profile. The fixture now declares that requirement explicitly.
A local offline wheel installed in fresh Python 3.14.10 with DepDigest and
SMonitor passed the dependency check. The installed test verified the held
absolute-AMP H4 parent-relative round with two candidates and one selected
occurrence. A controlled adapter exercised a partial return, a runtime
refusal and an exception. A fresh process recovered the three outcomes
byte for byte from another directory, refused modified bytes and composed the
partial follow-up with the original runs. Recovery made zero adapter calls.

The initial installed test expected sixteen candidates from the earlier
composition fixture. The next run compared the saved round's file digest
with the canonical content digest. The final check verifies the two
occurrences and both digests. The earlier harnesses are retained with the
receipts. Checks ran serially on CPU 0 with one numerical thread, an 8 GiB
virtual-address-space ceiling and a 40-second wall limit per command. The
fixtures made zero model calls. The staged wheel version `0.1.0+unknown`,
controlled outputs and receipts are in `local_data/round-assessment-2026-12-01`.

- Wheel SHA-256 `3815c508d538fe08039e8e84d673581f83fe30458726b0ec7d0aca1208ba081b`
- Write receipt SHA-256 `2fa7f03f8d68eb0a7474fe5b2878265fbde78d7f0929617eb43ab525c210bd56`
- Readback receipt SHA-256 `1e7634aad6e0cbb1386e5afe43ba3221e72cf6c5d2bf8707e840f97113026108`

## Verified saved redesign handoff

**2026-12-01. Data-only redesign receiving is implemented and checked locally.**
`bind_round_redesign` pairs one verified `redesign` action with one explicitly
identified parent in an existing `HydrAMPAnalogueReceipt`. The round and
receipt have independent occurrence order. The binding checks the exact
proposal record and preserves both identities. It reuses the receipt's
outcome and child links, including original attempt and trace-row indices.
The caller supplies the correspondence. Equal sequences do not establish it.

The provisional `peptidemt.round_redesign@1` JSON stores the exact receipt-file
digest and canonical round digest. `verify_round_redesign` reconstructs the
binding and verifies it from the saved round sources and original receipt.
The receipt continues to own native data and execution state. Receiving
distinguishes no-hit, incompatible, not-attempted, interrupted and invalid
outcomes. The binding records receipt links only when the existing receiver
accepts them. This is a saved-results path. Dispatch of a new analogue
request from the round still needs its own execution agreement.
[User example](../docs/content/user/analogue_redesign.md#bind-a-saved-receipt-to-a-design-round) ·
[Source](../src/peptidemt/round_redesign.py).

The focused source suite passed 139 tests. An offline wheel installed into
fresh Python 3.14.10 with the retained DepDigest and SMonitor wheels passed
its dependency check. An installed writer and a fresh reader in separate
directories verified a controlled multi-parent receipt with two linked
children and a controlled interrupted receipt with preserved progress.
The reader refused edited receipt bytes. The exact held guided H4 analogue
receipt reopened as a completed empty result. It contains a different
parent from the later H4 `amp-gain` round, and the installed reader rejected
that pairing. The test used the original files from
`local_data/h4-redesign-comparison-execution-2026-11-30`,
`local_data/h4-parent-relative-selection-2026-11-30`,
`local_data/h4-parent-relative-round-preparation-2026-11-30` and
`local_data/design-round-wheel-2026-12-01`.

Checks ran serially on CPU 0 with one numerical thread, an 8 GiB
virtual-address-space ceiling and a 40-second wall limit per command.
The installed check blocked scientific-engine imports, child dispatch and
network connections. It made zero model calls and used no learned artifacts.
The offline wheel, controlled fixtures and receipts are in
`local_data/round-redesign-2026-12-01`. The staged wheel carries the
`0.1.0+unknown` fallback version.

- Wheel SHA-256 `fc888259049225e576864d45b0bb233d0dc7a7fe958ae3ca807f075e65172354`
- Write receipt SHA-256 `3cef53f5bd337b0945b89d323ae237d24ed9d0d1225ccd65642dede25e3daca8`
- Readback receipt SHA-256 `e6115a009ab84d020116868aad188c16c317b54c0fa8d18608d49543daa83595`

## Saved target evidence alongside functional results

**2026-12-01. The fourth milestone has a finite installed check.**
`bind_round_docking` adds a provisional `peptidemt.round_docking@1` binding
to a verified round. The caller chooses the selected candidate occurrence,
the archived pose by original zero-based position and the target declaration
with its source. The binding pins the H5BDM file bytes and the canonical round.
BindingMT verifies the pose against the saved ligand atom map and carrier.
MolSysMT projects the complete mapped chain to its exact canonical sequence.
Explicit proposal chemistry and incomplete or multi-chain ligand views fall
outside this sequence-only receiving slice. The binding retains the original
pose, structure and chemical-state positions, and the native score, rank,
definitions, protocol, problem and provenance. The original assessment runs
and policy remain the source of functional selection. The target binding is
available for review alongside them.
[User example](../docs/content/user/common_assessments.md#review-a-saved-docking-pose-alongside-functional-evidence) ·
[Source](../src/peptidemt/round_docking.py).

The held archive is the BindingMT #54 mouse MDM2–p53 tutorial H5BDM produced
at `d3d872e5`, SHA-256
`42357ca1c57157b4472f3238c64a16697d8e25b9408c1675a9bf1ba701bd175c`.
The check used native `flexref_2.pdb` at pose position 1, stored frame 0,
with all 144 ligand atoms and a 15-residue sequence view. The caller's target
label cites the BindingMT record. The site is unspecified. The archived score
and absent rank stay as stored. Functional evidence consists of an invented
marker for two occurrences of the same saved sequence. The policy selects
exactly one, and the receiver refuses attachment to the other occurrence.
The archive remains in the original BindingMT #54 custody.
[Owner receiving](https://git.uibcdf.org/MolI/bindingmt/src/commit/5d17b43f2aec64cf0cf153639dc4afd68626bead/devguide/validation/haddock3_saved_pose_receiving.md) ·
[Owner issue](https://git.uibcdf.org/MolI/bindingmt/issues/54).

Ninety-six focused source tests passed. The first projection probe supplied
atom indices to the group-level sequence conversion. The final code checks
the ligand atom map and calls the owner's conversion with a chain selection.
An offline PeptideMT wheel installed in a Python 3.14.10 virtual environment
using the existing editable BindingMT `5d17b43f` and MolSysMT `a8bf1f17`
from `MolI_dev@3.14`. An isolated installed reader reproduced the binding
byte for byte in another directory, refused a changed score and a wrong
archive digest, and checked that the archive's bytes stayed intact. This
verifies the ligand mapping and sequence view of a held pose. The owner's
whole-complex and stage-lineage evidence retains its own scope. There were
zero docking and model calls. Checks ran serially on CPU 0, with one numerical
thread, an 8 GiB virtual-address-space ceiling and a 40-second wall limit.
The wheel, fixtures and receipts are in `local_data/round-docking-2026-12-01`.

- Wheel SHA-256 `a3b5b6d1d1a7e4e23eb7a67fa879797852308259e8fbb79d28b69b49d2772935`
- Write receipt SHA-256 `c44d2a705ba23f4023f344b1c4a9f0de01d97055b5d4d2c24d3b54dc15e0c1b3`
- Readback receipt SHA-256 `cccb19395b39ffd41126709268f967a004b161b8488add3222a7d6174914be7b`

## Installed two-round quickstart

**2026-12-01. The public APIs now have one runnable example across two
rounds.** The example uses four invented proposal occurrences with a repeat
and an incomplete record. A baseline policy selects two occurrences. An
explicit follow-up uses the configured adapter on one and preserves a missing
output field. The second round composes the saved assessment runs on the
original ordered pool and selects one occurrence under a policy bound to both
runs. Its next request is a saved redesign action. The replay checks the
original round and follow-up digest, reconstructs the second assessment from
both source runs, and verifies the second round against that assessment.
[Quickstart](../docs/content/user/quickstart.md#run-two-rounds-with-saved-evidence) ·
[Example](../examples/design_round_workflow.py).

All 48 package Python files in the existing round-docking wheel match the local
source. The wheel passed its dependency check in an offline Python 3.14.10
environment with DepDigest and SMonitor. Separate processes prepared the round
files and replayed them from another directory with zero adapter calls. The
example refused a changed follow-up, an altered second-round assessment and a
second preparation in the same directory. No scientific engines or developer
modules were present in the installed environment. Checks ran on one logical
CPU with one numerical thread, a 30-second wall limit and an 8 GiB virtual
address-space ceiling per command. The fixtures and replay are in
`local_data/design-round-workflow-2026-12-01`.

The documentation build includes a byte-identical download of the example,
and all six doctests pass. Explicit labels resolve the links to design-round
preparation. Strict HTML validation still reports seven pre-existing
reference warnings in assessment and CPP documentation.

- Reused wheel SHA-256 `a3b5b6d1d1a7e4e23eb7a67fa879797852308259e8fbb79d28b69b49d2772935`
- Example SHA-256 `1f2e2b49faf552c313f42e91447797cba08972256a7976cad6b60715f77acd2b`
- Replay output SHA-256 `1159feaf682aa007c1ad765660c48580e12bef8482f5b27b3f13d3de8650a37e`
- Execution receipt SHA-256 `274f035d01aaabbb9d8c92c1a16f882be253bd7faa35295f39bec54b1b2ebfcf`

## Verify a saved follow-up without provider setup

**2026-12-01.** `verify_round_assessment` reopens an exact saved result
using the verified round sources, action index and result digest from the
original run record. It checks the complete candidate pool, the scoped run
and the consistency of the saved method fingerprint, profile and execution
description. It returns the original assessment for review or composition.
The existing `assess_round_action(..., reuse=...)` path also checks the
caller's supplied method, execution settings and run IDs. Both paths read
the same saved format. The two-round quickstart now uses saved-only
verification during replay.
[User example](../docs/content/user/common_assessments.md#run-and-recover-a-requested-assessment) ·
[Source](../src/peptidemt/round_assessment.py).

The focused source suite passed 146 tests, including a changed recorded method,
an empty request scope without a refusal and a reader with construction and
dispatch blocked. A local offline wheel passed dependency checking in fresh
Python 3.14.10 with the held DepDigest and SMonitor wheels. The installed
reader recovered the existing partial, unavailable and failed results byte
for byte from the earlier round-assessment fixture and refused modified
bytes. The updated quickstart reopened its earlier saved files and wrote
an identical new set of round files. The run made zero model calls on CPU 0
with one numerical thread, a 40-second wall limit and an 8 GiB virtual
address-space ceiling per command.

The seven HTML warnings in the earlier quickstart check are resolved. The
six references to design-guide files outside the Sphinx tree use exact
Forgejo source links. The findings property now has a plain-language
docstring that Sphinx renders as prose. Strict HTML passed with zero
warnings, all six doctests passed and the downloadable example matched its
source bytes. The wheel, replay check and documentation logs are in
`local_data/round-assessment-verification-2026-12-01`.

- Wheel SHA-256 `cd3abe8a140a748934536417f87b5bf9bf7c99df4ff6d1368117635ae30c4ef3`
- Saved replay receipt SHA-256 `33e862546730affd972e5f6028937d13755808674c90c2726186bdd0cedb3a55`

## Redesign proposals in the next round

**2026-12-01.** `receive_round_redesign_batch` verifies the round and one
saved analogue receipt against the caller's ordered list of saved bindings.
Each action and receipt parent may appear once in the batch. Children keep
native order within each binding. The resulting `AssessmentSet` contains
new occurrence tokens and zero assessment runs. A child's context keeps
the original receipt, attempt and child occurrence alongside the source
round, action and parent. Original outcomes accompany the batch, including
a completed return with no proposals and an interruption. The same
verified candidate pool can enter an explicit assessment and selection
without transferring any parent assessments.
[User workflow](../docs/content/user/analogue_redesign.md#review-proposals-in-the-next-round) ·
[Source](../src/peptidemt/round_redesign.py).

The focused source suite passed 147 tests. A local offline wheel passed its
dependency check in fresh Python 3.14.10 with the retained DepDigest and
SMonitor wheels. Two installed processes reconstructed three saved batches
byte for byte from separate directories. The controlled nonempty case
retained four children across two parents, including two equal sequences
with distinct parent and attempt mappings. A controlled evaluator returned
data for three occurrences and the next policy selected them. The empty
projected sequence remained recorded in the candidate pool. The other two
cases kept the complete no-hit and interrupted statuses with zero children.
The installed reader refused an edited binding and a duplicate binding,
and verified the previously saved single-parent binding.

The checks used CPU 0, one numerical thread, a 40-second wall limit and an
8 GiB virtual-address-space ceiling per command. Strict Sphinx HTML and all
six doctests passed. The check used zero scientific model calls. The wheel,
controlled batches, reconstruction script and logs are in
`local_data/round-redesign-batch-2026-12-01`.

- Wheel SHA-256 `36e423d9026bc31989ed5eab20835149717b00e6f7e31d69a46a417359517893`
- Write receipt SHA-256 `a8843da3604745772dd3ca418bb34978eba32ff3db670142f7b920f99a17f4d1`
- Readback receipt SHA-256 `53e1577290a0b7f11f42aff6a0ca9f4d2a9ccc911616742ed46bf4aecb9341d7`

## Reproducible design-cycle checkpoint

**2026-12-01.** A local source candidate isolates the design-round
infrastructure from the other ongoing work. It uses the tracked tree at
`b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e` and the 21 explicitly listed
source, test, guide and example paths. The exported tree contains 903 files.
All 48 wheel package members match the candidate bytes. Its package and
Python requirements match the project metadata. The first metadata probe
compared literal specifier order and rejected two equivalent forms. The
final probe uses the parsed packaging declarations.

Two clean Python 3.14.10 environments installed the retained wheel,
DepDigest and SMonitor offline and passed the dependency check. One
prepared the complete controlled workflow. The second verified the saved
files from another directory. The policy selected exactly two parents,
received four proposals with distinct occurrence and ancestry, assessed
three compatible views and prepared another round. The empty and
interrupted controls both produced zero candidates. The saved receipts
and pool retained both original outcomes.

In the initial workflow probe, the two empty child assessments produced
identical next-round files when the evaluator received only the input
occurrences. The handoff example now records the original pool's snapshot
ID and exact digest in the child assessment details. A fresh reader
reconstructs the verified pool and checks that reference before accepting
the next round. The two empty rounds now have distinct fingerprints.
Exchanging their saved next rounds triggered the expected refusal.

On the isolated source, 147 focused tests, Ruff, the guide index, strict
Sphinx HTML and six doctests passed. The exported files still matched the
manifest after validation. The workflow used one controlled adapter call
in preparation, zero in replay and zero model calls throughout. Runs
were serial with logical CPU 0 for pytest, Sphinx and the workflow, one
numerical thread, a 40-second wall limit per command and an 8 GiB
virtual-address-space ceiling. The reader environment and directory
are independent within the same host. The full-suite and cross-host replay
results follow below.

The 2026-12-01 full-suite preflight extracted the same source candidate
to disk-backed storage on Ixtlilton, verified all 903 files and confirmed
that the `MolI_dev@3.14` interpreter resolves PeptideMT from that extract.
The preflight staged the suite command with Pytest Receptor and JUnit
output for the operator-confirmed turn under the site procedure.
[Ixtlilton validation turn](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1) ·
[Manual site procedure](https://git.uibcdf.org/MolI/MolI-Infraestructura/src/branch/main/operations/ixtlilton-local-ci.md#interim-manual-work-on-ixtlilton).

The source archive, manifest, wheels, replay script, original and final
controlled files, and guide and test logs are in
`local_data/design-cycle-checkpoint-2026-12-01`. Its README describes
offline replay. The archive is a local source candidate. See the
[shared development data route](README.md#shared-development-data).

- Source archive SHA-256 `357fd8cc30690a5d9e4278b3c24975f349fb895ab79978d675ec1d7ab4f68e26`
- Retained wheel SHA-256 `36e423d9026bc31989ed5eab20835149717b00e6f7e31d69a46a417359517893`
- Handoff checksum manifest SHA-256 `8720fd7bd404deeb97fd41e99b7e9fc1c5e79b72dfa3fa7283046e5a66ef7f72`

### Ixtlilton full-suite validation

**2026-12-01.** The full `python -m pytest --receptor=llm` suite ran
on the isolated 903-file source candidate in Linux x86_64, Python 3.14.10
and `MolI_dev@3.14`. Ruff and the guide index passed. The first attempt
recorded 582 passes and one failure. The parent-death test encountered
`ProcessLookupError` while reading `/proc/<pid>/status` during process
reaping. The tested polling assertion handled `FileNotFoundError` alone.
An interim focused probe restricted affinity to one logical CPU, which
the fixture's two-CPU admission refused. The full retry retained the
fixture's inherited affinity and the one-CPU quota.
[Polling assertion](../tests/test_hydramp_execution.py).

The retry used a fresh extraction of the same candidate and finished
within the original authorized three-minute window. It recorded **583
passes, zero failures, zero errors and zero skips** in 15.26 seconds
of pytest time. The unit ran for 17.580 seconds with a peak of 693.7 MiB
and zero swap. Both cgroups were collected, and the turn was released.
The ten warnings are the expected adapter refusal controls. The separate
post-run audit verified the 903 input files in each extract. Isolated
Python children generated 21 bytecode cache files in each, which
explains the first whole-directory comparison. The retry used the
original source and tests.
[Turn records](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1).

The two JUnit reports, resource receipts, focused affinity failure and
source audit are in `local_data/design-cycle-full-suite-2026-12-01`.

- Successful run receipt SHA-256 `46b5c4e74395fc2e131791a94175f63f6621f285d05fde3d523cd47b82c0e3a7`
- Successful JUnit SHA-256 `b17ccf6ab4682e3b7869189627b74b47564612ef2e85969ce05082e0b0811837`
- Source audit SHA-256 `a996a95a8406bc3c6fdf7aecbf2251f8a6b6d82a04bc287ec64ce24c14e7900d`

### Cross-host replay on nauta

**2026-12-01.** The exact design-cycle checkpoint was transferred to a
private temporary directory on nauta, a separate Linux x86_64 workstation.
A fresh Python 3.14.4 environment installed the three checkpoint wheels
offline and passed `pip check`. All 103 handoff checksums and 903 extracted
source file digests matched. The saved workflow replay reproduced
`checks/replay.json` byte for byte. These results cover replay of the
held checkpoint on the second host. The full suite ran on Ixtlilton.
The command and receiving receipt are in
`local_data/round-target-selection-2026-12-01`.

- Cross-host replay receipt SHA-256 `e72957fa4a1c2208349749dd2fafed0dc33f855b164cd83b180c678413a7e170`
- Reproduced workflow output SHA-256 `b1bb9dbcb69e50287417eb7d315c88a99c8282a4a001ffdf36e9e32fe18b7090`

## Proposed first target-evidence check

**2026-12-01. Proposal for investigator review.** The first combined
selection should ask whether a candidate has an archived pose with a
verified ligand mapping in a stated target context. The investigator
supplies the target identity or declaration, its source and any required
site. The investigator also decides how this check enters the selection
alternatives alongside the existing functional checks.

The existing receiver attaches a pose after selection. Use that pose in a
later selection over the same candidate occurrences. Verify the source
round and archive reference, and require the exact candidate occurrence
and full proposal record in the receiving pool. Keep the target context
and its source, archive and binding digests, entry and original pose,
frame and state indices in the check evidence. BindingMT owns the pose
mapping. PeptideMT owns the candidate correspondence and the user's
decision. The first check concerns the availability and scope of evidence.
Native scores retain their recorded units and definitions. Reported
affinity retains its own experimental scope.
[Saved target receiving](#saved-target-evidence-alongside-functional-results) ·
[Reported affinity receiving](mdm2_t1a_qualification.md).

The saved HADDOCK3 round and binding files matched the digests in their
installed-readback receipt. The replayed selection has two occurrences
with the same sequence. Only the selected occurrence has a binding. The verified
scope is the ligand. The stored target is a sourced caller declaration.
The site, native problem fields and score definitions are absent. This
fixture can exercise an explicit check for a mapped ligand pose with that
declared target. A requirement for a verified receptor or site remains
unresolved on these files.

| Input to the proposed first check | Expected outcome |
| --- | --- |
| Pinned verified binding for the exact occurrence, with the requested declared target context | Met for the declared-context ligand-pose requirement. |
| Equal sequence at another occurrence with no corresponding binding, or a different target declaration | Unresolved for the requested occurrence and target. |
| Required site or stricter receptor verification absent | Unresolved with the missing scope recorded. |
| Edited source bytes, archive or binding, or a mismatched occurrence record | Refuse the evidence at intake and preserve the diagnosis. |

The existing selector accepts numeric run outputs. An explicit typed
evidence check can reuse its `met`, `not_met` and `unresolved` outcomes
and user-defined alternatives. This availability check has affirmative and
unresolved outcomes. Leave the functional policy and its saved reports
replayable. Review the exact representation and acceptance cases before
implementing any new check or report version. The archive inspection used
saved metadata and zero model or docking calls.

## Verified pose availability in selection

**2026-12-01.** `import_round_docking_assessment` verifies one saved
BindingMT pose binding, including the original file digest, source
round and native archive. It receives the entire ordered source
candidate pool. A matching declared target and reference with a
verified ligand mapping produce the boolean `verified_ligand_pose`
for the bound occurrence. A requirement can include a declared site.
Missing or different context remains unresolved with an explicit
reason. The evaluated view preserves the binding digest and original
pose, frame, state and native score metadata. The matching assessment
can be composed with functional runs over the same exact pool.
[User guide](../docs/content/user/common_assessments.md#use-a-saved-pose-in-a-later-selection).

The selector uses an explicit `equals` comparator with a declared
boolean output. Its report uses `peptidemt.selection_report@2` for a
policy containing boolean checks. Numeric-only reports use the
original schema. An old report and source round were reopened during
the new receiving. The archive's structural scope is ligand mapping
and the target and site describe the saved declaration. The boolean
field carries that availability meaning.

The targeted development check used the held HADDOCK3 archive with
BindingMT `be8858c66b12ebcaa19e73aa3187256e10ebc42b` and MolSysMT
`4326f837d9d8d6cbd3643fc4a4e4b933e571b8d3` in Python 3.14.10. Both
occurrences meet the invented functional check. The policy requiring
a pose selects only the occurrence with the archived binding. A policy
that admits unresolved pose evidence selects both. Requiring a site
produces the recorded `site_not_declared` status on the bound
occurrence. Changing the binding to the other equal-sequence
occurrence fails the original digest check. A fresh process in another
directory replayed both reports and rounds with scientific engine
imports blocked. The check made zero model or docking calls.

The 154 focused tests include the corrected process-death test.
Its polling loop now accepts a process reaped between opening and
reading its status file. Ruff, the guide index, strict Sphinx HTML
and six doctests passed. These checks used CPUs 0 and 1, one numerical
thread, a 40-second wall limit and an 8 GiB virtual-address-space
ceiling per command. Source fingerprints, report files and logs are
in `local_data/round-target-selection-2026-12-01`.

- Source and receiving inputs receipt SHA-256 `762c3db899ec6d6b2e57b20a12eff5bf17c0062cec9b1e2675fb237300e1ceb6`
- Saved policy replay receipt SHA-256 `7b9e2ac2a2df4ace04285b6d2d8479d4b08cbc4cf007ab3525345317062bf3d4`

## Saved pose batches in selection

**2026-12-01.** `import_round_docking_assessments` receives an ordered
set of archived pose bindings into one availability assessment. Each
binding pins its original bytes and native archive. The source round
and full candidate pool are verified once for the batch. The run emits
one result per occurrence with received evidence. One matching pose
satisfies the declared context requirement. Each evaluated view
retains all of that occurrence's supplied bindings and their separate
context outcomes in the requested order. Missing and unmatched
evidence stays unresolved. A repeated native pose for one occurrence
is refused, including a reformatted copy of its binding. An empty
batch retains the pool with unresolved evidence.
[User guide](../docs/content/user/common_assessments.md#use-several-saved-poses-in-one-assessment).

The controlled tests attach separate poses to two same-sequence
occurrences. With a required site the one matching occurrence passes.
With the site unconstrained both pass independently. The held HADDOCK3
archive supplies two distinct verified pose positions for one
occurrence. The replay retains positions 1 and 0 and reports the other
same-sequence occurrence as unresolved. The previous single-pose
combined assessment reproduced byte for byte. The batch policy and
round reproduced from a fresh directory with optional engine imports
blocked. The archive digest stayed intact and the check made zero
model or docking calls.

The 158 focused tests, Ruff, guide index, strict Sphinx HTML and six
doctests passed. The held read used the existing BindingMT and MolSysMT
sources recorded for pose selection above, Python 3.14.10, CPUs 0 and 1,
one numerical thread, a 40-second wall limit and an 8 GiB virtual
address-space ceiling per command. The batch files and validation are
in `local_data/round-pose-batch-2026-12-01`.

- Source and saved round receipt SHA-256 `83596c0dec8705ddd97716ee8bb2a43e3e76418e0ba93573f3a5f52df1d22990`
- Saved batch replay receipt SHA-256 `e66f3c0944e29c5f7fff23b1b9bd138624407247d7157f0be1f9d3e45f9c5d52`

## Saved pose evidence across rounds

**2026-12-01.** `reuse_round_docking_assessment` carries a pinned original
pose run into the complete candidate pool of another verified round. It
accepts a saved single-pose or batch assessment, including an explicitly
chosen run from a composition. It verifies both round sources and the
saved run's original occurrence bindings. The caller declares one-to-one
links between occurrences. PeptideMT compares the exact complete proposal
records before carrying evidence. Changed proposals and missing evidence
retain unresolved outcomes. Unknown addresses and repeated links are refused.
[User guide](../docs/content/user/common_assessments.md#reuse-saved-poses-in-another-round).

The resulting assessment is composable with the destination's functional
runs. The evaluated view keeps the original BindingMT references and declared
context, the source and destination round identities and tokens, and the
original assessment-file digest and run ID. Reuse works from detached JSON
and supports review as candidates move or the pool grows. A redesign with
changed sequence, chemistry or ancestry requires its own evidence. The
investigator continues to choose the selection policy.

The retained pose batch carried original positions 1 and 0 from `input-0`
to `input-2` in a reordered fixture pool. The destination policy selected
that occurrence with the saved poses and a controlled functional value.
The same-sequence entry from a different source, the redesign and the
linked candidate without a prior pose stayed unresolved. A fresh process
reproduced the assessment, selection and round byte for byte with archive
access, engine imports and scientific runtime calls blocked.

The final focused run passed 137 tests in `MolI_dev@3.14` with Python 3.14.10.
Ruff, the guide index, strict Sphinx HTML and six doctests also passed.
The first focused run found a stale validation message for mixed inline
and external policy bindings. The revised diagnostic names both allowed
comparison forms, and the existing regression test passes. Checks ran
serially on CPUs 0 and 1 with one numerical thread, a 40-second wall limit
and an 8 GiB virtual address-space ceiling per command. The inputs, logs and
replay are recorded in `local_data/round-pose-reuse-2026-12-01`.

- Source and validation receipt SHA-256 `b1f03da4bcdceec74920da19dc652be922e92f6b99a4073b30a00e872c832cc9`
- Cross-round replay receipt SHA-256 `1f42aa3e27aae54edb69819b797d0fce1d47066011f16c8fd85ade30fae24cc1`

## Saved functional evidence across rounds

**2026-12-01.** `reuse_round_assessment` verifies the pinned result of one
`assess` action and the original and destination design rounds. The caller
specifies the destination occurrence and intended method fingerprint,
execution description and evaluated view. Method or execution discrepancies
raise an error. Proposal or view discrepancies leave the destination unresolved
with the reason retained. Complete proposal comparison includes origin,
chemistry, context and raw record. This preserves the original method's scope
and the investigator's selection policy.
[User guide](../docs/content/user/common_assessments.md#reuse-a-saved-functional-assessment-in-another-round).

The returned assessment follows the destination order. For a matching
occurrence it keeps the native row values, native identifier, original field
outcomes and failures. The active rows and diagnostics are addressed by the
new occurrence token. Original provider metadata remains attached as source
data, with both round identities and the original result-file digest. An
original result with rows, views or diagnostics scoped outside the assessed
occurrence is refused for transfer. The archived result remains the source
of record. Reuse and subsequent selection operate on saved data.

The held single-action fixture moved `input-0` to `input-2`. Its available
control value and missing native output were preserved. The two held
unavailable and failed results retained their recorded operation outcomes.
The changed redesign was unresolved, and the functional selection used only
the linked result. A separate process reproduced the assessments, selection
and round byte for byte with method construction, adapter dispatch and
optional engine imports blocked.

The focused regression run passed 144 tests in `MolI_dev@3.14` with
Python 3.14.10. Ruff, the guide index, strict Sphinx HTML and six doctests
also passed. Serial checks used CPUs 0 and 1, one numerical thread, a
40-second wall limit and an 8 GiB virtual address-space ceiling per
command. The replay and validation files are in
`local_data/round-assessment-reuse-2026-12-01`.

- Source and validation receipt SHA-256 `9f5c84c08263e38efe7dfc35776bbf18d494a20a6eaaa54d1fbe8c2a608b2df8`
- Cross-round replay receipt SHA-256 `996eab9622d578a69117b4ec6213b37474cf2f11db7e6e352cb055e3ed046202`

## Joint functional and pose review across two rounds

**2026-12-02.** The quickstart combines the carried functional and pose runs
on one verified destination pool and shows the status of each check per
occurrence. The example uses an invented functional marker and an explicit
policy requiring that marker and a verified ligand mapping in the declared
context. It reports the unreturned optional marker separately.
[Quickstart](../docs/content/user/quickstart.md#review-reused-functional-and-pose-evidence).

The held end-to-end case prepares a common first round for the controlled
functional action and the two previously archived BindingMT poses. The
original authorized archive remains read-only. The new binding records
reproduce the saved payloads with the first round's new identity. Receiving
used BindingMT `be8858c66b12ebcaa19e73aa3187256e10ebc42b` and MolSysMT
`8093037139c789b7a4e07645831ebd25ac36d4bf`. The first check assumed distinct
proposal records and stopped. The retained fixture contains identical
records at separate occurrences. The corrected check uses explicit links to
keep their evidence distinct.

The candidate moved from `input-0` to `input-2` with both archived pose
positions, 1 and 0, and the original partial functional result. It was the
only selected occurrence. The other occurrence with the identical record
and the hypothetical redesign remained unresolved. The controlled regression
also checks that a candidate with its own verified pose and a missing
functional result stays outside the selection. Both reused runs reference
the same source and destination round digests.

Replay from a copied directory reproduced the assessment and selection
byte for byte and verified both rounds. It blocked archive access, provider
imports and adapter calls. The quickstart snippet produced the same
assessment, selection and check outcomes. There were zero model or docking
calls. The local check passed 145 focused tests, Ruff, the guide index,
strict Sphinx HTML and six doctests in `MolI_dev@3.14` with Python 3.14.10.
Serial commands used CPUs 0 and 1, one numerical thread, a 40-second wall
limit and an 8 GiB virtual address-space ceiling. Saved round files,
the portable reader and its logs are in `local_data/joint-round-review-2026-12-02`.

- Source and validation receipt SHA-256 `af9cdc207476fdc575f97bafe6f9c1e697a0da5b64c343f9faa30a794aec8524`
- Joint replay receipt SHA-256 `5860fccf798b6ae203b3014723a8d4528b37c00de0e6d6af16093d39433337c9`

## Inspect a saved round for continuation

**2026-12-02.** `review_round` verifies the four saved round files and
returns an overview through the public package. It combines the resolved
check bindings and provider identities with the existing occurrence-level
outcomes, values, reasons and row addresses. Functional and pose lineage
links expose the recorded source round, occurrence, run and result-file
digest. The ordered action list keeps the original requests and reasons.
The saved assessment and selection remain the full evidence record.
[Quickstart](../docs/content/user/quickstart.md#inspect-a-saved-round-before-continuing).

The exact saved first and final rounds of the joint fixture were read from
their four files in a copied directory. The first review retained the
assessment request and its original index. In the final review, `input-2`
kept its functional and pose links to the source `input-0`, and the optional
field kept `missing_native_field`. The linked repeat reported
`no_saved_pose_for_source_occurrence`. Both reads reproduced the same JSON
and the quickstart snippet reproduced the final review. The reader blocked
provider imports and made zero adapter, archive or scientific calls.

The focused run passed 146 tests, Ruff, the guide index, strict Sphinx HTML
and six doctests in `MolI_dev@3.14` with Python 3.14.10. Serial checks used
CPUs 0 and 1, one numerical thread, a 40-second wall limit and an 8 GiB
virtual address-space ceiling per command. The reader, copied inputs and
verification files are in `local_data/round-review-2026-12-02`.

- Source and validation receipt SHA-256 `132e1e4ddd00a71030a1d0abda17e85951bfd7ebb4c61336e4e1c8f2631640ce`
- Saved round review output SHA-256 `cd74b8dd244b766f821a03a28ed9b2816a3f49b9e7fc6ef5e0c42df2668ee93d`

## Consolidated design-cycle source candidate

**2026-12-02.** The second local source candidate uses the tracked base
`b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e` and 22 named overlay paths.
It retains the first candidate's scope with the current API, tests and
user guides, and includes the process-reaping test correction. A separate
extraction verified all 903 files against their byte manifest, and the
post-check audit reproduced that same file inventory.

The extracted source passed 123 focused tests, Ruff, the development-guide
index, strict Sphinx HTML and six doctests in `MolI_dev@3.14` with Python
3.14.10. A clean environment received the two exact dependency wheels
offline and passed the dependency check. It used the extracted PeptideMT
source to reproduce both detached round fixtures byte for byte. The input
files, reports and exact source identities remain available for the wheel
check. The focused checks made zero scientific model or docking calls.

At preflight, Ixtlilton's recorded exclusive turn belonged to Sabueso and
other requests were queued. The complete source suite and the new wheel
build, installation and replay were deferred at preflight. On December 2 at
15:57 Mexico City time, PeptideMT registered its three-minute request behind
the existing queue. The comment was read back against the candidate's
request text. The staged service commands use the same source manifest,
exact inputs and offline dependency wheels.
[Verified turn request](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-13133).

At 17:45 Mexico City time the preflight measured 74.1% idle CPU and
approximately 45.9 GiB of available RAM, with Sabueso's service still active.
The investigator authorized the bounded overlap in session. The automatic
approval review rejected the admission and launch pending confirmation from
the infrastructure operator. The coordination issue recorded the request
for an explicit start and stop time for that overlap.
[Operator confirmation request](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-13198).

The portable candidate and preflight records are in
`local_data/design-cycle-checkpoint-2026-12-02`.

- Source archive SHA-256 `bec58599fafa22dba1d8f378345be80d34d82b1261c5ad015bfa6df42549671c`
- Checkpoint checksum manifest SHA-256 `ec0d895701593f759f5c0f7b54f6b466628da40c225059686ff07c80dcc31972`
- Preflight receipt SHA-256 `4655b5c909e355c318c4d23c1b026628376edf279861e8465fcb45e935362b5e`

### Complete source and installed-wheel validation

The operator confirmed the three-minute overlap with the running services.
The bounded unit ran from 17:58:51 to 17:59:14 Mexico City time, with one CPU
equivalent, one numerical thread, a 2 GiB memory ceiling and zero swap.
Systemd reported exit 0, 23.309 seconds of wall time and a 744.9 MiB memory
peak. The collected unit was inactive and its cgroup was removed. Shell
expansion while preparing the admission comment started the unit after the
operator confirmed in session and before the issue record was posted. It also
inserted the command output into that comment. The edited comment contains
the intended command and the actual chronology. The recorded release
confirms termination. [Corrected admission](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-13204) ·
[Turn release](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-13205).

Pytest Receptor and JUnit record **613 passes**, zero failures, zero errors
and zero skips on the exact 903-file source. The post-run audit verified all
source hashes. Isolated children created 21 bytecode cache files in the
scratch extraction. Ruff and the guide index passed in the same unit.

The local source export built `peptidemt-0.1.0+unknown-py3-none-any.whl`
using the project's fallback version. All 48 packaged files and the runtime
metadata matched the inspected source contract. The fresh Python 3.14.10
installation used the two pinned offline dependency wheels, passed `pip check`
and reproduced both saved workflow outputs byte for byte. The verified wheel,
JUnit and receipts are in `local_data/design-cycle-validation-2026-12-02`.

- Wheel SHA-256 `0fbc635b1a0284f59ee74bd14f33eed7e372a1b5145cb13e46ffc322de006558`
- Complete JUnit SHA-256 `a603a5699ee4428670be88fd96a2e8206c90a8d4888d32ad43f7bc7e0f693364`
- Validation receipt SHA-256 `6079d82a7bdd662f8cd4d669e5dcc5fe56c1da40d871684e03024f2400f2600c`

## Dispatch one verified redesign action

**2026-12-03.** `redesign_round_action` verifies the round and action before
passing the complete selected proposal and new snapshot ID to a supplied
adapter. Its receipt must name the same snapshot and contain exactly one
parent. The existing binding checks that parent's complete record and pins
the returned receipt bytes. The same receiving routes reopen the binding
and carry valid proposals to the next pool with original ancestry and
outcomes. Provider configuration, execution limits and interruption handling
belong to the explicit adapter. [User guide](../docs/content/user/analogue_redesign.md#dispatch-a-redesign-action).

The controlled fixture recorded one call for action 1 on `input-4` in each
case, with ancestry retained when two proposal records entered the next
pool. A completed empty return and an interrupted return both produced
empty pools and kept their distinct statuses and receipt details. The
checks refused a different parent with the same sequence, a mismatched
snapshot, extra receipt parents and an assessment action. A fresh process
in a copied directory verified all three bindings and reproduced their
pools byte for byte with scientific imports blocked and zero adapter calls.
The test adapters made zero model calls.

The affected source passed 131 focused tests, Ruff, the guide index, strict
Sphinx HTML and six doctests in `MolI_dev@3.14` with Python 3.14.10. The
serial checks used CPUs 0 and 1, one numerical thread, an 8 GiB virtual
address-space ceiling and a 40-second wall limit per command. The saved
fixtures, replay reader and logs are in `local_data/round-redesign-dispatch-2026-12-03`.

- Source and validation receipt SHA-256 `c1f1014edbc85a522669b43588361d23ea203bc25fbeb9b02955da04705fa707`
- Replay receipt SHA-256 `e46c702614039256f68a674f804f1ba41f723f6ac73e40eca028585df9ce4738`

## Reuse functional assessments as one run

**2026-12-03.** `reuse_round_assessments` validates both rounds once and
carries distinct source occurrences into the verified destination pool.
Each original result pins its own saved bytes, method, execution and view.
Carried observations must share a provider, bundle and evidence scope.
The derived run keeps the destination order and exact native row values.
Operation failures become occurrence-scoped findings, with each original
run's full diagnostic and provenance retained separately. A shared selection
check can use all carried observations, and `review_round` exposes their
separate source links. [User guide](../docs/content/user/common_assessments.md#reuse-functional-assessments-as-one-run).

The controlled batch selected `input-1` and `input-3` using one score check.
The unavailable operation stayed scoped to `input-0`, and the recorded
field-local condition and unlinked occurrence remained unresolved. Checks
refused duplicate source and destination links, a stale result digest, and
observations from a different bundle. An explicitly changed view remained
unresolved while the other linked observations carried over. A new process
replayed the saved assessment, selection and round byte for byte from a
copied directory. The retained single-action fixture also replayed byte for
byte through the existing API. Replay made zero adapter or model calls.

The affected source passed 156 focused tests, Ruff, the guide index, strict
Sphinx HTML and six doctests in `MolI_dev@3.14` with Python 3.14.10. The
serial commands used CPUs 0 and 1, one numerical thread, an 8 GiB virtual
address-space ceiling and a 40-second wall limit per command. The reader,
rounds and checks are in `local_data/functional-batch-reuse-2026-12-03`.

- Source and validation receipt SHA-256 `12f54eb0e2653b4d756bd92a592dd13d47358452ff177e5df90808e4e9b1c2f4`
- Batch replay receipt SHA-256 `fa350b33ca342e8920be94c3e151dd8bd1f19622ac384acbf10f83a73dbd8a87`

## Close a round with reused and newly assessed proposals

**2026-12-03.** `reuse_round_assessments` accepts pinned results from
explicit assessment actions in the destination round. Combine those
results with earlier matches under one run ID and apply a single
user-supplied check. A supplied result must bind to its original action
and the complete destination pool. All included actions must use the same
configured method and execution description. Scored rows must share
provider, bundle and evidence scope. Each occurrence can contribute from
one action. Saved review shows the distinct original result link for
each occurrence. [User guide](../docs/content/user/common_assessments.md#include-new-results-in-the-same-selection-run).

The controlled round carried two earlier results and assessed one
redesigned child. The redesign adapter ran once. Its complete saved
receipt retained an empty proposal as well as the child chosen for
evaluation. Only the child reached the functional adapter in the new
round. At the fixture's threshold, one carried candidate and the child
were selected. The other carried candidate was below the threshold, and
the child's missing label retained its original reason. Refusal checks
covered overlapping links, changed bytes, evidence from another pool
and an incompatible bundle. A failed assessment of the child left the
two carried results usable.

A fresh Python process in a separate directory reproduced the assessment,
selection, round and review byte for byte. It also recovered the child
from the original redesign receipt. Scientific engine imports and
assessment dispatch were blocked during replay. The preceding reuse-only
fixture reproduced its original output with the extended API. This check
set made zero model calls.

Source validation in `MolI_dev@3.14` with Python 3.14.10 passed 158
focused tests, Ruff, the guide index, strict Sphinx HTML and six doctests.
The commands used CPUs 0 and 1, one numerical thread, an 8 GiB virtual
address-space ceiling and a 40-second wall limit per command. The mixed-round
source, receipts and replay inputs are recorded in
`local_data/mixed-round-2026-12-03`. The
[complete suite and wheel validation](#ixtlilton-validation-of-the-mixed-round)
covers the later frozen candidate containing these changes.

- Replayed round file SHA-256 `92a3faa83af42abead7af3164917bdd42aec43be936417f64d48dd39054a2c06`
- Replayed review SHA-256 `1df6518cbb2345493acf0af64ad2cd0fc86d16c491c29135c1058c40d5e5eb18`

### Runnable mixed-round example

**2026-12-04.** The quickstart provides a downloadable example with its
own synthetic assessment values and one-attempt redesign receipt.
`prepare` requires the user's numeric marker threshold and saves the
previous, current and closed rounds with their source results.
`replay` recovers the redesign child, compares the candidate pool, combines
the pinned assessments and verifies the closed round. The review reports
the missing label of the child independently of selection.
[Quickstart](../docs/content/user/quickstart.md#run-a-mixed-design-round).

Thresholds of 0.7, 0.85 and 1.0 selected respectively the parent and child,
only the child, and an empty shortlist. Altering one saved result caused
a digest error. A fresh process in a separate working directory reproduced
the review byte for byte while disallowing evaluator and redesign calls
and scientific provider imports. The review matched when imported from
the frozen 903-file source candidate as well. In `MolI_dev@3.14` with
Python 3.14.10, 41 focused tests, strict Sphinx HTML and six doctests
passed. The [installed validation](#ixtlilton-validation-of-the-mixed-round)
also covers the example.

- Example review at threshold 0.7, SHA-256 `0cef74a2d42fc0e12f17589949e2e135433dae658534b21452e255a4e7fb4c8d`

### Archive preflight for a user-supplied review policy

**2026-12-04.** The historical R3 archive supplies a retained HydrAMP child
with saved Macrel assessments for the original parent pool and the child.
The preflight read only the 58,533-byte parent assessment member of the
migration ZIP, the previously recovered analogue receipt and the child
assessment. All three SHA-256 values match the original execution evidence.
The analogue receipt keeps ten parent occurrences. Macrel has eight native
parent rows and one native child row. Full proposal correspondence holds
for the parent pool and the returned child, whose original parent is
occurrence 6. The Macrel provider and bundle match across both assessments.
[Original case, limits and spent ledger](hydramp_redesign_R3_qualification.md#executed-outcome-and-interpretation).

The saved assessments use the legacy `ResultSet` schema. The public Macrel
importer keeps their original data and exposes AMP and hemolysis scores,
labels and native category. These historical observations have no
`assess_round_action` receipt. A later round can reference them through
saved-data receiving with their original attribution. The mixed-run API's
exact action and configuration check still applies to its own inputs.
Review using the investigator's chosen policy remains open.

The H4 archive covers a different case. Both analogue arms have zero
native retained children. Its two Macrel-assessed decoded views remain
attempt diagnostics linked to their parents. The preflight made zero
model or provider calls. [H4 saved views and paired outputs](evaluation_and_selection.md#executed-assessment-of-saved-h4-views--2026-11-30).

### R3 parent-relative review inputs

The [saved comparison](../devtools/design_compare.py) verifies the original
R3 receipt against the full parent and child input records. The single
returned child, `input-0`, links to the original parent `input-6`.
The comparison retains all ten parent outcomes. Macrel leaves parent
`input-1` unassessed for an incomplete sequence and parent `input-5`
unassessed for explicit chemistry outside the assessed view.

The [parent-relative receiver](../devtools/design_relative.py) now prepares
this archived case with the original child Macrel run and a derived
child-minus-parent run. The derived AMP and hemolysis score differences
are `-0.27722764015197754` and `+0.1683167815208435`, respectively.
The source results, original model meanings and attribution remain
available for review. The analyst supplies the selection policy.

Both developer commands reproduced the saved outputs byte for byte in
fresh processes with scientific engine imports and dispatch blocked.
The comparison, bindings and preparation receipt are in
`local_data/r3-saved-parent-relative-review-2026-12-04/`. The readback used
zero model calls and applied zero selection policies.

- Prepared assessment SHA-256 `7b0e934985f1b9074fcf0959fbdaa483488a39d4973df0019647654cb77e71f3`
- Preparation receipt SHA-256 `2d83c4589e4a25e03c03a511d215ac8351bd8539fed6619481f75650a5e109be`

### R3 review without a filter

**2026-12-05.** The investigator chose to review the stored model outputs
with the selection decision left open. HydrAMP's native AMP and
low-MIC-class scores both increase for the retained child. Macrel's AMP
score decreases and its AMP label changes from true to false. Macrel's
hemolysis score increases while both native labels remain `NonHemo`.
The saved evidence covers the two models' predictions and parent
outcomes. Paired experimental observations are missing from this case.

Two guarded reads produced the same review bytes. The review makes zero
model calls and leaves the selection policy unset. The review and
verification receipts are in
`local_data/r3-and-continuity-review-2026-12-05/`.

- Review SHA-256 `6f58b647238c2b2762f9b8501fdb93a891ed60bf3b5780f43ff413fcc5d4ee6e`

### Continue a design round from a manual selection

**2026-12-05.** After reviewing the saved assessment, the investigator can
choose occurrence tokens and state a purpose and reasons for follow-up.
`prepare_manual_round` verifies that the choice refers to the reviewed
assessment and pins its file, the manual selection and ordered requests.
`verify_round` and `review_round` reopen the resulting round. Existing
assessment and redesign action APIs use the verified occurrence and request.
An empty selection or request list records a review with no actions.
Policy-based rounds retain their original format and verification.
[User guide](../docs/content/user/common_assessments.md#save-a-round-from-a-manual-selection).

The source validation follows the saved two-round example with a partial
result and checks both fresh-process reopening and the exact policy-based
files against the preceding revision. The focused suite exercises identical
sequences at different occurrences, a changed assessment, empty requests
and recovery through a controlled assessment adapter.

### Reviewing saved evidence by occurrence

**2026-12-28. Local implementation.** The [cookbook example](../docs/content/showcase/candidate_evidence.md)
asks whether two statements about site A describe the same pose. The
invented assessment has two entries with identical sequences, two poses
on the second entry and an incomplete third input. Only one pose declares
A. The observation mentioning A belongs to the other pose. The original
availability field cannot answer the question on its own.

`review_candidate_evidence` builds a detached view of an `AssessmentSet`
using the existing profile notes, composition sources and occurrence
order. Proposal details remain opt-in. Two optional inputs add context.

- A detached `SequenceEvidence` belongs to the explicitly supplied input
  token. The reader checks the sequence and links to matched records,
  retains coverage and conflicts, and keeps each observation with all
  its citations. A reference outside the source selection carries no
  measurement. The reported specimen, assay, comparator and unit stay
  with the observation. Matching a sequence establishes no chemical
  equivalence. Omitting a lookup differs from a search with zero hits.
- A `PoseObservation` identifies a current run and occurrence, the stored
  binding digest, structure index, chemical state index and a source.
  The view preserves the original token on reuse. It rejects ambiguous
  or inconsistent links. Separate sources can disagree. A missing note
  differs from a report that explicitly lists no regions. Partial,
  unresolved and unevaluated reports each require a reason.

The reader checks the supplied references in memory. It cannot authenticate
external notes or reopen an archive. The assessment digest covers only
the original assessment. Keep the lookup and note sources for replay.
PeptideMT treats region labels as text. BindingMT retains responsibility
for structural analysis. The reader computes no geometry, site overlap,
consensus or selection. Existing assessment, round and selection formats
and scientific criteria are unchanged.

**Source identity.** Local files on the working tree based on
[f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28)
include these changes and preceding work.

| File | SHA-256 |
| --- | --- |
| [Public imports](../src/peptidemt/__init__.py) | `a79f050ba1c5d022059bf381d35774da1b00f8e56853b8b377fbb294d820208d` |
| [Snapshot links](../src/peptidemt/evidence.py) | `4e8e2018698bef0da8da704eeb10e2e750683c00495f0a3ad37bf3e165aaa2e2` |
| [Saved pose references](../src/peptidemt/_pose_evidence.py) | `cfd27232be8231c33db9ee3349cb5ce391c81425d3bb6b070aef15dce4b90578` |
| [Occurrence review](../src/peptidemt/evidence_review.py) | `9174ac31f8fc72171981ed2c943abb7e97a60d6393c6a6b1472d421cda9f07f2` |
| [Python example](../examples/candidate_evidence.py) | `8d06e60628b0ac37a90fffa36eab3a0262562c6e2cabe7bdd961dcf2cce362d2` |
| [Invented assessment](../examples/invented_evidence.json) | `0d77d39e3fd47a450d06a80569d26295dc97b7307f122cce11fdfcda42a7ca36` |

**Source checks under D49.** Python 3.14.10 in `MolI_dev@3.14` imported
the editable checkout. Serial jobs used CPUs 0 and 1, one numerical
thread, a 768 MiB sampled aggregate RSS stop, an 8 GiB address space
limit and reserves of 8 GiB available RAM and 2 GiB disk. Each job had
72 seconds wall time, 55 CPU seconds per process and output limits of
32 MiB per file and 96 MiB in total. No model loads, predictions, GPU,
network access or new scientific evaluations were required.

The initial missing-input fixture passed bare `None` to the sequence
reader. The test now supplies `SequenceRecord(None)` under the existing
input contract. All 174 cases in the final focused run passed, including
[shared observations](../tests/test_peptide_evidence_multisource.py),
[detached lookups](../tests/test_evidence.py), [pose reuse and stale links](../tests/test_round_docking.py)
and [fresh-process examples](../tests/test_cookbook.py).

```bash
python -B -m pytest --receptor=llm \
    tests/test_evidence.py tests/test_round_docking.py tests/test_cookbook.py \
    tests/test_assessment_receiving.py tests/test_assessment_composition.py \
    tests/test_design_round_api.py tests/test_import.py \
    tests/test_w2_macrel.py::test_core_import_does_not_initialize_route_or_scientific_providers \
    tests/test_reporting_protocol.py devtools/tests/test_pose_region_controls.py \
    tests/test_peptide_evidence_multisource.py tests/test_peptide_evidence_refresh.py \
    tests/test_dbaasp_evidence_intake.py
```

Ruff checks and formatting passed. All three Python snippets ran and the
short example output matched the page exactly. The shared profile lacked
`myst_parser` on the initial Sphinx attempts. Temporary copies of the
missing extensions from the local Conda cache passed file digest checks.
Strict HTML and doctest builds used Sphinx 9.2.0, MyST 5.1.0 and PyData
Sphinx Theme 0.24.0. The HTML check followed 11 internal links including
both byte-identical downloads. All 20 doctests passed. The
[documentation environment](../devtools/conda-envs/docs_env.yaml) specifies
PyData 0.22.x. These local checks leave that exact environment, the full
manual Linux suite and installed-package qualification open.

### Reviewing candidate identity and saved pose scope

**2026-12-26. Local implementation and checks.** The
[joint case](mdm2_cpp_pilot_feasibility_2026_12_26.md) exposed two
occurrences with null sequences and identical input warnings. The
[review controls](design_pilot_plan_2026_12_26.md#review-regressions)
also exposed the loss of a field-level abstention and a missing site
declaration in the compact policy summary.

- [Candidate review](../docs/content/user/common_assessments.md#distinguish-candidates-with-the-same-or-missing-sequence)
  accepts `include_proposal_details=True` before selection and after
  reopening either kind of round. It carries the proposal's header, source,
  chemistry and context, including recorded redesign ancestry. This is
  opt-in because the source and context can contain private data. The raw
  record stays in the assessment.
- Input warnings identify the legacy Macrel scope. The summary shows each
  run's request scope and failures separately. Policy review reads status
  declarations by version 2 profile, run, token and bound output even
  without a row. The row diagnostic and original outcome stay intact.
- [Pose review](../docs/content/user/common_assessments.md#use-a-saved-pose-in-a-later-selection)
  shows the requirement beside each occurrence. Every supplied binding
  keeps its original token, declaration, scope, context diagnosis and pose
  identifiers. A reused binding keeps the source token even when the
  destination has a different index. Review uses detached data only.

The changes affect summary dictionaries. Existing review printouts and
their hashes belong to the original code. Assessment, selection, request
and round formats, verification, scoring and scientific criteria remain
unchanged. No dependency, provider, quantity or attribution boundary was
added.

**Source identification.** The local changes apply to
[f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28).

| Runtime file | SHA-256 |
| --- | --- |
| [design_round.py](../src/peptidemt/design_round.py) | `4d704cb161eebbac640195c18f86c70b64c6c4f43c643b71ce0bfa6fdd839dfa` |
| [round_docking.py](../src/peptidemt/round_docking.py) | `8d4bfb3774b4643d0551010ee61436655486838005949e6137369c495289e637` |
| [_pose_evidence.py](../src/peptidemt/_pose_evidence.py) | `458b0fb7eab62ac33483c7e354419c28e7eb09c53f78dc8e470df297784c73da` |

**Verification.** Eight of the first 53 focused cases reproduced the
missing review features on the base revision. All 53 passed after the
change. The expanded run passed 231 tests, including swapped source
contexts, a version 1 control, zero and false values, mixed pose batches
and the [documentary pair](../devtools/tests/test_mdm2_cpp_pilot.py).

```bash
python -m pytest --receptor=llm \
  tests/test_import.py tests/test_design_round_api.py \
  tests/test_round_assessment.py tests/test_round_redesign.py \
  tests/test_round_docking.py tests/test_selection_report.py \
  tests/test_assessment_composition.py tests/test_assessment_methods.py \
  tests/test_assessment_receiving.py tests/test_w1_core.py \
  devtools/tests/test_design_round.py devtools/tests/test_design_selection.py \
  devtools/tests/test_mdm2_cpp_pilot.py
```

Fresh processes generated four manual and policy fixtures with empty
and nonempty choices plus the [mixed example](../examples/mixed_design_round.py)
at threshold 0.7. All 34 files matched the Git base byte for byte.
The scratch wheel included all 49 source files unchanged. A fresh
interpreter imported it directly and reopened seven relocated baseline
rounds, preserving the mixed selection of `input-1` and `input-2`. The
wheel used the source export's fallback version. This checks packaging
and replay only. Setuptools warned about the existing license table.

**Saved BindingMT case.** The [December 2 receipt and review](#inspect-a-saved-round-for-continuation)
and all eight input files matched their recorded SHA-256 values. The new
review preserved every original field, type and value in both summaries.
The two poses stayed in order 1, 0 on `input-2` with source `input-0`.
Both summaries agreed on the original target declarations, binding and
archive digests, context findings and ligand-only scope. The other two
occurrences had no poses and stayed unresolved. The check blocked molecular
archive reads, provider imports, subprocesses and network use.

The [BindingMT reader](https://git.uibcdf.org/MolI/bindingmt/src/commit/4bcdfd642b80b3f917153f496e4558cd59d5c76b/bindingmt/h5bdm.py)
still verifies the ligand. Its [whole-complex control](https://git.uibcdf.org/MolI/bindingmt/src/commit/4bcdfd642b80b3f917153f496e4558cd59d5c76b/devguide/validation/haddock3_saved_pose_receiving.md#rehearsal-of-the-peptidemt-evaluation)
requires the native archive. The [separate readback](#checking-both-participants-in-the-saved-tutorial)
below follows the same two bindings back to the original receptor frames.

The shared `MolI_dev@3.14` profile supplied Python 3.14.10, pytest-receptor
`1.2.3+6.g4687c72` and Sphinx 9.2.0. Missing documentation extensions
were copied from the local Conda cache to scratch after checking their
file hashes. The available PyData theme was 0.24.0. The clean
[documentation fixture](../devtools/conda-envs/docs_env.yaml) specifies
0.22.x. The first strict build identified an unresolved local redesign
link. Using its MyST label fixed the link. Strict HTML, eleven doctests
and all three download comparisons passed locally.

Serial checks on CPUs 0/1 used one numerical thread, an 8 GiB host reserve,
a sampled 512 MiB aggregate RSS stop and an 8 GiB address-space limit.
Worker wall limits were 23 seconds for tests and replay and 44 seconds
for documentation. No model, docking engine or GPU ran. The
[complete Linux validation](pause_checkpoint_2026_12_05.md#validation-and-deferred-work)
retains its separate site coordination requirement.

### Checking both participants in the saved tutorial

**2026-12-26. Local source check for [PeptideMT #8](https://git.uibcdf.org/MolI/peptidemt/issues/8)
and [BindingMT #54](https://git.uibcdf.org/MolI/bindingmt/issues/54).** Both
mouse MDM2–p53 poses in the [two-round review](#reviewing-candidate-identity-and-saved-pose-scope)
match their original receptor and peptide coordinates. Exchanging only the
receptors preserves both ligand checks and breaks the complex check.
This answers the file correspondence question in [step 2](design_pilot_plan_2026_12_26.md#2-check-both-participants-and-the-requested-region).
Neither pose declares a site. Regional placement remains unresolved.

The [consumer test](../devtools/tests/test_haddock3_saved_complex.py)
checks the eight round files against both December 2 receipts. It reopens
each original binding with `verify_round_docking` and matches the entire
binding and its file digest to the assessment behind `review_round`.
The evidence belongs to `first/input-0` and follows its explicit link to
`review/input-2`. Both other occurrences stay unresolved.

| Saved order | Pose index | HADDOCK3 native ID | H5MSM frame | Local state |
| --- | ---: | --- | ---: | ---: |
| First | 1 | `run1/03_flexref/flexref_2.pdb` | 0 | 0 |
| Second | 0 | `run1/03_flexref/flexref_1.pdb` | 1 | 0 |

The [BindingMT verifier](https://git.uibcdf.org/MolI/bindingmt/src/commit/bc40121693131cc9904779cec7f6821bfdc0afcd/devguide/validation/data/haddock3_saved_poses/verify_peptide_evaluation.py)
compares the original embedded PDBs with the MolSysMT carrier. All 849
receptor and 144 peptide atom identities and positions match per pose.
The maximum coordinate difference was zero for both roles in both frames.
The two fit measurements reproduced the [owner receipt](https://git.uibcdf.org/MolI/bindingmt/src/commit/bc40121693131cc9904779cec7f6821bfdc0afcd/devguide/validation/data/haddock3_saved_poses/peptide_evaluation_2026-12-01.json)
within its 0.000001 nm tolerance. The fit compares two tutorial outputs.
It supplies no accuracy estimate against human 1YCR.

Both native and carrier index lists match the [stage maps](https://git.uibcdf.org/MolI/bindingmt/src/commit/bc40121693131cc9904779cec7f6821bfdc0afcd/devguide/validation/data/haddock3_saved_poses/stage_lineage_2026-12-01.json.gz)
in participant order. The [earlier preparation](https://git.uibcdf.org/MolI/bindingmt/src/commit/bc40121693131cc9904779cec7f6821bfdc0afcd/devguide/validation/haddock3_saved_pose_receiving.md#atom-correspondence-through-the-archived-stages)
retains partial identity coverage. The receptor has 158 unmatched prepared
hydrogens. The peptide has 117 unmatched submitted and 20 unmatched prepared
hydrogens. State IDs refer to saved geometry. Chemical equivalence across
preparation remains open.

**Control.** The test confirms directly that the peptide coordinates stay
fixed and the receptor coordinates exchange frames. The old bindings reject
the changed archive digest. With the control's own digest,
`bind_round_docking` reproduces both bindings apart from that digest.
The owner verifier rejects the receptor coordinates on the first visited
pose, `flexref_2.pdb`. The public `verified_ligand_pose` result keeps its
original scope. This development check adds no general complex reader,
selector or contact rule.

**Reproduction.** Use the editable sources above with
[BindingMT bc40121](https://git.uibcdf.org/MolI/bindingmt/src/commit/bc40121693131cc9904779cec7f6821bfdc0afcd/bindingmt/h5bdm.py),
[MolSysMT 942c848](https://git.uibcdf.org/MolI/molsysmt/src/commit/942c8483cfcd63ad5dc864c6caf76323359f27c1/molsysmt/__init__.py)
and Gemmi 0.7.5. Set `PEPTIDEMT_TUTORIAL_ROUNDS` to PeptideMT's
[shared data root](README.md#shared-development-data) and
`PEPTIDEMT_TUTORIAL_ARCHIVES` to BindingMT's [shared data root](https://git.uibcdf.org/MolI/bindingmt/src/commit/bc40121693131cc9904779cec7f6821bfdc0afcd/devguide/shared_development_data.md#data-locations).
The test reads `round-review-2026-12-02`, `joint-round-review-2026-12-02`
and the `validation-data-2026-12-04` manifest. It checks the pinned bytes
before using scratch copies. With both variables unset it skips. Supplying
only one fails. Both paths were checked with provider imports and archive
access blocked. Keep temporary files and diagnostics private.

```bash
python -m pytest --receptor=llm devtools/tests/test_haddock3_saved_complex.py
```

| Input | SHA-256 |
| --- | --- |
| Original H5BDM | `42357ca1c57157b4472f3238c64a16697d8e25b9408c1675a9bf1ba701bd175c` |
| Crossed H5BDM | `5f088ab1deb285b5695ac53f6b95a642e7d29320b09142cfc06a641f138e336b` |
| Shared `native_pose_evidence` with both atom maps | `a63edf4d6e1ac65958f5e861e38f0c0408b48c2dd444b9c3efc650c37942b1d0` |
| Final local test | `972259bf9073d10c9e3b460bbcd1b877dd5cdeca7846386e9b2831b17f574114` |

The initial correspondence test passed. The extended check against the
compressed stage maps passed with one test and zero skips. Both runs used
[process supervision](../src/peptidemt/_hydramp_process.py) under D49 in
`MolI_dev@3.14` with Python 3.14.10, offline. Each ran on
CPUs 0/1 with one numerical thread, 90 s wall and 65 s CPU limits, an
8 GiB host reserve, 8 GiB address-space limit, 2 GiB sampled aggregate RSS
stop and 48 MiB output limit. The final run took 5.27 s and peaked at
229,855,232 sampled bytes. No new docking, learned predictions, GPU use,
contact calculation or change to the historical inputs occurred.

### Ixtlilton validation of the mixed round

**2026-12-04.** The 903-file export updates the December 2 design-cycle
overlay from base `b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e`.
The export contains the verified redesign dispatch, functional reuse
batch and mixed-round implementation. Nine exact overlay paths changed.
The downloadable mixed-round example is an additional checked input
to the installed-wheel verification.

The full configured suite passed **625 tests** on Linux x86_64 in
`MolI_dev@3.14` with Python 3.14.10, with no failures, errors or skips.
Pytest Receptor retained ten warnings from the diagnostic controls. Ruff,
formatting and the guide index passed. The post-run file audit verified
the frozen 903 files. Generated bytecode was recorded separately.

The offline build produced `peptidemt-0.1.0+unknown-py3-none-any.whl` using
the declared fallback version for a source export. The wheel's 48 package
files and runtime metadata match the source contract. A fresh environment
with the two pinned dependency wheels passed `pip check`. Three saved
reviews replayed byte for byte. The new installation also ran the
quickstart's prepare and replay steps and matched the recorded review.
Setuptools reported the existing TOML-table license deprecation.

The first two coordination windows were released before running PeptideMT.
The first admission filter missed MolSysViewer's receiving unit and its
record was corrected. MolSysViewer started its prolonged check between the
second registration and PeptideMT's final check. The operator then authorized a separate
three-minute overlap with the prolonged MolSysViewer unit and the use of
`/fast_data_2`. PeptideMT ran for 27.239 seconds with a one-CPU quota on
logical CPUs 0 and 1, one numerical thread, a 2 GiB limit and zero swap.
Systemd reported a 739.6 MiB memory peak. The working directory occupied
451 MiB after exit, including 425 MiB of test temporaries. The unit exited
0, its cgroup was removed, and the turn was released.
[First correction](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-13627) ·
[Second release without launch](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-13629) ·
[Overlap admission](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-13633) ·
[Completed turn](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-13634).

The wheel, validation outputs and complete checkpoint are available in
`local_data/mixed-round-validation-2026-12-04`.

- Frozen source SHA-256 `08df77317ccba7dd1ce8c861b20996428d2d159f26be8c3dbce34a6dcb8517e6`
- Wheel SHA-256 `ce2f3a70fb17f0ba9b88c462df9e488f96f674d6dbecf43b0b4e073326896754`
- JUnit SHA-256 `b2d5299f875aa1f871223790ae99b42d9ae0ca3e36408eb93c97b40400b18c8d`
- Validation receipt SHA-256 `5f7aff59bc9d494e793cd0891c124fff147db6d49af5f55bc5c54ee6598a4e81`
