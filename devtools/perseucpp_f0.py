"""Private F0 development pilot: invented tables/doubles, never real models.

No public provider adapter or descriptor implementation is added. Candidate source
stays in ignored task custody; only selected inference functions are compiled.
"""

import ast
import csv
import hashlib
import io
from dataclasses import dataclass
from pathlib import Path
from types import SimpleNamespace

from peptidemt import (
    AssessmentMethod,
    AssessmentProfile,
    AssessmentRun,
    OutputDefinition,
    Provenance,
    ProviderRow,
)

PIN = "e838b63fdb8125ac155048e75ef7df00b03e059b"
ORIGINAL_SHA256 = "1303279015c2a2ffbc3b683dbe61a810491da08fd1eee4405ce0979312585324"
FEATURE_FUNCTIONS = (
    "group_amino_acid",
    "calculate_ksaagp",
    "calc_properties_test",
    "calc_properties_training",
    "training_matrix",
    "test_matrix",
    "generated_trained_model",
)
IDENTITY = {
    "cpp": {"id": "F0-invented-cpp", "features": ("f0_cpp",)},
    "eff": {"id": "F0-invented-eff", "features": ("f0_eff",)},
}
COLUMNS = ("seq", "prob_cpp", "Classification_cpp", "prob_eff", "Classification_eff")

# Only this inference/control-flow region replaces the original. Scientific
# feature/training functions and tables remain byte-identical in the private copy.
_CANDIDATE = '''def _f0_validate(model, expected, table):
    if model is None or getattr(model, "f0_artificial_only", False) is not True:
        raise ValueError("Only explicit F0 estimator doubles are supported")
    if model.fixture_id != expected["id"]:
        raise ValueError("F0 artifact identity differs")
    if tuple(model.feature_names_in_) != tuple(expected["features"]):
        raise ValueError("F0 feature identity differs")
    if tuple(model.classes_) != (0, 1) or any(type(v) is not int for v in model.classes_):
        raise ValueError("F0 class column identity differs")
    for name in expected["features"]:
        if not name.startswith("f0_") or name not in table.columns:
            raise ValueError("Missing invented feature column")


def _f0_predict(model, table, stage, state):
    state[stage + "_batches_started"] += 1
    state[stage + "_rows_started"] += len(table)
    predicted = model.predict_proba(table[model.feature_names_in_])
    state[stage + "_batches_returned"] += 1
    values = np.asarray(predicted, dtype=float)
    if values.shape != (len(table), 2) or not np.isfinite(values).all():
        raise ValueError("Invalid F0 probability array")
    if ((values < 0) | (values > 1)).any():
        raise ValueError("Invalid F0 probability range")
    state[stage + "_batches_completed"] += 1
    state[stage + "_rows_completed"] += len(table)
    return values[:, 1]


def process_cpps(df_class, model_cpp, model_eff, *, identity):
    """F0-only noninteractive table entry; no loading, features or training."""
    state = {"real_artifact_loads": 0, "stage": "identity", "failure": None,
             "cause_type": None, "efficiency_subset_evaluated": False}
    for stage in ("cpp", "eff"):
        for field in ("batches_started", "batches_returned", "batches_completed",
                      "rows_started", "rows_completed"):
            state[stage + "_" + field] = 0
    table = pd.DataFrame(columns=["seq", "prob_cpp", "Classification_cpp",
                                 "prob_eff", "Classification_eff"])
    try:
        if (len(df_class) > 8 or "seq" not in df_class or df_class.columns[0] != "seq"
                or not df_class["seq"].is_unique):
            raise ValueError("F0 table shape/sequence identity differs")
        if any(not isinstance(s, str) or not s for s in df_class["seq"]):
            raise ValueError("Missing F0 sequence key")
        _f0_validate(model_cpp, identity["cpp"], df_class)
        _f0_validate(model_eff, identity["eff"], df_class)
        if df_class.empty:
            state["stage"] = "evaluated_empty"
            state["efficiency_subset_evaluated"] = True
            return {"table": table, "state": state}
        state["stage"] = "cpp"
        probabilities = _f0_predict(model_cpp, df_class, "cpp", state)
        df_cpp = pd.DataFrame({"seq": df_class.iloc[:, 0], "prob": probabilities,
                              "Classification": [1 if p >= 0.5 else 0 for p in probabilities]})
        table = df_cpp.rename(columns={"prob": "prob_cpp", "Classification": "Classification_cpp"})
        table["prob_eff"] = None
        table["Classification_eff"] = "-"
        eff_df = df_class.merge(df_cpp, on="seq")
        eff_df = eff_df[eff_df["Classification"] == 1].drop(columns=["Classification"])
        state["efficiency_subset_evaluated"] = True
        if not eff_df.empty:
            state["stage"] = "eff"
            probabilities_eff = _f0_predict(model_eff, eff_df, "eff", state)
            df_eff = pd.DataFrame({"seq": eff_df.iloc[:, 0], "prob": probabilities_eff,
                                  "Classification": ["High" if p >= 0.5 else "Low" for p in probabilities_eff]})
            table = df_cpp.merge(df_eff, on="seq", how="left", suffixes=("_cpp", "_eff"))
            table["Classification_eff"] = table["Classification_eff"].fillna("-")
        state["stage"] = "complete"
    except Exception as error:
        state["failure"] = state["stage"] + "_failed"
        state["cause_type"] = type(error).__name__
    return {"table": table, "state": state}
'''


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _functions(text):
    lines = text.splitlines(keepends=True)
    return {
        n.name: "".join(lines[n.lineno - 1 : n.end_lineno])
        for n in ast.parse(text).body
        if isinstance(n, ast.FunctionDef)
    }


def prepare_candidate(original, destination):
    """Create one private copy; refuse changed baseline or an existing target."""
    original, destination = Path(original), Path(destination)
    if digest(original) != ORIGINAL_SHA256:
        raise ValueError("Unreceived original PerseuCPP source")
    text = original.read_bytes().decode()
    nodes = ast.parse(text).body
    process = next(
        n for n in nodes if isinstance(n, ast.FunctionDef) and n.name == "process_cpps"
    )
    menu = next(
        n
        for n in nodes
        if isinstance(n, ast.Expr)
        and isinstance(n.value, ast.Call)
        and isinstance(n.value.func, ast.Name)
        and n.value.func.id == "print"
    )
    lines = text.splitlines(keepends=True)
    candidate = (
        "".join(lines[: process.lineno - 1])
        + _CANDIDATE.replace("\n", "\r\n")
        + "".join(lines[process.end_lineno : menu.lineno - 1])
        + 'if __name__ == "__main__":\r\n    raise SystemExit("Private artificial F0 table entry only; no CLI/model route")\r\n'
    )
    before, after = _functions(text), _functions(candidate)
    if any(before[name] != after[name] for name in FEATURE_FUNCTIONS):
        raise ValueError("Native scientific definition changed")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("xb") as target:
        target.write(candidate.encode())
    return {
        "source_commit": PIN,
        "original_sha256": ORIGINAL_SHA256,
        "candidate_sha256": digest(destination),
        "native_functions_sha256": {
            name: hashlib.sha256(before[name].encode()).hexdigest()
            for name in FEATURE_FUNCTIONS
        },
        "compiled_scope": ("_f0_validate", "_f0_predict", "process_cpps"),
        "real_models_supported": False,
    }


def load_candidate(path, manifest):
    """Compile only the reviewed inference region, not imports/menu/features."""
    if tuple(manifest["compiled_scope"]) != (
        "_f0_validate",
        "_f0_predict",
        "process_cpps",
    ):
        raise ValueError("F0 compilation scope differs")
    if digest(path) != manifest["candidate_sha256"]:
        raise ValueError("F0 candidate source changed")
    import numpy as np
    import pandas as pd

    selected = [
        n
        for n in ast.parse(Path(path).read_text()).body
        if isinstance(n, ast.FunctionDef) and n.name in manifest["compiled_scope"]
    ]
    namespace = {"np": np, "pd": pd}
    exec(
        compile(ast.Module(body=selected, type_ignores=[]), str(path), "exec"),
        namespace,
    )
    return namespace["process_cpps"]


class F0Estimator:
    """Invented scores only; no fit, file load, parameters or biological model."""

    f0_artificial_only = True

    def __init__(self, stage, *, failure=None, classes=(0, 1)):
        self.fixture_id = IDENTITY[stage]["id"]
        self.feature_names_in_ = list(IDENTITY[stage]["features"])
        self.classes_ = classes
        self.failure = failure
        self.calls = []

    def predict_proba(self, table):
        import numpy as np

        self.calls.append({"rows": len(table), "features": tuple(table.columns)})
        if self.failure == "raise":
            raise RuntimeError("Invented F0 stage failure")
        value = table.iloc[:, 0].to_numpy(dtype=float)
        if self.failure == "nonfinite":
            value = np.full(len(table), np.nan)
        return np.column_stack((1 - value, value))


def run_original_control(original, table, cpp, eff):
    """Original inference only, with fake supplies/table; never open a model."""
    if (
        digest(original) != ORIGINAL_SHA256
        or type(cpp) is not F0Estimator
        or type(eff) is not F0Estimator
    ):
        raise ValueError("Unreceived source or non-F0 estimators")
    import pandas as pd

    node = next(
        n
        for n in ast.parse(Path(original).read_text()).body
        if isinstance(n, ast.FunctionDef) and n.name == "process_cpps"
    )
    supplied = []

    def provide(handle):
        model = cpp if not supplied else eff
        supplied.append(model.fixture_id)
        return model

    namespace = {
        "pd": pd,
        "pickle": SimpleNamespace(load=provide),
        "open": lambda *a, **k: "F0 invented handle; no filesystem model",
        "test_matrix": lambda *a: table.copy(),
        "top_features": [],
    }
    exec(
        compile(ast.Module(body=[node], type_ignores=[]), str(original), "exec"),
        namespace,
    )
    namespace["process_cpps"]("invented table only")
    return supplied


def fixture_profile():
    """Artificial receiving profile; not native PerseuCPP scientific admission."""
    return AssessmentProfile(
        "PerseuCPP:F0-invented@2",
        (
            OutputDefinition(
                "cpp_score", "prob_cpp", "Invented F0 CPP score", numeric_text=True
            ),
            OutputDefinition(
                "cpp_label",
                "Classification_cpp",
                "Invented native-shaped CPP label",
                kind="integer",
                numeric_text=True,
            ),
            OutputDefinition(
                "uptake_score",
                "prob_eff",
                "Invented conditional uptake score",
                numeric_text=True,
                missing_values=(None, ""),
            ),
            OutputDefinition(
                "uptake_label",
                "Classification_eff",
                "Invented conditional uptake category",
                kind="category",
                allowed_values=("High", "Low"),
                missing_values=(None, "", "-"),
            ),
        ),
        version=2,
        sequence_field="seq",
        input_contract={
            "alphabet": "ACDEFGHIKLMNPQRSTVWY",
            "min_length": 2,
            "allow_explicit_chemistry": False,
        },
        label_checks=(
            {
                "score": "prob_cpp",
                "label": "Classification_cpp",
                "threshold": 0.5,
                "operator": ">=",
                "positive": "1",
                "negative": "0",
            },
            {
                "score": "prob_eff",
                "label": "Classification_eff",
                "threshold": 0.5,
                "operator": ">=",
                "positive": "High",
                "negative": "Low",
            },
        ),
        details={
            "scope": "Invented F0 receiving rules only; no scientific applicability or native artifact admission."
        },
    )


@dataclass
class FixtureAdapter:
    """Explicit development-only adapter; production package remains unchanged."""

    candidate: Path
    manifest: dict
    table: object
    cpp: object
    eff: object
    last: object = None

    def execute(self, request, execution):
        if (
            execution.route != "PerseuCPP-F0-artificial"
            or execution.settings
            or len(request.inputs) > 8
        ):
            raise ValueError("Only bounded invented F0 execution is supported")
        if any(
            model is not None and type(model) is not F0Estimator
            for model in (self.cpp, self.eff)
        ):
            raise ValueError("Real estimators are outside F0")
        expected = {request.views[t]["sequence"] for t in request.requested_tokens}
        if "seq" not in self.table or set(self.table["seq"]) != expected:
            raise ValueError("Invented table does not cover the declared unique views")
        self.last = load_candidate(self.candidate, self.manifest)(
            self.table.copy(), self.cpp, self.eff, identity=IDENTITY
        )
        state = self.last["state"]
        csv_text = self.last["table"].to_csv(index=False)
        native_rows = list(csv.DictReader(io.StringIO(csv_text)))
        by_view = {row["seq"]: row for row in native_rows}
        statuses = {}
        rows = []
        for token in request.requested_tokens:
            row = by_view.get(request.views[token]["sequence"])
            if row is None:
                continue
            rows.append(ProviderRow(token, row))
            if row["Classification_cpp"] == "0":
                status, reason = (
                    "condition_not_met",
                    "Native-shaped CPP-negative branch",
                )
            elif state["failure"] == "eff_failed":
                status, reason = (
                    "failed",
                    "Invented efficiency stage failed after CPP completion",
                )
            else:
                continue
            statuses[token] = {
                key: {"status": status, "reason": reason}
                for key in ("uptake_score", "uptake_label")
            }
        failure = state["failure"] if state["failure"] != "eff_failed" else None
        return AssessmentRun(
            request.run_id,
            request.method.profile.profile_id,
            tuple(rows),
            Provenance(
                "PerseuCPP-F0-invented",
                self.manifest["candidate_sha256"],
                "controlled-fixture",
            ),
            views=request.views,
            failures=request.failures,
            operation_failure=failure,
            requested_tokens=request.requested_tokens,
            details={
                "scientific_data": False,
                "state": state,
                "output_status": statuses,
                "operation_outcome": "partial"
                if state["failure"] == "eff_failed"
                else "failed"
                if state["failure"]
                else "complete",
                "native_operation_failure": state["failure"],
                "native_csv": csv_text,
                "context_used": (),
                "native_unique_view_order": tuple(self.table["seq"]),
                "occurrence_to_view": {
                    t: request.views[t]["sequence"] for t in request.requested_tokens
                },
                "requested_occurrences": len(request.requested_tokens),
                "native_unique_views": len(self.table),
                "real_model_loads": 0,
                "real_predictions": 0,
                "scientific_credit": 0,
            },
        )


def fixture_method(adapter):
    return AssessmentMethod(
        "PerseuCPP-F0-artificial",
        "PerseuCPP-F0-invented",
        fixture_profile(),
        adapter,
        adapter_id="development-only:F0",
        configuration={
            "candidate_sha256": adapter.manifest["candidate_sha256"],
            "artificial_only": True,
        },
    )
