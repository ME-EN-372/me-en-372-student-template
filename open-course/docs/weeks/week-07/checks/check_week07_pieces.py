"""Checks for the Week 7 interactive pieces (slides/week07-pieces.js).

check_week07.py calls check_pieces(check, second, rows) with its own check
and second functions, so these rows join its report. They check each piece's
fixed numbers against the slide text that states them, then every problem
number 0 to 9999 of the seeded piece: sensible, right a second way, exactly
one right answer, every wrong answer a hint names clear of the right one,
and the JavaScript (run under Node) equal to week07_pieces_ref.py.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
from pathlib import Path

import week07_pieces_ref as ref

WEEK = Path(__file__).resolve().parents[1]
D17 = "slides/l17-ductile-failure-pre-class.html"
D18 = "slides/l18-brittle-failure-pre-class.html"
D19 = "slides/l19-choosing-a-theory-pre-class.html"
PIECES = "slides/week07-pieces.js"
TOL = 0.01          # Deck.classify's default tolerance, relative


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def near(a, b, r):
    return abs(a - b) <= r * max(abs(a), abs(b), 1e-12)


def classify(answer, right, mistakes, tol=TOL, close=0.05):
    """deck.js's Deck.classify, returning the kind of answer it recognizes."""
    if near(answer, right, tol):
        return "ok"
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


def sig3(v):
    """A value rounded as a student would type it, to three significant figures."""
    return float(f"{v:.3g}")


def same(x, y):
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(same(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)):
        return len(x) == len(y) and all(same(u, v) for u, v in zip(x, y))
    if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        return x == y or rel(x, y) < 1e-12
    return x == y


def check_pieces(check, second, rows):
    # ------------------------------------------------ L17: your own stress state
    # Its yield strengths are values the Week 7 decks state, and the JavaScript draws the same list.
    stated = {260: (D17, r"Plate steel: \(S_y = 260\) MPa (supplied value)"),
              300: (D17, r"<h2>Q: With \(S_y = 300\) MPa, what factor of safety"),
              370: (D19, r"and \(S_y = 370\) MPa.</p></div>")}
    for Sy in ref.SY:
        page, text = stated[Sy]
        check(f"State piece: S_y = {Sy} MPa is a deck's value", page, text, Sy, Sy, 0)
    check("State piece: the JavaScript draws S_y from the same list", PIECES,
          "var Sy = pick(r, [" + ", ".join(str(v) for v in ref.SY) + "]);", len(ref.SY), 3, 0)
    # The static fallback is the receiver's Mohr diagram; its alt text states the receiver's stresses.
    p, d_i, t = 1.2, 400.0, 3.0
    s_t, s_l = p * d_i / (2 * t), p * d_i / (4 * t)
    alt = "principal stresses 80, 40 and 0 MPa; the largest circle, through 0 and 80, has a radius of 40 MPa"
    check("State piece fallback: hoop stress (MPa)", D17, alt, 80, s_t, 0)
    check("State piece fallback: axial stress (MPa)", D17, alt, 40, s_l, 0)
    check("State piece fallback: largest radius (MPa)", D17, alt, 40, (s_t - 0) / 2, 0)

    bad, kinds, most_tries = 0, set(), 0
    for p_ in range(10000):
        s = ref.state(p_)
        most_tries = max(most_tries, s["tries"])
        Sy, sA, sB, kind = s["Sy"], s["sA"], s["sB"], s["kind"]
        kinds.add(kind)
        s1, s2, s3 = s["s1"], s["s2"], s["s3"]
        # Sensible: the stated ranges, the ordering, the sign pattern of its kind, and elastic,
        # with both theories inside their limits.
        sign_ok = {"same": sA > sB > 0, "mixed": sA > 0 > sB, "comp": 0 > sA > sB}[kind]
        ok = (Sy in ref.SY and all(20 <= abs(v) <= 300 and v % 10 == 0 for v in (sA, sB)) and sign_ok
              and s1 >= s2 >= s3 and sorted([s1, s2, s3]) == sorted([sA, sB, 0])
              and 1.2 <= s["nT"] <= 6 and s1 - s3 < Sy and s["vm"] < Sy)
        # Right a second way. MSS: the largest of the three Mohr's circle radii, and the hexagon's
        # three formulas. DE: the von Mises stress from all three principal stresses.
        tau_max = max(abs(s1 - s2), abs(s2 - s3), abs(s1 - s3)) / 2
        hexagon = {"same": Sy / sA, "mixed": Sy / (sA - sB), "comp": -Sy / sB}[kind]
        vm3 = math.sqrt(((s1 - s2) ** 2 + (s2 - s3) ** 2 + (s3 - s1) ** 2) / 2)
        ratio = s["nD"] / s["nT"]
        ok = ok and (abs((Sy / 2) / tau_max - s["nT"]) < 1e-12 and abs(hexagon - s["nT"]) < 1e-12
                     and abs(vm3 - s["vm"]) < 1e-9 and abs(Sy / vm3 - s["nD"]) < 1e-12
                     and 1.0 <= ratio <= 2 / math.sqrt(3) + 1e-12)
        # Exactly one right answer: the right value, and the right value as typed to three
        # significant figures, are accepted; each named wrong answer, exact or typed to three
        # figures, gets its own hint, and is clear of the right one by more than the tolerance.
        for right, mistakes in ((s["nT"], s["mistakesT"]), (s["nD"], s["mistakesD"])):
            ms = list(mistakes.items())
            ok = ok and classify(right, right, ms) == "ok" and classify(sig3(right), right, ms) == "ok"
            for k, v in ms:
                ok = ok and rel(v, right) > 3 * TOL and classify(v, right, ms) == k and classify(sig3(v), right, ms) == k
        # The wrong answers are what each slip gives.
        mT, mD = s["mistakesT"], s["mistakesD"]
        ok = ok and abs(mT["tauSy"] - Sy / tau_max) < 1e-12 and abs(mT["half"] - (Sy / 2) / (s1 - s3)) < 1e-12
        if kind == "mixed":
            ok = ok and "inplane" not in mT and abs(mT["noB"] - Sy / max(sA, -sB)) < 1e-12
        else:
            ok = ok and "noB" not in mT and abs(mT["inplane"] - Sy / abs(sA - sB)) < 1e-12
        bad += not ok
    second("State piece: problems 0 to 9999 failing a check", bad, 0)
    second("State piece: all three sign patterns occur", len(kinds), 3)
    second("State piece: most redraws any problem needed is under 200", float(most_tries < 200), 1.0)

    # ------------------------------------------------ L18: which way up
    TB = ref.TB
    down, up = ref.tbeam("down", 0.0), ref.tbeam("up", 0.0)
    check("T-beam piece: S_ut (MPa)", D18, r"Class 30 iron: \(S_{ut} = 214\) MPa, \(S_{uc} = 752\) MPa.</p></div>", 214, TB["Sut"], 0)
    check("T-beam piece: S_uc (MPa)", D18, r"Class 30 iron: \(S_{ut} = 214\) MPa, \(S_{uc} = 752\) MPa.</p></div>", 752, TB["Suc"], 0)
    check("T-beam piece: I (1e5 mm^4)", D18, r"\(I = 3.55 \times 10^5\ \text{mm}^4\), neutral axis 18.6 mm", 3.55, TB["I"] / 1e5, 2)
    check("T-beam piece: flange down, c (mm)", D18, r"<p>Flange down, \(c = 18.6\) mm: \(M = 4.07\) kN m.</p>", 18.6, down["cT"], 1)
    check("T-beam piece: flange down, M at S_ut (kN m)", D18, r"<p>Flange down, \(c = 18.6\) mm: \(M = 4.07\) kN m.</p>", 4.07, down["Mfrac"], 2)
    check("T-beam piece: stem down, c (mm)", D18, r"<p>Stem down, \(c = 41.4\) mm: \(M = 1.83\) kN m.</p>", 41.4, up["cT"], 1)
    check("T-beam piece: stem down, M at S_ut (kN m)", D18, r"<p>Stem down, \(c = 41.4\) mm: \(M = 1.83\) kN m.</p>", 1.83, up["Mfrac"], 2)
    check("T-beam piece: capacity ratio", D18, "Flange on the tension side, for 2.2 times the capacity.", 2.2, down["Mfrac"] / up["Mfrac"], 1)
    check("T-beam piece: compression face at most (MPa)", D18, "either way, at most 475 MPa.", 475, max(down["sCfrac"], up["sCfrac"]), 0)
    check("T-beam piece text: S_ut (MPa)", PIECES, "reached S_ut = 214 MPa at M", 214, TB["Sut"], 0)
    check("T-beam piece text: S_uc (MPa)", PIECES, "far below S_uc = 752 MPa", 752, TB["Suc"], 0)
    check("T-beam piece label: S_ut (MPa)", PIECES, '[[TB.Sut, RED, "S", "ut", " = 214"', 214, TB["Sut"], 0)
    check("T-beam piece label: -S_uc (MPa)", PIECES, '[-TB.Suc, BLUE, "−S", "uc", " = −752"', -752, -TB["Suc"], 0)
    # A second way: I about the flange face by the parallel-axis theorem, and the bending stress
    # integrated over the section, which must carry no net force and the applied moment.
    bf, tf, ts, hs, yb = TB["bf"], TB["tf"], TB["ts"], TB["hs"], TB["ybar"]
    I_face = bf * tf ** 3 / 3 + ts * hs ** 3 / 12 + ts * hs * (tf + hs / 2) ** 2
    second("T-beam piece: I by the parallel-axis theorem about the flange face (mm^4)",
           I_face - (bf * tf + ts * hs) * yb ** 2, TB["I"], 1e-6)
    bad = 0
    for o in ("down", "up"):
        for k in range(101):
            m = ref.tbeam(o, k / 20)
            Mc = min(m["M"], m["Mfrac"]) * 1e6                           # N mm
            n = 6000                                                    # the flange ends on a cell edge
            force = moment = 0.0
            for i in range(n):                                          # midpoints through the depth, from the flange face
                y = (i + 0.5) * (tf + hs) / n
                width = bf if y < tf else ts
                z = y - yb                                              # distance from the neutral axis toward the stem
                sigma = Mc * z / TB["I"] * (1 if o == "up" else -1)     # the bottom face is in tension
                dA = width * (tf + hs) / n
                force += sigma * dA
                moment += sigma * dA * (z if o == "up" else -z)
            ok = (abs(force) < 1e-6 * max(Mc, 1) and abs(moment - Mc) < 1e-3 * max(Mc, 1)
                  and m["sT"] <= TB["Sut"] + 1e-9 and m["sC"] < TB["Suc"]
                  and m["cracked"] == (m["M"] >= m["Mfrac"])
                  and abs(m["sT"] * m["cC"] - m["sC"] * m["cT"]) < 1e-9)
            bad += not ok
    second("T-beam piece: slider states failing equilibrium or the limits", bad, 0)

    # ------------------------------------------------ JavaScript against Python
    node = shutil.which("node")
    if node is None:
        rows.append(("Pieces: JavaScript against Python", "(node not found)", "-", "-", "skipped"))
        return
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)
    second("State piece: problems where JavaScript and Python differ",
           sum(not same(js["state"][p_], ref.state(p_)) for p_ in range(10000)), 0)
    second("T-beam piece: states where they differ",
           sum(not same(js["tbeam"][o + str(k)], ref.tbeam(o, k / 20)) for o in ("down", "up") for k in range(101))
           + (not same(js["TB"], ref.TB)), 0)
