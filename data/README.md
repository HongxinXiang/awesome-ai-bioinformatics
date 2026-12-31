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
| [methods.tsv](methods.tsv) | A searchable method name and an optional link from a second task | Paper URL and unique method name |
| [models.tsv](models.tsv) | A pretrained encoder, model family or released embedding set | Paper URL from the papers table |
| [resources.tsv](resources.tsv) | A tool, database tutorial or learning resource | Learning group |
| [venues.tsv](venues.tsv) | Conference or preprint server placement | Exact venue name |

## Read the counts

A paper appears once in the paper table under one primary task. The task and year pages reuse that row. Multiple models may share the same publication. Only the selected records in these tables count toward the homepage totals. The [original reading lists](../chapters/README.md) provide additional historical context.

Add a row to [methods.tsv](methods.tsv) when readers need a short name or a direct link to a paper. Keep the published title in the paper table. The generator adds the short name to the topic and year pages when the title omits it. Set `related_task` to a different task ID or use `—` to omit the extra link. For example, [VideoMol](../topics/mol/README.md#method-videomol) has one citation under molecular representations and a link from property prediction. These links do not change the paper count.

Publication years use the selected source record, typically the issue year or conference year. A paper link may point to a freely accessible manuscript of the published work. Check the paper before citing it. The conference index includes workshops, findings and the proceedings supplements in Bioinformatics. The joint ISMB/ECCB 2025 meeting is listed separately from ISMB 2026 and ECCB 2026. For example, a paper listed in the [NeurIPS 2026 program](https://neurips.cc/Downloads/2026) may link to its manuscript on arXiv. It counts once under NeurIPS. Papers with only a preprint record are listed by server. The journals index also collects book chapters and non-conference series.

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

The primary links point to sources such as [PubMed](https://pubmed.ncbi.nlm.nih.gov/), [PMLR](https://proceedings.mlr.press/), [NeurIPS](https://proceedings.neurips.cc/), [OpenReview](https://openreview.net/), [ACL Anthology](https://aclanthology.org/) or publishers. The AlphaGenome 2 and AlphaGenome Atlas links open the official API client. The Virtual Cell Challenge 2026 link provides the scoring software. Check each repository and model card for available checkpoints, training code and access terms. A dash in the code or parameter column means no value was recorded. It does not imply that no implementation or estimate exists.

Coverage is selective. Source access, links and licenses can change. No benchmark scores have been rerun for this collection.
