"""Checks for the Week 5 interactive pieces (slides/week05-pieces.js).

check_week05.py calls run(check, second, rows) with its own check and second
functions, so every result lands in its one report. Checked here:

1. Each piece's fixed numbers against the slide that states them: the pump
   shaft of L12 Example 1, the jib boom of L11 Example 2, and the acrylic
   beam's modulus and range.
2. The overhang piece at every slider stop: the closed form for the
   impeller's deflection, the drawn shape against its end conditions, the
   shape found a second way by integrating the moment-curvature relation, and
   the piece's verdict (a longer span moves the impeller more, a shorter
   overhang less) true at every stop. The boom piece likewise: the tip
   deflection by integrating the moment from the pillar, the verdict at 3.6 m,
   and the longest passing reach.
3. The acrylic-beam piece for all 10,000 problem numbers: a sensible beam
   (slender, small slope, stress well below the deck's example's few MPa
   scale), I by the parallel-axis theorem and the reading by the unit-load
   integral as second ways, exactly one right answer (every wrong answer a
   hint names at least 3 percent from the right one and from each other, past
   the 1 percent the page accepts), and a bench reading clearly inside or
   outside the band the handbook range of E allows.
4. Node's numbers equal Python's (week05_pieces_ref.py) for every problem
   and every slider stop.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
from pathlib import Path

import numpy as np

import week05_pieces_ref as ref

WEEK = Path(__file__).resolve().parents[1]
DECK = "slides/l12-worked-deflection-pre-class.html"
D11 = "slides/l11-deflection-pre-class.html"
PIECES = "slides/week05-pieces.js"
TOL = 0.01          # the relative tolerance Deck.classify accepts by default


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-300)


def run(check, second, rows):
    P = ref.PUMP
    base = ref.overhang(P["l"], P["a"])

    # ------------------------------------------------ 1. fixed numbers
    check("Overhang piece: clearance (mm)", DECK, "A wear ring around it leaves 0.25 mm of radial clearance", 0.25, P["clearance"], 2)
    check("Overhang piece: shaft diameter (mm)", DECK, r"A solid steel shaft, \(d = 30\) mm", 30, P["d"], 0)
    check("Overhang piece: bearing span (mm)", DECK, r"\(l = 200\) mm apart", 200, P["l"], 0)
    check("Overhang piece: overhang (mm)", DECK, r"The impeller is centered \(a = 120\) mm beyond B", 120, P["a"], 0)
    check("Overhang piece: side force (N)", DECK, r"with \(F = 600\) N. \(E = 207\) GPa.", 600, P["F"], 0)
    check("Overhang piece: modulus (GPa)", DECK, r"with \(F = 600\) N. \(E = 207\) GPa.", 207, P["E"] / 1000, 0)
    check("Overhang piece: bearing tilt limit (rad)", DECK, "bearing B tolerates a misalignment of 0.001 rad", 0.001, P["tilt"], 3)
    check("Overhang piece at 200, 120: impeller (mm)", DECK, "The impeller moves 0.112 mm, 45 percent of the 0.25 mm clearance", 0.112, -base["yC"], 3)
    check("Overhang piece at 200, 120: share of clearance (percent)", DECK, "The impeller moves 0.112 mm, 45 percent", 45, 100 * base["share"], 0)
    check("Overhang piece at 200, 120: tilt at B (1e-4 rad)", DECK, r"= -5.83 \times 10^{-4}\ \text{rad}\)", -5.83, base["thB"] * 1e4, 2)
    check("Overhang piece at 200, 120: tilt rounded (rad)", DECK, "bearing B tilts 0.00058 rad, inside its 0.001 rad", 0.00058, -base["thB"], 5)
    check("Overhang piece at 200, 120: tilt part (mm)", DECK, r"(120) = -0.070\ \text{mm}\)", -0.070, base["yrot"], 3)
    check("Overhang piece at 200, 120: cantilever part (mm)", DECK, r"= -0.042\ \text{mm}\)", -0.042, base["ycant"], 3)
    check("Overhang piece text: the force (N)", PIECES, '"F", " = 600 N"', 600, P["F"], 0)
    check("Overhang piece text: the reset (mm)", PIECES, "Back to Example 1: 200 mm and 120 mm", 200, P["l"], 0)
    check("Overhang piece text: the reset overhang (mm)", PIECES, "Back to Example 1: 200 mm and 120 mm", 120, P["a"], 0)
    longer = ref.overhang(P["l"] + 50, P["a"])["yC"] / base["yC"]
    shorter = ref.overhang(P["l"], P["a"] - 50)["yC"] / base["yC"]
    check("Overhang piece verdict: span 50 mm longer (percent more)", PIECES, "longer moves the impeller 16 percent more", 16, 100 * (longer - 1), 0)
    check("Overhang piece verdict: overhang 50 mm shorter (percent less)", PIECES, "shorter moves it 71 percent less", 71, 100 * (1 - shorter), 0)
    check("Overhang piece text: clearance (mm)", PIECES, 'percent of its 0.25 mm clearance"', 0.25, P["clearance"], 2)
    check("Overhang piece text: tilt limit (rad)", PIECES, "; it tolerates 0.001 rad.", 0.001, P["tilt"], 3)

    yd = 10 * 400 * 400 * 400 / (48 * ref.ACRYLIC_E * (25 * 6 * 6 * 6 / 12))
    check("Gauge piece: E (GPa)", DECK, r"Predict the reading with \(E = 3.2\) GPa", 3.2, ref.ACRYLIC_E / 1000, 1)
    check("Gauge piece: handbook low E (GPa)", DECK, r"Handbooks give acrylic \(E = 2.8\) to 3.3 GPa", 2.8, 28 / 10, 1)
    check("Gauge piece: handbook high E (GPa)", DECK, r"Handbooks give acrylic \(E = 2.8\) to 3.3 GPa", 3.3, 33 / 10, 1)
    check("Gauge piece: its formula on the slide's beam (mm)", DECK, r"48(3200)(450)} = 9.26\ \text{mm}\)", 9.26, yd, 2)
    check("Gauge piece: band on the slide's beam, 3.3 GPa (mm)", DECK, "8.98 mm (3.3 GPa)", 8.98, yd * 32 / 33, 2)
    check("Gauge piece: band on the slide's beam, 2.8 GPa (mm)", DECK, "10.58 mm (2.8 GPa)", 10.58, yd * 32 / 28, 2)
    check("Gauge piece slide: the band's E (GPa)", DECK, r"so \(E\) from 3.3 to 2.8 GPa sets a band", 3.3, 33 / 10, 1)
    check("Gauge piece text: E (GPa)", PIECES, "Use $E$ = 3.2 GPa.", 3.2, ref.ACRYLIC_E / 1000, 1)
    check("Gauge piece text: E (N/mm^2)", PIECES, "$E$ = 3.2 GPa = 3200 N/mm", 3200, ref.ACRYLIC_E, 0)
    check("Gauge piece text: band (GPa)", PIECES, "Is that inside the band that $E$ = 2.8 to 3.3 GPa allows?", 2.8, 28 / 10, 1)

    # ------------------------------------------------ 2. overhang piece, every slider stop
    EI, F = ref.pump_ei(), P["F"]
    stops = [(l, a) for l in range(100, 401, 10) for a in range(40, 201, 10)]
    bad = 0
    for l, a in stops:
        o = ref.overhang(l, a)
        closed = -F * a * a * (l + a) / (3 * EI)                       # L12 slide 4, one formula
        ok = (rel(o["yC"], closed) < 1e-12
              and rel(o["yrot"], -F * a * a * l / (3 * EI)) < 1e-12
              and abs(ref.overhang_shape(l, a, 0)) < 1e-15 and abs(ref.overhang_shape(l, a, l)) < 1e-15
              and rel(ref.overhang_shape(l, a, l + a), o["yC"]) < 1e-9
              and abs(ref.overhang(l + 10, a)["yC"]) > abs(o["yC"])         # a longer span: more
              and abs(ref.overhang(l, a + 10)["yC"]) > abs(o["yC"]))        # a longer overhang: more
        h = 1e-3                                                        # the shape leaves B along theta_B
        left = (ref.overhang_shape(l, a, l) - ref.overhang_shape(l, a, l - h)) / h
        right = (ref.overhang_shape(l, a, l + h) - ref.overhang_shape(l, a, l)) / h
        ok = ok and rel(left, o["thB"]) < 1e-3 and rel(right, o["thB"]) < 1e-3
        bad += not ok
    second("Overhang piece: slider stops failing a check (of 527)", bad, 0)

    # The shape by integrating EI y'' = M from A with y(A) = 0, then fixing the
    # slope so that y(B) = 0: M = -F a x/l on the span, -F (l + a - x) beyond.
    for l, a in ((200, 120), (100, 200), (400, 40)):
        x = np.linspace(0.0, l + a, 120001)
        M = np.where(x <= l, -F * a * x / l, -F * (l + a - x))
        th = np.concatenate([[0.0], np.cumsum((M[1:] + M[:-1]) / 2 * np.diff(x))]) / EI
        y = np.concatenate([[0.0], np.cumsum((th[1:] + th[:-1]) / 2 * np.diff(x))])
        iB = int(np.argmin(abs(x - l)))
        y = y - y[iB] * x / x[iB]
        second(f"Overhang piece at {l}, {a}: impeller by integration (mm)", float(y[-1]), ref.overhang(l, a)["yC"], 2e-6)
        shape = np.array([ref.overhang_shape(l, a, float(v)) for v in x[::4000]])
        second(f"Overhang piece at {l}, {a}: drawn shape against integration (mm)", float(np.max(abs(shape - y[::4000]))), 0.0, 2e-6)

    # ------------------------------------------------ 2b. boom piece (L11), fixed numbers and every stop
    B = ref.BOOM
    b3 = ref.boom(B["l"])
    jib = "The boom is a steel rectangular tube, 160 mm tall and 80 mm wide with a 5 mm wall"
    check("Boom piece: tube height (mm)", D11, jib, 160, B["h"], 0)
    check("Boom piece: tube width (mm)", D11, jib, 80, B["b"], 0)
    check("Boom piece: wall (mm)", D11, jib, 5, B["t"], 0)
    check("Boom piece: reach (m)", D11, r"reaching \(l = 3.0\) m from the pillar", 3.0, B["l"] / 1000, 1)
    check("Boom piece: tip force (kN)", D11, r"put \(F = 1.5\) kN on the tip", 1.5, B["F"] / 1000, 1)
    check("Boom piece: modulus (GPa)", D11, r"Steel: \(E = 207\) GPa, density 7850", 207, B["E"] / 1000, 0)
    check("Boom piece: density (kg/m^3)", D11, r"Steel: \(E = 207\) GPa, density 7850", 7850, B["rho"], 0)
    check("Boom piece: g (m/s^2)", D11, r"\(g\): 9.81 m/s²", 9.81, B["g"], 2)
    check("Boom piece: limit (l over)", D11, r"limits the tip deflection to \(l/250\)", 250, B["limit"], 0)
    check("Boom piece at 3.0 m: tip force part (mm)", D11, r"(7.619 \times 10^6)} = -8.56\ \text{mm}\)", -8.56, b3["y1"], 2)
    check("Boom piece at 3.0 m: own weight part (mm)", D11, r"(7.619 \times 10^6)} = -1.14\ \text{mm}\)", -1.14, b3["y2"], 2)
    check("Boom piece at 3.0 m: tip (mm)", D11, r"y_{\text{tip}} = y_1 + y_2 = -9.70\ \text{mm}\)", -9.70, b3["y"], 2)
    check("Boom piece at 3.0 m: limit (mm)", D11, r"inside the limit of \(l/250 = 12.0\) mm", 12.0, b3["limit"], 1)
    check("Boom piece at 3.0 m: margin (mm)", D11, "half of the 2.30 mm margin", 2.30, b3["limit"] + b3["y"], 2)
    check("Boom piece at 3.0 m: weight share (percent)", D11, "adds 1.14 mm, 12 percent of the total", 12, 100 * b3["share"], 0)
    check("Boom slide: tip at 3.0 m (mm)", D11, "At 3.0 m the tip moves 9.70 mm against a limit of 12.0 mm.", 9.70, -b3["y"], 2)
    check("Boom slide: limit at 3.0 m (mm)", D11, "At 3.0 m the tip moves 9.70 mm against a limit of 12.0 mm.", 12.0, b3["limit"], 1)
    b36 = ref.boom(3600)
    lo_l, hi_l = 3000.0, 4500.0                    # the longest reach that passes, by bisection
    for _ in range(80):
        mid = (lo_l + hi_l) / 2
        lo_l, hi_l = (mid, hi_l) if ref.boom(mid)["passes"] else (lo_l, mid)
    answer = "At 3.6 m the tip force gives 14.79 mm and the own weight 2.36 mm, 17.15 mm in all, past the 14.4 mm limit."
    check("Boom slide answer: tip force part at 3.6 m (mm)", D11, answer, 14.79, -b36["y1"], 2)
    check("Boom slide answer: own weight part at 3.6 m (mm)", D11, answer, 2.36, -b36["y2"], 2)
    check("Boom slide answer: tip at 3.6 m (mm)", D11, answer, 17.15, -b36["y"], 2)
    check("Boom slide answer: limit at 3.6 m (mm)", D11, answer, 14.4, b36["limit"], 1)
    check("Boom slide answer: longest passing reach (m)", D11, "so this boom passes up to about 3.3 m.", 3.3, lo_l / 1000, 1)
    check("Boom piece verdict: tip at 3.6 m (mm)", PIECES, "at 3.6 m the tip moves 17.15 mm, past the 14.4 mm limit", 17.15, -b36["y"], 2)
    check("Boom piece verdict: limit at 3.6 m (mm)", PIECES, "at 3.6 m the tip moves 17.15 mm, past the 14.4 mm limit", 14.4, b36["limit"], 1)
    check("Boom piece verdict: longest passing reach (m)", PIECES, "so this boom passes up to about 3.3 m.", 3.3, lo_l / 1000, 1)
    check("Boom piece text: the tip force (kN)", PIECES, '"F", " = 1.5 kN"', 1.5, B["F"] / 1000, 1)
    second("Boom piece: 3.6 m fails, the answer the verdict marks right", float(not b36["passes"]), 1.0)
    EIb, qb, Fb = B["E"] * ref.boom_i(), ref.boom_q(), B["F"]
    second("Boom piece: I of the tube (1e6 mm^4, slide 15 states 7.619)", round(ref.boom_i() / 1e6, 3), 7.619)
    second("Boom piece: own weight (N/mm, slide 15 states -0.177)", round(qb, 3), -0.177)
    bstops = list(range(2000, 4501, 100))
    bad = 0
    ratios = [-ref.boom(l)["y"] / ref.boom(l)["limit"] for l in bstops]
    for l in bstops:
        o = ref.boom(l)
        x = np.linspace(0.0, l, 40001)               # EI y'' = M from the pillar, y and y' zero there
        M = -Fb * (l - x) + qb * (l - x) ** 2 / 2
        th = np.concatenate([[0.0], np.cumsum((M[1:] + M[:-1]) / 2 * np.diff(x))]) / EIb
        y = np.concatenate([[0.0], np.cumsum((th[1:] + th[:-1]) / 2 * np.diff(x))])
        shape = np.array([ref.boom_shape(l, float(v)) for v in x[::2000]])
        ok = (rel(float(y[-1]), o["y"]) < 1e-6 and float(np.max(abs(shape - y[::2000]))) < 1e-6 * abs(o["y"])
              and rel(ref.boom_shape(l, l), o["y"]) < 1e-12 and ref.boom_shape(l, 0) == 0
              and o["y1"] < 0 and o["y2"] < 0 and o["passes"] == (l <= lo_l))
        bad += not ok
    second("Boom piece: stops failing integration, shape or pass checks (of 26)", bad, 0)
    second("Boom piece: deflection over limit rises with the reach at every stop",
           float(all(r2 > r1 for r1, r2 in zip(ratios, ratios[1:]))), 1.0)

    # ------------------------------------------------ 3. gauge piece, all 10,000 problems
    # The midspan deflection of a simple span under a center force by the
    # unit-load integral, delta = 2 * integral_0^(l/2) (F x/2)(x/2)/(EI) dx,
    # done numerically once in units of F l^3/(EI).
    u = np.linspace(0.0, 0.5, 200001)
    coef = float(2 * np.sum(((u[1:] / 2) ** 2 + (u[:-1] / 2) ** 2) / 2 * np.diff(u)))
    second("Gauge piece: unit-load coefficient against 1/48", coef, 1 / 48, 1e-9)
    bad = most = 0
    worst_gap = 1.0
    for p in range(10000):
        g = ref.gauge(p)
        most = max(most, g["tries"])
        b, h, l, Fg, E = g["b"], g["h"], g["l"], g["F"], g["E"]
        I_pa = 2 * (b * (h / 2) ** 3 / 12 + b * (h / 2) * (h / 4) ** 2)      # parallel-axis theorem, two halves
        y2 = coef * Fg * l ** 3 / (E * I_pa)
        sigma = (Fg * l / 4) * (h / 2) / I_pa                                 # M c / I at midspan
        theta = Fg * l ** 2 / (16 * E * I_pa)                                 # end slope, simple span, center force
        mi, my = list(g["mistakesI"].values()), list(g["mistakesY"].values())
        clear_i = all(rel(v, g["I"]) > 3 * TOL for v in mi) and all(rel(v1, v2) > 2 * TOL for k, v1 in enumerate(mi) for v2 in mi[k + 1:])
        clear_y = (all(rel(v, g["y"]) > 3 * TOL for v in my)
                   and all(rel(v1, v2) > 2 * TOL for k, v1 in enumerate(my) for v2 in my[k + 1:])
                   and all(rel(v, g["y"] * 1000) > TOL and rel(v, g["y"] / 1000) > TOL for v in my))
        lo, hi, rd = g["y"] * 3.2 / 3.3, g["y"] * 3.2 / 2.8, g["reading"]
        if g["inside"]:
            gap = min(rd / lo - 1, 1 - rd / hi)
            shown = round(lo, 2) < round(rd, 2) < round(hi, 2)
        else:
            gap = max(rd / hi - 1, 1 - rd / lo)
            shown = not (round(lo, 2) <= round(rd, 2) <= round(hi, 2))
        worst_gap = min(worst_gap, gap)
        ok = (b in (20, 25, 30, 40) and h in (4, 5, 6, 8) and b > h > 0 and l in range(250, 501, 50) and 4 <= Fg <= 15
              and l / h >= 10                                   # slender, so shear deflection is negligible (L11)
              and 2 <= g["y"] <= 20 and 25 * g["y"] <= l and theta < 0.13
              and sigma <= 10 + 1e-9 and rel(sigma, g["stress"]) < 1e-12
              and rel(I_pa, g["I"]) < 1e-12 and rel(y2, g["y"]) < 1e-8
              and rel(g["lo"], lo) < 1e-12 and rel(g["hi"], hi) < 1e-12
              and clear_i and clear_y and gap >= 0.03 and shown
              and g["inside"] == (lo < rd < hi))
        bad += not ok
    second("Gauge piece: problems 0 to 9999 failing a check", bad, 0)
    second("Gauge piece: smallest margin of a bench reading from the band (at least 3 percent)", float(worst_gap >= 0.03), 1.0)
    second("Gauge piece: most redraws any problem needed is under 200", float(most < 200), 1.0)

    # ------------------------------------------------ 4. Node against Python
    node = shutil.which("node")
    if node is None:
        rows.append(("Week 5 pieces: JavaScript against Python", "(node not found)", "-", "-", "skipped"))
        return
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)

    def same(x, y):
        if isinstance(x, dict) and isinstance(y, dict):
            return x.keys() == y.keys() and all(same(x[k], y[k]) for k in x)
        if isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)):
            return len(x) == len(y) and all(same(a, b) for a, b in zip(x, y))
        if isinstance(x, bool) or isinstance(y, bool):
            return x is y
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            return x == y
        return x == y

    second("Gauge piece: problems where JavaScript and Python differ", sum(not same(js["gauge"][p], ref.gauge(p)) for p in range(10000)), 0)
    diff = 0
    for l, a in stops:
        k = f"{l},{a}"
        L = l + a
        diff += not same(js["overhang"][k], ref.overhang(l, a))
        diff += not same(js["shape"][k], [ref.overhang_shape(l, a, L * i / 96) for i in range(97)])
    second("Overhang piece: slider stops where JavaScript and Python differ", diff, 0)
    diff = sum(not same(js["boom"][str(l)], ref.boom(l)) for l in bstops)
    diff += sum(not same(js["boomShape"][str(l)], [ref.boom_shape(l, l * i / 60) for i in range(61)]) for l in bstops)
    second("Boom piece: slider stops where JavaScript and Python differ", diff, 0)
