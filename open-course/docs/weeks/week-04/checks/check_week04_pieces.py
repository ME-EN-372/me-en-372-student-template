"""Checks for the Week 4 interactive piece, slides/week04-pieces.js.

check_week04.py calls run(check, second) at its end, so these rows join its
report. First the piece's own arithmetic on the L9 deck's pump shaft
(Example 2) against the numbers the deck states, and the new slide's answer
against the problems the piece gives. Then every problem number, 0 to 9999:
the givens are in range; every stress is right a second way (Mc/I, Tr/J and
VQ/(Ib) with the section's I, J and Q, the fiber in bending tension from
statics, and the principal stresses as eigenvalues of the stress matrix);
the point that governs has the largest tau_max by a clear margin; the right
answers, rounded, are accepted; every wrong answer a hint names gets that
hint, is the value the hint describes, and is clear of the right answer and
of the others; and the JavaScript, run under Node, gives the same numbers as
week04_pieces_ref.py. Last, the share of problems each point governs.
"""
from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
from pathlib import Path

import numpy as np

import week04_pieces_ref as ref

WEEK = Path(__file__).resolve().parents[1]
D9 = "slides/l9-combined-loading-worked-pre-class.html"
PIECES = "slides/week04-pieces.js"
TOL = 0.01          # Deck.classify's default tolerance
PI = math.pi


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def principal(sx, txy):
    """sigma_1 >= sigma_2 >= sigma_3 of the plane-stress element (sigma_y = 0), as eigenvalues."""
    return sorted(np.linalg.eigvalsh(np.array([[sx, txy, 0.0], [txy, 0.0, 0.0], [0.0, 0.0, 0.0]])), reverse=True)


# Q of the half circle above the neutral axis over d^3, by summing strips:
# Q = integral of y times the chord 2 sqrt(r^2 - y^2), r = 1/2.
_y = (np.arange(200000) + 0.5) / 200000 * 0.5
Q_OVER_D3 = float(np.sum(_y * 2 * np.sqrt(0.25 - _y ** 2)) * (0.5 / 200000))


def hint_names(src: str) -> list[set]:
    """The kinds each branch of hints(k, e) in the script has text for, in its
    order: outer-fiber sigma_x, side sigma_x, outer-fiber tau_xy, side tau_xy, tau_max."""
    body = src[src.index("function hints(k, e)"):src.index("function opts(k, e)")]
    parts = re.split(r"\n    \} else(?: if \([^)]*\))? \{\n", body)
    return [set(re.findall(r"\bH\.(\w+)\b", p)) for p in parts]


def described(d, s, F, T, Fa, kt, P):
    """Each named mistake, recomputed from what its hint says the student did.
    kt: +1 when the top is in bending tension. Values in MPa."""
    A, r = PI * d * d / 4, d / 2
    M, Tn, V = F * s, T * 1000.0, F
    I, J = PI * d ** 4 / 64, PI * d ** 4 / 32
    ax, bend, tor, tv = Fa / A, M * (d / 2) / I, Tn * (d / 2) / J, 4 * V / (3 * A)
    out = {}
    for k, sg in (("top", kt), ("bottom", -kt)):
        out[(k, "sx")] = {
            "noAxial": sg * bend,                                  # F_a/A left out
            "axialFlip": -ax + sg * bend,                          # F_a/A with the wrong sign
            "otherSide": P["bottom" if k == "top" else "top"]["sx"],   # the other fiber's sigma_x
            "bendR": ax + sg * 32 * M / (PI * r ** 3),             # r where d goes in 32M/(pi d^3)
            "bendC": ax + sg * M * d / I,                          # c = d in Mc/I
            "bendHalf": ax + sg * M * (d / 2) / J,                 # J where I goes
            "areaR": Fa / (PI * r * r / 4) + sg * bend,            # r where d goes in pi d^2/4
            "areaD": Fa / (PI * d * d) + sg * bend,                # pi d^2 for the area
            "bendUnits": ax + sg * bend / 1000,                    # M in N m with d in mm
            "pa": (ax + sg * bend) * 1e6,                          # pascals
        }
        out[(k, "txy")] = {
            "addV": tor + tv,                                      # transverse shear added at a fiber
            "torR": 16 * Tn / (PI * r ** 3),                       # r where d goes in 16T/(pi d^3)
            "torC": Tn * d / J,                                    # r = d in Tr/J
            "pa": tor * 1e6,
        }
    out[("side", "sx")] = {
        "noAxial": 0.0, "areaR": Fa / (PI * r * r / 4), "areaD": Fa / (PI * d * d),
        "bendTen": ax + bend, "bendCom": ax - bend, "pa": ax * 1e6,
    }
    Qs, b = Q_OVER_D3 * d ** 3, d
    vq = V * Qs / (I * b)                                          # VQ/(Ib) on the neutral axis
    out[("side", "txy")] = {
        "noV": tor, "torR": 16 * Tn / (PI * r ** 3) + vq, "onlyV": vq, "subV": abs(tor - vq),
        "torC": Tn * d / J + vq, "rectV": tor + 3 * V / (2 * A), "avgV": tor + V / A,
        "vAreaR": tor + 4 * V / (3 * PI * r * r / 4), "vAreaD": tor + 4 * V / (3 * PI * d * d),
        "pa": (tor + vq) * 1e6,
    }
    for k in ("top", "bottom", "side"):
        E = P[k]
        s1, s2, s3 = principal(E["sx"], E["txy"])
        out[(k, "tmax")] = {
            "tauOnly": abs(E["txy"]), "s1": s1, "s3": -s3, "noHalf": math.sqrt(E["sx"] ** 2 + E["txy"] ** 2),
            "halfS1": (s1 - 0) / 2, "halfS3": (0 - s3) / 2, "pa": (s1 - s3) / 2 * 1e6,
        }
    return out


def run(check, second):
    # ------------------------------------------------ the piece's arithmetic on Example 2
    Tx = 3800 / (2 * PI * 1450 / 60)                       # N m, from 3.8 kW at 1450 rev/min
    qx = ref.stresses(20, 60, 500, Tx, 2500)
    Px = ref.points(qx, True)                               # the radial force pushes down: the top is in tension
    check("Piece on the pump shaft: F_a/A (MPa)", D9, r"\(F_a/A = 2500/314.2 = 7.96\)", 7.96, qx["ax"], 2)
    check("Piece on the pump shaft: bending (MPa)", D9, r"\(32M/(\pi d^3) = 38.2\)", 38.2, qx["bend"], 1)
    check("Piece on the pump shaft: tau_xy (MPa)", D9, r"\(\tau_{xy} = 16T/(\pi d^3) = 15.9\) MPa", 15.9, qx["tor"], 1)
    check("Piece on the pump shaft: top sigma_x (MPa)", D9, r"\(7.96 + 38.2 = 46.2\) MPa", 46.2, Px["top"]["sx"], 1)
    check("Piece on the pump shaft: bottom sigma_x (MPa)", D9, r"\(7.96 - 38.2 = -30.2\) MPa", -30.2, Px["bottom"]["sx"], 1)
    top = r"\(C = 23.1,\ R = 28.0 \Rightarrow 51.1,\ 0,\ -5.0\)"
    bottom = r"\(C = -15.1,\ R = 22.0 \Rightarrow 6.8,\ 0,\ -37.1\)"
    check("Piece on the pump shaft: top tau_max (MPa)", D9, top, 28.0, Px["top"]["tmax"], 1)
    check("Piece on the pump shaft: top sigma_1 (MPa)", D9, top, 51.1, Px["top"]["s1"], 1)
    check("Piece on the pump shaft: top sigma_3 (MPa)", D9, top, -5.0, Px["top"]["s3"], 1)
    check("Piece on the pump shaft: bottom tau_max (MPa)", D9, bottom, 22.0, Px["bottom"]["tmax"], 1)
    check("Piece on the pump shaft: side tau_max (MPa)", D9, r"\(\tau_{\max}\) is only 18.5 MPa", 18.5, Px["side"]["tmax"], 1)
    second("Piece on the pump shaft: the top governs, as slide 13 says",
           float(max(Px, key=lambda k: Px[k]["tmax"]) == "top"), 1.0)

    # ------------------------------------------------ every problem number
    src = (WEEK / PIECES).read_text(encoding="utf-8")
    names = hint_names(src)
    second("Piece: hints(k, e) has five branches", len(names), 5)
    branch = {("outer", "sx"): 0, ("side", "sx"): 1, ("outer", "txy"): 2, ("side", "txy"): 3}
    core = {("outer", "sx"): {"noAxial", "axialFlip", "otherSide", "bendR"}, ("outer", "txy"): {"addV", "torR"},
            ("side", "sx"): {"noAxial"}, ("side", "txy"): {"noV", "torR"}, ("outer", "tmax"): set(), ("side", "tmax"): set()}
    bad = {"givens": 0, "second way": 0, "statics": 0, "verdict": 0, "accepted": 0, "named": 0, "described": 0,
           "hint text": 0, "core": 0, "straddle": 0}
    wins = {"top": 0, "bottom": 0, "side": 0}
    stacked_wins = side_wins = less_stacked = 0
    tension_stacked = compression_stacked = 0
    most_tries, side_ratio_max, outer_ratio_min = 0, 0.0, 1e9
    bend_over_tv_min, cases = 1e9, set()
    for p in range(10000):
        z = ref.shaft(p)
        d, s, F, T, Fa, down, P, mk = z["d"], z["s"], z["F"], z["T"], z["Fa"], z["down"], z["points"], z["mistakes"]
        most_tries = max(most_tries, z["tries"])
        cases.add((down, Fa > 0, z["winner"]))
        # the givens
        bad["givens"] += not (d in ref.DIAMETERS and s % 5 == 0 and 10 <= s and 0.6 <= s / d <= 4.2
                              and F in ref.NICE_F and T in ref.NICE_T and abs(Fa) in ref.NICE_F
                              and abs(z["ax"]) >= ref.AXIAL_MIN and 15 <= z["bend"] <= 150)
        # each stress a second way: Mc/I, Tr/J, VQ/(Ib) with Q of the half circle and b = d
        A, I, J, c = PI * d * d / 4, PI * d ** 4 / 64, PI * d ** 4 / 32, d / 2
        M = F * s
        ok = (rel(z["A"], A) < 1e-12 and rel(z["M"], M) < 1e-12 and rel(z["ax"], Fa / A) < 1e-12
              and rel(z["bend"], M * c / I) < 1e-12 and rel(z["tor"], T * 1000 * c / J) < 1e-12
              and rel(z["tv"], F * Q_OVER_D3 * d ** 3 / (I * d)) < 1e-6)
        # the fiber in bending tension from statics: the overhang as a free body,
        # M at the bearing = -F s for a downward F (Shigley: M > 0 sags), sigma = -My/I at y = +c
        Mb = -F * s if down else F * s
        top_bend = -Mb * c / I
        tension = "top" if top_bend > 0 else "bottom"
        ok_statics = (z["tension"] == tension and rel(P["top"]["sx"], Fa / A + top_bend) < 1e-12
                      and rel(P["bottom"]["sx"], Fa / A - top_bend) < 1e-12 and P["side"]["sx"] == z["ax"]
                      and rel(P["side"]["txy"], z["tor"] + z["tv"]) < 1e-12
                      and z["stacked"] == (tension if Fa > 0 else ("bottom" if tension == "top" else "top")))
        bad["statics"] += not ok_statics
        straddle = True
        for k in ("top", "bottom", "side"):
            E = P[k]
            s1, s2, s3 = principal(E["sx"], E["txy"])
            ok = ok and rel(E["s1"], s1) < 1e-9 and rel(E["s3"], s3) < 1e-9 and rel(E["tmax"], (s1 - s3) / 2) < 1e-9
            straddle = straddle and s1 > 0 > s3 and abs(s2) < 1e-9 * s1
        bad["second way"] += not ok
        bad["straddle"] += not straddle                  # the zero is sigma_2, so tau_max = R
        # the verdict: the largest tau_max, 5 percent clear, 20 to 150 MPa
        order = sorted(P, key=lambda k: P[k]["tmax"], reverse=True)
        t0, t1 = P[order[0]]["tmax"], P[order[1]]["tmax"]
        bad["verdict"] += not (z["winner"] == order[0] and z["runner"] == order[1] and t0 >= 1.05 * t1
                               and 20 <= t0 <= 150 and rel(z["margin"], t0 / t1) < 1e-12)
        wins[z["winner"]] += 1
        other = "bottom" if z["stacked"] == "top" else "top"
        less_stacked += z["winner"] == other
        if z["winner"] == "side":
            side_wins += 1
            side_ratio_max = max(side_ratio_max, s / d)
        else:
            stacked_wins += 1
            outer_ratio_min = min(outer_ratio_min, s / d)
            bend_over_tv_min = min(bend_over_tv_min, z["bend"] / z["tv"])
            tension_stacked += z["stacked"] == tension
            compression_stacked += z["stacked"] != tension
        # the answers: rounded right ones accepted; each named mistake gets its hint
        kt = 1 if down else -1
        desc = described(d, s, F, T, Fa, kt, P)
        for k in ("top", "bottom", "side"):
            kind = "side" if k == "side" else "outer"
            for e in ("sx", "txy", "tmax"):
                right = abs(P[k]["txy"]) if e == "txy" else P[k][e]
                m = mk[k][e]
                shown = round(right, 2 if abs(right) < 9.995 else 1)
                bad["accepted"] += not (ref.classify(shown, right, m) == "ok"
                                        and ref.classify(float(f"{right:.3g}"), right, m) == "ok")
                vals = list(m.values())
                bad["named"] += not (all(ref.classify(v, right, m) == kk for kk, v in m.items())
                                     and all(rel(v, right) > 2 * TOL for v in vals)
                                     and all(rel(v, -right) > 2 * TOL and rel(v, 1000 * right) > 2 * TOL
                                             and rel(v, right / 1000) > 2 * TOL for v in vals)
                                     and all(rel(a, b) > 2 * TOL for i, a in enumerate(vals) for b in vals[i + 1:]))
                bad["described"] += not all(abs(v - desc[(k, e)][kk]) <= 1e-6 * max(abs(v), 1.0) for kk, v in m.items())
                nm = names[4] if e == "tmax" else names[branch[(kind, e)]]
                bad["hint text"] += not set(m) <= nm
                bad["core"] += not core[(kind, e)] <= set(m)
    second("Piece: problems with a given out of range", bad["givens"], 0)
    second("Piece: problems where A, M, Mc/I, Tr/J, VQ/(Ib) or the eigenvalues disagree", bad["second way"], 0)
    second("Piece: problems where the fiber in tension or sigma_x disagrees with statics", bad["statics"], 0)
    second("Piece: problems where a circle does not straddle zero (tau_max = R)", bad["straddle"], 0)
    second("Piece: problems whose verdict is not the largest tau_max, 5 percent clear", bad["verdict"], 0)
    second("Piece: problems where a rounded right answer is refused", bad["accepted"], 0)
    second("Piece: problems where a named mistake misses its hint or sits near another", bad["named"], 0)
    second("Piece: problems where a named mistake is not what its hint says", bad["described"], 0)
    second("Piece: problems naming a mistake the script has no hint for", bad["hint text"], 0)
    second("Piece: problems missing a core hint (axial, side, r for d, shear)", bad["core"], 0)
    second("Piece: most redraws any problem needed is under 200", float(most_tries < ref.TRIES), 1.0)
    def stacked(down, tension):   # the fiber where the axial stress has the bending stress's sign
        return ("top" if down else "bottom") if tension else ("bottom" if down else "top")
    second("Piece: every force direction and axial sign occurs, each with its stacked fiber and the side governing",
           float(cases == {(dn, t, w) for dn in (True, False) for t in (True, False) for w in (stacked(dn, t), "side")}), 1.0)
    # the shares, and the slide's answer
    second(f"Piece: the less-stacked outer fiber never governs ({less_stacked} problems)", less_stacked, 0)
    second(f"Piece: the side governs a minority, but not never ({side_wins} of 10000)", float(1000 <= side_wins <= 3000), 1.0)
    second(f"Piece: the outer fiber in bending tension governs {tension_stacked} times, in compression {compression_stacked}",
           float(min(tension_stacked, compression_stacked) >= 3000), 1.0)
    second(f"Piece: the top governs {wins['top']} times and the bottom {wins['bottom']}",
           float(min(wins["top"], wins["bottom"]) >= 3000), 1.0)
    check("Piece: share where the side governs, as the slide's answer", D9,
          "the side governs in about one shaft in five here", 0.2, side_wins / 10000, 1)
    check("Piece: longest overhang where the side governs, as the answer (d)", D9,
          r"all with overhangs under \(0.94d\)", 0.94, side_ratio_max, 2)
    second("Piece: and every one of them is under 0.94d", float(side_ratio_max < 0.94), 1.0)
    second("Piece: the outer fibers govern down to the shortest overhang, 0.6d", outer_ratio_min, 0.6, 1e-12)
    second("Piece: where a fiber governs, bending is at least 3.6 times the transverse shear",
           float(bend_over_tv_min >= 3.6 - 1e-9), 1.0)

    # ------------------------------------------------ JavaScript against Python
    node = shutil.which("node")
    if node is None:
        second("JavaScript against Python: node not found", 1, 0)
        return
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)
    diff = sum(not (js["shaft"][p] == ref.shaft(p)) for p in range(10000))     # exact, to the last digit
    second("Piece: problems where JavaScript and Python differ", diff + (len(js["shaft"]) != 10000), 0)
    second("Piece on the pump shaft: JavaScript and Python agree", float(js["example"]["stresses"] == qx and js["example"]["points"] == Px), 1.0)
