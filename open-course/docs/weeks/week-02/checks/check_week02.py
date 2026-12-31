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
check("P3 sigma_1 (MPa)", KEY, r"$\sigma_1 = C + R = 87.1\ \text{MPa}$", 87.1, s1, 1)
check("P3 sigma_2 (MPa)", KEY, r"$\sigma_2 = C - R = -47.1\ \text{MPa}$", -47.1, s2_, 1)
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
check("P4 B_y (N)", KEY, "$B_y = 1750$ N up", 1750, By, 0)
check("P4 A_y (N)", KEY, "so $A_y = -1050$ N", -1050, Ay, 0)
check("P4 M at B (N m)", KEY, r"= -1260\ \text{N m}$;", -1260, MBd, 0)
second("P4 moments about B balance (N m)", -Ay * xB - Fd * (xC - xB), 0.0, 1e-9)
second("P4 closure at the tip (N m)", MBd + (Ay + By) * (xC - xB), 0.0, 1e-9)

# ---------------------------------------------- L4 monitor arm
m, g, la = 6.0, 9.81, 0.40
Wm = m * g
check("L4 weight (N)", L4, r"= 58.9\ \text{N}", 58.9, Wm, 1)
check("L4 moment at the clamp (N m)", L4, r"= 23.5\ \text{N m}", 23.5, Wm * la, 1)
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

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<30} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<30} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
