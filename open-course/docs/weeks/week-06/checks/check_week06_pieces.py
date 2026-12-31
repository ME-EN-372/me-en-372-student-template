"""Checks for the Week 6 interactive pieces, slides/week06-pieces.js.

check_week06.py calls run() with its own check() and second() and its list of
rows. The checks: each piece's fixed numbers against the slide text that
states them; for all 10,000 problem numbers of the seeded thrust piece, that
the problem is sensible and elastic, that its answer is right a second way
(compatibility, an independent closed form, the rigid limit), that there is
one right answer, and that every wrong answer a hint names is clear of it;
the ball piece at every slider position against a second formula; for all
10,000 problems of the seeded ranking piece, each von Mises stress a second
way (the principal stresses as eigenvalues of the stress tensor, then
Eq. 5-12), one right order, and a ranking by the largest stress that is
always wrong; and the JavaScript (run under Node) against
week06_pieces_ref.py, to the last digit.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
from pathlib import Path

import numpy as np

import week06_pieces_ref as ref

WEEK = Path(__file__).resolve().parents[1]
PIECES = "slides/week06-pieces.js"
D15 = "slides/l15-indeterminate-pre-class.html"
D16 = "slides/l16-von-mises-pre-class.html"
LISTS = {"d": [25, 30, 35, 40], "l": [300, 350, 400, 450, 500, 550, 600],
         "dT": [10, 15, 20, 25, 30, 35, 40], "kh": [50000, 75000, 100000, 150000, 200000]}
SEP = 0.03          # every named wrong answer at least 3 percent from the right one and from each other
TOL = 0.01          # Deck.classify's default tolerance


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def clear_of_each_other(vals, pct=SEP):
    return all(rel(a, b) >= pct for i, a in enumerate(vals) for b in vals[i + 1:])


def same(x, y):
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(same(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)):
        return len(x) == len(y) and all(same(u, v) for u, v in zip(x, y))
    if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        return x == y
    return x == y


def run(check, second, rows):
    # ------------------------------------------------ fixed numbers against the slides
    given = r"\(\alpha = 12 \times 10^{-6}\) per °C, \(E = 207\) GPa. Housing, covers and bearings"
    check("Thrust piece: alpha (1e-6 per degC), as L15 states", D15, given, 12, ref.ALPHA * 1e6, 0)
    check("Thrust piece: E (GPa), as L15 states", D15, given, 207, ref.E_STEEL / 1000, 0)
    head = "α = 12 × 10<sup>−6</sup> per °C, E = 207 GPa. No preload at assembly."
    check("Thrust piece text: alpha (1e-6 per degC)", PIECES, head, 12, ref.ALPHA * 1e6, 0)
    check("Thrust piece text: E (GPa)", PIECES, head, 207, ref.E_STEEL / 1000, 0)
    ex = ref.thrust_values(40, 400, 30, 100000)
    check("Thrust piece formulas, L15 Example 1: free growth (mm)", D15, "<h2>The shaft would grow 0.144 mm", 0.144, ex["delta"], 3)
    check("Thrust piece formulas, L15 Example 1: rigid thrust (kN)", D15, "MPa and 93.6 kN on each bearing</h2>", 93.6, ex["Frig"] / 1000, 1)
    check("Thrust piece formulas, L15 Example 1: k_s (kN/mm)", D15, r"{400} = 650\ \text{kN/mm}\)", 650, ex["ks"] / 1000, 0)
    check("Thrust piece formulas, L15 Example 1: thrust (kN)", D15, "<h2>With the real housing the thrust is 12.5 kN", 12.5, ex["F"] / 1000, 1)
    check("Thrust piece formulas, L15 Q1: housing doubled (kN)", D15, r"200\,000} = 22.0\ \text{kN}", 22.0,
          ref.thrust_values(40, 400, 30, 200000)["F"] / 1000, 1)
    deep = ref.ball(11, 0)
    check("Ball piece: principal stresses at 11 km (MPa)", D16, r"\(\sigma_1 = \sigma_2 = \sigma_3 = -110.6\) MPa", -110.6, deep["s3"], 1)
    check("Ball piece: water density (kg/m^3), as L16 states", D16, r"density, \(1025\ \text{kg/m}^3\)", 1025, ref.RHO, 0)
    check("Ball piece: title, roughly 110 MPa", D16, "squeezed from every side by roughly 110 MPa", 110, deep["p"], -1)
    check("Ball piece: S_y (MPa), as L16 states", D16, r"\(S_y = 370\) MPa.</span></p></div>", 370, ref.SY, 0)
    check("Ball piece text: S_y (MPa)", PIECES, "has reached S_y = 370 MPa", 370, ref.SY, 0)
    second("Ball piece: 110.6 MPa is rho g h at 11 km, as check_week06 computes it", deep["p"], 1025 * 9.81 * 11000 / 1e6)

    # ------------------------------------------------ the ball at every slider position
    bad_ball = 0
    for h in range(23):
        for u in range(41):
            b = ref.ball(h / 2, 10 * u)
            sx, sy, sz = 10 * u - b["p"], -b["p"], -b["p"]
            # Second formula, the component form with no shear, compared as squares:
            # its terms nearly cancel, so the root of the roundoff is about 1e-6.
            q = sx * sx + sy * sy + sz * sz - sx * sy - sy * sz - sz * sx
            hyd = (b["s1"] + b["s2"] + b["s3"]) / 3
            dev = [b["s1"] - hyd, b["s2"] - hyd, b["s3"] - hyd]                          # what remains after the hydrostatic part
            vm3 = math.sqrt(1.5 * sum(x * x for x in dev))
            ok = (abs(b["vm"] * b["vm"] - q) <= 1e-12 * (sx * sx + sy * sy + sz * sz) + 1e-12 and abs(b["vm"] - vm3) < 1e-9 and abs(b["vm"] - 10 * u) < 1e-9
                  and (b["vm"] == 0) == (u == 0) and b["p"] >= 0 and b["s1"] >= b["s2"] >= b["s3"])
            bad_ball += not ok
    second("Ball piece: slider positions where sigma' is not the pull, by three formulas", bad_ball, 0)
    second("Ball piece: yielding first predicted at a 370 MPa pull (slider step 37)",
           float(ref.ball(11, 360)["vm"] < ref.SY - 1e-9 and ref.ball(11, 370)["vm"] >= ref.SY - 1e-9
                 and ref.ball(0, 370)["vm"] >= ref.SY - 1e-9), 1.0)

    # ------------------------------------------------ the thrust piece, problems 0 to 9999
    bad, most_tries, examples = 0, 0, 0
    worst_rigid_stress = 0.0
    for p in range(10000):
        s = ref.thrust(p)
        most_tries = max(most_tries, s["tries"])
        d, l, dT, kh = s["d"], s["l"], s["dT"], s["kh"]
        examples += (d, l, dT, kh) == (40, 400, 30, 100000)
        A = math.pi * d * d / 4
        ks = A * ref.E_STEEL / l
        delta = ref.ALPHA * dT * l
        F, Frig = s["F"] * 1000, s["Frig"] * 1000                                       # N
        worst_rigid_stress = max(worst_rigid_stress, -s["sigRig"])
        rigid_limit = ref.thrust_values(d, l, dT, 1e15)["F"]                            # a housing that does not give
        ok = (d in LISTS["d"] and l in LISTS["l"] and dT in LISTS["dT"] and kh in LISTS["kh"]
              and -s["sigRig"] <= 100 < ref.SY / 3                                     # elastic, well below 370 MPa
              and abs(F / ks + F / kh - delta) <= 1e-12 * delta                        # compatibility: the growth is shared
              and rel(F, Frig * kh / (ks + kh)) < 1e-12                                # an independent closed form
              and rel(Frig, ref.E_STEEL * ref.ALPHA * dT * A) < 1e-12
              and rel(rigid_limit, Frig) < 1e-9                                        # the rigid limit
              and 0 < F < Frig and abs(s["sig"]) < abs(s["sigRig"])
              and 1.0 <= s["F"] <= 60.0 and 0.03 <= s["delta"] <= 0.3
              and abs(s["stretch"] + s["squeeze"] - s["delta"]) <= 1e-12)
        # One right answer: every value a hint names is clear of it and of the
        # other named values, and of the right one times or over 1000.
        for right, named in ((s["Frig"], s["mistakesRig"]), (s["F"], s["mistakesF"])):
            vals = [right] + list(named.values()) + [right * 1000, right / 1000]
            ok = ok and clear_of_each_other(vals) and all(rel(v, right) > TOL for v in named.values())
        bad += not ok
    second("Thrust piece: problems 0 to 9999 failing a check", bad, 0)
    second("Thrust piece: problems that repeat L15 Example 1", examples, 0)
    second("Thrust piece: largest rigid-housing stress under 100 MPa (370 MPa yield)", float(worst_rigid_stress < 100), 1.0)
    second("Thrust piece: most redraws any problem needed is under 200", float(most_tries < 200), 1.0)

    # ------------------------------------------------ the ranking piece, problems 0 to 9999
    d16 = (WEEK / D16).read_text(encoding="utf-8")
    eq515 = r"\sigma' = \sqrt{\sigma_x^2 - \sigma_x \sigma_y + \sigma_y^2 + 3\tau_{xy}^2}"
    second("Ranking piece: its slide writes sigma' as the deck's Eq. (5-15) does", float(
        d16.count(eq515) >= 2 and "Eq. (5-15)</a>" in d16 and "Eq. (5-15)" in (WEEK / PIECES).read_text(encoding="utf-8")), 1.0)
    shape = {"uni": lambda q: q[0] != 0 and q[1] == 0 and q[2] == 0,          # one normal stress
             "shear": lambda q: q[0] == 0 and q[1] == 0 and q[2] > 0,         # pure shear
             "same": lambda q: q[0] >= q[1] > 0 and q[2] == 0,                # two of the same sign
             "opp": lambda q: q[0] > 0 > q[1] and q[2] == 0,                  # two of opposite sign
             "tshear": lambda q: q[0] > 0 and q[1] == 0 and q[2] > 0}         # a shaft's surface
    bad, most_tries, worst = 0, 0, 0.0
    for p in range(10000):
        R = ref.rank(p)
        most_tries = max(most_tries, R["tries"])
        ok = len(set(R["kinds"])) == 3 and all(k in shape for k in R["kinds"])
        vm2, s1_2 = [], []
        for k, q in zip(R["kinds"], R["states"]):
            ok = ok and k in shape and shape[k](q) and all(isinstance(v, int) and v % 10 == 0 and abs(v) <= 160 for v in q)
            # Second way: the principal stresses as eigenvalues of the 3 x 3 stress tensor, then Eq. (5-12).
            e3, e2, e1 = sorted(np.linalg.eigvalsh(np.array([[q[0], q[2], 0.0], [q[2], q[1], 0.0], [0.0, 0.0, 0.0]])))
            vm2.append(math.sqrt(((e1 - e2) ** 2 + (e2 - e3) ** 2 + (e3 - e1) ** 2) / 2))
            s1_2.append(e1)
        worst = max(worst, max(vm2))
        big2 = [max(abs(v) for v in q) for q in R["states"]]
        down = lambda v: sorted(range(3), key=lambda i: -v[i])                 # noqa: E731
        s1_apart = all(abs(s1_2[i] - s1_2[j]) >= 1 for i, j in ((0, 1), (0, 2), (1, 2)))
        ok = (ok and all(rel(a, b) < 1e-9 for a, b in zip(R["vm"], vm2))
              and all(abs(a - b) < 1e-9 for a, b in zip(R["s1"], s1_2))
              and clear_of_each_other(vm2, 0.08)                                # one right order, 8 percent apart
              and R["order"] == down(vm2)
              and len(set(big2)) == 3 and R["big"] == big2
              and R["bigOrder"] == down(big2) and R["bigOrder"] != R["order"]   # the largest stress misleads
              and (R["s1Order"] == down(s1_2) if s1_apart else R["s1Order"] is None))
        bad += not ok
    second("Ranking piece: problems 0 to 9999 failing a check", bad, 0)
    second("Ranking piece: largest sigma' in any problem under S_y = 370 MPa", float(worst < ref.SY), 1.0)
    second("Ranking piece: most redraws any problem needed is under 200", float(most_tries < 200), 1.0)

    # ------------------------------------------------ JavaScript against Python
    node = shutil.which("node")
    if node is None:
        rows.append(("Week 6 pieces: JavaScript against Python", "(node not found)", "-", "-", "skipped"))
        return
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)
    diff_thrust = sum(not same(js["thrust"][p], ref.thrust(p)) for p in range(10000))
    diff_rank = sum(not same(js["rank"][p], ref.rank(p)) for p in range(10000))
    diff_ball = sum(not same(js["ball"][f"{h},{u}"], ref.ball(h / 2, 10 * u)) for h in range(23) for u in range(41))
    diff_fixed = int(not same(js["example"], ref.thrust_values(40, 400, 30, 100000)))
    diff_fixed += int(not same(js["constants"], {"ALPHA": ref.ALPHA, "E_STEEL": ref.E_STEEL, "RHO": ref.RHO,
                                                  "G": ref.G, "SY": ref.SY}))
    second("Thrust piece: problems where JavaScript and Python differ", diff_thrust, 0)
    second("Ranking piece: problems where they differ", diff_rank, 0)
    second("Ball piece: slider positions where they differ", diff_ball, 0)
    second("Week 6 pieces: constants and the Example 1 values where they differ", diff_fixed, 0)
