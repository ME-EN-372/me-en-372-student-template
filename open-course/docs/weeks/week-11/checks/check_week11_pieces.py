"""Checks for the Week 11 interactive pieces, slides/week11-pieces.js.

check_week11.py calls run(check, second), with its own two functions:
check() compares a number printed on a page with the value recomputed here,
and second() records a check made a second way.

* L30 curvature slider (week11-l30-curve): the numbers it shows against the
  slide that states them; at every slider position, the neutral axis by
  numerical integration, zero net force and moment M from the stress the
  piece draws, and the large-radius limit e = h^2/(12 r_c).
* L31 your own screw (week11-l31-hold): every problem number 0 to 9999 is
  sensible, its tan(lambda) and verdict are found a second way (the lead
  angle itself, the force balance on the unwrapped thread), there is one
  right verdict, every wrong answer a hint names is clear of the right one,
  and both verdicts are common.
* For both, the JavaScript run under Node (dump_pieces.js) against
  week11_pieces_ref.py.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
from pathlib import Path

import week11_pieces_ref as ref

CHECKS = Path(__file__).resolve().parent
L30 = "slides/l30-curved-beams-pre-class.html"
L31 = "slides/l31-threads-preload-pre-class.html"
PIECES = "slides/week11-pieces.js"
TOL = 0.01          # Deck.classify's default tolerance, relative


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def simpson(fun, a, b, n=2000):
    h = (b - a) / n
    total = fun(a) + fun(b)
    for k in range(1, n):
        total += (4 if k % 2 else 2) * fun(a + k * h)
    return total * h / 3


def same(x, y, tol=1e-12):
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(same(x[k], y[k], tol) for k in x)
    if isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)):
        return len(x) == len(y) and all(same(u, v, tol) for u, v in zip(x, y))
    if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        return x == y or rel(x, y) < tol
    return x == y


def run(check, second):
    # ------------------------------------------------ L30 curvature slider
    c115, c15 = ref.curve(11.5), ref.curve(1.5)
    check("L30 piece: slide says the inner fiber reads 1.030 at r_c/h = 11.5", L30,
          "the inner fiber reads 1.030", 1.030, c115["inner"], 3)
    check("L30 piece: slide says e/h is about 0.007 at r_c/h = 11.5", L30,
          r"\(e/h\) is about 0.007", 0.007, c115["e"], 3)
    check("L30 piece feedback: the inner fiber reads 1.030 at 11.5", PIECES,
          "where the inner fiber reads 1.030", 1.030, c115["inner"], 3)
    check("L30 piece feedback: e/h about 0.007 at 11.5", PIECES,
          "to about 0.007 at 11.5", 0.007, c115["e"], 3)
    check("L30 piece: the slider starts at the worked hook, r_c/h = 1.5", L30,
          'min="1.5" max="20" step="0.5" value="1.5"', 1.5, ref.CURVE_MIN, 1)
    check("L30 piece: slide 9 gives 1.29 at the worked hook", L30,
          "The ratio falls from 1.29 at the worked hook", 1.29, c15["inner"], 2)
    check("L30 piece: the hook's e/h, 1.719 mm over 30 mm", L30, r"so \(e = 1.719\) mm",
          1.719, 30 * c15["e"], 3)
    second("L30 piece: done at the first slider step within 3 percent", ref.curve_done(), 11.5, 0)
    second("L30 piece: the step before it is still above 3 percent",
           float(ref.curve(11.0)["inner"] > 1.03), 1.0)

    bad = 0
    positions = ref.curve_positions()
    prev = None
    for k in positions:
        c = ref.curve(k)
        ri, ro = k - 0.5, k + 0.5
        rn_num = 1 / simpson(lambda r: 1 / r, ri, ro)          # r_n = A / int(dA/r), b = h = 1
        sigma = lambda r: (c["rn"] - r) / (c["e"] * r)          # sigma / M with A = 1
        net = simpson(sigma, ri, ro)                            # no net force in pure bending
        moment = simpson(lambda r: (c["rn"] - r) * sigma(r), ri, ro)   # equals M = 1
        ok = (abs(rn_num - c["rn"]) < 1e-9 * k and ri < c["rn"] < k and c["e"] > 0
              and abs(net) < 1e-6 and abs(moment - 1) < 1e-6
              and abs(c["inner"] - sigma(ri) / 6) < 1e-12 * c["inner"]
              and c["inner"] > 1 > -c["outer"] > 0
              and (prev is None or (c["e"] < prev["e"] and c["inner"] < prev["inner"])))
        bad += not ok
        prev = c
    second("L30 piece: slider positions failing a check", bad, 0)
    big = ref.curve(ref.CURVE_MAX)
    second("L30 piece: at r_c/h = 20, e approaches h^2/(12 r_c)", 12 * ref.CURVE_MAX * big["e"], 1.0, 1e-3)

    # ------------------------------------------------ L31 your own screw
    bad, most, holds, radians_ok = 0, 0, 0, 0
    for p in range(10000):
        s = ref.screw(p)
        most = max(most, s["tries"])
        d, pitch, n, f, l, dm, tan = s["d"], s["p"], s["n"], s["f"], s["l"], s["dm"], s["tan"]
        lam = math.atan2(l, math.pi * dm)                       # the lead angle itself
        F = s["F"]
        PL = F * (f * math.cos(lam) - math.sin(lam)) / (math.cos(lam) + f * math.sin(lam))
        vals = [tan] + list(s["mistakes"].values())
        named = set(s["mistakes"])
        expect = {"major", "nopi", "degrees"} | ({"half"} if n == 2 else {"twopi"}) | ({"pitch"} if n == 3 else set())
        ok = (16 <= d <= 40 and pitch in (2, 3, 4, 5, 6, 8) and 0.1 <= pitch / d <= 0.25 and n in (1, 2, 3)
              and 0.05 <= f <= 0.16 and l == n * pitch and dm == d - pitch / 2 and F == 5000
              and 0 < tan <= 0.16 and abs(math.tan(lam) - tan) < 1e-12 * tan
              and s["holds"] == (f > tan) == (s["TL"] > 0) == (PL > 0)          # one verdict, three ways
              and abs(PL * dm / 2 / 1000 - s["TL"]) < 1e-9 * max(abs(s["TL"]), 1e-3)
              and abs(f - tan) >= 0.1 * max(f, tan)                             # never a near thing
              and abs(s["margin"] - (f / tan - 1)) < 1e-12
              and named == expect
              and all(rel(v, tan) > 3 * TOL for v in s["mistakes"].values())     # hints clear of the answer
              and all(rel(v1, v2) > 3 * TOL for i, v1 in enumerate(vals) for v2 in vals[i + 1:]))
        bad += not ok
        holds += s["holds"]
        radians_ok += rel(lam, tan) <= TOL                      # lambda in radians is accepted
    second("L31 piece: problems 0 to 9999 failing a check", bad, 0)
    second("L31 piece: most redraws any problem needed is under 200", float(most < 200), 1.0)
    second("L31 piece: both verdicts common (holds in 20 to 80 percent)", float(2000 <= holds <= 8000), 1.0)
    second("L31 piece: lambda in radians is within the tolerance, so accepted", radians_ok, 10000)
    # The piece's formulas on the slide's jack: d = 25 mm, p = 5 mm, single start, f = 0.08.
    TLj = ref.lower_torque(5000, 25 - 5 / 2, 5, 0.08)
    check("L31 piece formula on the slide's jack: T_L (N m)", L31, r"Lowering takes \(T_L = 0.52\) N·m",
          0.52, TLj, 2)
    check("L31 piece formula on the slide's jack: tan(lambda)", L31, r"\dfrac{5}{\pi(22.5)} = 0.0707\)",
          0.0707, 5 / (math.pi * (25 - 5 / 2)), 4)

    # ------------------------------------------------ JavaScript against Python
    node = shutil.which("node")
    if node is None:
        second("Week 11 pieces: node not found, JavaScript not compared", 1.0, 0.0)
        return
    js = json.loads(subprocess.run([node, str(CHECKS / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)
    diff_screw = sum(not same(js["screw"][p], ref.screw(p)) for p in range(10000))
    # Math.log and the C library's log may differ in the last bit, and e is a
    # difference of close numbers, so the slider values agree to 1e-9.
    diff_curve = sum(not same(j, ref.curve(k), 1e-9) for j, k in zip(js["curve"], positions))
    diff_curve += len(js["curve"]) != len(positions)
    second("L31 piece: problems where JavaScript and Python differ", diff_screw, 0)
    second("L30 piece: slider positions where they differ", diff_curve, 0)
    second("L30 piece: same done position in both", js["curveDone"], ref.curve_done(), 0)
    check("L31 piece, in JavaScript, on the slide's jack: T_L (N m)", L31, r"Lowering takes \(T_L = 0.52\) N·m",
          0.52, js["jack"]["TL"], 2)
    second("L31 piece: the slide's jack T_L in JavaScript and Python", js["jack"]["TL"], TLj, 1e-12)
