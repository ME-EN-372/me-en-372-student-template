"""Checks for the Week 15 interactive pieces (slides/week15-pieces.js).

check_week15.py calls run(check, second) with its own two recording
functions, so these rows land in the same report. Covered:

- the mesh-study piece: the JavaScript's numbers equal ccx_l39_results.json
  exactly, and every value and percentage the piece shows, rounded as it
  shows it, agrees with the slide or page that states it;
- the hand-check piece, for every problem number 0 to 9999: a sensible
  bracket, the answer found a second way (the moment of the linear stress
  distribution, integrated over the depth, against F (L - x)), exactly one
  right answer, every hinted wrong answer classified to its own hint and
  clear of the right one, and the JavaScript (run under Node) equal to
  week15_pieces_ref.py.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
from pathlib import Path

import week15_pieces_ref as ref

HERE = Path(__file__).resolve().parent
P39 = "l39-fea-credibility.md"
D39 = "slides/l39-fea-credibility-pre-class.html"
PIECES = "slides/week15-pieces.js"


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def near(a, b, tol):
    """deck.js near(): within tol of the larger magnitude."""
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-12)


def classify(answer, right, mistakes, tol=0.01, close=0.05):
    """deck.js Deck.classify(), returning the kind of answer it reports."""
    if not math.isfinite(answer):
        return "nan"
    if near(answer, right, tol):
        return "right"
    for kind, value in mistakes:
        if near(answer, value, tol):
            return kind
    if near(answer, -right, tol):
        return "sign"
    if near(answer, right * 1000, tol) or near(answer, right / 1000, tol):
        return "units"
    if near(answer, right, close):
        return "close"
    return "other"


def same(x, y):
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(same(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)):
        return len(x) == len(y) and all(same(u, v) for u, v in zip(x, y))
    if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        return x == y
    return x == y


def run(check, second):
    m = ref.MESH
    steps = [ref.mesh_step(i) for i in range(6)]
    hs = m["h"]

    # ------------------------------------------------ mesh study, fixed numbers
    # The question's two plots are meshes 1 and 5 of the corner study.
    check("Mesh piece: left plot's peak (MPa)", D39, "217 or 689 MPa? Pick one.", 217, m["corner"][0], 0)
    check("Mesh piece: right plot's peak (MPa)", D39, "217 or 689 MPa? Pick one.", 689, m["corner"][4], 0)
    for i, v in enumerate([217, 268, 368, 503, 689, 942]):
        check(f"Mesh piece: corner peak, h = {hs[i]} mm (MPa)", D39, "climbing 217, 268, 368, 503, 689 and 942", v, m["corner"][i], 0)
    for i, (txt, v) in enumerate((("| 16 | 314.0 | 2.355 | |", 314.0), ("| 64 | 328.7 | 2.465 | 4.45 % |", 328.7),
                                  ("| 256 | 325.4 | 2.441 | 1.00 % |", 325.4), ("| 1024 | 324.9 | 2.437 | 0.17 % |", 324.9),
                                  ("| 4096 | 324.8 | 2.436 | 0.02 % |", 324.8), ("| 16 384 | 324.8 | 2.436 | under 0.01 % |", 324.8))):
        check(f"Mesh piece: hole peak, {m['strapElements'][i]} elements (MPa)", P39, txt, v, m["hole"][i], 1)
        if 1 <= i <= 4:
            check(f"Mesh piece: hole change at {m['strapElements'][i]} elements (%)", P39, txt,
                  float(txt.split("|")[4].strip().rstrip("%").strip()), steps[i]["dHole"], 2)
    second("Mesh piece: hole change on the finest mesh shows as under 0.01 %", float(steps[5]["dHole"] < 0.01), 1.0)
    second("Mesh piece: hole change by sigma_max equals the change by K_t (%)",
           max(abs(steps[i]["dHole"] - ref.pct(m["kt"][i - 1], m["kt"][i])) for i in range(1, 6)), 0.0, 1e-9)
    for i, txt in enumerate(("| 4 | 217 | 0.4095 | 100.0 |", "| 2 | 268 | 0.4123 | 100.0 |", "| 1 | 368 | 0.4136 | 100.0 |",
                             "| 0.5 | 503 | 0.4142 | 100.0 |", "| 0.25 | 689 | 0.4145 | 100.0 |", "| 0.125 | 942 | 0.4146 | 100.0 |")):
        check(f"Mesh piece: tip deflection, h = {hs[i]} mm (mm)", P39, txt, float(txt.split("|")[3]), m["tip"][i], 4)
        check(f"Mesh piece: element size, mesh {i + 1} (mm)", P39, txt, float(txt.split("|")[1]), hs[i], 3)
    check("Mesh piece: tip change, 2 to 1 mm (%)", P39, "changes 0.31 percent from the 2 mm to the 1 mm mesh", 0.31, steps[2]["dTip"], 2)
    check("Mesh piece: tip change, 0.5 to 0.25 mm (%)", D39, "against 0.07 percent for refining", 0.07, steps[4]["dTip"], 2)
    check("Mesh piece: coarse bracket elements", D39, "117 elements of 4 millimeters on the left, 29,952", 117, m["bracketElements"][0], 0)
    check("Mesh piece: right plot's elements", D39, "117 elements of 4 millimeters on the left, 29,952", 29952, m["bracketElements"][4], 0)
    check("Mesh piece: finest bracket elements", D39, "from 117 to 119,808", 119808, m["bracketElements"][5], 0)
    check("Mesh piece: finest strap elements", P39, "| 16 384 | 324.8 | 2.436 | under 0.01 % |", 16384, m["strapElements"][5], 0)
    # The feedback's own numbers.
    check("Mesh piece feedback: corner at 0.125 mm (MPa)", PIECES, "to 942 MPa, about 1.37 times per halving", 942, m["corner"][5], 0)
    for i in range(2, 6):
        check(f"Mesh piece feedback: growth per halving, h = {hs[i]} mm", PIECES, "about 1.37 times per halving on the fine meshes",
              1.37, steps[i]["rCorner"], 2)
    check("Mesh piece feedback: hole settles (MPa)", PIECES, "The hole's edge settles at 324.8 MPa", 324.8, m["hole"][5], 1)
    check("Mesh piece feedback: tip settles (mm)", PIECES, "and the tip deflection at 0.4146 mm", 0.4146, m["tip"][5], 4)
    check("Mesh piece: the right plot's mesh (MPa)", PIECES, "the right-hand plot's mesh, 689 MPa at the corner", 689, m["corner"][4], 0)
    second("Mesh piece: the corner fails the 2 percent rule on every mesh",
           float(all(steps[i]["dCorner"] > 2 for i in range(1, 6))), 1.0)
    second("Mesh piece: the hole and the tip pass it from the third mesh on",
           float(all(steps[i]["dHole"] < 2 and steps[i]["dTip"] < 2 for i in range(2, 6))), 1.0)
    second("Mesh piece: each mesh halves the element size", float(all(hs[i] == hs[i - 1] / 2 for i in range(1, 6))), 1.0)
    second("Mesh piece: each strap mesh has four times the elements",
           float(all(m["strapElements"][i] == 4 * m["strapElements"][i - 1] for i in range(1, 6))), 1.0)

    # ------------------------------------------------ hand check, every problem
    bad = bad_way = bad_hint = 0
    most = 0
    for p in range(10000):
        h = ref.handcheck(p)
        most = max(most, h["tries"])
        F, L, x, b, d = h["F"], h["L"], h["x"], h["b"], h["h"]
        sig = h["sigma"]
        ok = (200 <= F <= 2000 and d in (8, 10, 12, 14, 16) and b in (10, 12, 15, 18, 20, 24, 25, 30)
              and 60 <= L <= 200 and 2 * d <= x <= L - d and 40 <= sig <= 160
              and h["M"] == F * (L - x) and h["c"] == d / 2)
        bad += not ok
        # Second way: the moment of the linear stress distribution over the
        # depth, by the midpoint rule, equals the moment F (L - x) at the cut;
        # and M c / I evaluated term by term gives the same stress.
        n = 400
        dy = d / n
        mom = sum(sig * (y / (d / 2)) * y * b * dy for y in (-d / 2 + (k + 0.5) * dy for k in range(n)))
        mci = F * (L - x) * (d / 2) / (b * d ** 3 / 12)
        bad_way += not (rel(mom, F * (L - x)) < 1e-4 and rel(mci, sig) < 1e-12)
        # One right answer, and every hinted mistake reported as itself.
        mk = [(k, h["mistakes"][k]) for k in ref.HAND_KINDS]
        kinds = [classify(v, sig, mk) for _, v in mk]
        fine = (classify(sig, sig, mk) == "right" and classify(round(sig, 1), sig, mk) == "right"
                and classify(float(f"{sig:.3g}"), sig, mk) == "right"
                and kinds == [k for k, _ in mk]
                and all(rel(v, sig) > 0.03 for _, v in mk)
                and classify(-sig, sig, mk) == "sign" and classify(1000 * sig, sig, mk) == "units"
                and classify(sig / 1000, sig, mk) == "units")
        bad_hint += not fine
    second("Hand-check piece: problems 0 to 9999 not sensible", bad, 0)
    second("Hand-check piece: problems where the second way disagrees", bad_way, 0)
    second("Hand-check piece: problems without exactly one right answer and clear hints", bad_hint, 0)
    second("Hand-check piece: most redraws any problem needed is under 200", float(most < 200), 1.0)

    # ------------------------------------------------ JavaScript against Python
    node = shutil.which("node")
    if node is None:
        second("Week 15 pieces: node not found, JavaScript not compared", 1.0, 0.0)
        return
    js = json.loads(subprocess.run([node, str(HERE / "dump_pieces.js")], capture_output=True, text=True,
                                   check=True).stdout)
    second("Mesh piece: JavaScript's data equal ccx_l39_results.json exactly", float(same(js["mesh"], ref.MESH)), 1.0)
    second("Mesh piece: steps where JavaScript and Python differ",
           sum(not same(js["steps"][i], steps[i]) for i in range(6)), 0)
    second("Hand-check piece: problems where JavaScript and Python differ",
           sum(not same(js["handcheck"][p], ref.handcheck(p)) for p in range(10000)), 0)
