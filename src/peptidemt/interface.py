"""Receive peptide interface inputs and report saved burial contributions."""

import hashlib
import json
import math
import os
import re
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass
from numbers import Integral
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING

from ._data import load_json, mapping
from .inputs import _ALPHABET

if TYPE_CHECKING:
    from bindingmt import BindingInterface
    from pyunitwizard.record import QuantityRecord

__all__ = [
    "BurialContributionView",
    "InterfaceInput",
    "InterfaceInputError",
    "export_interface_input",
    "summarize_burial_contributions",
]

_SCHEMA = "peptidemt.interface_input@1"
_SHA256 = re.compile(r"[a-f0-9]{64}")
_ENDS = {"n_terminal_cap": "ACE", "c_terminal_cap": "NME"}
_GROUP_KEYS = ("index", "name", "label", "chain_index", "chain_id")
_ATOM_KEYS = ("index", "name", "element", "group_index")
_BURIAL_AREA_FIELD = "bindingmt.burial.area"
_SUBSET_AREA_FIELD = "peptidemt.interface_burial.area_loss"
_AREA_UNIT = "nm**2"


class InterfaceInputError(ValueError):
    """Invalid input correspondence, saved record or paired carrier."""


def _require(condition, message):
    if not condition:
        raise InterfaceInputError(message)


def _json(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _digest(value):
    return hashlib.sha256(_json(value).encode("utf-8")).hexdigest()


def _file_digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _save_interface_record(record, path, *, prefix):
    path = Path(path)
    with TemporaryDirectory(prefix=prefix, dir=path.parent) as stage:
        temporary = Path(stage) / path.name
        temporary.touch(mode=0o600, exist_ok=False)
        temporary.write_text(_json(_portable(record)) + "\n", encoding="utf-8")
        os.link(temporary, path)


def _index(value):
    return type(value) is int and value >= 0


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _portable(value):
    if isinstance(value, Mapping):
        return {key: _portable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [_portable(item) for item in value]
    if hasattr(value, "tolist"):
        return _portable(value.tolist())
    return value


def _axis(rows, key):
    values = [row[key] for row in rows]
    _require(
        all(_index(value) for value in values) and values == list(range(len(rows))),
        f"Expected a complete ordered {key} axis",
    )


def _source_positions(chains, source_axis):
    _require(_text(source_axis["id"]), "Source axis requires a declared identity")
    source_groups = source_axis["groups"]
    _axis(source_groups, "index")
    positions = {}
    participants = set()
    carrier_chains = set()
    for chain in chains:
        participant = chain["participant"]
        carrier = chain["carrier_chain"]
        _require(
            _text(participant)
            and participant not in participants
            and _text(carrier)
            and carrier not in carrier_chains,
            "Expected unique participant and carrier chain identities",
        )
        participants.add(participant)
        carrier_chains.add(carrier)
        sequence = chain["sequence"]
        source_residues = chain["source_residues"]
        _require(
            _text(sequence)
            and set(sequence) <= _ALPHABET
            and len(sequence) == len(source_residues),
            "Sequence and declared source residues disagree",
        )
        for position, origin in enumerate(source_residues, 1):
            _require(
                _index(origin)
                and origin < len(source_groups)
                and origin not in positions,
                "Invalid or duplicated original residue address",
            )
            group = source_groups[origin]
            _require(
                _text(chain["source_chain"])
                and group["chain_id"] == chain["source_chain"],
                "Original residue belongs to a different source chain",
            )
            positions[origin] = {
                "participant": participant,
                "carrier_chain": carrier,
                "position": position,
                "source_residue": group,
            }
    _require(bool(positions), "Declare at least one peptide sequence")
    return positions


def _origin_stages(atom_map, inverse):
    stages = atom_map["stages"]
    _require(bool(stages), "Owner map requires operation stages")
    origins = {}
    for output, source in enumerate(inverse):
        index = output
        for stage_index in reversed(range(len(stages))):
            stage_inverse = stages[stage_index]["output_to_source_atom_indices"]
            _require(
                _index(index) and index < len(stage_inverse),
                "Generation stage axis mismatch",
            )
            index = stage_inverse[index]
            if index == -1:
                origins[output] = stage_index
                break
        _require(
            index == source,
            "Owner operation stages disagree with the original atom address",
        )
    return origins


def _project(chains, correspondence, groups, atoms):
    _axis(groups, "index")
    _axis(atoms, "index")
    source_axis = correspondence["source_axis"]
    positions = _source_positions(chains, source_axis)
    source_groups = source_axis["atom_group_indices"]
    _require(
        all(
            _index(group) and group < len(source_axis["groups"])
            for group in source_groups
        ),
        "Original atom group indices are outside the source axis",
    )
    atom_map = correspondence["atom_map"]
    inverse = atom_map["output_to_source_atom_indices"]
    forward = atom_map["source_to_output_atom_indices"]
    _require(
        atom_map["schema"] == "molsysmt.atom_map@1"
        and len(inverse) == len(atoms) == atom_map["n_output_atoms"]
        and len(forward) == len(source_groups) == atom_map["n_source_atoms"],
        "Owner atom map dimensions differ from the source or carrier",
    )
    origins = defaultdict(set)
    for atom, source in zip(atoms, inverse, strict=True):
        group = atom["group_index"]
        _require(
            _index(group) and group < len(groups),
            "Local atom has an invalid group index",
        )
        _require(
            _text(atom["name"]) and _text(atom["element"]),
            "Missing local atom identity",
        )
        _require(
            type(source) is int and -1 <= source < len(forward),
            "Invalid original atom address",
        )
        if source >= 0:
            _require(forward[source] == atom["index"], "Owner atom map is inconsistent")
            origins[group].add(source_groups[source])
    _require(
        all(
            type(target) is int
            and (
                target == -1
                or (0 <= target < len(inverse) and inverse[target] == source)
            )
            for source, target in enumerate(forward)
        ),
        "Owner forward and inverse maps disagree",
    )
    generated = _origin_stages(atom_map, inverse)
    _require(
        list(generated) == atom_map["generated_output_atom_indices"],
        "Owner generated atom axis disagrees",
    )
    terminals = {}
    for terminal in correspondence["terminal_groups"]:
        index, role = terminal["index"], terminal["role"]
        _require(
            _index(index) and index < len(groups) and index not in terminals,
            "Invalid terminal group address",
        )
        _require(
            role in _ENDS and groups[index]["name"] == _ENDS[role],
            "Terminal role disagrees with its owner group",
        )
        terminals[index] = terminal

    group_output = []
    mapped_residues = set()
    chains_by_id = {chain["participant"]: chain for chain in chains}
    for group in groups:
        index = group["index"]
        _require(
            _text(group["name"])
            and _text(group["chain_id"])
            and _index(group["chain_index"]),
            "Incomplete carrier group identity",
        )
        parents = origins[index]
        terminal = terminals.get(index)
        if terminal is not None:
            _require(not parents, "A new terminal group has an original residue")
            participant, role = terminal["participant"], terminal["role"]
            source_residue, position = None, None
        else:
            _require(len(parents) == 1, "Core group requires one original residue")
            (origin,) = parents
            _require(
                origin in positions and origin not in mapped_residues,
                "Unknown or duplicated core residue",
            )
            mapped_residues.add(origin)
            info = positions[origin]
            participant, role = info["participant"], "peptide_core"
            source_residue, position = info["source_residue"], info["position"]
        _require(
            participant in chains_by_id
            and chains_by_id[participant]["carrier_chain"] == group["chain_id"],
            "Local group belongs to a different participant chain",
        )
        group_output.append(
            {
                **group,
                "participant": participant,
                "role": role,
                "source_residue": source_residue,
                "sequence_position": position,
            }
        )
    _require(
        mapped_residues == positions.keys(),
        "A declared sequence position has no local group",
    )

    atom_output = []
    for atom, source in zip(atoms, inverse, strict=True):
        index = atom["index"]
        atom_output.append(
            {
                **atom,
                "source_atom_index": None if source == -1 else source,
                "origin": "generated" if source == -1 else "retained",
                "generation_stage": generated.get(index),
            }
        )
    return group_output, atom_output


def _validate_record(record):
    _require(record["schema"] == _SCHEMA, "Unsupported interface input schema")
    contents = {key: value for key, value in record.items() if key != "content_sha256"}
    _require(
        _digest(contents) == record["content_sha256"],
        "Interface input content digest mismatch",
    )
    carrier = record["carrier"]
    correspondence = record["correspondence"]
    _require(
        _SHA256.fullmatch(carrier["sha256"])
        and _index(carrier["structure_index"])
        and carrier["sha256"] == correspondence["target_sha256"],
        "Carrier identity and owner correspondence disagree",
    )
    evidence = correspondence["evidence"]
    _require(
        bool(evidence)
        and all(
            _text(item["kind"]) and _SHA256.fullmatch(item["sha256"])
            for item in evidence
        ),
        "Supply exact provenance for the owner correspondence",
    )
    groups = [{key: row[key] for key in _GROUP_KEYS} for row in record["groups"]]
    atoms = [{key: row[key] for key in _ATOM_KEYS} for row in record["atoms"]]
    projected = _project(record["chains"], correspondence, groups, atoms)
    _require(
        projected == (record["groups"], record["atoms"]),
        "Saved molecular correspondence is inconsistent",
    )


def _carrier_projection(path, structure_index, chains, correspondence):
    from ._molsysmt import _compose_atom_maps, _load_molsysmt

    path = Path(path)
    _require(path.suffix.lower() == ".h5msm", "Supply the explicit H5MSM carrier")
    target = correspondence["target_sha256"]
    _require(_file_digest(path) == target, "Carrier SHA-256 mismatch")
    msm = _load_molsysmt()
    item = str(path.resolve())
    size = msm.get(item, n_structures=True, get_missing_bonds=False)
    _require(
        _index(structure_index) and structure_index < size,
        "Invalid carrier structure index",
    )

    group_fields = ("group_index", "group_name", "group_id")
    atom_fields = (
        "atom_index",
        "atom_name",
        "atom_type",
        "group_index",
        "chain_index",
        "chain_id",
    )
    group_data = msm.get(
        item,
        element="group",
        output_type="dictionary",
        get_missing_bonds=False,
        **dict.fromkeys(group_fields, True),
    )
    atom_data = msm.get(
        item,
        element="atom",
        output_type="dictionary",
        get_missing_bonds=False,
        **dict.fromkeys(atom_fields, True),
    )
    chains_by_group = defaultdict(set)
    atoms = []
    for atom_index, name, element, group_index, chain_index, chain_id in zip(
        *(_portable(atom_data[key]) for key in atom_fields), strict=True
    ):
        atoms.append(
            dict(zip(_ATOM_KEYS, (atom_index, name, element, group_index), strict=True))
        )
        chains_by_group[group_index].add((chain_index, chain_id))
    groups = []
    for group_index, name, label in zip(
        *(_portable(group_data[key]) for key in group_fields), strict=True
    ):
        members = chains_by_group[group_index]
        _require(
            len(members) == 1, "Carrier group requires one chain on the owner atom axis"
        )
        ((chain_index, chain_id),) = members
        groups.append(
            dict(
                zip(
                    _GROUP_KEYS,
                    (group_index, name, label, chain_index, chain_id),
                    strict=True,
                )
            )
        )
    normalized = _portable(_compose_atom_maps(msm, [correspondence["atom_map"]]))
    map_fields = (
        "source_to_output_atom_indices",
        "output_to_source_atom_indices",
        "generated_output_atom_indices",
    )
    _require(
        all(
            normalized[field] == correspondence["atom_map"][field]
            for field in map_fields
        ),
        "Owner normalization disagrees with the supplied atom map",
    )
    result = _project(chains, correspondence, groups, atoms)
    _verify_sequence_order(msm, item, chains, result[0], structure_index)
    _require(_file_digest(path) == target, "Carrier changed during validation")
    return correspondence, *result


def _verify_sequence_order(msm, item, chains, groups, structure_index):
    termini = msm.chemical_states.get_peptide_termini(
        item, structure_indices=[structure_index]
    )
    by_chain = {row["chain_index"]: row for row in _portable(termini["chains"])}
    by_participant = defaultdict(list)
    for group in groups:
        by_participant[group["participant"]].append(group)
    for chain in chains:
        chain_groups = by_participant[chain["participant"]]
        core = sorted(
            (row for row in chain_groups if row["sequence_position"] is not None),
            key=lambda row: row["sequence_position"],
        )
        core_indices = [row["index"] for row in core]
        local_chains = {row["chain_index"] for row in chain_groups}
        _require(len(local_chains) == 1, "Participant spans multiple carrier chains")
        owner = by_chain.get(core[0]["chain_index"], {})
        _require(
            owner.get("status") == "assessed"
            and owner["group_indices"] == core_indices,
            "Declared sequence order differs from the owner peptide backbone",
        )
        groups_3 = "".join(row["name"] for row in core)
        sequence = msm.convert(
            f"amino_acids_3:{groups_3}", to_form="string:amino_acids_1"
        )
        _require(
            sequence == chain["sequence"],
            "Declared sequence differs from the owner residue codes",
        )
        for role, capped in (
            ("n_terminal_cap", "n_capped"),
            ("c_terminal_cap", "c_capped"),
        ):
            _require(
                sum(row["role"] == role for row in chain_groups) == int(owner[capped]),
                "Declared terminal groups differ from the owner endpoint report",
            )


@dataclass(frozen=True, init=False)
class InterfaceInput:
    """Detached input record for a peptide correspondence handoff."""

    data: Mapping

    def __init__(self, record):
        try:
            record = _portable(record)
            _validate_record(record)
        except InterfaceInputError:
            raise
        except (KeyError, TypeError, IndexError, ValueError, RecursionError) as error:
            raise InterfaceInputError(f"Invalid interface input: {error}") from error
        object.__setattr__(self, "data", mapping(record))

    @classmethod
    def read(cls, path):
        """Read and validate the detached JSON without loading the carrier."""
        try:
            record = load_json(Path(path).read_text(encoding="utf-8"))
        except (ValueError, RecursionError) as error:
            raise InterfaceInputError(
                f"Invalid interface input JSON: {error}"
            ) from error
        return cls(record)

    def save(self, path):
        """Save a complete JSON record while preserving any existing file."""
        _save_interface_record(self.data, path, prefix=".interface-input-")

    def validate_carrier(self, h5msm_path):
        """Check the explicitly paired file and its molecular axes through MolSysMT."""
        record = _portable(self.data)
        owner, groups, atoms = _carrier_projection(
            h5msm_path,
            record["carrier"]["structure_index"],
            record["chains"],
            record["correspondence"],
        )
        _require(
            (owner, groups, atoms)
            == (record["correspondence"], record["groups"], record["atoms"]),
            "Carrier axes differ from the saved interface input",
        )


def export_interface_input(h5msm_path, *, chains, correspondence, structure_index):
    """Project declared peptide positions and owner atom lineage onto one H5MSM."""
    chains = _portable(chains)
    try:
        owner, groups, atoms = _carrier_projection(
            h5msm_path, structure_index, chains, _portable(correspondence)
        )
        body = {
            "schema": _SCHEMA,
            "carrier": {
                "sha256": owner["target_sha256"],
                "structure_index": structure_index,
            },
            "chains": chains,
            "correspondence": owner,
            "groups": groups,
            "atoms": atoms,
        }
        return InterfaceInput({**body, "content_sha256": _digest(body)})
    except InterfaceInputError:
        raise
    except (KeyError, TypeError, IndexError, ValueError, RecursionError) as error:
        raise InterfaceInputError(
            f"Invalid interface export inputs: {error}"
        ) from error


@dataclass(frozen=True)
class BurialContributionView:
    """A selection and its signed contribution to one saved participant side.

    ``area_loss`` is a PyUnitWizard record in square nanometers bound to
    ``peptidemt.interface_burial.area_loss``. ``denominator`` preserves the
    original ``bindingmt.burial.area`` record for the full participant.
    ``fraction`` is the signed ratio, or ``None`` when that denominator is zero.
    """

    record_id: str
    analysis_id: str
    source_id: str
    structure_index: int
    participant: str
    atom_indices: tuple[int, ...]
    participant_atom_count: int
    area_loss: "QuantityRecord"
    denominator: "QuantityRecord"
    fraction: float | None

    @property
    def selected_atom_count(self) -> int:
        """Number of atoms contributing to the view."""
        return len(self.atom_indices)


def _burial_selection(name, indices):
    if isinstance(indices, (str, bytes, Mapping)):
        raise TypeError(f"{name} must be an iterable of local atom indices")
    indices = tuple(indices)
    if any(
        isinstance(i, bool) or not isinstance(i, Integral) or i < 0 for i in indices
    ):
        raise ValueError(f"{name} must contain nonnegative integer atom indices")
    selection = set(map(int, indices))
    if len(selection) != len(indices):
        raise ValueError(f"{name} repeats an atom index")
    return selection


def summarize_burial_contributions(
    interface: "BindingInterface",
    *,
    participant,
    core_atom_indices,
    terminal_atom_indices,
) -> dict[str, BurialContributionView]:
    """Report the ``core`` and ``terminal`` partitions of one saved peptide side.

    Supply a BindingMT interface with usable native burial evidence and two
    disjoint selections in its local atom axis. Together they must cover the
    entire named participant. Views follow the saved atom order. This function
    reads the stored losses without performing a molecular calculation.
    """
    import pyunitwizard as puw
    from bindingmt import BindingInterface
    from pyunitwizard.record import QuantityRecord

    if not isinstance(interface, BindingInterface):
        raise TypeError("Expected a BindingMT BindingInterface")
    calculation = interface.surface_calculation
    if calculation is None or calculation["numerical"]["burial_usable"] is not True:
        raise ValueError("Expected a usable saved BindingMT burial calculation")
    if not _text(participant) or participant not in calculation["participants"]:
        raise ValueError("Participant is absent from the saved burial calculation")
    side = calculation["participants"][participant]
    axis = side["local_atom_indices"]
    core = _burial_selection("core_atom_indices", core_atom_indices)
    terminal = _burial_selection("terminal_atom_indices", terminal_atom_indices)
    if core & terminal or core | terminal != set(axis):
        raise ValueError(
            "Selections must form a disjoint partition of the participant atoms"
        )

    denominator = QuantityRecord.from_dict(side["side_loss"])
    losses = QuantityRecord.from_dict(side["atomic_loss"])
    options = dict(
        field=_BURIAL_AREA_FIELD,
        unit=_AREA_UNIT,
        dimensionality={"[L]": 2},
        form="pint",
    )
    full_loss = float(
        puw.get_value(denominator.to_quantity(**options), to_unit=_AREA_UNIT)
    )
    atomic_losses = puw.get_value(losses.to_quantity(**options), to_unit=_AREA_UNIT)
    context = calculation["context"]
    views = {}
    for name, selection in (("core", core), ("terminal", terminal)):
        selected = tuple(index for index in axis if index in selection)
        total = math.fsum(
            loss
            for index, loss in zip(axis, atomic_losses, strict=True)
            if index in selection
        )
        views[name] = BurialContributionView(
            record_id=interface.record_id,
            analysis_id=calculation["analysis_id"],
            source_id=context["source_id"],
            structure_index=context["structure_index"],
            participant=participant,
            atom_indices=selected,
            participant_atom_count=len(axis),
            area_loss=QuantityRecord.from_quantity(
                puw.quantity(total, _AREA_UNIT, form="pint"),
                field=_SUBSET_AREA_FIELD,
                unit=_AREA_UNIT,
            ),
            denominator=denominator,
            fraction=total / full_loss if full_loss != 0.0 else None,
        )
    return views
