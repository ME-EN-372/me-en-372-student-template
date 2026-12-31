#!/usr/bin/env python3
"""Checks for the open course folder. Run from the repository root or from open-course/:

    python open-course/tools/check_open_course.py            # every check, exit 1 on an error
    python open-course/tools/check_open_course.py --changed  # only pages changed against origin/open-course

Errors (exit 1):
  - an en dash or em dash, a banned phrase, a link into a private system, or a
    withheld name in a revised page (ledger edition "revised") or in a file at
    the top of open-course/;
  - a page with no ledger row, a ledger row with no page, a row in the wrong
    ledger file (one file per area, see ledger_file), or a row that names a
    person as the checker without a date and a link to that person's review;
  - a revised week page whose front matter breaks the schema, or whose page
    links point at files that do not exist;
  - a relative link in a revised page that points at nothing.
Warnings (printed, never fail): the same text rules on pages still as taught,
which are kept as they were in Fall 2026.

A clean run means the pattern-checkable rules pass. It does not mean the page
is good: STYLE.md and a person's read decide that.
"""
from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
LEDGER = SITE / "ledger"
FIELDS = ["path", "edition", "last_change", "change_ref", "checked_by", "checked_on", "evidence"]
DATE = re.compile(r"^\d{4}-\d\d-\d\d$")
EVIDENCE = re.compile(r"^https://github\.com/ME-EN-372/me-en-372-student-template/(pull|issues)/\d+")

DASHES = re.compile("[–—]")
PRIVATE = re.compile(r"me-en-372-machine-design-private|byu\.instructure\.com|sharepoint\.com|"
                     r"1drv\.ms|onedrive\.live\.com|guestaccess\.aspx", re.I)
WITHHELD = re.compile(r"\bTodd\b|\bNelson\b|\bexam[- ]?3\b|\bfinal exam\b", re.I)
BANNED = [
    "hard to fake", "cannot be outsourced", "outsourced to a chatbot", "last year's team",
    "bookkeeping device", "minutes of recall", "is released today", "defensible answer",
    "turns a messy", "the step where people stall", "where does the answer break",
    "prove you understand why it does not break", "how you look at objects",
    "it's worth noting that", "it is important to note that", "it is important to remember that",
    "facts you'll use", "facts you will use", "honor expectation", "grade honestly",
    "self-grades are spot-checked", "how this exercise pays off", "is new mathematics",
]
BANNED_RE = [re.compile(r"\bhave\b[^.]{0,60}\bcalculators?\b", re.I),
             re.compile(r"\bpredict\s+(?:first|before)\b", re.I),
             re.compile(r"\bMoM\b"),
             re.compile(r"\b(released today|due today|tomorrow's lab|as of today)\b", re.I)]
def ledger_file(path: str) -> str:
    """The ledger file that holds a page's row, one file per area so that two
    pull requests revising different areas never edit the same file."""
    parts = path.split("/")
    if parts[0] == "gitbuilding":
        m = re.match(r"lab-(\d\d)-", parts[1]) if len(parts) > 1 else None
        return f"lab-{m.group(1)}.csv" if m else "tutorials.csv"
    if len(parts) > 3 and parts[1] == "weeks":
        if parts[3] == "lab" or parts[3].startswith("lab-"):
            return f"lab-{parts[2][5:]}.csv"  # a week's lab pages: lab N is in week N
        return parts[2] + ".csv"
    if len(parts) > 2:
        return parts[1] + ".csv"
    return "site.csv"


MD_LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def pages() -> list[Path]:
    out = [p for p in (SITE / "docs").rglob("*") if p.suffix in (".md", ".html")
           and not {"assets", "vendor", "javascripts"} & set(p.parts)]
    gb = SITE / "gitbuilding"
    if gb.exists():
        out += [p for p in gb.rglob("*.md") if "_shared" not in p.parts and p.name != "README.md"]
    return sorted(out)


def text_problems(text: str) -> list[str]:
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        if DASHES.search(line):
            found.append(f"line {n}: en or em dash")
        if PRIVATE.search(line):
            found.append(f"line {n}: link or address in a private system: {PRIVATE.search(line).group(0)}")
        if WITHHELD.search(line):
            found.append(f"line {n}: withheld name or material: {WITHHELD.search(line).group(0)}")
        low = line.lower()
        for phrase in BANNED:
            if phrase in low:
                found.append(f"line {n}: banned phrase: {phrase!r}")
        for rx in BANNED_RE:
            if rx.search(line):
                found.append(f"line {n}: banned pattern: {rx.search(line).group(0)!r}")
    return found


def front_matter(text: str) -> dict | None:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return None
    import yaml
    return yaml.safe_load(m.group(1)) or {}


def week_problems(path: Path, text: str) -> list[str]:
    meta = front_matter(text)
    if meta is None:
        return ["revised week page has no front matter (see PATTERN.md)"]
    found = []
    for key in ("week", "title", "meetings", "due"):
        if key not in meta:
            found.append(f"front matter is missing {key!r}")
    for kind in ("meetings", "due"):
        for i, e in enumerate(meta.get(kind) or []):
            if not isinstance(e, dict) or "day" not in e or "item" not in e:
                found.append(f"{kind}[{i}] needs day and item")
                continue
            if kind == "due" and not isinstance(e.get("required"), bool):
                found.append(f"due[{i}] needs required: true or false")
            if e.get("page") and not (path.parent / e["page"]).exists():
                found.append(f"{kind}[{i}] links {e['page']}, which does not exist")
    return found


def link_problems(path: Path, text: str) -> list[str]:
    found = []
    for target in MD_LINK.findall(text):
        if re.match(r"^[a-z]+:", target) or target.startswith(("#", "mailto:")):
            continue
        rel = target.split("#", 1)[0].replace("%20", " ")
        if not rel:
            continue
        dest = (path.parent / rel).resolve()
        if dest.exists():
            continue
        # A tutorial is linked at its built address (/<slug>/...html); accept it
        # when the GitBuilding source folder exists. The everyday-examples guide
        # is built by gitbuilding/build_site.py from the folder of that name.
        # tools/check_links.py checks the built site itself.
        parts = Path(rel).parts
        slug = next((p for p in parts if p not in ("..", ".")), "")
        if (SITE / "gitbuilding" / slug).is_dir() or (slug == "everyday-examples" and (SITE / slug).is_dir()):
            continue
        found.append(f"link to {target} points at nothing")
    return found


def changed_files() -> set[str]:
    try:
        out = subprocess.run(["git", "diff", "--name-only", "origin/open-course...HEAD"],
                             cwd=SITE, capture_output=True, text=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return set()
    return {p[len("open-course/"):] for p in out.splitlines() if p.startswith("open-course/")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--changed", action="store_true", help="only report pages changed against origin/open-course")
    args = ap.parse_args()
    errors, warnings = [], 0

    rows = {}
    parts = sorted(LEDGER.glob("*.csv"))
    if not parts:
        errors.append("ledger/ has no CSV files")
    for part in parts:
        with part.open(encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            if reader.fieldnames != FIELDS:
                errors.append(f"ledger/{part.name}: columns must be {','.join(FIELDS)}")
                continue
            for n, r in enumerate(reader, 2):
                where = f"ledger/{part.name} line {n} ({r.get('path')})"
                if r["path"] in rows:
                    errors.append(f"{where}: duplicate row")
                rows[r["path"]] = r
                if ledger_file(r["path"]) != part.name:
                    errors.append(f"{where}: this row belongs in ledger/{ledger_file(r['path'])}")
                if r["edition"] not in ("fall-2026", "revised"):
                    errors.append(f"{where}: edition must be fall-2026 or revised")
                if not DATE.match(r["last_change"] or ""):
                    errors.append(f"{where}: last_change must be YYYY-MM-DD")
                if r["edition"] == "revised" and not r["change_ref"]:
                    errors.append(f"{where}: a revised page needs change_ref (the pull request)")
                if r["checked_by"] != "AI only":
                    if not DATE.match(r["checked_on"] or "") or not EVIDENCE.match(r["evidence"] or ""):
                        errors.append(f"{where}: a person's check needs checked_on and evidence, a link to "
                                      "that person's review or comment in this repository")
                elif r["checked_on"] or r["evidence"]:
                    errors.append(f"{where}: checked_on and evidence stay empty while checked_by is AI only")

    all_pages = pages()
    paths = {p.relative_to(SITE).as_posix() for p in all_pages}
    for missing in sorted(paths - set(rows)):
        errors.append(f"{missing}: no row in ledger/{ledger_file(missing)}")
    for orphan in sorted(set(rows) - paths):
        errors.append(f"ledger/{ledger_file(orphan)}: {orphan} has a row but no file")

    only = changed_files() if args.changed else None
    top = [p for p in SITE.glob("*.md") if p.name != "STYLE.md"]  # the rulebook quotes what it bans
    for path in all_pages + top:
        rel = path.relative_to(SITE).as_posix()
        if only is not None and rel not in only:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        revised = rows.get(rel, {}).get("edition") == "revised" or path in top
        problems = text_problems(text)
        if revised:
            if re.fullmatch(r"docs/weeks/week-\d\d/index\.md", rel):
                problems += week_problems(path, text)
            if path.suffix == ".md":
                problems += link_problems(path, text)
            errors += [f"{rel}: {p}" for p in problems]
        else:
            warnings += len(problems)

    for e in errors:
        print("ERROR", e)
    print(f"{len(errors)} error(s); {warnings} warning(s) on pages still as taught (not failures)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
