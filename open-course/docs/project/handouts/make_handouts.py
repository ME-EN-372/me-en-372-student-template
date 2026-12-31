#!/usr/bin/env python3
"""Render the print-and-hand-out sheets to PDF.

Holden's Lab 1 review (docs/course-review/holden-lab1-review/) made the case:
the product-selection criteria sheet is a thing a team carries around a thrift
store and writes on. Read as a Canvas page it is a wall of tables, and it cannot
be written on at all.

So the markdown in canvas-live/pages/ stays the single source, and this renders
the same content to a one-page handout with real fill-in rules, print margins
and no navigation chrome.

Usage:
    python lab-sheets/handouts/make_handouts.py

On Windows the weasyprint package cannot load its GTK libraries. Download
weasyprint-windows-onefile.zip from https://github.com/Kozea/WeasyPrint/releases
and point WEASYPRINT_EXE at the weasyprint.exe inside (or put it on PATH); the
script then renders through that executable instead.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import markdown

try:
    from weasyprint import CSS, HTML
except (ImportError, OSError):  # OSError: the GTK libraries are missing (Windows)
    CSS = HTML = None

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
HERE = Path(__file__).resolve().parent

SHEETS = [
    ("canvas-live/pages/product-selection-criteria-sheet.md",
     "product-selection-criteria-sheet.pdf"),
]

# Print, not screen: 0.6 in margins, 10 pt body, tables that survive a photocopy,
# and fill-in rules that are actually wide enough to write a name on.
# Grayscale only. Students print this themselves and color prints cost extra
# (Week 1 walkthrough, E-03), so nothing on the sheet may need or use color.
STYLESHEET = """
@page { size: letter; margin: 0.6in 0.6in 0.5in 0.6in;
        @bottom-center { content: "ME EN 372 Machine Design, Fall 2026 . page "
                                  counter(page) " of " counter(pages);
                         font: 8pt/1.2 Helvetica, Arial, sans-serif; color: #666; } }
body { font: 10pt/1.35 Helvetica, Arial, sans-serif; color: #111; }
h1 { font-size: 16pt; margin: 0 0 2pt 0; border-bottom: 2.5pt solid #000;
     padding-bottom: 3pt; color: #000; }
h2 { font-size: 11.5pt; margin: 11pt 0 4pt 0; color: #000;
     border-bottom: 0.5pt solid #bbb; padding-bottom: 1.5pt; page-break-after: avoid; }
p, li { margin: 3pt 0; }
ul { margin: 3pt 0 3pt 14pt; padding: 0; }
table { border-collapse: collapse; width: 100%; margin: 5pt 0; page-break-inside: avoid; }
th { background: #eeeeee; text-align: left; font-size: 9pt; }
th, td { border: 0.5pt solid #999; padding: 3.5pt 5pt; vertical-align: top; font-size: 9pt; }
/* The team block is written on by hand, so its rows get real height. */
table:nth-of-type(1) td, table:nth-of-type(2) td { height: 24pt; }
blockquote { margin: 6pt 0; padding: 5pt 8pt; border-left: 2.5pt solid #555;
             background: #f2f2f2; font-size: 9pt; }
blockquote p { margin: 2pt 0; }
a { color: #111; text-decoration: none; }
.fill { border-bottom: 0.5pt solid #444; display: inline-block; min-width: 1.6in; }
strong { color: #000; }
"""


def to_html(markdown_path: Path) -> str:
    text = markdown_path.read_text(encoding="utf-8")
    if text.startswith("---"):
        text = text.split("---", 2)[2].lstrip("\n")
    # The Canvas page says "you get a printed copy"; on the printed copy itself
    # that sentence is about the thing in your hand, so it goes.
    text = re.sub(r"One sheet per team\..*?stapled to it\.\n",
                  "One sheet per team. The filled-in sheet plus your selection "
                  "memo is deliverable **P1, due Fri Sep 18 at 5:00 pm**, with "
                  "the purchase receipt stapled to it.\n", text, flags=re.S)
    # "\$" keeps GitHub and Canvas from reading a dollar sign as math; on paper
    # the backslash would print.
    text = text.replace("\\$", "$")
    body = markdown.markdown(text, extensions=["tables"])
    # Underscore runs become real rules, so there is something to write on.
    body = re.sub(r"_{4,}", '<span class="fill">&nbsp;</span>', body)
    return f"<html><head><meta charset='utf-8'></head><body>{body}</body></html>"


def main() -> int:
    for source, out_name in SHEETS:
        source_path = REPO_ROOT / source
        out_path = HERE / out_name
        if HTML is not None:
            HTML(string=to_html(source_path)).write_pdf(
                out_path, stylesheets=[CSS(string=STYLESHEET)])
        else:
            exe = os.environ.get("WEASYPRINT_EXE") or shutil.which("weasyprint")
            if not exe:
                raise SystemExit("weasyprint is not importable; see the docstring "
                                 "for the standalone executable")
            with tempfile.TemporaryDirectory() as tmp:
                html_file, css_file = Path(tmp, "sheet.html"), Path(tmp, "sheet.css")
                html_file.write_text(to_html(source_path), encoding="utf-8")
                css_file.write_text(STYLESHEET, encoding="utf-8")
                subprocess.run([exe, "-s", str(css_file), str(html_file),
                                str(out_path)], check=True)
        print(f"{out_path.relative_to(REPO_ROOT)}  "
              f"({out_path.stat().st_size / 1024:.0f} kB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
