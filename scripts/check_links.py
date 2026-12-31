"""Check inline Markdown links, local assets and fragments without network access by default."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from html import unescape
import re
import sys
from time import sleep
from urllib.error import HTTPError
from urllib.parse import unquote, urlsplit, urldefrag
from urllib.request import Request, urlopen

from catalog import ROOT, web_url, grouped


LINK = re.compile(r"""\]\(((?:[^()\n]|\([^()\n]*\))*)\)|(?:src|href)="([^"]*)""")


def destinations(s):
    # This project uses inline links and fenced code blocks.
    s = re.sub(r"(?ms)^\x60{3}.*?^\x60{3}[^\n]*", "", s)
    for match in LINK.finditer(s):
        yield unescape(match[1] if match[1] is not None else match[2])


@lru_cache(maxsize=None)
def anchors(path):
    s = path.read_text(encoding="utf-8")
    values = set(re.findall(r'<a (?:name|id)="([^"]+)"', s))
    for heading in re.findall(r"^#{1,6} (.+)", s, re.M):
        label = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", heading.lower())
        values.add(re.sub(r"[^\w -]", "", label).strip().replace(" ", "-"))
    return values


def check_local(root=ROOT):
    root = root.resolve()
    errors, urls = [], set()
    count = 0
    pages = [p for p in root.rglob("*.md") if ".git" not in p.parts]
    anchors.cache_clear()
    for path in pages:
        for u in destinations(path.read_text(encoding="utf-8")):
            at = f"{path.relative_to(root)} → {u}"
            if not u or not u.strip():
                errors.append(at + " (empty link)")
                continue
            parts = urlsplit(u)
            if parts.scheme == "mailto":
                continue
            if parts.scheme or parts.netloc:
                if web_url(u):
                    urls.add(urldefrag(u).url)
                else:
                    errors.append(at + " (unexpected URL)")
                continue
            count += 1
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            if target.is_dir():
                target = target / "README.md"
            if not target.is_relative_to(root) or not target.is_file():
                errors.append(at + " (missing file)")
            elif parts.fragment and target.suffix.lower() == ".md":
                if unquote(parts.fragment) not in anchors(target):
                    errors.append(at + " (missing anchor)")
    return len(pages), count, urls, errors


def probe(u):
    for method in ("HEAD", "GET"):
        try:
            req = Request(u, method=method, headers={"User-Agent": "awesome-ai-bioinformatics/link-review"})
            with urlopen(req, timeout=8):
                return "ok"
        except HTTPError as exc:
            exc.close()
            if method == "HEAD" and exc.code in {400, 403, 404, 405, 410, 501}:
                continue
            if exc.code in {404, 410}:
                return "missing"
            return f"review HTTP {exc.code}"
        except (OSError, ValueError) as err:
            return "review " + type(err).__name__
    return "review"


def per_host(urls):
    results = []
    for u in urls:
        status = probe(u)
        results.append((u, status))
        if status == "review HTTP 429":
            results.extend((other, "review deferred after rate limit") for other in urls[len(results):])
            break
        sleep(0.45)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--external", action="store_true", help="Also check public URLs in a trusted checkout")
    args = parser.parse_args()
    pages, count, urls, errors = check_local()
    print(f"{pages} Markdown files, {count} local links, {len(urls)} distinct external URLs")
    if errors:
        sys.exit("\n".join(sorted(errors)))
    print("Local paths and anchors passed")
    if args.external:
        domains = grouped(sorted(urls), lambda u: urlsplit(u).hostname)
        with ThreadPoolExecutor(max_workers=8) as pool:
            checks = [x for batch in pool.map(per_host, domains.values()) for x in batch]
        for u, status in checks:
            if status != "ok":
                print(f"{status}  {u}")
        missing = sum(status == "missing" for _, status in checks)
        review = sum(status.startswith("review") for _, status in checks)
        print(f"{missing} returned 404/410, {review} require review")
        if missing:
            sys.exit(1)


if __name__ == "__main__":
    main()
