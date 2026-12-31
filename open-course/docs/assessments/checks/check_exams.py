"""Recompute every number in the practice exams and keys, and sum their times.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the inputs the problem states. Where it is cheap, a result is also
checked a second way: equilibrium, closure of a diagram, an invariant of the
stress transformation, or a second formula. The time estimates in each
practice exam are summed and compared with the time the exam allows.
Exits non-zero on any mismatch or any text not found.

Run from anywhere:  python check_exams.py
"""
import math
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
rows, failures = [], 0


def find_line(page, text):
    for n, line in enumerate((HERE / page).read_text(encoding="utf-8").splitlines(), 1):
        if text in line:
            return n
    return None


def check(label, page, text, written, computed, decimals):
    """written: the number as printed; computed: recomputed here; decimals:
    digits printed after the point, so the tolerance is half the last digit."""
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


def text_present(label, page, text):
    """A statement with no number to recompute (a multiple-choice letter)."""
    global failures
    line = find_line(page, text)
    failures += line is None
    rows.append((label, f"{page}:{line if line else '??'}", "", "", "ok" if line else "MISSING"))


def minutes(page):
    """Time estimates of the Part A questions and the Part B problems."""
    text = (HERE / page).read_text(encoding="utf-8")
    part_a = [int(m) for m in re.findall(r"^\*\*A\d+\*\* \(about (\d+) minutes?\)", text, re.M)]
    part_b = [int(m) for m in re.findall(r"^### B\d+\..*\(about (\d+) minutes\)$", text, re.M)]
    return part_a, part_b


def sigma_phi(sx, sy, txy, phi_deg):
    t = math.radians(2 * phi_deg)
    return (sx + sy) / 2 + (sx - sy) / 2 * math.cos(t) + txy * math.sin(t)


def tau_phi(sx, sy, txy, phi_deg):
    t = math.radians(2 * phi_deg)
    return -(sx - sy) / 2 * math.sin(t) + txy * math.cos(t)


E1, K1 = "exam-1-practice.md", "exam-1-practice-key.md"

# ======================================================= Exam 1, time
a, b = minutes(E1)
in_class = sum(a) + sum(sorted(b)[-2:])
check("E1 number of Part A questions", E1, "Part A has six", 6, len(a), 0)
check("E1 number of Part B problems", E1, "and Part B five problems", 5, len(b), 0)
check("E1 Part A minutes", E1, "## Part A: multiple choice (about 12 minutes)", 12, sum(a), 0)
check("E1 Part A and the two longest problems (min)", E1, "add up to 36 minutes", 36, in_class, 0)
second("E1 in-class work at most 80 percent of 50 minutes", float(in_class <= 0.8 * 50), 1.0)
check("E1 take-home part, the other three problems (min)", "index.md",
      "the other three, about 36 minutes", 36, sum(sorted(b)[:3]), 0)

# ======================================================= Exam 1, Part A
for q, letter in (("A1", "b"), ("A2", "b"), ("A3", "b"), ("A4", "b"), ("A5", "a"), ("A6", "a")):
    text_present(f"E1 {q} answer ({letter})", K1, f"**{q}: ({letter}).**")
s_first, s_second = 6 / (60 * 20 ** 2), 6 / (20 * 60 ** 2)
second("E1 A2 ratio of bending stresses", s_second / s_first, 1 / 3)
check("E1 A3 length for a 10 percent ratio (l/h)", K1, "which equals 0.10 at $l = 2.5h$", 2.5, 1 / (4 * 0.10), 1)
h_, l_ = 1.0, 2.5
second("E1 A3 ratio at l = 2.5h from the two stress formulas",
       (3 / (2 * h_)) / (6 * l_ / h_ ** 2), 0.10)
second("E1 A5 tip deflection ratio", 2 ** 3 / 2 ** 4, 0.5)

# ======================================================= Exam 1, B1 roof rail
q, L, xB = -0.9, 2.0, 1.5                     # kN/m, m, m
W = -q * L
RB = W * (L / 2) / xB
RA = W - RB
x0 = RA / (-q)
Mmax = RA * x0 + q * x0 ** 2 / 2
MB = RA * xB + q * xB ** 2 / 2
VBl = RA + q * xB
check("B1 resultant (kN)", K1, r"= 1.8\ \text{kN}$", 1.8, W, 1)
check("B1 R_B (kN)", K1, r"so $R_B = 1.20\ \text{kN}$ up", 1.20, RB, 2)
check("B1 R_A (kN)", K1, r"so $R_A = 0.60\ \text{kN}$ up", 0.60, RA, 2)
check("B1 V = 0 at (m)", K1, r"at $x = 0.60/0.9 = 0.667\ \text{m}$", 0.667, x0, 3)
check("B1 V just left of B (kN)", K1, r"$V = 0.60 - 0.9(1.5) = -0.75\ \text{kN}$", -0.75, VBl, 2)
check("B1 V just right of B (kN)", K1, r"$-0.75 + 1.20 = 0.45\ \text{kN}$", 0.45, VBl + RB, 2)
check("B1 M_max (N m)", K1, r"= 0.200\ \text{kN m} = 200\ \text{N m}$", 200, Mmax * 1000, 0)
check("B1 M at B (N m)", K1, r"= -0.1125\ \text{kN m} = -112.5\ \text{N m}$", -112.5, MB * 1000, 1)
check("B1 answer, critical section (m)", K1, "the critical section is $x = 0.667$ m", 0.667, x0, 3)
second("B1 closure: V at C", VBl + RB + q * (L - xB), 0.0, 1e-12)
second("B1 M at B from the overhang (kN m)", q * (L - xB) ** 2 / 2, MB, 1e-12)
check("B1 moment changes sign at (m)", K1, "changes sign at $x = 1.333$ m", 1.333, RA / (-q / 2), 3)
second("B1 moments about B balance", RA * xB - W * (xB - L / 2), 0.0, 1e-12)

# ======================================================= Exam 1, B2 weld
sx, sy, txy = 70.0, -10.0, -30.0
phi_w = 30 + 90
s_w, t_w = sigma_phi(sx, sy, txy, phi_w), tau_phi(sx, sy, txy, phi_w)
C, R = (sx + sy) / 2, math.hypot((sx - sy) / 2, txy)
phi_p = 0.5 * math.degrees(math.atan2(2 * txy, sx - sy))
check("B2 normal stress on the weld (MPa)", K1, r"= 30 - 20 + 25.98 = 36.0\ \text{MPa}$", 36.0, s_w, 1)
check("B2 shear on the weld (MPa)", K1, r"= 34.64 + 15.0 = 49.6\ \text{MPa}$", 49.6, t_w, 1)
check("B2 R (MPa)", K1, r"$R = \sqrt{40^2 + (-30)^2} = 50\ \text{MPa}$", 50, R, 0)
check("B2 sigma_1 (MPa)", K1, r"so $\sigma_1 = 30 + 50 = 80\ \text{MPa}$", 80, C + R, 0)
check("B2 sigma_2 (MPa)", K1, r"$\sigma_2 = 30 - 50 = -20\ \text{MPa}$", -20, C - R, 0)
check("B2 phi_p (deg)", K1, r"so $2\phi_p = -36.9°$ and $\phi_p = -18.4°$", -18.4, phi_p, 1)
check("B2 sigma at phi_p is sigma_1 (MPa)", K1, "(-30)(-0.6) = 80$ MPa", 80, sigma_phi(sx, sy, txy, phi_p), 0)
check("B2 sigma on the perpendicular plane (MPa)", K1, r"(-30)\sin 60° = 24.0$ MPa", 24.0,
      sigma_phi(sx, sy, txy, 30), 1)
second("B2 invariant: sum of normal stresses on perpendicular planes", s_w + sigma_phi(sx, sy, txy, 30), sx + sy)
second("B2 weld shear below R", float(abs(t_w) <= R), 1.0)
eig = np.linalg.eigvalsh(np.array([[sx, txy], [txy, sy]]))
second("B2 sigma_1 from the eigenvalues (MPa)", eig.max(), C + R)
second("B2 sigma on the weld from the stress tensor (MPa)",
       float(np.array([math.cos(math.radians(phi_w)), math.sin(math.radians(phi_w))]) @
             np.array([[sx, txy], [txy, sy]]) @
             np.array([math.cos(math.radians(phi_w)), math.sin(math.radians(phi_w))])), s_w)

# ======================================================= Exam 1, B3 robot arm
bo, ho, t = 40.0, 60.0, 3.0
bi, hi = bo - 2 * t, ho - 2 * t
F3, l3 = 300.0, 750.0
I3 = (bo * ho ** 3 - bi * hi ** 3) / 12
M3 = F3 * l3
sig3 = M3 * (ho / 2) / I3
Q3 = bo * (ho / 2) * (ho / 4) - bi * (hi / 2) * (hi / 4)
tau3 = F3 * Q3 / (I3 * 2 * t)
check("B3 M at base (N mm)", K1, r"= 225\,000\ \text{N mm}$.", 225000, M3, 0)
check("B3 I (mm^4)", K1, r"= 273\,852\ \text{mm}^4$.", 273852, I3, 0)
check("B3 sigma_max (MPa)", K1, r"= 24.6\ \text{MPa}$.", 24.6, sig3, 1)
check("B3 Q (mm^3)", K1, r"= 18\,000 - 12\,393 = 5607\ \text{mm}^3$.", 5607, Q3, 0)
check("B3 tau_max (MPa)", K1, r"= 1.02\ \text{MPa}$.", 1.02, tau3, 2)
check("B3 ratio", K1, r"$\tau_{\max}/\sigma_{\max} = 1.02/24.6 = 0.042$", 0.042, tau3 / sig3, 3)
check("B3 web-area estimate (MPa)", K1, r"$300/(2 \times 3 \times 54) = 0.93$ MPa", 0.93, F3 / (2 * t * hi), 2)
check("B3 solid-section ratio h/(4l)", K1, r"$h/(4l) = 0.02$ (A3)", 0.02, ho / (4 * l3), 2)
y = np.linspace(-ho / 2, ho / 2, 200001)
width = np.where(np.abs(y) <= hi / 2, bo - bi, bo)
I_num = float(np.sum(width * y ** 2) * (y[1] - y[0]))
second("B3 I by numerical integration (mm^4)", I_num, I3, 5.0)
yy = y[y >= 0]
Q_num = float(np.sum(np.where(yy <= hi / 2, bo - bi, bo) * yy) * (y[1] - y[0]))
second("B3 Q by numerical integration (mm^3)", Q_num, Q3, 1.0)

# ======================================================= Exam 1, B4 camera slider
F4, l4, q4, E4, I4, lim = 50.0, 1200.0, -0.020, 70000.0, 3.0e4, 1.0
yF = -F4 * l4 ** 3 / (48 * E4 * I4)
yq = 5 * q4 * l4 ** 4 / (384 * E4 * I4)
check("B4 y from the camera (mm)", K1, r"= -0.857\ \text{mm}$.", -0.857, yF, 3)
check("B4 y from the rail weight (mm)", K1, r"= -0.257\ \text{mm}$.", -0.257, yq, 3)
check("B4 total (mm)", K1, r"$y = -0.857 + (-0.257) = -1.114\ \text{mm}$", -1.114, yF + yq, 3)
check("B4 I_min (10^4 mm^4)", K1, r"(1.114/1.0) = 3.34 \times 10^4\ \text{mm}^4$.", 3.34,
      I4 * abs(yF + yq) / lim / 1e4, 2)
check("B4 ratio of the two terms", K1, r"$0.257/0.857 = 0.30$", 0.30, yq / yF, 2)
second("B4 ratio from the symbols", (5 * abs(q4) * l4 / 384) / (F4 / 48), yq / yF)
# second way: integrate EI y'' = M for the combined load
x = np.linspace(0, l4, 120001)
R4 = F4 / 2 + abs(q4) * l4 / 2
M4 = R4 * x + q4 * x ** 2 / 2 - F4 * np.clip(x - l4 / 2, 0, None)
slope = np.concatenate([[0], np.cumsum((M4[1:] + M4[:-1]) / 2 * np.diff(x))]) / (E4 * I4)
defl = np.concatenate([[0], np.cumsum((slope[1:] + slope[:-1]) / 2 * np.diff(x))])
defl -= defl[-1] * x / l4                     # y(0) = 0 and y(l) = 0
second("B4 midspan deflection by integrating M/EI (mm)", float(defl[len(x) // 2]), yF + yq, 1e-5)

# ======================================================= Exam 1, B5 propeller shaft
do, di, T5, l5, G5, Ssy = 30.0, 24.0, 250e3, 1500.0, 79000.0, 200.0
J5 = math.pi * (do ** 4 - di ** 4) / 32
tau5 = T5 * (do / 2) / J5
taui = T5 * (di / 2) / J5
th5 = T5 * l5 / (G5 * J5)
check("B5 J (mm^4)", K1, r"= 46\,950\ \text{mm}^4$.", 46950, J5, 0)
check("B5 tau_max (MPa)", K1, r"= 79.9\ \text{MPa}$", 79.9, tau5, 1)
check("B5 tau at the inside (MPa)", K1, r"= 63.9\ \text{MPa}$.", 63.9, taui, 1)
check("B5 factor of safety", K1, r"= \dfrac{200}{79.9} = 2.50$.", 2.50, Ssy / tau5, 2)
check("B5 twist (rad)", K1, r"= 0.101\ \text{rad} = 5.79°$", 0.101, th5, 3)
check("B5 twist (deg)", K1, r"= 0.101\ \text{rad} = 5.79°$", 5.79, math.degrees(th5), 2)
check("B5 surface shear strain (1e-3)", K1, r"= 1.011 \times 10^{-3}$", 1.011, tau5 / G5 * 1e3, 3)
second("B5 twist from the surface strain (rad)", tau5 / G5 * l5 / (do / 2), th5)
second("B5 inside-to-outside shear ratio", taui / tau5, di / do)
rr = np.linspace(di / 2, do / 2, 200001)
J_num = float(np.sum(2 * math.pi * rr ** 3) * (rr[1] - rr[0]))
second("B5 J by numerical integration (mm^4)", J_num, J5, 5.0)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<34} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<34} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
