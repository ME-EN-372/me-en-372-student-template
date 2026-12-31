#!/usr/bin/env python3
"""Combine the GitBuilding `_build/` markdown into a single, self-contained
HTML file. SVG figures and the Parts pages are inlined so the output works
offline and on a phone without any web server.

Run from this directory:

    python3 build-single-html.py

Output: `_dist/ruler-buckling-single.html`
"""
from __future__ import annotations

import re
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
BUILD = HERE / "_build"
DIST = HERE / "_dist"

STEP_ORDER = [
    "index.md",
    "01-pre-lab.md",
    "02-setup.md",
    "03-test-pinned-pinned.md",
    "04-test-fixed-fixed.md",
    "05-test-fixed-pinned.md",
    "06-test-fixed-free.md",
    "07-analysis.md",
    "index_BOM.md",
]


PART_REF_RE = re.compile(r"^\s*\[([^\]]+)\]:\s*Parts(?:\.yaml#[^\s]+|/[^\s]+)")
ATTR_LIST_RE = re.compile(r"\{:[^}]*\}")
PART_USE_RE = re.compile(r"\{(?:Qty|Cat|Class)[^}]*\}")


def _collect_part_names(md: str) -> set[str]:
    names = set()
    for line in md.splitlines():
        m = PART_REF_RE.match(line)
        if m:
            names.add(m.group(1))
    return names


def strip_link_refs(md: str) -> str:
    """Drop reference-style link definitions to Parts (both `Parts/Foo.md`
    output from `gitbuilding build` and `Parts.yaml#Foo` source-style), and
    convert any remaining BOM/parts annotations into readable plain text.

    We also resolve `[name]{Qty: N, ...}` and bare `[name]` references to known
    parts down to the plain part name, so the merged single-file HTML doesn't
    show literal markdown link syntax to readers."""
    part_names = _collect_part_names(md)

    out_lines = []
    for line in md.splitlines():
        if PART_REF_RE.match(line):
            continue
        # Strip Python-Markdown attribute lists like `{: Class="bom"}`.
        line = ATTR_LIST_RE.sub("", line)
        # Strip GitBuilding part-use annotations like `{Qty: 1, Cat: tool}`.
        line = PART_USE_RE.sub("", line)
        out_lines.append(line)
    text = "\n".join(out_lines)

    # Replace `[name]` with bare `name` for every known part. Sort longest-first
    # so e.g. "V-groove block" matches before any shorter substring.
    for name in sorted(part_names, key=len, reverse=True):
        text = text.replace(f"[{name}]", name)
    return text


def rewrite_links(md: str) -> str:
    """Turn cross-page links into in-document anchors."""
    # Links like "(03-test-pinned-pinned.md)" -> "(#step-03-test-pinned-pinned)"
    def repl(m):
        target = m.group(1)
        anchor = "step-" + target.replace(".md", "")
        return f"](#{anchor})"

    return re.sub(r"\]\(([0-9A-Za-z_\-]+\.md)\)", repl, md)


def inline_svgs(html: str) -> str:
    """Replace <img src="images/foo.svg"> with the literal SVG contents."""
    def repl(match):
        src = match.group(1)
        path = BUILD / src
        if not path.exists():
            return match.group(0)
        svg = path.read_text(encoding="utf-8")
        # Strip XML/doctype prologue for clean inline embedding.
        svg = re.sub(r"<\?xml[^>]*\?>", "", svg)
        svg = re.sub(r"<!DOCTYPE[^>]*>", "", svg)
        return f'<div class="figure">{svg}</div>'

    return re.sub(r'<img[^>]+src="(images/[^"]+\.svg)"[^>]*/?>', repl, html)


def main() -> None:
    DIST.mkdir(exist_ok=True)
    pieces = []
    for i, name in enumerate(STEP_ORDER):
        text = (BUILD / name).read_text(encoding="utf-8")
        text = strip_link_refs(text)
        text = rewrite_links(text)
        anchor = "step-" + name.replace(".md", "")
        # Inject anchor div right before content so internal nav-links land here.
        pieces.append(f'<div id="{anchor}"></div>\n\n{text}')
        if i < len(STEP_ORDER) - 1:
            pieces.append('\n\n<hr class="step-sep"/>\n\n')

    md_doc = "\n\n".join(pieces)
    body = markdown.markdown(
        md_doc,
        extensions=["tables", "fenced_code", "sane_lists", "toc"],
    )
    body = inline_svgs(body)

    # BYU brand styling per https://brand.byu.edu/web-theme:
    # Navy #002E5D, Royal #0047BA, IBM Plex Sans (web typeface).
    css = """
    :root { color-scheme: light dark; }
    html { -webkit-text-size-adjust: 100%; }
    body {
        font-family: "IBM Plex Sans", -apple-system, BlinkMacSystemFont,
                     "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        line-height: 1.55;
        margin: 0 auto;
        padding: 0 1rem 4rem;
        max-width: 760px;
        color: #141414;
        background: #ffffff;
    }
    a { color: #0047BA; }
    @media (prefers-color-scheme: dark) {
        body { color: #f2f2f7; background: #1c1c1e; }
        a { color: #7ab8ff; }
        h1, h2, h3 { color: #bdd6ee; }
        table, td { border-color: #444 !important; }
        blockquote { background: #2c2c2e; border-left-color: #5e8fbf; }
    }
    header.byu-header {
        background: #002E5D;
        color: #ffffff;
        margin: 0 -1rem 1.4rem;
        padding: 1rem 1.2rem 1.1rem;
    }
    header.byu-header .byu-logo svg { width: 150px; height: auto; display: block; }
    header.byu-header h1 { color: #ffffff; margin: 0.7rem 0 0.2rem; }
    header.byu-header p { color: rgba(255,255,255,0.85); margin: 0; }
    h1 { font-size: 1.55rem; line-height: 1.25; margin-top: 1.8rem; color: #002E5D; }
    h2 { font-size: 1.2rem;  line-height: 1.25; margin-top: 1.5rem; color: #002E5D; }
    h3 { font-size: 1.05rem; margin-top: 1.2rem; color: #002E5D; }
    table { border-collapse: collapse; width: 100%; margin: 0.8rem 0; }
    th, td { border: 1px solid #ccc; padding: 0.35rem 0.5rem; vertical-align: top; }
    th { background: #002E5D; border-color: #002E5D; color: #ffffff; text-align: left; }
    blockquote {
        margin: 1rem 0;
        padding: 0.5rem 0.9rem;
        border-left: 4px solid #002E5D;
        background: #e8f0f8;
        border-radius: 4px;
    }
    code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
           background: rgba(120,120,120,0.15); padding: 1px 4px; border-radius: 3px; }
    pre code { display: block; padding: 0.6rem; overflow-x: auto; }
    .figure { margin: 1.2rem 0; text-align: center; }
    .figure svg { max-width: 100%; height: auto; }
    hr.step-sep { border: 0; border-top: 2px dashed #c0c0c0; margin: 2.2rem 0; }
    nav.toc { background: rgba(0,46,93,0.06); padding: 0.6rem 1rem;
              border-radius: 6px; margin-bottom: 1rem; font-size: 0.95rem; }
    nav.toc ol { margin: 0.3rem 0 0 1.2rem; padding: 0; }
    .smallicon { display: none; }
    """

    toc = """
    <nav class="toc">
      <strong>Contents</strong>
      <ol>
        <li><a href="#step-index">Overview</a></li>
        <li><a href="#step-01-pre-lab">Pre-lab</a></li>
        <li><a href="#step-02-setup">Setup &amp; safety</a></li>
        <li><a href="#step-03-test-pinned-pinned">Test 1 — Pinned–Pinned</a></li>
        <li><a href="#step-04-test-fixed-fixed">Test 2 — Fixed–Fixed</a></li>
        <li><a href="#step-05-test-fixed-pinned">Test 3 — Fixed–Pinned</a></li>
        <li><a href="#step-06-test-fixed-free">Test 4 — Fixed–Free</a></li>
        <li><a href="#step-07-analysis">Analysis &amp; wrap-up</a></li>
        <li><a href="#step-index_BOM">Bill of Materials</a></li>
      </ol>
    </nav>
    """

    # Inline the official BYU monogram so the single file stays self-contained.
    logo_svg = (HERE / "assets" / "byu-monogram-white.svg").read_text(encoding="utf-8")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Ruler Column Buckling — ME EN 372</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&amp;display=swap" rel="stylesheet"/>
<style>{css}</style>
</head>
<body>
<header class="byu-header">
  <div class="byu-logo">{logo_svg}</div>
  <h1>Ruler Column Buckling — Four Euler End Conditions</h1>
  <p><em>ME EN 372 · Machine Design · Activity BK-01 · Aligned LO6</em></p>
</header>
{toc}
{body}
</body>
</html>
"""

    out = DIST / "ruler-buckling-single.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out} ({len(html):,} bytes)")

    # Also write index.html so the _dist/ folder can be dropped onto Netlify
    # Drop (or any static host) and served without specifying a filename.
    index = DIST / "index.html"
    index.write_text(html, encoding="utf-8")
    print(f"Wrote {index} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
