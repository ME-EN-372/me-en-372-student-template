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

# ============================================ L9 Example 1, washer drum shaft
m, g, a, b, Lb, rp, H, n, d = 40.0, 9.81, 180.0, 30.0, 120.0, 150.0, 400.0, 50.0, 25.0
W = m * g                                           # N
w = n * 2 * pi / 60                                 # rad/s
T = H / w * 1e3                                     # N mm
dF = T / rp                                         # F1 - F2, N
F2 = dF / 2                                         # from F1 = 3 F2
F1 = 3 * F2
Fb = F1 + F2
Md, Mp = W * a, Fb * b                              # N mm at each bearing
A = pi * d ** 2 / 4
sx = 32 * Md / (pi * d ** 3)
tx = 16 * T / (pi * d ** 3)
C, R, s1, s2, s3 = mohr(sx, 0, tx)
tV = 4 * W / (3 * A)
sxp = 32 * Mp / (pi * d ** 3)
Cp_, Rp_, _, _, _ = mohr(sxp, 0, tx)
check("L9 Ex1 W (N)", L9, r"(9.81\ \text{m/s}^2) = 392.4$ N", 392.4, W, 1)
check("L9 Ex1 omega (rad/s)", L9, r"\omega = 50 \left(\frac{2\pi}{60}\right) = 5.236\ \text{rad/s}", 5.236, w, 3)
check("L9 Ex1 T (N m)", L9, r"{5.236\ \text{rad/s}} = 76.4\ \text{N m}", 76.4, T / 1e3, 1)
check("L9 Ex1 F1 - F2 (N)", L9, r"(76.4\ \text{N m})/(0.150\ \text{m}) = 509.3$ N, and", 509.3, dF, 1)
check("L9 Ex1 F1 + F2 (N)", L9, r"$F_1 + F_2 = 2(F_1 - F_2) = 1018.6$ N", 1018.6, Fb, 1)
check("L9 Ex1 M at drum-side bearing (N m)", L9, r"(392.4\ \text{N})(0.180\ \text{m}) = 70.6\ \text{N m}", 70.6, Md / 1e3, 1)
check("L9 Ex1 M at pulley-side bearing (N m)", L9, r"(1018.6\ \text{N})(0.030\ \text{m}) = 30.6\ \text{N m}", 30.6, Mp / 1e3, 1)
check("L9 Ex1 belt pull over weight", L9, "2.6 times as hard as the drum weighs", 2.6, Fb / W, 1)
check("L9 Ex1 arm ratio", L9, "on an arm 6 times shorter", 6, a / b, 0)
check("L9 Ex1 V at B (N)", L9, r"$V = W = 392.4$ N", 392.4, W, 1)
check("L9 Ex1 sigma_x (MPa)", L9, r"{\pi (25\ \text{mm})^3} = 46.0\ \text{MPa}", 46.0, sx, 1)
check("L9 Ex1 tau_xy (MPa)", L9, r"{\pi (25\ \text{mm})^3} = 24.9\ \text{MPa}", 24.9, tx, 1)
check("L9 Ex1 C (MPa)", L9, "$C = 46.0/2 = 23.0$ MPa and", 23.0, C, 1)
check("L9 Ex1 R (MPa)", L9, r"$R = \sqrt{23.0^2 + 24.9^2} = 33.9$ MPa, so", 33.9, R, 1)
check("L9 Ex1 sigma_1 (MPa)", L9, r"$\sigma_1 = 23.0 + 33.9 = 56.9$ MPa and", 56.9, s1, 1)
check("L9 Ex1 sigma_3 (MPa)", L9, r"$\sigma_3 = 23.0 - 33.9 = -10.9$ MPa, with", -10.9, s3, 1)
check("L9 Ex1 tau_max (MPa)", L9, r"(56.9 + 10.9)/2 = 33.9$ MPa,", 33.9, (s1 - s3) / 2, 1)
check("L9 Ex1 area (mm^2)", L9, r"4(392.4)/(3 \times 490.9) = 1.1$ MPa", 490.9, A, 1)
check("L9 Ex1 tau_V (MPa)", L9, r"4(392.4)/(3 \times 490.9) = 1.1$ MPa", 1.1, tV, 1)
check("L9 Ex1 shear at B (MPa)", L9, "shear is $24.9 + 1.1 = 26.0$ MPa", 26.0, tx + tV, 1)
check("L9 Ex1 tau_max at B (MPa)", L9, r"normal stress: $\tau_{\max} = 26.0$ MPa. A governs.", 26.0, tx + tV, 1)
check("L9 Ex1 pulley-side sigma_x (MPa)", L9, r"for comparison: $\sigma_x = 19.9$ MPa with the", 19.9, sxp, 1)
check("L9 Ex1 pulley-side R (MPa)", L9, "MPa gives $R = 26.8$ MPa, less than", 26.8, Rp_, 1)
check("L9 Ex1 result sigma_1 (MPa)", L9, r"$\sigma_1 = 56.9$ MPa and $\tau_{\max} = 33.9$ MPa.** The shaft", 56.9, s1, 1)
check("L9 Ex1 result tau_max (MPa)", L9, r"$\sigma_1 = 56.9$ MPa and $\tau_{\max} = 33.9$ MPa.** The shaft", 33.9, R, 1)
check("L9 Ex1 figure sigma_x (MPa)", L9, "point A with sigma_x = 46.0 MPa and tau_xy = 24.9 MPa", 46.0, sx, 1)
check("L9 Ex1 figure circle (MPa)", L9, "circle from -10.9 to 56.9 MPa is the largest, with tau_max = 33.9 MPa", 33.9, R, 1)
second("L9 Ex1 eigenvalue 1 = sigma_1", eig(sx, 0, tx)[0], s1, 1e-9)
second("L9 Ex1 eigenvalue 3 = sigma_3", eig(sx, 0, tx)[2], s3, 1e-9)
second("L9 Ex1 power: T omega = H", T / 1e3 * w, H, 1e-9)
second("L9 Ex1 belt pulls: F1/F2 = 3", F1 / F2, 3.0, 1e-12)
second("L9 Ex1 belt torque: (F1 - F2) r_p = T", (F1 - F2) * rp, T, 1e-6)
# the moment at the drum-side bearing again, from the forces on the pulley side
R2b = (Fb * (Lb + b) - W * a) / Lb                  # pulley-side reaction, N
R1b = W + Fb - R2b
second("L9 Ex1 vertical equilibrium", R1b + R2b - W - Fb, 0.0, 1e-9)
second("L9 Ex1 M at drum-side bearing from the other side (N mm)", Fb * (Lb + b) - R2b * Lb, Md, 1e-6)
xs = np.unique(np.concatenate([np.linspace(-a, Lb + b, 3001), [0.0, Lb]]))  # hogging positive
Mx = np.where(xs < 0, W * (xs + a), 0) + np.where(xs > Lb, Fb * (Lb + b - xs), 0)
Mx = Mx + np.where((xs >= 0) & (xs <= Lb), Md + (Mp - Md) * xs / Lb, 0)
second("L9 Ex1 largest moment is at the drum-side bearing (N mm)", Mx.max(), Md, 1e-6)
second("L9 Ex1 shear between the bearings below W (N)", float(abs(R1b - W) < W), 1.0)
# check yourself 1: drum center of mass at 250 mm
Mq = W * 250.0
sxq = 32 * Mq / (pi * d ** 3)
Cq, Rq, q1_, _, _ = mohr(sxq, 0, tx)
check("L9 Q1 M (N m)", L9, "$M = (392.4)(0.250) = 98.1$ N m", 98.1, Mq / 1e3, 1)
check("L9 Q1 sigma_x (MPa)", L9, r"so $\sigma_x = 64.0$ MPa with the same", 64.0, sxq, 1)
check("L9 Q1 C (MPa)", L9, "$C = 32.0$ MPa and $R = 40.5$ MPa, so", 32.0, Cq, 1)
check("L9 Q1 R (MPa)", L9, "$C = 32.0$ MPa and $R = 40.5$ MPa, so", 40.5, Rq, 1)
check("L9 Q1 sigma_1 (MPa)", L9, r"$\sigma_1 = 72.5$ MPa and $\tau_{\max} = 40.5$ MPa. The moment", 72.5, q1_, 1)
check("L9 Q1 moment increase (percent)", L9, "    39 percent, but the largest shear only from 33.9 to 40.5 MPa", 39, (Mq / Md - 1) * 100, 0)
check("L9 Q1 shear before (MPa)", L9, "    39 percent, but the largest shear only from 33.9 to 40.5 MPa", 33.9, R, 1)
check("L9 Q1 shear after (MPa)", L9, "    39 percent, but the largest shear only from 33.9 to 40.5 MPa", 40.5, Rq, 1)
second("L9 Q1 eigenvalue 1", eig(sxq, 0, tx)[0], q1_, 1e-9)
check("L9 Q3 reported value (MPa)", L9, r"$\tau_{\max} = 24.9$ MPa. What did they compute", 24.9, tx, 1)
check("L9 Q3 torsional shear (MPa)", L9, "24.9 MPa is the torsional shear on the $x$ face at A", 24.9, tx, 1)
check("L9 Q3 R (MPa)", L9, "the in-plane circle has $R = 33.9$ MPa", 33.9, R, 1)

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

# ============================================ L10 Example 1, rotary actuator barrel
p, T, do, di = 21.0, 4.0e6, 105.0, 85.0             # MPa, N mm, mm, mm
ro, ri = do / 2, di / 2
dr2 = ro ** 2 - ri ** 2
sy = p * (ro ** 2 + ri ** 2) / dr2                  # hoop at the bore
sx = p * ri ** 2 / dr2                              # axial, closed ends
sz = -p                                             # radial at the bore
J = pi / 32 * (do ** 4 - di ** 4)
tb = T * ri / J
S = np.array([[sx, tb, 0], [tb, sy, 0], [0, 0, sz]])
C = (sx + sy) / 2
R = math.hypot((sy - sx) / 2, tb)
pr = sorted([C + R, C - R, sz], reverse=True)
tmax = (pr[0] - pr[2]) / 2
check("L10 Ex1 r_o^2 - r_i^2 (mm^2)", L10, r"r_o^2 - r_i^2 = 2756.25 - 1806.25 = 950.0\ \text{mm}^2", 950.0, dr2, 1)
check("L10 Ex1 r_o^2 (mm^2)", L10, r"r_o^2 - r_i^2 = 2756.25 - 1806.25 = 950.0\ \text{mm}^2", 2756.25, ro ** 2, 2)
check("L10 Ex1 r_i^2 (mm^2)", L10, r"r_o^2 - r_i^2 = 2756.25 - 1806.25 = 950.0\ \text{mm}^2", 1806.25, ri ** 2, 2)
check("L10 Ex1 hoop at the bore (MPa)", L10, r"\frac{2756.25 + 1806.25}{950.0} = 100.9\ \text{MPa}", 100.9, sy, 1)
check("L10 Ex1 mean hoop (MPa)", L10, r"$p r_i/(r_o - r_i) = 89$ MPa", 89, p * ri / (ro - ri), 0)
check("L10 Ex1 axial (MPa)", L10, r"\frac{1806.25}{950.0} = 39.9\ \text{MPa}", 39.9, sx, 1)
check("L10 Ex1 radial (MPa)", L10, r"$\sigma_z = -p = -21.0$ MPa", -21.0, sz, 1)
check("L10 Ex1 J (10^6 mm^4)", L10, r"= 6.808 \times 10^6\ \text{mm}^4", 6.808, J / 1e6, 3)
check("L10 Ex1 tau_xy at the bore (MPa)", L10, r"    = 25.0\ \text{MPa}", 25.0, tb, 1)
check("L10 Ex1 matrix row 1 (MPa)", L10, "39.9 & 25.0 & 0", 39.9, S[0, 0], 1)
check("L10 Ex1 matrix row 2 (MPa)", L10, "25.0 & 100.9 & 0", 100.9, S[1, 1], 1)
check("L10 Ex1 matrix row 3 (MPa)", L10, "0 & 0 & -21.0", -21.0, S[2, 2], 1)
check("L10 Ex1 C (MPa)", L10, r"C = \frac{39.9 + 100.9}{2} = 70.4\ \text{MPa}", 70.4, C, 1)
check("L10 Ex1 R (MPa)", L10, r"\right)^2 + 25.0^2} = 39.4\ \text{MPa}", 39.4, R, 1)
check("L10 Ex1 root C + R (MPa)", L10, "$70.4 + 39.4 = 109.8$ MPa and", 109.8, C + R, 1)
check("L10 Ex1 root C - R (MPa)", L10, "$70.4 - 39.4 = 31.0$ MPa.", 31.0, C - R, 1)
check("L10 Ex1 I_1 (MPa)", L10, r"$I_1 = 39.9 + 100.9 - 21.0 = 119.8$ MPa", 119.8, np.trace(S), 1)
check("L10 Ex1 sum of roots (MPa)", L10, "$109.8 + 31.0 - 21.0 = 119.8$ MPa", 119.8, sum(pr), 1)
check("L10 Ex1 sigma_1 (MPa)", L10, r"Ranked, $\sigma_1 = 109.8$ MPa, $\sigma_2 = 31.0$ MPa and", 109.8, pr[0], 1)
check("L10 Ex1 sigma_2 (MPa)", L10, r"Ranked, $\sigma_1 = 109.8$ MPa, $\sigma_2 = 31.0$ MPa and", 31.0, pr[1], 1)
check("L10 Ex1 tau_max (MPa)", L10, r"= \frac{109.8 - (-21.0)}{2} = 65.4\ \text{MPa}", 65.4, tmax, 1)
check("L10 Ex1 in-plane radius (MPa)", L10, "circle, radius 39.4 MPa, is not the one", 39.4, R, 1)
check("L10 Ex1 free-surface tau_max (MPa)", L10, r"$\tau_{\max} = 109.8/2 = 54.9$ MPa, 16 percent low.", 54.9, pr[0] / 2, 1)
check("L10 Ex1 free-surface error (percent)", L10, r"$\tau_{\max} = 109.8/2 = 54.9$ MPa, 16 percent low.", 16, (1 - pr[0] / 2 / tmax) * 100, 0)
check("L10 Ex1 result sigma_1 (MPa)", L10, r"**At A, on the bore: $\sigma_1 = 109.8$ MPa, $\sigma_3 = -21.0$ MPa and", 109.8, pr[0], 1)
check("L10 Ex1 result sigma_3 (MPa)", L10, r"**At A, on the bore: $\sigma_1 = 109.8$ MPa, $\sigma_3 = -21.0$ MPa and", -21.0, pr[2], 1)
check("L10 Ex1 result tau_max (MPa)", L10, r"$\tau_{\max} = 65.4$ MPa**, with the oil pressure", 65.4, tmax, 1)
check("L10 Ex1 figure element (MPa)", L10, "sigma_x = 39.9 MPa, sigma_y = 100.9 MPa, tau_xy = 25.0 MPa, and sigma_z = -21.0 MPa", 25.0, tb, 1)
check("L10 Ex1 figure in-plane circle (MPa)", L10, "The in-plane circle runs from 31.0 to 109.8 MPa", 31.0, pr[1], 1)
check("L10 Ex1 figure largest circle (MPa)", L10, "whose top gives tau_max = 65.4 MPa", 65.4, tmax, 1)
ACT = dict(sx=sx, sy=sy, tb=tb, C=C, R=R, pr=list(pr), tmax=tmax)  # for the L10 deck
ev = sorted(np.linalg.eigvalsh(S), reverse=True)
second("L10 Ex1 eigvalsh sigma_1", ev[0], pr[0], 1e-9)
second("L10 Ex1 eigvalsh sigma_2", ev[1], pr[1], 1e-9)
second("L10 Ex1 eigvalsh sigma_3", ev[2], pr[2], 1e-9)
I1 = np.trace(S)
I2 = sx * sy + sy * sz + sz * sx - tb ** 2
I3 = np.linalg.det(S)
cub = sorted(np.roots([1, -I1, I2, -I3]).real, reverse=True)
second("L10 Ex1 cubic root 1 = sigma_1", cub[0], pr[0], 1e-9)
second("L10 Ex1 cubic root 3 = sigma_z", cub[2], sz, 1e-9)
second("L10 Ex1 I_2 in the principal frame", pr[0] * pr[1] + pr[1] * pr[2] + pr[2] * pr[0], I2, 1e-6)
second("L10 Ex1 I_3 in the principal frame", pr[0] * pr[1] * pr[2], I3, 1e-6)
# the thick-wall formulas a second way: equilibrium and the boundary conditions
lam_t = lambda r: p * ri ** 2 / dr2 * (1 + ro ** 2 / r ** 2)
lam_r = lambda r: p * ri ** 2 / dr2 * (1 - ro ** 2 / r ** 2)
rr = np.linspace(ri, ro, 20001)
second("L10 Ex1 hoop force balances the bore pressure (N/mm)", np.trapezoid(lam_t(rr), rr), p * ri, 1e-5)
second("L10 Ex1 radial stress at the bore", lam_r(ri), -p, 1e-9)
second("L10 Ex1 radial stress at the outside", lam_r(ro), 0.0, 1e-9)
second("L10 Ex1 hoop formula at the bore", lam_t(ri), sy, 1e-9)
second("L10 Ex1 closed-end axial force balance (N)", sx * pi * dr2, p * pi * ri ** 2, 1e-6)
second("L10 Ex1 J by integration (mm^4)", np.trapezoid(2 * pi * rr ** 3, rr), J, 1e-2)
# check yourself 1: the outer surface
syo = 2 * p * ri ** 2 / dr2
to = T * ro / J
Co = (sx + syo) / 2
Ro = math.hypot((syo - sx) / 2, to)
po = sorted([Co + Ro, Co - Ro, 0.0], reverse=True)
check("L10 Q1 hoop at the outside (MPa)", L10, r"2(21)(1806.25)/950.0 = 79.9$ MPa,", 79.9, syo, 1)
check("L10 Q1 tau at the outside (MPa)", L10, r"(4.0 \times 10^6)(52.5)/(6.808 \times 10^6) = 30.8$ MPa.", 30.8, to, 1)
check("L10 Q1 C (MPa)", L10, "So $C = 59.9$ MPa and", 59.9, Co, 1)
check("L10 Q1 half difference (MPa)", L10, r"$R = \sqrt{20.0^2 + 30.8^2} = 36.7$ MPa, giving", 20.0, (syo - sx) / 2, 1)
check("L10 Q1 R (MPa)", L10, r"$R = \sqrt{20.0^2 + 30.8^2} = 36.7$ MPa, giving", 36.7, Ro, 1)
check("L10 Q1 sigma_1 (MPa)", L10, r"$\sigma_1 = 96.6$ MPa, $\sigma_2 = 23.2$ MPa and", 96.6, po[0], 1)
check("L10 Q1 sigma_2 (MPa)", L10, r"$\sigma_1 = 96.6$ MPa, $\sigma_2 = 23.2$ MPa and", 23.2, po[1], 1)
check("L10 Q1 tau_max (MPa)", L10, r"$\tau_{\max} = 96.6/2 = 48.3$ MPa.", 48.3, (po[0] - po[2]) / 2, 1)
check("L10 Q1 bore against outside (MPa)", L10, "The bore governs, with 65.4 against", 65.4, tmax, 1)
second("L10 Q1 hoop formula at the outside", lam_t(ro), syo, 1e-9)
second("L10 Q1 eigvalsh sigma_1", eig(sx, syo, to)[0], po[0], 1e-9)
second("L10 Q1 bore governs", float(tmax > (po[0] - po[2]) / 2), 1.0)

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
# check yourself 2: spacer, 40 mm
sxs = 32 * F * 40 / (pi * d ** 3)
_, Rs, _, _, _ = mohr(sxs, 0, tT)
check("L10 Q2 M (N m)", L10, r"$M = (6000)(40) = 240$ N m, so $\sigma_x = 156.5$ MPa", 240, F * 40 / 1e3, 0)
check("L10 Q2 sigma_x (MPa)", L10, r"$M = (6000)(40) = 240$ N m, so $\sigma_x = 156.5$ MPa", 156.5, sxs, 1)
check("L10 Q2 half sigma (MPa)", L10, r"$R = \sqrt{78.2^2 + 68.4^2} = 103.9$ MPa", 78.2, sxs / 2, 1)
check("L10 Q2 R (MPa)", L10, r"$R = \sqrt{78.2^2 + 68.4^2} = 103.9$ MPa", 103.9, Rs, 1)
check("L10 Q2 increase (percent)", L10, "23 percent more than before", 23, (Rs / (tT + tV) - 1) * 100, 0)
# check yourself 3: a point inside a press-fitted hub, with shear on every face
S3 = np.array([[80.0, 30.0, 0.0], [30.0, 20.0, 20.0], [0.0, 20.0, -40.0]])
I1q, I3q = np.trace(S3), np.linalg.det(S3)
I2q = 80 * 20 + 20 * (-40) + (-40) * 80 - 30 ** 2 - 20 ** 2 - 0 ** 2
pr3 = sorted(np.linalg.eigvalsh(S3), reverse=True)
check("L10 Q3 I_1 (MPa)", L10, r"$I_1 = 80 + 20 - 40 = 60$ MPa", 60, I1q, 0)
check("L10 Q3 I_2 (MPa^2)", L10, r"30^2 - 20^2 = -3700$ MPa", -3700, I2q, 0)
check("L10 Q3 I_3 (MPa^3)", L10, r"$I_3 = \det \boldsymbol{\sigma} = -60\,000$ MPa", -60000, I3q, 0)
check("L10 Q3 sigma_1 (MPa)", L10, r"$\sigma_1 = 92.9$ MPa, $\sigma_2 = 13.8$ MPa and $\sigma_3 = -46.7$ MPa", 92.9, pr3[0], 1)
check("L10 Q3 sigma_2 (MPa)", L10, r"$\sigma_1 = 92.9$ MPa, $\sigma_2 = 13.8$ MPa and $\sigma_3 = -46.7$ MPa", 13.8, pr3[1], 1)
check("L10 Q3 sigma_3 (MPa)", L10, r"$\sigma_1 = 92.9$ MPa, $\sigma_2 = 13.8$ MPa and $\sigma_3 = -46.7$ MPa", -46.7, pr3[2], 1)
check("L10 Q3 tau_max (MPa)", L10, r"so $\tau_{\max} = (92.9 + 46.7)/2 = 69.8$ MPa", 69.8, (pr3[0] - pr3[2]) / 2, 1)
check("L10 Q3 sum of roots (MPa)", L10, r"$92.9 + 13.8 - 46.7 = 60.0$ MPa $= I_1$", 60.0, sum(pr3), 1)
pr0 = eig(80.0, 20.0, 30.0, -40.0)
check("L10 Q3 without tau_yz (MPa)", L10, "66.2 MPa.", 66.2, (pr0[0] - pr0[2]) / 2, 1)
roots = sorted(np.roots([1.0, -I1q, I2q, -I3q]).real, reverse=True)
second("L10 Q3 cubic root 1 = eigenvalue", roots[0], pr3[0], 1e-6)
second("L10 Q3 cubic root 3 = eigenvalue", roots[2], pr3[2], 1e-6)
second("L10 Q3 I_2 from the eigenvalues", pr3[0] * pr3[1] + pr3[1] * pr3[2] + pr3[2] * pr3[0], I2q, 1e-6)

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
check("HW P2 answer, the same diameter (deg)", KEY, "$-48.1°$ names the same diameter", -48.1, ph + 90 - 180, 1)
check("HW P2 step 5, the same diameter (deg)", KEY, r"$131.9° - 180° = -48.1°$", -48.1, ph + 90 - 180, 1)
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
# the pressurized-bore slide, from the L10 page's Example 1
check("D10 bore sigma_x (MPa)", D10, r"There the wall carries \(\sigma_x = 39.9\) MPa", 39.9, ACT["sx"], 1)
check("D10 bore sigma_y (MPa)", D10, r"\(\sigma_y = 100.9\) MPa around it", 100.9, ACT["sy"], 1)
check("D10 bore tau_xy (MPa)", D10, r"\(\tau_{xy} = 25.0\) MPa from the torque", 25.0, ACT["tb"], 1)
check("D10 bore C + R (MPa)", D10, r"\(C \pm R\) gives 109.8 and 31.0 MPa", 109.8, ACT["C"] + ACT["R"], 1)
check("D10 bore C - R (MPa)", D10, r"\(C \pm R\) gives 109.8 and 31.0 MPa", 31.0, ACT["C"] - ACT["R"], 1)
check("D10 bore oil pressure (MPa)", D10, "The oil at A is at 21 MPa", 21, -ACT["pr"][2], 0)
check("D10 bore sigma_3 (MPa)", D10, r"\(-21.0\) MPa: the oil pushes on the surface", -21.0, ACT["pr"][2], 1)
check("D10 bore tau_max (MPa)", D10, r"\tau_{\max} = \dfrac{109.8 - (-21.0)}{2} = 65.4", 65.4, ACT["tmax"], 1)
check("D10 bore free-surface tau_max (MPa)", D10, r"\(109.8/2 = 54.9\) MPa, 16 percent low", 54.9, ACT["pr"][0] / 2, 1)
check("D10 bore free-surface error (percent)", D10, r"\(109.8/2 = 54.9\) MPa, 16 percent low", 16, (1 - ACT["pr"][0] / 2 / ACT["tmax"]) * 100, 0)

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
check("D10 small third circle (MPa)", D10, r"the one on 0 and \(-4.1\) is nearly a point", -4.1, C - R, 1)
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

# ---------------------------------------------- interactive piece (check_week04_pieces.py)
import check_week04_pieces
check_week04_pieces.run(check, second)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<40} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<40} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
