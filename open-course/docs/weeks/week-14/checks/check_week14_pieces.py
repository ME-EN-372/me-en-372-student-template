"""Checks for the Week 14 interactive pieces, slides/week14-pieces.js.

check_week14.py calls run(check, second, skip) with its own check and second
functions, so these rows join its report. Covered:

1. every fixed number a piece shows against the slide or page that states it
   (the scaffold tube, the two rods, the hood rod, the design constants C);
2. every state of the two slider pieces: the column stress never above the
   yield strength or the Euler stress, the two curves meeting at the
   transition, the Euler load unchanged by S_y, the 1/l^2 law exactly where
   both rods are Euler columns;
3. all 10,000 prop-rod problems: sensible inputs, an elastic long column,
   the diameter giving back n_d P by the Euler load and by the Euler stress
   form, one right answer, every hinted wrong answer what its hint says and
   clear of the right one by more than the tolerance;
4. the JavaScript, run under Node, equal to week14_pieces_ref.py everywhere.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
from itertools import combinations
from pathlib import Path

import week14_pieces_ref as ref

HERE = Path(__file__).resolve().parent
PIECES = "slides/week14-pieces.js"
D36 = "slides/l36-euler-columns-pre-class.html"
D37 = "slides/l37-johnson-columns-pre-class.html"
D38 = "slides/l38-buckling-design-pre-class.html"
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


def run(check, second, skip):
    # ------------------------------------------ L36 scaffold: fixed numbers
    lo, hi = ref.scaffold(235, 2500), ref.scaffold(355, 2500)
    check("Scaffold piece: P_cr, 235 MPa steel (kN)", D36, "None. Both tubes buckle at 37.9 kN", 37.9, lo["P"], 1)
    check("Scaffold piece: P_cr, 355 MPa steel (kN)", D36, "None. Both tubes buckle at 37.9 kN", 37.9, hi["P"], 1)
    check("Scaffold piece feedback: P_cr (kN)", PIECES, "both tubes buckle at 37.9 kN. At l/k = 156", 37.9, hi["P"], 1)
    check("Scaffold piece feedback: l/k", PIECES, "both tubes buckle at 37.9 kN. At l/k = 156", 156, hi["lk"], 0)
    check("Scaffold piece: A (mm^2)", D36, r"\(A = 453\ \text{mm}^2", 453, hi["A"], 0)
    check("Scaffold piece note: A (mm^2)", PIECES, "A = 453 mm², k = 16.0 mm, E = 207 GPa", 453, hi["A"], 0)
    check("Scaffold piece: I (1e5 mm^4)", D36, r"I = 1.16 \times 10^{5}\ \text{mm}^4\)", 1.16, hi["I"] / 1e5, 2)
    check("Scaffold piece: k (mm)", D36, r"\(k = 16.0\ \text{mm}\) and \(l/k = 156\)", 16.0, hi["k"], 1)
    check("Scaffold piece note: k (mm)", PIECES, "A = 453 mm², k = 16.0 mm, E = 207 GPa", 16.0, hi["k"], 1)
    check("Scaffold piece: l/k", D36, r"\(k = 16.0\ \text{mm}\) and \(l/k = 156\)", 156, hi["lk"], 0)
    check("Scaffold piece: transition, 235 MPa", D36, "Yes: 156 is above both transitions, 132 and 107", 132, lo["lk1"], 0)
    check("Scaffold piece: transition, 355 MPa", D36, "Yes: 156 is above both transitions, 132 and 107", 107, hi["lk1"], 0)
    check("Scaffold piece: squash, 235 MPa (kN)", D36, "107 kilonewtons for the 235 megapascal steel, 161 for the 355", 107, lo["squash"], 0)
    check("Scaffold piece: squash, 355 MPa (kN)", D36, "107 kilonewtons for the 235 megapascal steel, 161 for the 355", 161, hi["squash"], 0)
    second("Scaffold piece: Euler load by pi^2 E I / l^2 (kN)", math.pi ** 2 * ref.E * hi["I"] / 2500 ** 2 / 1000, hi["P"], 1e-9)

    # ------------------------------------------ L36 scaffold: every slider state
    bad = 0
    for n in range(5, 31):
        l = n * 100
        row = [ref.scaffold(Sy, l) for Sy in range(200, 401, 5)]
        for m in row:
            Sy = m["Sy"]
            e_stress = ref.E * math.pi ** 2 / m["lk"] ** 2
            ok = (m["stress"] <= Sy + 1e-9 and m["stress"] <= e_stress * (1 + 1e-12)
                  and m["euler"] == (m["lk"] >= math.sqrt(2 * math.pi ** 2 * ref.E / Sy))
                  and m["P"] < m["squash"] and same(m["Pbase"], ref.scaffold(235, l)["P"])
                  and abs(ref.johnson_stress(Sy, m["lk1"], 1) - Sy / 2) < 1e-9          # the curves meet at S_y/2
                  and abs(ref.euler_stress(m["lk1"], 1) - Sy / 2) < 1e-9)
            bad += not ok
        # A stronger steel never lowers the load; on the Euler curve it changes nothing.
        bad += any(b["P"] < a["P"] - 1e-12 for a, b in zip(row, row[1:]))
        bad += any(m["euler"] and abs(m["P"] - m["Peuler"]) > 1e-12 for m in row)
    second("Scaffold piece: slider states failing a check", bad, 0)
    at25 = [ref.scaffold(Sy, 2500)["P"] for Sy in range(200, 401, 5)]
    second("Scaffold piece: at 2.5 m, P_cr the same for every S_y from 200 to 400 MPa (kN)", max(at25) - min(at25), 0.0, 1e-12)
    short = ref.scaffold(355, 1500)
    second("Scaffold piece: braced at 1.5 m, the stronger steel carries more", float(short["P"] > short["Pbase"] * 1.1), 1.0)

    # ------------------------------------------ L37 rods: fixed numbers
    r = ref.rods(100)
    check("Rods piece: long rod (kN)", D37, "The long rod buckles at 1.00 kN", 1.00, r["long"]["P"], 2)
    check("Rods piece: short rod by Euler (kN)", D37, "Euler promises the short rod 100 kN", 100, r["short"]["Peuler"], 0)
    check("Rods piece: short rod squash (kN)", D37, "squashing it takes only 29.1 kN", 29.1, r["squash"], 1)
    check("Rods piece: short rod by Johnson (kN)", D37, "it carries 27.0 kN", 27.0, r["short"]["P"], 1)
    check("Rods piece: ratio", D37, "Fewer: 27 times", 27, r["ratio"], 0)
    check("Rods piece: transition", D37, r"{S_y}\right)^{1/2} = 105\)", 105, r["short"]["lk1"], 0)
    check("Rods piece: S_y (MPa)", D37, r"Cold-drawn 1018 yields at \(S_y = 370\ \text{MPa}\)", 370, ref.ROD_SY, 0)
    fb = "carries 27.0 kN, not Euler's 100 kN, so the long rod (1.00 kN) is 27 times weaker"
    check("Rods piece feedback: short rod (kN)", PIECES, fb, 27.0, r["short"]["P"], 1)
    check("Rods piece feedback: Euler's promise (kN)", PIECES, fb, 100, r["short"]["Peuler"], 0)
    check("Rods piece feedback: long rod (kN)", PIECES, fb, 1.00, r["long"]["P"], 2)
    check("Rods piece feedback: ratio", PIECES, fb, 27, r["ratio"], 0)
    check("Rods piece chart label: transition", PIECES, '"transition, 105"', 105, r["short"]["lk1"], 0)
    check("Rods piece note: S_y (MPa)", PIECES, "Both rods: 10 mm cold-drawn 1018 steel, S_y = 370 MPa", 370, ref.ROD_SY, 0)
    states = [ref.rods(l) for l in range(25, 501, 25)]
    first = next(m["l"] for m in states if m["short"]["euler"] and m["long"]["euler"])
    fb2 = "at least 275 mm on this slider (l/k = 110, above 105)"
    check("Rods piece feedback: shortest pair 100 times apart (mm)", PIECES, fb2, 275, first, 0)
    check("Rods piece feedback: its l/k", PIECES, fb2, 110, first / 2.5, 0)
    check("Rods piece feedback: the transition", PIECES, fb2, 105, r["short"]["lk1"], 0)
    bad = 0
    for m in states:
        both = m["short"]["euler"] and m["long"]["euler"]
        ok = ((abs(m["ratio"] - 100) < 1e-9) == both and m["ratio"] <= 100 + 1e-9
              and m["short"]["P"] <= m["squash"] and m["long"]["P"] <= m["short"]["P"]
              and abs(m["short"]["P"] / m["long"]["P"] - m["ratio"]) < 1e-9 * m["ratio"])
        bad += not ok
    second("Rods piece: slider states failing a check", bad, 0)
    second("Rods piece: both Euler gives (P1/P2) = (l2/l1)^2 = 100 by the Euler load",
           (math.pi ** 2 * ref.E * (math.pi * 10 ** 4 / 64) / 300 ** 2) / (math.pi ** 2 * ref.E * (math.pi * 10 ** 4 / 64) / 3000 ** 2),
           ref.rods(300)["ratio"], 1e-9)

    # ------------------------------------------ L38 prop rod: fixed numbers
    check("Prop piece: the hood rod by its formula (mm)", D38, "The Euler load sets 7.4 mm", 7.4, ref.prop_diameter(100, 1000, 1, 3, ref.E), 1)
    check("Prop piece: S_y for the transition (MPa)", D38, r"with \(S_y = 370\ \text{MPa}\) (cold-drawn 1018)", 370, ref.PROP_SY, 0)
    check("Prop piece feedback: S_y (MPa)", PIECES, " and S_y = 370 MPa, so Euler holds", 370, ref.PROP_SY, 0)
    check("Prop piece: n_d", D38, "How thick for a buckling factor of safety of 3?", 3, ref.ND, 0)
    check("Prop piece slide: n_d", D38, "what diameter gives a buckling factor of safety of 3?", 3, ref.ND, 0)
    check("Prop piece: C pinned", D36, "<tr><td>Pinned-pinned</td><td>1</td>", 1, ref.ENDS["pinned"]["C"], 0)
    check("Prop piece: C fixed-free", D36, "<tr><td>Fixed-free</td><td>1/4</td>", 0.25, ref.ENDS["fixed-free"]["C"], 2)
    rec = r"For design, Shigley recommends \(C = 1.2\) for fixed-pinned and fixed-fixed ends"
    check("Prop piece: C fixed-pinned, recommended", D36, rec, 1.2, ref.ENDS["fixed-pinned"]["C"], 1)
    check("Prop piece: C fixed-fixed, recommended", D36, rec, 1.2, ref.ENDS["fixed-fixed"]["C"], 1)
    check("Prop piece: theoretical C fixed-pinned (a hint)", D36, "<tr><td>Fixed-pinned</td><td>2</td>", 2, ref.ENDS["fixed-pinned"]["wrong"][0], 0)
    check("Prop piece: theoretical C fixed-fixed (a hint)", D36, "<tr><td>Fixed-fixed</td><td>4</td>", 4, ref.ENDS["fixed-fixed"]["wrong"][0], 0)
    check("Prop piece hint: E (MPa)", PIECES, "E = 207 000 MPa (N/mm²), not 207.", 207000, ref.E, 0)

    # ------------------------------------------ L38 prop rod: every problem
    bad = most = 0
    for p in range(10000):
        q = ref.prop(p)
        most = max(most, q["tries"])
        l, P, C, d, mk = q["l"], q["P"], q["C"], q["d"], q["mistakes"]
        A, I, k = math.pi * d ** 2 / 4, math.pi * d ** 4 / 64, d / 4

        def euler_load(dd, CC, EE=ref.E):
            return CC * math.pi ** 2 * EE * (math.pi * dd ** 4 / 64) / l ** 2

        wrong_C = [float(key[1:]) for key in mk if key.startswith("C")]
        ok = (400 <= l <= 1200 and 50 <= P <= 400 and C == ref.ENDS[q["ends"]]["C"] and 3 <= d <= 20
              and rel(C * math.pi ** 2 * ref.E * I / l ** 2, 3 * P) < 1e-9                      # the Euler load gives n_d P
              and rel(C * math.pi ** 2 * ref.E / (l / k) ** 2 * A, 3 * P) < 1e-9                # and so does the Euler stress
              and l / k > math.sqrt(2 * math.pi ** 2 * C * ref.E / ref.PROP_SY)                 # a long column
              and 3 * P / A < ref.PROP_SY / 2                                                   # elastic at P_cr
              and rel(mk["radius"], d / 2) < 1e-12                                              # each wrong answer is
              and rel(euler_load(mk["noFactor"], C), P) < 1e-9                                  # what its hint says
              and rel(euler_load(mk["GPa"], C, ref.E / 1000), 3 * P) < 1e-9
              and wrong_C == [float(c) for c in ref.ENDS[q["ends"]]["wrong"]] and C not in wrong_C
              and all(rel(euler_load(mk["C" + str(c)], c), 3 * P) < 1e-9 for c in ref.ENDS[q["ends"]]["wrong"])
              and all(rel(v, d) > TOL for v in mk.values())                                    # clear of the right one
              and all(rel(a, b) > 2 * TOL for a, b in combinations(mk.values(), 2))            # one hint per answer
              and all(rel(v, d * 1000) > TOL and rel(v, d / 1000) > TOL for v in mk.values()))
        bad += not ok
    second("Prop piece: problems 0 to 9999 failing a check", bad, 0)
    second("Prop piece: most redraws any problem needed is under 50", float(most < 50), 1.0)
    second("Prop piece: the hood rod, 1 m, 100 N, pinned, n = 3 (mm)",
           ref.prop_diameter(100, 1000, 1, 3, ref.E), (64 * 300 * 1000 ** 2 / (math.pi ** 3 * ref.E)) ** 0.25, 1e-9)

    # ------------------------------------------ JavaScript against Python
    node = shutil.which("node")
    if node is None:
        skip("Week 14 pieces: JavaScript against Python")
        return
    js = json.loads(subprocess.run([node, str(HERE / "dump_pieces.js")], capture_output=True, text=True,
                                   check=True).stdout)
    diff = sum(not same(js["scaffold"][f"{Sy}/{n * 100}"], ref.scaffold(Sy, n * 100))
               for Sy in range(200, 401, 5) for n in range(5, 31))
    second("Scaffold piece: states where JavaScript and Python differ", diff, 0)
    diff = sum(not same(js["rods"][str(l)], ref.rods(l)) for l in range(25, 501, 25))
    second("Rods piece: states where they differ", diff, 0)
    diff = sum(not same(js["prop"][p], ref.prop(p)) for p in range(10000))
    second("Prop piece: problems where they differ", diff, 0)
