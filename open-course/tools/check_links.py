"""Check every link inside the built course site.

    python tools/check_links.py ../_site [gitbuilding/_site]

The first directory is the site the Pages workflow uploads: the MkDocs pages
(`mkdocs build -d ../_site`), with each GitBuilding tutorial copied in at
/<slug>/. A second directory is the tutorials' own build, for a check before
that copy: as in the workflow's copy step, a tutorial folder counts only when
the first directory has no folder of that name. `gitbuilding/build_site.py`
runs this check at the end of every build, so a broken link stops the deploy.

A link fails when its file is not in the site, or when it leaves the site's
path on the server: the site lives at /me-en-372-student-template/ (from
`site_url` in mkdocs.yml), so a link written "/lab-07/" points outside it.
Links to other sites are not fetched. A missing #anchor is a warning, not a
failure, and the presentations' slide numbers (#14) are not anchors.

`tools/known-broken-links.txt` lists links already known to be broken, each
waiting on a fix that cannot be made yet; those are reported but do not fail
the check, and the check says when a line there no longer matches anything.

Exit status 1 when any other link fails.
"""
from __future__ import annotations

import fnmatch
import re
import sys
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

HERE = Path(__file__).resolve().parent
MKDOCS_YML = HERE.parent / "mkdocs.yml"
KNOWN = HERE / "known-broken-links.txt"
LINK_ATTRS = {("a", "href"), ("link", "href"), ("img", "src"), ("script", "src"),
              ("iframe", "src"), ("source", "src"), ("video", "src"), ("audio", "src"),
              ("embed", "src"), ("track", "src"), ("video", "poster"), ("object", "data")}
SKIP_SCHEMES = ("mailto:", "tel:", "data:", "javascript:", "about:", "blob:")


def site_url() -> str:
    """The published address, read from mkdocs.yml without its YAML tags."""
    m = re.search(r"^site_url:\s*['\"]?([^'\"\s]+)", MKDOCS_YML.read_text(encoding="utf-8"), re.M)
    url = m.group(1) if m else "https://example.org/"
    return url if url.endswith("/") else url + "/"


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[int, str]] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if value is None:
                continue
            if name in ("id", "name"):
                self.ids.add(value)
            if (tag, name) in LINK_ATTRS:
                self.links.append((self.getpos()[0], value.strip()))

    handle_startendtag = handle_starttag


def known_broken() -> list[tuple[str, str]]:
    """(page pattern, link pattern) pairs from known-broken-links.txt."""
    pairs = []
    if KNOWN.exists():
        for line in KNOWN.read_text(encoding="utf-8").splitlines():
            words = line.split()
            if len(words) >= 2 and not words[0].startswith("#"):
                pairs.append((words[0], words[1]))  # the rest of the line is the reason
    return pairs


def site_files(roots: list[Path]) -> dict[str, Path]:
    """Relative path -> file, combining the roots as the workflow's copy step does."""
    files: dict[str, Path] = {}
    for f in roots[0].rglob("*"):
        if f.is_file():
            files[f.relative_to(roots[0]).as_posix()] = f
    top = {p.split("/", 1)[0] for p in files}
    for root in roots[1:]:
        for d in sorted(p for p in root.iterdir() if p.is_dir() and p.name not in top):
            for f in d.rglob("*"):
                if f.is_file():
                    files[f.relative_to(root).as_posix()] = f
    return files


def check(roots: list[Path]) -> int:
    base = site_url()
    prefix = urlsplit(base).path
    files = site_files(roots)
    dirs = {p.rsplit("/", 1)[0] for p in files if "/" in p}
    pages = {p: f for p, f in files.items() if p.endswith(".html")}
    parsed: dict[str, Page] = {}

    def parse(rel: str) -> Page:
        if rel not in parsed:
            pg = Page()
            pg.feed(pages[rel].read_text(encoding="utf-8", errors="replace"))
            parsed[rel] = pg
        return parsed[rel]

    broken: dict[str, list[str]] = defaultdict(list)
    known: dict[str, list[str]] = defaultdict(list)
    anchors: dict[str, list[str]] = defaultdict(list)
    allow = known_broken()
    used: set[tuple[str, str]] = set()
    checked = 0

    def fail(what: str, rel: str, link: str, where: str) -> None:
        for pair in allow:
            if fnmatch.fnmatchcase(rel, pair[0]) and fnmatch.fnmatchcase(link, pair[1]):
                used.add(pair)
                known[what].append(where)
                return
        broken[what].append(where)

    for rel in sorted(pages):
        for line, link in parse(rel).links:
            if not link or link.startswith("#") or link.lower().startswith(SKIP_SCHEMES):
                continue
            if link.startswith("//") or (re.match(r"^[a-z][a-z0-9+.-]*:", link, re.I)
                                         and not link.startswith(base)):
                continue  # another site
            checked += 1
            target = urlsplit(urljoin(base + rel, link))
            path = unquote(target.path)
            where = f"{rel}:{line}"
            if not path.startswith(prefix):
                fail(f"{link} (leaves the site: it resolves to {path})", rel, link, where)
                continue
            want = path[len(prefix):]
            if want == "" or want.endswith("/"):
                want += "index.html"
            if want.rsplit("/", 1)[-1] == "missing" and want + ".html" in files:
                # GitBuilding's placeholder for a link to a page the tutorial lacks.
                fail(f"{link} (GitBuilding found no page for this link)", rel, link, where)
                continue
            if want not in files:
                if want in dirs and want + "/index.html" in files:
                    want += "/index.html"
                elif want + ".html" in files:  # GitHub Pages serves /x as x.html
                    want += ".html"
                else:
                    fail(f"{link} (no file {want})", rel, link, where)
                    continue
            frag = unquote(target.fragment)
            if frag and want in pages and not frag.isdigit() and frag not in parse(want).ids:
                anchors[f"{link} (no #{frag} in {want})"].append(where)

    for what, places in sorted(anchors.items()):
        print(f"warning: missing anchor: {what}, from {', '.join(places[:3])}"
              + (f" and {len(places) - 3} more" if len(places) > 3 else ""))
    for what, places in sorted(known.items()):
        print(f"known: {what}, from {', '.join(places[:3])}"
              + (f" and {len(places) - 3} more" if len(places) > 3 else ""))
    for page, link in allow:
        if (page, link) not in used:
            print(f"warning: {KNOWN.name} line '{page} {link}' matches nothing now; delete it")
    for what, places in sorted(broken.items()):
        print(f"BROKEN: {what}, from {', '.join(places[:5])}"
              + (f" and {len(places) - 5} more" if len(places) > 5 else ""))
    print(f"check_links: {checked} links on {len(pages)} pages, {len(broken)} broken, "
          f"{len(known)} known broken (listed in {KNOWN.name}), {len(anchors)} missing anchors (warnings)")
    return 1 if broken else 0


def main(argv: list[str]) -> int:
    roots = [Path(a).resolve() for a in argv]
    if not roots or not all(r.is_dir() for r in roots):
        print(__doc__)
        return 2
    return check(roots)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
