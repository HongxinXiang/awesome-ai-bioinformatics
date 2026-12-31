![Genomic signals and a DNA helix flow into a folded protein, cells and a network](asset/bioinformatics.jpg)

# Awesome AI Bioinformatics

<!-- catalog:start -->

A field guide to AI in biology. Explore **66 tasks** across **12 fields**, from protein folding to spatial omics.

**[1013 papers](papers/README.md)** · **[142 data resources](benchmarks/README.md)** · **[94 models](models/README.md)** · **[75 tutorials and tools](tutorials/README.md)** · **[Evaluation guide](benchmarks/evaluation.md)** · **[Contribute](CONTRIBUTE.md)**

## Browse by task

| Field | Tasks |
| --- | --- |
| **[Molecules](topics/mol/README.md)** | [Molecular representations](topics/mol/README.md#mrepr) · [Molecular geometry and electron density](topics/mol/README.md#electron-density) · [Property prediction](topics/mol/README.md#property) · [Conformation generation](topics/mol/README.md#conformer) · [Generation and optimization](topics/mol/README.md#molgen) · [Chemical diagram recognition](topics/mol/README.md#ocsr) · [Reaction and retrosynthesis prediction](topics/mol/README.md#reaction) |
| **[Proteins](topics/protein/README.md)** | [Protein representation learning](topics/protein/README.md#plm) · [Structure prediction](topics/protein/README.md#structure) · [Function annotation](topics/protein/README.md#function) · [Variant scoring](topics/protein/README.md#mutation) · [Interaction prediction](topics/protein/README.md#ppi) · [Conformational dynamics](topics/protein/README.md#dynamics) |
| **[DNA and genomics](topics/dna/README.md)** | [Genome foundation models](topics/dna/README.md#glm) · [Regulatory activity](topics/dna/README.md#regulatory) · [Noncoding variant effects](topics/dna/README.md#variant) · [Expression from sequence](topics/dna/README.md#expression) · [Chromatin contacts](topics/dna/README.md#genome3d) · [Genomic benchmarks](topics/dna/README.md#genomebench) |
| **[RNA and transcriptomics](topics/rna/README.md)** | [RNA representations](topics/rna/README.md#rlm) · [Secondary structure](topics/rna/README.md#fold) · [Splice prediction](topics/rna/README.md#splice) · [RNA–protein binding](topics/rna/README.md#rbp) · [Noncoding RNA annotation](topics/rna/README.md#ncrna) |
| **[Single-cell biology](topics/cell/README.md)** | [Cell foundation models](topics/cell/README.md#clm) · [Cell type annotation](topics/cell/README.md#annotation) · [Integration and batch correction](topics/cell/README.md#batch) · [Trajectory inference](topics/cell/README.md#trajectory) · [Perturbation response](topics/cell/README.md#perturb) |
| **[Drug discovery](topics/drug/README.md)** | [Drug–target interaction](topics/drug/README.md#dti) · [Binding affinity](topics/drug/README.md#affinity) · [Molecular docking](topics/drug/README.md#dock) · [Drug–drug interaction](topics/drug/README.md#ddi) · [Drug repurposing](topics/drug/README.md#repurpose) · [Drug response](topics/drug/README.md#response) · [ADMET](topics/drug/README.md#admet) |
| **[Spatial omics](topics/spatial/README.md)** | [Spatial domains](topics/spatial/README.md#domain) · [Cell type deconvolution](topics/spatial/README.md#deconv) · [Spatial alignment](topics/spatial/README.md#align) · [Cell communication](topics/spatial/README.md#communication) · [Expression from histology](topics/spatial/README.md#histogene) |
| **[Multi-omics](topics/multi/README.md)** | [Joint embeddings](topics/multi/README.md#joint) · [Cross-modality prediction](topics/multi/README.md#cross) · [Patient stratification](topics/multi/README.md#subtype) · [Single-cell multi-omics](topics/multi/README.md#paired) · [Missing modalities](topics/multi/README.md#missing) |
| **[Mass spectrometry](topics/ms/README.md)** | [Spectrum prediction](topics/ms/README.md#spectra) · [Metabolite identification](topics/ms/README.md#metabolite) · [Peptide identification](topics/ms/README.md#peptide) · [Retention time](topics/ms/README.md#retention) · [Spectral representations](topics/ms/README.md#msrep) |
| **[Biomedical imaging](topics/image/README.md)** | [Cell segmentation](topics/image/README.md#segment) · [Morphological profiling](topics/image/README.md#profile) · [Computational pathology](topics/image/README.md#pathology) · [Cell tracking](topics/image/README.md#tracking) · [Microscopy restoration](topics/image/README.md#microscopy) |
| **[Biological networks](topics/network/README.md)** | [Gene regulatory networks](topics/network/README.md#grn) · [Protein networks](topics/network/README.md#interactome) · [Knowledge graphs](topics/network/README.md#knowledge) · [Disease gene prioritization](topics/network/README.md#gene) · [Pathway inference](topics/network/README.md#pathway) |
| **[Biomedical language models and agents](topics/llm/README.md)** | [Biomedical pretraining](topics/llm/README.md#nlp) · [Entity and relation extraction](topics/llm/README.md#extract) · [Literature retrieval](topics/llm/README.md#retrieve) · [Question answering](topics/llm/README.md#qa) · [Research assistants](topics/llm/README.md#agent) |

<a id="research-landscape"></a>

<details>
<summary><strong>What should the model generalize to?</strong> See example test splits for all 12 fields.</summary>

Choose a test set that reflects the intended use. For example, to study transfer to unseen patients, keep all samples from each patient in the same split.

| Field | Input | Prediction | Hold out |
| --- | --- | --- | --- |
| [Molecules](topics/mol/README.md) | Molecular graphs | Property or conformer | Scaffold |
| [Proteins](topics/protein/README.md) | Sequences and structures | Function or fold | Homology cluster |
| [DNA and genomics](topics/dna/README.md) | Genomic intervals | Regulatory activity | Chromosome |
| [RNA and transcriptomics](topics/rna/README.md) | Transcripts | Base pairs or splice sites | RNA family |
| [Single-cell biology](topics/cell/README.md) | Single-cell counts | Cell identity or response | Donor or perturbation |
| [Drug discovery](topics/drug/README.md) | Compounds and targets | Affinity or sensitivity | Drug or target |
| [Spatial omics](topics/spatial/README.md) | Counts and coordinates | Tissue domains | Specimen |
| [Multi-omics](topics/multi/README.md) | Paired assays | Missing measurements | Individual |
| [Mass spectrometry](topics/ms/README.md) | Fragment spectra | Analyte identity | Compound |
| [Biomedical imaging](topics/image/README.md) | Microscopy and slides | Masks or slide labels | Patient or plate |
| [Biological networks](topics/network/README.md) | Nodes and relations | Missing associations | Entity or time |
| [Biomedical language models and agents](topics/llm/README.md) | Articles and questions | Ranked evidence | Document or time |

[View as a diagram](asset/landscape.svg) · [Open the TSV file](data/routes.tsv)

</details>

<!-- catalog:end -->

## Where to start

| Research question | Start here | What to check |
| --- | --- | --- |
| Can I predict properties of a new chemical series? | [Molecular properties](topics/mol/README.md#property) | Shared scaffolds, duplicate structures and missing assay labels |
| Can embeddings recognize a distant protein family? | [Protein representations](topics/protein/README.md#plm) | Sequence identity, alignment coverage and probe budget |
| Does longer DNA context improve regulatory predictions? | [Regulatory activity](topics/dna/README.md#regulatory) | Identical loci, usable context and window overlap |
| Can a model predict the effect of an unseen drug? | [Single-cell perturbations](topics/cell/README.md#perturb) | Drug-disjoint splits, matched controls and simple baselines |
| Can a model find evidence for its answer? | [Literature retrieval](topics/llm/README.md#retrieve) | Corpus date, article versions and citation support |

The [evaluation guide](benchmarks/evaluation.md) walks through five comparisons, including a test of whether longer DNA context helps and a worked example of gene ranking.

## Collections

- [Conference papers](conferences/README.md) and [journal articles](journals/README.md) group the same records by publication venue.
- [Original chapters and diagrams](chapters/README.md) preserve the project’s early reading lists, including the [protein benchmarks](chapters/single-modal-learning/protein/README.md) and [single-cell integration examples](chapters/multi-modal-learning/single%20cell%20multi-omics/Readme.md).
- [Machine-readable tables](data/README.md) support filtering, local searches and contributions.

## Recent updates

- **December 2026** · Added 253 papers across all 12 fields. The [2026 index](papers/2026.md) now covers all 66 tasks, including [molecular geometry and electron density](topics/mol/README.md#electron-density), [cell tracking](topics/image/README.md#tracking) and [disease gene prioritization](topics/network/README.md#gene).
- **December 2026** · Added 28 [models](models/README.md), 13 [data resources](benchmarks/README.md) and 9 [tools](tutorials/README.md). Use the method names on task pages to find related work across fields.
- **December 2026** · Added task guides, cross-linked paper and dataset indexes, model access notes and reproducible checks.
- [Earlier milestones](chapters/README.md#project-history) cover the first molecular, protein and conference collections.

## Contributing

Read the [contribution guide](CONTRIBUTE.md) before proposing a paper, dataset, model or correction. Include a primary source and explain which task the entry helps a reader solve. To collaborate, [contact the maintainer](mailto:xianghx21@gmail.com).

Thanks to [all contributors](https://github.com/HongxinXiang/awesome-ai-bioinformatics/graphs/contributors) for building and maintaining this collection.

[MIT license](LICENSE). Linked papers, software, weights and datasets have their own license and access terms.

## Quick links from the original list

<a id="molecules"></a>
<a id="molecular-property-prediction"></a>
<a id="molecular-conformation-generation"></a>
<a id="molecular-generation-and-optimization"></a>

**Molecules** · [Properties](topics/mol/README.md#property) · [Conformers](topics/mol/README.md#conformer) · [Generation](topics/mol/README.md#molgen)

<a id="proteins"></a>
<a id="single-modal-learning"></a>
<a id="multi-modal-learning"></a>

**Biological data** · [Proteins](topics/protein/README.md) · [Sequence models](topics/dna/README.md) · [Multi-omics](topics/multi/README.md)

<a id="conferences"></a>
<a id="tutorials"></a>

**Further reading** · [Conferences](conferences/README.md) · [Tutorials](tutorials/README.md) · [Original table of contents](chapters/README.md)

[![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)
[![License](https://img.shields.io/github/license/HongxinXiang/awesome-ai-bioinformatics)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/HongxinXiang/awesome-ai-bioinformatics)](https://github.com/HongxinXiang/awesome-ai-bioinformatics/commits/master/)
