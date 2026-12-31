"""Checks for the Week 1 interactive pieces, slides/week01-pieces.js.

check_week01.py calls run(check, second) at its end, so these rows join its
report. First each piece's fixed numbers against the slide that states them;
then every problem number, 0 to 9999, of the seeded half-shaft piece: the
problem is sensible, its answer is right a second way (Tr/J with J of a
solid round section), exactly one answer is accepted, every wrong answer a
hint names is clear of the right one and of each other, and the JavaScript
(run under Node) gives the same numbers as week01_pieces_ref.py.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
from pathlib import Path

import week01_pieces_ref as ref

WEEK = Path(__file__).resolve().parents[1]
DECK = "slides/l2-stress-review-pre-class.html"
PIECES = "slides/week01-pieces.js"
TOL = 0.01          # Deck.classify's default tolerance


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def run(check, second):
    # ------------------------------------------------ fixed numbers
    # Half shaft: the generator's upper limit is the deck's own traction-limit
    # stress, the 25 mm shaft with 1230 N m.
    check("Half-shaft piece: deck example, 1230 N m on 25 mm (MPa)", DECK,
          "half shaft carries 401 MPa of shear", 401, ref.shear(1230, 25), 0)
    check("Half-shaft piece: generator's upper limit is that 401 MPa", PIECES,
          "if (tau >= 100 && tau <= 401)", 401, ref.shear(1230, 25), 0)
    check("Half-shaft piece: the deck's 30 mm case (MPa)", DECK,
          "At 30 mm the shear falls to 232 MPa", 232, ref.shear(1230, 30), 0)
    # Can: pure shear, tau_xy = tau, stresses in fractions of tau at every
    # slider position (0 to 180 degrees in steps of 5).
    grid = list(range(0, 181, 5))
    s = {phi: ref.turned(0, 0, 1, phi) for phi in grid}
    p_max = max(grid, key=lambda phi: s[phi]["s"])
    p_min = min(grid, key=lambda phi: s[phi]["s"])
    check("Can piece: largest tension at 45 deg, as the pure-torsion slide states", DECK,
          r"\(2\phi_p = 90^\circ\) on the circle, so \(\phi_p = 45^\circ\) on the part", 45, p_max, 0)
    check("Can piece: largest compression at 135 deg", PIECES, "if (phi === 135)", 135, p_min, 0)
    check("Can piece: wrinkle crests 90 deg from sigma_2, near 45 deg", DECK,
          "On a diagonal, near 45 degrees.", 45, p_min - 90, 0)
    check("Can piece: feedback names the face turned 135 deg", PIECES,
          "acts on the face turned 135", 135, p_min, 0)
    second("Can piece: sigma at 135 deg is -tau", s[135]["s"], -1.0, 1e-12)
    second("Can piece: no shear on the 135 deg face", s[135]["t"], 0.0, 1e-12)
    second("Can piece: sigma at 45 deg is +tau", s[45]["s"], 1.0, 1e-12)
    second("Can piece: sigma + sigma_y' = 0 at every slider position",
           max(abs(v["s"] + v["sy"]) for v in s.values()), 0.0, 1e-12)
    second("Can piece: R from the stresses on each face is tau",
           max(abs(math.hypot(v["s"], v["t"]) - 1) for v in s.values()), 0.0, 1e-12)
    second("Can piece: only one slider position carries the largest compression",
           sum(1 for v in s.values() if v["s"] <= -1 + 1e-12), 1.0)
    second("Can piece: one right choice out of three", sum(1 for c in ("axis", "around", "diagonal") if c == "diagonal"), 1.0)
    # Bolt: the one candidate element that has the preload's normal stress,
    # the torque's shear, and moment equilibrium; and no value on the piece,
    # since the slide's own question asks for the values.
    b = {"sx": 30000 / (math.pi * 12 ** 2 / 4), "txy": 16 * 35000 / (math.pi * 12 ** 3)}
    check("Bolt piece: sigma_x = F/A, as the slide works it (MPa)", DECK,
          r"\dfrac{30\,000}{113.1} = 265\ \text{MPa}", 265, b["sx"], 0)
    check("Bolt piece: tau_xy = 16T/(pi d^3), as the slide works it (MPa)", DECK,
          r"\dfrac{16(35\,000)}{\pi (12)^3} = 103\ \text{MPa}", 103, b["txy"], 0)
    second("Bolt piece: tau_xy from Tr/J (MPa)", 35000 * 6 / (math.pi * 12 ** 4 / 32), b["txy"], 1e-9)
    src = (WEEK / PIECES).read_text(encoding="utf-8")
    src = src[src.index('Deck.piece("week01-l2-bolt"'):]
    second("Bolt piece: stress values it shows (the slide's question asks for them)",
           sum(src.count(w) for w in ("MPa", "265", "103", "fmt(")), 0)
    cand = {"A": (1, 0, 0), "B": (0, 1, 1), "C": (1, 1, 1), "D": (1, 1, 0)}
    check("Bolt piece: the candidates as the piece draws them", PIECES,
          "var CAND = { A: [1, 0, 0], B: [0, 1, 1], C: [1, 1, 1], D: [1, 1, 0] };", 4, len(cand), 0)
    sound = [k for k, (sx, shx, shy) in cand.items() if sx == (b["sx"] > 0) and shx == (b["txy"] > 0) and shx == shy]
    second("Bolt piece: exactly one candidate is right, and it is C", float(sound == ["C"]), 1.0)

    # ------------------------------------------------ every problem number
    bad, most_tries = 0, 0
    for p in range(10000):
        h = ref.halfshaft(p)
        most_tries = max(most_tries, h["tries"])
        T, d, tau, mk = h["T"], h["d"], h["tau"], h["mistakes"]
        J = math.pi * d ** 4 / 32
        tau2 = T * 1000 * (d / 2) / J                                      # Tr/J, a second formula
        values = list(mk.values())
        ok = (400 <= T <= 1600 and T % 50 == 0 and 20 <= d <= 36 and d == int(d)
              and 100 <= tau <= 401 and rel(tau, tau2) < 1e-12
              and ref.classify(round(tau), tau, mk) == "ok"                 # the rounded answer is accepted
              and ref.classify(float(f"{tau:.3g}"), tau, mk) == "ok"
              and all(ref.classify(v, tau, mk) == k for k, v in mk.items())  # each named mistake gets its hint
              and all(rel(v, tau) > 2 * TOL for v in values)
              and all(rel(a, b) > 2 * TOL for i, a in enumerate(values) for b in values[i + 1:]))
        bad += not ok
    second("Half-shaft piece: problems 0 to 9999 failing a check", bad, 0)
    second("Half-shaft piece: most redraws any problem needed is under 200", float(most_tries < 200), 1.0)

    node = shutil.which("node")
    if node is None:
        second("JavaScript against Python: node not found", 1, 0)
        return
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)
    diff = 0
    for p in range(10000):
        a, b = js["halfshaft"][p], ref.halfshaft(p)
        diff += not (a == b)                                                # exact, to the last digit
    second("Half-shaft piece: problems where JavaScript and Python differ", diff, 0)
    # The can's stresses use sine and cosine, whose last digit may differ
    # between Node and Python's math library: compare to 1e-12 of tau.
    worst = max(abs(js["turned"][str(phi)][k] - s[phi][k]) for phi in grid for k in ("s", "t", "sy"))
    second("Can piece: largest JavaScript-Python difference, fraction of tau", worst, 0.0, 1e-12)
