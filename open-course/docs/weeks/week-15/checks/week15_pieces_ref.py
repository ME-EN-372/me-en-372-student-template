"""Python versions of the Week 15 interactive pieces' arithmetic.

They mirror slides/week15-pieces.js line for line (same random stream, same
draw order, same integer arithmetic), so check_week15_pieces.py can recompute
every problem a student can be given and compare it with the JavaScript run
under Node. The mesh study's numbers are read from ccx_l39_results.json, the
CalculiX results the L39 figures and the JavaScript's table come from.
Units: N, mm and MPa.
"""
from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path

M32 = 0xFFFFFFFF
SALT = {"handcheck": 0x4A2D39}
HAND_KINDS = ["swapI", "swapBoth", "full", "fromWall", "cDepth"]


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


def irange(a, b, step):
    return list(range(a, b + 1, step))


def separated(values, pct) -> bool:
    for v1, v2 in combinations(values, 2):
        if 100 * abs(v1 - v2) < pct * max(abs(v1), abs(v2)):
            return False
    return True


def pct(a, b):
    """The deck's convergence measure: change from a to b as a percentage of b."""
    return abs(b - a) / abs(b) * 100


def mesh_data() -> dict:
    res = json.loads((Path(__file__).resolve().parent / "ccx_l39_results.json").read_text())
    br = {r["h"]: r for r in res["bracket"]}
    pl = {r["elements"]: r for r in res["plate"]}
    hs = [4, 2, 1, 0.5, 0.25, 0.125]
    ne = [16, 64, 256, 1024, 4096, 16384]
    return {
        "h": hs,
        "bracketElements": [br[h]["elements"] for h in hs],
        "corner": [br[h]["peak_vm"] for h in hs],
        "tip": [-br[h]["tip_uy"] for h in hs],
        "strapElements": ne,
        "hole": [pl[n]["smax"] for n in ne],
        "kt": [pl[n]["kt"] for n in ne],
    }


MESH = mesh_data()


def mesh_step(i: int) -> dict:
    m = MESH
    return {
        "i": i, "h": m["h"][i], "bracketElements": m["bracketElements"][i], "strapElements": m["strapElements"][i],
        "corner": m["corner"][i], "hole": m["hole"][i], "kt": m["kt"][i], "tip": m["tip"][i],
        "dCorner": pct(m["corner"][i - 1], m["corner"][i]) if i else None,
        "rCorner": m["corner"][i] / m["corner"][i - 1] if i else None,
        "dHole": pct(m["hole"][i - 1], m["hole"][i]) if i else None,
        "dTip": pct(m["tip"][i - 1], m["tip"][i]) if i else None,
    }


def hand_candidates(F, L, x, b, h) -> dict:
    num, den = 6 * F * (L - x), b * h * h
    return {
        "right": num / den,
        "swapI": num / (b * b * b),
        "swapBoth": num / (h * b * b),
        "full": 6 * F * L / den,
        "fromWall": 6 * F * x / den,
        "cDepth": 2 * num / den,
    }


def handcheck(p: int) -> dict:
    r = stream(p, "handcheck")
    for tries in range(1, 200):
        F = pick(r, irange(200, 2000, 50))
        h = pick(r, [8, 10, 12, 14, 16])
        b = pick(r, [10, 12, 15, 18, 20, 24, 25, 30])
        L = pick(r, irange(60, 200, 4))
        x = pick(r, irange(2 * h, L - h, 2))
        c = hand_candidates(F, L, x, b, h)
        vals = [c["right"], 1000 * c["right"], c["right"] / 1000] + [c[k] for k in HAND_KINDS]
        if 40 <= c["right"] <= 160 and separated(vals, 4):
            return {"problem": p, "tries": tries, "F": F, "L": L, "x": x, "b": b, "h": h,
                    "M": F * (L - x), "I": b * h * h * h / 12, "c": h / 2, "sigma": c["right"],
                    "mistakes": {k: c[k] for k in HAND_KINDS}}
    raise RuntimeError(f"handcheck: no problem for {p}")
