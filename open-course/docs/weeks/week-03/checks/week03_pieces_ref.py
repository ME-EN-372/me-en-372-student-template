"""Python versions of the Week 3 interactive pieces' arithmetic.

They mirror slides/week03-pieces.js line for line (same random stream, same
draw order, same order of operations), so check_week03_pieces.py can
recompute every problem a student can be given and compare it with the
JavaScript run under Node. Units: moment in N m, lengths in mm, stress in
MPa.
"""
from __future__ import annotations

import math

M32 = 0xFFFFFFFF
SALT = {"bar": 0xBA25}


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


def bending(M, b, h) -> float:
    """sigma_max = M/Z, Z = b h^2/6: M in N m (times 1000 to N mm), b and h in mm; MPa."""
    return 6 * M * 1000 / (b * h * h)


def bar(p: int) -> dict:
    r = stream(p, "bar")
    for tries in range(1, 200):
        b = pick(r, list(range(10, 61, 5)))
        h = pick(r, list(range(20, 121, 5)))
        M = pick(r, list(range(100, 4001, 50)))
        held = pick(r, ["cantilever", "simple"])
        s = bending(M, b, h)
        mistakes = {"swap": 6 * M * 1000 / (h * b * b), "ch": 2 * s, "no6": s / 6, "base": s / 4,
                    "nmm": s / 1000, "pa": s * 1000000}
        if 20 <= s <= 200 and separated([s] + list(mistakes.values()), 3):
            return {"problem": p, "tries": tries, "b": b, "h": h, "M": M, "held": held, "sigma": s,
                    "tension": "top" if held == "cantilever" else "bottom", "mistakes": mistakes}
    raise RuntimeError(f"bar: no problem for {p}")


def ruler(w, t) -> dict:
    flat, edge = w * t * t / 6, t * w * w / 6
    return {"flat": flat, "edge": edge, "ratio": edge / flat, "Iratio": (t * w * w * w / 12) / (w * t * t * t / 12)}


STRINGER = {"b": 45, "h": 95, "L": 900, "P": 1962, "sAllow": 8, "tAllow": 0.75,
            "eMin": 50, "eMax": 400, "eStep": 10, "e0": 150}


def js_round(x: float) -> int:
    """Math.round in JavaScript: a half rounds up."""
    return math.floor(x + 0.5)


def stringer(e) -> dict:
    """L6's pallet stringer with the skids e mm in from the rack beams."""
    S = STRINGER
    Z, A = S["b"] * S["h"] * S["h"] / 6, S["b"] * S["h"]
    M = S["P"] * e
    sigma, tau = M / Z, 3 * S["P"] / (2 * A)
    rb, rs = sigma / S["sAllow"], tau / S["tAllow"]
    return {"M": M, "sigma": sigma, "tau": tau, "rb": rb, "rs": rs,
            "pb": js_round(100 * rb), "ps": js_round(100 * rs), "shear": rs > rb}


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
