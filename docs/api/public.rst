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
