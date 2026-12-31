"""Python version of the Week 4 interactive piece's arithmetic.

It mirrors slides/week04-pieces.js line for line (same random stream, same
draw order, same order of operations), so check_week04_pieces.py can
recompute every problem a student can be given and compare it with the
JavaScript run under Node. Units: N, mm, N mm and MPa; the torque is given
in N m and multiplied by 1000.

The piece: a solid round shaft carries an impeller overhung beyond its
bearing. At the bearing, V = F_r and M = F_r times the overhang, with the
torque T and the axial force F_a (positive in tension). Three candidate
points of that section (L9): the top and the bottom fibers,
sigma_x = F_a/A +/- 32M/(pi d^3) and tau_xy = 16T/(pi d^3), and the side on
the neutral axis, sigma_x = F_a/A and tau_xy = 16T/(pi d^3) + 4V/(3A). With
sigma_y = 0, tau_max = R = sqrt((sigma_x/2)^2 + tau_xy^2) at each, and the
point with the largest tau_max governs.
"""
from __future__ import annotations

import math

PI = math.pi
M32 = 0xFFFFFFFF
SALT = {"shaft": 0x4C9A1}

DIAMETERS = [12, 15, 16, 18, 20, 22, 25, 28, 30, 32, 35, 40]          # mm
OVERHANG10 = [6, 6, 7, 8, 9, 10, 12, 15, 20, 25, 30, 40]               # overhang over d, in tenths
NICE_F = [100, 120, 150, 180, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800, 900, 1000, 1200, 1500,
          1800, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 6000, 7000, 8000, 9000, 10000, 12000, 15000,
          18000, 20000, 25000, 30000]                                   # N
NICE_T = [2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100, 120, 150,
          180, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800, 900, 1000]  # N m
BEND = [15, 150]          # bending stress 32M/(pi d^3), MPa
TORSION10 = [4, 50]       # torsional shear over bending stress, tenths
AXIAL100 = [8, 70]        # axial stress over bending stress, hundredths
AXIAL_MIN = 3             # smallest axial stress, MPa
GOVERNS = [20, 150]       # the governing tau_max, MPa
MARGIN = 105              # the governing tau_max is at least 5 percent above the others
SEP = 3                   # percent between the right answer and every named mistake
TRIES = 200
POINTS = ["top", "bottom", "side"]
ENTRIES = ["sx", "txy", "tmax"]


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


def apart(x: float, y: float, pct: float) -> bool:
    """True when x and y differ by at least pct percent of the larger."""
    return 100 * abs(x - y) >= pct * max(abs(x), abs(y))


def element(sx: float, tau: float) -> dict:
    """Mohr's circle for sigma_x, sigma_y = 0 and tau_xy, ranked with the free surface's zero."""
    C = sx / 2
    R = math.sqrt(C * C + tau * tau)
    return {"sx": sx, "txy": tau, "C": C, "R": R, "s1": C + R, "s3": C - R, "tmax": R}


def stresses(d, s, F, T, Fa) -> dict:
    """The four stress terms at the bearing section, MPa. T in N m."""
    A = PI * d * d / 4
    return {"A": A, "M": F * s, "ax": Fa / A, "bend": 32 * (F * s) / (PI * d * d * d),
            "tor": 16 * T * 1000 / (PI * d * d * d), "tv": 4 * F / (3 * A)}


def points(q: dict, down: bool) -> dict:
    """The element at the top, the bottom and the side; down: F_r pushes down, so the top is in bending tension."""
    kt = 1 if down else -1
    return {"top": element(q["ax"] + kt * q["bend"], q["tor"]),
            "bottom": element(q["ax"] - kt * q["bend"], q["tor"]),
            "side": element(q["ax"], q["tor"] + q["tv"])}


def candidates(q: dict, E: dict, k: int) -> dict:
    """Each entry's mistakes at one point, in the order they are tried: [kind, value, core].
    k = +1 or -1, the sign of the bending stress at an outer fiber; 0 on the neutral axis."""
    a, b, t, v = q["ax"], q["bend"], q["tor"], q["tv"]
    out = {}
    if k != 0:
        out["sx"] = [["noAxial", k * b, True], ["axialFlip", -a + k * b, True], ["otherSide", a - k * b, True],
                     ["bendR", a + 8 * k * b, True], ["bendC", a + 2 * k * b, False],
                     ["bendHalf", a + k * b / 2, False], ["areaR", 4 * a + k * b, False],
                     ["areaD", a / 4 + k * b, False], ["bendUnits", a + k * b / 1000, False],
                     ["pa", (a + k * b) * 1000000, False]]
        out["txy"] = [["addV", t + v, True], ["torR", 8 * t, True], ["torC", 2 * t, False], ["pa", t * 1000000, False]]
    else:
        out["sx"] = [["noAxial", 0, True], ["areaR", 4 * a, False], ["areaD", a / 4, False],
                     ["bendTen", a + b, False], ["bendCom", a - b, False], ["pa", a * 1000000, False]]
        out["txy"] = [["noV", t, True], ["torR", 8 * t + v, True], ["onlyV", v, False], ["subV", abs(t - v), False],
                      ["torC", 2 * t + v, False], ["rectV", t + 9 * v / 8, False], ["avgV", t + 3 * v / 4, False],
                      ["vAreaR", t + 4 * v, False], ["vAreaD", t + v / 4, False], ["pa", (t + v) * 1000000, False]]
    C, R = E["C"], E["R"]
    out["tmax"] = [["tauOnly", abs(E["txy"]), False], ["s1", C + R, False], ["s3", R - C, False],
                   ["noHalf", math.sqrt(E["sx"] * E["sx"] + E["txy"] * E["txy"]), False],
                   ["halfS1", (C + R) / 2, False], ["halfS3", (R - C) / 2, False], ["pa", R * 1000000, False]]
    return out


def name_mistakes(right: float, cands: list):
    """Keep the mistakes clear of the right answer, of the sign and factor-of-1000 slips Deck.classify
    catches itself, and of each other. None when a core mistake is not clear."""
    taken = [right, -right, right * 1000, right / 1000]
    kept = {}
    for kind, value, core in cands:
        ok = all(apart(value, x, SEP) for x in taken)
        if ok:
            kept[kind] = value
            taken.append(value)
        elif core:
            return None
    return kept


def shaft(p: int) -> dict:
    r = stream(p, "shaft")
    for tries in range(1, TRIES):
        d = pick(r, DIAMETERS)
        k10 = pick(r, OVERHANG10)
        s = max(10, 5 * ((k10 * d + 49) // 50))
        lo = BEND[0] * PI * d * d * d / (32 * s)
        hi = BEND[1] * PI * d * d * d / (32 * s)
        fs = [f for f in NICE_F if lo <= f <= hi]
        if not fs:
            continue
        F = pick(r, fs)
        lo = TORSION10[0] * 2 * F * s / 10000
        hi = TORSION10[1] * 2 * F * s / 10000
        ts = [x for x in NICE_T if lo <= x <= hi]
        if not ts:
            continue
        T = pick(r, ts)
        lo = AXIAL100[0] * 8 * F * s / (100 * d)
        hi = AXIAL100[1] * 8 * F * s / (100 * d)
        fas = [f for f in NICE_F if lo <= f <= hi]
        if not fas:
            continue
        Fa = pick(r, fas) * pick(r, [1, -1])
        down = pick(r, [True, False])
        q = stresses(d, s, F, T, Fa)
        if abs(q["ax"]) < AXIAL_MIN:
            continue
        P = points(q, down)
        ranked = sorted(POINTS, key=lambda k: -P[k]["tmax"])
        top, second = P[ranked[0]]["tmax"], P[ranked[1]]["tmax"]
        if not (100 * top >= MARGIN * second and GOVERNS[0] <= top <= GOVERNS[1]):
            continue
        kt = 1 if down else -1
        signs = {"top": kt, "bottom": -kt, "side": 0}
        mistakes, ok = {}, True
        for k in POINTS:
            c = candidates(q, P[k], signs[k])
            mistakes[k] = {}
            for e in ENTRIES:
                right = abs(P[k][e]) if e == "txy" else P[k][e]
                named = name_mistakes(right, c[e])
                if named is None:
                    ok = False
                    break
                mistakes[k][e] = named
            if not ok:
                break
        if not ok:
            continue
        tension = "top" if down else "bottom"
        compression = "bottom" if down else "top"
        return {"problem": p, "tries": tries, "d": d, "s": s, "F": F, "T": T, "Fa": Fa, "down": down,
                "A": q["A"], "M": q["M"], "ax": q["ax"], "bend": q["bend"], "tor": q["tor"], "tv": q["tv"],
                "points": P, "winner": ranked[0], "runner": ranked[1], "margin": top / second,
                "tension": tension, "stacked": tension if Fa > 0 else compression, "mistakes": mistakes}
    raise RuntimeError(f"shaft: no problem for {p}")


def classify(answer, right, mistakes, tol=0.01, close=0.05) -> str:
    """Deck.classify in deck.js: 'ok', the kind of a named mistake, or a generic kind."""
    def near(a, b, r):
        return abs(a - b) <= r * max(abs(a), abs(b), 1e-12)
    if not math.isfinite(answer):
        return "nan"
    if near(answer, right, tol):
        return "ok"
    for kind, value in mistakes.items():
        if near(answer, value, tol):
            return kind
    if near(answer, -right, tol):
        return "sign"
    if near(answer, right * 1000, tol) or near(answer, right / 1000, tol):
        return "units"
    if near(answer, right, close):
        return "close"
    return "other"
