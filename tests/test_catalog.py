"""Offline regression tests for the catalog and the Markdown generator."""
import shutil
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build
from catalog import DASH, ROOT, load, method_id
import check_links


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = load()
        cls.outputs = dict(build.render(cls.db))

    def test_deterministic_and_current(self):
        self.assertEqual(self.outputs, dict(build.render(load())))
        for name, text in self.outputs.items():
            with self.subTest(file=name):
                self.assertEqual((ROOT / name).read_text(encoding="utf-8"), text.rstrip() + "\n")

    def test_all_local_links(self):
        _, _, _, errors = check_links.check_local()
        self.assertEqual(errors, [])

    def test_papers_in_both_views(self):
        for p in self.db.papers:
            d = self.db.task[p.task].domain
            year = p.year if int(p.year) >= 2023 else "earlier"
            with self.subTest(url=p.url):
                label = build.ref(p)
                self.assertIn(label, self.outputs[f"topics/{d}/README.md"])
                self.assertIn(label, self.outputs[f"papers/{year}.md"])

    def test_publication_buckets_use_venue(self):
        # Conference records may link to an open manuscript on a preprint server.
        preprints = self.outputs["papers/README.md"].split("## Preprints", 1)[1]
        for p in self.db.papers:
            entry = self.db.venue.get(p.venue)
            is_preprint = entry is not None and entry.group == "Preprint"
            with self.subTest(paper=p.url):
                self.assertEqual(build.ref(p) in preprints, is_preprint)
                if is_preprint:
                    self.assertIn(build.paper_label(self.db, p), preprints)
                    continue
                index = "conferences" if entry else "journals"
                self.assertIn(build.anchor("venue-" + build.slug(p.venue)),
                              self.outputs[f"{index}/README.md"])

    def test_separate_2026_proceedings_and_software_labels(self):
        page = self.outputs["papers/2026.md"]
        for meeting, issue in [("ISMB", 1), ("ECCB", 2)]:
            venue = meeting + " · Bioinformatics"
            section = page.split("## " + venue + "\n", 1)[1].split("\n## ", 1)[0]
            self.assertIn("bioinformatics/issue/42/Supplement_" + str(issue), section)
            self.assertEqual(self.db.venue[venue].group, "Conference")
        self.assertIn("[API client](https://github.com/google-deepmind/alphagenome)", page)
        self.assertIn("[Evaluation code](https://github.com/ArcInstitute/cell-eval2)", page)
        self.assertIn(build.anchor("venue-chemistry"), self.outputs["journals/README.md"])

    def test_every_model_and_dataset_is_rendered(self):
        for m in self.db.models:
            self.assertIn(build.link(m.access, m.weights), self.outputs["models/README.md"])
        for d in self.db.datasets:
            self.assertIn(build.link(d.name, d.url), self.outputs["benchmarks/README.md"])

    def test_method_names_and_links(self):
        for m in self.db.methods:
            paper = self.db.ref[m.paper]
            task = self.db.task[paper.task]
            topic = self.outputs[f"topics/{task.domain}/README.md"]
            year = paper.year if int(paper.year) >= 2023 else "earlier"
            with self.subTest(method=m.name):
                target = build.anchor(method_id(m.name))
                self.assertEqual(topic.count(target), 1)
                for page in [topic, self.outputs[f"papers/{year}.md"]]:
                    rows = [r for r in page.splitlines() if build.ref(paper) in r]
                    self.assertEqual(len(rows), 1)
                    self.assertIn(build.text(m.name).casefold(), rows[0].casefold())
                if m.related_task != DASH:
                    related = self.db.task[m.related_task]
                    other = self.outputs[f"topics/{related.domain}/README.md"]
                    link = build.link(m.name, build.paper_target(self.db, m.paper, related.domain))
                    self.assertIn(link, other)

    def test_method_metadata_is_validated(self):
        with TemporaryDirectory() as td:
            root = Path(td)
            shutil.copytree(ROOT / "data", root / "data")
            path = root / "data/methods.tsv"
            header = path.read_text(encoding="utf-8").splitlines()[0]
            a, b = self.db.papers[:2]
            for rows, message in [
                (["Unlinked\thttps://example.org/missing\t—"], "Unlinked method"),
                ([f"Method\t{a.url}\tmissing-task"], "Unknown related task"),
                ([f"Method\t{a.url}\t{a.task}"], "Repeated task"),
                ([f"A B\t{a.url}\t—", f"A-B\t{b.url}\t—"], "Duplicate method anchor"),
            ]:
                with self.subTest(error=message):
                    path.write_text("\n".join([header, *rows]) + "\n", encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, message):
                        load(root)

    def test_genome_heading_keeps_old_links(self):
        page = self.outputs["topics/dna/README.md"]
        self.assertIn("## Genome foundation models", page)
        for key in ("glm", "genome-language-models"):
            self.assertEqual(page.count(build.anchor(key)), 1)

    def test_landscape(self):
        image = ElementTree.fromstring(self.outputs["asset/landscape.svg"])
        labels = list(image.itertext())
        for row in self.db.routes:
            self.assertIn(row.prediction, labels)
            self.assertIn(row.holdout, labels)

    def test_homepage_navigation(self):
        home = self.outputs["README.md"]
        visible, _, disclosure = home.partition("<details>")
        self.assertIn("](asset/bioinformatics.jpg)", visible)
        self.assertNotIn("asset/landscape.svg", visible)
        self.assertIn("## Browse by task", visible)
        self.assertIn('id="research-landscape"', visible)
        for task in self.db.tasks:
            self.assertIn(build.taskref(self.db, task.id, prefix=""), visible)
        for row in self.db.routes:
            self.assertIn(f"| {build.text(row.input)} | {build.text(row.prediction)} | "
                          f"{build.text(row.holdout)} |", disclosure.split("</details>")[0])

    def test_duplicate_url_is_rejected(self):
        with TemporaryDirectory() as td:
            dest = Path(td)
            shutil.copytree(ROOT / "data", dest / "data")
            papers = dest / "data/papers.tsv"
            row = papers.read_text(encoding="utf-8").splitlines()[1]
            with papers.open("a", encoding="utf-8") as f:
                f.write(row + "\n")
            with self.assertRaisesRegex(ValueError, "Duplicate paper URL"):
                load(dest)

    def test_missing_task_is_rejected(self):
        with TemporaryDirectory() as td:
            dest = Path(td)
            shutil.copytree(ROOT / "data", dest / "data")
            p = dest / "data/datasets.tsv"
            items = p.read_text(encoding="utf-8").splitlines()
            items[1] = "unknown-task\t" + items[1].split("\t", 1)[1]
            p.write_text("\n".join(items) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unknown task"):
                load(dest)

    def test_empty_links_broken_paths_and_fragment_handling(self):
        with TemporaryDirectory() as td:
            d = Path(td)
            sample = ("[missing file](nothing.md) [missing section](#other) [empty]()\n"
                      "[valid](two%20words.md#sample-heading)\n"
                      "```md\n[example](ignore.md)\n```\n")
            (d / "README.md").write_text(sample, encoding="utf-8")
            (d / "two words.md").write_text("# Sample heading\n", encoding="utf-8")
            _, _, _, errors = check_links.check_local(d)
            self.assertEqual(len(errors), 3)
            for kind in ["empty link", "missing file", "missing anchor"]:
                self.assertTrue(any(kind in e for e in errors))

    def test_rate_limit_defers_remaining_urls(self):
        with patch("check_links.probe", return_value="review HTTP 429") as probe:
            states = check_links.per_host(["https://example.org/a", "https://example.org/b"])
            self.assertEqual(probe.call_count, 1)
            self.assertIn("deferred", states[1][1])


if __name__ == "__main__":
    unittest.main()
