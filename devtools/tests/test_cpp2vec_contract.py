"""Controls for the synthetic CPP2Vec assessment boundary."""

import subprocess
import sys

import numpy as np
import pytest

from devtools.cpp2vec_contract import ROUTE, InventedClassifier, synthetic_method
from peptidemt import AssessmentExecution, SequenceRecord, assess


@pytest.fixture
def vocabulary():
    return {
        token: np.arange(index * 256, index * 256 + 200, dtype=np.float64)
        for index, token in enumerate(("AC", "CD", "DX", "XX", "CA", "AX", "DA"))
    }


def run_fixture(inputs, vocabulary, probabilities, classes=(0, 1)):
    classifier = InventedClassifier(probabilities, classes)
    result = assess(
        inputs,
        method=synthetic_method(vocabulary, classifier),
        execution=AssessmentExecution(ROUTE),
        snapshot_id="cpp2vec-invented",
        run_id="cpp2vec-invented-run",
    )
    return result, classifier.batches


def test_ordered_dipeptide_vectors_and_single_row_shape(vocabulary):
    result, batches = run_fixture(["ACD"], vocabulary, ((0.2, 0.8),))
    assert len(batches) == 1 and batches[0].shape == (1, 7000)
    expected = np.concatenate(
        [vocabulary["AC"], vocabulary["CD"], vocabulary["DX"]] + [vocabulary["XX"]] * 32
    )
    np.testing.assert_array_equal(batches[0][0], expected)
    assert result.values[0].passes_checks and result.values[0].value == 0.8
    assert result.runs[0].rows[0].values["predict_proba"] == (0.2, 0.8)


def test_exact_window_uses_final_pair_without_padding(vocabulary):
    result, batches = run_fixture(["ACD" * 12], vocabulary, ((0.75, 0.25),))
    expected_tokens = ["AC", "CD", "DA"] * 11 + ["AC", "CD"]
    expected = np.concatenate([vocabulary[token] for token in expected_tokens])
    np.testing.assert_array_equal(batches[0][0], expected)
    assert result.runs[0].views["input-0"]["sequence"] == "ACD" * 12


def test_multirow_mapping_keeps_duplicates_and_unknown_tokens(vocabulary):
    result, batches = run_fixture(
        [
            SequenceRecord("ACD", header="first"),
            "AD",
            "CA",
            SequenceRecord("ACD", header="last"),
        ],
        vocabulary,
        ((0.9, 0.1), (0.2, 0.8), (0.9, 0.1)),
    )
    assert len(batches) == 1 and batches[0].shape == (3, 7000)
    np.testing.assert_array_equal(batches[0][0], batches[0][2])
    np.testing.assert_array_equal(batches[0][1, :200], vocabulary["CA"])
    assert result.inputs[0].proposal.header == "first"
    assert result.inputs[3].proposal.header == "last"
    run = result.runs[0]
    assert run.failures == {"input-1": "unknown_dipeptide:AD"}
    assert run.operation_failure is None
    assert run.details["feature_row_tokens"] == ("input-0", "input-2", "input-3")
    assert [row.token for row in run.rows] == ["input-0", "input-2", "input-3"]
    assert [row.values["cpp_probability"] for row in run.rows] == [0.1, 0.8, 0.1]


@pytest.mark.parametrize(
    ("sequence", "reason"),
    [
        ("A" * 37, "outside_profile_length_scope"),
        ("", "below_profile_minimum_length"),
        ("aCD", "unsupported_symbols"),
        ("AX", "unsupported_symbols"),
        ("AD", "unknown_dipeptide:AD"),
        (
            SequenceRecord("ACD", chemistry={"c_terminus": "amide"}),
            "unassessed_explicit_chemistry",
        ),
    ],
)
def test_incompatible_occurrences_stay_visible_without_dispatch(
    vocabulary, sequence, reason
):
    result, batches = run_fixture([sequence], vocabulary, ())
    assert batches == []
    assert result.runs[0].failures == {"input-0": reason}
    assert result.runs[0].rows == ()
    expected = sequence.sequence if isinstance(sequence, SequenceRecord) else sequence
    assert result.inputs[0].proposal.sequence == expected


@pytest.mark.parametrize("classes", [(1, 0), (0, 2), (False, True), (0, 1, 2)])
def test_second_column_requires_the_declared_class_order(vocabulary, classes):
    result, batches = run_fixture(["ACD"], vocabulary, ((0.2, 0.8),), classes)
    assert batches == []
    assert result.runs[0].operation_failure == "unexpected_cpp_class_order"
    assert not result.runs[0].rows


@pytest.mark.parametrize(
    "probabilities",
    [((0.8,),), ((0.2, 0.8), (0.1, 0.9)), ((0.2, float("nan")),), ((0.2, 1.1),)],
)
def test_malformed_double_results_are_rejected(vocabulary, probabilities):
    result, batches = run_fixture(["ACD"], vocabulary, probabilities)
    assert len(batches) == 1
    assert result.runs[0].operation_failure == "invalid_invented_probabilities"
    assert not result.runs[0].rows


def test_saved_result_replays_in_fresh_process_without_engines(vocabulary, tmp_path):
    result, batches = run_fixture(
        ["ACD", "AD", "CA"], vocabulary, ((0.25, 0.75), (0.8, 0.2))
    )
    assert len(batches) == 1
    saved = tmp_path / "invented-assessment.json"
    saved.write_text(result.to_json(), encoding="utf-8")
    readback = """
import importlib.abc
import sys
from pathlib import Path

class BlockEngines(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if name.split(".")[0] in {"numpy", "gensim", "sklearn", "torch", "devtools"}:
            raise AssertionError("Unexpected import in replay: " + name)

sys.meta_path.insert(0, BlockEngines())
from peptidemt import AssessmentSet

text = Path(sys.argv[1]).read_text(encoding="utf-8")
result = AssessmentSet.from_json(text)
run = result.runs[0]
assert result.to_json() == text
assert run.provenance.evidence_kind == "controlled-fixture"
assert run.failures == {"input-1": "unknown_dipeptide:AD"}
assert [r.token for r in run.rows] == ["input-0", "input-2"]
assert [v.value for v in result.values if v.passes_checks] == [0.75, 0.2]
assert run.details["synthetic_classifier_calls"] == 1
assert run.details["real_model_loads"] == run.details["real_predictions"] == 0
"""
    subprocess.run(
        [sys.executable, "-IB", "-c", readback, str(saved)], check=True, timeout=10
    )
