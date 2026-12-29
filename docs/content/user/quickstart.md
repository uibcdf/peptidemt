(user-quickstart)=
# Preparing inputs and selecting saved results

You can prepare proposals and replay selections without installing a scientific
engine. Every supplied occurrence remains distinct, even if sequences repeat.

```{doctest}
>>> from peptidemt import SequenceRecord, prepare_sequences
>>> inputs = prepare_sequences(["ACD", "ACD", "MACD", SequenceRecord(None)])
>>> [item.token for item in inputs]
['input-0', 'input-1', 'input-2', 'input-3']
>>> inputs[0].provider_sequence
'ACD'
>>> inputs[2].issues
('sequence_changing_native_preprocessing',)
>>> inputs[3].issues
('incomplete_sequence',)
```

{class}`peptidemt.SequenceRecord` retains the supplied sequence, full header,
chemical annotations, context, source and raw FASTA record. `None` denotes an
incomplete view; `""` denotes an empty one. Neither implies a molecular realization.
{func}`peptidemt.prepare_sequences` assigns run-local occurrence tokens; pair
them with the result snapshot rather than treating them as global identities.

(read-fasta-example)=
## Reading FASTA through its owner

From the checkout root, run the
{download}`FASTA example <../../../examples/fasta_ingestion.py>` with
the MolSysMT reader installed.

```bash
python -B -I examples/fasta_ingestion.py
```

The script reports three preserved occurrences. It checks that joining the
raw records recovers the original text, including mixed line endings. Two
records share a header and sequence. The last header has no sequence text
and the record keeps its `empty_sequence` diagnostic.

The selected route requires the MolSysMT development capability delivered under
[MolSysMT #513](https://github.com/uibcdf/molsysmt/issues/513). The provider used
by the recorded reader CI is source
`71fbe4f46d3c70e4e973c8025f01752a8c9b1084`; a new public package release is not a
prerequisite for authorized development-source use.

```python
from peptidemt import parse_fasta, prepare_sequences, read_fasta

records = parse_fasta(
    ">full repeated header\r\nAC\r\nD\r\n>full repeated header\nACD\n"
)
inputs = prepare_sequences(records)
# For an existing file: inputs = prepare_sequences(read_fasta("proposals.fasta"))
```

PeptideMT delegates to public `molsysmt.form.file_fasta.parse_records/read_records`.
Full headers, duplicate/empty records, source labels and verbatim record text
survive. Only CR/LF delimit lines; spaces, lowercase, stops and Unicode separators
remain literal. File paths follow the owner's `.fa`/`.fasta` contract.

Nonblank content before a header raises `ValueError` with the owner's diagnostic
as cause. Invalid UTF-8 remains `UnicodeDecodeError` with the owner diagnostic as
cause; other file I/O failures propagate. Unsupported paths retain the owner
argument error. An unavailable or broken provider is not replaced with a local
parser. See {func}`peptidemt.parse_fasta` and {func}`peptidemt.read_fasta`.

(replay-invented-values)=
## Replay invented values for repeated inputs

Run the {download}`five-occurrence example <../../../examples/w1_selection.py>`
from the checkout root. This example needs only PeptideMT.

```bash
python -B -I examples/w1_selection.py
```

All five inputs have the same letters. The script attaches invented values
to each occurrence and reopens the saved data in memory. Compare the tokens
printed by the two policies.

| Policy | Selected in order | Excluded |
| --- | --- | --- |
| `amp-first` | `input-2`, `input-3` | `input-4` |
| `hemolysis-first` | `input-1`, `input-2` | `input-4` |

The tied pair `input-2` and `input-3` keeps its original order. Both policies
exclude `input-4` because the record lacks hemolysis data. An exclusion says
which information is missing. It cannot establish the absent result.

## Replaying results

Download the original JSON in {ref}`macrel-saved-case`, then read it with the
public result API. This reads existing evaluations and performs no inference:

```python
from pathlib import Path
from peptidemt import ResultSet, select

results = ResultSet.from_json(
    Path("qualified-computational.json").read_text(encoding="utf-8")
)
amp = select(results, policy="amp-first", k=3)
hemo = select(results, policy="hemolysis-first", k=3)
print(amp.selected)  # ('input-0', 'input-4', 'input-2')
print(hemo.selected)  # ('input-1', 'input-3', 'input-2')
```

{class}`peptidemt.ResultSet` retains original rows, precision, provenance,
incompatible proposals and diagnosed anomalies. Its `outcomes` explain
per-occurrence eligibility; `anomalies` describe duplicate or unknown output
tokens. A failure or missing value never becomes a negative model prediction.

{func}`peptidemt.select` applies exactly two lexicographic policies:

| Policy | Ordering |
| --- | --- |
| `amp-first` | AMP descending, hemolysis ascending, original occurrence |
| `hemolysis-first` | Hemolysis ascending, AMP descending, original occurrence |

Neither policy adds label filters, deduplication, rounding, score imputation or
a biological acceptance threshold. `k=0` retains ranking but selects nothing.
Inspect exclusions and model meaning before using a selected list for a purpose.

For a caller-defined policy and a portable round with explicit follow-up
actions, see {ref}`common assessments and design rounds <save-and-verify-a-design-round>`.

(run-two-rounds-with-saved-evidence)=
## Run two rounds with saved evidence

Download {download}`design_round_workflow.py <../../../examples/design_round_workflow.py>`
and run it with PeptideMT installed. The example uses invented markers and
four proposal occurrences, including a repeated sequence and an incomplete
record. The values demonstrate the workflow and have no biological meaning.

```bash
python design_round_workflow.py prepare saved-design
python design_round_workflow.py replay saved-design
```

`prepare` creates a new directory. The first policy selects `input-0` and
`input-1`. An explicit request evaluates only `input-1` with the example
adapter. It returns one marker and leaves a second field missing. The second
round combines the saved runs, applies a policy that requires both baseline
and follow-up evidence, and records a proposed `redesign` action for
`input-1`. All four occurrences stay in the assessment.

Copy the whole directory to replay elsewhere. `replay` verifies both rounds
and checks the saved follow-up's digest. It uses
{ref}`verify_assessment_composition <verify-a-saved-composition>` to check the
second assessment byte for byte against the baseline and the recovered
follow-up. Replay needs only the saved files and their expected digest.
The proposed redesign stays in
the request list for review. To adapt the example, replace the controlled
methods, policies and requests with those for your study.

(run-a-mixed-design-round)=
## Run a mixed design round

Download {download}`mixed_design_round.py <../../../examples/mixed_design_round.py>`
and run it with PeptideMT installed. The script creates its own synthetic
inputs, including one saved redesign receipt. Choose the numeric marker
threshold for the final selection.

```bash
python mixed_design_round.py prepare mixed-design --threshold 0.7
python mixed_design_round.py replay mixed-design
```

The previous round saves two assessments. The current round reorders those
proposals, adds one redesigned child and calls the example evaluator only
for that child. With a threshold of `0.7`, the saved selection contains the
child (`input-1`) and its parent (`input-2`). The review shows the child's
missing label and its reason. The numeric marker determines selection,
and the label is displayed for review.

Copy the whole `mixed-design` directory to replay elsewhere. The replay
checks the redesign receipt, compares the destination pool, combines the
saved results and verifies the recorded selection. The JSON review includes
links to each original assessment digest. The replay requires zero evaluator
calls. To try a threshold of `0.85` and select only the child, use a new
output directory. {ref}`API walkthrough <include-new-results-in-the-same-selection-run>`.

(review-reused-functional-and-pose-evidence)=
## Review reused functional and pose evidence together

In a reordered round, use the same destination files to
{ref}`reuse a saved functional assessment <reuse-a-saved-functional-assessment-in-another-round>`
and {ref}`reuse saved poses <reuse-saved-poses-in-another-round>`. Link each result
to the destination occurrence chosen by the investigator. Both assessments
then cover the same ordered candidate pool.

This example uses an invented functional marker and checks for a verified
ligand mapping in the declared target context. Its policy requires both checks
and records the optional marker separately for review.

```python
from peptidemt import compose_assessments, select_assessments

review = compose_assessments(
    [(reused_function, ["previous-functional-run"]), (reused_poses, ["previous-pose"])],
    snapshot_id="second-round-review",
)
policy = {
    "purpose": "Review the function and saved ligand pose of each candidate",
    "checks": {
        "function": {
            "run": "previous-functional-run",
            "output": "marker",
            "operator": ">",
            "threshold": 0.7,
        },
        "pose": {
            "run": "previous-pose",
            "output": "verified_ligand_pose",
            "equals": True,
        },
        "optional": {
            "run": "previous-functional-run",
            "output": "optional_marker",
            "operator": ">",
            "threshold": 0.7,
        },
    },
    "select_when": [{"function": "met", "pose": "met"}],
}
report = select_assessments(review, policy=policy)
for candidate in report.candidates:
    outcomes = {name: check["outcome"] for name, check in candidate["checks"].items()}
    print(candidate["token"], outcomes)
```

In a controlled round, an unchanged candidate can satisfy both required checks
after moving. A repeat with evidence for just its own pose keeps the functional
check unresolved. A new redesign without evidence remains unresolved on both
checks. Inspect the reasons and evaluated views in the report, then
{ref}`save the review as a round <save-and-verify-a-design-round>` with your
chosen action requests.

(inspect-a-saved-round-before-continuing)=
## Inspect a saved round before continuing

To inspect the scores and available evidence before choosing a policy, use
{ref}`review_assessments <inspect-assessments-before-choosing-a-policy>` with
`assessment.json`. You can then
{ref}`save a manually chosen follow-up <save-a-round-from-a-manual-selection>`.

Use `review_round` to reopen the four files from a saved round and inspect
the selection and its requested actions together.

```python
import json
from pathlib import Path

from peptidemt import review_round

folder = Path("saved-design/second")
files = tuple(
    (folder / name).read_bytes()
    for name in ("assessment.json", "selection.json", "requests.json", "round.json")
)
review = review_round(*files)
print(json.dumps(review, ensure_ascii=False, indent=2))
```

The review identifies the run, output and provider behind each policy check.
Use `review_round(*files, include_proposal_details=True)` for the original
headers, sources, chemistry and context, including any redesign ancestry.
Keep private proposal details within their authorized setting.

Each check lists the outcome and available value or unresolved reasons for
the occurrence. Compare the candidate's `sequence` with the check's
`evaluated_sequence`. The row indices point to the saved assessment rows.
For a version 2 profile, a provider can declare a `field_status` with
its reason even when no row was received. An explicit abstention and an
unexplained missing row can both be `unresolved`. Only the former carries
the abstention. A reported zero or `False` remains a value.

For recorded functional or pose reuse, `round_reuse` shows the source
round, source occurrence and saved result digest. The four checked files
remain the full record of the current round. The original receipt supplies
the source evidence for any separate verification of that link.

The `actions` list preserves the order and reasons in the original request
file. Use the saved check outcomes to decide which evaluations or redesigns
to request in a later round.
