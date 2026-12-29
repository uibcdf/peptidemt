(developer-guide)=
# Developer guide

The repository's
[developer guide](https://git.uibcdf.org/MolI/peptidemt/src/branch/main/devguide) owns
scientific design, decisions and evidence. User documentation describes the
implemented API and accepted scope. D37 records the investigator's Macrel
acceptance; D35/D36 and M1–M8 retain their approved meanings.

## Working locally

Read root `AGENTS.md`, `MOLSYSSUITE_GUIDE.md` and the relevant provider guides.
Routine development uses `MolI_dev@3.14`, with Conda dependencies and
no-deps editable clones. Inspect interpreter/import origins and distinguish
known shared dependency findings from clean isolated qualification evidence.
Reuse molecular operations from MolSysMT and report provider needs to their owners.

The source package is under `src/peptidemt`, controlled tests under `tests` and
small runnable examples under `examples`. The current tests and full-minor CI
do not execute Macrel models. Real qualification evidence has a separately
authorized host budget and exact bundle. Local test reporting uses
`python -m pytest --receptor=llm`; CI uses the `ci` profile.

## Find the controls behind an example

The [cookbook](../showcase/index.md) starts with files and expected results.
For the underlying checks, use the paths below from the checkout root.
The development tools have their own tests under `devtools/tests/`.
The default pytest discovery path covers `tests/`.

| Question | Where to look |
| --- | --- |
| Do the examples in the checkout appear in the cookbook? | `tests/test_cookbook.py` checks the list of scripts and notebooks. |
| Can repeated inputs and an absent field survive a round trip? | `tests/test_w1_core.py` and `tests/test_assessment_receiving.py` use controlled inputs. |
| Can replay detect a substituted file? | `tests/test_design_round_api.py` and `tests/test_assessment_composition.py` cover round verification and source substitutions. |
| Does every MDM2 observation keep its source and specimen? | `devtools/tests/test_mdm2_p53_review.py` checks the sheet and annotations. `devtools/tests/test_mdm2_cpp_pilot.py` covers the earlier manual decisions. |
| Does the benchmark reproduce the worked report? | `devtools/tests/test_benchmark_report.py` checks plan and results. The exact Markdown comparison needs scikit-learn. `tests/test_benchmark_sources.py` checks invented source records. |
| What can an archive check establish? | `tests/test_round_docking.py` and `tests/test_interface_burial.py` exercise saved correspondence and controlled inputs. |
| Can a reader attribute the observation to one specimen and pose? | `tests/test_evidence.py` checks detached source reports. `tests/test_round_docking.py` reconstructs the invented assessment and checks the pose notes. `tests/test_cookbook.py` runs the example in a fresh process. |

For example, to check the index and both reading exercises, run

```bash
python -m pytest --receptor=llm tests/test_cookbook.py \
  devtools/tests/test_mdm2_p53_review.py devtools/tests/test_mdm2_cpp_pilot.py \
  devtools/tests/test_benchmark_report.py tests/test_benchmark_sources.py
```

These checks exercise the examples and their records. The separate
[study guide](../showcase/case_studies.md) explains what the historical
evidence supports and which original inputs are private.

## Maintaining documentation

The provisional Sphinx/MyST/PyData layout follows MolSysMT and MolSysViewer.
Narrative pages use stable labels and API roles. The API reference extracts
actual installed functions/classes. The site contains no live notebook or
inference execution. The displayed Macrel call needs caller-supplied authorized
limits; the saved-result example only reads original evidence.

With dependencies from `devtools/conda-envs/docs_env.yaml`, build from the root:

```bash
python -B -m sphinx -b html -n -W --keep-going docs docs/_build/html
python -B -m sphinx -b doctest -n -W --keep-going docs docs/_build/doctest
python devtools/devguide_index.py --check
```

See [the source build guide](https://git.uibcdf.org/MolI/peptidemt/src/branch/main/docs/README.md)
for the inspected sibling revisions and dependency fixture. HTML/API/reference
warnings fail the build. Doctests exercise only memory-input examples. Generated
HTML is ignored; build CI retains a preview artifact and deploys no website.

## Evidence and reporting

Keep model identity, fixtures, unrounded outputs, input correspondence and
original producer versions. Archive resolved issue-backed reports and regenerate
their indexes. Acceptance of this exact resource does not authorize another
scientific model, chemistry/preprocessing changes, publication or later increment.

[PeptideMT #6](https://github.com/uibcdf/peptidemt/issues/6) owns this increment's
scientific disposition and delivery. The accepted
[central receipt](https://github.com/uibcdf/molsyssuite/issues/152) is separate
from the model evidence. Reports of broader provider or suite limitations retain
their respective owners.
