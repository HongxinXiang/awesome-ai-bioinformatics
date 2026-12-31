# Catalog data

[Home](../README.md) · [How to contribute](../CONTRIBUTE.md) · [Evaluation guide](../benchmarks/evaluation.md)

The tables use UTF-8, one tab between columns, a header row and one record per line. They can be opened as tables in GitHub, Excel or a short Python script.

| Table | One row describes | Reference |
| --- | --- | --- |
| [topics.tsv](topics.tsv) | A field, guiding question, baseline and main pitfall | Unique field ID |
| [routes.tsv](routes.tsv) | A short example for the landscape diagram | One per field |
| [tasks.tsv](tasks.tsv) | An input and output, methods and evaluation suggestions | Task ID and parent field |
| [datasets.tsv](datasets.tsv) | A named dataset, benchmark or portal and usage note | Primary task |
| [papers.tsv](papers.tsv) | An article, presentation or preprint with a primary link and optional code | Primary task and unique paper URL |
| [models.tsv](models.tsv) | A pretrained encoder, model family or released embedding set | Paper URL from the papers table |
| [resources.tsv](resources.tsv) | A tool, database tutorial or learning resource | Learning group |
| [venues.tsv](venues.tsv) | Conference or preprint server placement | Exact venue name |

## Read the counts

A paper appears once in the paper table under one primary task. The task and year pages reuse that row. Multiple models may share the same publication. Only the selected records in these tables count toward the homepage totals. The [original reading lists](../chapters/README.md) provide additional historical context.

Publication years use the selected source record, typically the issue year or conference year. A paper link may point to a freely accessible manuscript of the published work. Check the paper before citing it. The conference index includes workshops, findings and the ISMB/ECCB proceedings supplement in Bioinformatics. The journals index also collects book chapters and non-conference series.

A portal can contain many studies. A benchmark may repackage several datasets with its own partition and metric. Follow the source for the current license and download process. Dataset notes and task guides include editorial suggestions for independent evaluations. They are separate from the protocols attributed to specific sources in the evaluation guide.

## Find papers locally

Run this example from the repository root with Python 3.10 or later. Replace the two task IDs to change the search.

```python
import csv

with open("data/papers.tsv", encoding="utf-8", newline="") as source:
    for row in csv.DictReader(source, delimiter="\t"):
        if row["task"] in {"regulatory", "variant"} and int(row["year"]) >= 2024:
            print(row["year"], row["title"], row["url"], sep="\t")
```

## Provenance and limits

The primary links point to sources such as [PubMed](https://pubmed.ncbi.nlm.nih.gov/), [PMLR](https://proceedings.mlr.press/), [NeurIPS](https://proceedings.neurips.cc/), [OpenReview](https://openreview.net/), [ACL Anthology](https://aclanthology.org/) or publishers. Repository and model-card links are useful for checking access and checkpoint details. A dash in the code or parameter column means no value was recorded. It does not imply that no implementation or estimate exists.

Coverage is selective. Source access, links and licenses can change. No benchmark scores have been rerun for this collection.
