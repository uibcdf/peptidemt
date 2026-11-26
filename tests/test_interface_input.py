"""Exercise the P2 input envelope and owner boundary with an invented carrier."""

import json
from copy import deepcopy
from types import SimpleNamespace

import pytest

from peptidemt import interface


@pytest.fixture
def example(tmp_path, monkeypatch):
    path = tmp_path / "capped.h5msm"
    path.write_bytes(b"invented carrier")
    chains = [
        {
            "participant": label,
            "source_chain": label,
            "carrier_chain": label,
            "sequence": "A",
            "source_residues": [index],
        }
        for index, label in enumerate("AB")
    ]
    correspondence = {
        "target_sha256": interface._file_digest(path),
        "source_axis": {
            "id": "invented axes",
            "atom_group_indices": [0, 1],
            "groups": [
                {"index": index, "chain_id": label, "label": "0"}
                for index, label in enumerate("AB")
            ],
        },
        "evidence": [{"kind": "invented owner report", "sha256": "a" * 64}],
        "terminal_groups": [
            {"index": 0, "role": "n_terminal_cap", "participant": "A"},
            {"index": 3, "role": "c_terminal_cap", "participant": "B"},
        ],
        "atom_map": {
            "schema": "molsysmt.atom_map@1",
            "n_source_atoms": 2,
            "n_output_atoms": 5,
            "source_to_output_atom_indices": [1, 3],
            "output_to_source_atom_indices": [-1, 0, -1, 1, -1],
            "generated_output_atom_indices": [0, 2, 4],
            "stages": [
                {"output_to_source_atom_indices": [-1, 0, 1, -1]},
                {"output_to_source_atom_indices": [0, 1, -1, 2, 3]},
            ],
        },
    }
    groups = {
        "group_index": [0, 1, 2, 3],
        "group_name": ["ACE", "ALA", "ALA", "NME"],
        "group_id": ["0", "0", "0", "1"],
        "chain_index": [0, 0, 1, 1],
        "chain_id": list("AABB"),
    }
    atoms = {
        "atom_index": list(range(5)),
        "atom_name": ["C", "CA", "H", "CA", "N"],
        "atom_type": list("CCHCN"),
        "group_index": [0, 1, 1, 2, 3],
        "chain_index": [0, 0, 0, 1, 1],
        "chain_id": list("AAABB"),
    }
    termini = {
        "chains": [
            {
                "chain_index": 0,
                "group_indices": [1],
                "status": "assessed",
                "n_capped": True,
                "c_capped": False,
            },
            {
                "chain_index": 1,
                "group_indices": [2],
                "status": "assessed",
                "n_capped": False,
                "c_capped": True,
            },
        ]
    }

    def get(_item, *, element="system", get_missing_bonds, **fields):
        assert get_missing_bonds is False
        if element == "group":
            assert "chain_index" not in fields and "chain_id" not in fields
        return {"system": 1, "group": groups, "atom": atoms}[element]

    mock = SimpleNamespace(
        get=get,
        element=SimpleNamespace(
            atom=SimpleNamespace(compose_atom_maps=lambda maps: maps[0])
        ),
        convert=lambda item, **_: {"amino_acids_3:ALA": "A"}[item],
        chemical_states=SimpleNamespace(
            get_peptide_termini=lambda *_args, **_kwargs: termini
        ),
    )
    monkeypatch.setattr("peptidemt._molsysmt._load_molsysmt", lambda: mock)
    return path, chains, correspondence


def export(example):
    path, chains, correspondence = example
    return interface.export_interface_input(
        path, chains=chains, correspondence=correspondence, structure_index=0
    )


def test_core_h_and_terminal_group_have_independent_correspondence(example, tmp_path):
    result = export(example)
    a_cap, core, other, b_cap = result.data["groups"]
    assert a_cap["participant"] == core["participant"] == "A"
    assert a_cap["label"] == core["label"] == "0"
    assert a_cap["sequence_position"] is None and a_cap["source_residue"] is None
    assert core["sequence_position"] == 1 and core["source_residue"]["index"] == 0
    assert other["source_residue"]["chain_id"] == "B"
    assert b_cap["role"] == "c_terminal_cap"
    h = result.data["atoms"][2]
    assert (
        h["element"] == "H"
        and h["origin"] == "generated"
        and h["source_atom_index"] is None
    )
    assert h["generation_stage"] == 1 and h["group_index"] == core["index"]
    assert result.data["atoms"][0]["generation_stage"] == 0

    saved = tmp_path / "interface-input.json"
    result.save(saved)
    readback = interface.InterfaceInput.read(saved)
    assert readback == result
    readback.validate_carrier(example[0])
    original = saved.read_bytes()
    with pytest.raises(FileExistsError):
        result.save(saved)
    assert saved.read_bytes() == original
    with pytest.raises(TypeError):
        readback.data["atoms"][2]["source_atom_index"] = 1


def test_detached_read_mismatched_carrier_and_semantic_tamper(
    example, tmp_path, monkeypatch
):
    saved = tmp_path / "interface-input.json"
    export(example).save(saved)

    def should_not_load():
        raise AssertionError("This operation must finish before importing the owner")

    monkeypatch.setattr("peptidemt._molsysmt._load_molsysmt", should_not_load)
    readback = interface.InterfaceInput.read(saved)
    different = tmp_path / "different.h5msm"
    different.write_bytes(b"different carrier")
    with pytest.raises(interface.InterfaceInputError, match="Carrier SHA-256 mismatch"):
        readback.validate_carrier(different)

    record = json.loads(saved.read_text())
    record["groups"][0]["sequence_position"] = 1
    with pytest.raises(interface.InterfaceInputError, match="content digest"):
        interface.InterfaceInput(record)
    record["content_sha256"] = interface._digest(
        {key: value for key, value in record.items() if key != "content_sha256"}
    )
    with pytest.raises(
        interface.InterfaceInputError, match="correspondence is inconsistent"
    ):
        interface.InterfaceInput(record)
    duplicate = tmp_path / "duplicate.json"
    duplicate.write_text('{"schema":"first","schema":"second"}')
    with pytest.raises(interface.InterfaceInputError, match="Duplicate JSON key"):
        interface.InterfaceInput.read(duplicate)


def test_contradictory_owner_map_is_refused(example):
    path, chains, correspondence = deepcopy(example)
    correspondence["atom_map"]["stages"][1]["output_to_source_atom_indices"][2] = 1
    with pytest.raises(
        interface.InterfaceInputError, match="Owner operation stages disagree"
    ):
        export((path, chains, correspondence))
