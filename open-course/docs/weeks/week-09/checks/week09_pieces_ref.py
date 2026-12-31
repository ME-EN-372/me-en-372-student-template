"""Python version of the Week 9 interactive piece's arithmetic.

It mirrors slides/week09-pieces.js line for line (same random stream, same
draw order, same order of operations), so check_week09_pieces.py can
recompute every problem a student can be given and compare it with the
JavaScript run under Node. Stresses in MPa, cycles per year.
"""
from __future__ import annotations

import math
from itertools import combinations

M32 = 0xFFFFFFFF
SALT = {"block": 0xB10C25}
# The L25 crane axle's S-N line as the deck states it.
SN = {"a": 1356, "inv": -7.22, "Se": 200, "b": -0.139}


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


def line(s, inv):
    """Cycles to failure on the line N = (s/a)^(1/b), ignoring S_e."""
    return (s / SN["a"]) ** inv


def cycles(s):
    """Cycles to failure at a fully reversed amplitude s; None below S_e."""
    return None if s < SN["Se"] else line(s, SN["inv"])


def block(p: int) -> dict:
    r = stream(p, "block")
    for tries in range(1, 200):
        s = [pick(r, list(range(300, 421, 10))), pick(r, list(range(220, 291, 10))),
             pick(r, [150, 160, 170, 180, 190, 210, 220, 230, 240])]
        n = [500 * pick(r, list(range(1, 13))), 5000 * pick(r, list(range(2, 21))),
             10000 * pick(r, list(range(5, 31)))]
        if s[2] > s[1] - 20 or n[2] <= n[1]:
            continue
        N = [cycles(s[0]), cycles(s[1]), cycles(s[2])]
        d = [n[0] / N[0], n[1] / N[1], 0 if N[2] is None else n[2] / N[2]]
        D = d[0] + d[1] + d[2]
        fin = [0, 1] if N[2] is None else [0, 1, 2]
        inverted = rounded = 0
        for k in fin:
            inverted += N[k] / n[k]
            rounded += n[k] / line(s[k], 1 / SN["b"])
        mD = {"inverted": inverted, "rounded": rounded, "percent": 100 * D, "life": 1 / D}
        for k in fin:
            mD[f"drop{k}"] = D - d[k]
        if N[2] is None:
            mD["below"] = D + n[2] / line(s[2], SN["inv"])
        life = 1 / D
        mL = {"damage": D, "left": 1 - D}
        ok = (0.15 <= D <= 0.9 and inverted < 500 and all(d[k] >= 0.06 * D for k in fin)
              and separated([D] + list(mD.values()), 3) and separated([life] + list(mL.values()), 3))
        if ok:
            return {"problem": p, "tries": tries, "s": s, "n": n, "N": N, "d": d, "D": D, "life": life,
                    "mistakesD": mD, "mistakesLife": mL}
    raise RuntimeError(f"block: no problem for {p}")


# The slider slide: the same arithmetic as the deck's inline script, on the
# unrounded S-N line from f, S_ut and S_e.
WH = {"f": 0.868, "Sut": 600, "Se": 200, "s1": 350, "n2": 50000}
WH["a"] = (WH["f"] * WH["Sut"]) ** 2 / WH["Se"]
WH["b"] = math.log10(WH["f"] * WH["Sut"] / WH["Se"]) / -3


def which(n1: int, s2: int) -> dict:
    N1 = (WH["s1"] / WH["a"]) ** (1 / WH["b"])
    N2 = None if s2 < WH["Se"] else (s2 / WH["a"]) ** (1 / WH["b"])
    d1 = n1 / N1
    d2 = 0 if N2 is None else WH["n2"] / N2
    D = d1 + d2
    return {"n1": n1, "s2": s2, "N1": N1, "N2": N2, "d1": d1, "d2": d2, "D": D, "years": 1 / D if D > 0 else None}
