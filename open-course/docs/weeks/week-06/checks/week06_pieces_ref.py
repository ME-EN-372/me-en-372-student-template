"""Python versions of the Week 6 interactive pieces' arithmetic.

They mirror slides/week06-pieces.js line for line (same random stream, same
draw order, same order of operations, powers written as products), so
check_week06_pieces.py can recompute every problem a student can be given and
compare it with the JavaScript run under Node. Units: N, mm, MPa, degrees C.
"""
from __future__ import annotations

import math
from itertools import combinations

M32 = 0xFFFFFFFF
SALT = {"thrust": 0x7E57, "rank": 0x5A9C}
ALPHA, E_STEEL = 12e-6, 207000          # per degree C, MPa: the values L15 states
RHO, G, SY = 1025, 9.81, 370            # kg/m^3, m/s^2, MPa: the values L16 states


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
    for v1, v2 in combinations(values, 2):
        if 100 * abs(v1 - v2) < pct * max(abs(v1), abs(v2)):
            return False
    return True


def thrust_values(d, l, dT, kh) -> dict:
    """L15 Example 1's relations for a shaft d (mm), bearings l (mm) apart,
    dT (degrees C) warmer than a housing of stiffness kh (N/mm)."""
    A = math.pi * d * d / 4
    delta = ALPHA * dT * l
    ks = A * E_STEEL / l
    Frig = E_STEEL * ALPHA * dT * A
    F = delta / (1 / ks + 1 / kh)
    lm = l / 1000
    return {
        "A": A, "delta": delta, "ks": ks, "Frig": Frig, "F": F,
        "rig": {"radius": E_STEEL * ALPHA * dT * (math.pi * d * d),
                "quarter": E_STEEL * ALPHA * dT * (math.pi * (d / 2) * (d / 2) / 4),
                "stress": E_STEEL * ALPHA * dT * 1000},
        "real": {"rigid": Frig, "parallel": delta * (ks + kh), "housing": delta * kh,
                 "radius": delta / (1 / (4 * ks) + 1 / kh),
                 "meters": (ALPHA * dT * lm) / (1 / (A * E_STEEL / lm) + 1 / kh)},
    }


def thrust(p: int) -> dict:
    r = stream(p, "thrust")
    for tries in range(1, 200):
        d = pick(r, [25, 30, 35, 40])
        l = pick(r, [300, 350, 400, 450, 500, 550, 600])
        dT = pick(r, [10, 15, 20, 25, 30, 35, 40])
        kh = 1000 * pick(r, [50, 75, 100, 150, 200])
        if (d, l, dT, kh) == (40, 400, 30, 100000):
            continue
        v = thrust_values(d, l, dT, kh)
        a = [v["Frig"]] + list(v["rig"].values()) + [v["Frig"] * 1000, v["Frig"] / 1000]
        b = [v["F"]] + list(v["real"].values()) + [v["F"] * 1000, v["F"] / 1000]
        if separated(a, 3) and separated(b, 3):
            return {
                "problem": p, "tries": tries, "d": d, "l": l, "dT": dT, "kh": kh,
                "A": v["A"], "delta": v["delta"], "ks": v["ks"],
                "Frig": v["Frig"] / 1000, "F": v["F"] / 1000,
                "sigRig": -E_STEEL * ALPHA * dT, "sig": -v["F"] / v["A"],
                "stretch": v["F"] / kh, "squeeze": v["F"] / v["ks"],
                "mistakesRig": {k: x / 1000 for k, x in v["rig"].items()},
                "mistakesF": {k: x / 1000 for k, x in v["real"].items()},
            }
    raise RuntimeError(f"thrust: no problem for {p}")


def ball(hkm: float, pull: float) -> dict:
    """A ball hkm km down, with an optional pull (MPa) along one axis."""
    p = RHO * G * (hkm * 1000) / 1e6
    s1, s2, s3 = pull - p, -p, -p
    vm = math.sqrt(((s1 - s2) * (s1 - s2) + (s2 - s3) * (s2 - s3) + (s3 - s1) * (s3 - s1)) / 2)
    return {"p": p, "s1": s1, "s2": s2, "s3": s3, "vm": vm, "n": SY / vm if vm > 0 else None}


RANK_KINDS = ["uni", "shear", "same", "opp", "tshear"]


def rank_state(kind: str, r) -> list:
    """[sigma_x, sigma_y, tau_xy] in MPa, drawn in the same order as the JavaScript."""
    if kind == "uni":
        a = 10 * (6 + r() % 11)
        return [-a if r() % 3 == 0 else a, 0, 0]
    if kind == "shear":
        return [0, 0, 10 * (4 + r() % 7)]
    if kind == "same":
        b = 10 * (8 + r() % 9)
        return [b, 10 * (4 + r() % (b // 10 - 3)), 0]
    if kind == "opp":
        sx = 10 * (4 + r() % 9)
        return [sx, -10 * (4 + r() % 9), 0]
    sx = 10 * (4 + r() % 9)
    return [sx, 0, 10 * (2 + r() % 7)]


def von_mises(sx, sy, txy) -> float:
    """Shigley Eq. (5-15)."""
    return math.sqrt(sx * sx - sx * sy + sy * sy + 3 * txy * txy)


def sigma1(sx, sy, txy) -> float:
    h = (sx - sy) / 2
    return (sx + sy) / 2 + math.sqrt(h * h + txy * txy)


def order_by(v) -> list:
    return sorted(range(3), key=lambda i: -v[i])


def rank(p: int) -> dict:
    r = stream(p, "rank")
    for tries in range(1, 200):
        rem, kinds = RANK_KINDS[:], []
        for _ in range(3):
            kinds.append(rem.pop(r() % len(rem)))
        states = [rank_state(k, r) for k in kinds]
        vm = [von_mises(*q) for q in states]
        big = [max(abs(q[0]), abs(q[1]), abs(q[2])) for q in states]
        s1 = [sigma1(*q) for q in states]
        big_distinct = big[0] != big[1] and big[0] != big[2] and big[1] != big[2]
        if separated(vm, 8) and big_distinct and order_by(big) != order_by(vm):
            s1_distinct = all(abs(s1[i] - s1[j]) >= 1 for i, j in ((0, 1), (0, 2), (1, 2)))
            return {"problem": p, "tries": tries, "kinds": kinds, "states": states, "vm": vm, "big": big, "s1": s1,
                    "order": order_by(vm), "bigOrder": order_by(big), "s1Order": order_by(s1) if s1_distinct else None}
    raise RuntimeError(f"rank: no problem for {p}")
