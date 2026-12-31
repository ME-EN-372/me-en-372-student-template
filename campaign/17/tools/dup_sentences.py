"""List sentences of 18+ words that appear on more than one page under docs/ (markdown only)."""
import re, sys
from pathlib import Path
from collections import defaultdict
root = Path(sys.argv[1])
seen = defaultdict(set)
for p in root.rglob("*.md"):
    if "_site" in p.parts: continue
    t = p.read_text(errors="ignore")
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"^---\n.*?\n---\n", " ", t, flags=re.S)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"\[([^\]]*)\]\[[^\]]*\]", r"\1", t)
    t = re.sub(r"\s+", " ", t)
    for s in re.split(r"(?<=[.!?])\s+", t):
        w = s.split()
        if len(w) >= 18 and not s.startswith("|"):
            seen[" ".join(w).lower()].add(str(p.relative_to(root)))
dups = sorted(((len(v), k, sorted(v)) for k, v in seen.items() if len(v) > 1), reverse=True)
for n, k, v in dups:
    print(f"{n} pages: {k[:160]}")
    print("    " + ", ".join(v[:8]) + (" ..." if len(v) > 8 else ""))
print(len(dups), "repeated sentences")
