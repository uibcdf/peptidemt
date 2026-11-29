# CPP data resources before further predictor comparisons

Status: **investigator-directed resource review delivered for discussion**,
2026-11-15 local date. Owner:
[PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Source/audit record](evidence/cpp_dataset_resources_2026_11_15.json) ·
[D72 completed C1 case](cpp_C1_2026_11_15.md) ·
[CPP provider portfolio](cpp_ml_portfolio_review_2026_11_13.md).

**2026-11-26 follow-up.** The [Sanders panel review](cpp_sanders_assay_panel_2026_11_26.md)
verifies the CellPPD negative list against Table 8, finds its 34 strings in
two deposited CPP2Vec corpora and proposes six specimens from the paper's
matched validation assay for descriptive comparison.

The [second-panel source review](cpp_second_panel_review_2026_11_26.md)
traces the historical transportan negatives back to the original assay with
separate 0 °C and 37 °C readings. It also reviews two alternatives at 37 °C
and the evidence needed for a follow-up panel.

The investigators support comparison with experimental negatives, but request
this data-resource investigation **before any further LightCPPgen/PerseuCPP
tests**. Future incorporation of important literature datasets and improvement
through calibration/retraining are recorded as a long-term product direction.
No cohort, biological label policy, benchmark, calibration procedure, training
recipe, API or database integration is adopted here. C1 remains complete and its
spent ledger unchanged. This review runs no predictor, feature calculation,
fitting, calibration, training or GPU operation.

## Recommendation

Use **CPPsite3 as the first positive-evidence catalogue candidate**, preserving
its chemical and experimental annotations. Investigate the **historical
experimental-negative sources exposed through CellPPD**, prioritizing Sanders
2011b and its primary references. Inspect the exact provider training/evaluation
files alongside them to identify known exposure and transport/label conflicts.
These resources are accessible, but none is received as an independent test set
for the accepted models merely because its authors call it independent.

The bottleneck is not finding many sequences. It is identifying genuinely
measured negative outcomes with context and chemistry, resolving contradictory
records, and separating them from the data already used to develop/select the
predictors. More model scores or a larger synthetic negative pool would not
resolve those questions.

## Access and evidence vocabulary

**Received text** below means an actual bounded public file response preserved
with independent SHA-256; pinned GitHub files also match their original Git blob
and byte count. **Observed metadata/link** means the article, official page or
repository listing is readable, without claiming full file receiving or runtime
qualification. No prediction service receives sequences.

Twenty-one selected public text sources are received, totaling 7,965,255 bytes:
the CPPsite3 main CSV, eight historical sequence lists, official MLCPP2.0 Layer 1
files, its mirrored LightCPPgen FASTA/target files, five PerseuCPP data files and
CPPsite3 Zenodo metadata. Ten pinned files match Git blobs. Source/schema counts
and literal string intersections use bounded stdlib inspection only. This is
neither a general FASTA receiver nor biological/chemical admission, a homology
analysis, feature reconstruction or a new benchmark. Original bytes remain
private; no raw corpus, model output or native receipt is published.

## First data catalogue

| Resource | What is actually available | Negative-label meaning | Recommended role |
| --- | --- | --- | --- |
| **CPPsite3** | Received pinned 20-field CSV: **6,788 records, 4,285 distinct literal sequence strings**. Official web/API documentation and Zenodo metadata are accessible. | The observed schema has no curated binary CPP/non-CPP field. Low uptake is not automatically non-CPP. | First positive-evidence/context catalogue candidate; not a complete positive/negative benchmark. |
| **CPPsite / CPPsite2.0** | Earlier primary databases and historical downloads; CPPsite2 reports 1,855 records and approximately 1,700 unique sequences. | Predominantly reported CPP evidence; not an independently measured negative class. | Trace ancestry and source references; do not add old/new versions as independent data. |
| **CellPPD historical benchmark releases** | Received plain-text positive/negative lists for Sanders, Dobchev, Hansen and Hällbrink; lab repository also lists versionable copies. | Reported experimental negatives, subject to primary/context/chemistry review and conflicting release records. | Best immediate leads for measured negatives; review row evidence before selecting a comparison. |
| **MLCPP2.0 Layer 1** | Official FASTA received: training **573 positive / 573 negative**, independent **157 / 2,184**, by original header classes. Layer 2 has separate download links. | Negative lineage is inherited/mixed; being a labelled non-CPP does not establish experimental non-penetration. Layer 2 Low/High is another task. | Essential training/exposure reference, not automatically an unseen experimental-negative benchmark. |
| **LightCPPgen data** | Received exact training/independent FASTA and separate binary target CSVs at the accepted source pin. | Same MLCPP2.0 ancestry; one independent target/header discrepancy remains unresolved. | Establish actual file identity/alignment and conservative exposure exclusions before evaluating. |
| **PerseuCPP data** | Received first-layer training matrix: **1,934 rows, 967/967 labels**, 837 columns including sequence/label; four validation CSVs. | Final paper explicitly acknowledges nonexperimental negatives. The exact fitted-artifact lineage remains partial. | Source/label/overlap audit; a training-file name is not a qualified build manifest. |
| **CPP924 / KELM / CPP1708 families** | Original papers and accessible provider copies/listings; CPP1708 offers SMILES CSVs with train/valid/test partitions. | CPP924 negatives are randomly generated; KELM/other corpora mix legacy negatives with assumed background. | Reproducibility/challenge resources after provenance review, not replacements for experimental negatives. |
| **CPP Knowledge Graph, 2026** | Primary descriptor, GitHub source/listing and dashboard with documented RDF/JSON-LD/REST access. Authors report 5,288 source sequence records. Full graph not received. | Derived from CPPsite3; not a new independently measured negative collection. | Promising future context/provenance/ontology resource; not independent evidence by duplication. |
| **CellPPD-Mod** | Primary paper, download page and sequence/structure repository directories visible. No structure archive received. | Published method uses other-function SATPdb peptides as assumed negatives. | Future chemical-domain data lead; current canonical predictors do not receive full modified molecules. |
| **CPP2Vec, TPDB, PeptiVerse/PepLand** | Public dataset directories or download portals observed, with distinct task/split conventions. Large corpora/embeddings not downloaded. | Generated, unlabelled, other-function and measured outcomes must be distinguished per source. | Additional future catalogue leads, not new accepted providers or gold negative sets. |

## CPPsite3: the strongest first catalogue candidate

The [database](https://webs.iiitd.edu.in/raghava/cppsite3/),
[download page](https://webs.iiitd.edu.in/raghava/cppsite3/downloads.php),
[API documentation](https://webs.iiitd.edu.in/raghava/cppsite3/api.php),
[primary paper](https://doi.org/10.1016/j.drudis.2025.104421) and
[pinned CSV](https://github.com/raghavagps/CPPsite3/blob/f6cccf8b316720c43fbcbeee172c3db8fc512b35/cppsite3_main1.csv)
are useful complementary surfaces. The CSV's counts match the paper/repository
4,285-string/6,788-record description; the live home page's roughly 4,143 is a
different source statement. The count is resolved for this frozen CSV, not every
live database surface or chemical-entity definition.

The twenty fields retain PubMed/patent links, sequence/name, chirality, linearity,
terminal/other modifications, uptake annotations/mechanism, cell/animal model,
cargo and localization. Repeated sequence strings are not independent molecules
or experiments; a sequence with twenty canonical letters can still describe
D/mixed chirality or labelled/capped material. Preserve those distinctions and
unknowns. The current assessment profiles do not authorize silently dropping
chemistry to turn every record into a supported complete-molecule prediction.

The repository declares MIT, and received metadata for
[Zenodo 20065423](https://doi.org/10.5281/zenodo.20065423) declares `mit-license`.
The November 15 review read only record and file metadata. The
[later distribution check](peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#cppsite3-distribution-check)
verified the archived license and the byte-identical main CSV.
The older author-namespace repository URL redirects to the same repository
identity, not another independent dataset. [CPPsite2's original
record](https://doi.org/10.1093/nar/gkv1266) remains useful for ancestry and source
evidence. Structural predictions are not experimental structures or activity.

## Experimental-negative leads and their actual limitations

[CellPPD's dataset page](https://webs.iiitd.edu.in/raghava/cellppd/dataset.php)
provides readable files with these locally verified row counts:

| Released subset | Positive rows | Negative rows | Observation |
| --- | --- | --- | --- |
| Sanders-2011b | 111 | 34 | Primary Methods/Table 8 explicitly identify measured non-penetrating analogues/hormones. |
| Dobchev-2010 | 74 | 24 | Three literal strings occur in both released classes. The original paper discusses 101 peptides; do not silently replace the released 98-row count. |
| Hansen-2008 | 66 | 19 | Historical compilation; obtain record-specific experimental and chemistry context. |
| Hällbrink-2005 | 53 | 16 | Historical source with substantial overlap with later compilations. |

The four releases contain **93 negative rows but only 43 distinct raw sequence
strings**. They are not four independent cohorts. Three strings also occur in
the union of the positive files; fourteen appear as sequence strings in CPPsite3.
These observations are not proof of mislabelling: chemistry, cell system, assay
or threshold can differ, and some release errors may also exist. They require
source/context reconciliation rather than a majority vote or silent deletion.

[Sanders et al.](https://doi.org/10.1371/journal.pcbi.1002101) explicitly separates
its 34 measured-negative compilation from random/background negatives and
resampling the same negatives. Its own experiments also find that TP13, previously
non-penetrating in melanoma cells, penetrates their avian systems. This directly
limits a universal negative label. The report's primary references lead back to
[Hällbrink 2005](https://doi.org/10.1007/s10989-005-9393-1),
[Hansen 2008](https://doi.org/10.1016/j.addr.2007.09.003) and
[Dobchev 2010](https://doi.org/10.2174/157340910791202478).
Some primary full texts remain unavailable; a readable historical sequence list
does not supply its complete experimental dossier.

The [current CellPPD repository](https://github.com/raghavagps/CellPPD/tree/4708e09d5a28cc9d843b3bf70c7d1ec93e79d881)
declares MIT and exposes RTF-named benchmark files. Their complete decoded
equivalence to the received web lists is not established here. Source-paper
licences also vary; the Hällbrink article states CC BY-NC 2.0. Do not infer an
umbrella redistribution licence from a web download link or a different mirror.

## Known exposure to our predictors

Use the exact [LightCPPgen data
pin](https://github.com/gabribg88/LightCPPgen/tree/4834b0744bb70126e165968bfd110d252eead66a/data)
and [PerseuCPP data
pin](https://github.com/goalmeida05/PERSEU/tree/e838b63fdb8125ac155048e75ef7df00b03e059b/Datasets).
The official [MLCPP2 download](https://balalab-skku.org/mlcpp2/download/) FASTAs
are byte-identical to LightCPPgen's copies. Perseu's `independent.fasta` has
the same Git blob as that independent FASTA; a redundant second download is
avoided. Three names do not create three independent validation resources.

The inspected training files share **738 literal sequence strings**, with
agreeing labels on those shared strings. Their complete sets differ. Among the
43 historical negative strings, eight occur in LightCPPgen's published training
file and eleven in Perseu's training matrix; their union covers fourteen.
**Twenty-nine** are absent from both inspected training files and the shared
independent FASTA. This is a provenance observation, not an accepted 29-peptide
test panel or proof of independence: other source/selection corpora, close
homologues, modifications and actual binary build history remain unresolved.
The count includes exposure regardless of the training label assigned.

The final PerseuCPP paper's dataset section confirms a multi-source construction
with 967/967 class labels and acknowledges nonexperimental negatives. Its matrix
and selected validation files are source records, not automatic proof of the
exact root model's fitted inputs or published-metric reproduction. The received
CPP924 validation files have 85 positive/98 negative rows; they are not the full
462/462 CPP924 benchmark. MLCPP validation files have 157/2,184 rows. The latter
negative CSV is **headerless**, unlike the other three: a default header parser
would lose its first data record. No native evaluation loader is diagnosed or
changed by this observation.

### One unresolved LightCPPgen target disagreement

The independent FASTA's header classes give **157 positives / 2,184 negatives**.
Its separate target CSV gives **158 / 2,183**. Exactly one ordinal record,
`Negative_1464` (zero-based position 1618), is named negative in the FASTA and
has target 1 in the CSV. The training pair agrees at 573/573.

Static inspection of [feature-engineering source](https://github.com/gabribg88/LightCPPgen/blob/4834b0744bb70126e165968bfd110d252eead66a/src/feature_engineering.py)
and its notebook confirms that the reproduction workflow joins target CSVs by
row index. The cause is unknown: intentional reannotation, source error or
another provenance difference must not be guessed. Both original claims/bytes
are retained; no correction, metric recomputation or model test occurs. C1
native predictions and existing D60 acceptance remain unchanged, with their
original lack of inherited benchmark metrics. The external owner-question draft
stays private; the bounded issue snapshot contains only the already known
model-access issue, with no relevant label-resolution record observed.

## Other useful resources, with narrower roles

**CPP924 and derivatives:** the [original SkipCPP-Pred
Methods](https://doi.org/10.1186/s12864-017-4128-1) explicitly constructs randomly
generated negatives and reports 462/462 final samples. Such data can answer a
synthetic-background challenge, not measured non-penetration. KELM and other
reused corpora inherit older sources. [CPP1708](https://github.com/attilaimre99/CPP1708/tree/76efa75349fab0f32991839c88b775dbfa1d4a4f)
offers SMILES and splits; its [GraphCPP paper](https://doi.org/10.1111/bph.17388)
combines earlier sources and experimental records. Full split bytes, all negative
origins and a separate dataset licence are unreceived in this review. Molecular
SMILES is potentially useful for future chemistry receiving, not permission to
convert it into an accepted plain sequence view.

**CPP2Vec:** [data directories](https://github.com/SSvolou/CPP2Vec/tree/49c8f058ca6d8b95b1fc005ad7d38fda281ed3df/Data)
and the [primary paper](https://doi.org/10.1371/journal.pcbi.1014118) distinguish
generated/experimental training material, inherited classification tests,
uptake efficiency and PMO-delivery datasets. The code repository declares
Apache-2.0; originating data terms remain separate. Its 64/7-peptide PMO data
measure a cargo/function endpoint, not universal CPP negatives. One Methods
description of the old Gautam high/low set also mentions SwissProt; the
[original CellPPD Methods](https://doi.org/10.1186/1479-5876-11-74) defines that
set's negative class as low-uptake CPPs. Do not resolve such provenance wording
by silently relabelling it.

**Name collision:** the old CellPPD dataset named `CPPsite3` is a 187 high /
187 low-uptake set. It is not the modern **CPPsite3 database**. Low-uptake CPPs
remain CPPs; they are negatives only for that efficiency task.

**CPP Knowledge Graph:** the [2026 primary data
descriptor](https://doi.org/10.1038/s41597-026-08110-5),
[source](https://github.com/bio-ontology-research-group/Cell-penetrating-peptides/tree/c374261711551193afa3a35244734be94a22d200)
and [dashboard/documentation](https://cppkg.bio2vec.net/dataset/) link CPPsite3
records to cell lines, cargo, mechanism, localization, documents and ontologies.
The dashboard explicitly declares CC BY 4.0 for the graph. It is especially
relevant to future evidence/context integration. Ontology/Graph-RAG normalization
is derived annotation, not a new experiment; source counts and data lineage
cannot be treated as independent evidence. Full RDF, live query operation and
download integrity remain unreceived.

**CellPPD-Mod:** the [primary paper](https://doi.org/10.3389/fmicb.2018.00725)
describes 732 modified CPPs and 732 other-function SATPdb peptides used as
negatives, split 582/582 for training and 150/150 for validation. Those negative
assignments are not thereby measured absence of CPP activity. [Downloads](https://webs.iiitd.edu.in/raghava/cellppdmod/download.php)
and [repository directories](https://github.com/raghavagps/CellPPD-Mod/tree/bed0203f3ae71eb733d8021aac6b60caf6394566)
are visible, with MIT declared in the repository. The repository README instead
reports 949/324 and 1,273 total, unlike the primary paper; the variant/count and
licence scope need receiving before adoption. No structure/PDB archive is
downloaded or prepared.

**TPDB:** its [help](https://www.tpdb.cc/help/),
[split download portal](https://www.tpdb.cc/benchmark/download/) and API
documentation are readable. It aggregates CPPsite3, MLCPP2, PerseuCPP, CellPPD,
Peptipedia and CellPPD-Mod. Its TR/PU/BI schemes and other-function labels must be
traced to record-level evidence; names and similarity-controlled splits do not
establish measured negatives or independence from our providers. Full CPP split
files, explicit reusable dataset licence and chemical/assay reconciliation are
unreceived. It remains a future multi-family data lead.

**PeptiVerse/PepLand:** the [2026 primary
description](https://doi.org/10.1038/s41467-026-74167-w) reports a canonical CPP
task with 1,162/1,162 examples and UniProt-derived negatives. The [official data
repository](https://huggingface.co/datasets/ChatterjeeLab/PeptiVerse_data/tree/main)
is accessible, including a small-metadata-file route for `permeability_penetrance`
separate from learned embedding collections. The entire repository reports
62.5 GB; it is not downloaded. The dataset card is empty and a dataset-specific
licence is unverified. PAMPA, Caco-2 and CPP tasks are distinct endpoints, and
neither passive-permeability measurements nor UniProt background become measured
CPP negatives by changing the task name.

## Future incorporation, calibration and retraining

The investigator-directed long-term goal is broader than adding more predictor
adapters: PeptideMT should support important literature data resources for
training/evaluation and later method improvement, across peptide families.
Concrete ingestion/storage/public APIs, data distribution and fit procedures
remain future design work. A family label absent from an AMP or another peptide
database is unknown CPP evidence, not a universal negative.

Recommend keeping immutable source versions/terms and record locators; chemical
entity and sequence-query relations; assay/control/dose/time/cell/cargo and
measurement units; original/derived/experimental/assumed label roles; repeated
observations/conflicts; and model training/selection/calibration/test exposure.
Deduplication for splitting must not erase original observations or collapse
different chemical/context outcomes into one universal sequence truth. Reusable
molecular operations and maps remain MolSysMT-owned; PeptideMT owns the peptide
question, orchestration, scientific cohort/readout policy and interpretation.

Calibration aims to make a model's assigned probabilities match outcome
frequencies in a defined use domain; it is separate from improving discrimination
through retraining. Neither creates reliable truth from assumed negatives.
Future training/selection/calibration/final-test roles need protected data and
appropriate group/source/homology separation; a balanced synthetic corpus does
not determine the real-world CPP prior. No numerical split, threshold, metric
or calibration algorithm is selected here. New fits would be separate candidates,
with accepted original bundles and historic results unchanged. LightCPPgen's
custom-data documentation also notes that its accepted fast optimizer is tied
to the twenty-feature model; arbitrary retraining is not a drop-in qualified
replacement.

The next recommended data-only discussion is whether to start a source/assay/
chemistry dossier for the 43 historical negative strings, prioritizing Sanders'
34 and cross-linking CPPsite3 context. Review the 29 raw strings absent from the
inspected training/test files without calling them an independent cohort.
Only after resolving inclusion, labels, context, chemistry and exposure should
we propose a fixed comparison and fresh scientific execution ledger. Current
tests, recalibration and retraining remain uncommissioned.

## Receiving, preservation and limitations

Both serial public-source receiving batches complete; the first static audit
stops on the real target/header discrepancy. Its diagnostic retry enumerates
unresolved claims rather than enforcing agreement, preserving original files
and the failed attempt. No data is relabelled or repaired. Documentation checks
do not qualify a model or dataset scientifically. Detailed source snapshots,
byte identities, raw label/corpus locators, unavailable web/PDF/API surfaces,
host observations and preservation checks stay in a new ignored receipt.

The latest central guide blob `e2bbfb36e2cd29d8afa09b21ec9716632d48d664` and
the resource-aware execution policy are read. The trusted local bounded direct
profile is applied to lightweight source work; no scheduler/reservation or
whole-host protection is claimed. Policy sync/adoption #61/#201 remains separate.
Original sources, models, environments, C1 and historical custody are preserved.
OpenCASTp stays pending globally and is unnecessary here. No package installation,
public post, author contact, attachment, commit/push or release occurs.
