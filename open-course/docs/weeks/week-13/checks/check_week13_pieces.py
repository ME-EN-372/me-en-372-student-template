"""Checks for the Week 13 interactive pieces, slides/week13-pieces.js.

check_week13.py calls run(check, second, skip) with its own check and second
functions, so these rows join its report. Covered:

1. every fixed number a piece shows or uses against the slide or page that
   states it: the Table 7-1 factors and r/d ratios of slide 8 and the page,
   the new slide's ratios of K_t, Example 2 worked by the piece's own
   arithmetic, the bearing relation's exponent and the lives the slide, the
   page and the feedback quote, and the slide numbers the deck refers to;
2. every state of the bearing slider: the life ratio by the cube and by
   logarithms, falling as the load rises, and inside the chart's axes;
3. all 10,000 notch problems: sensible inputs and geometry, the reactions,
   moments and stresses found a second way (equilibrium, the moment by
   singularity functions, the stress by Mc/I), the winner and the verdict's
   reason, the worked solution's rounded numbers still landing on the
   answer, and every hinted wrong answer what its hint says and clear of the
   right one by more than the tolerance;
4. the JavaScript, run under Node, equal to week13_pieces_ref.py everywhere.
"""
from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
from itertools import combinations
from pathlib import Path

import week13_pieces_ref as ref

HERE = Path(__file__).resolve().parent
PIECES = "slides/week13-pieces.js"
DECK = "slides/l35-showcase-pre-class.html"
L35 = "l35-teardown-showcase.md"
TOL = 0.01                                   # Deck.classify's default tolerance


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def same(x, y):
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(same(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)):
        return len(x) == len(y) and all(same(u, v) for u, v in zip(x, y))
    if isinstance(x, bool) or isinstance(y, bool):
        return x is y
    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
        return x == y
    return x == y


def close_all(x, y, tol):
    """Equal to a relative tolerance: for the Example 2 numbers, whose cosine
    may differ in the last digit between Node and Python."""
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(close_all(x[k], y[k], tol) for k in x)
    return rel(x, y) <= tol


def half_up(v, digits):
    """Rounding as the piece prints it (toFixed), close enough for a check."""
    return math.floor(v * 10 ** digits + 0.5) / 10 ** digits


def sig4(v):
    return half_up(v, 0 if v >= 1000 else 1 if v >= 100 else 2 if v >= 10 else 3)


def run(check, second, skip):
    menus = re.findall(r'<section class="slide[^"]*" data-menu="([^"]+)"', (HERE.parent / DECK).read_text())
    notch_slide = 1 + menus.index("Your own shaft: which notch")
    table_slide = 1 + menus.index("Which notch is worst")
    bearing_slide = 1 + menus.index("How a ball bearing wears out")

    # ------------------------------------------ L35 notch: fixed numbers
    t8 = "a well-rounded shoulder fillet, r/d = 0.1, K_t = 1.7; a sharp shoulder fillet, r/d = 0.02, K_t = 2.7"
    check("Notch piece: K_t, well-rounded shoulder (slide 8)", DECK, t8, 1.7, ref.KT["round"], 1)
    check("Notch piece: r/d, well-rounded shoulder (slide 8)", DECK, t8, 0.1, ref.RD["round"], 1)
    check("Notch piece: K_t, sharp shoulder (slide 8)", DECK, t8, 2.7, ref.KT["sharp"], 1)
    check("Notch piece: r/d, sharp shoulder (slide 8)", DECK, t8, 0.02, ref.RD["sharp"], 2)
    check("Notch piece: K_t, ring groove (slide 8)", DECK, "The retaining-ring groove added: K_t = 5.0", 5.0, ref.KT["groove"], 1)
    tp = r"$K_t = 1.7$ for a well-rounded shoulder fillet and $K_t = 5.0$ for a"
    check("Notch piece: K_t, well-rounded shoulder (page)", L35, tp, 1.7, ref.KT["round"], 1)
    check("Notch piece: K_t, ring groove (page)", L35, tp, 5.0, ref.KT["groove"], 1)
    check("Notch piece note: the K_t values are on slide 8", PIECES, "Table 7-1, first iteration, as on slide 8", 8, table_slide, 0)
    ta = r"The groove's 5.0 is 1.85 times a sharp fillet's \(K_t\) and 2.94 times a well-rounded one's"
    check("Notch slide answer: groove over sharp fillet", DECK, ta, 1.85, ref.KT["groove"] / ref.KT["sharp"], 2)
    check("Notch slide answer: groove over well-rounded fillet", DECK, ta, 2.94, ref.KT["groove"] / ref.KT["round"], 2)
    check("Notch slide: slide 10, right after the shredder shaft's slide 9", DECK,
          "Q: On your own pinion shaft, which notch cracks first", 10,
          notch_slide if menus[notch_slide - 2] == "The shredder shaft: work it" else 0, 0)

    # Example 2 worked by the piece's own arithmetic.
    W = 2 * 4000 / 18.75 / math.cos(math.radians(20))
    ex = ref.solve(40, 11, 6, 17, W, 10, 12, 9.6, ref.KT["round"], ref.KT["groove"])
    check("Notch piece solve(), Example 2: R_A (N)", L35, r"$R_A = W(40 - 11)/40 = 329.19$ N", 329.19, ex["RA"], 2)
    check("Notch piece solve(), Example 2: R_B (N)", L35, r"$R_B = W(11)/40 = 124.86$ N", 124.86, ex["RB"], 2)
    check("Notch piece solve(), Example 2: M at shoulder (N mm)", L35, r"$M = R_A(6\ \text{mm}) = 1975$ N mm", 1975, ex["Ms"], 0)
    check("Notch piece solve(), Example 2: M at groove (N mm)", L35, r"$M = R_B(40 - 17)\ \text{mm} = 2872$ N mm", 2872, ex["Mg"], 0)
    check("Notch piece solve(), Example 2: M under the pinion (N mm)", L35, "3621 N mm under the pinion", 3621, ex["Mp"], 0)
    check("Notch piece solve(), Example 2: sigma_0 shoulder (MPa)", L35, r"[\pi(10\ \text{mm})^3] = 20.12$ MPa", 20.12, ex["s0s"], 2)
    check("Notch piece solve(), Example 2: sigma_0 groove (MPa)", L35, r"[\pi(9.6\ \text{mm})^3] = 33.06$ MPa", 33.06, ex["s0g"], 2)
    check("Notch piece solve(), Example 2: peak shoulder (MPa)", L35, r"$(1.7)(20.12) = 34.2$ MPa", 34.2, ex["peakS"], 1)
    check("Notch piece solve(), Example 2: peak groove (MPa)", L35, r"$(5.0)(33.06) = 165$ MPa", 165, ex["peakG"], 0)
    check("Notch piece solve(), Example 2: ratio of peaks", DECK, "The groove wins by a factor of 4.8", 4.8, ex["peakG"] / ex["peakS"], 1)

    # ------------------------------------------ L35 bearing: fixed numbers
    check("Bearing piece: exponent (page)", L35, r"\frac{L_A}{L_B} = \left(\frac{R_B}{R_A}\right)^3", 3, ref.EXPONENT, 0)
    check("Bearing piece note: exponent", PIECES, "The L35 page writes the relation as L_A/L_B = (R_B/R_A)³", 3, ref.EXPONENT, 0)
    check("Bearing piece: the slide's exponent 1/3 on the load", DECK, r"The exponent is \(1/3\) for ball bearings", 1 / 3, 1 / ref.EXPONENT, 6)
    check("Bearing piece: R_B in the code (N)", PIECES, "var EXPONENT = 3, RB_REF = 200, SLIDER = [100, 600, 10];", 200, ref.RB_REF, 0)
    two = ref.bearing(2 * ref.RB_REF)
    check("Bearing piece: twice the load (slide)", DECK, "Doubling the load leaves one eighth", 0.125, two["life"], 3)
    check("Bearing piece: twice the load (slide figure)", DECK, "at twice the load, the life is one eighth of L1", 0.125, two["life"], 3)
    check("Bearing piece feedback: twice the load", PIECES, "so twice the load leaves (1/2)³ = 0.125 of it", 0.125, two["life"], 3)
    check("Bearing piece: 25 percent more load (slide), a slider state", DECK, r"(1/1.25)^3 = 0.51\)", 0.51,
          ref.bearing(1.25 * ref.RB_REF)["life"], 2)
    check("Bearing piece feedback: 26 percent more load", PIECES, "halves the life again: 1.26³ = 2.00", 2.00, 1.26 ** 3, 2)
    check("Bearing piece feedback: 26 percent", PIECES, "Each 26 percent more load halves the life again", 26,
          100 * (2 ** (1 / ref.EXPONENT) - 1), 0)
    check("Bearing piece feedback: half the load", PIECES, "half the load gives eight times the life", 8,
          ref.bearing(ref.RB_REF / 2)["life"], 0)
    check("Bearing piece, Example 2's bearings (page)", L35, r"(124.86/329.19)^3 = 0.0546$", 0.0546,
          ref.bearing(ex["RA"], ex["RB"])["life"], 4)
    check("Deck reading card: first slide it covers", DECK, "For slides 8 to 12", 8, table_slide, 0)
    check("Deck reading card: last slide it covers, the bearing slide", DECK, "For slides 8 to 12", 12, bearing_slide, 0)

    # ------------------------------------------ L35 bearing: every slider state
    lo, hi, step = ref.SLIDER
    states = [ref.bearing(RA) for RA in range(lo, hi + 1, step)]
    bad = 0
    for m in states:
        ok = (rel(m["life"], math.exp(ref.EXPONENT * math.log(ref.RB_REF / m["RA"]))) < 1e-12
              and rel(m["loadRatio"], m["RA"] / 200) < 1e-15
              and 0.03 <= m["life"] <= 10 and 90 <= m["RA"] <= 700)           # inside the chart's axes
        bad += not ok
    bad += any(b["life"] >= a["life"] for a, b in zip(states, states[1:]))
    second("Bearing piece: slider states failing a check", bad, 0)
    second("Bearing piece: equal loads, equal lives", ref.bearing(ref.RB_REF)["life"], 1.0, 0)
    second("Bearing piece: R L^(1/3) the same for both bearings (the slide's F L^(1/3) = constant)",
           max(rel(m["RA"] * m["life"] ** (1 / 3), ref.RB_REF) for m in states), 0.0, 1e-12)

    # ------------------------------------------ L35 notch: every problem
    bad = most = 0
    wins = {"shoulder": 0, "groove": 0}
    for p in range(10000):
        q = ref.notch(p)
        most = max(most, q["tries"])
        wins[q["winner"]] += 1
        l, xp, xs, xg, Wp = q["l"], q["xp"], q["xs"], q["xg"], q["W"]
        d, D, dr, Ks, Kg = q["d"], q["D"], q["dr"], q["Ks"], q["Kg"]
        a = abs(xp - xs)

        def M(x):                                                  # singularity functions, from A
            return q["RA"] * x - Wp * max(0, x - xp)

        def sig0(Mx, dia):                                          # Mc/I
            return Mx * (dia / 2) / (math.pi * dia ** 4 / 64)

        geometry = (d in (8, 10, 12, 15) and D - d in (2, 3, 4) and dr == d - 0.5
                    and l in range(36, 65, 4) and isinstance(Wp, int) and Wp % 10 == 0
                    and ref.LOADS[d][0] <= Wp <= ref.LOADS[d][1]
                    and all(isinstance(v, int) for v in (xp, xs, xg)) and 10 <= xp <= l - 10
                    and (xs - xp) * (xg - xp) < 0                        # the notches on opposite sides of the pinion
                    and a in (4, 5, 6)                                    # the shoulder is a face of the pinion
                    and abs(xg - xp) >= a + 1                             # the groove clear of the pinion
                    and (abs(xg - xp) == a + 1                            # the ring holds the other face,
                         or (l - xg if xg > xp else xg) in (5, 6, 7))     # or sits near the other bearing
                    and min(xs, l - xs) >= 6 and min(xg, l - xg) >= 5
                    and q["fillet"] in ("round", "sharp") and Ks == ref.KT[q["fillet"]]
                    and q["rd"] == ref.RD[q["fillet"]] and Kg == 5.0)
        statics = (rel(q["RA"] + q["RB"], Wp) < 1e-12                           # the forces balance
                   and abs(q["RB"] * l - Wp * xp) < 1e-9 * Wp * l                 # and so do moments about A
                   and rel(q["Ms"], M(xs)) < 1e-9 and rel(q["Mg"], M(xg)) < 1e-9
                   and rel(q["Mp"], M(xp)) < 1e-12 and rel(q["Mp"], q["RB"] * (l - xp)) < 1e-9
                   and rel(q["s0s"], sig0(M(xs), d)) < 1e-9 and rel(q["s0g"], sig0(M(xg), dr)) < 1e-9
                   and rel(q["peakS"], Ks * sig0(M(xs), d)) < 1e-9 and rel(q["peakG"], Kg * sig0(M(xg), dr)) < 1e-9)
        top, low = max(q["peakS"], q["peakG"]), min(q["peakS"], q["peakG"])
        n, kr = q["s0s"] / q["s0g"], Kg / Ks
        verdict = (q["winner"] == ("shoulder" if q["peakS"] > q["peakG"] else "groove")
                   and rel(q["ratio"], top / low) < 1e-12 and 1.2 <= q["ratio"] <= 4
                   and 80 <= top <= 420 and low >= 20                                    # believable stresses
                   and ((q["winner"] == "shoulder") == (n > kr))                         # the verdict's reason
                   and (q["winner"] == "shoulder" or n < 1 or n >= 1.005))              # never "1.00 times"
        # The worked solution's printed numbers, carried on rounded, still land
        # on the answer: R to 0.1 N, M to four figures, sigma_0 to 0.01 MPa.
        RA1, RB1 = half_up(q["RA"], 1), half_up(q["RB"], 1)
        chain = True
        for x, dia, K, right in ((xs, d, Ks, q["peakS"]), (xg, dr, Kg, q["peakG"])):
            Mr = sig4(RA1 * x if x < xp else RB1 * (l - x))
            chain = chain and rel(K * half_up(32 * Mr / (math.pi * dia ** 3), 2), right) < TOL
        hints = True
        for kind, x, small, big, K, Ko, other, right, oright in (
                ("shoulder", xs, d, D, Ks, Kg, xg, q["peakS"], q["peakG"]),
                ("groove", xg, dr, d, Kg, Ks, xs, q["peakG"], q["peakS"])):
            mk = q["mistakes"][kind]
            left = x < xp
            means = {"noKt": sig0(M(x), small),                                         # no K_t
                     "bigD": K * sig0(M(x), big),                                       # D, or d at the groove
                     "Mmax": K * sig0(M(xp), small),                                    # the moment under the pinion
                     "Mother": K * sig0(M(other), small),                               # the other notch's moment
                     "KtOther": Ko * sig0(M(x), small),                                 # the other notch's K_t
                     "swapR": K * sig0((q["RB"] * x) if left else (q["RA"] * (l - x)), small),
                     "noW": K * sig0((q["RB"] * (l - x)) if left else (q["RA"] * x), small),
                     "half": K * M(x) * (small / 2) / (math.pi * small ** 4 / 32),        # the polar J for I
                     "otherPeak": oright}
            vals = list(mk.values())
            hints = (hints and mk.keys() == means.keys()
                     and all(rel(mk[k], means[k]) < 1e-9 for k in mk)                   # what its hint says
                     and all(v > 0 for v in vals)
                     and all(rel(v, right) > TOL for v in vals)                          # clear of the right one
                     and all(rel(u, v) > 2 * TOL for u, v in combinations(vals, 2))      # one hint per answer
                     and all(rel(v, right * 1000) > TOL and rel(v, right / 1000) > TOL for v in vals))
        bad += not (geometry and statics and verdict and chain and hints)
    second("Notch piece: problems 0 to 9999 failing a check", bad, 0)
    second("Notch piece: most redraws any problem needed is under 100", float(most < 100), 1.0)
    second("Notch piece: the shoulder cracks first in at least 30 percent of problems", float(wins["shoulder"] >= 3000), 1.0)
    second("Notch piece: the groove cracks first in at least 30 percent of problems", float(wins["groove"] >= 3000), 1.0)

    # ------------------------------------------ JavaScript against Python
    node = shutil.which("node")
    if node is None:
        skip("Week 13 pieces: JavaScript against Python")
        return
    js = json.loads(subprocess.run([node, str(HERE / "dump_pieces.js")], capture_output=True, text=True,
                                   check=True).stdout)
    diff = sum(not same(js["notch"][p], ref.notch(p)) for p in range(10000))
    second("Notch piece: problems where JavaScript and Python differ", diff, 0)
    diff = sum(not same(js["bearing"][str(RA)], ref.bearing(RA)) for RA in range(lo, hi + 1, step))
    second("Bearing piece: slider states where they differ", diff, 0)
    second("Notch piece: Example 2 where they differ", float(not close_all(js["example"]["shaft"], ex, 1e-12)), 0)
    second("Bearing piece: Example 2's bearings where they differ",
           float(not close_all(js["example"]["bearings"], ref.bearing(ex["RA"], ex["RB"]), 1e-12)), 0)
