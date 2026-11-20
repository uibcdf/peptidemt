"""Explicit native PerseuCPP CPU adapter; scientific engines stay in the child."""

import json
import os
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from uuid import uuid4

from ._assessment_process import worker_diagnostics
from ._data import decode, encode, freeze, mapping, nonempty_text
from ._hydramp_process import source_manifest, supervise
from .assessment_methods import AssessmentMethod
from .assessment_profiles import perseucpp_assessment_profile
from .hydramp import _digest_text, _manifest
from .lightcpp import PythonAssessmentExecution
from .perseucpp_receiving import import_perseucpp_assessments
from .results import Provenance

HEADER = "seq,prob_cpp,Classification_cpp,prob_eff,Classification_eff\n"


@dataclass(frozen=True)
class PerseuCPPBundle:
    """Explicit local bytes/runtime identity; construction performs no file I/O.

    The selected route is the reviewed native 546/5-feature Extra Trees protocol.
    Identities and use_reference are caller declarations, not scientific admission.
    Paths are excluded from the scientific description to allow relocation.
    """

    source_root: str
    source_sha256: object
    cpp_model_path: str
    cpp_model_sha256: str
    efficiency_model_path: str
    efficiency_model_sha256: str
    cpp_feature_sha256: str
    efficiency_feature_sha256: str
    expected_versions: object
    source_commit: str
    python_version: str
    use_reference: str

    def __post_init__(self):
        for name in (
            "source_root",
            "cpp_model_path",
            "efficiency_model_path",
            "source_commit",
            "python_version",
            "use_reference",
        ):
            nonempty_text(getattr(self, name), name)
        for name in ("source_root", "cpp_model_path", "efficiency_model_path"):
            if not Path(getattr(self, name)).is_absolute():
                raise ValueError("Source/model paths must be absolute")
        object.__setattr__(self, "source_sha256", _manifest(self.source_sha256))
        if not {"PERSEUcpp.py", "utils.py"} <= set(self.source_sha256):
            raise ValueError(
                "Source manifest must include native script and utility tables"
            )
        for name in (
            "cpp_model_sha256",
            "efficiency_model_sha256",
            "cpp_feature_sha256",
            "efficiency_feature_sha256",
        ):
            _digest_text(getattr(self, name))
        versions = mapping(self.expected_versions)
        if not {
            "numpy",
            "pandas",
            "scipy",
            "scikit-learn",
            "biopython",
            "joblib",
            "threadpoolctl",
        } <= set(versions):
            raise ValueError("Exact selected scientific runtime versions are required")
        for value in versions.values():
            nonempty_text(value, "distribution version")
        object.__setattr__(self, "expected_versions", versions)

    def describe(self):
        return {
            "source_sha256": self.source_sha256,
            "cpp_model_sha256": self.cpp_model_sha256,
            "efficiency_model_sha256": self.efficiency_model_sha256,
            "cpp_feature_sha256": self.cpp_feature_sha256,
            "efficiency_feature_sha256": self.efficiency_feature_sha256,
            "expected_versions": self.expected_versions,
            "source_commit": self.source_commit,
            "python_version": self.python_version,
            "use_reference": self.use_reference,
            "native_protocol": "ExtraTrees 546/5 features; original inclusive 0.5 thresholds",
        }


def _native_method(bundle):
    if not isinstance(bundle, PerseuCPPBundle):
        raise TypeError("bundle must be PerseuCPPBundle")
    return AssessmentMethod(
        "perseucpp:cpp-and-conditional-efficiency",
        "PerseuCPP",
        perseucpp_assessment_profile(),
        _PerseuCPPAdapter(bundle),
        adapter_id="peptidemt.perseucpp@1",
        configuration=bundle.describe(),
        capabilities={
            "outputs": ("cpp_score", "cpp_label", "uptake_score", "uptake_label"),
            "context_inputs": (),
            "qualification": "caller-declared",
            "batch_policy": "One CPP batch per unique sequence view; efficiency only on CPP positives",
            "evaluation_unit": "One unique sequence in one model stage; duplicates create no additional evaluations",
        },
    )


def _execute_worker(request, execution, bundle):
    limits = execution.limits
    with tempfile.TemporaryDirectory(
        prefix="peptidemt-perseu-", dir=limits.temporary_root
    ) as name:
        directory = Path(name)
        (directory / "tmp").mkdir()
        # A short alias avoids Python 3.14 Unix-socket TMPDIR fallback even when
        # the caller's retained-output parent path is long. Real bytes stay here.
        alias = Path(tempfile.gettempdir()) / ("pmt-" + uuid4().hex[:12])
        # gettempdir may itself be long; /tmp is the explicit Linux socket root.
        alias = Path("/tmp") / alias.name
        alias.symlink_to(directory / "tmp", target_is_directory=True)
        try:
            packet = {
                "schema": "peptidemt.perseucpp_request@1",
                "parent_pid": os.getpid(),
                "bundle": {
                    **bundle.describe(),
                    "source_root": bundle.source_root,
                    "cpp_model_path": bundle.cpp_model_path,
                    "efficiency_model_path": bundle.efficiency_model_path,
                },
                "consumer_source_sha256": source_manifest(Path(__file__).parent),
                "limits": asdict(limits),
                "short_temporary_alias": str(alias),
                "records": tuple(
                    {"token": t, "sequence": request.views[t]["sequence"]}
                    for t in request.requested_tokens
                ),
            }
            path = directory / "request.json"
            path.write_text(json.dumps(encode(freeze(packet))))
            with (
                (directory / "stdout.log").open("wb") as stdout,
                (directory / "stderr.log").open("wb") as stderr,
            ):
                observed = supervise(
                    [
                        execution.worker_python,
                        "-I",
                        "-B",
                        "-m",
                        "peptidemt._perseucpp_worker",
                        str(path),
                    ],
                    directory,
                    limits,
                    include_supervisor_rss=True,
                    stdout=stdout,
                    stderr=stderr,
                )
            response = {}
            for filename in ("response.json", "state.json"):
                p = directory / filename
                if p.is_file() and p.stat().st_size <= limits.max_output_bytes:
                    try:
                        value = decode(json.loads(p.read_text()))
                        if filename == "state.json":
                            response["state"] = value
                        else:
                            response.update(value)
                    except (ValueError, TypeError):
                        response["failure"] = "worker_response_invalid"
            state = response.get("state", {})
            if not response.get("csv_text") and state.get("cpp_batches_completed"):
                from ._hydramp_process import sha256

                for stage in ("eff", "cpp"):
                    checkpoint = directory / ("completed-" + stage + ".csv")
                    if (
                        state.get(stage + "_batches_completed")
                        and checkpoint.is_file()
                        and checkpoint.stat().st_size <= limits.max_output_bytes
                        and sha256(checkpoint) == state.get(stage + "_csv_sha256")
                    ):
                        response["csv_text"] = checkpoint.read_bytes().decode("utf-8")
                        response["generated_from_completed_CPP"] = True
                        response["row_tokens"] = tuple(
                            {
                                "record_index": i,
                                "tokens": tuple(
                                    t
                                    for t in request.requested_tokens
                                    if request.views[t]["sequence"] == sequence
                                ),
                            }
                            for i, sequence in enumerate(state.get("native_order", ()))
                        )
                        break
            response["supervision"] = observed
            response["ledger_complete"] = not bool(observed.get("failure"))
            response["diagnostics"] = worker_diagnostics(directory, limits, observed)
            response["failure"] = observed.get("failure") or response.get("failure")
            if not response.get("state") and not response.get("failure"):
                response["failure"] = "missing_worker_response"
            return response
        finally:
            if alias.is_symlink() and alias.resolve() == (directory / "tmp").resolve():
                alias.unlink()


def _attribution(request, bundle, state):
    from importlib.metadata import PackageNotFoundError, version

    from ._attribution import AttributionWarning, _capture

    operations = []
    if state.get("features_completed"):
        operations.append("native_features")
    for stage in ("cpp", "eff"):
        if state.get(stage + "_rows_completed", 0):
            operations.append("native_" + stage + "_prediction")
    if not operations:
        return None
    try:
        observed_version = version("peptidemt")
    except PackageNotFoundError:
        observed_version = "uninstalled-source"
    refs = [
        {
            "item": {
                "id": "software:PerseuCPP:" + bundle.source_commit,
                "type": "software",
                "title": "PerseuCPP",
                "version": bundle.source_commit,
                "url": "https://github.com/goalmeida05/PERSEU",
            },
            "roles": ["executed_software"],
            "context": {"completed_operations": operations},
        },
        {
            "item": {
                "id": "doi:10.1093/bioadv/vbaf213",
                "type": "article",
                "title": "PerseuCPP: a machine learning strategy to predict cell-penetrating peptides and their uptake efficiency",
                "doi": "10.1093/bioadv/vbaf213",
            },
            "roles": ["software_description"],
            "context": {"completed_operations": operations},
        },
    ]
    return _capture(
        operations,
        refs,
        {"name": "PeptideMT", "version": observed_version},
        request.snapshot_id,
        "peptidemt.assess",
        AttributionWarning,
    )


@dataclass(frozen=True)
class _PerseuCPPAdapter:
    bundle: PerseuCPPBundle

    def execute(self, request, execution):
        if not isinstance(execution, PythonAssessmentExecution):
            raise TypeError("PerseuCPP requires PythonAssessmentExecution")
        limits = execution.limits
        sequences = [request.views[t]["sequence"] for t in request.requested_tokens]
        response = {
            "state": {"loads_started": 0, "loads_completed": 0, "features_completed": 0}
        }
        if (
            len(sequences) > limits.max_records
            or len(set(sequences)) > limits.max_model_evaluations
            or sum(
                len(s.encode()) + len(t.encode())
                for t, s in zip(request.requested_tokens, sequences, strict=True)
            )
            > limits.max_input_bytes
        ):
            response["failure"] = "input_or_evaluation_limit"
        elif sys.platform != "linux":
            response["failure"] = "unsupported_host"
        else:
            response = _execute_worker(request, execution, self.bundle)
        state = response.get("state", {})
        details = {
            "state": state,
            "supervision": response.get("supervision", {}),
            "ledger_complete": response.get("ledger_complete", False),
            "retries": 0,
            "context_used": (),
            "context_scope": "native sequence-only CPP/conditional efficiency",
            "source_root": self.bundle.source_root,
            "native_operation_failure": response.get("failure"),
            "failure_type": response.get("cause_type"),
            "diagnostics": response.get("diagnostics", {}),
            "operation_outcome": response.get("operation_outcome", "failed"),
            "generated_from_completed_CPP": response.get(
                "generated_from_completed_CPP", False
            ),
        }
        if "matrix_csv" in response:
            details["native_feature_csv"] = response["matrix_csv"]
        if "original_result_csv" in response:
            details["original_native_result_csv"] = response["original_result_csv"]
        credit = _attribution(request, self.bundle, state)
        if credit is not None:
            details["attribution"] = credit
        failure = response.get("failure")
        statuses = {}
        if failure and state.get("cpp_batches_completed") and response.get("csv_text"):
            # CPP prefix remains received; failure applies only to positive
            # efficiency fields. Receiving derives ordinary negative absence.
            for token in request.requested_tokens:
                if request.views[token]["sequence"] in state.get(
                    "positive_sequences", ()
                ) and state.get("eff_rows_completed", 0) < len(
                    state.get("positive_sequences", ())
                ):
                    statuses[token] = {
                        key: {
                            "status": "failed",
                            "reason": "Efficiency stage did not complete: " + failure,
                        }
                        for key in ("uptake_score", "uptake_label")
                    }
            failure = None
            details["operation_outcome"] = "partial"
        details["output_status"] = statuses
        rows = {
            entry["record_index"]: tuple(entry["tokens"])
            for entry in response.get("row_tokens", ())
        }
        return import_perseucpp_assessments(
            response.get("csv_text", HEADER),
            request.inputs,
            snapshot_id=request.snapshot_id,
            run_id=request.run_id,
            provenance=Provenance(
                "PerseuCPP",
                request.method.fingerprint,
                "native",
                details={"observed": state},
            ),
            views=request.views,
            row_tokens=rows,
            requested_tokens=request.requested_tokens,
            failures=request.failures,
            operation_failure=failure,
            details=details,
        ).runs[0]
