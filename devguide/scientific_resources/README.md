# PeptideMT scientific resources

Browse [models and tools](tools/README.md), [datasets and benchmarks](datasets/README.md)
or [literature and reading notes](literature/README.md). The category tables
show local labels and migration origin. [Contributor instructions](AGENTS.md) ·
[Historical provenance](provenance.md) · [Developer guide](../README.md).

This local catalogue carries forward the frozen November 15 review. Its initial
inventory has **123 resource cards**, with 77 tools and 46 data or benchmark
records. Of these, 45 map to historical resource discussions and 78 were
prepared in the sealed plan. Five former navigation threads are represented
by these indexes. The literature index retains the historical reading leads.

The [review of fifteen methods](literature/peptide_model_review_2026_12_28.md) adds
[CAMP](tools/camp.md) for a specified peptide and protein and
[Peptriever](tools/peptriever.md) for possible partners of a given peptide.
It links each method to the evidence and the corresponding
[ModelMT decision](literature/peptide_model_review_2026_12_28.md#what-has-modelmt-received).

Each card describes a source and its evidence boundary. The `Labels:` line
supports lookup by family and role. Formal use and qualification decisions
belong to their linked work orders and evidence. Run these searches from the
repository root.

```bash
rg -l '^- Labels:.*family:cpp' devguide/scientific_resources/{tools,datasets}
rg -l '^- Labels:.*role:prediction' devguide/scientific_resources/tools
```

The same card can appear in several views. Source-basis dates record the
reviewed snapshots. Private backups and exact execution receipts remain in
their separately documented custody. [Reporting protocol](../reporting_protocol.md).

## AMP

Family view for `amp`. Historical navigation [GitHub Discussions #10](https://github.com/uibcdf/peptidemt/discussions/10).

### Tools

- [AMP-Designer](tools/ampdesigner.md)
- [AMPainter](tools/ampainter.md)
- [AMPGAN v3](tools/ampgan3.md)
- [AMPGen (Jin et al., 2025)](tools/ampgen-jin.md)
- [ARCADIAMP](tools/arcadiamp.md)
- [HydrAMP](tools/hydramp.md)
- [KPPepGen](tools/kppepgen.md)
- [Macrel](tools/macrel.md)
- [OmegAMP](tools/omegamp.md)
- [PepDiffusion](tools/pepdiffusion.md)
- [PLUM](tools/plum.md)

### Data and benchmarks

- [AMP Scanner / Veltri training-data lineage](datasets/ampscanner-data.md)
- [AMPSphere metagenomic AMP candidate resource](datasets/ampsphere.md)
- [APD antimicrobial peptide database](datasets/apd.md)
- [ARCADIAMP published preparation and splits](datasets/arcadiamp-data.md)
- [DBAASP peptide bioactivity and chemistry data](datasets/dbaasp.md)
- [dbAMP antimicrobial peptide records](datasets/dbamp.md)
- [DRAMP antimicrobial peptide records](datasets/dramp.md)
- [HydrAMP published training and evaluation data](datasets/hydramp-data.md)
- [Macrel training and publication benchmarks](datasets/macrel-data.md)
- [OmegAMP generative, embedding and activity data](datasets/omegamp-data.md)
- [PepDiffusion VAE and diffusion training-data routes](datasets/pepdiffusion-data.md)
- [PLUM published input datasets](datasets/plum-data.md)

## CPP

Family view for `cpp`. Historical navigation [GitHub Discussions #11](https://github.com/uibcdf/peptidemt/discussions/11).

The [December 27 classifier comparison](literature/cpp_classifier_comparison_2026_12_27.md)
covers 18 further classifiers alongside the three experimental resources.
It distinguishes chemical representations, shared data and assay endpoints.
Nine new tool cards and the POSEIDON data card extend the historical inventory.

### Tools

- [BChemRF-CPPred](tools/bchemrf-cppred.md)
- [Bi-TEAM](tools/bi-team.md)
- [CellPPD](tools/cellppd.md)
- [CellPPD-Mod](tools/cellppdmod.md)
- [ConvBoost-CPP](tools/convboost-cpp.md)
- [CPP2Vec](tools/cpp2vec.md)
- [CPP_Design](tools/cppdesign.md)
- [CPPpred-En](tools/cpppred.md)
- [DeepCPP (Guan et al.)](tools/deepcpp-guan.md)
- [DeepCPP (Njimbouom et al.)](tools/deepcpp-njimbouom.md)
- [ELP–EEP discovery](tools/elp-eep.md)
- [FusPB-ESM2](tools/fuspb-esm2.md)
- [GraphCPP](tools/graphcpp.md)
- [LightCPPgen](tools/lightcpp.md)
- [LLM-CPP-prediction](tools/llm-cpp.md)
- [MLCPP 2.0](tools/mlcpp.md)
- [PepOSX-AI: CPP](tools/peposx-ai-cpp.md)
- [PerseuCPP](tools/perseu.md)
- [pLM4CPPs](tools/plm4cpp.md)
- [PractiCPP](tools/practicpp.md)
- [SSEL-CPP](tools/ssel-cpp.md)
- [StackCPPred](tools/stackcppred.md)
- [TriplEP-CPP](tools/triplep-cpp.md)

### Data and benchmarks

- [BaggingCPP HeLa experimental panel](datasets/baggingcpp-hela.md)
- [CellPPD classification and high/low-uptake datasets](datasets/cellppd-sets.md)
- [CellPPD-Mod modified-peptide datasets](datasets/cellppdmod-data.md)
- [Chu et al. U2OS peptide fluorescence screen](datasets/chu-u2os.md)
- [CPP Knowledge Graph](datasets/cppkg.md)
- [CPP1708 / GraphCPP molecular dataset](datasets/cpp1708.md)
- [CPP2Vec-GenSet and task-specific data collections](datasets/cpp2vec-data.md)
- [CPP924 / SkipCPP-Pred benchmark](datasets/cpp924.md)
- [CPP_Design CellPPD-derived training inputs](datasets/cppdesign-data.md)
- [CPPsite / CPPsite2 / CPPsite3](datasets/cppsite.md)
- [Dobchev 2010 CPP benchmark release](datasets/dobchev.md)
- [Hansen 2008 CPP benchmark release](datasets/hansen.md)
- [Hällbrink 2005 CPP benchmark release](datasets/hallbrink.md)
- [KELM CPP benchmark lineage](datasets/kelm.md)
- [Milech et al. split-GFP cytosolic cargo delivery panel](datasets/milech-see.md)
- [MLCPP2.0 layer-specific training and evaluation data](datasets/mlcpp-data.md)
- [PeptiVerse / PepLand task data](datasets/peptiverse.md)
- [PerseuCPP published training and validation collections](datasets/perseu-data.md)
- [POSEIDON uptake data and associated predictor](datasets/poseidon.md)
- [Ramaker et al. HeLa FAM-conjugate uptake data](datasets/ramaker.md)
- [Sanders 2011b experimental-negative compilation](datasets/sanders.md)
- [Stalmans et al. CP-response compilation and negative lineage](datasets/stalmans-cp-response.md)
- [TPDB task-specific peptide benchmarks](datasets/tpdb.md)
