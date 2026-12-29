(mdm2-p53-reading)=
# Which specimen did the MDM2–p53 paper measure?

A fluorescent signal and a cellular reporter result can appear to disagree
when you read them under a shared compound name. Check the specimen, cells
and assay in each figure. This example follows two parent names through
three papers and keeps four labelled specimens and three structures separate.

## Open the example

With the development version of PeptideMT installed, open
`examples/mdm2_p53_review.ipynb` in Jupyter and run the cells in order.
For a portable copy, put these three files together in one directory.

- {download}`Notebook <../../../examples/mdm2_p53_review.ipynb>`
- {download}`Python example <../../../examples/mdm2_p53_review.py>`
- {download}`Original review sheet <../../../devguide/evidence/mdm2_cpp_pilot_2026_12_26.json>`

To read the same notes without Jupyter, run the following command from
the checkout root. The example reads local files only.

```bash
python -B -I examples/mdm2_p53_review.py
```

## Inspect the source of an observation

From the checkout root, reopen the annotated copy with the standard
{class}`peptidemt.AssessmentSet` reader. For the downloaded files,
import `load_review` directly from `mdm2_p53_review`.

```python
from examples.mdm2_p53_review import load_review
from peptidemt import AssessmentSet

reading = load_review()
reopened = AssessmentSet.from_json(reading.to_json())
control = reopened.inputs[1]
print(control.proposal.header, control.proposal.context["role"])

for note in reopened.details["parent_notes"][control.token]:
    print(note["source"], note["panel"], note["url"])
    print(note["endpoint"], note["reported"])
    print(note["reading"])
```

The example groups eight observations by the two original occurrence tokens.
The input source identifies the name and chemistry. Each note identifies its
own source. The `reported` text comes from the sheet and `reading` holds the
reviewer's interpretation. The keys under `details` belong to this example.

| What the reader sees | What it means |
| --- | --- |
| No paired control row for [Chang Fig. 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC3767549/) | This sheet has no corresponding measurement. A missing value cannot supply a zero. |
| A recorded lack of disruption in [Wachter Fig. 2g](https://pmc.ncbi.nlm.nih.gov/articles/PMC5386833/) | The observation concerns that reporter interaction. The cause remains open. |
| A different time course in [Li Fig. 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC4269221/) | Keep the reporter context and timing with the observation. |
| A related control under `separate_specimens` | The fluorescence observation belongs to the labelled material in the stated cells. |
| A familiar name in `structures` | Inspect both participants and the entry version. None of these three records places either parent on human MDM2. |

Read `reopened.details["unresolved"]` for the limits across these sources.
The observations leave the location of the intact parents in the reporter
cells unresolved. A name shared across studies cannot establish identical
chemistry or a common batch.

## Keep the original assessment for replay

The example verifies the exact sheet bytes and reconstructs the historical
assessment before creating a separate annotated copy. Both have zero runs.
Keep the original assessment for its historical rounds. The copy has its
own digest and cannot replace that assessment. To check a saved copy against
the example, compare it with a fresh `load_review()` after reading it.
Opening JSON alone checks the data format without checking external sources.

For a separate database of sequence and source records, see
{ref}`peptide-evidence-reader`. The example uses no sequence projection,
database update, model or structure calculation.
