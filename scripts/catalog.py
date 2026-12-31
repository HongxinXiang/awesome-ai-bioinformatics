"""Read and validate the catalog. Standard library, Python 3.10+."""
from collections import defaultdict
import csv
from pathlib import Path
import re
from types import SimpleNamespace
from unicodedata import normalize
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DASH = "—"
SCHEMA = {
    "topics": "id title question first compare caution",
    "routes": "domain input prediction holdout",
    "tasks": "id domain task input_output methods evaluation",
    "papers": "task year venue title url code",
    "methods": "name paper related_task",
    "datasets": "task name type url notes",
    "models": "name architecture parameters training paper access weights",
    "resources": "group name url use",
    "venues": "name group",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def method_id(name):
    """Stable anchor independent of a paper's title or year."""
    key = slug(normalize("NFKC", name))
    require(key, f"Empty method anchor: {name}")
    return "method-" + key


def web_url(url):
    u = urlsplit(url)
    return (u.scheme in {"http", "https"} and u.hostname and "." in u.hostname
            and not u.username and not re.search(r"[\s<>\\]", url))


def table(name, root=ROOT):
    fields = SCHEMA[name].split()
    rows = []
    with (root / "data" / (name + ".tsv")).open(encoding="utf-8", newline="") as f:
        data = csv.DictReader(f, delimiter="\t", strict=True)
        require(data.fieldnames == fields, f"{name}: expected {fields}")
        for n, r in enumerate(data, 2):
            loc = f"{name}.tsv:{n}"
            require(None not in r, f"{loc}: extra field")
            for key, value in r.items():
                require(value and value == value.strip() and "\n" not in value,
                        f"{loc}: invalid or missing {key}")
                if key in {"code", "url", "weights", "paper"}:
                    if key != "code" or value != DASH:
                        require(web_url(value), f"{loc}: invalid {key} {value}")
            rows.append(SimpleNamespace(**r))
    require(rows, f"{name}: empty file")
    return rows


def keyed(rows, field, label):
    result = {}
    for row in rows:
        value = getattr(row, field)
        require(value not in result, f"Duplicate {label}: {value}")
        result[value] = row
    return result


def grouped(rows, key):
    result = defaultdict(list)
    for r in rows:
        result[key(r)].append(r)
    return result


def load(root=ROOT):
    db = SimpleNamespace(**{k: table(k, root) for k in SCHEMA})
    db.dom = keyed(db.topics, "id", "domain")
    db.task = keyed(db.tasks, "id", "task")
    db.ref = keyed(db.papers, "url", "paper URL")
    db.method_by_paper = keyed(db.methods, "paper", "method paper")
    db.route = keyed(db.routes, "domain", "landscape row")
    db.venue = keyed(db.venues, "name", "venue")
    require(set(db.route) == set(db.dom), "Routes and topics must agree")
    for k in [*db.dom, *db.task]:
        require(re.fullmatch(r"[a-z][a-z0-9-]*", k), f"Invalid anchor: {k}")
    for k in ("models", "resources", "datasets"):
        keyed(getattr(db, k), "name", k)
    for r in db.tasks:
        require(r.domain in db.dom, f"Unknown domain: {r.domain}")
    for r in db.venues:
        require(r.group in {"Conference", "Preprint"}, f"Unknown venue type: {r.group}")
    for r in db.papers + db.datasets:
        require(r.task in db.task, f"Unknown task: {r.task}")
    anchors = set()
    for m in db.methods:
        require(m.paper in db.ref, f"Unlinked method: {m.name}")
        key = method_id(m.name)
        require(key not in anchors, f"Duplicate method anchor: {key}")
        anchors.add(key)
        if m.related_task != DASH:
            require(m.related_task in db.task, f"Unknown related task: {m.related_task}")
            require(m.related_task != db.ref[m.paper].task, f"Repeated task for {m.name}")
    db.related = grouped((m for m in db.methods if m.related_task != DASH),
                         lambda m: m.related_task)
    for r in db.datasets:
        require(r.type in {"Dataset", "Portal", "Benchmark"}, f"Unknown data type: {r.type}")
    for m in db.models:
        require(m.paper in db.ref, f"Unlinked model: {m.name}")
        require(m.access in {"Card", "Terms", "Guide", "Collection", "Embeddings", "Archive"},
                f"Unknown access label: {m.access}")
    titles = set()
    for p in db.papers:
        require(re.fullmatch(r"(19|20)\d\d", p.year), f"Bad year: {p.year}")
        token = re.sub(r"[\W_]+", "", p.title.casefold())
        require(token and token not in titles, f"Repeated title: {p.title}")
        titles.add(token)
    db.tasks_by_domain = grouped(db.tasks, lambda x: x.domain)
    db.datasets_by_task = grouped(db.datasets, lambda x: x.task)
    db.papers_by_task = grouped(db.papers, lambda x: x.task)
    db.models_by_paper = grouped(db.models, lambda x: x.paper)
    for t in db.dom:
        require(db.tasks_by_domain[t], f"No tasks for {t}")
    for t in db.task:
        require(db.papers_by_task[t] and db.datasets_by_task[t], f"Incomplete task: {t}")
    return db
