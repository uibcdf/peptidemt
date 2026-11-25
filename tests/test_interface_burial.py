"""Check peptide partitions on stored contributions without a surface engine."""

import sys
from types import ModuleType

import pytest

from peptidemt.interface import summarize_burial_contributions


@pytest.fixture
def saved_interface(monkeypatch):
    puw = pytest.importorskip("pyunitwizard")
    from pyunitwizard.record import QuantityRecord

    def record(values, unit="nm**2", field="bindingmt.burial.area"):
        quantity = puw.quantity(values, unit, form="pint")
        return QuantityRecord.from_quantity(quantity, field=field).to_dict()

    class BindingInterface:
        record_id = "owner-record"

        def __init__(self):
            self.surface_calculation = {
                "analysis_id": "owner-analysis",
                "context": {"source_id": "owner-carrier", "structure_index": 3},
                "numerical": {"burial_usable": True},
                "participants": {
                    "peptide": {
                        "local_atom_indices": [3, 9, 12],
                        "atomic_loss": record([0.2, -0.01, 0.31]),
                        "side_loss": record(50.0, "angstrom**2"),
                    },
                    "partner": {},
                },
            }

    bindingmt = ModuleType("bindingmt")
    bindingmt.BindingInterface = BindingInterface
    monkeypatch.setitem(sys.modules, "bindingmt", bindingmt)
    return BindingInterface(), record, puw


def test_saved_burial_partition_retains_units_identity_and_signed_losses(
    saved_interface,
):
    interface, _, puw = saved_interface
    with puw.context(standard_units=["pm", "fs"]):
        views = summarize_burial_contributions(
            interface,
            participant="peptide",
            core_atom_indices=[12, 3],
            terminal_atom_indices=[9],
        )
        core, terminal = views["core"], views["terminal"]
        assert core.area_loss.unit == terminal.area_loss.unit == "nanometer ** 2"
        for view, expected in ((core, 0.51), (terminal, -0.01)):
            quantity = view.area_loss.to_quantity(
                field="peptidemt.interface_burial.area_loss", unit="nm**2"
            )
            assert float(puw.get_value(quantity, to_unit="nm**2")) == pytest.approx(
                expected
            )
            assert view.fraction == pytest.approx(expected / 0.5)
            assert (
                view.analysis_id == "owner-analysis"
                and view.record_id == "owner-record"
            )
            assert view.source_id == "owner-carrier" and view.structure_index == 3
            assert view.participant_atom_count == 3
            assert (
                view.denominator.to_dict()
                == interface.surface_calculation["participants"]["peptide"]["side_loss"]
            )
    assert core.atom_indices == (3, 12) and core.selected_atom_count == 2
    assert terminal.atom_indices == (9,) and terminal.selected_atom_count == 1


@pytest.mark.parametrize(
    "participant, core, terminal, diagnostic",
    [
        ("peptide", [3, 3], [9, 12], "repeats"),
        ("peptide", [3, 9], [9, 12], "partition"),
        ("peptide", [3], [12], "partition"),
        ("peptide", [3], [9, 12, 20], "partition"),
        ("peptide", [True], [9, 12], "integer"),
        ("missing", [3], [9, 12], "absent"),
    ],
)
def test_rejects_invalid_partitions(
    saved_interface, participant, core, terminal, diagnostic
):
    interface, _, _ = saved_interface
    with pytest.raises(ValueError, match=diagnostic):
        summarize_burial_contributions(
            interface,
            participant=participant,
            core_atom_indices=core,
            terminal_atom_indices=terminal,
        )


def test_zero_denominator_retains_areas_and_unusable_result_is_refused(saved_interface):
    interface, record, puw = saved_interface
    calculation = interface.surface_calculation
    calculation["participants"]["peptide"].update(
        atomic_loss=record([0.0, 0.0, 0.0]), side_loss=record(0.0)
    )
    selections = dict(
        participant="peptide", core_atom_indices=[3, 9, 12], terminal_atom_indices=[]
    )
    views = summarize_burial_contributions(interface, **selections)
    assert views["terminal"].selected_atom_count == 0
    for view in views.values():
        assert view.fraction is None
        assert (
            puw.get_value(view.area_loss.to_quantity(unit="nm**2"), to_unit="nm**2")
            == 0
        )
    calculation["numerical"]["burial_usable"] = False
    with pytest.raises(ValueError, match="usable saved"):
        summarize_burial_contributions(interface, **selections)


def test_refuses_wrong_quantity_field(saved_interface):
    interface, record, _ = saved_interface
    from pyunitwizard.record import RecordError

    interface.surface_calculation["participants"]["peptide"]["side_loss"] = record(
        0.5, field="unrelated.area"
    )
    with pytest.raises(RecordError):
        summarize_burial_contributions(
            interface,
            participant="peptide",
            core_atom_indices=[3],
            terminal_atom_indices=[9, 12],
        )
