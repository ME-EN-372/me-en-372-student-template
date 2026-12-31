"""Python versions of the Week 14 interactive pieces' arithmetic.

They mirror slides/week14-pieces.js line for line (same formulas in the same
operation order, same random stream and draw order), so
check_week14_pieces.py can recompute every state of the two slider pieces and
every problem the prop-rod piece can give, and compare each value with the
JavaScript run under Node. Units: N, mm and MPa; loads in kN where named P.
"""
from __future__ import annotations

import math

M32 = 0xFFFFFFFF
SALT = {"prop": 0x9E0B38}
E = 207000
PI = math.pi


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


def transition(C, Sy):
    return math.sqrt(2 * PI * PI * C * E / Sy)


def euler_stress(lk, C):
    return C * PI * PI * E / (lk * lk)


def johnson_stress(Sy, lk, C):
    s = Sy * lk / (2 * PI)
    return Sy - s * s / (C * E)


def column(Sy, lk, C) -> dict:
    lk1 = transition(C, Sy)
    euler = lk >= lk1
    return {"lk": lk, "lk1": lk1, "euler": euler,
            "stress": euler_stress(lk, C) if euler else johnson_stress(Sy, lk, C)}


# ------------------------------------------------ L36 scaffold tube
TUBE_D, TUBE_T, BASE_SY = 48.3, 3.2, 235


def tube_section() -> dict:
    Di = TUBE_D - 2 * TUBE_T
    D2, Di2 = TUBE_D * TUBE_D, Di * Di
    A = PI * (D2 - Di2) / 4
    I = PI * (D2 * D2 - Di2 * Di2) / 64
    return {"A": A, "I": I, "k": math.sqrt(I / A)}


def scaffold(Sy, l) -> dict:
    s = tube_section()
    lk = l / s["k"]
    c, base = column(Sy, lk, 1), column(BASE_SY, lk, 1)
    return {"Sy": Sy, "l": l, "A": s["A"], "I": s["I"], "k": s["k"], "lk": lk, "lk1": c["lk1"],
            "euler": c["euler"], "stress": c["stress"], "P": c["stress"] * s["A"] / 1000,
            "Pbase": base["stress"] * s["A"] / 1000, "lk1base": base["lk1"], "eulerBase": base["euler"],
            "Peuler": euler_stress(lk, 1) * s["A"] / 1000, "squash": Sy * s["A"] / 1000}


# ------------------------------------------------ L37 two rods
ROD_D, ROD_SY = 10, 370


def rods(l) -> dict:
    A, k = PI * ROD_D * ROD_D / 4, ROD_D / 4
    s, g = column(ROD_SY, l / k, 1), column(ROD_SY, 10 * l / k, 1)

    def rod(length, c):
        return {"l": length, "lk": c["lk"], "lk1": c["lk1"], "euler": c["euler"], "stress": c["stress"],
                "P": c["stress"] * A / 1000, "Peuler": euler_stress(c["lk"], 1) * A / 1000}

    return {"l": l, "A": A, "k": k, "squash": ROD_SY * A / 1000, "ratio": s["stress"] / g["stress"],
            "short": rod(l, s), "long": rod(10 * l, g)}


# ------------------------------------------------ L38 your own prop rod
ND, PROP_SY = 3, 370
ENDS = {
    "pinned": {"C": 1, "wrong": [1.2]},
    "fixed-pinned": {"C": 1.2, "wrong": [2, 1]},
    "fixed-fixed": {"C": 1.2, "wrong": [4, 1]},
    "fixed-free": {"C": 0.25, "wrong": [1, 1.2]},
}
END_KEYS = ["pinned", "fixed-pinned", "fixed-fixed", "fixed-free"]


def root4(x):
    return math.sqrt(math.sqrt(x))


def prop_diameter(P, l, C, n, Emod):
    return root4(64 * n * P * l * l / (PI * PI * PI * C * Emod))


def separated(values, pct) -> bool:
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if 100 * abs(values[i] - values[j]) < pct * max(abs(values[i]), abs(values[j])):
                return False
    return True


def prop(p: int) -> dict:
    r = stream(p, "prop")
    for tries in range(1, 50):
        l = pick(r, list(range(400, 1201, 50)))
        P = pick(r, list(range(50, 401, 25)))
        ends = pick(r, END_KEYS)
        C = ENDS[ends]["C"]
        d = prop_diameter(P, l, C, ND, E)
        lk, lk1 = 4 * l / d, transition(C, PROP_SY)
        stress = P / (PI * d * d / 4)
        mistakes = {"radius": d / 2, "noFactor": prop_diameter(P, l, C, 1, E),
                    "GPa": prop_diameter(P, l, C, ND, E / 1000)}
        for Cw in ENDS[ends]["wrong"]:
            mistakes["C" + str(Cw)] = prop_diameter(P, l, Cw, ND, E)
        every = [d] + list(mistakes.values())
        if lk > 1.2 * lk1 and ND * stress < PROP_SY and 3 <= d <= 20 and separated(every, 2.5):
            return {"problem": p, "tries": tries, "l": l, "P": P, "ends": ends, "C": C, "nd": ND, "Pcr": ND * P,
                    "d": d, "lk": lk, "lk1": lk1, "stress": stress, "mistakes": mistakes}
    raise RuntimeError(f"prop: no problem for {p}")
