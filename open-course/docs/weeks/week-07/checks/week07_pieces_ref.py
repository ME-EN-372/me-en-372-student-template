"""Python versions of the Week 7 interactive pieces' arithmetic.

They mirror slides/week07-pieces.js line for line (same random stream, same
draw order, same operations in the same order), so check_week07_pieces.py
can recompute every problem a student can be given and compare it with the
JavaScript run under Node. Units: MPa, mm, and kN m for moments.
"""
from __future__ import annotations

import math
from itertools import combinations

M32 = 0xFFFFFFFF
SALT = {"state": 0x57A7E}
SY = [260, 300, 370]          # the yield strengths the Week 7 decks state, MPa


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


# ---------------------------------------------------------------- L17 state
def principal(sA, sB):
    return sorted([sA, sB, 0], reverse=True)


def state_values(Sy, sA, sB, kind):
    s = principal(sA, sB)
    d = s[0] - s[2]
    vm = math.sqrt(sA * sA - sA * sB + sB * sB)
    nT, nD = Sy / d, Sy / vm
    mT = {"tauSy": 2 * nT, "half": nT / 2, "de": nD}
    if kind == "mixed":
        mT["noB"] = Sy / max(abs(sA), abs(sB))
    else:
        mT["inplane"] = Sy / abs(sA - sB)
    mD = {"halfDE": nD / 2, "plus": Sy / math.sqrt(sA * sA + sA * sB + sB * sB),
          "nocross": Sy / math.sqrt(sA * sA + sB * sB), "mss": nT}
    return s, d, vm, nT, nD, mT, mD


def state(p: int) -> dict:
    r = stream(p, "state")
    for tries in range(1, 200):
        Sy = pick(r, SY)
        kind = pick(r, ["same", "same", "mixed", "mixed", "comp"])
        a = 10 * (2 + (r() % 29))
        b = 10 * (2 + (r() % 29))
        if kind == "same":
            sA, sB = max(a, b), min(a, b)
        elif kind == "mixed":
            sA, sB = a, -b
        else:
            sA, sB = -min(a, b), -max(a, b)
        if sA == sB:
            continue
        s, d, vm, nT, nD, mT, mD = state_values(Sy, sA, sB, kind)
        if 1.2 <= nT <= 6 and separated([nT] + list(mT.values()), 4) and separated([nD] + list(mD.values()), 4):
            return {"problem": p, "tries": tries, "Sy": Sy, "kind": kind, "sA": sA, "sB": sB,
                    "s1": s[0], "s2": s[1], "s3": s[2], "d": d, "vm": vm, "nT": nT, "nD": nD,
                    "mistakesT": mT, "mistakesD": mD}
    raise RuntimeError(f"state: no problem for {p}")


# ---------------------------------------------------------------- L18 T-beam
def _tb():
    bf, tf, ts, hs = 60, 10, 10, 50
    Af, As = bf * tf, ts * hs
    ybar = (Af * tf / 2 + As * (tf + hs / 2)) / (Af + As)
    I = (bf * tf * tf * tf / 12 + Af * (ybar - tf / 2) * (ybar - tf / 2)
         + ts * hs * hs * hs / 12 + As * (tf + hs / 2 - ybar) * (tf + hs / 2 - ybar))
    return {"bf": bf, "tf": tf, "ts": ts, "hs": hs, "h": tf + hs, "ybar": ybar, "I": I,
            "cFl": ybar, "cSt": tf + hs - ybar, "Sut": 214, "Suc": 752}


TB = _tb()


def tbeam(orient: str, M: float) -> dict:
    cT = TB["cFl"] if orient == "down" else TB["cSt"]
    cC = TB["cSt"] if orient == "down" else TB["cFl"]
    Mfrac = TB["Sut"] * TB["I"] / cT / 1e6
    Mc = min(M, Mfrac)
    return {"orient": orient, "M": M, "cT": cT, "cC": cC, "Mfrac": Mfrac, "cracked": M >= Mfrac,
            "sT": Mc * 1e6 * cT / TB["I"], "sC": Mc * 1e6 * cC / TB["I"], "sCfrac": Mfrac * 1e6 * cC / TB["I"]}
