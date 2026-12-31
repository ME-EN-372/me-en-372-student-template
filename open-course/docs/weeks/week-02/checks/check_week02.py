"""Recompute every number stated in Week 2 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: equilibrium of the whole part, the area under the shear diagram
against the change in moment, closure at a free end or simple support, or a
second formula. Exits non-zero on any mismatch or any text not found.

Run from anywhere:  python check_week02.py
"""
import math
import sys
from pathlib import Path

import numpy as np

WEEK = Path(__file__).resolve().parents[1]
rows, failures = [], 0


def find_line(page, text):
    for n, line in enumerate((WEEK / page).read_text().splitlines(), 1):
        if text in line:
            return n
    return None


def check(label, page, text, written, computed, decimals):
    """written: the number as printed; computed: recomputed here; decimals:
    the digits printed after the point, so the tolerance is half the last
    digit."""
    global failures
    line = find_line(page, text)
    tol = 0.5 * 10 ** (-decimals) + 1e-9
    ok = line is not None and abs(written - computed) <= tol
    failures += not ok
    rows.append((label, f"{page}:{line if line else '??'}", written,
                 round(computed, decimals + 2), "ok" if ok else "MISMATCH"))


def second(label, value, expected, tol=1e-9):
    """A second-way check that does not depend on any page text."""
    global failures
    ok = abs(value - expected) <= tol
    failures += not ok
    rows.append((label, "(second way)", round(value, 6), round(expected, 6),
                 "ok" if ok else "MISMATCH"))


L3, HW, KEY = "l3-internal-loads.md", "homework-1.md", "homework-1-key.md"
LAB, LABKEY, L4 = "lab-2.md", "lab-2-key.md", "l4-ai-in-engineering.md"
DECK = "slides/l3-shear-moment-pre-class.html"

# ---------------------------------------------- L3 Example 1, countershaft
L, a, b, F1, F2 = 0.400, 0.100, 0.300, 1.8, 1.2      # m, kN (both down)
RB = (F1 * a + F2 * b) / L
RA = F1 + F2 - RB
V1, V2, V3 = RA, RA - F1, RA - F1 - F2
M1 = RA * a * 1000                                   # N m
M2 = M1 + V2 * (b - a) * 1000
MB = M2 + V3 * (L - b) * 1000
check("Ex1 R_B (kN)", L3, r"so $R_B = 1.35\ \text{kN}$", 1.35, RB, 2)
check("Ex1 R_A (kN)", L3, r"so $R_A = 1.65\ \text{kN}$", 1.65, RA, 2)
check("Ex1 V between pulleys (kN)", L3, r"$V = 1.65 - 1.8 = -0.15\ \text{kN}$", -0.15, V2, 2)
check("Ex1 V pulley 2 to B (kN)", L3, r"$V = -0.15 - 1.2 = -1.35\ \text{kN}$", -1.35, V3, 2)
check("Ex1 M at pulley 1 (N m)", L3, r"= 165\ \text{N m}$ at pulley 1", 165, M1, 0)
check("Ex1 M at pulley 2 (N m)", L3, r"= 135\ \text{N m}$ at pulley 2", 135, M2, 0)
check("Ex1 deck R_B (kN)", DECK, r"\(R_B = 1.35\)", 1.35, RB, 2)
check("Ex1 deck M_2 (N m)", DECK, r"(200\ \text{mm}) = 135\)", 135, M2, 0)
second("Ex1 closure: M at bearing B (N m)", MB, 0.0)
second("Ex1 moments about B balance", RA * L - F1 * (L - a) - F2 * (L - b), 0.0)
second("Ex1 M1 by cutting the left piece (N m)", RA * a * 1000, M1)
second("Ex1 M2 by cutting the right piece (N m)", RB * (L - b) * 1000, M2)

# ---------------------------------------------- L3 Example 2, forklift tine
W_crate, c, l_blade = 8.0, 0.8, 1.0                  # kN, m, m
P = W_crate / 2
q = -P / c                                           # kN/m, upward positive
V0 = -q * c
M0 = -P * c / 2
x = np.linspace(0, c, 20001)
Vx = -q * (c - x)
area = float(np.sum((Vx[1:] + Vx[:-1]) / 2 * np.diff(x)))
check("Ex2 q (kN/m)", L3, r"$q = -4.0/0.8 = -5.0\ \text{kN/m}$", -5.0, q, 1)
check("Ex2 heel couple (kN m)", L3, r"= 1.6\ \text{kN m}$.", 1.6, P * c / 2, 1)
check("Ex2 V at heel (kN)", L3, r"At the heel: $V = 4.0\ \text{kN}$", 4.0, V0, 1)
check("Ex2 M at heel (kN m)", L3, r"and $M = -1.6\ \text{kN m}$", -1.6, M0, 1)
second("Ex2 area under V, heel to 0.8 m = M(0.8) - M(0)", area, 0.0 - M0, 1e-6)
second("Ex2 closure: V and M at the tip", -q * max(c - l_blade, 0), 0.0)

# ---------------------------------------------- L3 check-yourself answers
RBq = (F1 * a - F2 * b) / L                          # pulley 2 pulls up
RAq = F1 - F2 - RBq
M1q = RAq * a * 1000
M2q = M1q + (RAq - F1) * (b - a) * 1000
check("Q1 R_B (kN)", L3, r"= -0.45\ \text{kN}$", -0.45, RBq, 2)
check("Q1 R_A (kN)", L3, r"$R_A = 1.05\ \text{kN}$", 1.05, RAq, 2)
check("Q1 M at pulley 1 (N m)", L3, "$105$ N m at pulley 1", 105, M1q, 0)
check("Q1 M at pulley 2 (N m)", L3, "$-45$ N m at pulley 2", -45, M2q, 0)
second("Q1 closure at B (N m)", M2q + (RAq - F1 + F2) * (L - b) * 1000, 0.0, 1e-9)
x0q = a + M1q / ((F1 - RAq) * 1000)   # M falls linearly from M1q at pulley 1 to M2q at pulley 2
check("Q1 moment zero between the pulleys (m)", L3, "$x = 0.24$ m", 0.24, x0q, 2)
second("Q1 moment zero by interpolation (m)", a + (b - a) * M1q / (M1q - M2q), x0q, 1e-9)
check("Q2 M at heel, crate at the tips (kN m)", L3,
      r"$M = -(4.0)(0.6) = -2.4\ \text{kN m}$", -2.4, -P * (0.2 + 1.0) / 2, 1)

# ---------------------------------------------- Homework 1, Problem 1
F, d, Sy, nd = 6000.0, 10.0, 220.0, 2.5               # N, mm, MPa
A = math.pi * d ** 2 / 4
sig = F / A
n = Sy / sig
Fmax = Sy * A / nd
check("P1 area (mm^2)", KEY, r"= 78.54\ \text{mm}^2$", 78.54, A, 2)
check("P1 stress (MPa)", KEY, r"= 76.4\ \text{MPa}$", 76.4, sig, 1)
check("P1 factor of safety", KEY, r"= \dfrac{220}{76.4} = 2.88$", 2.88, n, 2)
check("P1 largest load (kN)", KEY, r"= 6912\ \text{N} = 6.91\ \text{kN}$", 6.91, Fmax / 1000, 2)
second("P1 largest load by scaling (kN)", 6.0 * n / nd, Fmax / 1000, 1e-9)

# ---------------------------------------------- Homework 1, Problem 2
Fp, lc, ds = 600.0, 0.170, 20.0
T = Fp * lc                                           # N m
J = math.pi * ds ** 4 / 32
tau = T * 1000 * (ds / 2) / J
check("P2 torque (N m)", KEY, r"= 102\ \text{N m}$", 102, T, 0)
check("P2 J (mm^4)", KEY, r"= 15\,708\ \text{mm}^4$", 15708, J, 0)
check("P2 shear (MPa)", KEY, r"= 64.9\ \text{MPa}$", 64.9, tau, 1)
second("P2 shear from 16T/(pi d^3) (MPa)", 16 * T * 1000 / (math.pi * ds ** 3), tau, 1e-9)
s2 = np.linalg.eigvalsh(np.array([[0, tau], [tau, 0]]))
second("P2 principal stresses are +/- tau (MPa)", s2.max(), tau, 1e-9)
second("P2 sigma_1 + sigma_2 = 0", s2.sum(), 0.0, 1e-9)

# ---------------------------------------------- Homework 1, Problem 3
sx, sy, txy = 80.0, -40.0, 30.0
C = (sx + sy) / 2
R = math.hypot((sx - sy) / 2, txy)
s1, s2_ = C + R, C - R
phi = 0.5 * math.degrees(math.atan2(2 * txy, sx - sy))
check("P3 center C (MPa)", KEY, r"= \dfrac{80 + (-40)}{2} = 20\ \text{MPa}$", 20, C, 0)
check("P3 radius R (MPa)", KEY, r"= \sqrt{60^2 + 30^2} = 67.1\ \text{MPa}$", 67.1, R, 1)
check("P3 sigma_1 (MPa)", KEY, r"$\sigma_A = C + R = 87.1\ \text{MPa}$", 87.1, s1, 1)
check("P3 sigma_2 (MPa)", KEY, r"$\sigma_B = C - R = -47.1\ \text{MPa}$", -47.1, s2_, 1)
check("P3 phi_p (deg)", KEY, r"so $2\phi_p = 26.6°$ and $\phi_p = 13.3°$", 13.3, phi, 1)
check("P3 crack line (deg from x)", KEY, r"$13.3° + 90° = 103.3°$ from $x$", 103.3, phi + 90, 1)
eig = np.linalg.eigvalsh(np.array([[sx, txy], [txy, sy]]))
second("P3 sigma_1 from the eigenvalues (MPa)", eig.max(), s1, 1e-9)
t = math.radians(2 * phi)
second("P3 Eq. (3-8) at phi_p gives sigma_1 (MPa)",
       C + (sx - sy) / 2 * math.cos(t) + txy * math.sin(t), s1, 1e-9)
second("P3 invariant sigma_1 + sigma_2 = sigma_x + sigma_y", s1 + s2_, sx + sy, 1e-9)

# ---------------------------------------------- Homework 1, Problem 4
xB, xC, Fd = 1.2, 3.0, 700.0
By = Fd * xC / xB
Ay = Fd - By
MBd = Ay * xB
check("P4 R_B (N)", KEY, "$R_B = 1750$ N up", 1750, By, 0)
check("P4 R_Ay (N)", KEY, "so $R_{Ay} = -1050$ N", -1050, Ay, 0)
check("P4 M at B (N m)", KEY, r"= -1260\ \text{N m}$;", -1260, MBd, 0)
second("P4 moments about B balance (N m)", -Ay * xB - Fd * (xC - xB), 0.0, 1e-9)
second("P4 closure at the tip (N m)", MBd + (Ay + By) * (xC - xB), 0.0, 1e-9)

# ---------------------------------------------- L4 monitor arm
m, g, la = 6.0, 9.81, 0.40
Wm = m * g
check("L4 weight (N)", L4, r"= 58.86\ \text{N}", 58.86, Wm, 2)
check("L4 moment at the clamp (N m)", L4, r"(58.86\ \text{N})(0.40\ \text{m}) = 23.5\ \text{N m}", 23.5, Wm * la, 1)
check("L4 moment from the printed W and l (N m)", L4, r"(58.86\ \text{N})(0.40\ \text{m}) = 23.5\ \text{N m}",
      23.5, 58.86 * 0.40, 1)
check("L4 the tool's wrong answer (N m)", L4, "it answers 2.4 N m", 2.4, m * la, 1)

# ---------------------------------------------- Lab 2
Tl, dl, ll, E, nu = 1000.0, 10.0, 80.0, 10000.0, 0.24   # N mm, mm, mm, MPa
tau_l = 16 * Tl / (math.pi * dl ** 3)
G = E / (2 * (1 + nu))
Jl = math.pi * dl ** 4 / 32
theta = Tl * ll / (G * Jl)
check("Lab hand shear (MPa)", LABKEY, r"= 5.09\ \text{MPa}$", 5.09, tau_l, 2)
check("Lab G (MPa)", LABKEY, r"= 4032\ \text{MPa}$", 4032, G, 0)
check("Lab J (mm^4)", LABKEY, r"= 981.7\ \text{mm}^4$", 981.7, Jl, 1)
check("Lab twist (rad)", LABKEY, r"= 0.0202\ \text{rad}", 0.0202, theta, 4)
check("Lab twist (deg)", LABKEY, r"= 1.16°$", 1.16, math.degrees(theta), 2)
check("Lab Ansys run 1.1 percent high", LABKEY, "about 5.15 MPa (1.1 percent high)",
      1.1, (5.15 / tau_l - 1) * 100, 1)
check("Lab Ansys principal 1.9 percent high", LABKEY, "about 5.19 MPa (1.9 percent high)",
      1.9, (5.19 / tau_l - 1) * 100, 1)
check("Lab von Mises for pure shear (MPa)", LABKEY, r"$\sqrt{3}\,\tau = 8.8$ MPa",
      8.8, math.sqrt(3) * tau_l, 1)
second("Lab shear from Tr/J (MPa)", Tl * (dl / 2) / Jl, tau_l, 1e-9)

# ---------------------------------------------- interactive pieces (slides/week02-pieces.js)
# The fixed pieces against the numbers their slides state, then every problem
# number 0 to 9999 of each seeded piece: sensible, checked a second way, and
# identical in the JavaScript (run under Node) and in week02_pieces_ref.py.
import json
import shutil
import subprocess
import week02_pieces_ref as ref

PIECES = "slides/week02-pieces.js"
L4DECK = "slides/l4-ai-in-engineering-pre-class.html"
up, down = ref.belt("up", 300), ref.belt("down", 300)
check("Belt piece: M at pulley 1, belt down (N m)", DECK, "It shrinks, from 165 to 105 N·m", 165, down["M"][0], 0)
check("Belt piece: M at pulley 1, belt up (N m)", DECK, "It shrinks, from 165 to 105 N·m", 105, up["M"][0], 0)
check("Belt piece: R_A with belt 2 up (kN)", DECK, r"falls from 1.65 to 1.05 kN", 1.05, up["RA"], 2)
check("Belt piece feedback: belt up (N m)", PIECES, "from 165 to 105 N·m. The upward pull", 105, up["Mmax"], 0)
second("Belt piece, belt down, equals L3 Example 1 M at pulley 2 (N m)", down["M"][1], M2)
second("Belt piece, belt up, equals check-yourself Q1 M at pulley 2 (N m)", up["M"][1], M2q)
check("Books piece: piled (N m)", DECK, "Twice as large when piled: 40 N·m against 20 N·m", 40, ref.books(0), 0)
check("Books piece: spread (N m)", DECK, "Twice as large when piled: 40 N·m against 20 N·m", 20, ref.books(1), 0)
check("Books piece feedback: spread (N m)", PIECES, "spread end to end gives 20 N", 20, ref.books(1), 0)


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


bad_shaft = bad_crit = bad_arm = 0
most_tries = 0
for p in range(10000):
    s = ref.shaft(p)
    most_tries = max(most_tries, s["tries"])
    L_, a_, b_, f1, f2 = s["L"], s["a"], s["b"], s["F1"] / 1000, s["F2"] / 1000     # mm, kN
    ok = (300 <= L_ <= 600 and 0 < a_ < b_ < L_ and 0.6 <= f1 <= 3.0 and 0.6 <= f2 <= 3.0
          and s["RA"] > 0 and s["RB"] > 0
          and abs(s["RA"] + s["RB"] - f1 - f2) < 1e-9                                 # vertical forces
          and abs(s["RB"] * L_ - f1 * a_ - f2 * b_) < 1e-6                             # moments about A
          and abs(s["RB"] * (L_ - a_) - f2 * (b_ - a_) - s["M1"]) < 1e-6               # M1 from the right piece
          and abs(s["RA"] * b_ - f1 * (b_ - a_) - s["M2"]) < 1e-6                      # M2 from the left piece
          and abs(s["M1"] - s["M2"]) >= 0.1 * s["Mmax"] and 20 < s["Mmax"] < 2000
          and all(rel(v, s["RA"]) >= 0.03 for v in s["mistakesRA"].values())
          and all(rel(v, s["Mmax"]) >= 0.03 for v in s["mistakesM"].values()))
    bad_shaft += not ok

    c = ref.critical(p)
    most_tries = max(most_tries, c["tries"])
    Lc, loads = c["L"], c["loads"]
    xs = [x for x, _ in loads]
    sp = sum(P for _, P in loads)
    spans = [b2 - a2 for a2, b2 in zip([0] + xs, xs + [Lc])]
    area = 0.0
    m_by_area = []
    for k, x in enumerate(xs):                       # M at each load = area under V from A
        area += c["V_L"][k] * spans[k]
        m_by_area.append(area)
    closure = area + c["V_L"][-1] * spans[-1]        # area under V over the whole span
    mags = [abs(m) for m in c["M_L"]]
    others = [m for j, m in enumerate(mags) if j != c["best"]]
    verdicts = [ref.verdict(c, sec) for sec in ref.sections(c)]
    vb, va = c["V_L"][c["best"]], c["V_L"][c["best"] + 1]
    ok = (len(loads) in (2, 3) and all(0 < x < Lc for x in xs)
          and all(b2 - a2 >= 0.2 * Lc for a2, b2 in zip(xs, xs[1:]))
          and all(500 <= abs(P) <= 3000 for _, P in loads)
          and c["RA_L"] + c["RB_L"] + Lc * sp == 0                                    # vertical forces
          and c["RB_L"] + sum(P * x for x, P in loads) == 0                            # moments about A
          and all(abs(m1 - m2) < 1e-6 * max(abs(m1), 1) for m1, m2 in zip(c["M_L"], m_by_area))
          and abs(closure) < 1e-6 and 10 * mags[c["best"]] >= 12 * max(others)
          and verdicts.count("right") == 1 and (vb > 0) != (va > 0))
    bad_crit += not ok

    a = ref.arm(p)
    vals = [a["M"]] + list(a["mistakes"].values())
    ok = (3 <= a["m"] <= 9 and 0.25 <= a["l"] <= 0.6 and abs(a["M"] - a["m"] * 9.81 * a["l"]) < 1e-12
          and (abs(a["says"] - a["M"]) < 1e-12) == (a["tool"] == "right")
          and all(rel(v1, v2) > 0.015 for i, v1 in enumerate(vals) for v2 in vals[i + 1:]))
    bad_arm += not ok
second("Shaft piece: problems 0 to 9999 failing a check", bad_shaft, 0)
second("Critical-section piece: problems 0 to 9999 failing a check", bad_crit, 0)
second("Monitor-arm piece: problems 0 to 9999 failing a check", bad_arm, 0)
second("Seeded pieces: most redraws any problem needed is under 200", float(most_tries < 200), 1.0)

node = shutil.which("node")
if node is None:
    rows.append(("JavaScript against Python, every problem", "(node not found)", "-", "-", "skipped"))
else:
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)

    def same(x, y):
        if isinstance(x, dict) and isinstance(y, dict):
            return x.keys() == y.keys() and all(same(x[k], y[k]) for k in x)
        if isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)):
            return len(x) == len(y) and all(same(u, v) for u, v in zip(x, y))
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
            return x == y or rel(x, y) < 1e-12
        return x == y

    diff_shaft = sum(not same(js["shaft"][p], ref.shaft(p)) for p in range(10000))
    diff_crit = 0
    for p in range(10000):
        c, j = ref.critical(p), js["critical"][p]
        loads_js = [(ld["x"], ld["P"]) for ld in j["loads"]]
        verdicts = [ref.verdict(c, sec) for sec in ref.sections(c)]
        diff_crit += not (same(loads_js, c["loads"]) and all(same(j[k], c[k]) for k in
                          ("L", "RA_L", "RB_L", "V_L", "M_L", "best", "tries")) and j["verdicts"] == verdicts)
    diff_arm = sum(not same(js["arm"][p], ref.arm(p)) for p in range(10000))
    diff_fixed = sum(not same({k: v for k, v in js["belt"][d + str(b)].items() if k in ("RA", "RB", "V", "M", "best", "Mmax")},
                              ref.belt(d, b)) for d in ("down", "up") for b in range(150, 351, 10))
    diff_fixed += sum(not same(js["books"][str(i)], ref.books(i / 20)) for i in range(21))
    second("Shaft piece: problems where JavaScript and Python differ", diff_shaft, 0)
    second("Critical-section piece: problems where they differ", diff_crit, 0)
    second("Monitor-arm piece: problems where they differ", diff_arm, 0)
    second("Belt and books pieces: states where they differ", diff_fixed, 0)

# ---------------------------------------------- printed lines (slides/week02-pieces.js)
# Every number a piece prints in a worked line, recomputed in exact fractions
# from the numbers printed beside it, for every problem number 0 to 9999: the
# monitor arm's hand calculation, the shaft's worked solution, and the
# critical-section piece's shear labels against its printed loads. A printed
# result must be the exact one rounded to the printed decimals, a tie away
# from zero, as a calculator rounds. The lines checked are Node's when Node
# runs, and must then match week02_pieces_ref.py's to the character.
import re
from fractions import Fraction

NUM = r"(−?\d+(?:\.\d+)?)"


def val(text):
    return Fraction(text.replace("−", "-"))


def rounds_to(printed, exact):
    """True when the printed number is `exact` rounded to its own decimals."""
    d = len(printed.split(".")[1]) if "." in printed else 0
    n = math.floor(abs(exact) * 10 ** d + Fraction(1, 2))
    return val(printed) == (n if exact >= 0 else -n) / Fraction(10) ** d


ARM_RIGHT = re.compile(rf"Right: M = W l = {NUM}\({NUM}\) = {NUM} N·m\. Now check the tool\.")
ARM_SOL = re.compile(rf"W = m g = {NUM}\(9\.81\) = {NUM} N\. M = W l = {NUM}\({NUM}\) = {NUM} N·m\.")
SHAFT_STEPS = [
    re.compile(rf"1\. Moments about B: R_A \({NUM} mm\) = \({NUM} kN\)\({NUM} mm\) \+ \({NUM} kN\)\({NUM} mm\), "
               rf"so R_A = {NUM} kN\. Then R_B = {NUM} − {NUM} = {NUM} kN\."),
    re.compile(rf"2\. M under pulley 1 = R_A a = \({NUM} kN\)\({NUM} mm\) = {NUM} N·m \(kN times mm is N·m\)\."),
    re.compile(rf"3\. M under pulley 2 = R_B \(L − b\) = \({NUM} kN\)\({NUM} mm\) = {NUM} N·m\."),
    re.compile(rf"4\. The larger, {NUM} N·m, is under pulley ([12]): the critical section\."),
]


def arm_printed_ok(a, lines):
    r, s = ARM_RIGHT.fullmatch(lines["right"]), ARM_SOL.fullmatch(lines["solution"])
    if not (r and s):
        return False
    W, l, M = r.groups()
    m_, W1, W2, l2, M2 = s.groups()
    return (val(m_) == Fraction(round(a["m"] * 2), 2) and val(l) == Fraction(round(a["l"] * 20), 20)
            and rounds_to(W1, val(m_) * Fraction("9.81")) and W == W1 == W2 and l == l2 and M == M2
            and rounds_to(M, val(W) * val(l)))


def shaft_printed_ok(s, lines):
    ms = [rx.fullmatch(t) for rx, t in zip(SHAFT_STEPS, lines)]
    if len(lines) != 4 or not all(ms):
        return False
    L_, F1_, La, F2_, Lb, RA, S, RA1, RB = ms[0].groups()
    RA2, a_, M1 = ms[1].groups()
    RB3, Lb3, M2 = ms[2].groups()
    Mx, k = ms[3].groups()
    L0, a0, b0 = Fraction(s["L"]), Fraction(s["a"]), Fraction(s["b"])        # mm, exact halves
    larger = "1" if val(M1) > val(M2) else "2"
    return (val(L_) == L0 and val(La) == L0 - a0 and val(Lb) == L0 - b0 and val(a_) == a0 and Lb3 == Lb
            and val(F1_) == Fraction(s["F1"], 1000) and val(F2_) == Fraction(s["F2"], 1000)
            and rounds_to(RA, (val(F1_) * val(La) + val(F2_) * val(Lb)) / val(L_))       # kN mm / mm = kN
            and rounds_to(S, val(F1_) + val(F2_)) and RA1 == RA2 == RA and RB3 == RB
            and rounds_to(RB, val(S) - val(RA))
            and rounds_to(M1, val(RA2) * val(a_)) and rounds_to(M2, val(RB3) * val(Lb3))   # kN mm = N m
            and val(Mx) == max(val(M1), val(M2)) and k == larger and (k == "1") == (s["where"] == "p1"))


def shear_labels_ok(c, steps):
    """Each span's printed V is its exact V rounded, and follows from the loads
    as the diagram prints them: V = R_A on the first span, each force steps V
    by its own printed size and direction, and the last span's V is -R_B."""
    ms = [re.fullmatch(rf"{NUM} kN", st["label"]) for st in steps]
    if len(steps) != len(c["V_L"]) or not all(ms):
        return False
    V = [val(m_.group(1)) for m_ in ms]                                       # kN
    P = [val(ref.kN(abs(Pn)).split()[0]) * (1 if Pn > 0 else -1) for _, Pn in c["loads"]]   # kN, up positive
    X, Lm = [Fraction(x) / 1000 for x, _ in c["loads"]], Fraction(c["L"]) / 1000              # m
    RA = -sum(p * (Lm - x) for p, x in zip(P, X)) / Lm
    RB = -sum(p * x for p, x in zip(P, X)) / Lm
    return (all(rounds_to(m_.group(1), Fraction(v) / c["L"] / 1000) for m_, v in zip(ms, c["V_L"]))
            and V[0] == RA and V[-1] == -RB and all(V[k + 1] - V[k] == P[k] for k in range(len(P))))


# Glyph advances of DejaVu Sans, in ems: wider than Source Sans Pro, Segoe UI,
# Helvetica or Arial, the fonts the deck asks for, so a label that fits here fits.
EM = {**dict.fromkeys("0123456789", 0.636), ".": 0.318, " ": 0.318, "k": 0.579, "N": 0.748, "−": 0.838, "V": 0.684}


def text_box(x, y, text, font, anchor):
    w = sum(EM[ch] for ch in text) * font
    left = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
    return left, y - 0.8 * font, left + w, y + 0.1 * font


def shear_drawing_ok(steps):
    """Every step at least 12 units from the axis on its own side; every label
    inside the drawing, over its own span, under the loads' labels (which end
    at y = 128) and clear of the other labels and of the axis name V."""
    sh = ref.SHEAR
    boxes = [text_box(6, sh["axis"] + 6, "V", 16, "start")]
    for k, st in enumerate(steps):
        h = sh["axis"] - st["y"]
        b = text_box(st["lx"], st["ly"], st["label"], sh["font"], st["anchor"])
        lo, hi = (0 if k == 0 else st["x0"]), (520 if k == len(steps) - 1 else st["x1"])
        if not (abs(h) >= sh["least"] - 1e-9 and (h > 0) == (st["V"] > 0)
                and lo <= b[0] and b[2] <= hi and b[1] >= 131 and (b[3] < st["y"] if h > 0 else b[1] > st["y"])):
            return False
        boxes.append(b)
    return not any(p[0] < q[2] + 2 and q[0] < p[2] + 2 and p[1] < q[3] and q[1] < p[3]
                   for i, p in enumerate(boxes) for q in boxes[i + 1:])


if node is not None:
    arm_lines, shaft_lines, shear = js["armLines"], js["shaftLines"], js["shear"]
    second("Printed lines: problems where JavaScript and Python print differently",
           sum(arm_lines[p] != ref.arm_lines(ref.arm(p)) or shaft_lines[p] != ref.shaft_lines(ref.shaft(p))
               or not same(shear[p], ref.shear_steps(ref.critical(p))) for p in range(10000)), 0)
else:
    arm_lines = [ref.arm_lines(ref.arm(p)) for p in range(10000)]
    shaft_lines = [ref.shaft_lines(ref.shaft(p)) for p in range(10000)]
    shear = [ref.shear_steps(ref.critical(p)) for p in range(10000)]
second("Monitor-arm piece: problems whose hand calculation does not reproduce",
       sum(not arm_printed_ok(ref.arm(p), arm_lines[p]) for p in range(10000)), 0)
second("Shaft piece: problems whose worked solution does not reproduce",
       sum(not shaft_printed_ok(ref.shaft(p), shaft_lines[p]) for p in range(10000)), 0)
second("Critical-section piece: problems whose shear labels do not follow from the loads",
       sum(not shear_labels_ok(ref.critical(p), shear[p]) for p in range(10000)), 0)
second("Critical-section piece: problems with a step too near the axis or a label out of place",
       sum(not shear_drawing_ok(shear[p]) for p in range(10000)), 0)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<30} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<30} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
