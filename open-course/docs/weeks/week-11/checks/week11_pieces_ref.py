"""Python versions of the Week 11 interactive pieces' arithmetic (L29, L30, L31).

They mirror slides/week11-pieces.js line for line (same random stream, same
draw order, same order of operations), so check_week11_pieces.py can
recompute every slider position and every problem a student can be given and
compare it with the JavaScript run under Node. Units: lengths in mm, forces
in N, torques in N m.
"""
from __future__ import annotations

import math
from itertools import combinations

M32 = 0xFFFFFFFF
SALT = {"screw": 0x5C3E7}
F_SCREW = 5000
CURVE_MIN, CURVE_MAX, CURVE_STEP = 1.5, 20, 0.5


FIT = {"E": 207000, "R": 25, "ro": 50, "ri": 0, "l": 50, "f": 0.15, "Sy": 490, "lo": 0.018, "hi": 0.059}
BAND_END = {"torque": "lo", "stress": "hi"}


def fit(dd: float) -> dict:
    """The L29 worked fit at diametral interference dd (mm): MPa and kN m."""
    R, ro, ri = FIT["R"], FIT["ro"], FIT["ri"]
    d = 2 * R
    p = FIT["E"] * (dd / 2) / (2 * R * R * R) * ((ro * ro - R * R) * (R * R - ri * ri) / (ro * ro - ri * ri))
    st = p * (ro * ro + R * R) / (ro * ro - R * R)
    sr = -p
    vm = math.sqrt(st * st - st * sr + sr * sr)
    return {"dd": dd, "p": p, "st": st, "vm": vm, "n": FIT["Sy"] / vm,
            "T": math.pi / 2 * FIT["f"] * p * FIT["l"] * d * d / 1e6}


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


def separated(values, frac) -> bool:
    for v1, v2 in combinations(values, 2):
        if abs(v1 - v2) < frac * max(abs(v1), abs(v2)):
            return False
    return True


def curve(k: float) -> dict:
    """Rectangle of depth h = 1, centroid at r_c = k: neutral axis and both
    fiber stresses divided by Mc/I."""
    ri, ro = k - 0.5, k + 0.5
    rn = 1 / math.log(ro / ri)
    e = k - rn
    return {"k": k, "rn": rn, "e": e, "inner": (rn - ri) / (6 * e * ri), "outer": -(ro - rn) / (6 * e * ro)}


def curve_positions() -> list[float]:
    out, k = [], CURVE_MIN
    while k <= CURVE_MAX:
        out.append(k)
        k += CURVE_STEP
    return out


def curve_done():
    for k in curve_positions():
        if curve(k)["inner"] <= 1.03:
            return k
    return None


def lower_torque(F, dm, l, f):
    return F * dm / 2 * (math.pi * f * dm - l) / (math.pi * dm + f * l) / 1000


def screw(p: int) -> dict:
    r = stream(p, "screw")
    for tries in range(1, 200):
        d = pick(r, [16, 20, 22, 24, 25, 28, 30, 32, 36, 40])
        pitch = pick(r, [2, 3, 4, 5, 6, 8])
        n = pick(r, [1, 2, 2, 3, 3])
        fh = 5 + (r() % 12)
        if 10 * pitch < d or 4 * pitch > d:
            continue
        f, l, dm = fh / 100, n * pitch, d - pitch / 2
        tan = l / (math.pi * dm)
        m = {"major": l / (math.pi * d), "nopi": l / dm, "degrees": math.atan(tan) * 180 / math.pi}
        if n == 2:
            m["half"] = pitch / (math.pi * dm)
        else:
            m["twopi"] = l / (2 * math.pi * dm)
        if n == 3:
            m["pitch"] = pitch / (math.pi * dm)
        vals = [tan] + list(m.values())
        if tan > 0.16 or abs(f - tan) < 0.1 * max(f, tan) or not separated(vals, 0.04):
            continue
        TL = lower_torque(F_SCREW, dm, l, f)
        return {"problem": p, "tries": tries, "d": d, "p": pitch, "n": n, "fh": fh, "f": f, "l": l, "dm": dm,
                "F": F_SCREW, "tan": tan, "holds": math.pi * f * dm > l, "TL": TL, "margin": f / tan - 1,
                "mistakes": m}
    raise RuntimeError(f"screw: no problem for {p}")
