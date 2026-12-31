"""Python versions of the Week 10 interactive pieces' arithmetic.

They mirror slides/week10-pieces.js line for line (same random stream, same
draw order, same operations in the same order), so check_week10_pieces.py can
recompute every problem a student can be given and compare it with the
JavaScript run under Node. Units: pressure in bar (the pipe) or kPa (the
can), lengths in mm, stresses in MPa.
"""
from __future__ import annotations

M32 = 0xFFFFFFFF
SALT = {"pipe": 0x9A1E27}
D_MM = list(range(100, 401, 25))
T_MM = [4 + 0.5 * k for k in range(17)]          # 4 to 12 mm in half millimeters
P_BAR = list(range(10, 61))
CAN_D = 66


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


def pipe(p: int) -> dict:
    r = stream(p, "pipe")
    for tries in range(1, 200):
        d, t, bar = pick(r, D_MM), pick(r, T_MM), pick(r, P_BAR)
        seam = pick(r, ["long", "girth"])
        if d < 20 * t or d > 48 * t:
            continue
        st = bar * d / (20 * t)
        sl = bar * d / (40 * t)
        return {
            "problem": p, "tries": tries, "d": d, "t": t, "bar": bar, "seam": seam,
            "p": bar / 10, "rt": d / (2 * t), "st": st, "sl": sl,
            "seamStress": st if seam == "long" else sl,
            "mistakesT": {"half": st / 2, "double": 2 * st, "noconv": 10 * st, "conv100": st / 10,
                          "peak": bar * (d + t) / (20 * t)},
            "mistakesSeam": {"other": sl if seam == "long" else st},
        }
    raise RuntimeError(f"pipe: no problem for {p}")


def can(p_kpa: int, t_hund: int) -> dict:
    st = p_kpa * CAN_D / (20 * t_hund)
    return {"p": p_kpa / 1000, "t": t_hund / 100, "st": st, "sl": st / 2, "dt": 100 * CAN_D / t_hund,
            "psi": p_kpa * 0.1450377}
