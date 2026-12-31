"""Python versions of the Week 5 interactive pieces' arithmetic.

They mirror slides/week05-pieces.js line for line (same random stream, same
draw order, the same operations in the same order), so check_week05_pieces.py
can recompute every problem a student can be given and compare it with the
JavaScript run under Node. Units: N, mm and MPa (N/mm^2); y positive up.
"""
from __future__ import annotations

import math

M32 = 0xFFFFFFFF
SALT = {"gauge": 0xACE1}
PUMP = {"d": 30, "F": 600, "E": 207000, "l": 200, "a": 120, "clearance": 0.25, "tilt": 0.001}
ACRYLIC_E = 3200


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


def separated(vals, pct) -> bool:
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            if 100 * abs(vals[i] - vals[j]) < pct * max(abs(vals[i]), abs(vals[j])):
                return False
    return True


def pump_ei() -> float:
    d = PUMP["d"]
    return PUMP["E"] * (math.pi * d * d * d * d / 64)


def overhang(l: int, a: int) -> dict:
    EI, F = pump_ei(), PUMP["F"]
    thB = -F * a * l / (3 * EI)
    yrot = thB * a
    ycant = -F * a * a * a / (3 * EI)
    yC = yrot + ycant
    return {"l": l, "a": a, "thB": thB, "yrot": yrot, "ycant": ycant, "yC": yC, "share": -yC / PUMP["clearance"]}


def overhang_shape(l: float, a: float, x: float) -> float:
    EI, F = pump_ei(), PUMP["F"]
    if x <= l:
        return F * a * x * (l * l - x * x) / (6 * l * EI)
    s = x - l
    return (-F * a * l * s / 3 - F * (a * s * s / 2 - s * s * s / 6)) / EI


BOOM = {"F": 1500, "E": 207000, "b": 80, "h": 160, "t": 5, "rho": 7850, "g": 9.81, "l": 3000, "limit": 250}


def boom_i() -> float:
    b, h = BOOM["b"], BOOM["h"]
    bi, hi = b - 2 * BOOM["t"], h - 2 * BOOM["t"]
    return (b * h * h * h - bi * hi * hi * hi) / 12


def boom_q() -> float:
    b, h = BOOM["b"], BOOM["h"]
    bi, hi = b - 2 * BOOM["t"], h - 2 * BOOM["t"]
    return -BOOM["rho"] * BOOM["g"] * (b * h - bi * hi) / 1e9


def boom(l: int) -> dict:
    EI, q, F = BOOM["E"] * boom_i(), boom_q(), BOOM["F"]
    y1 = -F * l * l * l / (3 * EI)
    y2 = q * l * l * l * l / (8 * EI)
    y, limit = y1 + y2, l / BOOM["limit"]
    return {"l": l, "y1": y1, "y2": y2, "y": y, "limit": limit, "passes": -y <= limit, "share": y2 / y}


def boom_shape(l: float, x: float) -> float:
    EI, q, F = BOOM["E"] * boom_i(), boom_q(), BOOM["F"]
    return (-F * x * x * (3 * l - x) / 6 + q * x * x * (6 * l * l - 4 * l * x + x * x) / 24) / EI


def gauge(p: int) -> dict:
    r = stream(p, "gauge")
    for tries in range(1, 200):
        F = pick(r, [4, 5, 6, 8, 10, 12, 15])
        l = pick(r, [250, 300, 350, 400, 450, 500])
        b = pick(r, [20, 25, 30, 40])
        h = pick(r, [4, 5, 6, 8])
        E10 = pick(r, [25, 26, 29, 30, 31, 35, 36])
        I = b * h * h * h / 12
        y = F * l * l * l / (48 * ACRYLIC_E * I)
        stress = 3 * F * l / (2 * b * h * h)
        mI = {"swap": h * b * b * b / 12, "modulus": b * h * h / 6}
        mY = {"cantilever": 16 * y, "uniform": 0.625 * y, "swap": y * h * h / (b * b), "meters": y / 1e9,
              "pascals": y / 1e6}
        if (2 <= y <= 20 and 25 * y <= l and stress <= 10
                and separated([I] + list(mI.values()), 3) and separated([y] + list(mY.values()), 3)):
            return {"problem": p, "tries": tries, "F": F, "l": l, "b": b, "h": h, "E": ACRYLIC_E, "I": I, "y": y,
                    "stress": stress, "lo": y * 32 / 33, "hi": y * 32 / 28, "E10": E10, "reading": y * 32 / E10,
                    "inside": 29 <= E10 <= 31, "mistakesI": mI, "mistakesY": mY}
    raise RuntimeError(f"gauge: no problem for {p}")
