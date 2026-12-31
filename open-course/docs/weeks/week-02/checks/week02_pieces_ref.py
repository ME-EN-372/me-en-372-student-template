"""Python versions of the Week 2 interactive pieces' arithmetic.

They mirror slides/week02-pieces.js line for line (same random stream, same
draw order, same integer scaling, the same printed worked lines and shear
labels), so check_week02.py can recompute every problem a student can be
given and compare it with the JavaScript run under Node. Units: forces in N
and lengths in mm inside the generators.
"""
from __future__ import annotations

from decimal import ROUND_HALF_UP, Context, Decimal
from itertools import combinations

M32 = 0xFFFFFFFF
SALT = {"shaft": 0x5EED0B, "critical": 0xC217, "arm": 0xA4D}
G = 9.81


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


def solve_beam(L, loads):
    """Pin at 0, roller at L, point loads (x, P), P positive up. Scaled by L."""
    sum_p = sum(P for _, P in loads)
    sum_px = sum(P * x for x, P in loads)
    rb_l = -sum_px
    ra_l = -L * sum_p - rb_l
    v_l, m_l, run = [ra_l], [], 0
    for j, (x, P) in enumerate(loads):
        m = ra_l * x
        for i in range(j):
            m += L * loads[i][1] * (x - loads[i][0])
        m_l.append(m)
        run += P
        v_l.append(ra_l + L * run)
    return ra_l, rb_l, v_l, m_l


def shaft_candidates(L, a, b, F1, F2):
    ra_l = F1 * (L - a) + F2 * (L - b)
    rb_l = F1 * a + F2 * b
    m1, m2 = ra_l * a, rb_l * (L - b)
    ra = [2 * ra_l, 2 * rb_l, (F1 + F2) * L, 2 * (F1 + F2) * L, 2 * F1 * (L - a)]
    m = [max(m1, m2), min(m1, m2), rb_l * a, ra_l * (L - b), F1 * a * L, F2 * (L - b) * L]
    return ra_l, rb_l, m1, m2, ra, m


def shaft(p: int) -> dict:
    r = stream(p, "shaft")
    for tries in range(1, 200):
        L = pick(r, [300, 350, 400, 450, 500, 600])
        a = L * pick(r, [15, 20, 25, 30, 35]) / 100
        b = L * pick(r, [55, 60, 65, 70, 75, 80, 85]) / 100
        F1 = pick(r, list(range(600, 3001, 200)))
        F2 = pick(r, list(range(600, 3001, 200)))
        ra_l, rb_l, m1, m2, ra, m = shaft_candidates(L, a, b, F1, F2)
        if 10 * abs(m1 - m2) >= max(m1, m2) and separated(ra, 4) and separated(m, 4):
            D = L * 1000
            return {
                "problem": p, "tries": tries, "L": L, "a": a, "b": b, "F1": F1, "F2": F2,
                "RA": ra_l / D, "RB": rb_l / D, "M1": m1 / D, "M2": m2 / D, "Mmax": max(m1, m2) / D,
                "where": "p1" if m1 > m2 else "p2",
                "mistakesRA": {"swap": rb_l / D, "half": (F1 + F2) / 2000, "total": (F1 + F2) / 1000,
                               "one": F1 * (L - a) / D},
                "mistakesM": {"other": min(m1, m2) / D, "swapA": rb_l * a / D, "swapB": ra_l * (L - b) / D,
                              "Fa": F1 * a / 1000, "Fb": F2 * (L - b) / 1000},
            }
    raise RuntimeError(f"shaft: no problem for {p}")


def critical(p: int) -> dict:
    r = stream(p, "critical")
    for tries in range(1, 200):
        L = pick(r, [600, 800, 1000, 1200])
        n = 2 + (r() % 2)
        ks, guard = [], 0
        while len(ks) < n and guard < 50:
            guard += 1
            k = 1 + (r() % 9)
            if all(abs(j - k) >= 2 for j in ks):
                ks.append(k)
        if len(ks) < n:
            continue
        ks.sort()
        loads = []
        for j in range(n):
            F = 500 * (1 + (r() % 6))
            up = j > 0 and (r() % 10) < 3
            loads.append((L * ks[j] / 10, F if up else -F))
        ra_l, rb_l, v_l, m_l = solve_beam(L, loads)
        mags = [abs(m) for m in m_l]
        best = 0
        for j in range(1, n):
            if mags[j] > mags[best]:
                best = j
        second = max([mags[j] for j in range(n) if j != best] + [0])
        if ra_l != 0 and rb_l != 0 and all(v != 0 for v in v_l) and mags[best] > 0 and 10 * mags[best] >= 12 * second:
            return {"problem": p, "tries": tries, "L": L, "loads": loads, "RA_L": ra_l, "RB_L": rb_l,
                    "V_L": v_l, "M_L": m_l, "best": best}
    raise RuntimeError(f"critical: no problem for {p}")


def sections(c: dict) -> list[dict]:
    out = [{"x": 0, "kind": "support"}]
    xs = [0] + [x for x, _ in c["loads"]] + [c["L"]]
    for j, (x, _) in enumerate(c["loads"]):
        out.append({"x": (xs[j] + xs[j + 1]) / 2, "kind": "span", "span": j})
        out.append({"x": x, "kind": "load", "load": j})
    n = len(c["loads"])
    out.append({"x": (xs[n] + c["L"]) / 2, "kind": "span", "span": n})
    out.append({"x": c["L"], "kind": "support"})
    return out


def verdict(c: dict, s: dict) -> str:
    if s["kind"] == "support":
        return "support"
    if s["kind"] == "span":
        v = c["V_L"]
        big = 0
        for k in range(1, len(v)):
            if abs(v[k]) > abs(v[big]):
                big = k
        return "span-max-shear" if s["span"] == big else "span"
    if s["load"] == c["best"]:
        return "right"
    before, after = c["V_L"][s["load"]], c["V_L"][s["load"] + 1]
    return "smaller-peak" if (before > 0) != (after > 0) else "no-sign-change"


def arm(p: int) -> dict:
    r = stream(p, "arm")
    m2 = 6 + (r() % 13)
    l20 = 5 + (r() % 8)
    tool = pick(r, ["right", "right", "nog", "half", "cm"])
    m, l = m2 / 2, l20 / 20
    W = m * G
    M = W * l
    says = {"right": M, "nog": m * l, "half": W * l / 2, "cm": W * (l * 100)}[tool]
    return {"problem": p, "m": m, "l": l, "W": W, "M": M, "tool": tool, "says": says,
            "mistakes": {"nog": m * l, "cm": W * (l * 100), "half": W * l / 2, "g10": m * 10 * l}}


def belt(direction: str, b: float) -> dict:
    loads = [(100, -1800), (b, 1200 if direction == "up" else -1200)]
    ra_l, rb_l, v_l, m_l = solve_beam(400, loads)
    M = [v / (400 * 1000) for v in m_l]
    best = 0 if abs(M[0]) >= abs(M[1]) else 1
    return {"RA": ra_l / 400000, "RB": rb_l / 400000, "V": [v / 400000 for v in v_l], "M": M,
            "best": best, "Mmax": M[best]}


def books(f: float) -> float:
    P, l = 200, 0.8
    return P * l / 4 - P * (f * l) / 8


# ---------------------------------------------------------------- printed lines
def fixed(v: float, d: int) -> str:
    """fixed() in week02-pieces.js: v read at 12 significant digits (as
    JavaScript's toPrecision(12) reads it, a tie away from zero), then
    rounded to d decimals, a tie away from zero, with a minus sign U+2212."""
    a = abs(v)
    s = Decimal(0) if a < 1e-6 else Context(prec=12, rounding=ROUND_HALF_UP).create_decimal_from_float(a)
    q = s.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return ("\u2212" if v < 0 and q != 0 else "") + f"{q:.{d}f}"


def kN(n: float) -> str:
    """A force in N, printed in kN."""
    return fixed(n / 1000, 1 if n % 100 == 0 else 2) + " kN"


def arm_lines(a: dict) -> dict:
    W = fixed(a["W"], 2)
    M = f"M = W l = {W}({fixed(a['l'], 2)}) = {fixed(a['M'], 1)} N·m."
    return {"right": f"Right: {M} Now check the tool.",
            "solution": f"W = m g = {fixed(a['m'], 1)}(9.81) = {W} N. {M}"}


def shaft_lines(s: dict) -> list[str]:
    def mm(x):
        return fixed(x, 1 if x % 1 else 0) + " mm"
    RA, RB, M1, M2 = fixed(s["RA"], 3), fixed(s["RB"], 3), fixed(s["M1"], 1), fixed(s["M2"], 1)
    p1 = s["where"] == "p1"
    L, a, b = s["L"], s["a"], s["b"]
    return [
        f"1. Moments about B: R_A ({mm(L)}) = ({kN(s['F1'])})({mm(L - a)}) + ({kN(s['F2'])})({mm(L - b)}), "
        f"so R_A = {RA} kN. Then R_B = {fixed((s['F1'] + s['F2']) / 1000, 1)} \u2212 {RA} = {RB} kN.",
        f"2. M under pulley 1 = R_A a = ({RA} kN)({mm(a)}) = {M1} N·m (kN times mm is N·m).",
        f"3. M under pulley 2 = R_B (L \u2212 b) = ({RB} kN)({mm(L - b)}) = {M2} N·m.",
        f"4. The larger, {M1 if p1 else M2} N·m, is under pulley {1 if p1 else 2}: the critical section.",
    ]


SHEAR = {"X0": 40, "X1": 480, "axis": 205, "tall": 50, "least": 12, "font": 16}


def shear_steps(c: dict) -> list[dict]:
    """shearSteps() in week02-pieces.js: each span's step and label as drawn."""
    L = c["L"]
    V = [v / L for v in c["V_L"]]
    big = max(abs(v) for v in V)
    xs = [0] + [x for x, _ in c["loads"]] + [L]

    def px(x):
        return SHEAR["X0"] + (SHEAR["X1"] - SHEAR["X0"]) * x / L

    out = []
    for k, v in enumerate(V):
        h = SHEAR["tall"] * v / big
        if abs(h) < SHEAR["least"]:
            h = -SHEAR["least"] if v < 0 else SHEAR["least"]
        x0, x1 = px(xs[k]), px(xs[k + 1])
        y = SHEAR["axis"] - h
        narrow, first, last = x1 - x0 < 80, k == 0, k == len(V) - 1
        out.append({"x0": x0, "x1": x1, "y": y, "V": v, "label": kN(v),
                    "lx": x1 - 3 if narrow and first else x0 + 3 if narrow and last else (x0 + x1) / 2,
                    "anchor": "end" if narrow and first else "start" if narrow and last else "middle",
                    "ly": y - 6 if h > 0 else y + 18})
    return out
