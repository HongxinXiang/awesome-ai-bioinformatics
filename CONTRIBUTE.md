# Contributing

[Home](README.md) · [Catalog fields](data/README.md)

Propose one focused addition or correction per pull request. Explain what a reader can learn from it and include a primary source. Use English throughout the catalog.

## Before adding a record

1. Search the tables and the original lists for the title, method alias, DOI or accession. Update the existing record if a preprint has been published. Check any model rows that reference the old paper URL.
2. Choose the closest task in [tasks.tsv](data/tasks.tsv). Add one primary record per work, even if the method applies to several fields.
3. Check the title, venue and year against proceedings, the publisher or a bibliographic record. Prefer stable publication links. Use the code field for author or project implementations. If uncertain, use an em dash. Clearly identify community implementations in explanatory prose.
4. For data, check access conditions, version, units and the meaning of labels. Cite a source for any numeric statistic. For models, identify the checkpoint when reporting parameter counts. Link to documentation when direct weight downloads are restricted.
5. Check spelling, grammar and whether the entry adds a useful baseline, benchmark, comparison or learning resource.

## Make the change

Edit the UTF-8 TSV files in [data](data/README.md). Preserve the headers and avoid embedded tabs or newlines. Field IDs double as stable anchors. For a new field also add a short landscape row. Conference and preprint venue names must match [venues.tsv](data/venues.tsv). A paper can appear there only through its venue.

Run these commands at the repository root using Python 3.10 or later. No packages are required.

```bash
python scripts/build.py
python scripts/build.py --check
python scripts/check_links.py
python -m unittest discover -s tests -v
git diff --check
```

Include the changed tables and generated files together. The build owns the topic, model, benchmark, tutorial and publication indexes, the landscape SVG and the part of the homepage between the catalog markers. Edit other prose directly. Keep old URLs working when moving a resource.

Run `python scripts/check_links.py --external` to probe public links from a trusted checkout. This is optional and can take several minutes. Access challenges, rate limits and temporary failures require manual review. Confirm the destination before deleting or replacing an entry.

## Submit

Open a pull request with a short rationale, source links, access caveats and the results of the checks. For a correction, describe the old and new values. For large changes, provide the selection criteria and any known gaps. Please do not upload paywalled papers, private data, credentials or model files.
