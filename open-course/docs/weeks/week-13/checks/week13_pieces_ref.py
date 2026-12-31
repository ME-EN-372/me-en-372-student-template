"""Python versions of the Week 13 interactive pieces' arithmetic.

They mirror slides/week13-pieces.js line for line (same formulas in the same
operation order, same random stream and draw order), so
check_week13_pieces.py can recompute every problem the notch piece can give
and every state of the bearing slider, and compare each value with the
JavaScript run under Node. Units: N, mm, N mm and MPa.
"""
from __future__ import annotations

import math

M32 = 0xFFFFFFFF
SALT = {"notch": 0x35A7C}
PI = math.pi


def mulberry32(a: int):
    a &= M32

    def nxt() -> int:
        nonlocal a
        a = (a + 0x6D2B79F5) & M32
        t = a
        t = ((t ^ (t >> 15)) * (1 | t)) & M32
        t = ((t + (((t ^ (t >> 7)) * (61 | t)) & M32)) & M32) ^ t
        return (t ^ (t >> 14)) & M32

    return nxt


def stream(problem: int, piece: str):
    return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296)


def pick(r, seq):
    return seq[r() % len(seq)]


def separated(values, pct) -> bool:
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if 100 * abs(values[i] - values[j]) < pct * max(abs(values[i]), abs(values[j])):
                return False
    return True


# ------------------------------------------------ L35 which notch cracks first
# First-iteration bending factors of Shigley Table 7-1, as the deck's slide 8
# and the L35 page state them.
KT = {"round": 1.7, "sharp": 2.7, "groove": 5.0}
RD = {"round": 0.1, "sharp": 0.02}
LOADS = {8: (100, 450), 10: (200, 900), 12: (350, 1550), 15: (700, 3000)}
TRIES = 200


def nominal(M, d):
    return 32 * M / (PI * d * d * d)


def moment(x, l, xp, RA, RB):
    """M at x from the nearer bearing's side: R_A x left of the load, R_B (l - x) right of it."""
    return RA * x if x < xp else RB * (l - x)


def solve(l, xp, xs, xg, W, d, D, dr, Ks, Kg) -> dict:
    RA = W * (l - xp) / l
    RB = W * xp / l
    Ms = moment(xs, l, xp, RA, RB)
    Mg = moment(xg, l, xp, RA, RB)
    Mp = RA * xp
    s0s = nominal(Ms, d)
    s0g = nominal(Mg, dr)
    return {"RA": RA, "RB": RB, "Ms": Ms, "Mg": Mg, "Mp": Mp, "s0s": s0s, "s0g": s0g,
            "peakS": Ks * s0s, "peakG": Kg * s0g}


def wrong_moments(x, l, xp, RA, RB) -> dict:
    """The reaction paired with the far bearing's distance, and the far side's moment without W."""
    if x < xp:
        return {"swapR": RB * x, "noW": RB * (l - x)}
    return {"swapR": RA * (l - x), "noW": RA * x}


def notch_mistakes(K, Kother, M, Mother, Mp, small, big, wm, other_peak) -> dict:
    return {
        "noKt": nominal(M, small),
        "bigD": K * nominal(M, big),
        "Mmax": K * nominal(Mp, small),
        "Mother": K * nominal(Mother, small),
        "KtOther": Kother * nominal(M, small),
        "swapR": K * nominal(wm["swapR"], small),
        "noW": K * nominal(wm["noW"], small),
        "half": K * nominal(M, small) / 2,
        "otherPeak": other_peak,
    }


def notch(p: int) -> dict:
    r = stream(p, "notch")
    for tries in range(1, TRIES):
        d = pick(r, [8, 10, 12, 15])
        D = d + pick(r, [2, 3, 4])
        dr = d - 0.5
        l = pick(r, list(range(36, 65, 4)))
        fillet = pick(r, ["round", "sharp"])
        ring = pick(r, ["pinion", "bearing", "bearing"])
        side = pick(r, ["A", "B"])
        a = pick(r, [4, 5, 6])
        xp = pick(r, list(range(10, l - 9)))
        c = pick(r, [5, 6, 7])
        lo, hi = LOADS[d]
        W = pick(r, list(range(lo, hi + 1, 10)))
        # Drawn with the shoulder on bearing A's side of the pinion, then mirrored
        # when it is on B's side. The shoulder is a face of the pinion; the ring
        # holds the pinion's other face, or sits c from bearing B.
        s = xp - a
        g = xp + a + 1 if ring == "pinion" else l - c
        if s < 6 or g < xp + a + 1 or g > l - 5:
            continue
        if side == "B":
            xs, xpp, xg = l - s, l - xp, l - g
        else:
            xs, xpp, xg = s, xp, g
        Ks, Kg = KT[fillet], KT["groove"]
        q = solve(l, xpp, xs, xg, W, d, D, dr, Ks, Kg)
        top, low = max(q["peakS"], q["peakG"]), min(q["peakS"], q["peakG"])
        if not (100 * top >= 120 * low and top <= 4 * low and 80 <= top <= 420 and low >= 20):
            continue
        ms = notch_mistakes(Ks, Kg, q["Ms"], q["Mg"], q["Mp"], d, D,
                            wrong_moments(xs, l, xpp, q["RA"], q["RB"]), q["peakG"])
        mg = notch_mistakes(Kg, Ks, q["Mg"], q["Ms"], q["Mp"], dr, d,
                            wrong_moments(xg, l, xpp, q["RA"], q["RB"]), q["peakS"])
        if not (separated([q["peakS"]] + list(ms.values()), 4) and separated([q["peakG"]] + list(mg.values()), 4)):
            continue
        out = {"problem": p, "tries": tries, "l": l, "xp": xpp, "xs": xs, "xg": xg, "side": side, "ring": ring,
               "W": W, "d": d, "D": D, "dr": dr, "fillet": fillet, "rd": RD[fillet], "Ks": Ks, "Kg": Kg}
        out.update(q)
        out["winner"] = "shoulder" if q["peakS"] > q["peakG"] else "groove"
        out["ratio"] = top / low
        out["mistakes"] = {"shoulder": ms, "groove": mg}
        return out
    raise RuntimeError(f"notch: no problem for {p}")


# ------------------------------------------------ L35 bearing life against load
# Two identical ball bearings at the same reliability: L_A/L_B = (R_B/R_A)^3,
# the relation and exponent of the L35 page. Bearing B keeps R_B = 200 N; the
# slider sets R_A from 100 to 600 N in steps of 10 N.
EXPONENT = 3
RB_REF = 200
SLIDER = (100, 600, 10)


def bearing(RA, RB=RB_REF) -> dict:
    q = RB / RA
    return {"RA": RA, "RB": RB, "loadRatio": RA / RB, "life": q * q * q}
