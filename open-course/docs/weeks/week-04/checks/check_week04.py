"""Recompute every number stated in Week 4 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: the eigenvalues of the stress matrix against Mohr's circle, the
stress-transformation equation at the principal angle, thin-wall formulas
against exact ones, invariants in two frames, or a numerical search. Exits
non-zero on any mismatch or any text not found.

Run from anywhere:  python check_week04.py
"""
import math
import re
import sys
from pathlib import Path

import numpy as np

WEEK = Path(__file__).resolve().parents[1]
rows, failures = [], 0
pi = math.pi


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


def mohr(sx, sy, txy):
    """C, R and the principal stresses ranked with the free surface's zero."""
    C = (sx + sy) / 2
    R = math.hypot((sx - sy) / 2, txy)
    s1, s2, s3 = sorted([C + R, C - R, 0.0], reverse=True)
    return C, R, s1, s2, s3


def eig(sx, sy, txy, sz=0.0):
    return sorted(np.linalg.eigvalsh(np.array([[sx, txy, 0], [txy, sy, 0],
                                               [0, 0, sz]])), reverse=True)


def eq38(sx, sy, txy, phi_deg):
    """Shigley Eq. (3-8): normal stress on a face turned phi from x."""
    p = math.radians(2 * phi_deg)
    return (sx + sy) / 2 + (sx - sy) / 2 * math.cos(p) + txy * math.sin(p)


def phi_p(sx, sy, txy):
    return math.degrees(0.5 * math.atan2(2 * txy, sx - sy))


L8, L9, L10 = ("l8-critical-point.md", "l9-full-pipeline.md",
               "l10-three-dimensional-stress.md")
HW, KEY, IDX = "homework-3.md", "homework-3-key.md", "index.md"

# ============================================ L8 Example 1, go-kart axle
d, F, s, T = 25.0, 1000.0, 150.0, 100e3            # mm, N, mm, N mm
M = F * s
A = pi * d ** 2 / 4
sx = 32 * M / (pi * d ** 3)
tx = 16 * T / (pi * d ** 3)
C, R, s1, s2, s3 = mohr(sx, 0, tx)
tV = 4 * F / (3 * A)
check("L8 Ex1 M (N m)", L8, r"(150\ \text{mm}) = 150\ \text{N m}$", 150, M / 1e3, 0)
check("L8 Ex1 sigma_x (MPa)", L8, r"{\pi (25\ \text{mm})^3} = 97.8\ \text{MPa}$", 97.8, sx, 1)
check("L8 Ex1 tau_xy (MPa)", L8, r"{\pi (25\ \text{mm})^3} = 32.6\ \text{MPa}$", 32.6, tx, 1)
check("L8 Ex1 C (MPa)", L8, r"$C = 97.8/2 = 48.9\ \text{MPa}$", 48.9, C, 1)
check("L8 Ex1 R (MPa)", L8, r"$R = \sqrt{48.9^2 + 32.6^2} = 58.8\ \text{MPa}$", 58.8, R, 1)
check("L8 Ex1 C + R (MPa)", L8, r"$C + R = 107.7\ \text{MPa}$", 107.7, C + R, 1)
check("L8 Ex1 C - R (MPa)", L8, r"$C - R = -9.9\ \text{MPa}$", -9.9, C - R, 1)
check("L8 Ex1 tau_max (MPa)", L8, r"$\tau_{\max} = (107.7 - (-9.9))/2 = 58.8\ \text{MPa}$", 58.8, (s1 - s3) / 2, 1)
check("L8 Ex1 phi_p (deg)", L8, r"gives $\phi_p = 16.8°$", 16.8, phi_p(sx, 0, tx), 1)
check("L8 Ex1 area (mm^2)", L8, r"(3 \times 490.9) = 2.7\ \text{MPa}$", 490.9, A, 1)
check("L8 Ex1 tau_V (MPa)", L8, r"(3 \times 490.9) = 2.7\ \text{MPa}$", 2.7, tV, 1)
check("L8 Ex1 shear at B (MPa)", L8, "$32.6 + 2.7 = 35.3$ MPa", 35.3, tx + tV, 1)
check("L8 Ex1 critical sigma_1 (MPa)", L8, r"$\sigma_1 = 107.7$ MPa and $\tau_{\max} = 58.8$ MPa, larger", 107.7, s1, 1)
second("L8 Ex1 eigenvalues = C + R", eig(sx, 0, tx)[0], C + R, 1e-9)
second("L8 Ex1 Eq. (3-8) at phi_p gives sigma_1", eq38(sx, 0, tx, phi_p(sx, 0, tx)), s1, 1e-9)

# check yourself 2: curb, 3.0 kN
F3 = 3000.0
sx3 = 32 * F3 * s / (pi * d ** 3)
C3, R3, s13, _, _ = mohr(sx3, 0, tx)
tV3 = 4 * F3 / (3 * A)
check("L8 Q2 M (N m)", L8, r"$M = 450$ N m, so $\sigma_x = 293.4$ MPa", 450, F3 * s / 1e3, 0)
check("L8 Q2 sigma_x (MPa)", L8, r"$M = 450$ N m, so $\sigma_x = 293.4$ MPa", 293.4, sx3, 1)
check("L8 Q2 C (MPa)", L8, r"$C = 146.7$ MPa and $R = 150.3$ MPa", 146.7, C3, 1)
check("L8 Q2 R (MPa)", L8, r"$C = 146.7$ MPa and $R = 150.3$ MPa", 150.3, R3, 1)
check("L8 Q2 sigma_1 (MPa)", L8, r"$\sigma_1 = 296.9$ MPa", 296.9, s13, 1)
check("L8 Q2 tau_V (MPa)", L8, r"At B, $\tau_V = 8.1$ MPa", 8.1, tV3, 1)
check("L8 Q2 shear at B (MPa)", L8, "$32.6 + 8.1 = 40.7$ MPa", 40.7, tx + tV3, 1)
# check yourself 1: in-plane -30 and -90
q1 = sorted([-30.0, -90.0, 0.0], reverse=True)
check("L8 Q1 tau_max (MPa)", L8, r"$\tau_{\max} = (0 - (-90))/2 = 45$ MPa", 45, (q1[0] - q1[2]) / 2, 0)
check("L8 Q1 in-plane R (MPa)", L8, "in-plane radius is only 30 MPa", 30, (-30 - (-90)) / 2, 0)

# ============================================ L8 Example 2, compressor tank
p, r, t = 1.2, 150.0, 1.8
hoop, axial = p * r / t, p * r / (2 * t)
check("L8 Ex2 hoop pr/t (MPa)", L8, "$pr/t = (1.2)(150)/1.8 = 100$ MPa", 100, hoop, 0)
second("L8 Ex2 axial = half hoop (MPa)", axial, 50.0, 1e-9)
C1, R1, a1, a2, a3 = mohr(axial, hoop, 0.0)
check("L8 Ex2 G1 tau_max (MPa)", L8, r"$\tau_{\max} = (100 - 0)/2 = 50\ \text{MPa}$", 50, (a1 - a3) / 2, 0)
check("L8 Ex2 G1 in-plane R (MPa)", L8, "$R = (100 - 50)/2 = 25$ MPa", 25, R1, 0)
# G2 reads the same field in axes turned 30 deg counterclockwise from the
# tank's axis: Shigley Eqs. (3-8) and (3-9) with sigma_x = axial, sigma_y = hoop
ph2 = math.radians(2 * 30.0)
g2x = (axial + hoop) / 2 + (axial - hoop) / 2 * math.cos(ph2)
g2y = (axial + hoop) / 2 - (axial - hoop) / 2 * math.cos(ph2)
g2t = -(axial - hoop) / 2 * math.sin(ph2)
check("L8 Ex2 G2 reading sigma_x (MPa)", L8, r"$\sigma_x = 62.5$ MPa, $\sigma_y = 87.5$ MPa, $\tau_{xy} = 21.7$ MPa", 62.5, g2x, 1)
check("L8 Ex2 G2 reading sigma_y (MPa)", L8, r"$\sigma_x = 62.5$ MPa, $\sigma_y = 87.5$ MPa, $\tau_{xy} = 21.7$ MPa", 87.5, g2y, 1)
check("L8 Ex2 G2 reading tau_xy (MPa)", L8, r"$\sigma_x = 62.5$ MPa, $\sigma_y = 87.5$ MPa, $\tau_{xy} = 21.7$ MPa", 21.7, g2t, 1)
C2, R2, b1, b2, b3 = mohr(g2x, g2y, g2t)
check("L8 Ex2 G2 C (MPa)", L8, "$C = (62.5 + 87.5)/2 = 75$ MPa", 75, C2, 0)
check("L8 Ex2 G2 R (MPa)", L8, r"$R = \sqrt{(-12.5)^2 + 21.7^2} = 25.0$ MPa", 25.0, R2, 1)
check("L8 Ex2 G2 R from the rounded reading (MPa)", L8, r"$R = \sqrt{(-12.5)^2 + 21.7^2} = 25.0$ MPa", 25.0, math.hypot(12.5, 21.7), 1)
check("L8 Ex2 G2 C + R (MPa)", L8, "so $C + R = 100.0$ MPa and", 100.0, C2 + R2, 1)
check("L8 Ex2 G2 C - R (MPa)", L8, "$C - R = 50.0$ MPa: the same principal stresses", 50.0, C2 - R2, 1)
check("L8 Ex2 G2 phi_p (deg)", L8, r"gives $\phi_p = -30°$: the 50 MPa direction", -30,
      math.degrees(0.5 * math.atan(2 * 21.7 / (62.5 - 87.5))), 0)  # Eq. (3-13), principal value
check("L8 Ex2 G2 50 MPa at phi_p (MPa)", L8, r"gives $\phi_p = -30°$: the 50 MPa direction", 50, eq38(g2x, g2y, g2t, -30.0), 0)
check("L8 Ex2 G2 tau_max (MPa)", L8, r"$\tau_{\max} = 100.0/2 = 50.0\ \text{MPa}$", 50.0, (b1 - b3) / 2, 1)
check("L8 Ex2 G2 in-plane R (MPa)", L8, "against an in-plane $R$ of 25.0 MPa", 25.0, R2, 1)
check("L8 Ex2 result (MPa)", L8, "**Largest shear: 50 MPa at both gauges", 50, (b1 - b3) / 2, 0)
check("L8 Ex2 inner surface sigma_3 (MPa)", L8, r"principal stress, $\sigma_3 = -1.2$ MPa, and", -1.2, -p, 1)
check("L8 Ex2 inner surface tau_max (MPa)", L8, r"$\tau_{\max} = (100 + 1.2)/2 = 50.6$ MPa there", 50.6, (hoop + p) / 2, 1)
check("L8 Ex2 inner surface increase (percent)", L8, "there, about 1 percent more", 1, ((hoop + p) / 2 / 50 - 1) * 100, 0)
second("L8 Ex2 G2 eigenvalues equal G1's", eig(g2x, g2y, g2t)[0], hoop, 1e-9)
second("L8 Ex2 G2 sum of normal stresses equals G1's", g2x + g2y, axial + hoop, 1e-9)

# ============================================ L9 Example 1, mixer shaft
d, Ft, rp, s = 10.0, 300.0, 20.0, 30.0
T, M = Ft * rp, Ft * s
A = pi * d ** 2 / 4
sx = 32 * M / (pi * d ** 3)
tx = 16 * T / (pi * d ** 3)
C, R, s1, s2, s3 = mohr(sx, 0, tx)
tV = 4 * Ft / (3 * A)
Fr = Ft * math.tan(math.radians(20))
Fres = math.hypot(Ft, Fr)
M2 = Fres * s
sx2 = 32 * M2 / (pi * d ** 3)
C2, R2, t1, _, t3 = mohr(sx2, 0, tx)
check("L9 Ex1 T (N m)", L9, r"(20\ \text{mm}) = 6.0\ \text{N m}$", 6.0, T / 1e3, 1)
check("L9 Ex1 M (N m)", L9, r"$M = (300\ \text{N})(30\ \text{mm}) = 9.0\ \text{N m}$", 9.0, M / 1e3, 1)
check("L9 Ex1 sigma_x (MPa)", L9, r"{\pi (10\ \text{mm})^3} = 91.7\ \text{MPa}$", 91.7, sx, 1)
check("L9 Ex1 tau_xy (MPa)", L9, r"{\pi (10\ \text{mm})^3} = 30.6\ \text{MPa}$", 30.6, tx, 1)
check("L9 Ex1 C (MPa)", L9, r"$C = 45.8$ MPa and $R = \sqrt{45.8^2 + 30.6^2} = 55.1$ MPa", 45.8, C, 1)
check("L9 Ex1 R (MPa)", L9, r"$C = 45.8$ MPa and $R = \sqrt{45.8^2 + 30.6^2} = 55.1$ MPa", 55.1, R, 1)
check("L9 Ex1 sigma_1 (MPa)", L9, r"so $\sigma_1 = 100.9$ MPa", 100.9, s1, 1)
check("L9 Ex1 sigma_3 (MPa)", L9, r"$\sigma_3 = -9.3$ MPa and", -9.3, s3, 1)
check("L9 Ex1 area (mm^2)", L9, r"(3 \times 78.5) = 5.1$ MPa", 78.5, A, 1)
check("L9 Ex1 tau_V (MPa)", L9, r"(3 \times 78.5) = 5.1$ MPa", 5.1, tV, 1)
check("L9 Ex1 shear at B (MPa)", L9, "$30.6 + 5.1 = 35.7$ MPa", 35.7, tx + tV, 1)
check("L9 Ex1 F_r (N)", L9, r"$F_r = F_t \tan 20° = 109.2$ N", 109.2, Fr, 1)
check("L9 Ex1 resultant (N)", L9, r"$\sqrt{300^2 + 109.2^2} = 319.3$ N", 319.3, Fres, 1)
check("L9 Ex1 M with F_r (N m)", L9, r"= 9.58\ \text{N m}$, 6.4 percent more", 9.58, M2 / 1e3, 2)
check("L9 Ex1 M increase (percent)", L9, r"= 9.58\ \text{N m}$, 6.4 percent more", 6.4, (M2 / M - 1) * 100, 1)
check("L9 Ex1 sigma_x with F_r (MPa)", L9, r"$\sigma_x = 97.6$ MPa, $C = 48.8$ MPa", 97.6, sx2, 1)
check("L9 Ex1 C with F_r (MPa)", L9, r"$\sigma_x = 97.6$ MPa, $C = 48.8$ MPa", 48.8, C2, 1)
check("L9 Ex1 R with F_r (MPa)", L9, r"and $R = 57.6$ MPa, so", 57.6, R2, 1)
check("L9 Ex1 sigma_1 with F_r (MPa)", L9, r"$\sigma_1 = 106.3$ MPa and $\tau_{\max} = 57.6$ MPa. Point A", 106.3, t1, 1)
check("L9 Ex1 sigma_1 low without F_r (percent)", L9, "puts them 5 and", 5, (t1 - s1) / t1 * 100, 0)
check("L9 Ex1 tau_max low without F_r (percent)", L9, "4 percent low.", 4, (R2 - R) / R2 * 100, 0)
second("L9 Ex1 eigenvalues", eig(sx2, 0, tx)[0], t1, 1e-9)
# check yourself 1: gear at 15 mm
sxq = 32 * Ft * 15 / (pi * d ** 3)
Cq, Rq, q1_, _, _ = mohr(sxq, 0, tx)
check("L9 Q1 M (N m)", L9, "$M = (300)(15) = 4.5$ N m", 4.5, Ft * 15 / 1e3, 1)
check("L9 Q1 sigma_x (MPa)", L9, r"so $\sigma_x = 45.8$ MPa with the same", 45.8, sxq, 1)
check("L9 Q1 C (MPa)", L9, "$C = 22.9$ MPa and $R = 38.2$ MPa", 22.9, Cq, 1)
check("L9 Q1 R (MPa)", L9, "$C = 22.9$ MPa and $R = 38.2$ MPa", 38.2, Rq, 1)
check("L9 Q1 sigma_1 (MPa)", L9, r"$\sigma_1 = 61.1$ MPa and $\tau_{\max} = 38.2$ MPa, 31 percent", 61.1, q1_, 1)
check("L9 Q1 shear reduction (percent)", L9, "MPa, 31 percent less", 31, (1 - Rq / R) * 100, 0)
check("L9 Q3 R (MPa)", L9, "the in-plane circle has $R = 55.1$ MPa", 55.1, R, 1)
check("L9 Q3 with F_r (MPa)", L9, "With the radial force it is 57.6 MPa.", 57.6, R2, 1)

# ============================================ L9 Example 2, pump shaft
d, Fa, Fr, s, H, n = 20.0, 2500.0, 500.0, 60.0, 3800.0, 1450.0
w = n * 2 * pi / 60
Tcalc = H / w                                       # N m
T = 25.0e3                                          # N mm, as rounded on the page
A = pi * d ** 2 / 4
M = Fr * s
sa = Fa / A
sb = 32 * M / (pi * d ** 3)
tx = 16 * T / (pi * d ** 3)
check("L9 Ex2 omega (rad/s)", L9, r"$\omega = 1450(2\pi/60) = 151.8$ rad/s", 151.8, w, 1)
check("L9 Ex2 T (N m)", L9, r"$T = H/\omega = 3800/151.8 = 25.0\ \text{N m}$", 25.0, Tcalc, 1)
check("L9 Ex2 M (N m)", L9, r"$M = (500\ \text{N})(60\ \text{mm}) = 30.0\ \text{N m}$", 30.0, M / 1e3, 1)
check("L9 Ex2 area (mm^2)", L9, r"$A = \pi (20)^2/4 = 314.2\ \text{mm}^2$", 314.2, A, 1)
check("L9 Ex2 F_a/A (MPa)", L9, "$F_a/A = 2500/314.2 = 7.96$ MPa", 7.96, sa, 2)
check("L9 Ex2 bending (MPa)", L9, r"$32M/(\pi d^3) = 38.2$ MPa", 38.2, sb, 1)
check("L9 Ex2 tau_xy (MPa)", L9, r"$\tau_{xy} = 16T/(\pi d^3) = 15.9$ MPa", 15.9, tx, 1)
check("L9 Ex2 top sigma_x (MPa)", L9, r"$\sigma_x = 7.96 + 38.2 = 46.2$ MPa", 46.2, sa + sb, 1)
check("L9 Ex2 bottom sigma_x (MPa)", L9, r"$\sigma_x = 7.96 - 38.2 = -30.2$ MPa", -30.2, sa - sb, 1)
Ct, Rt, u1, _, u3 = mohr(sa + sb, 0, tx)
Cb, Rb, v1, _, v3 = mohr(sa - sb, 0, tx)
check("L9 Ex2 top C (MPa)", L9, r"Top: $C = 23.1$ MPa", 23.1, Ct, 1)
check("L9 Ex2 top R (MPa)", L9, r"$R = \sqrt{23.1^2 + 15.9^2} = 28.0$ MPa", 28.0, Rt, 1)
check("L9 Ex2 top sigma_1 (MPa)", L9, r"$\sigma_1 = 51.1$ MPa, $\sigma_3 = -5.0$ MPa", 51.1, u1, 1)
check("L9 Ex2 top sigma_3 (MPa)", L9, r"$\sigma_1 = 51.1$ MPa, $\sigma_3 = -5.0$ MPa", -5.0, u3, 1)
check("L9 Ex2 bottom C (MPa)", L9, r"Bottom: $C = -15.1$ MPa and $R = 22.0$ MPa", -15.1, Cb, 1)
check("L9 Ex2 bottom R (MPa)", L9, r"Bottom: $C = -15.1$ MPa and $R = 22.0$ MPa", 22.0, Rb, 1)
check("L9 Ex2 bottom sigma_1 (MPa)", L9, r"$\sigma_1 = 6.8$ MPa,", 6.8, v1, 1)
check("L9 Ex2 bottom sigma_3 (MPa)", L9, r"$\sigma_3 = -37.1$ MPa and $\tau_{\max} = 22.0$ MPa", -37.1, v3, 1)
tVp = 4 * Fr / (3 * A)
check("L9 Ex2 neutral-axis shear (MPa)", L9, r"(3 \times 314.2) = 18.0$ MPa", 18.0, tx + tVp, 1)
check("L9 Ex2 neutral-axis half sigma (MPa)", L9, r"\sqrt{3.98^2 + 18.0^2} = 18.5$ MPa", 3.98, sa / 2, 2)
check("L9 Ex2 neutral-axis tau_max (MPa)", L9, r"\sqrt{3.98^2 + 18.0^2} = 18.5$ MPa", 18.5, math.hypot(sa / 2, tx + tVp), 1)
_, _, w1, _, _ = mohr(sb, 0, tx)
check("L9 Ex2 sigma_1 without thrust (MPa)", L9, r"would give $\sigma_1 = 44.0$ MPa, 14 percent low", 44.0, w1, 1)
check("L9 Ex2 thrust error (percent)", L9, r"would give $\sigma_1 = 44.0$ MPa, 14 percent low", 14, (u1 - w1) / u1 * 100, 0)
second("L9 Ex2 T from 3.8 kW rounds to 25.0 N m", round(Tcalc, 1), 25.0, 1e-9)
# check yourself 2: thrust reversed
Cr, Rr, x1, _, x3 = mohr(-sa - sb, 0, tx)
check("L9 Q2 F_a/A (MPa)", L9, "$F_a/A = -7.96$ MPa", -7.96, -sa, 2)
check("L9 Q2 bottom sigma_x (MPa)", L9, "$-7.96 - 38.2 = -46.2$ MPa", -46.2, -sa - sb, 1)
check("L9 Q2 sigma_1 (MPa)", L9, r"$\sigma_1 = 5.0$ MPa, $\sigma_3 = -51.1$ MPa and $\tau_{\max} = 28.0$ MPa", 5.0, x1, 1)
check("L9 Q2 sigma_3 (MPa)", L9, r"$\sigma_1 = 5.0$ MPa, $\sigma_3 = -51.1$ MPa and $\tau_{\max} = 28.0$ MPa", -51.1, x3, 1)
check("L9 Q2 tau_max (MPa)", L9, r"$\sigma_1 = 5.0$ MPa, $\sigma_3 = -51.1$ MPa and $\tau_{\max} = 28.0$ MPa", 28.0, Rr, 1)

# ============================================ L10 Example 1, robot wrist
d, F, Fa, L, T = 30.0, 4000.0, 8000.0, 120.0, 150e3
A = pi * d ** 2 / 4
M = F * L
sa = Fa / A
sb = 32 * M / (pi * d ** 3)
tT = 16 * T / (pi * d ** 3)
tV = 4 * F / (3 * A)
sxA = sa + sb
C, R, s1, s2, s3 = mohr(sxA, 0, tT)
S = np.array([[sxA, tT, 0], [tT, 0, 0], [0, 0, 0]])
I1 = np.trace(S)
I2 = (S[0, 0] * S[1, 1] + S[1, 1] * S[2, 2] + S[2, 2] * S[0, 0]
      - S[0, 1] ** 2 - S[1, 2] ** 2 - S[0, 2] ** 2)
I3 = np.linalg.det(S)
roots = sorted(np.roots([1, -I1, I2, -I3]).real, reverse=True)
check("L10 Ex1 M (N m)", L10, r"(120\ \text{mm}) = 480\ \text{N m}$", 480, M / 1e3, 0)
check("L10 Ex1 area (mm^2)", L10, r"$A = \pi(30)^2/4 = 706.9\ \text{mm}^2$", 706.9, A, 1)
check("L10 Ex1 F_a/A (MPa)", L10, r"$F_a/A = 11.3$ MPa and $32M/(\pi d^3) = 181.1$ MPa", 11.3, sa, 1)
check("L10 Ex1 bending (MPa)", L10, r"$F_a/A = 11.3$ MPa and $32M/(\pi d^3) = 181.1$ MPa", 181.1, sb, 1)
check("L10 Ex1 sigma_x at A (MPa)", L10, r"$\sigma_x = 11.3 + 181.1 = 192.4$ MPa", 192.4, sxA, 1)
check("L10 Ex1 tau_xy (MPa)", L10, r"$\tau_{xy} = 16T/(\pi d^3) = 28.3$ MPa", 28.3, tT, 1)
check("L10 Ex1 matrix entry (MPa)", L10, "192.4 & 28.3 & 0", 192.4, S[0, 0], 1)
check("L10 Ex1 I_1 (MPa)", L10, "Invariants: $I_1 = 192.4$", 192.4, I1, 1)
check("L10 Ex1 I_2 (MPa^2)", L10, "$I_2 = -28.3^2 = -800.6$", -800.6, I2, 1)
check("L10 Ex1 root 1 (MPa)", L10, "$196.5$, $0$ and $-4.1$ MPa", 196.5, roots[0], 1)
check("L10 Ex1 root 3 (MPa)", L10, "$196.5$, $0$ and $-4.1$ MPa", -4.1, roots[2], 1)
check("L10 Ex1 C (MPa)", L10, "$C = 96.2$ MPa and $R = 100.3$ MPa", 96.2, C, 1)
check("L10 Ex1 R (MPa)", L10, "$C = 96.2$ MPa and $R = 100.3$ MPa", 100.3, R, 1)
check("L10 Ex1 tau_max (MPa)", L10, r"$\tau_{\max} = (196.5 + 4.1)/2 = 100.3$ MPa", 100.3, (s1 - s3) / 2, 1)
second("L10 Ex1 I_3 is zero", I3, 0.0, 1e-6)
second("L10 Ex1 cubic root = C + R", roots[0], C + R, 1e-9)
second("L10 Ex1 eigvalsh = C - R", eig(sxA, 0, tT)[2], C - R, 1e-9)
CB, RB, y1, _, y3 = mohr(sa, 0, tT + tV)
check("L10 Ex1 tau_V (MPa)", L10, r"$\tau = 28.3 + 4V/(3A) = 28.3 + 7.5 = 35.8$ MPa", 7.5, tV, 1)
check("L10 Ex1 shear at B (MPa)", L10, r"$\tau = 28.3 + 4V/(3A) = 28.3 + 7.5 = 35.8$ MPa", 35.8, tT + tV, 1)
check("L10 Ex1 C at B (MPa)", L10, "so $C = 5.7$ MPa,", 5.7, CB, 1)
check("L10 Ex1 R at B (MPa)", L10, r"$R = 36.3$ MPa, $\sigma_1 = 41.9$ MPa", 36.3, RB, 1)
check("L10 Ex1 sigma_1 at B (MPa)", L10, r"$R = 36.3$ MPa, $\sigma_1 = 41.9$ MPa", 41.9, y1, 1)
_, Rbot, _, _, _ = mohr(sa - sb, 0, tT)
check("L10 Ex1 bottom sigma_x (MPa)", L10, r"$\sigma_x = 11.3 - 181.1 = -169.8$ MPa", -169.8, sa - sb, 1)
check("L10 Ex1 bottom tau_max (MPa)", L10, r"$\tau_{\max} = 89.5$ MPa.", 89.5, Rbot, 1)
check("L10 Ex1 ratio A to B", L10, "2.8 times the", 2.8, R / RB, 1)
check("L10 Ex1 push case (MPa)", L10, "would carry $-192.4$ MPa", -192.4, -sa - sb, 1)
second("L10 Ex1 push case tau_max equals A", mohr(-sa - sb, 0, tT)[1], R, 1e-9)

# ============================================ L10 Example 2, countershaft
d, F, rp, s = 25.0, 6000.0, 35.0, 15.0
A = pi * d ** 2 / 4
T, M = F * rp, F * s
sb = 32 * M / (pi * d ** 3)
tT = 16 * T / (pi * d ** 3)
tV = 4 * F / (3 * A)
C, R, s1, s2, s3 = mohr(sb, 0, tT)
check("L10 Ex2 T (N m)", L10, r"(35\ \text{mm}) = 210\ \text{N m}$", 210, T / 1e3, 0)
check("L10 Ex2 M (N m)", L10, r"(15\ \text{mm}) = 90\ \text{N m}$", 90, M / 1e3, 0)
check("L10 Ex2 sigma_x (MPa)", L10, r"$\sigma_x = 32M/(\pi d^3) = 58.7$ MPa", 58.7, sb, 1)
check("L10 Ex2 tau_xy (MPa)", L10, r"$\tau_{xy} = 16T/(\pi d^3) = 68.4$ MPa", 68.4, tT, 1)
check("L10 Ex2 C (MPa)", L10, r"so $C = 29.3$ MPa, $R = 74.5$ MPa", 29.3, C, 1)
check("L10 Ex2 R (MPa)", L10, r"so $C = 29.3$ MPa, $R = 74.5$ MPa", 74.5, R, 1)
check("L10 Ex2 sigma_1 (MPa)", L10, r"$\sigma_1 = 103.8$ MPa,", 103.8, s1, 1)
check("L10 Ex2 sigma_3 (MPa)", L10, r"$\sigma_3 = -45.1$ MPa and $\tau_{\max} = 74.5$ MPa.", -45.1, s3, 1)
check("L10 Ex2 tau_V (MPa)", L10, r"(3 \times 490.9) = 16.3$ MPa", 16.3, tV, 1)
check("L10 Ex2 shear at B (MPa)", L10, r"$\tau = 68.4 + 16.3 = 84.7$ MPa", 84.7, tT + tV, 1)
check("L10 Ex2 ratio d/(6s)", L10, "Here that is $25/90 = 0.28$", 0.28, d / (6 * s), 2)
check("L10 Ex2 go-kart ratio", L10, "$25/900 = 0.03$", 0.03, 25 / (6 * 150), 2)
second("L10 Ex2 d/(6s) from the two formulas", tV / sb, d / (6 * s), 1e-12)
lo, hi = 1.0, 200.0                                 # bisection for the tie
g = lambda x: math.hypot(16 * F * x / (pi * d ** 3), tT) - (tT + tV)
for _ in range(100):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
check("L10 Ex2 tie overhang (mm)", L10, "gives $s = 25.5$ mm", 25.5, lo, 1)
check("L10 Ex2 result (MPa)", L10, r"$\tau_{\max} = 84.7$ MPa.** A short", 84.7, tT + tV, 1)
# check yourself 1: invariants in the principal frame (wrist, point A)
d0, F0, Fa0, L0, T0 = 30.0, 4000.0, 8000.0, 120.0, 150e3
sxw = Fa0 / (pi * d0 ** 2 / 4) + 32 * F0 * L0 / (pi * d0 ** 3)
tw = 16 * T0 / (pi * d0 ** 3)
_, _, w1, w2, w3 = mohr(sxw, 0, tw)
check("L10 Q1 I_1 principal (MPa)", L10, r"$I_1 = 196.5 + 0 - 4.1 = 192.4$", 192.4, w1 + w2 + w3, 1)
check("L10 Q1 I_2 principal (MPa^2)", L10, "+ (-4.1)(196.5) = -800.6$", -800.6, w1 * w2 + w2 * w3 + w3 * w1, 1)
# check yourself 2: spacer, 40 mm
sxs = 32 * F * 40 / (pi * d ** 3)
_, Rs, _, _, _ = mohr(sxs, 0, tT)
check("L10 Q2 M (N m)", L10, r"$M = (6000)(40) = 240$ N m, so $\sigma_x = 156.5$ MPa", 240, F * 40 / 1e3, 0)
check("L10 Q2 sigma_x (MPa)", L10, r"$M = (6000)(40) = 240$ N m, so $\sigma_x = 156.5$ MPa", 156.5, sxs, 1)
check("L10 Q2 half sigma (MPa)", L10, r"$R = \sqrt{78.2^2 + 68.4^2} = 103.9$ MPa", 78.2, sxs / 2, 1)
check("L10 Q2 R (MPa)", L10, r"$R = \sqrt{78.2^2 + 68.4^2} = 103.9$ MPa", 103.9, Rs, 1)
check("L10 Q2 increase (percent)", L10, "23 percent more than before", 23, (Rs / (tT + tV) - 1) * 100, 0)
# check yourself 3: press-fit point
Cp, Rp = 50.0, math.hypot(30.0, 30.0)
pr = sorted([Cp + Rp, Cp - Rp, -40.0], reverse=True)
check("L10 Q3 C (MPa)", L10, r"$C = 50$ MPa and $R = \sqrt{30^2 + 30^2} = 42.4$ MPa", 50, (80 + 20) / 2, 0)
check("L10 Q3 R (MPa)", L10, r"$C = 50$ MPa and $R = \sqrt{30^2 + 30^2} = 42.4$ MPa", 42.4, Rp, 1)
check("L10 Q3 sigma_1 (MPa)", L10, "92.4 and 7.6 MPa", 92.4, pr[0], 1)
check("L10 Q3 sigma_2 (MPa)", L10, "92.4 and 7.6 MPa", 7.6, pr[1], 1)
check("L10 Q3 tau_max (MPa)", L10, r"$\tau_{\max} = (92.4 + 40)/2 = 66.2$ MPa", 66.2, (pr[0] - pr[2]) / 2, 1)
second("L10 Q3 eigenvalues", eig(80.0, 20.0, 30.0, -40.0)[0], pr[0], 1e-9)

# ============================================ Homework 3, problem 1
d, Tn, a, s = 18.0, 140e3, 200.0, 200.0
F = Tn / a
M = F * s
A = pi * d ** 2 / 4
sx = 32 * M / (pi * d ** 3)
tx = 16 * Tn / (pi * d ** 3)
C, R, s1, s2, s3 = mohr(sx, 0, tx)
tV = 4 * F / (3 * A)
check("HW P1 F (N)", KEY, r"= 700\ \text{N}$.", 700, F, 0)
check("HW P1 M (N m)", KEY, r"$M = Fs = (700\ \text{N})(200\ \text{mm}) = 140\ \text{N m}$", 140, M / 1e3, 0)
check("HW P1 pi d^3 (mm^3)", KEY, r"= 18\,322\ \text{mm}^3$", 18322, pi * d ** 3, 0)
check("HW P1 sigma_x (MPa)", KEY, r"{18\,322} = 244.5\ \text{MPa}$", 244.5, sx, 1)
check("HW P1 tau_xy (MPa)", KEY, r"{18\,322} = 122.3\ \text{MPa}$", 122.3, tx, 1)
check("HW P1 R (MPa)", KEY, r"$R = \sqrt{122.3^2 + 122.3^2} = 172.9$ MPa", 172.9, R, 1)
check("HW P1 sigma_1 (MPa)", KEY, r"so $\sigma_1 = 295.2$ MPa, $\sigma_2 = 0$, $\sigma_3 = -50.6$ MPa", 295.2, s1, 1)
check("HW P1 sigma_3 (MPa)", KEY, r"so $\sigma_1 = 295.2$ MPa, $\sigma_2 = 0$, $\sigma_3 = -50.6$ MPa", -50.6, s3, 1)
check("HW P1 area (mm^2)", KEY, r"(3 \times 254.5) = 3.7$ MPa", 254.5, A, 1)
check("HW P1 tau_V (MPa)", KEY, r"(3 \times 254.5) = 3.7$ MPa", 3.7, tV, 1)
check("HW P1 shear at neutral axis (MPa)", KEY, "$122.3 + 3.7 = 125.9$ MPa", 125.9, tx + tV, 1)
check("HW P1 two-hand force (N)", KEY, "each force is $T/(2a) = 350$ N", 350, Tn / (2 * a), 0)
check("HW P1 factor on sigma_1", KEY, "$295.2/122.3 = 2.41$", 2.41, s1 / tx, 2)
check("HW P1 factor on tau_max", KEY, "$172.9/122.3 = 1.41$", 1.41, R / tx, 2)
check("HW P1 answer sigma_1 (MPa)", KEY, r"carries $\sigma_1 = 295.2$ MPa and $\tau_{\max} = 172.9$ MPa", 295.2, s1, 1)
check("HW P1 answer tau_max (MPa)", KEY, r"carries $\sigma_1 = 295.2$ MPa and $\tau_{\max} = 172.9$ MPa", 172.9, R, 1)
check("HW P1 answer bottom (MPa)", KEY, r"$\sigma_3 = -295.2$ MPa and the same", -295.2, -s1, 1)
check("HW P1 answer two hands (MPa)", KEY, r"with $\sigma_1 = \tau_{\max} = 122.3$ MPa all around", 122.3, tx, 1)
check("HW P1 answer factor 2.41", KEY, "factor of 2.41 and", 2.41, s1 / tx, 2)
check("HW P1 answer factor 1.41", KEY, "by a factor of 1.41.", 1.41, R / tx, 2)
check("HW P1 sanity 1 + sqrt 2", KEY, r"= 2.414 \times 122.3 = 295.2$ MPa", 2.414, 1 + math.sqrt(2), 3)
check("HW P1 sanity Eq. (3-8) (MPa)", KEY, r"122.3\sin 45° = 295.2$ MPa", 295.2, eq38(sx, 0, tx, 22.5), 1)
second("HW P1 phi_p is 22.5 deg", phi_p(sx, 0, tx), 22.5, 1e-9)
second("HW P1 two hands: no bending (N mm)", (s * F / 2) - (s * F / 2), 0.0)

# ============================================ Homework 3, problem 2
do, di, T, Fa = 40.0, 32.0, 300e3, 4000.0
A = pi * (do ** 2 - di ** 2) / 4
J = pi * (do ** 4 - di ** 4) / 32
sx, tx = Fa / A, T * (do / 2) / J
C, R, _, _, _ = mohr(sx, 0, tx)
sA, sB = C + R, C - R
ph = phi_p(sx, 0, tx)
pk, mn = 3 * sA - sB, 3 * sB - sA
check("HW P2 area (mm^2)", KEY, r"= 452.4\ \text{mm}^2$", 452.4, A, 1)
check("HW P2 sigma_x (MPa)", KEY, r"= 8.84\ \text{MPa}$.", 8.84, sx, 2)
check("HW P2 J (mm^4)", KEY, r"= 148\,384\ \text{mm}^4$", 148384, J, 0)
check("HW P2 tau_xy (MPa)", KEY, r"{148\,384} = 40.44\ \text{MPa}$", 40.44, tx, 2)
check("HW P2 C (MPa)", KEY, r"$C = 4.42$ MPa and $R = \sqrt{4.42^2 + 40.44^2} = 40.68$ MPa", 4.42, C, 2)
check("HW P2 R (MPa)", KEY, r"$C = 4.42$ MPa and $R = \sqrt{4.42^2 + 40.44^2} = 40.68$ MPa", 40.68, R, 2)
check("HW P2 sigma_A (MPa)", KEY, r"in-plane principal stresses are $\sigma_A = 45.10$ MPa", 45.10, sA, 2)
check("HW P2 sigma_B (MPa)", KEY, r"$\sigma_B = -36.26$ MPa.", -36.26, sB, 2)
check("HW P2 tan 2 phi", KEY, r"{8.84} = 9.15$, so $\phi_p = 41.9°$", 9.15, 2 * tx / sx, 2)
check("HW P2 phi_p (deg)", KEY, r"{8.84} = 9.15$, so $\phi_p = 41.9°$", 41.9, ph, 1)
check("HW P2 Eq. (3-8) check (MPa)", KEY, "returns 45.10 MPa", 45.10, eq38(sx, 0, tx, ph), 2)
check("HW P2 peak (MPa)", KEY, r"$3\sigma_A - \sigma_B = 3(45.10) - (-36.26) = 171.5\ \text{MPa}$", 171.5, pk, 1)
check("HW P2 location (deg)", KEY, r"$41.9° + 90° = 131.9°$", 131.9, ph + 90, 1)
check("HW P2 ratio", KEY, "$171.5/45.10 = 3.80$", 3.80, pk / sA, 2)
check("HW P2 pure-torsion limit 4 tau (MPa)", KEY, r"4\tau = 4(40.44) = 161.7$ MPa; in pure", 161.7, 3 * tx - (-tx), 1)
check("HW P2 answer just above the limit (MPa)", KEY, "above 161.7 MPa.", 161.7, 4 * tx, 1)
check("HW P2 most compressive (MPa)", KEY, r"$3\sigma_B - \sigma_A = -153.9$ MPa", -153.9, mn, 1)
check("HW P2 answer peak (MPa)", KEY, "**171.5 MPa**", 171.5, pk, 1)
check("HW P2 answer angle (deg)", KEY, "**131.9° from the shaft's axis**", 131.9, ph + 90, 1)
check("HW P2 answer sigma_A angle (deg)", KEY, "is at 41.9°)", 41.9, ph, 1)
check("HW P2 answer ratio", KEY, r"That is **3.80 times** the plain shaft's $\sigma_1 = 45.1$ MPa.", 3.80, pk / sA, 2)
check("HW P2 answer sigma_1 (MPa)", KEY, r"That is **3.80 times** the plain shaft's $\sigma_1 = 45.1$ MPa.", 45.1, sA, 1)
rm, tw = (do + di) / 4, (do - di) / 2
check("HW P2 sanity thin-wall (MPa)", KEY, r"(4)) = 36.8$ MPa", 36.8, T / (2 * pi * rm ** 2 * tw), 1)
check("HW P2 sanity exact mid-wall (MPa)", KEY, "$Tr_m/J = 36.4$ MPa", 36.4, T * rm / J, 1)
check("HW P2 sanity difference (percent)", KEY, "is 1.2 percent above", 1.2, (T / (2 * pi * rm ** 2 * tw)) / (T * rm / J) * 100 - 100, 1)
check("HW P2 sanity scaled (MPa)", KEY, "gives the 40.4 MPa used above", 40.4, T * rm / J * 20 / 18, 1)
th = np.linspace(0, 2 * pi, 200001)
sth = (sA + sB) - 2 * (sA - sB) * np.cos(2 * th)
second("HW P2 peak by searching the edge (MPa)", float(sth.max()), pk, 1e-6)
second("HW P2 peak at 90 deg from sigma_A", math.degrees(th[int(np.argmax(sth))]), 90.0, 1e-3)
second("HW P2 pure-tension limit gives Kt = 3", 3 * 1.0 - 0.0, 3.0)

# ============================================ Homework 3, problem 3
do, di, h, e, F = 60.0, 52.0, 2.5, 1.2, 450.0
A = pi * (do ** 2 - di ** 2) / 4
I = pi * (do ** 4 - di ** 4) / 64
J = 2 * I
M, T = F * h * 1e3, F * e * 1e3
sx = M * (do / 2) / I
tx = T * (do / 2) / J
C, R, s1, s2, s3 = mohr(sx, 0, tx)
Q = (2 / 3) * ((do / 2) ** 3 - (di / 2) ** 3)
tV = F * Q / (I * (do - di))
check("HW P3 M (N m)", KEY, r"(2.5\ \text{m}) = 1125\ \text{N m}$", 1125, M / 1e3, 0)
check("HW P3 T (N m)", KEY, r"(1.2\ \text{m}) = 540\ \text{N m}$", 540, T / 1e3, 0)
check("HW P3 area (mm^2)", KEY, r"$A = \pi(60^2 - 52^2)/4 = 703.7\ \text{mm}^2$", 703.7, A, 1)
check("HW P3 I (mm^4)", KEY, r"$I = \pi(60^4 - 52^4)/64 = 277\,264\ \text{mm}^4$", 277264, I, 0)
check("HW P3 J (mm^4)", KEY, r"$J = 2I = 554\,529\ \text{mm}^4$", 554529, J, 0)
check("HW P3 sigma_x (MPa)", KEY, r"{277\,264} = 121.7\ \text{MPa}$", 121.7, sx, 1)
check("HW P3 tau_xy (MPa)", KEY, r"{554\,529} = 29.2\ \text{MPa}$", 29.2, tx, 1)
check("HW P3 C (MPa)", KEY, r"$C = 60.9$ MPa and $R = \sqrt{60.9^2 + 29.2^2} = 67.5$ MPa", 60.9, C, 1)
check("HW P3 R (MPa)", KEY, r"$C = 60.9$ MPa and $R = \sqrt{60.9^2 + 29.2^2} = 67.5$ MPa", 67.5, R, 1)
check("HW P3 C + R (MPa)", KEY, "$C + R = 128.4$ MPa and $C - R = -6.6$ MPa", 128.4, s1, 1)
check("HW P3 C - R (MPa)", KEY, "$C + R = 128.4$ MPa and $C - R = -6.6$ MPa", -6.6, s3, 1)
check("HW P3 leeward sigma_1 (MPa)", KEY, r"$\sigma_x = -121.7$ MPa, so $\sigma_1 = 6.6$ MPa,", 6.6, -s3, 1)
check("HW P3 Q (mm^3)", KEY, r"= 6283\ \text{mm}^3$", 6283, Q, 0)
check("HW P3 tau_V (MPa)", KEY, r"= 1.27\ \text{MPa}$;", 1.27, tV, 2)
check("HW P3 shear at the sides (MPa)", KEY, "$29.2 + 1.3 = 30.5$ MPa", 30.5, tx + tV, 1)
check("HW P3 answer tau_max (MPa)", KEY, r"and $\tau_{\max} = 67.5$ MPa; on the leeward face the signs reverse, with", 67.5, (s1 - s3) / 2, 1)
check("HW P3 answer windward sigma_1 (MPa)", KEY, r"windward face $\sigma_1 = 128.4$ MPa, $\sigma_2 = 0$, $\sigma_3 = -6.6$ MPa", 128.4, s1, 1)
check("HW P3 answer leeward sigma_1 (MPa)", KEY, r"$\sigma_1 = 6.6$ MPa, $\sigma_3 = -128.4$ MPa and the same $\tau_{\max}$", 6.6, -s3, 1)
check("HW P3 answer leeward sigma_3 (MPa)", KEY, r"$\sigma_1 = 6.6$ MPa, $\sigma_3 = -128.4$ MPa and the same $\tau_{\max}$", -128.4, -s1, 1)
check("HW P3 step 8 tie (MPa)", KEY, r"on $\tau_{\max} = 67.5$ MPa. Windward: $\sigma_1 = 128.4$ MPa,", 67.5, (s1 - s3) / 2, 1)
second("HW P3 leeward tau_max equals windward", (mohr(-sx, 0, tx)[2] - mohr(-sx, 0, tx)[4]) / 2, (s1 - s3) / 2, 1e-9)
rm, tw = (do + di) / 4, (do - di) / 2
Ith = pi * rm ** 3 * tw
check("HW P3 thin-wall I (mm^4)", KEY, r"= 275\,857\ \text{mm}^4$ gives", 275857, Ith, 0)
check("HW P3 thin-wall sigma_x (MPa)", KEY, r"$\sigma_x = 122.3$ MPa, within 1 percent", 122.3, M * (do / 2) / Ith, 1)
check("HW P3 thin-wall tau mid-wall (MPa)", KEY, r"$T/(2\pi r_m^2 t) = 27.4$ MPa at", 27.4, T / (2 * pi * rm ** 2 * tw), 1)
check("HW P3 thin-wall tau outside (MPa)", KEY, "gives 29.4 MPa at the outside", 29.4, T / (2 * pi * rm ** 2 * tw) * (do / 2) / rm, 1)
check("HW P3 Table 3-1 2V/A (MPa)", KEY, "$2V/A = 1.28$ MPa matches", 1.28, 2 * F / A, 2)
check("HW P3 no-torque tau_max (MPa)", KEY, "$121.7/2 = 60.9$ MPa", 60.9, sx / 2, 1)
check("HW P3 torque adds (percent)", KEY, "the offset of the sign adds 11 percent", 11, (R / (sx / 2) - 1) * 100, 0)
second("HW P3 eigenvalues", eig(sx, 0, tx)[0], s1, 1e-9)
second("HW P3 thin-wall within 1 percent", abs(M * (do / 2) / Ith / sx - 1) < 0.01, True)

# ============================================ Homework 3, problem 4
S = np.array([[120.0, 50.0, 30.0], [50.0, -40.0, 30.0], [30.0, 30.0, 40.0]])
I1 = float(np.trace(S))
I2 = float(S[0, 0] * S[1, 1] + S[1, 1] * S[2, 2] + S[2, 2] * S[0, 0]
           - S[0, 1] ** 2 - S[1, 2] ** 2 - S[0, 2] ** 2)
I3 = float(np.linalg.det(S))
ev = sorted(np.linalg.eigvalsh(S), reverse=True)
roots = sorted(np.roots([1.0, -I1, I2, -I3]).real, reverse=True)
tmax4 = (ev[0] - ev[2]) / 2
Cxy, Rxy = (S[0, 0] + S[1, 1]) / 2, math.hypot((S[0, 0] - S[1, 1]) / 2, S[0, 1])
check("HW P4 tensor sigma_x (MPa)", HW, r"$\sigma_x = 120$, $\sigma_y = -40$, $\sigma_z = 40$, $\tau_{xy} = 50$,", 120, S[0, 0], 0)
check("HW P4 tensor tau_zx (MPa)", HW, r"$\tau_{yz} = 30$ and $\tau_{zx} = 30$ MPa.", 30, S[0, 2], 0)
check("HW P4 I1 (MPa)", KEY, r"= 120 - 40 + 40 = 120$ MPa.", 120, I1, 0)
check("HW P4 I2 (MPa^2)", KEY, r"$= -4800 - 1600 + 4800 - 2500 - 900 - 900 = -5900\ \text{MPa}^2$.", -5900, I2, 0)
check("HW P4 I3 (MPa^3)", KEY, r"30(1500 + 1200) = -274\,000\ \text{MPa}^3$.", -274000, I3, 0)
check("HW P4 I3 by cofactors (MPa^3)", KEY, r"$I_3 = \det\boldsymbol{\sigma} = 120(-1600 - 900) - 50(2000 - 900)", -274000,
      120 * (-1600 - 900) - 50 * (2000 - 900) + 30 * (1500 + 1200), 0)
check("HW P4 cubic I2 coefficient", KEY, r"$\lambda^3 - 120\lambda^2 - 5900\lambda + 274\,000 = 0$", -5900, I2, 0)
check("HW P4 cubic constant", KEY, r"$\lambda^3 - 120\lambda^2 - 5900\lambda + 274\,000 = 0$", 274000, -I3, 0)
check("HW P4 sigma_1 (MPa)", KEY, r"its roots, ranked, are $\sigma_1 = 147.4$ MPa, $\sigma_2 = 31.5$ MPa and", 147.4, ev[0], 1)
check("HW P4 sigma_2 (MPa)", KEY, r"its roots, ranked, are $\sigma_1 = 147.4$ MPa, $\sigma_2 = 31.5$ MPa and", 31.5, ev[1], 1)
check("HW P4 sigma_3 (MPa)", KEY, r"   $\sigma_3 = -58.9$ MPa.", -58.9, ev[2], 1)
check("HW P4 tau_max (MPa)", KEY, r"$\tau_{\max} = (\sigma_1 - \sigma_3)/2 = (147.4 + 58.9)/2 = 103.2\ \text{MPa}$", 103.2, tmax4, 1)
check("HW P4 answer sigma_1 (MPa)", KEY, r"**Answer:** no. The principal stresses are $\sigma_1 = 147.4$ MPa,", 147.4, ev[0], 1)
check("HW P4 answer sigma_2 (MPa)", KEY, r"$\sigma_2 = 31.5$ MPa and $\sigma_3 = -58.9$ MPa, so", 31.5, ev[1], 1)
check("HW P4 answer sigma_3 (MPa)", KEY, r"$\sigma_2 = 31.5$ MPa and $\sigma_3 = -58.9$ MPa, so", -58.9, ev[2], 1)
check("HW P4 answer tau_max (MPa)", KEY, r"$\tau_{\max} = 103.2$ MPa, 3 percent over the rule's 100 MPa.", 103.2, tmax4, 1)
check("HW P4 answer over the rule (percent)", KEY, r"$\tau_{\max} = 103.2$ MPa, 3 percent over the rule's 100 MPa.", 3, (tmax4 / 100 - 1) * 100, 0)
check("HW P4 answer shortcut (MPa)", KEY, r"$x$-$y$ plane alone gives 94.3 MPa and passes the point wrongly", 94.3, Rxy, 1)
check("HW P4 shortcut C (MPa)", KEY, r"the $x$-$y$ circle alone has $C = 40$ MPa and", 40, Cxy, 0)
check("HW P4 shortcut R (MPa)", KEY, r"$R = \sqrt{80^2 + 50^2} = 94.3$ MPa, so it gives 134.3 and $-54.3$ MPa and", 94.3, Rxy, 1)
check("HW P4 shortcut C + R (MPa)", KEY, r"$R = \sqrt{80^2 + 50^2} = 94.3$ MPa, so it gives 134.3 and $-54.3$ MPa and", 134.3, Cxy + Rxy, 1)
check("HW P4 shortcut C - R (MPa)", KEY, r"$R = \sqrt{80^2 + 50^2} = 94.3$ MPa, so it gives 134.3 and $-54.3$ MPa and", -54.3, Cxy - Rxy, 1)
check("HW P4 shortcut largest shear (MPa)", KEY, "a largest shear of 94.3 MPa, under the limit", 94.3,
      (max(Cxy + Rxy, S[2, 2]) - min(Cxy - Rxy, S[2, 2])) / 2, 1)
check("HW P4 sanity sum (MPa)", KEY, r"The roots add to $147.4 + 31.5 - 58.9 = 120.0$ MPa, which is", 120.0, 147.4 + 31.5 - 58.9, 1)
check("HW P4 sanity sum equals I1 (MPa)", KEY, r"The roots add to $147.4 + 31.5 - 58.9 = 120.0$ MPa, which is", 120.0, sum(ev), 1)
check("HW P4 sanity product (MPa^3)", KEY, r"$I_3 = -274\,000\ \text{MPa}^3$. The shortcut's 94.3 MPa", -274000, float(np.prod(ev)), 0)
check("HW P4 checklist I2", KEY, r"| $I_1 = 120$ MPa, $I_2 = -5900$ MPa² and $I_3 = -274\,000$ MPa³", -5900, I2, 0)
second("HW P4 roots of the cubic equal the eigenvalues", max(abs(x - y) for x, y in zip(roots, ev)), 0.0, 1e-6)
second("HW P4 I2 from the eigenvalues", ev[0] * ev[1] + ev[1] * ev[2] + ev[2] * ev[0], I2, 1e-6)
second("HW P4 shortcut is a lower bound", float(Rxy <= tmax4), 1.0)
# a brute-force search over plane normals for the largest shear
u = np.random.default_rng(372).normal(size=(400000, 3))
u /= np.linalg.norm(u, axis=1)[:, None]
trac = u @ S
sn = np.einsum("ij,ij->i", trac, u)
tsearch = float(np.sqrt(np.maximum(np.einsum("ij,ij->i", trac, trac) - sn ** 2, 0)).max())
second("HW P4 tau_max by searching plane normals (MPa)", tsearch, tmax4, 0.05)

# ============================================ points and minutes
hw = (WEEK / HW).read_text()
pts = [int(x) for x in re.findall(r"\((\d+) points, about \d+ minutes\)", hw)]
mins = [int(x) for x in re.findall(r"\(\d+ points, about (\d+) minutes\)", hw)]
check("HW total points", HW, "Four problems, 100 points, about one hour.", 100, sum(pts), 0)
check("HW total minutes", HW, "Four problems, 100 points, about one hour.", 60, sum(mins), 0)
key = (WEEK / KEY).read_text()
blocks = re.split(r"\n## Problem ", key)[1:]
for b in blocks:
    num_, total = re.match(r"(\d) \((\d+) points\)", b).groups()
    table = [int(x) for x in re.findall(r"\| (\d+) \|\n", b + "\n")]
    second(f"HW key P{num_} checklist sums to {total}", sum(table), int(total))

# ============================================ presentations (L8, L9, L10)
# The decks state the same examples as the pages; every number on a slide is
# recomputed here from the givens, independently of the page checks above.
D8 = "slides/l8-combined-loading-critical-point-pre-class.html"
D9 = "slides/l9-combined-loading-worked-pre-class.html"
D10 = "slides/l10-stub-shaft-3d-stress-pre-class.html"

# L8 deck: go-kart axle, d = 25 mm, F = 1.0 kN at a = 150 mm, T = 100 N m
d, F, a, T = 25.0, 1000.0, 150.0, 100e3
M = F * a
A = pi * d ** 2 / 4
sx = 32 * M / (pi * d ** 3)
tx = 16 * T / (pi * d ** 3)
C, R, s1, s2, s3 = mohr(sx, 0, tx)
tV = 4 * F / (3 * A)
check("D8 M (N m)", D8, r"\(M = Fa = 1000(0.150) = 150\ \text{N}\cdot\text{m}\)", 150, M / 1e3, 0)
check("D8 sigma_x (MPa)", D8, r"\dfrac{32(150)}{\pi(0.025)^3} = 97.8\ \text{MPa}", 97.8, sx, 1)
check("D8 tau_xy (MPa)", D8, r"\dfrac{16(100)}{\pi(0.025)^3} = 32.6\ \text{MPa}", 32.6, tx, 1)
check("D8 20 mm axle factor", D8, r"\((25/20)^3 = 1.95\) times", 1.95, (25 / 20) ** 3, 2)
check("D8 area (mm^2)", D8, r"\dfrac{4(1000)}{3(490.9)} = 2.7\ \text{MPa}", 490.9, A, 1)
check("D8 tau_V (MPa)", D8, r"\dfrac{4(1000)}{3(490.9)} = 2.7\ \text{MPa}", 2.7, tV, 1)
check("D8 shear at B (MPa)", D8, r"\(\tau_{xy} = 32.6 + 2.7 = 35.3\ \text{MPa},\quad \sigma_x = 0\)", 35.3, tx + tV, 1)
check("D8 C (MPa)", D8, r"\dfrac{97.8 + 0}{2} = 48.9\ \text{MPa}", 48.9, C, 1)
check("D8 R (MPa)", D8, r"\sqrt{48.9^2 + 32.6^2} = 58.8\ \text{MPa}", 58.8, R, 1)
check("D8 sigma_A (MPa)", D8, r"48.9 \pm 58.8 = 107.7,\ -9.9\ \text{MPa}", 107.7, C + R, 1)
check("D8 sigma_B (MPa)", D8, r"48.9 \pm 58.8 = 107.7,\ -9.9\ \text{MPa}", -9.9, C - R, 1)
check("D8 2 phi_p (deg)", D8, r"\(2\phi_p = 33.7^\circ,\quad \phi_p = 16.8^\circ\)", 33.7, 2 * phi_p(sx, 0, tx), 1)
check("D8 phi_p (deg)", D8, r"\(2\phi_p = 33.7^\circ,\quad \phi_p = 16.8^\circ\)", 16.8, phi_p(sx, 0, tx), 1)
check("D8 tau_max (MPa)", D8, r"\dfrac{107.7 + 9.9}{2} = 58.8\ \text{MPa}", 58.8, (s1 - s3) / 2, 1)
check("D8 opener sigma_1 (MPa)", D8, "its largest normal stress, 107.7 MPa, and its largest shear, 58.8 MPa", 107.7, s1, 1)
check("D8 opener tau_max (MPa)", D8, "its largest normal stress, 107.7 MPa, and its largest shear, 58.8 MPa", 58.8, R, 1)
second("D8 eigenvalue = C + R", eig(sx, 0, tx)[0], C + R, 1e-9)
second("D8 Eq. (3-8) at phi_p = sigma_A", eq38(sx, 0, tx, phi_p(sx, 0, tx)), C + R, 1e-9)
# air tank at G1: hoop pr/t and axial pr/(2t), no shear
p_, r_, t_ = 1.2, 150.0, 1.8
g = sorted([p_ * r_ / t_, p_ * r_ / (2 * t_), 0.0], reverse=True)
check("D8 tank hoop (MPa)", D8, "stretches the wall 100 MPa around the tank and 50 MPa along it", 100, p_ * r_ / t_, 0)
check("D8 tank axial (MPa)", D8, "stretches the wall 100 MPa around the tank and 50 MPa along it", 50, p_ * r_ / (2 * t_), 0)
check("D8 tank tau_max (MPa)", D8, r"\dfrac{100 - 0}{2} = 50\ \text{MPa}", 50, (g[0] - g[2]) / 2, 0)
check("D8 tank in-plane R (MPa)", D8, "on 100 and 50, has radius 25 MPa", 25, (g[0] - g[1]) / 2, 0)
w8 = sorted([-40.0, -100.0, 0.0], reverse=True)
check("D8 widget Q2 tau_max (MPa)", D8, r"so \(\tau_{\max} = (0 + 100)/2\)", 50, (w8[0] - w8[2]) / 2, 0)

# L9 deck: mixer shaft, d = 10 mm, F_t = 300 N, r_p = 20 mm, overhang 30 mm
d, Ft, rp, s = 10.0, 300.0, 20.0, 30.0
M, T, A = Ft * s, Ft * rp, pi * d ** 2 / 4
sx, tx = 32 * M / (pi * d ** 3), 16 * T / (pi * d ** 3)
C, R, s1, s2, s3 = mohr(sx, 0, tx)
tV = 4 * Ft / (3 * A)
check("D9 opener sigma_1 (MPa)", D9, "About 100 MPa: 100.9 MPa, with the gear 30 mm past bearing 2", 100.9, s1, 1)
check("D9 M (N m)", D9, r"\(M = F_t(0.030) = 300(0.030) = 9.0\ \text{N}\cdot\text{m}\)", 9.0, M / 1e3, 1)
check("D9 T (N m)", D9, r"\(T = F_t r_p = 300(0.020) = 6.0\ \text{N}\cdot\text{m}\)", 6.0, T / 1e3, 1)
check("D9 area (mm^2)", D9, r"\dfrac{4(300)}{3(78.5)} = 5.1\ \text{MPa}", 78.5, A, 1)
check("D9 tau_V (MPa)", D9, r"\dfrac{4(300)}{3(78.5)} = 5.1\ \text{MPa}", 5.1, tV, 1)
check("D9 shear at B (MPa)", D9, r"\(30.6 + 5.1 = 35.7\) MPa", 35.7, tx + tV, 1)
check("D9 sigma_x (MPa)", D9, r"\dfrac{32(9.0)}{\pi(0.010)^3} = 91.7\ \text{MPa}", 91.7, sx, 1)
check("D9 tau_xy (MPa)", D9, r"\dfrac{16(6.0)}{\pi(0.010)^3} = 30.6\ \text{MPa}", 30.6, tx, 1)
check("D9 C (MPa)", D9, r"\dfrac{91.7 + 0}{2} = 45.8\ \text{MPa}", 45.8, C, 1)
check("D9 R (MPa)", D9, r"\sqrt{45.8^2 + 30.6^2} = 55.1\ \text{MPa}", 55.1, R, 1)
check("D9 sigma_A (MPa)", D9, r"C \pm R = 100.9,\ -9.3\ \text{MPa}", 100.9, C + R, 1)
check("D9 sigma_B (MPa)", D9, r"C \pm R = 100.9,\ -9.3\ \text{MPa}", -9.3, C - R, 1)
check("D9 tau_max (MPa)", D9, r"\dfrac{100.9 + 9.3}{2} = 55.1\ \text{MPa}", 55.1, (s1 - s3) / 2, 1)
Fr = Ft * math.tan(math.radians(20))
Fres = math.hypot(Ft, Fr)
Mr = Fres * s
sxr = 32 * Mr / (pi * d ** 3)
Cr, Rr, s1r, _, s3r = mohr(sxr, 0, tx)
check("D9 F_r (N)", D9, r"300 \tan 20^\circ = 109.2\ \text{N}", 109.2, Fr, 1)
check("D9 resultant (N)", D9, r"\sqrt{300^2 + 109.2^2} = 319.3\ \text{N}", 319.3, Fres, 1)
check("D9 M with F_r (N m)", D9, r"M = 319.3(0.030) = 9.58\ \text{N}\cdot\text{m}", 9.58, Mr / 1e3, 2)
check("D9 moment increase (%)", D9, "raises the bending moment 6.4 percent", 6.4, 100 * (Mr / M - 1), 1)
check("D9 sigma_x with F_r (MPa)", D9, r"\(\sigma_x = 97.6,\ C = 48.8,\ R = 57.6", 97.6, sxr, 1)
check("D9 C with F_r (MPa)", D9, r"\(\sigma_x = 97.6,\ C = 48.8,\ R = 57.6", 48.8, Cr, 1)
check("D9 R with F_r (MPa)", D9, r"\(\sigma_x = 97.6,\ C = 48.8,\ R = 57.6", 57.6, Rr, 1)
check("D9 sigma_1 with F_r (MPa)", D9, r"\Rightarrow\ \sigma_1 = 106.3\ \text{MPa}", 106.3, s1r, 1)
check("D9 sigma_1 low without F_r (%)", D9, "5 and 4 percent low: 100.9 against 106.3 MPa", 5, 100 * (1 - s1 / s1r), 0)
check("D9 tau_max low without F_r (%)", D9, "5 and 4 percent low: 100.9 against 106.3 MPa", 4, 100 * (1 - R / Rr), 0)
_, _, s1h, _, _ = mohr(32 * Ft * 15 / (pi * d ** 3), 0, tx)
d12 = 12.0
_, _, s112, _, _ = mohr(32 * M / (pi * d12 ** 3), 0, 16 * T / (pi * d12 ** 3))
check("D9 widget 12 mm shaft sigma_1 (MPa)", D9, "58.4 MPa against 61.1 for the halved overhang", 58.4, s112, 1)
check("D9 widget halved overhang sigma_1 (MPa)", D9, "58.4 MPa against 61.1 for the halved overhang", 61.1, s1h, 1)
check("D9 widget 1/d^3 cut (%)", D9, "cuts both by 42 percent", 42, 100 * (1 - (10 / 12) ** 3), 0)
# pump shaft: d = 20 mm, 3.8 kW at 1450 rev/min, 500 N at 60 mm, 2.5 kN tension
d, H, n, Fr_, s_, Fa = 20.0, 3800.0, 1450.0, 500.0, 60.0, 2500.0
w_ = 2 * pi * n / 60
T = H / w_ * 1e3                       # N mm
M = Fr_ * s_
A = pi * d ** 2 / 4
ax_, sb, tx = Fa / A, 32 * M / (pi * d ** 3), 16 * T / (pi * d ** 3)
Ct, Rt, t1, _, t3 = mohr(ax_ + sb, 0, tx)
Cb, Rb, b1, _, b3 = mohr(ax_ - sb, 0, tx)
tna = tx + 4 * Fr_ / (3 * A)
check("D9 omega (rad/s)", D9, r"\(\omega = 2\pi(1450)/60 = 151.8\ \text{rad/s}\)", 151.8, w_, 1)
check("D9 pump T (N m)", D9, r"\(T = H/\omega = 3800/151.8 = 25.0\ \text{N}\cdot\text{m}\)", 25.0, T / 1e3, 1)
check("D9 pump M (N m)", D9, r"\(M = 500(0.060) = 30.0\ \text{N}\cdot\text{m}\)", 30.0, M / 1e3, 1)
check("D9 pump area (mm^2)", D9, r"\(F_a/A = 2500/314.2 = 7.96\)", 314.2, A, 1)
check("D9 pump F_a/A (MPa)", D9, r"\(F_a/A = 2500/314.2 = 7.96\)", 7.96, ax_, 2)
check("D9 pump bending (MPa)", D9, r"\(32M/(\pi d^3) = 38.2\)", 38.2, sb, 1)
check("D9 pump tau_xy (MPa)", D9, r"\(\tau_{xy} = 16T/(\pi d^3) = 15.9\) MPa", 15.9, tx, 1)
check("D9 pump top sigma_x (MPa)", D9, r"\(7.96 + 38.2 = 46.2\) MPa", 46.2, ax_ + sb, 1)
check("D9 pump bottom sigma_x (MPa)", D9, r"\(7.96 - 38.2 = -30.2\) MPa", -30.2, ax_ - sb, 1)
check("D9 pump top C (MPa)", D9, r"\(C = 23.1,\ R = 28.0 \Rightarrow 51.1,\ 0,\ -5.0\)", 23.1, Ct, 1)
check("D9 pump top R (MPa)", D9, r"\(C = 23.1,\ R = 28.0 \Rightarrow 51.1,\ 0,\ -5.0\)", 28.0, Rt, 1)
check("D9 pump top sigma_1 (MPa)", D9, r"\(C = 23.1,\ R = 28.0 \Rightarrow 51.1,\ 0,\ -5.0\)", 51.1, t1, 1)
check("D9 pump top sigma_3 (MPa)", D9, r"\(C = 23.1,\ R = 28.0 \Rightarrow 51.1,\ 0,\ -5.0\)", -5.0, t3, 1)
check("D9 pump bottom C (MPa)", D9, r"\(C = -15.1,\ R = 22.0 \Rightarrow 6.8,\ 0,\ -37.1\)", -15.1, Cb, 1)
check("D9 pump bottom R (MPa)", D9, r"\(C = -15.1,\ R = 22.0 \Rightarrow 6.8,\ 0,\ -37.1\)", 22.0, Rb, 1)
check("D9 pump bottom sigma_1 (MPa)", D9, r"\(C = -15.1,\ R = 22.0 \Rightarrow 6.8,\ 0,\ -37.1\)", 6.8, b1, 1)
check("D9 pump bottom sigma_3 (MPa)", D9, r"\(C = -15.1,\ R = 22.0 \Rightarrow 6.8,\ 0,\ -37.1\)", -37.1, b3, 1)
check("D9 pump neutral axis tau_max (MPa)", D9, r"\(\tau_{\max}\) is only 18.5 MPa", 18.5, math.hypot(ax_ / 2, tna), 1)
_, _, n1, _, _ = mohr(sb, 0, tx)
check("D9 slip sigma_1 without F_a/A (MPa)", D9, "from 51.1 to 44.0 MPa, 14 percent low", 44.0, n1, 1)
check("D9 slip percent low (%)", D9, "from 51.1 to 44.0 MPa, 14 percent low", 14, 100 * (1 - n1 / t1), 0)
check("D9 slip third circle (MPa)", D9, "60 MPa, not 45, for 120 and 30 MPa", 60, (120 - 0) / 2, 0)
check("D9 slip in-plane radius (MPa)", D9, "60 MPa, not 45, for 120 and 30 MPa", 45, (120 - 30) / 2, 0)
second("D9 pump top eigenvalue = C + R", eig(ax_ + sb, 0, tx)[0], t1, 1e-9)

# L10 deck: robot wrist, d = 30 mm, F = 4.0 kN at l = 120 mm, F_a = 8.0 kN, T = 150 N m
d, F, l, Fa, T = 30.0, 4000.0, 120.0, 8000.0, 150e3
A = pi * d ** 2 / 4
ax_, sb, tx = Fa / A, 32 * F * l / (pi * d ** 3), 16 * T / (pi * d ** 3)
C, R, s1, s2, s3 = mohr(ax_ + sb, 0, tx)
tV = 4 * F / (3 * A)
CB, RB, B1, _, B3 = mohr(ax_, 0, tx + tV)
check("D10 opener bending (MPa)", D10, "The side force, through bending: 181.1 MPa", 181.1, sb, 1)
check("D10 opener axial (MPa)", D10, "against 11.3 MPa from the pull and 28.3 MPa of shear", 11.3, ax_, 1)
check("D10 opener torsion (MPa)", D10, "against 11.3 MPa from the pull and 28.3 MPa of shear", 28.3, tx, 1)
check("D10 opener tau_max (MPa)", D10, "Combined there, the largest shear is 100.3 MPa", 100.3, (s1 - s3) / 2, 1)
check("D10 M (N m)", D10, r"\(M = -Fl = -4000(0.120) = -480\ \text{N}\cdot\text{m}\)", -480, -F * l / 1e3, 0)
check("D10 top sigma_x (MPa)", D10, "adds to the bending tension: 192.4 MPa", 192.4, ax_ + sb, 1)
check("D10 bottom sigma_x (MPa)", D10, "from the bending compression: 169.8 MPa", 169.8, sb - ax_, 1)
check("D10 area (mm^2)", D10, r"\(A = \pi d^2/4 = 706.9\ \text{mm}^2\)", 706.9, A, 1)
check("D10 sigma_x at A (MPa)", D10, r"= 11.3 + 181.1 = 192.4\ \text{MPa}", 192.4, ax_ + sb, 1)
check("D10 tau_xy (MPa)", D10, r"\dfrac{16(150)}{\pi(0.030)^3} = 28.3\ \text{MPa}", 28.3, tx, 1)
check("D10 C (MPa)", D10, r"= 96.2 \pm \sqrt{96.2^2 + 28.3^2} = 96.2 \pm 100.3", 96.2, C, 1)
check("D10 R (MPa)", D10, r"= 96.2 \pm \sqrt{96.2^2 + 28.3^2} = 96.2 \pm 100.3", 100.3, R, 1)
check("D10 sigma_A (MPa)", D10, r"\(= 196.5,\ -4.1\ \text{MPa}\)", 196.5, C + R, 1)
check("D10 sigma_B (MPa)", D10, r"\(= 196.5,\ -4.1\ \text{MPa}\)", -4.1, C - R, 1)
check("D10 tau_max at A (MPa)", D10, r"\dfrac{196.5 + 4.1}{2} = 100.3\ \text{MPa}", 100.3, (s1 - s3) / 2, 1)
check("D10 trap tau_max (MPa)", D10, r"\(\tau_{\max} = (80 - 0)/2 = 40\) MPa", 40, 40, 0)
check("D10 trap in-plane (MPa)", D10, "40 MPa, not 25. Ranked", 25, (80 - 30) / 2, 0)
check("D10 sigma_x at B (MPa)", D10, r"\dfrac{8000}{706.9} = 11.3\ \text{MPa}", 11.3, ax_, 1)
check("D10 tau_V (MPa)", D10, r"= 28.3 + 7.5 = 35.8\ \text{MPa}", 7.5, tV, 1)
check("D10 shear at B (MPa)", D10, r"= 28.3 + 7.5 = 35.8\ \text{MPa}", 35.8, tx + tV, 1)
check("D10 B C (MPa)", D10, r"\(C = 5.7,\quad R = \sqrt{5.7^2 + 35.8^2} = 36.3\ \text{MPa}\)", 5.7, CB, 1)
check("D10 B R (MPa)", D10, r"\(C = 5.7,\quad R = \sqrt{5.7^2 + 35.8^2} = 36.3\ \text{MPa}\)", 36.3, RB, 1)
check("D10 B sigma_1 (MPa)", D10, r"\(\sigma_1 = 41.9,\quad \sigma_2 = 0,\quad \sigma_3 = -30.6\ \text{MPa}\)", 41.9, B1, 1)
check("D10 B sigma_3 (MPa)", D10, r"\(\sigma_1 = 41.9,\quad \sigma_2 = 0,\quad \sigma_3 = -30.6\ \text{MPa}\)", -30.6, B3, 1)
check("D10 A over B", D10, r"\(100.3/36.3 = 2.8\)", 2.8, R / RB, 1)
ls_ = np.arange(1.0, 150.0, 0.001)
RA_l = np.hypot((ax_ + 32 * F * ls_ / (pi * d ** 3)) / 2, tx)
l_tie = ls_[np.argmax(RA_l >= RB)]
check("D10 widget crossover (mm)", D10, r"At about \(l = 23\ \text{mm}\)", 23, l_tie, 0)
second("D10 eigenvalues of the stress matrix at A", eig(ax_ + sb, 0, tx)[0], C + R, 1e-9)
second("D10 invariant I2 at A = sigma_A sigma_B", -(tx ** 2), (C + R) * (C - R), 1e-6)
# countershaft: d = 25 mm, F = 6.0 kN, r_p = 35 mm, s = 15 mm
d, F, rp, s = 25.0, 6000.0, 35.0, 15.0
T, M, A = F * rp, F * s, pi * d ** 2 / 4
sx, tx = 32 * M / (pi * d ** 3), 16 * T / (pi * d ** 3)
C, R, s1, s2, s3 = mohr(sx, 0, tx)
tV = 4 * F / (3 * A)
check("D10 Ex2 T (N m)", D10, r"\(T = 6000(0.035) = 210\ \text{N}\cdot\text{m}\)", 210, T / 1e3, 0)
check("D10 Ex2 M (N m)", D10, r"\(M = 6000(0.015) = 90\ \text{N}\cdot\text{m}\)", 90, M / 1e3, 0)
check("D10 Ex2 sigma_x (MPa)", D10, r"\(\sigma_x = 58.7\), \(\tau_{xy} = 68.4\), \(C = 29.3\), \(R = 74.5\)", 58.7, sx, 1)
check("D10 Ex2 tau_xy (MPa)", D10, r"\(\sigma_x = 58.7\), \(\tau_{xy} = 68.4\), \(C = 29.3\), \(R = 74.5\)", 68.4, tx, 1)
check("D10 Ex2 C (MPa)", D10, r"\(\sigma_x = 58.7\), \(\tau_{xy} = 68.4\), \(C = 29.3\), \(R = 74.5\)", 29.3, C, 1)
check("D10 Ex2 R (MPa)", D10, r"\(\sigma_x = 58.7\), \(\tau_{xy} = 68.4\), \(C = 29.3\), \(R = 74.5\)", 74.5, R, 1)
check("D10 Ex2 sigma_1 (MPa)", D10, r"so \(\sigma_1 = 103.8\), \(\sigma_3 = -45.1\)", 103.8, s1, 1)
check("D10 Ex2 sigma_3 (MPa)", D10, r"so \(\sigma_1 = 103.8\), \(\sigma_3 = -45.1\)", -45.1, s3, 1)
check("D10 Ex2 tau_V (MPa)", D10, r"\(\tau_V = 4(6000)/(3 \times 490.9) = 16.3\) MPa", 16.3, tV, 1)
check("D10 Ex2 shear at B (MPa)", D10, r"\(\tau_{xy} = 68.4 + 16.3 = 84.7\) MPa", 84.7, tx + tV, 1)
check("D10 Ex2 d/(6s)", D10, r"\(25/90 = 0.28\) here, \(25/900 = 0.03\)", 0.28, d / (6 * s), 2)
check("D10 go-kart d/(6s)", D10, r"\(25/90 = 0.28\) here, \(25/900 = 0.03\)", 0.03, 25 / (6 * 150), 2)
s_tie = math.sqrt((tx + tV) ** 2 - tx ** 2) * pi * d ** 3 / (16 * F)
check("D10 Ex2 tie overhang (mm)", D10, "gives an overhang of 25.5 mm", 25.5, s_tie, 1)
second("D10 Ex2 tau_V/sigma_x = d/(6s)", tV / sx, d / (6 * s), 1e-12)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<40} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<40} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
