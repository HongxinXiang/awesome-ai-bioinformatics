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
from catalog import ROOT, load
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

    def test_every_model_and_dataset_is_rendered(self):
        for m in self.db.models:
            self.assertIn(build.link(m.access, m.weights), self.outputs["models/README.md"])
        for d in self.db.datasets:
            self.assertIn(build.link(d.name, d.url), self.outputs["benchmarks/README.md"])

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
