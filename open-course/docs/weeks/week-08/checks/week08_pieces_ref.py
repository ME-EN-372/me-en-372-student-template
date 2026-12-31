"""Python versions of the Week 8 interactive pieces' arithmetic.

They mirror slides/week08-pieces.js line for line (same random stream, same
draw order, same operations in the same order), so check_week08_pieces.py can
recompute every problem a student can be given and compare it with the
JavaScript run under Node. Stresses in MPa; the spring steel is the L22
page's Example 1.
"""
from __future__ import annotations

from itertools import combinations

M32 = 0xFFFFFFFF
SALT = {"own": 0x6F0D8}
LEAF = {"Se": 330, "Sut": 1400, "Sy": 1250, "smax": 540, "smin": 300}
PLACE_TOL = {"sm": 20, "sa": 15}
INF = float("inf")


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
    for v1, v2 in combinations(vals, 2):
        if 100 * abs(v1 - v2) < pct * max(abs(v1), abs(v2)):
            return False
    return True


def margins(sm, sa) -> dict:
    g = sa / LEAF["Se"] + sm / LEAF["Sut"]
    allow = 0 if sm >= LEAF["Sut"] else LEAF["Se"] * (1 - sm / LEAF["Sut"])
    return {
        "nf": 1 / g if g > 0 else INF,
        "allow": allow,
        "grow": allow / sa if sa > 0 else INF,
        "ny": LEAF["Sy"] / (sm + sa) if sm + sa > 0 else INF,
        "inside": g < 1,
    }


def place_targets() -> list:
    sm = (LEAF["smax"] + LEAF["smin"]) / 2
    sa = (LEAF["smax"] - LEAF["smin"]) / 2
    return [["right", sm, sa], ["minmean", LEAF["smin"], sa], ["maxmean", LEAF["smax"], sa],
            ["range", sm, LEAF["smax"] - LEAF["smin"]], ["swap", sa, sm], ["maxmin", LEAF["smax"], LEAF["smin"]]]


def place_verdict(sm, sa) -> str:
    t = place_targets()
    for kind, tm, ta in t:
        if abs(sm - tm) <= PLACE_TOL["sm"] and abs(sa - ta) <= PLACE_TOL["sa"]:
            return kind
    m_ok = abs(sm - t[0][1]) <= PLACE_TOL["sm"]
    a_ok = abs(sa - t[0][2]) <= PLACE_TOL["sa"]
    return "amp" if m_ok else "mean" if a_ok else "both"


def bump_choices() -> dict:
    m = margins(420, 120)
    return {"right": m["allow"], "se": LEAF["Se"], "load": m["nf"] * 120}


def own(p: int) -> dict:
    r = stream(p, "own")
    Se, Sut, Sy = LEAF["Se"], LEAF["Sut"], LEAF["Sy"]
    for tries in range(1, 200):
        sm = pick(r, list(range(200, 801, 10)))
        sa = pick(r, list(range(40, 261, 10)))
        if sa > sm - 20:
            continue
        smax, smin = sm + sa, sm - sa
        nf = 1 / (sa / Se + sm / Sut)
        ny = Sy / smax
        m_nf = {
            "soderberg": 1 / (sa / Se + sm / Sy),
            "swap": 1 / (sm / Se + sa / Sut),
            "langer": Sy / (sa + sm),
            "range": 1 / (2 * sa / Se + sm / Sut),
            "maxmean": 1 / (sa / Se + smax / Sut),
            "inverse": sa / Se + sm / Sut,
            "nomean": Se / sa,
        }
        m_ny = {"sut": Sut / smax, "amp": Sy / sa, "mean": Sy / sm}
        if (0.6 <= nf <= 3.5 and abs(nf - 1) >= 0.05
                and separated([nf] + list(m_nf.values()), 3) and separated([ny] + list(m_ny.values()), 3)):
            return {"problem": p, "tries": tries, "sm": sm, "sa": sa, "smax": smax, "smin": smin,
                    "nf": nf, "ny": ny, "mistakesNf": m_nf, "mistakesNy": m_ny}
    raise RuntimeError(f"own: no problem for {p}")


def near(a, b, rel):
    return abs(a - b) <= rel * max(abs(a), abs(b), 1e-12)


def classify(answer, right, mistakes, tol=0.01, close=0.05):
    """deck.js's Deck.classify, for the checks: returns the kind of hint."""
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
