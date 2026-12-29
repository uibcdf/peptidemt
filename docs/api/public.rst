Public objects
==============

Preparing proposals
-------------------

.. autoclass:: peptidemt.SequenceRecord
   :members:

.. autoclass:: peptidemt.InputRecord
   :members:

.. autofunction:: peptidemt.prepare_sequences

.. autofunction:: peptidemt.parse_fasta

.. autofunction:: peptidemt.read_fasta

Looking up reported peptide evidence
------------------------------------

.. autofunction:: peptidemt.evidence.open_snapshot

.. autoexception:: peptidemt.evidence.EvidenceSnapshotError

.. autoclass:: peptidemt.evidence.EvidenceSnapshot
   :members:

.. autoclass:: peptidemt.evidence.SourceRef

.. autoclass:: peptidemt.evidence.RecordRef

.. autoclass:: peptidemt.evidence.SequenceEvidence

.. autoclass:: peptidemt.evidence.SourceCoverage
   :members:

.. autoclass:: peptidemt.evidence.EvidenceRecord
   :members:

.. autoclass:: peptidemt.evidence.EvidenceObservation
   :members:

.. autoclass:: peptidemt.evidence.ObservationReference

.. autoclass:: peptidemt.evidence.ObservationMatch

.. autoclass:: peptidemt.evidence.RecordLookup
   :members:

Reporting saved interface burial
--------------------------------

Read the complete saved result with ``BindingInterface.read`` and identify
the peptide participant. Supply two disjoint collections of local atom
indices that cover its full side. The result has ``core`` and ``terminal``
views with signed area loss and the original full-side denominator.

.. code-block:: python

   from bindingmt import BindingInterface
   from peptidemt.interface import summarize_burial_contributions

   interface = BindingInterface.read(saved_result, experimental=True)
   views = summarize_burial_contributions(
       interface,
       participant="peptide",
       core_atom_indices=core,
       terminal_atom_indices=termini,
   )
   loss = views["core"].area_loss.to_quantity(
       field="peptidemt.interface_burial.area_loss", unit="nm**2"
   )

.. autofunction:: peptidemt.interface.summarize_burial_contributions

.. autoclass:: peptidemt.interface.BurialContributionView
   :members: selected_atom_count

Receiving a mapped interface derivative
---------------------------------------

The first Interface P1 exchange binds a saved observation to an original
H5MSM and records the retained and moved atom axes of its derivative.
This profile uses an all-retained MolSysMT map and stable group indices.
Comparison of mapped positions uses nanometers with an absolute
tolerance of ``1e-15 nm`` for unit conversion.
Each carrier declaration supplies a zero-based frame and chemical-state
index and an ordered mapping from participant name to local atom indices.
The saved burial declaration supplies the exact source label, record and
analysis IDs and producer metadata from the observation's provenance.

.. code-block:: python

   from peptidemt.interface_context import InterfaceContext, export_interface_context

   files = dict(
       original_h5msm=original_path,
       derivative_h5msm=derivative_path,
       atom_map_path=molsysmt_report_path,
       burial_result_path=saved_burial_path,
   )
   original_context = dict(
       structure_index=original_frame,
       chemical_state_index=original_state,
       participants={"peptide": original_peptide, "partner": original_partner},
   )
   derivative_context = dict(
       structure_index=derivative_frame,
       chemical_state_index=derivative_state,
       participants={"peptide": derived_peptide, "partner": derived_partner},
   )
   burial_identity = dict(
       source_id=source_label, record_id=saved_record_id,
       analysis_id=saved_analysis_id, producer=producer_metadata,
   )
   record = export_interface_context(
       **files,
       original=original_context,
       derivative=derivative_context,
       burial=burial_identity,
       moved_source_atom_indices=moved_on_original,
   )
   record.save(json_path)
   restored = InterfaceContext.read(json_path)
   checked = restored.validate(**files)

Read the declaration independently of the files. Validation accepts
their explicit locations, checks the owner axes and uses BindingMT's
``check_burial_context`` on the original. The report returns the checked
original observation identity and the derivative's unavailable status
with an absent value. Keep the ``source_id`` supplied to BindingMT as
its original label and the H5MSM digest as a separate field.

For the optional monomer observation, pass ``monomer_h5msm`` and the
retained preparation receipt as ``monomer_evidence_path``. The
``monomer`` declaration supplies ``structure_index``,
``chemical_state_index``, ``atom_index``, ``cip`` and ``producer``.
The current receipt profile has ``poses``, ``coordinates_cip`` and
an ``owner_report`` with ``software`` and ``source``.

.. autofunction:: peptidemt.interface_context.export_interface_context

.. autoclass:: peptidemt.interface_context.InterfaceContext
   :members: read, save, validate

Receiving and selecting results
-------------------------------

.. autoclass:: peptidemt.Provenance
   :members:

.. autoclass:: peptidemt.ProviderRow
   :members:

.. autoclass:: peptidemt.Outcome
   :members:

.. autoclass:: peptidemt.ResultSet
   :members:

.. autoclass:: peptidemt.HydrAMPReceipt
   :members:

.. autoclass:: peptidemt.Selection
   :members:

.. autofunction:: peptidemt.select

.. autoclass:: peptidemt.SelectionReport
   :members:

.. autofunction:: peptidemt.select_assessments

.. autofunction:: peptidemt.review_assessments

.. autofunction:: peptidemt.review_candidate_evidence

.. autoclass:: peptidemt.PoseObservation

.. autofunction:: peptidemt.prepare_round

.. autofunction:: peptidemt.prepare_manual_round

.. autofunction:: peptidemt.verify_round

.. autofunction:: peptidemt.review_round

.. autofunction:: peptidemt.assess_round_action

.. autofunction:: peptidemt.verify_round_assessment

.. autofunction:: peptidemt.reuse_round_assessment

.. autofunction:: peptidemt.reuse_round_assessments

.. autofunction:: peptidemt.redesign_round_action

.. autofunction:: peptidemt.bind_round_redesign

.. autofunction:: peptidemt.verify_round_redesign

.. autofunction:: peptidemt.receive_round_redesign_batch

.. autofunction:: peptidemt.bind_round_docking

.. autofunction:: peptidemt.verify_round_docking

.. autofunction:: peptidemt.import_round_docking_assessment

.. autofunction:: peptidemt.import_round_docking_assessments

.. autofunction:: peptidemt.reuse_round_docking_assessment

Common assessment receiving
----------------------------

.. autoclass:: peptidemt.OutputDefinition
   :members:

.. autoclass:: peptidemt.AssessmentProfile
   :members:

.. autoclass:: peptidemt.AssessmentRun
   :members:

.. autoclass:: peptidemt.AssessmentSet
   :members:

.. autofunction:: peptidemt.compose_assessments

.. autofunction:: peptidemt.verify_assessment_composition

.. autoclass:: peptidemt.AssessmentValue
   :members:

.. autofunction:: peptidemt.macrel_assessment_profile

.. autofunction:: peptidemt.lightcpp_assessment_profile

.. autofunction:: peptidemt.perseucpp_assessment_profile

.. autofunction:: peptidemt.import_perseucpp_assessments

.. autoclass:: peptidemt.PerseuCPPBundle
   :members:

.. autofunction:: peptidemt.perseucpp_method

.. autofunction:: peptidemt.import_lightcpp_assessments

.. autofunction:: peptidemt.import_macrel_assessments

Configured functional assessment
--------------------------------

.. autoclass:: peptidemt.AssessmentMethod
   :members:

.. autoclass:: peptidemt.AssessmentExecution
   :members:

.. autoclass:: peptidemt.AssessmentAdapter
   :members:

.. autoclass:: peptidemt.AssessmentRequest
   :members:

.. autoclass:: peptidemt.AssessmentLimits
   :members:

.. autoclass:: peptidemt.PythonAssessmentExecution
   :members:

.. autoclass:: peptidemt.LightCPPBundle
   :members:

.. autofunction:: peptidemt.assess

.. autofunction:: peptidemt.lightcpp_method

Selecting the optional Macrel route
-----------------------------------

.. autoclass:: peptidemt.MacrelLimits
   :members:

.. autofunction:: peptidemt.assess_macrel

Selecting the provisional HydrAMP route
----------------------------------------

.. autoclass:: peptidemt.HydrAMPBundle
   :members:

.. autoclass:: peptidemt.HydrAMPLimits
   :members:

.. autofunction:: peptidemt.generate_hydramp

Receiving and composing provisional analogue results
----------------------------------------------------

.. autoclass:: peptidemt.HydrAMPAnalogueReceipt
   :members:
   :undoc-members:

.. autoclass:: peptidemt.AnalogueParentOutcome
   :members:
   :undoc-members:

.. autoclass:: peptidemt.AnalogueLink
   :members:
   :undoc-members:

.. autofunction:: peptidemt.analogue_input_issues

.. autoclass:: peptidemt.HydrAMPAnalogueBundle
   :members:

.. autofunction:: peptidemt.redesign_hydramp
