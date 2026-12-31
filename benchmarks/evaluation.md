# How to compare two papers

[Home](../README.md) · [Data index](README.md) · [Model index](../models/README.md)

A useful first question is **what must be new at test time?** A new measurement, a new drug and a new patient lead to different experiments. The following examples describe evaluation choices. Use the cited benchmark’s own protocol when reproducing its results.

## 1. A new chemical series

Start with [MoleculeNet](https://doi.org/10.1039/C7SC02664A) and a [versioned loader](https://deepchem.readthedocs.io/en/latest/api_reference/moleculenet.html). These are **published Table 1** counts and recommended protocols. Filtering invalid molecules or changing the target list changes the counts.

| Dataset | Compounds | Tasks | Split | Measure |
| --- | ---: | ---: | --- | --- |
| BBBP | 2,053 | 1 | Scaffold | ROC-AUC |
| BACE | 1,522 | 1 | Scaffold | ROC-AUC |
| Tox21 | 8,014 | 12 | Random | ROC-AUC |
| MUV | 93,127 | 17 | Random | PRC-AUC |
| ESOL | 1,128 | 1 | Random | RMSE |
| FreeSolv | 643 | 1 | Random | RMSE |
| QM9 | 133,885 | 12 | Random | MAE |

For a scaffold transfer study on a dataset originally evaluated with a random split, label the result as a new experiment. Save identifiers, split memberships, standardization rules and missing-label masks. Fit imputation and scaling on the training partition.

[Property prediction](../topics/mol/README.md#property) · [ADMET](../topics/drug/README.md#admet) · [OGB PCQM4Mv2 results and protocol](https://ogb.stanford.edu/docs/lsc/pcqm4mv2/)

## 2. A distant protein family

Use the [GearNet task definitions](https://openreview.net/forum?id=to3qCB3tOh9) and keep a record of chains lost during structure processing. The fold task reports three levels of novelty, each with the same training and validation set. Comparing a family-level score to a fold-level score confounds the model with the evaluation split.

For a representation study, freeze the encoder, fix the pooling rule and probe search budget, and report validation and test results for the same checkpoint. For a mutation study, compute association within each assay before aggregating across assays. [ProteinGym](https://proteingym.org/) has separate benchmark tracks.

[Protein split counts](../chapters/single-modal-learning/protein/README.md#fold) · [Function annotation](../topics/protein/README.md#function) · [Variant scoring](../topics/protein/README.md#mutation)

## 3. A longer DNA context

Suppose two encoders can process different context lengths. Freeze example IDs, reference assembly, labels, prediction positions and strand conventions first. Assign loci to partitions, then expand to the largest window and audit cross-partition overlap. Include a distance-only baseline for enhancer–gene prediction.

For the same labeled locus, distinguish a center crop from a tiled full window. Report the actual number of nucleotides read by each method, internal padding, aggregation and any omitted examples. In an allele comparison change only the designated allele and preserve flanking sequence.

[Genomic Benchmarks](https://github.com/ML-Bioinfo-CEITEC/genomic_benchmarks) · [Long-context models](../topics/dna/README.md#glm) · [Regulatory benchmarks](../topics/dna/README.md#genomebench)

## 4. An unseen perturbation

In a drug-disjoint test, group doses and replicates by compound before splitting. Specify whether test cell types were present in training and which control profiles are available. Compare a no-change predictor, the training-set mean change and a simple linear model under the same conditions.

For each condition, subtract a matched control in a declared expression space. Compute correlation and error across the same genes per condition, then aggregate across drugs. Report how constant vectors were handled. A raw-expression score can be dominated by the shared control profile. Select variable genes using the training partition only.

[chemCPA](https://proceedings.neurips.cc/paper_files/paper/2022/hash/aa933b5abc1be30baece1d230ec575a7-Abstract.html) · [Simple baselines](https://pubmed.ncbi.nlm.nih.gov/40759747/) · [Perturbation response](../topics/cell/README.md#perturb)

## 5. Ranking genes within a locus

Fix the locus boundaries, candidate list, genome build and evidence cutoff before evaluating a ranking method. Keep overlapping loci together. Use nearest-gene and distance-only baselines when positions are available. For each method, record the number of loci with a reference gene in the candidate set. Report recall at k on eligible loci and the number excluded.

For example, if 8 out of 10 loci contain a labeled gene and a method places that gene in its top three at 6 loci, candidate coverage is 8/10 and conditional recall at three is 6/8. Reporting both separates candidate generation from ranking quality.

[Open Targets Genetics](https://pubmed.ncbi.nlm.nih.gov/33045747/) · [Gene prioritization](../topics/network/README.md#gene)

## Minimum comparison record

| Record | Include |
| --- | --- |
| Data | Release, accessions, inclusion criteria, IDs and counts before and after filtering |
| Split | Unit of independence, partition files, overlap checks, random seeds |
| Method | Checkpoint revision, preprocessing, trainable components, model selection budget |
| Evaluation | Metric definition and direction, aggregation, baselines, validation and held-out test scores |
| Uncertainty | Independent sampling unit, paired comparisons, replicate count, exclusions |
| Reuse | Code revision, environment, command, license and data access conditions |

Keep the held-out test set outside model selection. For precision–recall metrics, state whether the implementation computes average precision or integrates the curve with trapezoids.
