"""Python versions of the Week 12 interactive pieces' arithmetic.

They mirror slides/week12-pieces.js line for line (same random stream, same
draw order, same order of operations), so check_week12_pieces.py can
recompute every problem a student can be given and compare it with the
JavaScript run under Node. Units: forces in kN, stiffnesses in kN/mm.
"""
from __future__ import annotations

import math
from itertools import combinations

M32 = 0xFFFFFFFF
SALT = {"share": 0x5A4E12}

# The deck's M12 class 10.9 joint (L33 slides 4 to 9).
KB, KM, FP = 518.8, 2235, 69.97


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


def share(p: int) -> dict:
    """Your own joint: stiffnesses, preload and load; the bolt's share and the clamp left."""
    r = stream(p, "share")
    for tries in range(1, 200):
        kb = pick(r, list(range(300, 901, 20)))
        km = pick(r, list(range(600, 4001, 50)))
        Fi = pick(r, list(range(20, 53, 1)))
        P = pick(r, list(range(6, 41, 1)))
        C = kb / (kb + km)
        bolt, members = C * P, (1 - C) * P
        Fb, clamp = bolt + Fi, Fi - members
        mistakes_share = {"members": members, "whole": P, "ratio": kb / km * P, "total": Fb}
        mistakes_clamp = {"boltshare": Fi - bolt, "whole": Fi - P, "noFi": members, "same": Fi, "boltF": Fb}
        if (0.12 <= C <= 0.45 and clamp >= 0.2 * Fi and Fb < FP
                and separated([bolt] + list(mistakes_share.values()), 4)
                and separated([clamp, -clamp] + list(mistakes_clamp.values()), 4)):
            return {"problem": p, "tries": tries, "kb": kb, "km": km, "Fi": Fi, "P": P, "C": C, "bolt": bolt,
                    "members": members, "Fb": Fb, "clamp": clamp, "Fm": -clamp, "P0": Fi / (1 - C),
                    "mistakesShare": mistakes_share, "mistakesClamp": mistakes_clamp}
    raise RuntimeError(f"share: no problem for {p}")


def joint(k: int, P: float) -> dict:
    """The deck's joint with the preload at k twentieths of F_p, under a load P (kN)."""
    C = KB / (KB + KM)
    Fi = k * FP / 20
    P0 = Fi / (1 - C)
    together = P < P0
    Fb = C * P + Fi if together else P
    Fm = (1 - C) * P - Fi if together else 0
    Pproof = FP if Fi < (1 - C) * FP else (FP - Fi) / C
    first = "sep" if P0 < Pproof else ("proof" if P0 > Pproof else "same")
    return {"k": k, "P": P, "C": C, "Fi": Fi, "P0": P0, "together": together, "Fb": Fb, "Fm": Fm,
            "Pproof": Pproof, "first": first, "switchFi": (1 - C) * FP}


# The brake rotor (L34): six bolts on a circle of radius r, the pad force at
# R = K r along the counterclockwise tangent at the caliper's angle.
K, NBOLT = 3, 6


def rad(deg: float) -> float:
    return deg * math.pi / 180


def rotor(cal: int) -> dict:
    """Each bolt's load as a multiple of the direct share F/6."""
    c = rad(cal)
    tx, ty = -math.sin(c), math.cos(c)
    bolts, mx = [], 0
    for j in range(NBOLT):
        ang = 90 - 60 * j
        a = rad(ang)
        sx, sy = -K * math.sin(a), K * math.cos(a)
        fx, fy = tx + sx, ty + sy
        size = math.sqrt(fx * fx + fy * fy)
        d = ((ang - cal) % 360 + 360) % 360
        bolts.append({"bolt": j + 1, "angle": ang, "sep": 360 - d if d > 180 else d, "px": tx, "py": ty,
                      "sx": sx, "sy": sy, "fx": fx, "fy": fy, "size": size})
        if size > mx:
            mx = size
    hardest = [b["bolt"] for b in bolts if b["size"] > mx - 1e-9]
    return {"cal": cal, "K": K, "bolts": bolts, "max": mx, "hardest": hardest}


def rotor_verdict(r: dict, pick) -> str:
    if pick == "all":
        return "all"
    b = r["bolts"][pick - 1]
    if pick in r["hardest"]:
        return "right"
    return "opposite" if b["sep"] >= 150 else ("far" if b["sep"] >= 90 else "near")
