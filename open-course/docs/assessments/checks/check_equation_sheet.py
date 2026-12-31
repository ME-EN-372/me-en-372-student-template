"""Find every equation of the equation sheet in the lecture pages.

The equation sheet (docs/assessments/equation-sheet.md) is written from the
lectures. For each equation in its "Equation" column, this script looks
through the lecture pages and presentations under docs/weeks/ (the l*.md
pages, the lectures/ folders and every slides/*.html) and reports one of:

  same      a lecture page states it with the same symbols (after spacing,
            \\dfrac against \\frac, braces and \\left/\\right are evened out,
            a root written as \\sqrt{X} or (X)^{1/2} counts as one form,
            and either side may sit in a longer chain a = b = c);
  symbols   a lecture page states the same relation with other symbols
            (for example P L^3/(3EI) for F l^3/(3EI)); the page and its
            symbols are listed so the run that owns the page can align it;
  elsewhere no lecture page states it, but a homework, key or lab page in
            docs/weeks/ does (listed so the lecture can add it);
  missing   no page states it in any form.

Exits non-zero when an equation is missing. With --strict, it also exits
non-zero for "symbols" and "elsewhere".

Run from anywhere:  python check_equation_sheet.py [--strict]
"""
import argparse
import html
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[2]
SHEET = DOCS / "assessments" / "equation-sheet.md"

MATH_MD = re.compile(r"\$\$(.+?)\$\$|\$(.+?)\$|\\\((.+?)\\\)|\\\[(.+?)\\\]", re.S)
MATH_HTML = re.compile(r"\\\((.+?)\\\)|\\\[(.+?)\\\]|\$\$(.+?)\$\$", re.S)
CONST = {r"\frac", r"\sqrt", r"\sin", r"\cos", r"\tan", r"\ln", r"\log", r"\pi", r"\pm",
         r"\sum", r"\int", r"\max", r"\min", r"\le", r"\ge", r"\sec", r"\exp", r"\infty"}


def lecture_files():
    weeks = DOCS / "weeks"
    files = set(weeks.glob("week-*/l[0-9]*.md"))
    files |= set(weeks.glob("week-*/lectures/**/*.md"))
    files |= set(weeks.glob("week-*/**/slides/*.html"))
    return sorted(files)


def other_week_files():
    weeks = DOCS / "weeks"
    return sorted(set(weeks.glob("week-*/**/*.md")) - set(lecture_files()))


def frac_to_slash(t):
    """Rewrite each fraction command as (a)/(b), innermost first."""
    while True:
        i = t.rfind(r"\frac{")
        if i < 0:
            return t
        groups, j = [], i + 5
        for _ in range(2):
            if j >= len(t) or t[j] != "{":
                return t.replace(r"\frac", "", 1)
            depth, k = 0, j
            while k < len(t):
                depth += {"{": 1, "}": -1}.get(t[k], 0)
                if depth == 0:
                    break
                k += 1
            groups.append(t[j + 1:k])
            j = k + 1
        t = t[:i] + "(" + groups[0] + ")/(" + groups[1] + ")" + t[j:]


def half_power_to_sqrt(t):
    """Rewrite (X)^{1/2}, [X]^{1/2} and {X}^{1/2} as \\sqrt{X}, so that a root
    written either way is the same equation."""
    pairs = {")": "(", "]": "[", "}": "{"}
    power = re.compile(r"([)\]}])\^\{(?:1/2|0\.5|\\frac\{1\}\{2\}|\\frac12)\}")
    while True:
        m = power.search(t)
        if not m:
            return t
        close, depth, k = m.group(1), 0, m.start(1)
        while k >= 0:
            if t[k] == close:
                depth += 1
            elif t[k] == pairs[close]:
                depth -= 1
                if depth == 0:
                    break
            k -= 1
        if k < 0:
            return t
        t = t[:k] + r"\sqrt{" + t[k + 1:m.start(1)] + "}" + t[m.end():]


def normalize(tex):
    t = html.unescape(tex)
    t = re.sub(r"\\(?:text|mathrm|textrm)\{[^{}]*(?:Eq|Shigley|eq\.)[^{}]*\}", "", t)
    t = re.sub(r"\\(?:text|mathrm|textrm|operatorname|mathbf|boldsymbol|mathit)\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"\\(?:displaystyle|textstyle|left|right|bigl|bigr|Bigl|Bigr|big|Big)", "", t)
    t = re.sub(r"\\(?:qquad|quad|,|;|!|:| )", "", t)
    t = t.replace(r"\dfrac", r"\frac").replace(r"\tfrac", r"\frac")
    t = t.replace(r"\cdot", "").replace(r"\times", "").replace("~", "")
    t = re.sub(r"\\[lr]vert|\\[lr]Vert|\|", "", t)
    t = re.sub(r"\s+", "", t)
    t = half_power_to_sqrt(t)
    for _ in range(3):
        t = re.sub(r"([_^])\{(\\?[A-Za-z0-9]+|\\[A-Za-z]+)\}", r"\1\2", t)
    t = frac_to_slash(t)
    t = re.sub(r"[{}()]", "", t)
    return t.strip(".,;")


def sides(tex):
    n = normalize(tex)
    if r"\le" in n and "=" not in n:
        parts = n.split(r"\le")
    else:
        parts = n.split("=")
    return [p for p in parts if p]


TOKEN = re.compile(r"\\[A-Za-z]+(?:_(?:\\[A-Za-z]+|[A-Za-z0-9]+))?(?:'+)?|[A-Za-z](?:_(?:\\[A-Za-z]+|[A-Za-z0-9]+))?(?:'+)?")


def shape(side, table):
    def sub(m):
        tok = m.group(0)
        base = tok.split("_")[0]
        if base in CONST or tok in CONST:
            return tok
        table.setdefault(tok, f"v{len(table)}")
        return table[tok]
    return TOKEN.sub(sub, side)


def math_in(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    rx = MATH_HTML if path.suffix == ".html" else MATH_MD
    for m in rx.finditer(text):
        body = next(g for g in m.groups() if g is not None)
        if "=" not in body and r"\le" not in body:
            continue
        line = text.count("\n", 0, m.start()) + 1
        for piece in re.split(r"\\qquad|\\quad|,\;|,\s*\\text\{and\}", body):
            if "=" in piece or r"\le" in piece:
                yield line, piece


def sheet_equations():
    out = []
    for n, line in enumerate(SHEET.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("|") or line.startswith("|---") or "| Name |" in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        for m in re.finditer(r"\$(.+?)\$", cells[1]):
            if "=" in m.group(1) or r"\le" in m.group(1):
                out.append((n, cells[0], m.group(1)))
    return out


def terms(side):
    """Split a side at its top-level plus and minus signs."""
    out, depth, cur = [], 0, ""
    for ch in side:
        depth += {"(": 1, ")": -1}.get(ch, 0)
        if ch in "+-" and depth == 0 and cur:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return [x for x in out if x]


def distinctive(sh):
    """Characters a shape keeps beyond placeholders, slashes and the minus sign."""
    return len(re.sub(r"v\d+|[/{}()\-]", "", sh))


def collect(files):
    out = []
    for f in files:
        for line, tex in math_in(f):
            s = sides(tex)
            if len(s) >= 2:
                out.append((f.relative_to(DOCS).as_posix(), line, tex.strip(), s))
    return out


def same(target, pool):
    return next(((f, l) for f, l, _, s in pool if set(target) <= set(s)), None)


def similar(target, pool):
    """Same relation with other symbols: the right side, or a term of a side,
    has the same shape once every symbol is replaced by a placeholder."""
    rhs = target[-1]
    want = shape(rhs, {})
    if distinctive(want) < 2:
        return None
    for f, l, src, s in pool:
        for side in s:
            if shape(side, {}) == want or any(shape(x, {}) == want for x in terms(side)):
                return f, l, src
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    lecture, other = collect(lecture_files()), collect(other_week_files())
    counts = {"same": 0, "symbols": 0, "elsewhere": 0, "missing": 0}
    for n, name, tex in sheet_equations():
        target = sides(tex)
        hit = same(target, lecture)
        if hit:
            status, note = "same", f"{hit[0]}:{hit[1]}"
        elif similar(target, lecture):
            f, l, src = similar(target, lecture)
            status, note = "symbols", f"{f}:{l}  writes: {src[:70]}"
        else:
            hit = same(target, other) or similar(target, other)
            status = "elsewhere" if hit else "missing"
            note = f"{hit[0]}:{hit[1]}" if hit else ""
        counts[status] += 1
        print(f"{status:<9} sheet:{n:<4} {tex[:58]:<58} {note}")
    total = sum(counts.values())
    print(f"\n{total} equations: " + ", ".join(f"{v} {k}" for k, v in counts.items()))
    fail = counts["missing"] or (args.strict and (counts["symbols"] or counts["elsewhere"]))
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
