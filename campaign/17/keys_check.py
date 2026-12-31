"""List each week's homework and lab pages and whether each links its key.

Campaign tool, not part of the course: run it on a merged tree before the
whole-course read (goal part 5: every homework and lab has its solution or key
linked).

    python campaign/17/keys_check.py [path/to/open-course]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

LINK = re.compile(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")


def links(page: Path) -> set[Path]:
    out = set()
    for target in LINK.findall(page.read_text(encoding="utf-8", errors="replace")):
        if "://" in target:
            continue
        out.add((page.parent / target).resolve())
    return out


def main(root: Path) -> int:
    weeks = sorted((root / "docs" / "weeks").glob("week-*"))
    gaps = 0
    for week in weeks:
        pages = sorted(week.rglob("*.md"))
        keys = [p for p in pages if re.search(r"(key|solutions?)\.md$", p.name)]
        tasks = [
            p for p in pages
            if re.fullmatch(r"(homework-\d+|lab-\d+)\.md", p.name)
            or (p.parent.name == "homework" and p.name == "index.md")
        ]
        for task in tasks:
            linked = [k for k in keys if k.resolve() in links(task)]
            # A key counts when the task page, or any week page, links it
            # (Lab 14 lives in week-14/ but runs in Week 15).
            week_links = set().union(*(links(w / "index.md") for w in weeks if (w / "index.md").exists()))
            stem = re.sub(r"\.md$", "", task.name)
            mine = [k for k in keys if k.name.startswith(stem + "-") or (task.name == "index.md" and k.parent == task.parent)]
            status = "ok" if linked else ("linked from a week page" if any(k.resolve() in week_links for k in mine) else "NO KEY LINK")
            if not mine:
                status = "NO KEY PAGE"
            if status != "ok":
                gaps += 1
            print(f"{task.relative_to(root)}: {status}" + (f" ({', '.join(k.name for k in mine)})" if mine else ""))
        if not tasks:
            print(f"{week.relative_to(root)}: no homework or lab page")
    print(f"{gaps} task page(s) without a key linked from the page itself")
    return 0


if __name__ == "__main__":
    here = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "open-course"
    sys.exit(main(here))
