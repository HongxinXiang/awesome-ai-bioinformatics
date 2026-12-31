[Original chapters](../../../../chapters/README.md) · [Current task guide](../../../../topics/mol/README.md#conformer)

# Molecular conformer generation

```mermaid
flowchart TD
  A["Molecule with stereochemistry"] --> B["Distance geometry"]
  A --> C["Coordinate diffusion or flow"]
  A --> D["Torsional sampling"]
  B --> E["Matched sampling budget"]
  C --> E
  D --> E
  E --> F["Coverage of reference conformers"]
  E --> G["Distance to nearest reference"]
  F --> H["Report threshold and aggregation by molecule"]
  G --> H
```

<details>
<summary>Original method map</summary>

![Original topic map](./mindmap-mcg.png)

</details>

# Benchmark datasets

Two common benchmarks for molecular conformation generation are **GEOM-QM9** and **GEOM-Drugs**.

The following two protocols are from [Direct Molecular Conformation Generation](https://arxiv.org/abs/2202.01356). Keep molecules grouped when comparing conformer sets.

|                | GEOM-QM9 | GEOM-Drugs |
| -------------- | -------- | ---------- |
| Training set   | 200K     | 200K |
| Validation set | 2.5K     | 2.5K |
| Test set       | 22408    | 14324 |

**large-scale setting**

|                | GEOM-QM9 | GEOM-Drugs |
| -------------- | -------- | ---------- |
| Training set   | 1.37M    | 2M |
| Validation set | 165K     | 100K |
| Test set       | 174K     | 100K |

# Datasets

[GEOM data and split files](https://github.com/learningmatter-mit/geom) · [Dataset paper](https://doi.org/10.1038/s41597-022-01288-4)

# Reviews

Progress in Computational Chemistry (*Interdisciplinary Science Letters*, 2018) [Paper](https://www.hanspub.org/DownLoad/Page_DownLoad.aspx?FileName=ISL20180400000_66541862.pdf)

# Direct generation methods

[**DMCG**] Direct Molecular Conformation Generation (*arXiv*, 2022) [Paper](https://arxiv.org/abs/2202.01356) · [Code](https://github.com/DirectMolecularConfGen/DMCG)

[**GEODIFF**] GeoDiff: a Geometric Diffusion Model for Molecular Conformation Generation (*ICLR*, 2022) [Paper](https://arxiv.org/abs/2203.02923) · [Code](https://github.com/MinkaiXu/GeoDiff)

[**CoarseGrainingVAE**] Generative Coarse-Graining of Molecular Conformations (*ICML*, 2022) [Paper](https://proceedings.mlr.press/v162/wang22ag.html) · [Code](https://github.com/wwang2/CoarseGrainingVAE)

# Intermediate geometric elements-based methods

Intermediate geometric elements include atomic distances, torsion angles and the gradients w.r.t. (with regard to) inter-atomic distances, etc.

## Inter-atomic distances

[**CGCF-ConfGen**] Learning Neural Generative Dynamics for Molecular Conformation Generation (*ICLR*, 2021) [Paper](https://openreview.net/forum?id=pAbm1qfheGk) · [Code](https://github.com/luost26/CGCF-ConfGen)

[**GraphDG**] A generative model for molecular distance geometry (*ICML*, 2020) [Paper](https://arxiv.org/abs/1909.11459) · [Code](https://github.com/gncs/graphdg)

GraphAF generates molecular graphs. See [the flow models](../molecular-generation-and-optimization/README.md#214-flow) for that separate task.

## Torsion angles

[**Torsional Diffusion**] Torsional Diffusion for Molecular Conformer Generation (NeurIPS 2022) [Paper](https://proceedings.neurips.cc/paper_files/paper/2022/hash/994545b2308bbbbc97e3e687ea9e464f-Abstract-Conference.html) · [Code](https://github.com/gcorso/torsional-diffusion)

## Gradients with respect to interatomic distances

[**ConfGF**] Learning Gradient Fields for Molecular Conformation Generation (*ICML*, 2021) [Paper](https://arxiv.org/abs/2105.03902) · [Code](https://github.com/DeepGraphLearning/ConfGF)

[**DGSM**] Predicting Molecular Conformation via Dynamic Graph Score Matching (*NeurIPS*, 2021) [Paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/a45a1d12ee0fb7f1f872ab91da18f899-Abstract.html)
