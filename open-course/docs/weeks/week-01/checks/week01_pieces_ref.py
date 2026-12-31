"""Python versions of the Week 1 interactive pieces' arithmetic.

They mirror slides/week01-pieces.js line for line (same random stream, same
draw order, same order of operations), so check_week01_pieces.py can
recompute every problem a student can be given and compare it with the
JavaScript run under Node. Units: torque in N m, diameter in mm, stress in
MPa.
"""
from __future__ import annotations

import math

M32 = 0xFFFFFFFF
SALT = {"halfshaft": 0x4A1F5}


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


def shear(T, d) -> float:
    """tau = 16T/(pi d^3): T in N m, times 1000 to N mm; d in mm; MPa."""
    return 16 * T * 1000 / (math.pi * d * d * d)


def halfshaft(p: int) -> dict:
    r = stream(p, "halfshaft")
    for tries in range(1, 200):
        T = pick(r, list(range(400, 1601, 50)))
        d = pick(r, list(range(20, 37, 1)))
        tau = shear(T, d)
        if 100 <= tau <= 401:
            return {
                "problem": p, "tries": tries, "T": T, "d": d, "tau": tau,
                "mistakes": {"rd": 2 * tau, "rI": 4 * tau, "r8": 8 * tau, "dr8": tau / 8,
                             "nopi": tau * math.pi, "nmm": tau / 1000, "pa": tau * 1000000},
            }
    raise RuntimeError(f"halfshaft: no problem for {p}")


def turned(sx, sy, txy, phi_deg) -> dict:
    """Shigley Eq. (3-8) and the shear equation beside it, at phi from x."""
    p = 2 * phi_deg * math.pi / 180
    c, b = (sx + sy) / 2, (sx - sy) / 2
    s = c + b * math.cos(p) + txy * math.sin(p)
    return {"s": s, "t": -b * math.sin(p) + txy * math.cos(p), "sy": sx + sy - s}


def classify(answer, right, mistakes, tol=0.01, close=0.05) -> str:
    """Deck.classify in deck.js: 'ok', the kind of a named mistake, or a
    generic kind."""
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
