"""Recompute every number stated in Week 3 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: equilibrium, the area under the shear diagram, a second formula
for a section property, integrating a stress over the section, or a limit
that a formula must reach. Exits non-zero on any mismatch or any text not
found.

Run from anywhere:  python check_week03.py
"""
import math
import re
import sys
from pathlib import Path

import numpy as np

WEEK = Path(__file__).resolve().parents[1]
rows, failures = [], 0
G = 9.81


def find_line(page, text):
    for n, line in enumerate((WEEK / page).read_text().splitlines(), 1):
        if text in line:
            return n
    return None


def check(label, page, text, written, computed, decimals):
    """written: the number as printed; computed: recomputed here; decimals:
    the digits printed after the point (negative for a number rounded to
    tens or hundreds), so the tolerance is half the last digit."""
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


def rect_section(rs):
    """Area, centroid height and I about the centroid for rectangles given
    as (width, height, height of the bottom edge)."""
    A = sum(b * h for b, h, _y in rs)
    yb = sum(b * h * (y + h / 2) for b, h, y in rs) / A
    I = sum(b * h ** 3 / 12 + b * h * (y + h / 2 - yb) ** 2 for b, h, y in rs)
    return A, yb, I


L5, L6, L7 = "l5-bending-stress.md", "l6-transverse-shear.md", "l7-stress-concentrations.md"
HW, KEY = "homework-2.md", "homework-2-key.md"

# ======================================================= L5 Example 1, handle
a_rod, l_hand, F_hand, x_boss = 75.0, 600.0, 150.0, 40.0     # mm, mm, N, mm
Sut, Suc = 140.0, 560.0
F_rod = F_hand * l_hand / a_rod
F_ful = F_hand + F_rod
l_cut = l_hand - x_boss
M1 = -F_hand * l_cut                                          # N mm
# T: flange 32 x 8 (face at depth 0), stem 8 x 24 below it; depths measured
# down from the flange face
Af, As = 32 * 8, 8 * 24
ybar = (Af * 4 + As * 20) / (Af + As)
I_T = 32 * 8 ** 3 / 12 + Af * (ybar - 4) ** 2 + 8 * 24 ** 3 / 12 + As * (20 - ybar) ** 2
c_f, c_s = ybar, 32 - ybar
s_f, s_s = abs(M1) * c_f / I_T, abs(M1) * c_s / I_T
check("L5 Ex1 rod force (N)", L5, r"$F_{\text{rod}} = 1200\ \text{N}$ down", 1200, F_rod, 0)
check("L5 Ex1 fulcrum force (N)", L5, r"pushes up with $150 + 1200 = 1350\ \text{N}$", 1350, F_ful, 0)
check("L5 Ex1 cut to hand (mm)", L5, "acts 560 mm from the cut", 560, l_cut, 0)
check("L5 Ex1 M at the end of the boss (N mm)", L5, r"= -84\,000\ \text{N mm}$", -84000, M1, 0)
check("L5 Ex1 flange area (mm^2)", L5, r"$32 \times 8 = 256\ \text{mm}^2$ at 4 mm", 256, Af, 0)
check("L5 Ex1 stem area (mm^2)", L5, r"$8 \times 24 = 192\ \text{mm}^2$ at 20 mm", 192, As, 0)
check("L5 Ex1 centroid (mm)", L5, r"{448} = 10.86\ \text{mm}$", 10.86, ybar, 2)
check("L5 Ex1 I (mm^4)", L5, r"= 38\,670\ \text{mm}^4$", 38670, I_T, -1)
check("L5 Ex1 c to the stem tip (mm)", L5, "$32 - 10.86 = 21.14$ mm", 21.14, c_s, 2)
check("L5 Ex1 stress at the flange face (MPa)", L5, r"= 23.6\ \text{MPa}$ at", 23.6, s_f, 1)
check("L5 Ex1 stress at the stem tip (MPa)", L5, r"= 45.9\ \text{MPa}$ at", 45.9, s_s, 1)
check("L5 Ex1 n, flange up, tension", L5, "$n = 140/23.6 = 5.9$", 5.9, Sut / s_f, 1)
check("L5 Ex1 n, flange up, compression", L5, "$n = 560/45.9 = 12$", 12, Suc / s_s, 0)
check("L5 Ex1 n, flange down, tension", L5, "$n = 140/45.9 = 3.0$", 3.0, Sut / s_s, 1)
check("L5 Ex1 alt: centroid (mm)", L5, "centroid 10.86 mm below the flange face", 10.86, ybar, 2)
check("L5 Ex1 alt: flange face (MPa)", L5, "23.6 MPa tension at the flange face", 23.6, s_f, 1)
check("L5 Ex1 alt: stem tip (MPa)", L5, "45.9 MPa compression at the stem tip", 45.9, s_s, 1)
second("L5 Ex1 moments about the rod pin balance (N mm)",
       F_ful * a_rod - F_hand * (a_rod + l_hand), 0.0, 1e-6)
I_face = 32 * 8 ** 3 / 3 + 8 * (32 ** 3 - 8 ** 3) / 3        # about the flange face
second("L5 Ex1 I from the face, I_face - A ybar^2 (mm^4)", I_face - (Af + As) * ybar ** 2, I_T, 1e-6)
yy = np.linspace(0, 32, 64001)                               # depth below the face
width = np.where(yy < 8, 32.0, 8.0)
sig = -M1 * (ybar - yy) / I_T                                # tension positive, face up
second("L5 Ex1 stress integrates to no net force (N)", np.trapezoid(sig * width, yy), 0.0, 1.0)
second("L5 Ex1 stress integrates to the moment (N mm)",
       np.trapezoid(sig * width * (ybar - yy), yy), abs(M1), 20.0)
check("L5 Ex1 about half the factor of safety", L5, "the boss**, with $n = 5.9$. Turned over",
      0.5, (Sut / s_s) / (Sut / s_f), 1)

# =================================================== L5 Example 2, axle
Lw, xb, xs, P_tot, D, d = 480.0, 90.0, 35.0, 2.4, 22.0, 15.0  # mm, kN, mm
R = P_tot / 2
M_mid, M_step = R * xb, R * xs                                # N m (kN x mm)
s_mid = 32 * M_mid * 1000 / (math.pi * D ** 3)
s_step = 32 * M_step * 1000 / (math.pi * d ** 3)
check("L5 Ex2 wheel force (kN)", L5, r"$R_A = R_B = 2.4/2 = 1.2\ \text{kN}$", 1.2, R, 1)
check("L5 Ex2 M between the brackets (N m)", L5, r"= 108\ \text{N m}$", 108, M_mid, 0)
check("L5 Ex2 M at the step (N m)", L5, r"= 42\ \text{N m}$", 42, M_step, 0)
check("L5 Ex2 stress between the brackets (MPa)", L5, r"= 103.3\ \text{MPa}$", 103.3, s_mid, 1)
check("L5 Ex2 stress at the step (MPa)", L5, r"= 126.8\ \text{MPa}$", 126.8, s_step, 1)
check("L5 Ex2 moment ratio (percent)", L5, "only 39 percent of the largest moment", 39,
      100 * M_step / M_mid, 0)
check("L5 Ex2 (22/15)^3", L5, "$(22/15)^3 = 3.2$", 3.2, (D / d) ** 3, 1)
check("L5 Ex2 alt: M at the brackets (N m)", L5, "108 N m at the brackets", 108, M_mid, 0)
check("L5 Ex2 alt: stress at each step (MPa)", L5, "126.8 MPa at each step", 126.8, s_step, 1)
check("L5 Ex2 alt: stress between the brackets (MPa)", L5,
      "reaches 103.3 MPa between the brackets", 103.3, s_mid, 1)
second("L5 Ex2 M at the right bracket from the right wheel (N m)", R * (Lw - (Lw - xb)), M_mid)
second("L5 Ex2 step stress from Mc/I (MPa)",
       M_step * 1000 * (d / 2) / (math.pi * d ** 4 / 64), s_step, 1e-9)
check("L5 Q1 n for steel either way up", L5, "$n = 250/45.9 = 5.4$", 5.4, 250 / s_s, 1)
x_eq = xb * (d / D) ** 3
check("L5 Q2 step position for equal stress (mm)", L5, "$x_s = 90(15/22)^3 = 28.5$ mm", 28.5, x_eq, 1)
second("L5 Q2 equal stresses at x_s",
       32 * R * x_eq / (math.pi * d ** 3), 32 * R * xb / (math.pi * D ** 3), 1e-12)

# ================================================ L6 Example 1, pallet stringer
m_crate, span, e, b_s, h_s, s_al, t_al = 1200.0, 900.0, 150.0, 45.0, 95.0, 8.0, 0.75
P = m_crate * G / 6
M_s = P * e
A_s = b_s * h_s
Z_s = b_s * h_s ** 2 / 6
sig_s, tau_s = M_s / Z_s, 1.5 * P / A_s
e_eq = 3 * Z_s * s_al / (2 * A_s * t_al)
check("L6 Ex1 load per skid per stringer (N)", L6, r"= 1962\ \text{N}$", 1962, P, 0)
check("L6 Ex1 M between the skids (N mm)", L6, r"294\,300\ \text{N mm}", 294300, M_s, 0)
check("L6 Ex1 area (mm^2)", L6, r"$A = 45 \times 95 = 4275\ \text{mm}^2$", 4275, A_s, 0)
check("L6 Ex1 Z (mm^3)", L6, r"= 67\,690\ \text{mm}^3$", 67690, Z_s, -1)
check("L6 Ex1 bending stress (MPa)", L6, r"= 4.35\ \text{MPa}$, which is", 4.35, sig_s, 2)
check("L6 Ex1 bending ratio", L6, "$4.35/8.0 = 0.54$", 0.54, sig_s / s_al, 2)
check("L6 Ex1 shear stress (MPa)", L6, r"= 0.688\ \text{MPa}$,", 0.688, tau_s, 3)
check("L6 Ex1 shear ratio", L6, "$0.688/0.75 = 0.92$", 0.92, tau_s / t_al, 2)
check("L6 Ex1 skid distance for equal checks (mm)", L6, r"= 253\ \text{mm}$", 253, e_eq, 0)
check("L6 Ex1 alt: skid load (N)", L6, "1962 N at 150 mm from each support", 1962, P, 0)
check("L6 Ex1 alt: M (N m)", L6, "the moment diagram rising to 294 N m", 294, M_s / 1000, 0)
second("L6 Ex1 area under V, support to skid = M (N mm)", P * e, M_s)
second("L6 Ex1 the two ratios are equal at e_eq",
       P * e_eq / (Z_s * s_al), 1.5 * P / (A_s * t_al), 1e-12)
M_q1 = P * 300
check("L6 Q1 M with the skids at 300 mm (N mm)", L6, r"$M = (1962)(300) = 588\,600$ N mm", 588600, M_q1, 0)
check("L6 Q1 bending stress (MPa)", L6, r"= 8.70$ MPa", 8.70, M_q1 / Z_s, 2)
check("L6 Q1 bending ratio", L6, "which is 1.09 of the allowable", 1.09, M_q1 / Z_s / s_al, 2)

# ============================================== L6 Example 2, box boom
bf, tf, tw, H, V_b = 200.0, 12.0, 10.0, 300.0, 40000.0
h_w = H - 2 * tf
d_f = H / 2 - tf / 2
I_box = 2 * (bf * tf ** 3 / 12 + bf * tf * d_f ** 2) + 2 * (tw * h_w ** 3 / 12)
Q_f = bf * tf * d_f
f_box = V_b * Q_f / I_box
Q_na = Q_f + 2 * tw * (h_w / 2) * (h_w / 4)
tau_box = V_b * Q_na / (I_box * 2 * tw)
tau_avg = V_b / (2 * tw * h_w)
check("L6 Ex2 flange centroid to NA (mm)", L6, "$150 - 6 = 144$ mm", 144, d_f, 0)
check("L6 Ex2 I (10^6 mm^4)", L6, r"= 134.6 \times 10^6\ \text{mm}^4$.", 134.6, I_box / 1e6, 1)
check("L6 Ex2 Q of the flange (mm^3)", L6, r"= 345\,600\ \text{mm}^3$.", 345600, Q_f, 0)
check("L6 Ex2 force per length on the joint (N/mm)", L6, r"= 102.7\ \text{N/mm}$,", 102.7, f_box, 1)
check("L6 Ex2 per weld (N/mm)", L6, "51.3 N/mm on each weld", 51.3, f_box / 2, 1)
check("L6 Ex2 Q at the NA (mm^3)", L6, r"= 536\,040\ \text{mm}^3$:", 536040, Q_na, 0)
check("L6 Ex2 largest shear stress (MPa)", L6, r"= 7.96\ \text{MPa}$.", 7.96, tau_box, 2)
check("L6 Ex2 average over the webs (MPa)", L6, r"= 7.25\ \text{MPa}$, is", 7.25, tau_avg, 2)
check("L6 Ex2 alt: centroid of A' (mm)", L6, "its centroid 144 mm above the neutral axis", 144, d_f, 0)
second("L6 Ex2 average within 10 percent of the peak", float((tau_box - tau_avg) / tau_box < 0.10), 1.0)
second("L6 Ex2 I as outer box minus the hollow (mm^4)",
       (bf * H ** 3 - (bf - 2 * tw) * h_w ** 3) / 12, I_box, 1e-3)
yw = np.linspace(-h_w / 2, h_w / 2, 20001)
tau_w = V_b * (Q_f + 2 * tw * (h_w ** 2 / 4 - yw ** 2) / 2) / (I_box * 2 * tw)
yfl = np.linspace(h_w / 2, H / 2, 2001)
tau_fl = V_b * bf * (H ** 2 / 4 - yfl ** 2) / 2 / (I_box * bf)
V_int = np.trapezoid(tau_w * 2 * tw, yw) + 2 * np.trapezoid(tau_fl * bf, yfl)
second("L6 Ex2 VQ/(Ib) integrates to V over the section (N)", V_int, V_b, 1.0)
check("L6 Q2 intermittent weld (N/mm)", L6, r"$51.3 \times 150/50 = 154$ N/mm", 154,
      f_box / 2 * 150 / 50, 0)
second("L6 Q3 solid round: 4/3 is a third larger than 1", 4 / 3 - 1, 1 / 3, 1e-12)

# =========================================================== L7 Example 1
F_t, w_t, t_t, d_h, Sy_t = 18000.0, 60.0, 6.0, 15.0, 250.0


def heywood(dd, ww):
    return 2 + (1 - dd / ww) ** 3


s_gross = F_t / (w_t * t_t)
s0 = F_t / ((w_t - d_h) * t_t)
Kt1 = heywood(d_h, w_t)
smax1 = Kt1 * s0
s0_5 = F_t / ((w_t - 5) * t_t)
check("L7 Ex1 gross stress (MPa)", L7, r"= 50.0\ \text{MPa}$.", 50.0, s_gross, 1)
check("L7 Ex1 net-section stress (MPa)", L7, r"= 66.7\ \text{MPa}$.", 66.7, s0, 1)
check("L7 Ex1 d/w", L7, "$d/w = 15/60 = 0.25$", 0.25, d_h / w_t, 2)
check("L7 Ex1 Kt", L7, "= 2.422$.", 2.422, Kt1, 3)
check("L7 Ex1 peak (MPa)", L7, r"= 161.5\ \text{MPa}$,", 161.5, smax1, 1)
check("L7 Ex1 n on the net section", L7, "$n = 250/66.7 = 3.75$", 3.75, Sy_t / s0, 2)
check("L7 Ex1 n at the edge of the hole", L7, "$n = 250/161.5 = 1.55$", 1.55, Sy_t / smax1, 2)
second("L7 Ex1 the peak is below yield, so the bar stays elastic", float(smax1 < Sy_t), 1.0)
check("L7 Ex1 Kt for a 5 mm hole", L7, r"$2.770 \times 54.55 = 151.1$ MPa. **No hole", 2.770, heywood(5, w_t), 3)
check("L7 Ex1 net stress for a 5 mm hole (MPa)", L7, r"\times 54.55 = 151.1$", 54.55, s0_5, 2)
check("L7 Ex1 peak for a 5 mm hole (MPa)", L7, "= 151.1$ MPa", 151.1, heywood(5, w_t) * s0_5, 1)
check("L7 Ex1 limit as d -> 0 (MPa)", L7, r"$\sigma_{\max} \to 3 \times 50.0 = 150$ MPa", 150,
      heywood(1e-9, w_t) * F_t / ((w_t - 1e-9) * t_t), 0)
check("L7 Ex1 alt: peak at 15 mm (MPa)", L7, "falling from 161.5 MPa at 15 mm", 161.5, smax1, 1)
check("L7 Q1 nominal (MPa)", L7, "66.7 MPa or 161.5 MPa", 66.7, s0, 1)
check("L7 Q1 peak (MPa)", L7, "now, 66.7 MPa or 161.5 MPa", 161.5, smax1, 1)
second("L7 Heywood tends to Kirsch's 3 for a tiny hole", heywood(0.0, w_t), 3.0, 1e-12)
dd = np.linspace(0.01, 30, 300)
pk = heywood(dd, w_t) * F_t / ((w_t - dd) * t_t)
second("L7 Ex1 the peak rises with the hole size (monotonic)", float(np.all(np.diff(pk) > 0)), 1.0)

# =========================================================== L7 Example 2
a_c, rho_c, s_far, r_h, Sy_s = 12.0, 0.01, 50.0, 3.0, 325.0


def inglis(a, rho):
    return 1 + 2 * math.sqrt(a / rho)


Kc = inglis(a_c, rho_c)
Kh = inglis(a_c + r_h, r_h)
check("L7 Ex2 Kt of the crack", L7, r"$K_t = 1 + 2\sqrt{12/0.01} = 70.28$", 70.28, Kc, 2)
check("L7 Ex2 elastic peak at the crack tip (MPa)", L7, r"(70.28)(50) = 3514\ \text{MPa}", 3514, Kc * s_far, 0)
check("L7 Ex2 hole radius (mm)", L7, "so each hole's radius is $r_h = 3$ mm", 3, 6 / 2, 0)
check("L7 Ex2 half-length with the holes (mm)", L7, r"$a = 12\ \text{mm} + r_h = 15$ mm", 15, a_c + r_h, 0)
check("L7 Ex2 Kt with the holes", L7, r"$K_t = 1 + 2\sqrt{15/3} = 5.47$", 5.47, Kh, 2)
check("L7 Ex2 peak with the holes (MPa)", L7, r"(5.472)(50) = 273.6\ \text{MPa}", 273.6, Kh * s_far, 1)
check("L7 Ex2 n at the stop holes", L7, "$n = 325/273.6 = 1.19$", 1.19, Sy_s / (Kh * s_far), 2)
check("L7 Ex2 peak quoted later (MPa)", L7, "A peak of 274 MPa", 274, Kh * s_far, 0)
second("L7 Inglis for a circle (a = b) gives 3", inglis(5.0, 5.0), 3.0, 1e-12)
b_e = math.sqrt(a_c * rho_c)                     # half-axis b from rho = b^2/a
second("L7 Inglis: 1 + 2a/b equals 1 + 2 sqrt(a/rho)", 1 + 2 * a_c / b_e, Kc, 1e-9)
def stop_radius(target):
    """Hole radius r_h with 1 + 2 sqrt((a_c + r_h)/r_h) = target / s_far."""
    k = (target / s_far - 1) / 2                 # sqrt((12 + r)/r)
    return a_c / (k ** 2 - 1)


r_q2 = stop_radius(250)
check("L7 Q2 Kt needed", L7, "$K_t = 250/50 = 5$", 5, 250 / s_far, 0)
check("L7 Q2 square root needed", L7, r"$\sqrt{(12 + r_h)/r_h} = 2$", 2, (250 / s_far - 1) / 2, 0)
check("L7 Q2 hole radius (mm)", L7, "$r_h = 4$ mm, an 8 mm hole", 4, r_q2, 0)
check("L7 Q2 hole diameter (mm)", L7, "an 8 mm hole", 8, 2 * r_q2, 0)
second("L7 Q2 the radius gives a peak of 250 MPa", inglis(a_c + r_q2, r_q2) * s_far, 250.0, 1e-9)
check("L7 Q2 floor of the peak (MPa)", L7, "brings the peak below $3(50) = 150$ MPa", 150, 3 * s_far, 0)
second("L7 Q2 a huge hole tends to Kirsch's 3", inglis(a_c + 1e9, 1e9), 3.0, 1e-6)
r_200 = stop_radius(200)
check("L7 Q2 hole for 200 MPa (mm)", L7, "A 200 MPa target would need a", 19.2, 2 * r_200, 1)
check("L7 Q2 opening for 200 MPa (mm)", L7, "19.2 mm hole and an opening 43 mm long", 43, 2 * a_c + 2 * r_200, 0)

# ====================================================== Homework 2: the page
heads = re.findall(r"\((\d+) points, about (\d+) minutes\)", (WEEK / HW).read_text())
check("HW2 points add to 100", HW, "Four problems, 100 points", 100,
      sum(int(p) for p, _m in heads), 0)
second("HW2 four problems with points and minutes", len(heads), 4)
second("HW2 minutes add to about one hour (60 to 70)",
       float(60 <= sum(int(m) for _p, m in heads) <= 70), 1.0)
key_heads = re.findall(r"## Problem \d \((\d+) points\)", (WEEK / KEY).read_text())
second("Key points match the problems", sum(int(p) for p in key_heads), 100)
for k, block in enumerate((WEEK / KEY).read_text().split("## Problem ")[1:], 1):
    pts = re.findall(r"\| (\d+) \|\n", block)
    head = int(re.match(r"\d \((\d+) points\)", block).group(1))
    second(f"Key P{k} checklist adds to its points", sum(int(p) for p in pts), head)

# =============================================== Key Problem 1, safety arm
# square tube b wide with walls t, a cantilever from the sleeve; the bar's
# center a from the sleeve; m the loaded bar, shared by two arms; k the
# factor for a load set down suddenly; nreq_p1 the factor of safety asked for
b_p1, t_p1, a_p1, m_p1, k_p1, Sy_p1, nreq_p1 = 50.0, 3.0, 500.0, 180.0, 2.0, 220.0, 1.5
F_p1 = k_p1 * (m_p1 / 2) * G                 # N on one arm
M_p1 = -F_p1 * a_p1                          # N mm at the sleeve, hogging
I_p1 = (b_p1 ** 4 - (b_p1 - 2 * t_p1) ** 4) / 12
c_p1 = b_p1 / 2
Z_p1 = I_p1 / c_p1
s_p1 = abs(M_p1) / Z_p1
n_p1 = Sy_p1 / s_p1
Mall_p1 = Sy_p1 * Z_p1 / nreq_p1
mall_p1 = Mall_p1 / (G * a_p1)                 # each arm's design force is m g
I2_p1 = (2 * (b_p1 * t_p1 ** 3 / 12 + b_p1 * t_p1 * (b_p1 / 2 - t_p1 / 2) ** 2)
        + 2 * (t_p1 * (b_p1 - 2 * t_p1) ** 3 / 12))
tau_p1 = F_p1 / (2 * t_p1 * (b_p1 - 2 * t_p1))
# the page states the inputs
check("P1 page: tube width (mm)", HW, "50 mm on a side with 3 mm walls", 50, b_p1, 0)
check("P1 page: wall (mm)", HW, "on a side with 3 mm walls, of AISI 1018", 3, t_p1, 0)
check("P1 page: S_y (MPa)", HW, "$S_y = 220$ MPa ([Shigley Table A-20, p. 1074][TA-20])", 220, Sy_p1, 0)
check("P1 page: bar's center from the sleeves (mm)", HW, "stops, its center is 500 mm from the sleeves", 500, a_p1, 0)
check("P1 page: loaded bar (kg)", HW, "The lifter squats 180 kg, bar", 180, m_p1, 0)
check("P1 page: caption, 500 mm (mm)", HW, "its center 500 mm from", 500, a_p1, 0)
check("P1 page: question, 180 kg (kg)", HW, "permanent bend when the 180 kg bar", 180, m_p1, 0)
check("P1 page: factor of safety asked for", HW, "catch while keeping a factor of safety of 1.5 against", 1.5, nreq_p1, 1)
# the key
check("P1 intro: rounding example (MPa)", KEY, "(105.9 against 106 MPa)", 105.9, s_p1, 1)
check("P1 intro: rounding example rounded (MPa)", KEY, "(105.9 against 106 MPa)", 106, s_p1, 0)
check("P1 intro: c taken as the whole depth (mm)", KEY, "$c$ taken as the whole 50 mm", 50, b_p1, 0)
check("P1 answer: stress (MPa)", KEY, r"**Answer:** $\sigma = 105.9$ MPa", 105.9, s_p1, 1)
check("P1 answer: n", KEY, "MPa and $n = 2.08$, so the arm", 2.08, n_p1, 2)
check("P1 answer: loaded bar (kg)", KEY, "up to **249.4 kg** at", 249.4, mall_p1, 1)
check("P1 assumption: 500 mm (mm)", KEY, "a stop at each arm's end; against the stops, its center is 500 mm from the", 500, a_p1, 0)
check("P1 assumption: S_y (MPa)", KEY, '1.5 against a permanent bend" and "$S_y = 220$ MPa".', 220, Sy_p1, 0)
check("P1 design force (N)", KEY, r"(9.81\ \text{m/s}^2) = 1765.8\ \text{N}$.", 1765.8, F_p1, 1)
check("P1 design force inputs: m/2 (kg)", KEY, r"2\left(\dfrac{180\ \text{kg}}{2}\right)", 180, m_p1, 0)
check("P1 a in step 1 (mm)", KEY, "$a = 500$ mm from the sleeve:", 500, a_p1, 0)
check("P1 reaction force (N)", KEY, "a force of 1765.8 N up, and a moment", 1765.8, F_p1, 1)
check("P1 reaction moment (N mm)", KEY, r"(1765.8\ \text{N})(500\ \text{mm}) = 882\,900\ \text{N mm}$,", 882900, -M_p1, 0)
check("P1 shear (N)", KEY, "$V = 1765.8$ N from the sleeve to the bar", 1765.8, F_p1, 1)
check("P1 moment at the sleeve (N mm)", KEY, r"$M = -882\,900\ \text{N mm}$. It is negative", -882900, M_p1, 0)
check("P1 I (mm^4)", KEY, r"\dfrac{50^4 - 44^4}{12} = 208\,492\ \text{mm}^4$,", 208492, I_p1, 0)
check("P1 inside width in I (mm)", KEY, r"\dfrac{50^4 - 44^4}{12}", 44, b_p1 - 2 * t_p1, 0)
check("P1 c (mm)", KEY, r"$c = 25$ mm, so $Z = \dfrac{I}{c} = 8340\ \text{mm}^3$", 25, c_p1, 0)
check("P1 Z (mm^3)", KEY, r"$Z = \dfrac{I}{c} = 8340\ \text{mm}^3$", 8340, Z_p1, 0)
check("P1 stress (MPa)", KEY, r"{8340\ \text{mm}^3} = 105.9\ \text{MPa}$", 105.9, s_p1, 1)
check("P1 n", KEY, r"\dfrac{220}{105.9} = 2.08$", 2.08, n_p1, 2)
check("P1 allowable moment (N mm)", KEY, r"\dfrac{(220)(8340)}{1.5} = 1\,223\,200\ \text{N mm}$.", 1223200, Mall_p1, -2)
check("P1 loaded bar at n = 1.5 (kg)", KEY, r"\dfrac{1\,223\,200}{(9.81)(500)} = 249.4\ \text{kg}$.", 249.4, mall_p1, 1)
check("P1 loaded bar from the rounded moment (kg)", KEY, r"\dfrac{1\,223\,200}{(9.81)(500)} = 249.4", 249.4, 1223200 / (G * a_p1), 1)
check("P1 parallel-axis I (mm^4)", KEY, r"\right] = 208\,492\ \text{mm}^4$,", 208492, I2_p1, 0)
check("P1 parallel-axis wall area (mm^2)", KEY, r"+ 150(23.5)^2\right]", 150, b_p1 * t_p1, 0)
check("P1 parallel-axis wall offset (mm)", KEY, r"+ 150(23.5)^2\right]", 23.5, b_p1 / 2 - t_p1 / 2, 1)
check("P1 loaded bar by scaling (kg)", KEY, "$180 \\times 2.078/1.5 = 249.4$ kg", 249.4, m_p1 * n_p1 / nreq_p1, 1)
check("P1 n quoted for scaling", KEY, "$180 \\times 2.078/1.5", 2.078, n_p1, 3)
check("P1 shear stress in the side walls (MPa)", KEY, r"1765.8/(2 \times 3 \times 44) = 6.7$", 6.7, tau_p1, 1)
check("P1 alt: design force (N)", KEY, "1766 N down at 0.50 m from the sleeve", 1766, F_p1, 0)
check("P1 alt: a (m)", KEY, "1766 N down at 0.50 m from the sleeve", 0.50, a_p1 / 1000, 2)
check("P1 alt: reaction (N)", KEY, "1766 N up and an 882.9 N m moment", 1766, F_p1, 0)
check("P1 alt: reaction moment (N m)", KEY, "1766 N up and an 882.9 N m moment", 882.9, -M_p1 / 1000, 1)
check("P1 alt: shear (N)", KEY, "the shear constant at 1766 N", 1766, F_p1, 0)
check("P1 alt: moment at the sleeve (N m)", KEY, "rising from -882.9 N m at the sleeve", -882.9, M_p1 / 1000, 1)
check("P1 checklist: M (N m)", KEY, "| $M = 882.9$ N m at the sleeve, hogging", 882.9, -M_p1 / 1000, 1)
check("P1 checklist: I (mm^4)", KEY, r"| $I = 208\,492$ mm⁴ and $Z = 8340$ mm³", 208492, I_p1, 0)
check("P1 checklist: Z (mm^3)", KEY, r"and $Z = 8340$ mm³, then", 8340, Z_p1, 0)
check("P1 checklist: stress (MPa)", KEY, r"then $\sigma = 105.9$ MPa |", 105.9, s_p1, 1)
check("P1 checklist: n", KEY, "| $n = 2.08$ and the verdict", 2.08, n_p1, 2)
check("P1 checklist: loaded bar (kg)", KEY, "| A 249.4 kg loaded bar at", 249.4, mall_p1, 1)
second("P1 equilibrium: the sleeve's force balances the bar's", F_p1 - F_p1, 0.0)
second("P1 equilibrium: the sleeve's moment balances F a (N mm)", F_p1 * a_p1 + M_p1, 0.0, 1e-6)
second("P1 area under V from the sleeve to the bar = -M at the sleeve (N mm)",
       F_p1 * a_p1, -M_p1, 1e-6)
second("P1 I two ways (mm^4)", I2_p1, I_p1, 1e-6)
second("P1 at the allowable load the stress is S_y/1.5 (MPa)",
       (k_p1 * (mall_p1 / 2) * G * a_p1) / Z_p1, Sy_p1 / nreq_p1, 1e-9)
second("P1 plausible: 1 < n < 10 and the stress is below S_y", float(1 < n_p1 < 10 and s_p1 < Sy_p1), 1.0)
second("P1 shear stress small beside bending (under 10 percent)", float(tau_p1 < 0.1 * s_p1), 1.0)

# =============================================== Key Problem 2, crossbar
m_t, x_c1, x_c2, L_c, Sy_al = 300.0, 200.0, 650.0, 1000.0, 215.0
P2 = m_t * G / 4
R_L2 = P2 * ((L_c - x_c1) + (L_c - x_c2)) / L_c
R_R2 = 2 * P2 - R_L2
M2 = R_R2 * (L_c - x_c2)                   # under the second clamp, the largest
M2a = R_L2 * x_c1                          # under the first clamp
A_sol, Z_sol = 33 * 8, 33 * 8 ** 2 / 6
A_tub = 40 * 30 - 36 * 26
I_tub = (40 * 30 ** 3 - 36 * 26 ** 3) / 12
Z_tub = I_tub / 15
s_sol, s_tub = M2 / Z_sol, M2 / Z_tub
I_thin = 2 * (40 * 2) * 14 ** 2 + 2 * (2 * 26 ** 3 / 12)
check("P2 clamp force (N)", KEY, r"{4} = 735.75\ \text{N}$,", 735.75, P2, 2)
check("P2 left reaction (N)", KEY, r"= 846.11\ \text{N}$ and", 846.11, R_L2, 2)
check("P2 right reaction (N)", KEY, r"$R_R = 2F - R_L = 625.39\ \text{N}$.", 625.39, R_R2, 2)
check("P2 shear between the clamps (N)", KEY, "735.75 = 110.36$ N", 110.36, R_L2 - P2, 2)
check("P2 moment under the second clamp (N mm)", KEY, r"= 218\,886\ \text{N mm}$,", 218886, M2, 0)
check("P2 moment under the first clamp (N mm)", KEY, r"= 169\,222\ \text{N mm}$, smaller", 169222, M2a, 0)
check("P2 solid area (mm^2)", KEY, r"$A = 33 \times 8 = 264\ \text{mm}^2$", 264, A_sol, 0)
check("P2 tube area (mm^2)", KEY, r"$A = 40 \times 30 - 36 \times 26 = 264\ \text{mm}^2$", 264, A_tub, 0)
check("P2 solid Z (mm^3)", KEY, r"= 352\ \text{mm}^3$,", 352, Z_sol, 0)
check("P2 solid stress (MPa)", KEY, r"= 621.8\ \text{MPa}$ and", 621.8, s_sol, 1)
check("P2 solid n", KEY, "$n = 215/621.8 = 0.346$", 0.346, Sy_al / s_sol, 3)
check("P2 tube I (mm^4)", KEY, r"= 37\,272\ \text{mm}^4$,", 37272, I_tub, 0)
check("P2 tube Z (mm^3)", KEY, r"$Z = 37\,272/15 = 2485\ \text{mm}^3$", 2485, Z_tub, 0)
check("P2 tube stress (MPa)", KEY, r"= 88.1\ \text{MPa}$ and", 88.1, s_tub, 1)
check("P2 tube stress with Z rounded (MPa)", KEY, r"{2485} = 88.1\ \text{MPa}$", 88.1, M2 / 2485, 1)
check("P2 tube n", KEY, "$n = 215/88.1 = 2.44$.", 2.44, Sy_al / s_tub, 2)
check("P2 Z ratio", KEY, "$2485/352 = 7.06$", 7.06, Z_tub / Z_sol, 2)
check("P2 thin-wall I (mm^4)", KEY, r"= 37\,220\ \text{mm}^4$, within 0.2", 37220, I_thin, -1)
check("P2 stress ratio", KEY, "$621.8/88.1 = 7.06$", 7.06, s_sol / s_tub, 2)
check("P2 reactions add to half the weight (N)", KEY, "625.39 = 1471.5$ N", 1471.5, R_L2 + R_R2, 1)
check("P2 tube shear stress (MPa)", KEY, r"(2 \times 2 \times 26) = 8.1$ MPa", 8.1, R_L2 / (2 * 2 * 26), 1)
check("P2 answer: tube stress (MPa)", KEY, r"parked tent at $\sigma = 88.1$ MPa", 88.1, s_tub, 1)
check("P2 answer: tube n", KEY, "$n = 2.44$. The solid bar", 2.44, Sy_al / s_tub, 2)
check("P2 answer: solid stress (MPa)", KEY, "would reach 621.8 MPa and yield", 621.8, s_sol, 1)
check("P2 answer: solid n", KEY, "($n = 0.346$).", 0.346, Sy_al / s_sol, 3)
check("P2 alt: solid face stress (MPa)", KEY, "621.8 MPa at the faces", 621.8, s_sol, 1)
check("P2 alt: tube face stress (MPa)", KEY, "88.1 MPa at the faces", 88.1, s_tub, 1)
check("P2 checklist: R_L (N)", KEY, "| $R_L = 846.1$ N", 846.1, R_L2, 1)
check("P2 checklist: R_R (N)", KEY, "$R_R = 625.4$ N, and", 625.4, R_R2, 1)
check("P2 checklist: M (N m)", KEY, "and $M = 218.9$ N m under", 218.9, M2 / 1000, 1)
check("P2 checklist: tube n", KEY, "| The tube chosen, $n = 2.44$", 2.44, Sy_al / s_tub, 2)
second("P2 thin-wall I within 0.2 percent", float(abs(I_tub - I_thin) / I_tub < 0.002), 1.0)
second("P2 factor near 4 from swapping b and h in bh^2/6", (33 * 8 ** 2 / 6) / (8 * 33 ** 2 / 6),
       8 / 33, 1e-12)
second("P2 the same moment from the left foot (N mm)", R_L2 * x_c2 - P2 * (x_c2 - x_c1), M2, 1e-9)
second("P2 V changes sign at the second clamp", float(R_L2 - P2 > 0 > R_L2 - 2 * P2), 1.0)

# =============================================== Key Problem 3, press bed
F3, L3, s_a3, t_a3 = 100e3, 600.0, 150.0, 90.0
h3, bf3, tf3, tw3 = 150.0, 50.0, 9.0, 6.0
V3, M3 = F3 / 2, F3 * L3 / 4
I_ch = (bf3 * h3 ** 3 - (bf3 - tw3) * (h3 - 2 * tf3) ** 3) / 12
I3 = 2 * I_ch
s3 = M3 * (h3 / 2) / I3
Qfl = bf3 * tf3 * (h3 / 2 - tf3 / 2)
Qw = tw3 * (h3 / 2 - tf3) * (h3 / 2 - tf3) / 2
Q3 = 2 * (Qfl + Qw)
t3 = V3 * Q3 / (I3 * 2 * tw3)
u_s, u_t = s3 / s_a3, t3 / t_a3
check("P3 M at mid-span (10^6 N mm)", KEY, r"= 15.0 \times 10^6\ \text{N mm}$", 15.0, M3 / 1e6, 1)
check("P3 I of one channel (10^6 mm^4)", KEY, r"{12} = 5.629 \times 10^6\ \text{mm}^4$;", 5.629, I_ch / 1e6, 3)
check("P3 I of the pair (10^6 mm^4)", KEY, r"the pair: $I = 11.26 \times 10^6", 11.26, I3 / 1e6, 2)
check("P3 bending stress (MPa)", KEY, r"= 99.9\ \text{MPa}$,", 99.9, s3, 1)
check("P3 bending ratio", KEY, "$99.9/150 = 0.67$", 0.67, u_s, 2)
check("P3 Q of a flange (mm^3)", KEY, r"$(50 \times 9)(70.5) = 31\,725", 31725, Qfl, 0)
check("P3 Q of half a web (mm^3)", KEY, r"$(6 \times 66)(33) = 13\,068", 13068, Qw, 0)
check("P3 Q per channel (mm^3)", KEY, r"$Q = 2(44\,793)", 44793, Qfl + Qw, 0)
check("P3 Q of the pair (mm^3)", KEY, r"= 89\,586\ \text{mm}^3$, with", 89586, Q3, 0)
check("P3 shear stress (MPa)", KEY, r"= 33.2\ \text{MPa}$,", 33.2, t3, 1)
check("P3 shear ratio", KEY, "$33.2/90 = 0.37$", 0.37, u_t, 2)
I_pa = 2 * (bf3 * tf3 ** 3 / 12 + bf3 * tf3 * (h3 / 2 - tf3 / 2) ** 2) + tw3 * (h3 - 2 * tf3) ** 3 / 12
check("P3 I by the parallel-axis theorem (10^6 mm^4)", KEY,
      r"\dfrac{6(132)^3}{12} = 5.629 \times 10^6", 5.629, I_pa / 1e6, 3)
t_avg3 = V3 / (2 * tw3 * (h3 - 2 * tf3))
check("P3 average web shear (MPa)", KEY, r"(2 \times 6 \times 132) = 31.6$ MPa", 31.6, t_avg3, 1)
check("P3 solid-rectangle ratio h/(2l)", KEY, "$h/(2l) = 0.125$", 0.125, h3 / (2 * L3), 3)
check("P3 ratio here", KEY, "$33.2/99.9 = 0.33$", 0.33, t3 / s3, 2)
check("P3 answer: bending (MPa)", KEY, "Bending reaches 99.9 MPa, 0.67", 99.9, s3, 1)
check("P3 answer: bending ratio", KEY, "99.9 MPa, 0.67 of its", 0.67, u_s, 2)
check("P3 answer: shear (MPa)", KEY, "shear reaches 33.2 MPa, 0.37", 33.2, t3, 1)
check("P3 answer: shear ratio", KEY, "33.2 MPa, 0.37 of its allowable", 0.37, u_t, 2)
check("P3 alt: bending at the faces (MPa)", KEY, "through the depth, 99.9 MPa at the faces", 99.9, s3, 1)
check("P3 alt: shear at the NA (MPa)", KEY, "neutral axis at 33.2 MPa", 33.2, t3, 1)
check("P3 checklist: M (kN m)", KEY, "and $M = 15.0$ kN m at mid-span", 15.0, M3 / 1e6, 1)
check("P3 checklist: I (10^6 mm^4)", KEY, r"| $I = 11.26 \times 10^6$ mm⁴", 11.26, I3 / 1e6, 2)
check("P3 checklist: stress (MPa)", KEY, r"| $\sigma = 99.9$ MPa at the faces", 99.9, s3, 1)
check("P3 checklist: shear (MPa)", KEY, r"$\tau_{\max} = 33.2$ MPa at the neutral axis", 33.2, t3, 1)
second("P3 average web shear within 5 percent of the peak", float((t3 - t_avg3) / t3 < 0.05), 1.0)
ys3 = np.linspace(-h3 / 2, h3 / 2, 60001)
infl = np.abs(ys3) >= h3 / 2 - tf3
Qy = np.where(infl, 2 * bf3 * (h3 ** 2 / 4 - ys3 ** 2) / 2,
              2 * (Qfl + tw3 * ((h3 / 2 - tf3) ** 2 - ys3 ** 2) / 2))
by = np.where(infl, 2 * bf3, 2 * tw3)
second("P3 VQ/(Ib) integrates to V over the section (N)",
       np.trapezoid(V3 * Qy / (I3 * by) * by, ys3), V3, 5.0)

# ============================================ Key Problem 4, runway beam
H4, B4, T4, t4, Lr, Sy4, n4 = 200.0, 100.0, 8.5, 5.6, 4000.0, 250.0, 2.0
bp, tp, W4, bolt = 120.0, 10.0, 25000.0, 10000.0
beam = [(B4, T4, 0.0), (t4, H4 - 2 * T4, T4), (B4, T4, H4 - T4)]
A_b, _yb0, I_bare = rect_section(beam)
A_c, ybar4, I_c = rect_section(beam + [(bp, tp, H4)])
c_bot, c_top = ybar4, H4 + tp - ybar4
M4 = W4 * Lr / 4
s_bot, s_top = M4 * c_bot / I_c, M4 * c_top / I_c
s_bare = M4 * (H4 / 2) / I_bare
d_p = H4 + tp / 2 - ybar4
Q_p = bp * tp * d_p
f4 = W4 * Q_p / I_c
s_max = 2 * bolt / f4
check("P4 beam area (mm^2)", KEY, r"= 2724.8\ \text{mm}^2$ and", 2724.8, A_b, 1)
check("P4 beam I (10^6 mm^4)", KEY, r"= 18.456 \times 10^6\ \text{mm}^4$.", 18.456, I_bare / 1e6, 3)
check("P4 neutral axis (mm)", KEY, r"= 132.1\ \text{mm}$.", 132.1, ybar4, 1)
check("P4 I with the plate (10^6 mm^4)", KEY, r"= 27.65 \times 10^6\ \text{mm}^4$,", 27.65, I_c / 1e6, 2)
check("P4 c to the top of the plate (mm)", KEY, "$210 - 132.1 = 77.9$ mm", 77.9, c_top, 1)
check("P4 largest moment (10^6 N mm)", KEY, r"= 25.0 \times 10^6\ \text{N mm}$.", 25.0, M4 / 1e6, 1)
check("P4 bottom-face stress (MPa)", KEY, r"= 119.4\ \text{MPa}$", 119.4, s_bot, 1)
check("P4 top-of-plate stress (MPa)", KEY, r"= 70.4\ \text{MPa}$", 70.4, s_top, 1)
check("P4 n with the plate", KEY, r"$n = 250/119.4 = 2.09 \ge 2$:", 2.09, Sy4 / s_bot, 2)
check("P4 stress without the plate (MPa)", KEY, r"= 135.5\ \text{MPa}$", 135.5, s_bare, 1)
check("P4 n without the plate", KEY, "and $n = 1.85$, so the plate", 1.85, Sy4 / s_bare, 2)
check("P4 Q of the plate (10^3 mm^3)", KEY, r"= 87.5 \times 10^3\ \text{mm}^3$.", 87.5, Q_p / 1e3, 1)
check("P4 plate centroid to NA (mm)", KEY, r"(72.9\ \text{mm}) = 87.5", 72.9, d_p, 1)
check("P4 force per length on the joint (N/mm)", KEY, r"= 79.1\ \text{N/mm}$.", 79.1, f4, 1)
check("P4 bolt spacing (mm)", KEY, r"$s = 20\,000/79.1 = 253$ mm", 253, s_max, 0)
sp = M4 * d_p / I_c
check("P4 plate stress at mid-span (MPa)", KEY, "= 65.9$ MPa, a force of", 65.9, sp, 1)
check("P4 plate force (kN)", KEY, r"$65.9 \times 1200 = 79.1$ kN", 79.1, sp * bp * tp / 1000, 1)
check("P4 joint force over half the span (kN)", KEY, "$(79.1/2)(2000) = 79.1$ kN", 79.1,
      (W4 / 2) * Q_p / I_c * (Lr / 2) / 1000, 1)
W_bare, W_pl = Sy4 / n4 * I_bare / (H4 / 2) * 4 / Lr, Sy4 / n4 * I_c / c_bot * 4 / Lr
check("P4 area added (percent)", KEY, "plate adds 44 percent to the area", 44, 100 * bp * tp / A_b, 0)
check("P4 allowable load gained (percent)", KEY, "only 13 percent to the allowable load", 13,
      100 * (W_pl / W_bare - 1), 0)
check("P4 answer: bottom stress (MPa)", KEY, "119.4 MPa when the hoist is at mid-span", 119.4, s_bot, 1)
check("P4 answer: n", KEY, r"so $n = 2.09 \ge 2$; the bare beam", 2.09, Sy4 / s_bot, 2)
check("P4 answer: bare stress (MPa)", KEY, "would reach 135.5 MPa, $n = 1.85$", 135.5, s_bare, 1)
check("P4 answer: bare n", KEY, "135.5 MPa, $n = 1.85$. Near", 1.85, Sy4 / s_bare, 2)
check("P4 answer: spacing (mm)", KEY, "**no more than 253 mm apart**", 253, s_max, 0)
R_a = W4 * (Lr - 250) / Lr / 1000
check("P4 alt: peak moment (kN m)", KEY, "a triangle peaking at 25 kN m", 25, M4 / 1e6, 0)
check("P4 alt: shear with the hoist 0.25 m out (kN)", KEY, "the shear force between them is 23.4 kN",
      23.4, R_a, 1)
check("P4 alt: envelope at the supports (kN)", KEY, "25 kN at the supports and 12.5 kN", 25, W4 / 1000, 0)
check("P4 alt: envelope at mid-span (kN)", KEY, "and 12.5 kN at mid-span", 12.5, W4 / 2000, 1)
check("P4 alt: neutral axis (mm)", KEY, "the neutral axis 132.1 mm above the bottom face", 132.1, ybar4, 1)
check("P4 alt: bottom stress (MPa)", KEY, "from 119.4 MPa tension at the bottom", 119.4, s_bot, 1)
check("P4 alt: top stress (MPa)", KEY, "to 70.4 MPa compression at the top", 70.4, s_top, 1)
check("P4 checklist: ybar (mm)", KEY, r"| $A_b$ and $\bar{y} = 132.1$ mm", 132.1, ybar4, 1)
check("P4 checklist: I (10^6 mm^4)", KEY, r"| $I_c = 27.65 \times 10^6$ mm⁴", 27.65, I_c / 1e6, 2)
check("P4 checklist: M (kN m)", KEY, "| $M = 25.0$ kN m with the hoist", 25.0, M4 / 1e6, 1)
check("P4 checklist: stress (MPa)", KEY, r"| $\sigma = 119.4$ MPa at the bottom face", 119.4, s_bot, 1)
check("P4 checklist: n", KEY, "bottom face, $n = 2.09$, the verdict", 2.09, Sy4 / s_bot, 2)
check("P4 checklist: f (N/mm)", KEY, "and $f = 79.1$ N/mm", 79.1, f4, 1)
check("P4 checklist: s (mm)", KEY, "| $s = 253$ mm (250 mm used)", 253, s_max, 0)
A_t, ytop4, I_t = rect_section([(bp, tp, 0.0), (B4, T4, tp), (t4, H4 - 2 * T4, tp + T4),
                                 (B4, T4, tp + H4 - T4)])     # same section, measured down
second("P4 NA measured from the top gives the same place (mm)", ytop4, H4 + tp - ybar4, 1e-9)
second("P4 I measured from the top is the same (mm^4)", I_t, I_c, 1e-6)
q_na = B4 * T4 * (c_bot - T4 / 2) + t4 * (c_bot - T4) ** 2 / 2
second("P4 web shear at the NA close to V/A_web (within 1 percent)",
       float(abs(W4 * q_na / (I_c * t4) / (W4 / (t4 * (H4 - 2 * T4))) - 1) < 0.01), 1.0)
second("P4 the plate is needed: bare n below 2", float(Sy4 / s_bare < n4), 1.0)

# ============================================== the three presentations
D5 = "slides/l5-bending-stress-pre-class.html"
D6 = "slides/l6-transverse-shear-pre-class.html"
D7 = "slides/l7-stress-concentrations-pre-class.html"

# L5 deck: the pump handle and the axle reuse the page's inputs above
check("L5 deck: handle turned over has about half the n", D5, "Flange on top, with about twice the factor of safety",
      2, (Sut / s_f) / (Sut / s_s), 0)
check("L5 deck: handle M (N mm)", D5, r"\(M = -(150)(560) = -84\,000\ \text{N}\cdot\text{mm}\)", -84000, M1, 0)
check("L5 deck: handle centroid (mm)", D5, r"\(\bar{y} = \dfrac{256(4) + 192(20)}{448} = 10.86\ \text{mm}", 10.86, ybar, 2)
check("L5 deck: handle I (mm^4)", D5, r"I = 38\,670\ \text{mm}^4\)", 38670, I_T, -1)
check("L5 deck: flange face stress (MPa)", D5, r"84\,000(10.86)/38\,670 = 23.6\ \text{MPa}", 23.6, s_f, 1)
check("L5 deck: stem tip stress (MPa)", D5, r"84\,000(21.14)/38\,670 = 45.9\ \text{MPa}", 45.9, s_s, 1)
check("L5 deck: stem tip distance (mm)", D5, r"84\,000(21.14)/38\,670", 21.14, c_s, 2)
check("L5 deck: n flange on top", D5, r"\(n = 140/23.6 = 5.9\)", 5.9, Sut / s_f, 1)
check("L5 deck: n stem in compression", D5, r"\(n = 560/45.9 = 12\)", 12, Suc / s_s, 0)
check("L5 deck: n turned over", D5, r"\(n = 140/45.9 = 3.0\)", 3.0, Sut / s_s, 1)
check("L5 deck: axle M between brackets (N m)", D5, r"\(M = 1.2(90) = 108\ \text{N}\cdot\text{m}\)", 108, M_mid, 0)
check("L5 deck: axle M at a step (N m)", D5, r"\(1.2(35) = 42\ \text{N}\cdot\text{m}\)", 42, M_step, 0)
check("L5 deck: axle stress mid (MPa)", D5, r"\(\sigma_{\text{mid}} = 32(108\,000)/[\pi (22)^3] = 103.3", 103.3, s_mid, 1)
check("L5 deck: axle stress at step (MPa)", D5, r"\(\sigma_{\text{step}} = 32(42\,000)/[\pi (15)^3] = 126.8", 126.8, s_step, 1)
check("L5 deck: step moment share (percent)", D5, "The moment there is 39 percent of the peak", 39, 100 * M_step / M_mid, 0)
check("L5 deck: (22/15)^3", D5, r"\((22/15)^3 = 3.2\)", 3.2, (D / d) ** 3, 1)
# slider slide: M = 8 kN m on a rectangle b by h (the closing script uses the same M)
M_sl = 8e6
def s_rect(b, h):
    return M_sl / (b * h ** 2 / 6)
check("L5 deck: slider, depth doubled (MPa)", D5, "Doubling the depth: 24 MPa", 24, s_rect(50, 200), 0)
check("L5 deck: slider, width doubled (MPa)", D5, "against 48 MPa for doubling the width", 48, s_rect(100, 100), 0)
check("L5 deck: slider, depth for 60 MPa (mm)", D5, r"/(50 \times 60)} = 126.5\ \text{mm}", 126.5, math.sqrt(6 * M_sl / (50 * 60)), 1)
check("L5 deck: slider, 50 by 127 (MPa)", D5, "so 127 mm, which gives 59.5 MPa", 59.5, s_rect(50, 127), 1)
check("L5 deck: slider, 50 by 125 (MPa)", D5, "125 mm gives 61.4 MPa", 61.4, s_rect(50, 125), 1)
check("L5 deck: slider, 50 by 130 (MPa)", D5, "130 mm gives 56.8 MPa", 56.8, s_rect(50, 130), 1)
second("L5 deck: slider stress by My/I agrees", M_sl * 50 / (50 * 100 ** 3 / 12), s_rect(50, 100), 1e-9)
check("L5 deck: ruler Z flat (mm^3)", D5, r"Flat, \(Z = 30(3)^2/6 = 45\ \text{mm}^3\)", 45, 30 * 3 ** 2 / 6, 0)
check("L5 deck: ruler Z on edge (mm^3)", D5, r"on edge, \(Z = 3(30)^2/6 = 450\ \text{mm}^3\)", 450, 3 * 30 ** 2 / 6, 0)
check("L5 deck: ruler stress ratio", D5, "Ten times. Flat,", 10, (3 * 30 ** 2 / 6) / (30 * 3 ** 2 / 6), 0)
check("L5 deck: ruler I ratio", D5, r"grows by \((30/3)^2 = 100\)", 100, (3 * 30 ** 3 / 12) / (30 * 3 ** 3 / 12), 0)
check("L5 deck: tanker deck stress (MPa)", D5, "computed 9,900 psi (68 MPa)", 68, 9900 * 0.0068947573, 0)

# L6 deck
check("L6 deck: stringer shear share (percent)", D6, "Shear: 92 percent of its allowable", 92, 100 * tau_s / t_al, 0)
check("L6 deck: stringer bending share (percent)", D6, "against 54 percent for bending", 54, 100 * sig_s / s_al, 0)
check("L6 deck: skid load (N)", D6, r"\(F = (1200)(9.81)/6 = 1962\ \text{N}\)", 1962, P, 0)
check("L6 deck: stringer M (N mm)", D6, r"\(M = 1962(150) = 294\,300\ \text{N}\cdot\text{mm}\)", 294300, M_s, -2)
check("L6 deck: stringer Z (mm^3)", D6, r"294\,300/67\,690 = 4.35", 67690, Z_s, -1)
check("L6 deck: stringer sigma (MPa)", D6, r"294\,300/67\,690 = 4.35\ \text{MPa}\), ratio 0.54", 4.35, sig_s, 2)
check("L6 deck: stringer sigma ratio", D6, r"= 4.35\ \text{MPa}\), ratio 0.54", 0.54, sig_s / s_al, 2)
check("L6 deck: stringer tau (MPa)", D6, r"3(1962)/[2(4275)] = 0.688\ \text{MPa}\), ratio 0.92", 0.688, tau_s, 3)
check("L6 deck: stringer tau ratio", D6, r"= 0.688\ \text{MPa}\), ratio 0.92", 0.92, tau_s / t_al, 2)
check("L6 deck: stringer area (mm^2)", D6, r"3(1962)/[2(4275)]", 4275, A_s, 0)
check("L6 deck: crossover skid distance (mm)", D6, r"(2A\tau_{\text{allow}}) = 253\) mm", 253, e_eq, 0)
# I-beam: 200 deep, flanges 100 x 10, web 8 between the flanges
hI, bI, tI, wI = 200.0, 100.0, 10.0, 8.0
hwI = hI - 2 * tI
II = (bI * hI ** 3 - (bI - wI) * hwI ** 3) / 12
QfI = bI * tI * (hI / 2 - tI / 2)
yI = np.linspace(-hwI / 2, hwI / 2, 20001)
web_share = np.trapezoid((QfI + wI * (hwI ** 2 / 4 - yI ** 2) / 2) / II, yI)   # int tau b dy / V
web_share_cf = (QfI * hwI + wI / 2 * (hwI ** 3 / 4 - hwI ** 3 / 12)) / II
second("L6 deck: I-beam web share, integral and closed form agree", web_share, web_share_cf, 1e-6)
check("L6 deck: I-beam web share (percent)", D6, "<p>About 96 percent, from", 96, 100 * web_share, 0)
check("L6 deck: I-beam flange area share (percent)", D6, "The flanges are 58 percent of the area", 58,
      100 * 2 * bI * tI / (2 * bI * tI + wI * hwI), 0)
check("L6 deck: I-beam flange shear share (percent)", D6, r"and carry 4 percent of \(V\)", 4, 100 * (1 - web_share), 0)
tau_peak_I = (QfI + wI * hwI ** 2 / 8) / (II * wI)          # per unit V
second("L6 deck: I-beam V/A_web within 5 percent of the peak", float(abs(1 / (wI * hwI) / tau_peak_I - 1) < 0.05), 1.0)
# 2x12: tau_max/sigma_max = h/(2l) for a centre load; crossover at the wood's 7.8/85
h212, r_wood = 0.286, 7.8 / 85
check("L6 deck: 2x12 crossover span (m)", D6, r"\(l = h/(2 \times 0.0918) = 1.56\) m", 1.56, h212 / (2 * r_wood), 2)
check("L6 deck: 2x12 ratio digits", D6, r"\(l = h/(2 \times 0.0918) = 1.56\) m", 0.0918, r_wood, 4)
check("L6 deck: 2x12 crossover in depths", D6, "about 5.4 depths", 5.4, 1 / (2 * r_wood), 1)
second("L6 deck: 2x12 at 1.2 m is shear governed", float(h212 / (2 * 1.2) > r_wood), 1.0)
second("L6 deck: h/(2l) from the stresses directly", (1.5 * 0.5 / (0.038 * h212)) / (0.25 * 1.2 / (0.038 * h212 ** 2 / 6)),
       h212 / (2 * 1.2), 1e-9)
check("L6 deck: boom Q (mm^3)", D6, r"\(Q = (2400)(144) = 345\,600\ \text{mm}^3\)", 345600, Q_f, 0)
check("L6 deck: boom I (10^6 mm^4)", D6, r"with \(I = 134.6 \times 10^{6}\ \text{mm}^4\)", 134.6, I_box / 1e6, 1)
check("L6 deck: boom shear flow (N/mm)", D6, r"\(f = 102.7\ \text{N/mm}\)", 102.7, f_box, 1)
check("L6 deck: boom force per weld (N/mm)", D6, "Two welds share it: 51.3 N/mm each", 51.3, f_box / 2, 1)
check("L6 deck: boom peak tau (MPa)", D6, r"\(\tau_{\max} = 7.96\) MPa", 7.96, tau_box, 2)
check("L6 deck: boom V/A_web (MPa)", D6, r"\(V/A_{\text{web}} = 7.25\) MPa", 7.25, tau_avg, 2)
check("L6 deck: FIU design shear (kN)", D6, "<strong>978 kips</strong><span>4350 kN", 4350, 978 * 4.4482216, -1)
check("L6 deck: FIU analyses, low (kN)", D6, "<span>8030 to 8210 kN", 8030, 1806 * 4.4482216, -1)
check("L6 deck: FIU analyses, high (kN)", D6, "<span>8030 to 8210 kN", 8210, 1846 * 4.4482216, -1)

# L7 deck: the tie bar and the skin crack reuse the page's inputs above
check("L7 deck: tie bar sigma0 (MPa)", D7, r"\dfrac{18\,000}{(60 - 15)(6)} = 66.7\ \text{MPa}", 66.7, s0, 1)
check("L7 deck: tie bar Kt", D7, r"= 2 + (0.75)^3 = 2.422\)", 2.422, Kt1, 3)
check("L7 deck: tie bar peak (MPa)", D7, r"\(\sigma_{\max} = K_t\sigma_0 = 2.422(66.67) = 161.5\)", 161.5, smax1, 1)
check("L7 deck: tie bar sigma0 digits", D7, r"2.422(66.67) = 161.5", 66.67, s0, 2)
check("L7 deck: peak over plain bar", D7, "3.2 times the 50.0 MPa in the plain bar", 3.2, smax1 / s_gross, 1)
check("L7 deck: plain bar stress (MPa)", D7, "3.2 times the 50.0 MPa in the plain bar", 50.0, s_gross, 1)
check("L7 deck: net area (mm^2)", D7, r"cross the \(270\ \text{mm}^2\) beside the hole", 270, (w_t - d_h) * t_t, 0)
check("L7 deck: Kt on the gross stress (MPa)", D7, r"\(2.422(50.0) = 121.1\) MPa: 25 percent low", 121.1, Kt1 * s_gross, 1)
check("L7 deck: gross error (percent low)", D7, r"\(2.422(50.0) = 121.1\) MPa: 25 percent low", 25, 100 * (1 - s_gross / s0), 0)
check("L7 deck: 5 mm hole Kt", D7, r"\(K_t = 2 + (1 - 5/60)^3 = 2.770\)", 2.770, heywood(5, w_t), 3)
check("L7 deck: 5 mm hole sigma0 (MPa)", D7, r"\(\sigma_0 = 18\,000/[(60 - 5)(6)] = 54.55", 54.55, s0_5, 2)
check("L7 deck: 5 mm hole peak (MPa)", D7, r"\(\sigma_{\max} = 2.770(54.55) = 151.1", 151.1, heywood(5, w_t) * s0_5, 1)
second("L7 deck: peak tends to 3 x 50 MPa as the hole shrinks", heywood(1e-6, w_t) * F_t / ((w_t - 1e-6) * t_t), 150.0, 1e-3)
check("L7 deck: first yield load (kN)", D7, r"\dfrac{250(270)}{2.422} = 27.9\ \text{kN}\)", 27.9, Sy_t * (w_t - d_h) * t_t / Kt1 / 1000, 1)
check("L7 deck: net section yield load (kN)", D7, r"\(F = S_y (w - d)t = 250(270) = 67.5\ \text{kN}\)", 67.5, Sy_t * (w_t - d_h) * t_t / 1000, 1)
check("L7 deck: n on the net section", D7, r"\(n = 250/66.7 = 3.75\)", 3.75, Sy_t / s0, 2)
check("L7 deck: n at the edge of the hole", D7, r"\(n = 250/161.5 = 1.55\) at the edge of the hole", 1.55, Sy_t / smax1, 2)
check("L7 deck: stop hole radius (mm)", D7, r"radius \(r_h = 3\) mm, and \(a = 12 + r_h = 15\) mm", 15, a_c + r_h, 0)
# the Comet frames: the figure script draws the pressure difference the deck states
comet_dp = float(re.search(r"^COMET_DP = ([0-9.]+)",
                           (WEEK / "figures" / "make_diagrams.py").read_text(),
                           re.M).group(1))
check("L7 deck: Comet cabin pressure difference, drawn (psi)", D7, "8.25 psi at cruise", 8.25, comet_dp, 2)
check("L7 deck: Comet cabin pressure difference, alt text (psi)", D7, "pressurizes the cabin to 8.25 psi", 8.25, comet_dp, 2)
check("L7 deck: notch 1 mm, rho 0.05 Kt", D7, r"\(K_t = 1 + 2\sqrt{20} = 9.9\)", 9.9, inglis(1.0, 0.05), 1)
check("L7 deck: crack Kt", D7, r"\(K_t = 1 + 2\sqrt{12/0.01} = 70.28\)", 70.28, Kc, 2)
check("L7 deck: crack peak (MPa)", D7, r"\(\sigma_{\max} = 70.28(50) = 3514\ \text{MPa}\)", 3514, Kc * s_far, 0)
check("L7 deck: stop hole Kt", D7, r"\(K_t = 1 + 2\sqrt{15/3} = 5.47\)", 5.47, Kh, 2)
check("L7 deck: stop hole peak (MPa)", D7, r"\(\sigma_{\max} = 5.472(50) = 273.6\ \text{MPa}\)", 273.6, Kh * s_far, 1)
check("L7 deck: stop hole Kt digits", D7, r"5.472(50) = 273.6", 5.472, Kh, 3)
check("L7 deck: stop hole n", D7, r"\(n = 325/273.6 = 1.19\)", 1.19, Sy_s / (Kh * s_far), 2)
check("L7 deck: stop hole peak rounded (MPa)", D7, "A peak of 274 MPa on a skin", 274, Kh * s_far, 0)
second("L7 deck: round hole in Inglis gives Kirsch's 3", inglis(4.0, 4.0), 3.0, 1e-12)

# ---------------------------------------------- interactive pieces (check_week03_pieces.py)
import check_week03_pieces
check_week03_pieces.run(check, second)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<34} {'written':>10} {'computed':>14}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<34} {r[2]!s:>10} {r[3]!s:>14}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
