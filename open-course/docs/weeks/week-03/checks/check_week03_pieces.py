"""Checks for the Week 3 interactive pieces, slides/week03-pieces.js.

check_week03.py calls run(check, second) at its end, so these rows join its
report. First each piece's fixed numbers against the slide that states them,
and the L6 stringer's two checks at every slider position; then every
problem number, 0 to 9999, of the seeded bar piece: the problem
is sensible, its stress is right a second way (Mc/I, and the stress
integrated over the section returns the moment), the face in tension
follows from the sign of the moment found by statics, exactly one answer is
accepted, every wrong answer a hint names is clear of the right one and of
each other, and the JavaScript (run under Node) gives the same numbers as
week03_pieces_ref.py.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
from pathlib import Path

import numpy as np

import week03_pieces_ref as ref

WEEK = Path(__file__).resolve().parents[1]
DECK = "slides/l5-bending-stress-pre-class.html"
D6 = "slides/l6-transverse-shear-pre-class.html"
PIECES = "slides/week03-pieces.js"
TOL = 0.01          # Deck.classify's default tolerance


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def tension_face(held: str, F: float = 1.0, L: float = 1.0) -> str:
    """The face in tension from statics: the sign of M at the critical
    section (Shigley's convention, M > 0 sags), then sigma = -My/I at the
    top fiber, y = +c."""
    if held == "cantilever":            # clamped at x = 0, F down at the tip x = L
        M = -F * L                      # at the clamp: the tip piece's moment balance
    else:                               # two supports, F down at midspan
        M = (F / 2) * (L / 2)           # the left half as a free body
    sigma_top = -M                      # -My/I at y = +c, with c/I > 0
    return "top" if sigma_top > 0 else "bottom"


def run(check, second):
    # ------------------------------------------------ fixed numbers: the ruler
    r = ref.ruler(30, 3)
    check("Ruler piece: Z flat, 30 by 3 mm (mm^3)", DECK, r"Flat, \(Z = 30(3)^2/6 = 45\ \text{mm}^3\)", 45, r["flat"], 0)
    check("Ruler piece: Z on edge (mm^3)", DECK, r"on edge, \(Z = 3(30)^2/6 = 450\ \text{mm}^3\)", 450, r["edge"], 0)
    check("Ruler piece: stress ratio, as the slide's answer", DECK, "Ten times. Flat,", 10, r["ratio"], 0)
    check("Ruler piece: I ratio, as the slide's card", DECK, r"grows by \((30/3)^2 = 100\)", 100, r["Iratio"], 0)
    check("Ruler piece feedback: Z flat (mm^3)", PIECES, "Z is 45 mm³ flat and 450 mm³ on edge", 45, r["flat"], 0)
    check("Ruler piece feedback: Z on edge (mm^3)", PIECES, "Z is 45 mm³ flat and 450 mm³ on edge", 450, r["edge"], 0)
    check("Ruler piece: the width slider starts at the deck's 30 mm", PIECES, "st.w || 30", 30, 30, 0)
    check("Ruler piece: the thickness slider starts at the deck's 3 mm", PIECES, "st.t || 3", 3, 3, 0)
    choices = [1, 3, 10, 100]
    second("Ruler piece: one choice within 1 percent of the ratio", sum(1 for c in choices if rel(c, r["ratio"]) < TOL), 1)
    grid = [(w, t / 2) for w in range(20, 41) for t in range(2, 11)]
    second("Ruler piece: on edge over flat is w/t at every slider position",
           max(rel(ref.ruler(w, t)["ratio"], w / t) for w, t in grid), 0.0, 1e-12)
    second("Ruler piece: the I ratio is the square of the Z ratio at every position",
           max(rel(ref.ruler(w, t)["Iratio"], ref.ruler(w, t)["ratio"] ** 2) for w, t in grid), 0.0, 1e-12)
    second("Ruler piece: on edge is never weaker than flat on the sliders",
           float(all(ref.ruler(w, t)["ratio"] >= 4 for w, t in grid)), 1.0)

    # ------------------------------------------------ the L6 stringer
    S = ref.STRINGER
    card = "45 mm wide and 95 mm deep, spans 900 mm between the rack beams"
    check("Stringer piece: width, as the slide's card (mm)", D6, card, 45, S["b"], 0)
    check("Stringer piece: depth, as the slide's card (mm)", D6, card, 95, S["h"], 0)
    check("Stringer piece: span, as the slide's card (mm)", D6, card, 900, S["L"], 0)
    allow = "allows 8.0 MPa in bending and 0.75 MPa in shear along the grain"
    check("Stringer piece: bending allowable, as the card (MPa)", D6, allow, 8.0, S["sAllow"], 1)
    check("Stringer piece: shear allowable, as the card (MPa)", D6, allow, 0.75, S["tAllow"], 2)
    check("Stringer piece: the slider starts at the card's skids (mm)", D6, "each 150 mm from a rack beam", 150, S["e0"], 0)
    check("Stringer piece: F from the crate, as the deck works it (N)", D6,
          r"\(F = (1200)(9.81)/6 = 1962\ \text{N}\)", 1962, 1200 * 9.81 / 6, 0)
    check("Stringer piece: the piece's P is the deck's (N)", PIECES, "P: 1962,", 1962, S["P"], 0)
    check("Stringer piece: the constants in the script", PIECES,
          "var STRINGER = { b: 45, h: 95, L: 900, P: 1962, sAllow: 8, tAllow: 0.75, eMin: 50, eMax: 400, eStep: 10, e0: 150 };",
          150, S["e0"], 0)
    s0 = ref.stringer(S["e0"])
    check("Stringer piece at 150 mm: shear, as the slide's answer (percent)", D6, "Shear: 92 percent of its allowable", 92, s0["ps"], 0)
    check("Stringer piece at 150 mm: bending, as the slide's answer (percent)", D6, "against 54 percent for bending", 54, s0["pb"], 0)
    check("Stringer piece: its verdict text is for the card's 150 mm", PIECES, "while M = Fa is small at 150 mm.", 150, S["e0"], 0)
    Z, A = S["b"] * S["h"] ** 2 / 6, S["b"] * S["h"]
    e_eq = 3 * Z * S["sAllow"] / (2 * A * S["tAllow"])
    check("Stringer piece: the checks are equal where the worked slide says (mm)", D6,
          r"(2A\tau_{\text{allow}}) = 253\) mm from the supports", 253, e_eq, 0)
    es = list(range(S["eMin"], S["eMax"] + 1, S["eStep"]))
    I, c = S["b"] * S["h"] ** 3 / 12, S["h"] / 2
    worst = 0.0
    for e in es:
        r_ = ref.stringer(e)
        R = (S["P"] + S["P"]) / 2                       # each rack beam's reaction, by symmetry
        V = R                                           # a cut between a rack beam and its skid
        M = R * e                                       # the area under V out to the skid
        Q = S["b"] * (S["h"] / 2) * (S["h"] / 4)        # the half above the neutral axis
        worst = max(worst, rel(r_["M"], M), rel(r_["sigma"], M * c / I), rel(r_["tau"], V * Q / (I * S["b"])))
    second("Stringer piece: M, Mc/I and VQ/(Ib) from statics, worst relative difference", worst, 0.0, 1e-12)
    flips = [e for e, f in zip(es[1:], es) if ref.stringer(e)["shear"] != ref.stringer(f)["shear"]]
    second("Stringer piece: the verdict changes once along the slider", len(flips), 1)
    second("Stringer piece: and between the positions either side of 253 mm",
           float(flips[0] - S["eStep"] < e_eq < flips[0]), 1.0)
    second("Stringer piece: positions where the rounded percents tie or disagree with the verdict",
           sum(1 for e in es if (lambda r_: r_["pb"] == r_["ps"] or (r_["ps"] > r_["pb"]) != r_["shear"])(ref.stringer(e))), 0)
    second("Stringer piece: the skids stay apart, inside the span", float(S["eMin"] > 0 and S["eMax"] < S["L"] / 2), 1.0)
    src = (WEEK / PIECES).read_text(encoding="utf-8")
    src = src[src.index('Deck.piece("week03-l6-stringer"'):]
    second("Stringer piece: stresses in MPa it shows (the worked slide asks for them)", src.count("MPa"), 0)

    # ------------------------------------------------ every problem number: the bar
    bad, most_tries = 0, 0
    for p in range(10000):
        b_ = ref.bar(p)
        most_tries = max(most_tries, b_["tries"])
        b, h, M, s, mk = b_["b"], b_["h"], b_["M"], b_["sigma"], b_["mistakes"]
        I = b * h ** 3 / 12
        s2 = M * 1000 * (h / 2) / I                                         # Mc/I
        y = (np.arange(4000) + 0.5) / 4000 * h - h / 2                      # strips across the depth
        M_back = float(np.sum(s * (y / (h / 2)) * y * b * (h / 4000)))      # the linear stress's moment, N mm
        vals = list(mk.values())
        ok = (10 <= b <= 60 and 20 <= h <= 120 and 100 <= M <= 4000 and b % 5 == 0 and h % 5 == 0 and M % 50 == 0
              and 20 <= s <= 200 and rel(s, s2) < 1e-12 and rel(M_back, M * 1000) < 1e-6
              and b_["tension"] == tension_face(b_["held"])
              and ref.classify(round(s, 1), s, mk) == "ok"                    # the rounded answer is accepted
              and ref.classify(float(f"{s:.3g}"), s, mk) == "ok"
              and all(ref.classify(v, s, mk) == k for k, v in mk.items())    # each named mistake gets its hint
              and all(rel(v, s) > 2 * TOL for v in vals)
              and all(rel(a, c) > 2 * TOL for i, a in enumerate(vals) for c in vals[i + 1:]))
        bad += not ok
    second("Bar piece: problems 0 to 9999 failing a check", bad, 0)
    second("Bar piece: most redraws any problem needed is under 200", float(most_tries < 200), 1.0)
    second("Bar piece: both ways of holding the bar occur",
           float({ref.bar(p)["held"] for p in range(200)} == {"cantilever", "simple"}), 1.0)

    node = shutil.which("node")
    if node is None:
        second("JavaScript against Python: node not found", 1, 0)
        return
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)
    diff = sum(not (js["bar"][p] == ref.bar(p)) for p in range(10000))     # exact, to the last digit
    second("Bar piece: problems where JavaScript and Python differ", diff, 0)
    diff = sum(not (js["ruler"][f"{w}x{t:g}"] == ref.ruler(w, t)) for w, t in grid)
    second("Ruler piece: slider positions where they differ", diff, 0)
    diff = sum(not (js["stringer"][str(e)] == ref.stringer(e)) for e in es)
    second("Stringer piece: slider positions where they differ", diff + (len(js["stringer"]) != len(es)), 0)
