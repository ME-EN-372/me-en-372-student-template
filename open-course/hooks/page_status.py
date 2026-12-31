"""MkDocs hooks for the open course site.

Two jobs, each so that one fact has one home:

1. Page status. Every page gets a short note at the top saying which edition
   it is in and who has checked it, read from the review ledger (ledger/*.csv,
   one file per area). The ledger is the only place a review is recorded;
   pages never state it themselves.
2. The week plan. A revised week page carries its meetings and due items in
   YAML front matter. This hook renders them as a table at the top of that
   page, and collects every week's plan into the course schedule page (any
   page containing the marker <!-- week-plans -->). Dates and deadlines are
   therefore written once, in the week page's front matter.

Wired up in mkdocs.yml with `hooks: [hooks/page_status.py]`.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

import yaml

SITE = Path(__file__).resolve().parent.parent
LEDGER = SITE / "ledger"
RULES_PAGE = "instructors/review-status.md"
MARKER = "<!-- week-plans -->"
_rows: dict = {}


def on_config(config, **kwargs):
    _rows.clear()
    for part in sorted(LEDGER.glob("*.csv")):
        with part.open(encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                _rows[row["path"]] = row
    return config


def _rel(target: str, page) -> str:
    """A link from `page` to `target`, a path under docs/."""
    depth = len(Path(page.file.src_uri).parent.parts)
    return "../" * depth + target


def status_note(row: dict | None, page) -> str:
    rules = _rel(RULES_PAGE, page)
    if row is None:
        return ('!!! warning "Page status"\n'
                f"    This page has no row in the review ledger yet ([how pages are checked]({rules})).\n\n")
    if row["edition"] == "revised":
        edition = f"Revised after Fall 2026 (last change {row['last_change']})."
    else:
        edition = "As taught in Fall 2026, not yet revised."
    if row["checked_by"] == "AI only":
        check = "No person has checked this page yet."
    else:
        check = f"Checked by {row['checked_by']} on {row['checked_on']} ([record]({row['evidence']}))."
    return ('!!! info "Page status"\n'
            f"    {edition} {check} [How pages are checked]({rules}).\n\n")


def _front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def _item(entry: dict, prefix: str = "") -> str:
    label = entry.get("item", "")
    if entry.get("page"):
        label = f"[{label}]({prefix}{entry['page']})"
    if "required" in entry:
        label += " (required)" if entry["required"] else " (optional)"
    return label


def _clock(value) -> str:
    """"17:00" (front matter, 24-hour) as "5:00 pm"."""
    text = str(value)
    if text.isdigit():  # YAML reads an unquoted 17:00 as minutes past midnight
        hours, minutes = divmod(int(text), 60)
    else:
        hours, minutes = (int(x) for x in text.split(":")[:2])
    return f"{(hours - 1) % 12 + 1}:{minutes:02d} {'am' if hours < 12 else 'pm'}"


def week_plan(meta: dict, prefix: str = "") -> str:
    """The meetings and due items of one week, as a markdown table."""
    rows = ["| Day | Meeting | Due |", "|---|---|---|"]
    days: dict = {}
    for m in meta.get("meetings") or []:
        days.setdefault(m["day"], [[], []])[0].append(_item(m, prefix))
    for d in meta.get("due") or []:
        days.setdefault(d["day"], [[], []])[1].append(f"{_item(d, prefix)}, {_clock(d['time'])}" if d.get("time") else _item(d, prefix))
    for day, (meetings, due) in days.items():
        rows.append(f"| {day} | {'<br>'.join(meetings)} | {'<br>'.join(due)} |")
    note = f"\n\n*As taught: {meta['as_taught']}. Times are Mountain Time.*" if meta.get("as_taught") else ""
    return "\n".join(rows) + note + "\n"


def schedule(files) -> str:
    """Every week's plan, for the course schedule page."""
    out = []
    weeks = sorted((f for f in files.documentation_pages()
                    if re.fullmatch(r"weeks/week-\d\d/index\.md", f.src_uri)), key=lambda f: f.src_uri)
    for f in weeks:
        meta = _front_matter(Path(f.abs_src_path))
        n = int(f.src_uri.split("/")[1][5:])
        folder = f"../weeks/week-{n:02d}/"
        if meta.get("meetings") or meta.get("due"):
            out.append(f"## [Week {n}: {meta.get('title', '')}]({folder}index.md)\n\n" + week_plan(meta, folder))
        else:
            out.append(f"## Week {n}\n\nNot revised yet. The [Fall 2026 page]({folder}index.md) has the plan as taught.\n")
    return "\n".join(out)


def on_page_markdown(markdown, page, config, files, **kwargs):
    key = "docs/" + page.file.src_uri
    note = status_note(_rows.get(key), page)
    if MARKER in markdown:
        markdown = markdown.replace(MARKER, schedule(files))
    plan = ""
    if page.meta.get("meetings") or page.meta.get("due"):
        plan = "\n## This week\n\n" + week_plan(page.meta) + "\n"
    lines = markdown.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("# "):
            return "\n".join(lines[: i + 1] + ["", note.rstrip("\n"), plan] + lines[i + 1:])
    return note + plan + markdown
