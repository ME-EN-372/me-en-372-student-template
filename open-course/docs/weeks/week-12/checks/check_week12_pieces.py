"""Checks for the Week 12 interactive pieces (slides/week12-pieces.js).

check_week12.py calls run(check, second) with its own two functions:
check(label, page, text, written, computed, decimals) compares a number a
page prints with the value recomputed here, and second(label, value,
expected, tol) records a check made a second way.

* The separation-or-proof slider (L33): its fixed numbers against the slide
  text that states them, and every slider state (preload 10 to 19
  twentieths of F_p, load 0 to 90 kN): equilibrium of the joint, the
  equal-deflection split, continuity at separation, and which comes first
  against the deck's factors n_0 and n_L.
* Your own joint (L33, seeded): for all 10,000 problem numbers, that the
  problem is sensible (faces still together, bolt below the deck's proof
  load), that the answers come out the same a second way (equal deflection
  of two springs in parallel), that each answer is the only right one, and
  that every wrong answer a hint names is clear of the right one.
* Both: the JavaScript, run under Node, gives the same numbers as
  week12_pieces_ref.py.
"""
import json
import shutil
import subprocess
from pathlib import Path

import week12_pieces_ref as ref

WEEK = Path(__file__).resolve().parents[1]
L33 = "slides/l33-joint-stiffness-pre-class.html"
PIECES = "slides/week12-pieces.js"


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


def run(check, second):
    # ------------------------------------------------ fixed numbers, L33 slides 8 and 9
    j24 = ref.joint(15, 24)
    check("Pieces: k_b of the deck's joint (kN/mm)", L33, r"in series: \(k_b = 518.8\) kN/mm", 518.8, ref.KB, 1)
    check("Pieces: k_m of the deck's joint (kN/mm)", L33, r"\(k_m = 2235\ \text{kN/mm} = 4.3\,k_b\)", 2235, ref.KM, 0)
    check("Pieces: F_p of the deck's joint (kN)", L33, r"its proof load, \(F_p = 69.97\) kN", 69.97, ref.FP, 2)
    check("Pieces file: the joint's constants (k_b)", PIECES, "var KB = 518.8, KM = 2235, FP = 69.97;", 518.8, ref.KB, 1)
    check("Pieces file: the joint's constants (F_p)", PIECES, "var KB = 518.8, KM = 2235, FP = 69.97;", 69.97, ref.FP, 2)
    check("Proof piece: C", L33, r"\(C = 518.8/(518.8 + 2235) = 0.188\)", 0.188, j24["C"], 3)
    check("Proof piece: C to four places", L33, r"\(= 0.1884(24) + 52.48 = 57.00\ \text{kN}\)", 0.1884, j24["C"], 4)
    check("Proof piece: preload at 0.75 F_p (kN)", L33, r"\(F_i = 0.75F_p = 52.48\) kN", 52.48, j24["Fi"], 2)
    check("Proof piece: F_b at P = 24 kN (kN)", L33, 'alt="57.0 kilonewtons at P equals 24"', 57.0, j24["Fb"], 1)
    check("Proof piece: clamp left at P = 24 kN (kN)", L33, "Still negative: 33.0 kN of clamp", 33.0, -j24["Fm"], 1)
    check("Proof piece: P_0 (kN)", L33, "Separation, at 64.7 kN", 64.7, j24["P0"], 1)
    check("Proof piece: P_0 in the formula (kN)", L33, r"{1 - 0.1884} = 64.7\ \text{kN}", 64.7, j24["P0"], 1)
    check("Proof piece: proof reached at F_p, 2.92 times 24 kN", L33, "2.92 times the 24 kN", 2.92, j24["Pproof"] / 24, 2)
    check("Proof piece feedback: P_0 (kN)", PIECES, "the faces part first, at 64.7 kN", 64.7, j24["P0"], 1)
    check("Proof piece feedback: F_p (kN)", PIECES, "below its 69.97 kN proof load", 69.97, ref.FP, 2)
    check("Proof piece plot label: F_p (kN)", PIECES, '"proof load, 69.97 kN"', 69.97, ref.FP, 2)
    second("Proof piece: the slide's joint separates first", float(j24["first"] == "sep"), 1.0)

    # ------------------------------------------------ every slider state
    C = ref.KB / (ref.KB + ref.KM)
    bad = 0
    firsts = set()
    for k in range(10, 20):
        for P in range(0, 91):
            m = ref.joint(k, P)
            Fi = k * ref.FP / 20
            delta = P / (ref.KB + ref.KM)                        # mm, while the faces touch
            n0 = Fi / ((1 - C) * P) if P else float("inf")      # the deck's separation factor
            nL = (ref.FP - Fi) / (C * P) if P else float("inf")  # the deck's load factor
            ok = (abs(m["Fb"] + m["Fm"] - P) < 1e-9                           # equilibrium: P = F_b + F_m
                  and abs(C * m["P0"] + Fi - m["P0"]) < 1e-9                   # continuous at separation
                  and (m["together"] == (P < m["P0"]))
                  and (not m["together"] or abs(m["Fb"] - (Fi + ref.KB * delta)) < 1e-9)    # equal deflection
                  and (not m["together"] or abs(-m["Fm"] - (Fi - ref.KM * delta)) < 1e-9)
                  and (m["together"] or m["Fb"] == P)
                  and abs((m["P0"] if m["first"] == "sep" else C * m["Pproof"] + Fi) -
                          (m["P0"] if m["first"] == "sep" else ref.FP)) < 1e-9
                  and m["first"] in ("sep", "proof")
                  and (m["first"] == "sep") == (Fi < m["switchFi"])
                  and (P == 0 or (m["first"] == "sep") == (n0 < nL)))         # n_0 < n_L: separation first
            bad += not ok
            firsts.add((k, m["first"]))
    second("Proof piece: slider states failing a check", bad, 0)
    second("Proof piece: separation first up to 0.80 F_p, proof first from 0.85 F_p",
           float(all((kk, "sep" if kk <= 16 else "proof") in firsts for kk in range(10, 20))), 1.0)

    # ------------------------------------------------ the seeded joint, all problem numbers
    bad_share = 0
    most = 0
    for p in range(10000):
        s = ref.share(p)
        most = max(most, s["tries"])
        kb, km, Fi, P = s["kb"], s["km"], s["Fi"], s["P"]
        delta = P / (kb + km)                                   # mm: both springs stretch the same
        right1, right2 = s["bolt"], s["clamp"]
        hints1 = list(s["mistakesShare"].values())
        hints2 = list(s["mistakesClamp"].values())
        ok = (300 <= kb <= 900 and 600 <= km <= 4000 and 20 <= Fi <= 52 and 6 <= P <= 40
              and Fi <= 0.75 * ref.FP                                         # preload at most the deck's 0.75 F_p
              and 0.12 <= s["C"] <= 0.45
              and s["Fb"] < ref.FP                                            # bolt below the proof load
              and P <= 0.8 * s["P0"] and s["clamp"] >= 0.2 * Fi > 0          # faces still together
              and abs(right1 - kb * delta) < 1e-9                             # bolt's share by equal deflection
              and abs(s["members"] - km * delta) < 1e-9
              and abs(right1 + s["members"] - P) < 1e-9                       # the two shares carry P
              and abs(right2 - (Fi - km * delta)) < 1e-9                      # clamp left
              and abs(s["Fb"] + s["Fm"] - P) < 1e-9                           # equilibrium: P = F_b + F_m
              and abs(s["P0"] - Fi * (kb + km) / km) < 1e-9                   # separation load, second form
              # one right answer: every hinted mistake clear of it (and of -clamp, accepted as F_m)
              and all(rel(v, right1) > 0.03 for v in hints1)
              and all(rel(v, right2) > 0.03 and rel(v, -right2) > 0.03 for v in hints2)
              # and each hint unambiguous: the hinted mistakes clear of one another
              and all(rel(a, b) > 0.03 for i, a in enumerate(hints1) for b in hints1[i + 1:])
              and all(rel(a, b) > 0.03 for i, a in enumerate(hints2) for b in hints2[i + 1:]))
        bad_share += not ok
    second("Own-joint piece: problems 0 to 9999 failing a check", bad_share, 0)
    second("Own-joint piece: most redraws any problem needed is under 200", float(most < 200), 1.0)

    # ------------------------------------------------ JavaScript against Python
    node = shutil.which("node")
    if node is None:
        second("Pieces: node not found, JavaScript not compared", 1.0, 0.0)
        return
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)
    diff_share = sum(not same(js["share"][p], ref.share(p)) for p in range(10000))
    diff_joint = sum(not same(js["joint"][f"{k}-{P}"], ref.joint(k, P)) for k in range(10, 20) for P in range(0, 91))
    diff_const = int(not same(js["constants"], {"KB": ref.KB, "KM": ref.KM, "FP": ref.FP}))
    second("Own-joint piece: problems where JavaScript and Python differ", diff_share, 0)
    second("Proof piece: slider states where they differ", diff_joint, 0)
    second("Pieces: constants where they differ", diff_const, 0)
