"""Portable P1 exchange and owner boundaries with invented data."""

import builtins
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from peptidemt.interface import InterfaceInputError, _digest, _file_digest, _portable
from peptidemt.interface_context import InterfaceContext, export_interface_context


@pytest.fixture
def inputs(tmp_path, monkeypatch):
    files = {
        "original_h5msm": tmp_path / "original.h5msm",
        "derivative_h5msm": tmp_path / "derivative.h5msm",
        "atom_map_path": tmp_path / "map.json",
        "burial_result_path": tmp_path / "burial.json",
    }
    original, derivative, atom_map, result = files.values()
    original.write_text("original")
    derivative.write_text("derivative")
    result.write_text("saved result")
    forward = [2, 3, 0, 1]
    atom_map.write_text(
        json.dumps(
            {
                "schema": "molsysmt.atom_map@1",
                "source_to_output_atom_indices": forward,
                "source_atom_ids": list("abcd"),
                "output_atom_ids": list("cdab"),
                "source_atom_names": ["C", "H", "C", "H"],
                "output_atom_names": ["C", "H", "C", "H"],
            }
        )
    )
    original_members = {"peptide": [0, 1], "partner": [2, 3]}
    derivative_members = {"peptide": [2, 3], "partner": [0, 1]}
    observation = {
        "source_id": "opaque:original",
        "record_id": "original-record",
        "analysis_id": "original-analysis",
        "producer": {"bindingmt_version": "invented"},
    }
    owner_calls = []

    def metadata(system, **options):
        if options.get("n_atoms"):
            return 4, 1
        if options.get("structure_chemical_state_index"):
            return [0]
        if options.get("coordinates"):
            if system == "original":
                return [[[0, 0, 0], [1, 0, 0], [4, 0, 0], [5, 0, 0]]]
            return [[[4, 0, 1], [5, 0, 1], [0, 0, 0], [1, 0, 0]]]
        assert options["element"] == "atom"
        return {
            "atom_id": list("abcd" if system == "original" else "cdab"),
            "atom_name": ["C", "H", "C", "H"],
            "atom_type": ["C", "H", "C", "H"],
            "group_index": [0, 0, 1, 1] if system == "original" else [1, 1, 0, 0],
        }

    def read_carrier(path):
        owner_calls.append("carrier")
        return Path(path).read_text()

    msm = SimpleNamespace(
        get=metadata,
        h5msm=SimpleNamespace(read=read_carrier),
        element=SimpleNamespace(atom=SimpleNamespace()),
        compose_atom_maps=lambda maps: maps[0],
        pyunitwizard=SimpleNamespace(get_value=lambda value, *, to_unit: value),
    )
    monkeypatch.setattr("peptidemt._molsysmt._load_molsysmt", lambda: msm)

    class ArgumentError(ValueError):
        pass

    def check_burial_context(system, *, source_id):
        owner_calls.append("burial")
        if system != "original" or source_id != observation["source_id"]:
            raise ArgumentError("incorrect source")
        return {
            **observation,
            "owner": "bindingmt",
            "definition": "invented",
            "structure_index": 0,
            "chemical_state_index": 0,
            "participants": original_members,
        }

    def read_result(path, *, experimental):
        assert experimental and path.read_text() == "saved result"
        return SimpleNamespace(check_burial_context=check_burial_context)

    monkeypatch.setitem(
        sys.modules,
        "bindingmt",
        SimpleNamespace(
            BindingInterface=SimpleNamespace(read=read_result),
            exceptions=SimpleNamespace(ArgumentError=ArgumentError),
        ),
    )
    config = {
        "original": {
            "structure_index": 0,
            "chemical_state_index": 0,
            "participants": original_members,
        },
        "derivative": {
            "structure_index": 0,
            "chemical_state_index": 0,
            "participants": derivative_members,
        },
        "burial": observation,
        "moved_source_atom_indices": [2, 3],
    }
    return files, config, owner_calls


def test_detached_relocation_and_checked_result(inputs, tmp_path, monkeypatch):
    files, config, owner_calls = inputs
    record = export_interface_context(**files, **config)
    declaration_path = tmp_path / "context.json"
    record.save(declaration_path)
    with pytest.raises(FileExistsError):
        record.save(declaration_path)
    for key, path in files.items():
        files[key] = path.rename(path.with_name(f"renamed-{path.name}"))

    original_import = builtins.__import__

    def block_providers(name, *args, **kwargs):
        if name in {"bindingmt", "molsysmt"}:
            pytest.fail("Detached reading imported a provider")
        return original_import(name, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(builtins, "__import__", block_providers)
        before = owner_calls.copy()
        restored = InterfaceContext.read(declaration_path)
        assert owner_calls == before
    assert restored.data == record.data
    assert [p["name"] for p in restored.data["original"]["participants"]] == [
        "peptide",
        "partner",
    ]
    checked = restored.validate(**files)
    assert checked["declaration_sha256"] == record.data["content_sha256"]
    assert checked["checked_original_burial"]["record_id"] == "original-record"
    assert checked["moved_derived_atom_indices"] == (0, 1)
    assert checked["derived_burial"] == {
        "status": "unavailable",
        "reason": "not_evaluated",
        "value": None,
    }
    assert checked["monomer"] is checked["confidence"] is None


def test_rehashed_map_cannot_move_atoms_across_declared_participants(inputs):
    files, config, _ = inputs
    record = export_interface_context(**files, **config)
    body = _portable(record.data)
    del body["content_sha256"]
    atom_map = files["atom_map_path"]
    forged = json.loads(atom_map.read_text())
    forged["source_to_output_atom_indices"] = [0, 3, 2, 1]
    atom_map.write_text(json.dumps(forged))
    body["relation"]["atom_map_sha256"] = _file_digest(atom_map)
    body["relation"]["source_to_derived_atom_indices"] = [0, 3, 2, 1]
    invalid = InterfaceContext({**body, "content_sha256": _digest(body)})
    with pytest.raises(InterfaceInputError, match="changes participant membership"):
        invalid.validate(**files)


@pytest.mark.parametrize(
    ("field", "value", "diagnosis"),
    [
        ("record_id", "other-record", "Saved burial identity differs"),
        ("source_id", "other-label", "incorrect source"),
    ],
)
def test_matched_bytes_still_require_the_right_observation(
    inputs, field, value, diagnosis
):
    files, config, _ = inputs
    config["burial"] = {**config["burial"], field: value}
    with pytest.raises(InterfaceInputError, match=diagnosis):
        export_interface_context(**files, **config)


@pytest.fixture
def lineage_declaration(inputs):
    files, config, _ = inputs
    body = _portable(export_interface_context(**files, **config).data)
    body.pop("content_sha256")
    body["schema"] = "peptidemt.interface_context@2"
    body["relation"].update(
        attachment_report_sha256="2" * 64,
        source_to_derived_atom_indices=[0, -1, 1, 2],
        derived_to_source_atom_indices=[0, 2, 3, -1],
        moved_source_atom_indices=[],
        removed_source_atom_indices=[1],
        generated_derived_atom_indices=[3],
    )
    body["confidence"] = {
        "original": {
            "sha256": "3" * 64,
            "record_id": "test-record",
            "origin": "authored fixture",
            "context": body["original"],
            "value_kind": "test score",
            "values": [{"source_atom_index": 1, "value": 0.73}],
        },
        "derivative": body["derived_burial"],
    }
    return body


def test_detached_lineage_read_retains_source_only_confidence(
    lineage_declaration, tmp_path
):
    body = lineage_declaration
    record = InterfaceContext({**body, "content_sha256": _digest(body)})
    path = tmp_path / "lineage.json"
    record.save(path)
    restored = InterfaceContext.read(path)
    assert restored.data == record.data
    assert restored.data["relation"]["derived_to_source_atom_indices"][3] == -1
    assert (
        restored.data["confidence"]["original"]["values"][0]["source_atom_index"] == 1
    )
    assert restored.data["confidence"]["derivative"]["value"] is None


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("derived_to_source_atom_indices", [0, 1, 3, -1]),
        ("source_to_derived_atom_indices", [False, -1, 1, 2]),
        ("removed_source_atom_indices", [2]),
    ],
)
def test_version_two_refuses_false_detached_axes(lineage_declaration, field, value):
    body = lineage_declaration
    body["relation"][field] = value
    with pytest.raises(InterfaceInputError, match="atom"):
        InterfaceContext({**body, "content_sha256": _digest(body)})


@pytest.mark.parametrize(
    "rows",
    [
        [{"source_atom_index": 4, "value": 0.73}],
        [{"source_atom_index": 1, "value": True}],
        [{"source_atom_index": 1, "value": 0.73}] * 2,
    ],
)
def test_version_two_refuses_invalid_original_scores(lineage_declaration, rows):
    body = lineage_declaration
    body["confidence"]["original"]["values"] = rows
    with pytest.raises(InterfaceInputError, match="[Cc]onfidence"):
        InterfaceContext({**body, "content_sha256": _digest(body)})
