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
check("E1 Part A and the two longest problems (min)", E1, "add up to 30 to 36 minutes", 36, in_class, 0)
check("E1 Part A and the two shortest problems (min)", E1, "add up to 30 to 36 minutes", 30, sum(a) + sum(sorted(b)[:2]), 0)
second("E1 in-class work at most 80 percent of 50 minutes", float(in_class <= 0.8 * 50), 1.0)
check("E1 take-home part, the other three problems (min)", "index.md",
      "the other three, 30 to 36 minutes", 30, sum(sorted(b)[:3]), 0)
check("E1 take-home part, longest three problems (min)", "index.md",
      "the other three, 30 to 36 minutes", 36, sum(sorted(b)[-3:]), 0)

# ======================================================= Exam 1, Part A
for q, letter in (("A1", "d"), ("A2", "c"), ("A3", "b"), ("A4", "a"), ("A5", "b"), ("A6", "d")):
    text_present(f"E1 {q} answer ({letter})", K1, f"**{q}: ({letter}).**")
s_first, s_second = 6 / (60 * 20 ** 2), 6 / (20 * 60 ** 2)
second("E1 A2 ratio of bending stresses", s_second / s_first, 1 / 3)
check("E1 A3 length for a 10 percent ratio (l/h)", K1, "which equals 0.10 at $l = 2.5h$", 2.5, 1 / (4 * 0.10), 1)
h_, l_ = 1.0, 2.5
second("E1 A3 ratio at l = 2.5h from the two stress formulas",
       (3 / (2 * h_)) / (6 * l_ / h_ ** 2), 0.10)
second("E1 A5 tip deflection ratio", 2 ** 3 / 2 ** 4, 0.5)

# ================================================== Exam 1, B1 solar-panel rail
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
check("B2 sigma_A (MPa)", K1, r"so $\sigma_A = 30 + 50 = 80\ \text{MPa}$", 80, C + R, 0)
check("B2 sigma_B (MPa)", K1, r"$\sigma_B = 30 - 50 = -20\ \text{MPa}$", -20, C - R, 0)
check("B2 phi_p (deg)", K1, r"so $2\phi_p = -36.9°$ and $\phi_p = -18.4°$", -18.4, phi_p, 1)
check("B2 sigma at phi_p is sigma_A (MPa)", K1, "(-30)(-0.6) = 80$ MPa", 80, sigma_phi(sx, sy, txy, phi_p), 0)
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

# =================================================== Exam 1, B5 auger extension shaft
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

# ======================================================= Exam 2
E2, K2 = "exam-2-practice.md", "exam-2-practice-key.md"
sqrt, log10, pi = math.sqrt, math.log10, math.pi

# ------------------------------------------------------- Exam 2, time
a2, b2 = minutes(E2)
total2 = sum(a2) + sum(b2)
second("E2 eight questions and six problems", 10 * len(a2) + len(b2), 86)
check("E2 Part A minutes", E2, "## Part A: multiple choice (about 14 minutes)", 14, sum(a2), 0)
check("E2 Part B minutes", E2, "## Part B: problems (about 104 minutes)", 104, sum(b2), 0)
check("E2 total minutes", E2, "together they add up to 118 minutes of the 3 hours", 118, total2, 0)
check("E2 total minutes, exams page", "index.md", "takes about 118 minutes of the 3", 118, total2, 0)
second("E2 at most two thirds of the 180 minutes", float(total2 <= 180 * 2 / 3), 1.0)

# ------------------------------------------------------- Exam 2, Part A
for q, letter in (("A1", "d"), ("A2", "b"), ("A3", "a"), ("A4", "d"),
                  ("A5", "c"), ("A6", "b"), ("A7", "a"), ("A8", "c")):
    text_present(f"E2 {q} answer ({letter})", K2, f"**{q}: ({letter}).**")
check("E2 A1 ratio of the two factors", K2, r"The ratio is $2/\sqrt{3} = 1.15$", 1.15, 2 / sqrt(3), 2)
check("E2 A1 option (d)", E2, "- (d) 1.15", 1.15, 2 / sqrt(3), 2)
check("E2 A1 option (b), the inverse", E2, "- (b) 0.87", 0.87, sqrt(3) / 2, 2)
check("E2 A1 option (a), S_sy/S_y by distortion energy", E2, "- (a) 0.58", 0.58, 1 / sqrt(3), 2)
check("E2 A1 key, option (a)", K2, "Choice (a), 0.58, is", 0.58, 1 / sqrt(3), 2)
sA, sB, Sut, Suc = 60.0, -120.0, 200.0, 750.0
check("E2 A2 Coulomb-Mohr n", K2, "so $n = 2.17$ ([§5-9", 2.17, 1 / (sA / Sut - sB / Suc), 2)
check("E2 A2 option (b), Coulomb-Mohr", E2, "- (b) 2.17", 2.17, 1 / (sA / Sut - sB / Suc), 2)
check("E2 A2 option (a), S_ut for both", E2, "- (a) 1.11", 1.11, 1 / (sA / Sut - sB / Sut), 2)
check("E2 A2 option (c), S_ut/sigma_A", E2, "- (c) 3.33", 3.33, Sut / sA, 2)
check("E2 A2 option (d), sign of sigma_B lost", E2, "- (d) 7.14", 7.14, 1 / (sA / Sut + sB / Suc), 2)
check("E2 A3 Goodman n_f", K2, "so $n_f = 3.0$ ([§6-13", 3.0, 1 / (50 / 200 + 50 / 600), 1)
check("E2 A3 option (a), Goodman", E2, "- (a) 3.0", 3.0, 1 / (50 / 200 + 50 / 600), 1)
check("E2 A3 option (b), S_e/sigma_a", E2, "- (b) 4.0", 4.0, 200 / 50, 1)
check("E2 A3 option (c), S_ut/(sigma_a + sigma_m)", E2, "- (c) 6.0", 6.0, 600 / 100, 1)
check("E2 A3 option (d), S_ut/sigma_m", E2, "- (d) 12.0", 12.0, 600 / 50, 1)
D5 = 2e4 / 1e5 + 1e5 / 5e5
check("E2 A5 damage", K2, "= 0.2 + 0.2 = 0.4$", 0.4, D5, 1)
check("E2 A5 cycles left (1e4)", K2, r"$0.6 \times 10^5 = 6 \times 10^4$ cycles", 6, (1 - D5) * 1e5 / 1e4, 0)
p6, d6, t6 = 2.0, 400.0, 5.0
check("E2 A6 r_i/t", K2, "$r_i/t = 200/5 = 40$", 40, d6 / 2 / t6, 0)
check("E2 A6 hoop stress (MPa)", K2, r"(2 \times 5) = 80$ MPa", 80, p6 * d6 / (2 * t6), 0)
check("E2 A6 longitudinal stress (MPa)", K2, r"$\sigma_l = p d_i/(4t) = 40$ MPa", 40, p6 * d6 / (4 * t6), 0)
check("E2 A6 largest shear (MPa)", K2, r"$\tau_{\max} = (\sigma_1 - \sigma_3)/2 = 40$ MPa", 40, (p6 * d6 / (2 * t6) - 0) / 2, 0)
check("E2 A6 option (a), in-plane shear (MPa)", E2, "- (a) 20 MPa", 20, (80 - 40) / 2, 0)
check("E2 A6 option (b), largest shear (MPa)", E2, "- (b) 40 MPa", 40, (80 - 0) / 2, 0)


def numeric_options_ascending(page):
    """Every all-numeric option list in Part A runs in ascending order."""
    text = (HERE / page).read_text(encoding="utf-8")
    part_a = text.split("## Part B")[0]
    bad = []
    for block in re.split(r"^\*\*A\d+\*\*", part_a, flags=re.M)[1:]:
        opts = re.findall(r"^- \([a-d]\) (.*)$", block, re.M)
        nums = []
        for o in opts:
            m = re.fullmatch(r"\$?([0-9.]+)(?: \\times 10\^(\d+))?\$?(?: MPa)?", o.strip())
            if not m:
                nums = None
                break
            nums.append(float(m.group(1)) * 10 ** int(m.group(2) or 0))
        if nums and nums != sorted(nums):
            bad.append(opts)
    return float(not bad)


second("E2 numeric options in ascending order", numeric_options_ascending(E2), 1.0)


def fit_pressure(E, delta, R, ro, ri):
    return E * delta / (2 * R ** 3) * ((ro ** 2 - R ** 2) * (R ** 2 - ri ** 2) / (ro ** 2 - ri ** 2))


second("E2 A8 torque ratio for twice the interference",
       fit_pressure(207e3, 0.02, 20, 50, 0) / fit_pressure(207e3, 0.01, 20, 50, 0), 2.0)

# ------------------------------------------------ Exam 2, B1 solar-panel post
d, F, H, a, Sy = 60.0, 1500.0, 2000.0, 600.0, 250.0
M, T = F * H, F * a
sx = 32 * M / (pi * d ** 3)
txy = 16 * T / (pi * d ** 3)
C, R = sx / 2, math.hypot(sx / 2, txy)
s1, s3 = C + R, C - R
sv = sqrt(sx ** 2 + 3 * txy ** 2)
nM, nD = Sy / (s1 - s3), Sy / sv
check("E2 B1 bending moment (kN m)", K2, r"(2.0\ \text{m}) = 3.0\ \text{kN m}", 3.0, M / 1e6, 1)
check("E2 B1 torque (kN m)", K2, r"(0.6\ \text{m}) = 0.90\ \text{kN m}", 0.90, T / 1e6, 2)
check("E2 B1 bending stress (MPa)", K2, r"{\pi (60\ \text{mm})^3} = 141.5", 141.5, sx, 1)
check("E2 B1 torsional shear (MPa)", K2, r"{\pi (60\ \text{mm})^3} = 21.2", 21.2, txy, 1)
check("E2 B1 circle center (MPa)", K2, r"$C = \sigma_x/2 = 70.7$ MPa", 70.7, C, 1)
check("E2 B1 circle radius (MPa)", K2, r"$R = \sqrt{70.7^2 + 21.2^2} = 73.9$ MPa", 73.9, R, 1)
check("E2 B1 sigma_A = sigma_1 (MPa)", K2, r"$\sigma_A = C + R = 144.6$", 144.6, s1, 1)
check("E2 B1 sigma_B = sigma_3 (MPa)", K2, r"$\sigma_B = C - R = -3.1$ MPa", -3.1, s3, 1)
check("E2 B1 largest shear (MPa)", K2, r"$\tau_{\max} = (\sigma_1 - \sigma_3)/2 = 73.9$ MPa", 73.9, (s1 - s3) / 2, 1)
check("E2 B1 sigma_1 - sigma_3 (MPa)", K2, r"\dfrac{250}{147.7} = 1.69", 147.7, s1 - s3, 1)
check("E2 B1 n, maximum shear stress", K2, r"\dfrac{250}{147.7} = 1.69", 1.69, nM, 2)
check("E2 B1 von Mises (MPa)", K2, r"\sqrt{141.5^2 + 3(21.2)^2} = 146.2", 146.2, sv, 1)
check("E2 B1 n, distortion energy", K2, r"$n = S_y/\sigma' = 250/146.2 = 1.71$", 1.71, nD, 2)
check("E2 B1 the two differ by (percent)", K2, "They differ by 1 percent", 1, 100 * (nD - nM) / nM, 0)
check("E2 B1 diameter for n = 2.5 (mm)", K2, r"(2.5/1.71)^{1/3} = 68.1$ mm", 68.1, d * (2.5 / nD) ** (1 / 3), 1)
check("E2 B1 sigma'/sigma_x", K2, r"\sqrt{1 + 3(21.2/141.5)^2} = 1.03", 1.03, sv / sx, 2)
A_ = pi * d ** 2 / 4
check("E2 B1 transverse shear at the axis points (MPa)", K2, "= 21.2 + 0.7 = 21.9", 0.7, 4 * F / (3 * A_), 1)
check("E2 B1 total shear at the axis points (MPa)", K2, "= 21.2 + 0.7 = 21.9", 21.9, txy + 4 * F / (3 * A_), 1)
check("E2 B1 von Mises at the axis points (MPa)", K2, r"\sqrt{3}(21.9) = 38.0", 38.0, sqrt(3) * (txy + 4 * F / (3 * A_)), 1)
second("E2 B1 von Mises from the principal stresses", sqrt(s1 ** 2 - s1 * s3 + s3 ** 2), sv)
second("E2 B1 invariant sigma_A + sigma_B = sigma_x", s1 + s3, sx)
second("E2 B1 invariant sigma_A sigma_B = -tau^2", s1 * s3, -txy ** 2)
second("E2 B1 n at the new diameter", Sy / (sv * (d / (d * (2.5 / nD) ** (1 / 3))) ** 3), 2.5)

# ------------------------------------------------------- Exam 2, B2 cast-iron shaft
d, M, T, Kt, Kts, Sut, Suc = 25.0, 120e3, 80e3, 1.8, 1.5, 210.0, 750.0
s0, t0 = 32 * M / (pi * d ** 3), 16 * T / (pi * d ** 3)
sx, txy = Kt * s0, Kts * t0
C, R = sx / 2, math.hypot(sx / 2, txy)
sA, sB = C + R, C - R
nMM, nCM = Sut / sA, 1 / (sA / Sut - sB / Suc)
cA, cB = -C + R, -C - R
term1, term2 = (Suc - Sut) * cA / (Suc * Sut), -cB / Suc
nMM2 = 1 / (term1 + term2)
check("E2 B2 nominal bending (MPa)", K2, r"{\pi (25\ \text{mm})^3} = 78.2", 78.2, s0, 1)
check("E2 B2 nominal torsion (MPa)", K2, r"{\pi (25\ \text{mm})^3} = 26.1", 26.1, t0, 1)
check("E2 B2 sigma_x at the fillet (MPa)", K2, r"\pm 1.8(78.2) = \pm 140.8", 140.8, sx, 1)
check("E2 B2 tau_xy at the fillet (MPa)", K2, r"K_{ts}\tau_0 = 1.5(26.1) = 39.1", 39.1, txy, 1)
check("E2 B2 center (MPa)", K2, r"= 70.4 \pm 80.5", 70.4, C, 1)
check("E2 B2 radius (MPa)", K2, r"= 70.4 \pm 80.5", 80.5, R, 1)
check("E2 B2 tension side sigma_A (MPa)", K2, r"so $\sigma_A = 150.9$ MPa", 150.9, sA, 1)
check("E2 B2 tension side sigma_B (MPa)", K2, r"$\sigma_B = -10.1$ MPa.", -10.1, sB, 1)
check("E2 B2 tension side ratio", K2, r"$|\sigma_B/\sigma_A| = 0.067 \le 1$", 0.067, abs(sB / sA), 3)
check("E2 B2 modified Mohr, tension side", K2, "210/150.9 = 1.39", 1.39, nMM, 2)
check("E2 B2 compression side sigma_A (MPa)", K2, r"$\sigma_A = 10.1$ MPa and $\sigma_B = -150.9$ MPa", 10.1, cA, 1)
check("E2 B2 compression side sigma_B (MPa)", K2, r"$\sigma_A = 10.1$ MPa and $\sigma_B = -150.9$ MPa", -150.9, cB, 1)
check("E2 B2 compression side ratio", K2, r"$|\sigma_B/\sigma_A| = 14.9 > 1$", 14.9, abs(cB / cA), 1)
check("E2 B2 compression side, first term", K2, "= 0.035 + 0.201 = 0.236", 0.035, term1, 3)
check("E2 B2 compression side, second term", K2, "= 0.035 + 0.201 = 0.236", 0.201, term2, 3)
check("E2 B2 compression side, 1/n", K2, "= 0.035 + 0.201 = 0.236", 0.236, term1 + term2, 3)
check("E2 B2 modified Mohr, compression side", K2, "so $n = 4.24$.", 4.24, nMM2, 2)
check("E2 B2 Coulomb-Mohr, first term", K2, "= 0.7188 + 0.0135 = 0.7323", 0.7188, sA / Sut, 4)
check("E2 B2 Coulomb-Mohr, second term", K2, "= 0.7188 + 0.0135 = 0.7323", 0.0135, -sB / Suc, 4)
check("E2 B2 Coulomb-Mohr, 1/n", K2, "= 0.7188 + 0.0135 = 0.7323", 0.7323, 1 / nCM, 4)
check("E2 B2 Coulomb-Mohr n", K2, "so $n = 1.37$.", 1.37, nCM, 2)
check("E2 B2 theories agree within (percent)", K2, "The two theories agree within 2 percent", 2, 100 * (nMM - nCM) / nMM, 0)
s0A = s0 / 2 + math.hypot(s0 / 2, t0)
check("E2 B2 modified Mohr without K_t", K2, "the modified Mohr factor would be 2.44", 2.44, Sut / s0A, 2)
check("E2 B2 margin the fillet costs (percent)", K2, "so the fillet costs 43 percent", 43, 100 * (1 - nMM / (Sut / s0A)), 0)
second("E2 B2 S_ut less than a third of S_uc", float(Sut < Suc / 3), 1.0)
second("E2 B2 tension side is critical", float(nMM < nMM2), 1.0)

# ------------------------------------------------------- Exam 2, B3 pinion shaft
d, M, T, Kt, Kts, q, qs, Sut, Sy = 28.0, 120e3, 60e3, 1.9, 1.5, 0.82, 0.86, 760.0, 630.0
Kf, Kfs = 1 + q * (Kt - 1), 1 + qs * (Kts - 1)
Sep = 0.5 * Sut
ka, kb = 3.04 * Sut ** -0.217, (d / 7.62) ** -0.107
Se = ka * kb * Sep
s0, t0 = 32 * M / (pi * d ** 3), 16 * T / (pi * d ** 3)
sa, tm = Kf * s0, Kfs * t0
sap, smp = sqrt(sa ** 2), sqrt(3 * tm ** 2)
nf = 1 / (sap / Se + smp / Sut)
svmax = sqrt(sa ** 2 + 3 * tm ** 2)
check("E2 B3 K_f", K2, "1 + 0.82(0.9) = 1.738", 1.738, Kf, 3)
check("E2 B3 K_fs", K2, "1 + 0.86(0.5) = 1.43", 1.43, Kfs, 2)
check("E2 B3 S_e' (MPa)", K2, "0.5(760) = 380", 380, Sep, 0)
check("E2 B3 k_a", K2, "3.04(760)^{-0.217} = 0.721", 0.721, ka, 3)
check("E2 B3 k_b", K2, "(28/7.62)^{-0.107} = 0.870", 0.870, kb, 3)
check("E2 B3 S_e (MPa)", K2, "0.721(0.870)(380) = 238", 238, Se, 0)
check("E2 B3 nominal bending (MPa)", K2, r"{\pi (28)^3} = 55.7", 55.7, s0, 1)
check("E2 B3 nominal torsion (MPa)", K2, r"{\pi (28)^3} = 13.9", 13.9, t0, 1)
check("E2 B3 sigma_a (MPa)", K2, "1.738(55.7) = 96.8", 96.8, sa, 1)
check("E2 B3 tau_m (MPa)", K2, "1.43(13.9) = 19.9", 19.9, tm, 1)
check("E2 B3 sigma'_a (MPa)", K2, r"\sqrt{\sigma_a^2 + 3\tau_a^2} = 96.8", 96.8, sap, 1)
check("E2 B3 sigma'_m (MPa)", K2, r"\sqrt{3}(19.9) = 34.5", 34.5, smp, 1)
check("E2 B3 Goodman, alternating term", K2, "= 0.406 + 0.045 = 0.452", 0.406, sap / Se, 3)
check("E2 B3 Goodman, midrange term", K2, "= 0.406 + 0.045 = 0.452", 0.045, smp / Sut, 3)
check("E2 B3 Goodman, 1/n_f", K2, "= 0.406 + 0.045 = 0.452", 0.452, 1 / nf, 3)
check("E2 B3 n_f", K2, "so $n_f = 2.21$.", 2.21, nf, 2)
check("E2 B3 sigma'_max (MPa)", K2, "3(19.9)^2} = 102.7", 102.7, svmax, 1)
check("E2 B3 n_y", K2, "630/102.7 = 6.13", 6.13, Sy / svmax, 2)
check("E2 B3 sigma'_a + sigma'_m (MPa)", K2, r"$\sigma_a' + \sigma_m' = 131.3$ MPa", 131.3, sap + smp, 1)
check("E2 B3 n_y from the sum, conservative", K2, "$630/131.3 = 4.80$", 4.80, Sy / (sap + smp), 2)
second("E2 B3 the sum is never below sigma'_max", float(sap + smp >= svmax), 1.0)
check("E2 B3 bending share of the Goodman sum (percent)", K2, "The bending term is 90 percent", 90, 100 * (sap / Se) * nf, 0)
second("E2 B3 S_e from the rounded factors rounds the same", round(0.721 * 0.870 * 380), round(Se))
second("E2 B3 S_ut below 1400 MPa, so S_e' = 0.5 S_ut", float(Sut <= 1400), 1.0)

# ------------------------------------------------------- Exam 2, B4 crusher shaft
Sut, Se, f = 720.0, 240.0, 0.85
fS = f * Sut
a_sn = fS ** 2 / Se
b_sn = -log10(fS / Se) / 3
N300, N400 = (300 / a_sn) ** (1 / b_sn), (400 / a_sn) ** (1 / b_sn)
d300, d400 = 6.0e3 / N300, 150 / N400
Dw = d300 + d400
check("E2 B4 f S_ut (MPa)", K2, "0.85(720) = 612", 612, fS, 0)
check("E2 B4 a (MPa)", K2, r"\dfrac{612^2}{240} = 1561", 1561, a_sn, 0)
check("E2 B4 b", K2, r"\log\dfrac{612}{240} = -0.1355", -0.1355, b_sn, 4)
check("E2 B4 1/b", K2, "so $1/b = -7.379$", -7.379, 1 / b_sn, 3)
check("E2 B4 life at 300 MPa (1e5)", K2, r"(300/1561)^{-7.379} = 1.93 \times 10^5", 1.93, N300 / 1e5, 2)
check("E2 B4 damage at 300 MPa", K2, r"1.93 \times 10^5 = 0.0311", 0.0311, d300, 4)
check("E2 B4 life at 400 MPa (1e4)", K2, r"(400/1561)^{-7.379} = 2.31 \times 10^4", 2.31, N400 / 1e4, 2)
check("E2 B4 damage at 400 MPa", K2, r"2.31 \times 10^4 = 0.0065", 0.0065, d400, 4)
check("E2 B4 damage per week", K2, "$D = 0 + 0.0311 + 0.0065 = 0.0376$", 0.0376, Dw, 4)
check("E2 B4 life (weeks)", K2, "1/0.0376 = 26.6$ weeks", 26.6, 1 / Dw, 1)
check("E2 B4 heavy feed share (percent)", K2, "0.0311/0.0376 = 83$ percent", 83, 100 * d300 / Dw, 0)
second("E2 B4 line at 1e3 cycles returns f S_ut", a_sn * 1e3 ** b_sn, fS, 1e-6)
second("E2 B4 line at 1e6 cycles returns S_e", a_sn * 1e6 ** b_sn, Se, 1e-6)
second("E2 B4 both lives inside 1e3 to 1e6", float(1e3 < N400 < N300 < 1e6), 1.0)
second("E2 B4 jams cost about a fifth of heavy feed", float(0.15 < d400 / d300 < 0.25), 1.0)
N200 = (200 / a_sn) ** (1 / b_sn)
check("E2 B4 extended line, life at 200 MPa (1e6)", K2, r"a life of $3.84 \times 10^6$", 3.84, N200 / 1e6, 2)
check("E2 B4 extended line, added damage", K2, "add 0.182 to each week", 0.182, 7.0e5 / N200, 3)
check("E2 B4 extended line, life (weeks)", K2, "cut the life to 4.5 weeks", 4.5, 1 / (Dw + 7.0e5 / N200), 1)
second("E2 B4 rounded a and 1/b give the same life at 300 MPa (1e5)",
       round((300 / 1561) ** -7.379 / 1e5, 2), round(N300 / 1e5, 2))

# ------------------------------------------------------- Exam 2, B5 flywheel shrink fit
dsh, OD, l, dd, E, f, Sy, alpha, Treq = 40.0, 100.0, 45.0, 0.030, 207000.0, 0.12, 420.0, 11.7e-6, 400e3
R, ro, delta = dsh / 2, OD / 2, dd / 2
pr = fit_pressure(E, delta, R, ro, 0.0)
Tcap = pi / 2 * f * pr * l * dsh ** 2
st, sr = pr * (ro ** 2 + R ** 2) / (ro ** 2 - R ** 2), -pr
svh = sqrt(st ** 2 - st * sr + sr ** 2)
Fp = pi * f * pr * l * dsh
check("E2 B5 radial interference (mm)", K2, r"$\delta = 0.030/2 = 0.015$ mm", 0.015, delta, 3)
check("E2 B5 interface pressure (MPa)", K2, r"\right] = 65.2\ \text{MPa}$", 65.2, pr, 1)
check("E2 B5 torque capacity (N m)", K2, r"= 885\ \text{N m}$", 885, Tcap / 1e3, 0)
check("E2 B5 torque capacity (1e5 N mm)", K2, r"8.85 \times 10^5\ \text{N mm}", 8.85, Tcap / 1e5, 2)
check("E2 B5 n against slipping", K2, "$n = 885/400 = 2.21$", 2.21, Tcap / Treq, 2)
check("E2 B5 hoop stress at the bore (MPa)", K2, r"{50^2 - 20^2} = 90.0", 90.0, st, 1)
check("E2 B5 radial stress at the bore (MPa)", K2, r"$\sigma_r = -p = -65.2$ MPa.", -65.2, sr, 1)
check("E2 B5 von Mises at the bore (MPa)", K2, "+ 65.2^2} = 135.0", 135.0, svh, 1)
check("E2 B5 n against yielding", K2, "420/135.0 = 3.11", 3.11, Sy / svh, 2)
check("E2 B5 temperature rise (deg C)", K2, r"= 64\ °\text{C}$", 64, dd / (alpha * dsh), 0)
check("E2 B5 press force (kN)", K2, "= 44.2$ kN", 44.2, Fp / 1e3, 1)
check("E2 B5 torque from the press force (N m)", K2, r"(0.020\ \text{m}) = 885$ N m", 885, Fp * dsh / 2 / 1e3, 0)
for nu in (0.25, 0.30):
    dO = pr * R / E * ((ro ** 2 + R ** 2) / (ro ** 2 - R ** 2) + nu)
    dI = pr * R / E * (1 - nu)
    second(f"E2 B5 displacements add to the interference, nu = {nu}", dO + dI, delta, 1e-12)
second("E2 B5 pressure, solid-shaft form", E * delta / (2 * R) * (1 - R ** 2 / ro ** 2), pr, 1e-9)

# ------------------------------------------------------- Exam 2, B6 bike hook
b, h, ri, F, Sy = 6.0, 16.0, 24.0, 400.0, 250.0
ro, rc, A_ = ri + h, ri + h / 2, b * h
rn = h / math.log(ro / ri)
e, ci, co = rc - rn, rn - ri, ro - rn
M = F * rc
sib, sob = M * ci / (A_ * e * ri), -M * co / (A_ * e * ro)
I_ = b * h ** 3 / 12
straight = M * (h / 2) / I_
check("E2 B6 r_o (mm)", K2, "$r_o = r_i + h = 40$ mm", 40, ro, 0)
check("E2 B6 r_c (mm)", K2, "$r_c = r_i + h/2 = 32$ mm", 32, rc, 0)
check("E2 B6 area (mm^2)", K2, r"$A = bh = 96\ \text{mm}^2$", 96, A_, 0)
check("E2 B6 r_n (mm)", K2, r"\dfrac{16}{\ln(40/24)} = 31.322$ mm", 31.322, rn, 3)
check("E2 B6 e (mm)", K2, "$e = r_c - r_n = 0.678$ mm", 0.678, e, 3)
check("E2 B6 c_i (mm)", K2, "$c_i = r_n - r_i = 7.322$ mm", 7.322, ci, 3)
check("E2 B6 c_o (mm)", K2, "$c_o = r_o - r_n = 8.678$ mm", 8.678, co, 3)
check("E2 B6 moment (N mm)", K2, r"$M = F r_c = 400(32) = 12\,800$ N mm", 12800, M, 0)
check("E2 B6 inner fiber, bending (MPa)", K2, "= 60.0 + 4.2 = 64.1$ MPa", 60.0, sib, 1)
check("E2 B6 F/A (MPa)", K2, "= 60.0 + 4.2 = 64.1$ MPa", 4.2, F / A_, 1)
check("E2 B6 inner fiber, total (MPa)", K2, "= 60.0 + 4.2 = 64.1$ MPa", 64.1, sib + F / A_, 1)
check("E2 B6 outer fiber, bending (MPa)", K2, "= -42.7 + 4.2 = -38.5$ MPa", -42.7, sob, 1)
check("E2 B6 outer fiber, total (MPa)", K2, "= -42.7 + 4.2 = -38.5$ MPa", -38.5, sob + F / A_, 1)
check("E2 B6 n against yielding", K2, "250/64.1 = 3.90", 3.90, Sy / (sib + F / A_), 2)
check("E2 B6 I (mm^4)", K2, "6(16)^3/12 = 2048", 2048, I_, 0)
check("E2 B6 straight-beam Mc/I (MPa)", K2, r"12\,800(8)/2048 = 50.0", 50.0, straight, 1)
check("E2 B6 curved over straight", K2, "$60.0/50.0 = 1.20$", 1.20, sib / straight, 2)
check("E2 B6 L30 ratio", K2, r"(6 \times 0.678 \times 24) = 1.20", 1.20, ci * h / (6 * e * ri), 2)
r_ = np.linspace(ri, ro, 400001)
second("E2 B6 r_n by numerical integration", A_ / np.trapezoid(b / r_, r_), rn, 1e-6)
e_r = rc - 31.3
check("E2 B6 e with r_n rounded to 31.3 (mm)", K2, "$e = 0.70$ mm", 0.70, e_r, 2)
check("E2 B6 bending part low by (percent)", K2, "the bending part of $\\sigma_i$ 3 percent low", 3,
      100 * (1 - (M * (31.3 - ri) / (A_ * e_r * ri)) / sib), 0)
second("E2 B6 zero net force from the bending stress",
       np.trapezoid(M * (rn - r_) / (A_ * e * r_) * b, r_), 0.0, 1e-3)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<34} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<34} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
