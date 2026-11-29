"""Development-only CPP2Vec receiving with invented vectors and probabilities."""

from dataclasses import dataclass, field

import numpy as np

from peptidemt import (
    AssessmentMethod,
    AssessmentProfile,
    AssessmentRun,
    OutputDefinition,
    Provenance,
    ProviderRow,
)

ROUTE = "cpp2vec-synthetic"
REFERENCE_REVISION = "382fe718b6404b1b43826ded3d4939f1c5fa8319"
WINDOW = 36
VECTOR_SIZE = 200
FEATURE_COUNT = (WINDOW - 1) * VECTOR_SIZE
CLASS_ORDER = (0, 1)


@dataclass
class InventedClassifier:
    """Return supplied rows and record the matrix passed by the fixture adapter."""

    probabilities: tuple
    classes_: tuple = CLASS_ORDER
    batches: list = field(default_factory=list, init=False)

    def predict_proba(self, features):
        self.batches.append(features)
        return self.probabilities


def _feature_row(sequence, vocabulary):
    padded = sequence.ljust(WINDOW, "X")
    tokens = (padded[index : index + 2] for index in range(WINDOW - 1))
    vectors = [vocabulary[token] for token in tokens]
    row = np.asarray(vectors, dtype=np.float64)
    if row.shape != (WINDOW - 1, VECTOR_SIZE) or not np.isfinite(row).all():
        raise ValueError("Invalid invented vocabulary vector")
    return row.reshape(FEATURE_COUNT)


@dataclass
class SyntheticAdapter:
    vocabulary: dict
    classifier: InventedClassifier

    def execute(self, request, execution):
        if (
            execution.route != ROUTE
            or execution.settings
            or len(request.inputs) > 8
            or type(self.classifier) is not InventedClassifier
        ):
            raise ValueError("This route supports at most eight invented occurrences")

        failures = {}
        tokens = []
        features = []
        for token in request.requested_tokens:
            try:
                row = _feature_row(request.views[token]["sequence"], self.vocabulary)
            except KeyError as error:
                failures[token] = f"unknown_dipeptide:{error.args[0]}"
            else:
                tokens.append(token)
                features.append(row)

        batch = np.asarray(features, dtype=np.float64).reshape(-1, FEATURE_COUNT)
        rows = ()
        failure = None
        calls = 0
        if tokens:
            classes = self.classifier.classes_
            if (
                any(type(label) is not int for label in classes)
                or classes != CLASS_ORDER
            ):
                failure = "unexpected_cpp_class_order"
            else:
                calls = 1
                probabilities = np.asarray(self.classifier.predict_proba(batch))
                if (
                    probabilities.shape != (len(tokens), len(CLASS_ORDER))
                    or probabilities.dtype.kind not in "fiu"
                    or not np.isfinite(probabilities).all()
                    or (probabilities < 0).any()
                    or (probabilities > 1).any()
                ):
                    failure = "invalid_invented_probabilities"
                else:
                    rows = tuple(
                        ProviderRow(
                            token,
                            {
                                "sequence": request.views[token]["sequence"],
                                "predict_proba": tuple(float(x) for x in values),
                                "cpp_probability": float(values[1]),
                            },
                        )
                        for token, values in zip(tokens, probabilities, strict=True)
                    )
        return AssessmentRun(
            request.run_id,
            request.method.profile.profile_id,
            rows,
            Provenance(ROUTE, "invented-fixture", "controlled-fixture"),
            views=request.views,
            failures=failures,
            operation_failure=failure,
            requested_tokens=request.requested_tokens,
            details={
                "feature_shape": batch.shape,
                "feature_row_tokens": tuple(tokens),
                "synthetic_classifier_calls": calls,
                "real_model_loads": 0,
                "real_predictions": 0,
            },
        )


def synthetic_method(vocabulary, classifier):
    """Bind the development fixture through the common assessment entry point."""
    profile = AssessmentProfile(
        "cpp2vec-invented@1",
        (
            OutputDefinition(
                "cpp_probability",
                "cpp_probability",
                "Invented CPP score for receiving tests",
                minimum=0.0,
                maximum=1.0,
            ),
        ),
        sequence_field="sequence",
        input_contract={
            "alphabet": "ACDEFGHIKLMNPQRSTVWY",
            "min_length": 1,
            "max_length_exclusive": WINDOW + 1,
            "allow_explicit_chemistry": False,
        },
    )
    return AssessmentMethod(
        ROUTE,
        "CPP2Vec-development-fixture",
        profile,
        SyntheticAdapter(vocabulary, classifier),
        adapter_id="development-only:cpp2vec",
        configuration={
            "reference_revision": REFERENCE_REVISION,
            "sequence_window": WINDOW,
            "dipeptide_vector_size": VECTOR_SIZE,
            "expected_class_order": CLASS_ORDER,
            "cpp_column": 1,
        },
    )
