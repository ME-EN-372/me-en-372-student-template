#!/usr/bin/env python3
"""Render the one-page product selection sheet a team can carry to the store.

The text is not written here. It is read from the two pages that own it, so the
printed sheet cannot disagree with them:

  - the definition of a machine element and the four criteria, from the
    "The product" section of the project brief (../index.md);
  - the criteria table, from section 1 of the P1 page (../p1-product-selection.md).

Usage (needs the weasyprint package):
    python make_handouts.py
"""
from __future__ import annotations

import re
from pathlib import Path

import markdown
from weasyprint import CSS, HTML

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
OUT = HERE / "product-selection-criteria-sheet.pdf"

STYLESHEET = """
@page { size: letter; margin: 0.6in; }
body { font: 10.5pt/1.4 Helvetica, Arial, sans-serif; color: #111; }
h1 { font-size: 16pt; margin: 0 0 6pt 0; border-bottom: 2pt solid #000; padding-bottom: 3pt; }
h2 { font-size: 12pt; margin: 12pt 0 4pt 0; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0; }
th, td { border: 0.75pt solid #555; padding: 5pt 6pt; vertical-align: top; text-align: left; }
th { background: #eee; }
td { height: 30pt; }
td:last-child { width: 35%; }
.names td { height: 20pt; }
p, li { margin: 3pt 0; }
"""


def section(path: Path, heading: str) -> str:
    """The markdown under one heading, up to the next heading of the same level."""
    text = path.read_text(encoding="utf-8")
    level = heading.split(" ", 1)[0]
    m = re.search(rf"^{re.escape(heading)}\n(.*?)(?=^{level} |\Z)", text, re.S | re.M)
    if not m:
        raise SystemExit(f"{path.name}: no section {heading!r}")
    return m.group(1).strip()


def main() -> None:
    product = section(PROJECT / "index.md", "## The product")
    # Keep the definition and the four criteria; drop the photograph and the
    # shopping notes after the list.
    product = product.split("\n![", 1)[0]
    product = re.sub(r"\[([^\]]+)\]\[[^\]]+\]", r"\1", product)  # reference links to text
    product = product.replace("\\$", "$")
    table = section(PROJECT / "p1-product-selection.md", "## 1. Criteria sheet")
    table = table.split("\n\n", 1)[0].replace("\\$", "$")
    # On paper, the evidence column is a hint and a blank column takes the notes.
    rows = table.splitlines()
    rows[0] = rows[0].replace("| Evidence |", "| What to record | Notes |")
    rows[1] = rows[1] + "---|"
    table = "\n".join(rows[:2] + [r + " |" for r in rows[2:]])

    body = (
        "# Product selection sheet\n\n"
        '<table class="names"><tr><th>Team</th><td></td><th>Lab section</th><td></td></tr>'
        "<tr><th>Members</th><td colspan=\"3\"></td></tr></table>\n\n"
        "## What the product must have\n\n" + product + "\n\n"
        "## Fill in at the store\n\n" + table + "\n"
    )
    html = markdown.markdown(body, extensions=["tables"])
    HTML(string=html).write_pdf(OUT, stylesheets=[CSS(string=STYLESHEET)])
    print(f"wrote {OUT.name}")


if __name__ == "__main__":
    main()
