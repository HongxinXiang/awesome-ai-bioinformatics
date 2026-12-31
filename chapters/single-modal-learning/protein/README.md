[Original chapters](../../../chapters/README.md) · [Current task guide](../../../topics/protein/README.md#plm)

# 1. Protein benchmarks
- protein function prediction
  - Enzyme reaction
  - GO term
  - EC (Enzyme Commission) number
- protein fold classification
- structural similarity prediction
- protein-ligand binding affinity prediction

# 2. Benchmark datasets

For the classification tasks below, counts refer to [GearNet, Table 4, p. 19](https://openreview.net/pdf/fcf1d34c0463c5072ee49ce930224e980675829b.pdf#page=19). Re-downloading structures can change the number of chains when PDB entries become obsolete.

## 2.1 Protein function prediction

### Enzyme reaction (React.)

**Dataset.** This data set contains **37,428 proteins from 384 different EC numbers** ([Baike](https://baike.baidu.com/item/EC%E7%BC%96%E5%8F%B7/9728081?fromModule=search-result_lemma), [wiki](https://en.wikipedia.org/wiki/Enzyme_Commission_number)) . The task consists of, given a 3D structure of an enzyme, to predict its complete EC number, e.g. 4.2.3.1, among the 384 numbers available in the dataset. The proteins in the data set are split into three sets, training, validation, and testing, using sequence clusters to separate related proteins. Thus, we obtain 29,215 proteins for training, 2,562 proteins for validation, and 5,651 for testing.

**Metric.** Performance is measured with **mean accuracy** on the test set.

### GO term

**Dataset.** Predict multiple Gene Ontology terms for each protein. Train and evaluate molecular function, biological process and cellular component labels separately. GearNet lists 29,898 / 3,322 / 3,415 chains for train / validation / test. Record the ontology release and sequence identity threshold when comparing subsets.

**Metric.** Performance is measured **using protein-centric maximum F-Score**, $F_{max}$. This metric measures the precision and recall of the predictions for each protein independently, and computes their mean. These means are then used to compute the F-score. $F_{max}$ is the maximum F-score among the different thresholds t tested in the range [0,1]. Formally:

$F_{max}=\mathop{max}\limits_{t}\{\frac{2p(t)r(t)}{p(t)+r(t)}\}$ , $p(t)=\frac{1}{|M(t)|}\sum_{i\in M(t)}\frac{|TP_i(t)|}{|Pred_i(t)|}$, $r(t)=\frac{1}{|N|}\sum_{i\in N}\frac{|TP_i(t)|}{|P_i|}$

where $TP_i(t)$ is the set of correctly predicted GO terms for protein i using threshold t, $Pred_i(t)$ if the set of predicted GO terms for protein $i$ using threshold $t$, $N$ is the set of all proteins in the test set, and $M(t)$ is the set of proteins for which we predict at least one GO term using threshold $t$.

### EC number

**Dataset.** The EC task contains 19,198 proteins (15,550 train set, 1,729 validation set and 1,919 test set), which are selected from the third and fourth levels of the EC tree, forming 538 binary classification tasks. **The EC numbers describe protein catalysis of biochemical reactions**. Both EC and GO prediction aim to answer the question: whether a protein has a particular function. Unlike the 384-class reaction task, this is a multi-label problem.

**Metric.** As for GO, use the **protein-centric maximum F-score**, $F_{max}$.

## 2.2 Protein fold classification

### Fold

**Dataset.** Predict one of 1,195 SCOPe fold labels. GearNet describes a source collection of 16,712 proteins. Table 4 reports 12,312 training and 736 validation examples shared across three evaluations.

| Test split | Examples |
| --- | ---: |
| Family | 1,272 |
| Superfamily | 1,254 |
| Fold | 718 |

Report the three accuracies separately. The five partition counts sum to 16,292. The paper does not reconcile this sum with the stated collection size.

**Metric.** Performance is measured with **mean accuracy** on the test sets.

## 2.3 Structural similarity prediction
### DaliLite

**Dataset.** This dataset is composed of **140 protein domains from the SCOPe database for which similar proteins have to be found from a set of 15,211 protein chains**. Moreover, they provide another set composed of 176,022 protein chains, which can be used to train a distance metric. In this benchmark, **different similarity levels are considered** based on the SCOPe classification hierarchy, Fold, Superfamily, and Family.

**Metric.** $F_{max}=\mathop{max}\limits_{n}\frac{2p(n)r(n)}{p(n)+r(n)}=\mathop{max}\limits_{n}\frac{2TP(n)}{n+T}$ ($p(n)$ is precision, $r(n)$ is recall, $T$ is the number of structures in the class)

### GraSR

**Dataset.** This dataset contains two sets, **13,265 protein domains from the SCOPe database used as queries for comparison and 1,914 protein chains from the PDB database used as targets.**

**Metric.** This dataset considers a hit when the TMScore between the target protein chain and the protein domain is higher than $0.9\times m$, where $m$ is the maximum TMScore between the target protein and all the query protein domains in the main set.The performance is measured with **the hit ratio of the first $k$ query proteins** in the sorted list: $HR_k=\frac{1}{T}\sum_{i=1}^T\frac{N'_i(k)}{min(k,N_i)}$

## 2.4 Protein-ligand binding affinity prediction

**Dataset.** The [ATOM3D benchmark](https://www.atom3d.ai/) source collection contains **4,709 filtered protein–ligand pairs from the PDBind database (version 2019)** with their corresponding binding affinity, expressed in molar units of the inhibition constant (Ki) or dissociation constant (Kd). We do not distinguish between these constants and predict the negative log transformation of these, pK = −log(K). After filtering, the two protocols retain different numbers of pairs. The task contains two datasets with different maximum sequence similarity between the train and test set, 60% and 30%. Each of these is further divided into train, validation, and test sets, each containing 3,507, 466, and 490 respectively for the 30 % dataset, and 3,678, 460, and 460 for the 60 % dataset.

**Metric.** Performance is measured with **root mean squared error (RMSE)**, and Pearson and Spearman correlation coefficients.

# References

Zhang et al. [Protein Representation Learning by Geometric Structure Pretraining](https://openreview.net/forum?id=to3qCB3tOh9). ICLR 2023.

Hermosilla, Pedro, and Timo Ropinski. "Contrastive representation learning for 3d protein structures." [arXiv:2205.15675](https://arxiv.org/abs/2205.15675) (2022).
