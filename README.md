<p align="center"><img src="asset/logo.png" width="620" alt="Awesome AI Bioinformatics"></p>

# Awesome AI Bioinformatics

[![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)
[![License](https://img.shields.io/github/license/HongxinXiang/awesome-ai-bioinformatics)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/HongxinXiang/awesome-ai-bioinformatics)](https://github.com/HongxinXiang/awesome-ai-bioinformatics/commits/master/)

A field guide for computer scientists working with biological data. Start with the data you have, find a prediction task, and compare methods under the same evaluation protocol.

**[Datasets and benchmarks](benchmarks/README.md)** · **[Foundation models](models/README.md)** · **[Papers by venue](papers/README.md)** · **[Tutorials and tools](tutorials/README.md)** · **[Contribute](CONTRIBUTE.md)**

<!-- catalog:start -->

**12 fields** · **65 tasks** · **760 papers** · **129 data resources** · **66 models** · **66 learning resources and tools**

## Research landscape

[![Examples of inputs, predictions and units to hold out across the research fields](asset/landscape.svg)](asset/landscape.svg)

## Browse by task

| Field | Tasks |
| --- | --- |
| [Molecules](topics/mol/README.md) | [Molecular representations](topics/mol/README.md#mrepr) · [Property prediction](topics/mol/README.md#property) · [Conformation generation](topics/mol/README.md#conformer) · [Generation and optimization](topics/mol/README.md#molgen) · [Chemical diagram recognition](topics/mol/README.md#ocsr) · [Reaction and retrosynthesis prediction](topics/mol/README.md#reaction) |
| [Proteins](topics/protein/README.md) | [Protein representation learning](topics/protein/README.md#plm) · [Structure prediction](topics/protein/README.md#structure) · [Function annotation](topics/protein/README.md#function) · [Variant scoring](topics/protein/README.md#mutation) · [Interaction prediction](topics/protein/README.md#ppi) · [Conformational dynamics](topics/protein/README.md#dynamics) |
| [DNA and genomics](topics/dna/README.md) | [Genome language models](topics/dna/README.md#glm) · [Regulatory activity](topics/dna/README.md#regulatory) · [Noncoding variant effects](topics/dna/README.md#variant) · [Expression from sequence](topics/dna/README.md#expression) · [Chromatin contacts](topics/dna/README.md#genome3d) · [Genomic benchmarks](topics/dna/README.md#genomebench) |
| [RNA and transcriptomics](topics/rna/README.md) | [RNA representations](topics/rna/README.md#rlm) · [Secondary structure](topics/rna/README.md#fold) · [Splice prediction](topics/rna/README.md#splice) · [RNA–protein binding](topics/rna/README.md#rbp) · [Noncoding RNA annotation](topics/rna/README.md#ncrna) |
| [Single-cell biology](topics/cell/README.md) | [Cell foundation models](topics/cell/README.md#clm) · [Cell type annotation](topics/cell/README.md#annotation) · [Integration and batch correction](topics/cell/README.md#batch) · [Trajectory inference](topics/cell/README.md#trajectory) · [Perturbation response](topics/cell/README.md#perturb) |
| [Drug discovery](topics/drug/README.md) | [Drug–target interaction](topics/drug/README.md#dti) · [Binding affinity](topics/drug/README.md#affinity) · [Molecular docking](topics/drug/README.md#dock) · [Drug–drug interaction](topics/drug/README.md#ddi) · [Drug repurposing](topics/drug/README.md#repurpose) · [Drug response](topics/drug/README.md#response) · [ADMET](topics/drug/README.md#admet) |
| [Spatial omics](topics/spatial/README.md) | [Spatial domains](topics/spatial/README.md#domain) · [Cell type deconvolution](topics/spatial/README.md#deconv) · [Spatial alignment](topics/spatial/README.md#align) · [Cell communication](topics/spatial/README.md#communication) · [Expression from histology](topics/spatial/README.md#histogene) |
| [Multi-omics](topics/multi/README.md) | [Joint embeddings](topics/multi/README.md#joint) · [Cross-modality prediction](topics/multi/README.md#cross) · [Patient stratification](topics/multi/README.md#subtype) · [Single-cell multi-omics](topics/multi/README.md#paired) · [Missing modalities](topics/multi/README.md#missing) |
| [Mass spectrometry](topics/ms/README.md) | [Spectrum prediction](topics/ms/README.md#spectra) · [Metabolite identification](topics/ms/README.md#metabolite) · [Peptide identification](topics/ms/README.md#peptide) · [Retention time](topics/ms/README.md#retention) · [Spectral representations](topics/ms/README.md#msrep) |
| [Biomedical imaging](topics/image/README.md) | [Cell segmentation](topics/image/README.md#segment) · [Morphological profiling](topics/image/README.md#profile) · [Computational pathology](topics/image/README.md#pathology) · [Cell tracking](topics/image/README.md#tracking) · [Microscopy restoration](topics/image/README.md#microscopy) |
| [Biological networks](topics/network/README.md) | [Gene regulatory networks](topics/network/README.md#grn) · [Protein networks](topics/network/README.md#interactome) · [Knowledge graphs](topics/network/README.md#knowledge) · [Disease gene prioritization](topics/network/README.md#gene) · [Pathway inference](topics/network/README.md#pathway) |
| [Biomedical language models and agents](topics/llm/README.md) | [Biomedical pretraining](topics/llm/README.md#nlp) · [Entity and relation extraction](topics/llm/README.md#extract) · [Literature retrieval](topics/llm/README.md#retrieve) · [Question answering](topics/llm/README.md#qa) · [Research assistants](topics/llm/README.md#agent) |

<!-- catalog:end -->

## Where to start

| Your question | First stop | What to check |
| --- | --- | --- |
| Can my model predict properties of a new chemical series? | [Molecular property prediction](topics/mol/README.md#property) | Scaffold overlap, duplicate structures and missing assay labels |
| Can embeddings recognize a remote protein family? | [Protein representation learning](topics/protein/README.md#plm) | Sequence identity, alignment coverage and the probe budget |
| Does a longer input help predict regulatory effects? | [DNA and genomics](topics/dna/README.md#regulatory) | Identical loci, usable context and overlap between windows |
| Can a model predict the effect of an unseen drug? | [Single-cell perturbations](topics/cell/README.md#perturb) | Drug-disjoint splits, matched controls and simple baselines |
| Can a model retrieve the relevant paper and support its answer? | [Evidence retrieval](topics/llm/README.md#retrieve) | Corpus date, article versions and citation support |

See the [evaluation guide](benchmarks/evaluation.md) for worked examples. The [paper index](papers/README.md) covers selected publications. Each venue has a selective reading list.

## Collections

- [Conference papers](conferences/README.md) and [journal articles](journals/README.md) group the same records by publication venue.
- [Original chapters and diagrams](chapters/README.md) preserve the project’s early reading lists, including the [protein benchmarks](chapters/single-modal-learning/protein/README.md) and [single-cell integration examples](chapters/multi-modal-learning/single%20cell%20multi-omics/Readme.md).
- [Machine-readable tables](data/README.md) support filtering, local searches and contributions.

## Recent updates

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
