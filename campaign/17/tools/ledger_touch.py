"""Set ledger rows of pages changed against origin/open-course to revised / today / the given PR.
usage: python ledger_touch.py <worktree> <pr-number>"""
import csv, subprocess, sys, io, datetime
from pathlib import Path
wt, pr = Path(sys.argv[1]), sys.argv[2]
oc = wt / "open-course"
changed = subprocess.run(["git", "-C", str(wt), "diff", "--name-only", "origin/open-course", "--", "open-course"],
                         capture_output=True, text=True).stdout.split()
changed = [c[len("open-course/"):] for c in changed if c.endswith((".md", ".html"))]
url = pr if pr.startswith("http") else f"https://github.com/ME-EN-372/me-en-372-student-template/pull/{pr}"
today = datetime.date.today().isoformat()
hits = set()
for f in sorted((oc / "ledger").glob("*.csv")):
    text = f.read_text(encoding="utf-8")
    rows = list(csv.DictReader(io.StringIO(text)))
    if not rows: continue
    fields = list(rows[0].keys()); touched = False
    for r in rows:
        if r["path"] in changed:
            hits.add(r["path"])
            new = dict(r, edition="revised", last_change=today, change_ref=url, checked_by="AI only", checked_on="", evidence="")
            if new != r: r.update(new); touched = True
    if touched:
        out = io.StringIO(); w = csv.DictWriter(out, fieldnames=fields, lineterminator="\n"); w.writeheader(); w.writerows(rows)
        f.write_text(out.getvalue(), encoding="utf-8")
for c in changed:
    print(("row  " if c in hits else "NO ROW ") + c)
