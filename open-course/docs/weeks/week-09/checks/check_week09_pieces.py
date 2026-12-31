"""Checks for the Week 9 interactive piece, slides/week09-pieces.js.

check_week09.py calls run(check, second) with its own helpers, so these rows
appear in its report. First the piece's fixed numbers against the slide text
that states them. Then every problem number, 0 to 9999: the duty block is
sensible, the damage sum is found a second way (the S-N line through its two
endpoints, with the unrounded constants), there is one right answer, every
value a hint names is clear of it and reaches its own hint through a copy of
deck.js's Deck.classify, and the JavaScript run under Node gives the same
numbers as week09_pieces_ref.py.
"""
import json
import math
import shutil
import subprocess
from pathlib import Path

import week09_pieces_ref as ref

WEEK = Path(__file__).resolve().parents[1]
DECK = "slides/l25-miners-rule-pre-class.html"
PIECES = "slides/week09-pieces.js"
TOL = 0.01          # Deck.classify's default tolerance, which the piece uses
HUGE = 1000         # the piece answers any damage sum this large with its exponent hint


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def near(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-12)


def classify(answer, right, mistakes, tol=TOL, close=0.05):
    """Deck.classify from docs/assets/deck/deck.js, returning the hint's kind."""
    if not math.isfinite(answer):
        return "nan"
    if near(answer, right, tol):
        return "right"
    for kind, value in mistakes.items():
        if near(answer, value, tol):
            return kind
    if near(answer, -right, tol):
        return "sign"
    if near(answer, right * 1000, tol) or near(answer, right / 1000, tol):
        return "units"
    if near(answer, right, close):
        return "close"
    return "other"


def classify_damage(answer, b):
    """The damage step as the piece runs it: the exponent hint first, then classify."""
    if math.isfinite(answer) and answer >= HUGE:
        return "huge"
    return classify(answer, b["D"], b["mistakesD"])


def same(x, y):
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(same(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)):
        return len(x) == len(y) and all(same(u, v) for u, v in zip(x, y))
    if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        return x == y or rel(x, y) < 1e-12
    return x == y


def run(check, second):
    sn = ref.SN
    # ---------------------------------------- fixed numbers against the slides
    check("Block piece: a (MPa) as the deck states it", DECK, r"{S_e} = 1356\ \text{MPa}\)", 1356, sn["a"], 0)
    check("Block piece: 1/b as the deck states it", DECK, r"\quad 1/b = -7.22\)", -7.22, sn["inv"], 2)
    check("Block piece: rounded b as the deck states it", DECK, r"\dfrac{fS_{ut}}{S_e} = -0.139\)", -0.139, sn["b"], 3)
    check("Block piece: S_e (MPa) as the deck states it", DECK, r"corrected \(S_e = 200\ \text{MPa}\) at the fillet",
          200, sn["Se"], 0)
    for name, key, dec in (("a", "a", 0), ("1/b", "inv", 2), ("S_e", "Se", 0), ("b", "b", 3)):
        check(f"Block piece file: {name} in its constants", PIECES,
              "var SN = { a: 1356, inv: -7.22, Se: 200, b: -0.139 };",
              {"a": 1356, "inv": -7.22, "Se": 200, "b": -0.139}[key], sn[key], dec)
    check("Block piece text: a in the problem statement", PIECES, r"The S-N line: a = 1356 MPa, 1/b = −7.22, ",
          1356, sn["a"], 0)
    check("Block piece text: 1/b in the problem statement", PIECES, r"The S-N line: a = 1356 MPa, 1/b = −7.22, ",
          -7.22, sn["inv"], 2)
    check("Block piece text: S_e in the hints", PIECES, 'var SE_TXT = "S<sub>e</sub> = 200 MPa";', 200, sn["Se"], 0)
    check("Block piece hint: 1/(-0.139) shown as -7.19", PIECES, r"b = −0.139 gives −7.19", -7.19,
          1 / sn["b"], 2)
    # The rounded constants against the unrounded line of check_week09.py
    # (f = 0.868, S_ut = 600, S_e = 200): N moves by under 0.5 percent from
    # S_e to 420 MPa, so either set of constants passes the 1 percent check.
    a5 = (0.868 * 600) ** 2 / 200
    b5 = -math.log10(0.868 * 600 / 200) / 3
    worst = max(rel(ref.line(s, sn["inv"]), (s / a5) ** (1 / b5)) for s in range(200, 421))
    second("Block piece: rounded a and 1/b move N under 0.5 percent, 200 to 420 MPa", float(worst < 0.005), 1.0)

    # ---------------------------------------- every problem number
    bad = {"sensible": 0, "second way": 0, "one right answer": 0, "hints clear and reached": 0}
    most_tries, below = 0, 0
    lo, hi = 1.0, 0.0
    for p in range(10000):
        b = ref.block(p)
        most_tries = max(most_tries, b["tries"])
        s, n, N, d, D, life = b["s"], b["n"], b["N"], b["d"], b["D"], b["life"]
        fin = [k for k in range(3) if N[k] is not None]
        below += N[2] is None
        lo, hi = min(lo, D), max(hi, D)
        ok = (300 <= s[0] <= 420 and 220 <= s[1] <= 290 and s[2] in (150, 160, 170, 180, 190, 210, 220, 230, 240)
              and s[0] > s[1] > s[2] and n[0] < n[1] < n[2] and all(x % 500 == 0 for x in n)
              and all(s[k] > sn["Se"] for k in fin) and all(s[k] < sn["Se"] for k in range(3) if k not in fin)
              and all(1e3 <= N[k] <= 1e6 for k in fin)                       # inside the line's range
              and 0.15 <= D <= 0.9 and all(d[k] >= 0.06 * D for k in fin))
        bad["sensible"] += not ok
        # Second way: the line through its endpoints, f S_ut = 520.8 MPa at
        # 10^3 cycles and S_e = 200 MPa at 10^6, interpolated on log axes.
        n_end = {k: 10 ** (3 + 3 * math.log10(520.8 / s[k]) / math.log10(520.8 / 200)) for k in fin}
        d_end = sum(n[k] / n_end[k] for k in fin)
        years_before = math.floor(life)
        ok = (rel(d_end, D) < 0.006 and abs(life * D - 1) < 1e-12
              and abs(D - sum(n[k] / N[k] for k in fin)) < 1e-12
              and years_before * D < 1 <= (years_before + 1) * D)               # fails during year ceil(life)
        bad["second way"] += not ok
        ok = (classify_damage(D, b) == "right" and classify(life, life, b["mistakesLife"]) == "right"
              and all(rel(v, D) > 2 * TOL for v in b["mistakesD"].values())
              and all(rel(v, life) > 2 * TOL for v in b["mistakesLife"].values()))
        bad["one right answer"] += not ok
        ok = (all(classify_damage(v, b) == k for k, v in b["mistakesD"].items())
              and all(classify(v, life, b["mistakesLife"]) == k for k, v in b["mistakesLife"].items())
              and max(b["mistakesD"].values()) < HUGE
              and ref.separated([D] + list(b["mistakesD"].values()), 3)
              and ref.separated([life] + list(b["mistakesLife"].values()), 3)
              and ("below" in b["mistakesD"]) == (N[2] is None)
              and ("drop2" in b["mistakesD"]) == (N[2] is not None))
        bad["hints clear and reached"] += not ok
    for what, count in bad.items():
        second(f"Block piece: problems 0 to 9999 failing '{what}'", count, 0)
    second("Block piece: most redraws any problem needed is under 200", float(most_tries < 200), 1.0)
    second("Block piece: the empty hook runs below S_e in some problems and above it in others",
           float(1000 < below < 9000), 1.0)
    second("Block piece: damage per year spans 0.15 to 0.9", float(lo >= 0.15 and hi <= 0.9 and hi - lo > 0.7), 1.0)

    node = shutil.which("node")
    if node is None:
        second("Block piece: JavaScript against Python (node not found)", 0, 1)
        return
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)
    diff = sum(not same(js["block"][p], ref.block(p)) for p in range(10000))
    second("Block piece: problems where JavaScript and Python differ", diff, 0)
