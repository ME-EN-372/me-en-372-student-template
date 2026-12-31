"""Checks for the Week 10 interactive pieces (slides/week10-pieces.js).

check_week10.py calls run(check, second) with its own helpers, so these rows
appear in its report. Covered: the can piece's fixed numbers against the
slide that states them, and its every slider setting; for each of the 10,000
problem numbers of the seeded steam-line piece, that the problem is sensible,
that its answers come out a second way (equilibrium of both free-body cuts,
and the thick-wall bore stress as a limiting case), that there is exactly one
right answer, that every wrong answer a hint names is clear of it, and that
Node's numbers equal Python's.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
from pathlib import Path

import week10_pieces_ref as ref

WEEK = Path(__file__).resolve().parents[1]
D27 = "slides/l27-pressure-vessels-pre-class.html"
PIECES = "slides/week10-pieces.js"
TOL = 0.01                    # Deck.classify's default tolerance, relative


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def same(x, y):
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(same(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)):
        return len(x) == len(y) and all(same(u, v) for u, v in zip(x, y))
    if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        return x == y
    return x == y


def run(check, second):
    # ------------------------------------------------ the can (slide 6)
    c = ref.can(300, 10)
    check("Can piece: start pressure (MPa)", D27, r"\(p \approx 0.30\) MPa", 0.30, c["p"], 2)
    check("Can piece: start pressure (psi)", D27, "(about 44 psi)", 44, c["psi"], 0)
    check("Can piece: inside diameter (mm)", D27, r"\(d_i = 66\) mm", 66, ref.CAN_D, 0)
    check("Can piece: start wall (mm)", D27, r"\(t = 0.10\) mm", 0.10, c["t"], 2)
    check("Can piece: hoop stress at the slide's can (MPa)", D27, r"{2(0.10)} = 99\ \text{MPa}", 99, c["st"], 0)
    check("Can piece: longitudinal stress (MPa)", D27, r"{4t} = 49.5\ \text{MPa}", 49.5, c["sl"], 1)
    check("Can piece: d_i/t", D27, r"because \(d_i/t = 660\)", 660, c["dt"], 0)
    check("Can piece question: psi", PIECES, "At about 44 psi", 44, c["psi"], 0)
    check("Can piece feedback: hoop stress (MPa)", PIECES, "The slide's can gives 99 MPa", 99, c["st"], 0)
    check("Can piece feedback: pressure (MPa)", PIECES, "a pressure of only 0.30 MPa", 0.30, c["p"], 2)
    check("Can piece feedback: d_i/t", PIECES, "multiplied by d_i/t = 660", 660, c["dt"], 0)
    second("Can piece: hoop stress from the lengthwise cut, p d l = 2 sigma_t t l (MPa)",
           0.30 * 66 * 1.0 / (2 * 0.10 * 1.0), c["st"], 1e-9)
    second("Can piece: longitudinal stress from the end cap, p pi d^2/4 = sigma_l pi d t (MPa)",
           0.30 * math.pi * 66 ** 2 / 4 / (math.pi * 66 * 0.10), c["sl"], 1e-9)
    bad = 0
    for pk in range(100, 601, 10):
        for th in range(10, 31):
            s = ref.can(pk, th)
            p_mpa, t_mm = pk / 1000, th / 100
            bad += not (0 < s["sl"] < s["st"] <= 2 * 99 + 1e-9                      # at most twice the slide's can
                        and s["sl"] == s["st"] / 2
                        and abs(p_mpa * ref.CAN_D - 2 * s["st"] * t_mm) < 1e-9        # lengthwise cut
                        and s["dt"] / 2 >= 10)                                       # r_i/t >= 10: thin
    second("Can piece: slider settings failing a check", bad, 0)

    # ------------------------------------------------ the steam line (new slide 9)
    check("Pipe piece: 1 bar = 0.1 MPa, as slide 2 converts 36 bar", D27, "A 36 bar (3.6 MPa) steam line", 3.6, 36 / 10, 1)
    check("Pipe piece: the conversion in its answer", D27, "(1 bar = 0.1 MPa)", 0.1, 3.6 / 36, 1)
    check("Pipe piece hint: the conversion", PIECES, "1 bar is 0.1 MPa, so convert", 0.1, 3.6 / 36, 1)
    check("Pipe piece: the thin-wall rule it keeps to", D27, "use it when r/t is greater than or equal to 10", 10, 10, 0)
    bad = 0
    most_tries = 0
    min_rt = 1e9
    for n in range(10000):
        q = ref.pipe(n)
        most_tries = max(most_tries, q["tries"])
        d, t, bar, st, sl = q["d"], q["t"], q["bar"], q["st"], q["sl"]
        p = bar / 10                                                     # MPa
        ri, ro = d / 2, d / 2 + t
        lame_bore = p * (ro ** 2 + ri ** 2) / (ro ** 2 - ri ** 2)        # thick-wall hoop stress at the bore
        min_rt = min(min_rt, q["rt"])
        wrong = list(q["mistakesT"].values()) + [1000 * st, st / 1000]  # the last two get the units hint
        ok = (d in ref.D_MM and t in ref.T_MM and bar in ref.P_BAR and q["seam"] in ("long", "girth")
              and 10 <= q["rt"] <= 24 and 0 < sl < st <= 150                 # thin; well below the 345 MPa steel of Example 1
              and abs(p * d * 1.0 - 2 * st * t * 1.0) < 1e-9 * st * t          # lengthwise cut: p d l = 2 sigma_t t l
              and rel(p * math.pi * d ** 2 / 4, sl * math.pi * d * t) < 1e-12  # end cap: p pi d^2/4 = sigma_l pi d t
              and 0 < (lame_bore - st) / lame_bore <= 0.050                   # average: at most 5.0 percent low
              and abs(q["mistakesT"]["peak"] - lame_bore) / lame_bore <= 0.003  # mean diameter: within 0.3 percent
              and q["seamStress"] == (st if q["seam"] == "long" else sl)
              and all(rel(v, st) > 1.5 * TOL for v in wrong)                  # every hinted wrong answer clear of the right one
              and all(rel(a, b) > 2 * TOL for i, a in enumerate(wrong) for b in wrong[i + 1:])   # and of each other
              and rel(q["mistakesSeam"]["other"], q["seamStress"]) > 1.5 * TOL)
        bad += not ok
    second("Pipe piece: problems 0 to 9999 failing a check", bad, 0)
    second("Pipe piece: smallest r_i/t over all problems is at least 10", float(min_rt >= 10), 1.0)
    second("Pipe piece: most redraws any problem needed is under 200", float(most_tries < 200), 1.0)

    # ------------------------------------------------ JavaScript against Python
    node = shutil.which("node")
    if node is None:
        second("Week 10 pieces: node not found, so JavaScript was not compared", 1, 0)
        return
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)
    diff = sum(not same(js["pipe"][n], ref.pipe(n)) for n in range(10000))
    second("Pipe piece: problems where JavaScript and Python differ", diff, 0)
    diff = sum(not same(js["can"][f"{pk}/{th}"], ref.can(pk, th)) for pk in range(100, 601, 10) for th in range(10, 31))
    diff += len(js["can"]) != 51 * 21
    second("Can piece: slider settings where JavaScript and Python differ", diff, 0)
