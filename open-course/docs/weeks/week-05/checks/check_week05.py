"""Recompute every number stated in Week 5 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: a numerical integration of the moment-curvature relation, a
closed-form case against the superposed parts, equilibrium about a second
point, or a scaling law. Exits non-zero on any mismatch or any text not found.

Run from anywhere:  python check_week05.py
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


def integrate_deflection(x, M, EI, bc):
    """y(x) from EI y'' = M by the trapezoid rule. bc = "cantilever" (y and
    y' zero at x[0]) or "simple" (y zero at both ends)."""
    th = np.concatenate([[0.0], np.cumsum((M[1:] + M[:-1]) / 2 * np.diff(x))]) / EI
    y = np.concatenate([[0.0], np.cumsum((th[1:] + th[:-1]) / 2 * np.diff(x))])
    if bc == "simple":  # add the rigid rotation that brings y back to zero at the far end
        y = y - y[-1] * (x - x[0]) / (x[-1] - x[0])
    return y


L11, L12, L13 = "l11-deflection.md", "l12-deflection-design.md", "l13-review.md"
HW, KEY = "homework-4.md", "homework-4-key.md"
E = 207000.0                                          # MPa, steel
g = 9.81

# ------------------------------------------------ L11 Example 1, nip roller
d, l, W = 40.0, 500.0, 2000.0                         # mm, mm, N
I1 = math.pi * d ** 4 / 64
EI1 = E * I1
q1 = -W / l                                           # N/mm, negative down
ymid1 = 5 * q1 * l ** 4 / (384 * EI1)
thA1 = q1 * l ** 3 / (24 * EI1)
M1 = -q1 * l ** 2 / 8
check("Ex1 q (N/mm)", L11, r"= -4.0\ \text{N/mm}$.", -4.0, q1, 1)
check("Ex1 R_A (kN)", L11, r"$R_A = R_B = 1.0\ \text{kN}$", 1.0, -q1 * l / 2 / 1000, 1)
check("Ex1 I (mm^4)", L11, r"= 125\,664\ \text{mm}^4$,", 125664, I1, 0)
check("Ex1 EI (1e10 N mm^2)", L11, r"= 2.601 \times 10^{10}\ \text{N mm}^2$", 2.601, EI1 / 1e10, 3)
check("Ex1 midspan sag (mm)", L11, r"= -0.125\ \text{mm}$.", -0.125, ymid1, 3)
check("Ex1 slope at A (1e-4 rad)", L11, r"= -8.01 \times 10^{-4}\ \text{rad}$", -8.01, thA1 * 1e4, 2)
check("Ex1 margin to the bearing limit (percent)", L11, "a tilt of 0.0008 rad at each bearing, 20 percent inside the bearings'", 20, 100 * (1 - abs(thA1) / 0.001), 0)
check("Ex1 tilt rounded (rad)", L11, "a tilt of 0.0008 rad at each bearing, 20 percent inside the bearings'", 0.0008, abs(thA1), 4)
check("Ex1 crown (mm)", L11, "a crown of 0.125 mm at midspan", 0.125, -ymid1, 3)
check("Ex1 tilt (rad)", L11, "a tilt of 0.0008 rad", 0.0008, -thA1, 4)
check("Ex1 largest moment (N m)", L11, r"$-q l^2/8 = 125$ N m", 125, M1 / 1000, 0)
check("Ex1 stress (MPa)", L11, r"$\sigma = Mc/I = 19.9$ MPa", 19.9, M1 * (d / 2) / I1, 1)
x = np.linspace(0, l, 20001)
yint = integrate_deflection(x, (q1 / 2) * (x ** 2 - l * x), EI1, "simple")
second("Ex1 sag by numerical integration (mm)", yint[10000], ymid1, 1e-6)
second("Ex1 closed-form curve at midspan (mm)",
       q1 * (l / 2) * ((l / 2) ** 3 - 2 * l * (l / 2) ** 2 + l ** 3) / (24 * EI1), ymid1, 1e-12)

# ------------------------------------------------ L11 Example 2, jib boom
b, h, t, lj, F = 80.0, 160.0, 5.0, 3000.0, 1500.0
I2 = (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12
A2 = b * h - (b - 2 * t) * (h - 2 * t)
q2 = -7850 * g * A2 * 1e-6 / 1000                    # N/mm
y1 = -F * lj ** 3 / (3 * E * I2)
y2 = q2 * lj ** 4 / (8 * E * I2)
check("Ex2 I (1e6 mm^4)", L11, r"= 7.619 \times 10^6\ \text{mm}^4$,", 7.619, I2 / 1e6, 3)
check("Ex2 area (mm^2)", L11, r"= 2300\ \text{mm}^2$, and", 2300, A2, 0)
check("Ex2 own weight (N/m)", L11, r"= -177\ \text{N/m}", -177, q2 * 1000, 0)
check("Ex2 own weight (N/mm)", L11, r"= -0.177\ \text{N/mm}$.", -0.177, q2, 3)
check("Ex2 tip force part (mm)", L11, r"= -8.56\ \text{mm}$.", -8.56, y1, 2)
check("Ex2 own weight part (mm)", L11, r"= -1.14\ \text{mm}$.", -1.14, y2, 2)
check("Ex2 total (mm)", L11, r"y_1 + y_2 = -9.70\ \text{mm}$", -9.70, y1 + y2, 2)
check("Ex2 limit l/250 (mm)", L11, "$l/250 = 12.0$ mm", 12.0, lj / 250, 1)
check("Ex2 own weight share (percent)", L11, "12 percent of the", 12, 100 * y2 / (y1 + y2), 0)
check("Ex2 margin (mm)", L11, "half of the 2.30 mm margin", 2.30, lj / 250 + (y1 + y2), 2)
second("Ex2 own weight is half the margin", abs(y2) / (lj / 250 + y1 + y2), 0.5, 0.01)
xj = np.linspace(0, lj, 30001)
Mj = -F * (lj - xj) + q2 * (lj - xj) ** 2 / 2
second("Ex2 total by numerical integration (mm)",
       integrate_deflection(xj, Mj, E * I2, "cantilever")[-1], y1 + y2, 1e-5)

# ------------------------------------------------ L11 check-yourself
Ih = math.pi * (40 ** 4 - 30 ** 4) / 64
check("Q1 tube I (mm^4)", L11, r"= 85\,903\ \text{mm}^4$", 85903, Ih, 0)
check("Q1 crown of the tube (mm)", L11, r"125\,664/85\,903 = 0.183$ mm", 0.183, -ymid1 * I1 / Ih, 3)
check("Q1 material share (percent)", L11, "The tube has 44 percent", 44, 100 * (40 ** 2 - 30 ** 2) / 40 ** 2, 0)
check("Q1 I share (percent)", L11, "keeps 68 percent of its", 68, 100 * Ih / I1, 0)
f = 2.0 / 3.0
check("Q2 tip force part (mm)", L11, "$8.56 (2/3)^3 = 2.54$ mm", 2.54, -y1 * f ** 3, 2)
check("Q2 own weight part (mm)", L11, "$1.14 (2/3)^4 = 0.225$ mm", 0.225, -y2 * f ** 4, 3)
check("Q2 total (mm)", L11, "so 2.76 mm in", 2.76, -(y1 * f ** 3 + y2 * f ** 4), 2)
second("Q2 total from the formulas at l = 2000 mm",
       F * 2000 ** 3 / (3 * E * I2) - q2 * 2000 ** 4 / (8 * E * I2), -(y1 * f ** 3 + y2 * f ** 4), 1e-9)

# ------------------------------------------------ L12 Example 1, pump shaft
dp, Fp, a, lp = 30.0, 600.0, 120.0, 200.0
Ip = math.pi * dp ** 4 / 64
EIp = E * Ip
thB = -Fp * a * lp / (3 * EIp)
yrot, ycant = thB * a, -Fp * a ** 3 / (3 * EIp)
yC = -Fp * a ** 2 * (lp + a) / (3 * EIp)
check("L12 Ex1 I (mm^4)", L12, r"= 39\,761\ \text{mm}^4$ and", 39761, Ip, 0)
check("L12 Ex1 EI (1e9 N mm^2)", L12, r"$EI = 8.230 \times 10^9\ \text{N mm}^2$", 8.230, EIp / 1e9, 3)
check("L12 Ex1 R_A (N)", L12, "$R_A = F a/l = 360$ N", 360, Fp * a / lp, 0)
check("L12 Ex1 R_B (N)", L12, "$R_B = F(l + a)/l = 960$ N", 960, Fp * (lp + a) / lp, 0)
check("L12 Ex1 theta_B (1e-4 rad)", L12, r"= -5.83 \times 10^{-4}\ \text{rad}$.", -5.83, thB * 1e4, 2)
check("L12 Ex1 tilt at B against 0.001 rad (rad)", L12, "clearance, and bearing B tilts 0.00058 rad, inside its 0.001 rad.**", 0.00058, abs(thB), 5)
second("L12 Ex1 tilt is inside the bearing limit", float(abs(thB) < 0.001), 1.0)
check("L12 Ex1 rotation part (mm)", L12, r"(120) = -0.070\ \text{mm}$.", -0.070, yrot, 3)
check("L12 Ex1 cantilever part (mm)", L12, r"= -0.042\ \text{mm}$.", -0.042, ycant, 3)
check("L12 Ex1 total (mm)", L12, "Sum: $y_C = -0.112$ mm", -0.112, yrot + ycant, 3)
check("L12 Ex1 share of clearance (percent)", L12, "moves 0.112 mm, 45 percent", 45, 100 * -yC / 0.25, 0)
second("L12 Ex1 parts add to the closed form", yrot + ycant, yC, 1e-12)
second("L12 Ex1 moments about A balance (N mm)", (Fp * (lp + a) / lp) * lp - Fp * (lp + a), 0.0, 1e-9)
xs = np.linspace(0, lp + a, 32001)
Ms = np.where(xs <= lp, -Fp * a / lp * xs, -Fp * (lp + a - xs))
ys = integrate_deflection(xs, Ms, EIp, "cantilever")
iB = np.searchsorted(xs, lp)
ys = ys - ys[iB] * xs / xs[iB]                        # put y = 0 at both bearings
second("L12 Ex1 impeller deflection by numerical integration (mm)", ys[-1], yC, 1e-5)

# ------------------------------------------------ L12 Example 2, gantry
Ea, lg, s, Fg = 69000.0, 1200.0, 100.0, 300.0
ag = (lg - s) / 2
num = Fg * ag * (3 * lg ** 2 - 4 * ag ** 2) / 48
Ireq = num / (Ea * 0.05)
tubes = {80: 4, 100: 5, 120: 6}
It = {k: (k ** 4 - (k - 2 * v) ** 4) / 12 for k, v in tubes.items()}
yt = {k: num / (Ea * It[k]) for k in tubes}
check("L12 Ex2 a (mm)", L12, "$a = (1200 - 100)/2 = 550$ mm", 550, ag, 0)
check("L12 Ex2 numerator (1e10 N mm^3)", L12, r"= \dfrac{1.069 \times 10^{10}\ \text{N mm}^3}{EI}$", 1.069, num / 1e10, 3)
check("L12 Ex2 I required (1e6 mm^4)", L12, r"= 3.10 \times 10^6\ \text{mm}^4$.", 3.10, Ireq / 1e6, 2)
check("L12 Ex2 I of 80 tube (1e6)", L12, r"$1.174 \times 10^6$, $2.866", 1.174, It[80] / 1e6, 3)
check("L12 Ex2 I of 100 tube (1e6)", L12, r"$2.866 \times 10^6$ and", 2.866, It[100] / 1e6, 3)
check("L12 Ex2 I of 120 tube (1e6)", L12, r"$5.943 \times 10^6\ \text{mm}^4$,", 5.943, It[120] / 1e6, 3)
check("L12 Ex2 y of 80 tube (mm)", L12, "which deflect 0.132, 0.054 and 0.026 mm", 0.132, yt[80], 3)
check("L12 Ex2 y of 100 tube (mm)", L12, "which deflect 0.132, 0.054 and 0.026 mm", 0.054, yt[100], 3)
check("L12 Ex2 y of 120 tube (mm)", L12, "which deflect 0.132, 0.054 and 0.026 mm", 0.026, yt[120], 3)
check("L12 Ex2 100 tube misses by (percent)", L12, "The 100 mm tube misses by 8 percent", 8, 100 * (yt[100] / 0.05 - 1), 0)
check("L12 Ex2 moment (N m)", L12, r"is $(F/2)\,a = 82.5$ N m", 82.5, Fg / 2 * ag / 1000, 1)
check("L12 Ex2 stress (MPa)", L12, r"(5.943 \times 10^6) = 0.83$ MPa", 0.83, Fg / 2 * ag * 60 / It[120], 2)
xg = np.linspace(0, lg, 24001)
Mg = np.where(xg < ag, Fg / 2 * xg, np.where(xg > lg - ag, Fg / 2 * (lg - xg), Fg / 2 * ag))
second("L12 Ex2 120 tube by numerical integration (mm)",
       -integrate_deflection(xg, Mg, Ea * It[120], "simple")[12000], yt[120], 1e-6)
# The off-center formula against the simple-supports, intermediate-load case at x = l/2
P1, a1, b1 = 150.0, ag, lg - ag
yfar = P1 * a1 * (lg / 2) * (lg ** 2 - a1 ** 2 - (lg / 2) ** 2) / (6 * Ea * It[120] * lg)
second("L12 Ex2 one-force midspan formula (mm)", yfar, P1 * a1 * (3 * lg ** 2 - 4 * a1 ** 2) / (48 * Ea * It[120]), 1e-12)

# ------------------------------------------------ L12 check-yourself
check("L12 Q1 tip over load ratio", L12, "= (900 - 200)/400 = 1.75$", 1.75, (3 * 300 - 200) / (2 * 200), 2)
second("L12 Q1 ratio from the two formulas",
       (200 ** 2 * (3 * 300 - 200) / 6) / (200 ** 3 / 3), 1.75, 1e-12)
a2 = (2400 - 100) / 2
num2 = Fg * a2 * (3 * 2400 ** 2 - 4 * a2 ** 2) / 48
check("L12 Q2 numerator (1e10 N mm^3)", L12, r"$8.62 \times 10^{10}$ N mm³", 8.62, num2 / 1e10, 2)
check("L12 Q2 deflection (mm)", L12, "so the tool moves 0.210 mm", 0.210, num2 / (Ea * It[120]), 3)
Iac = 25 * 6 ** 3 / 12
yac = 10 * 400 ** 3 / (48 * 3200 * Iac)
check("L12 Q3 I (mm^4)", L12, r"= 450\ \text{mm}^4$", 450, Iac, 0)
check("L12 Q3 prediction (mm)", L12, "= 9.26$ mm", 9.26, yac, 2)
check("L12 Q3 at 3.3 GPa (mm)", L12, "8.98 mm (3.3 GPa)", 8.98, yac * 3.2 / 3.3, 2)
check("L12 Q3 at 2.8 GPa (mm)", L12, "10.58 mm (2.8 GPa)", 10.58, yac * 3.2 / 2.8, 2)

# ------------------------------------------------ L13 Example 1, barbell
db, lb, ab, mb = 28.0, 1220.0, 250.0, 100.0
Fb = mb * g
Ib = math.pi * db ** 4 / 64
Ab = math.pi * db ** 2 / 4
Mb = Fb * ab                                          # N mm, magnitude (hogging)
sb = Mb * (db / 2) / Ib
taub = 4 * Fb / (3 * Ab)
thb = Mb * lb / (2 * E * Ib)
ymidb = Mb * lb ** 2 / (8 * E * Ib)
ytipb = thb * ab + Fb * ab ** 3 / (3 * E * Ib)
check("L13 Ex1 F (N)", L13, "$F = mg = (100)(9.81) = 981$ N", 981, Fb, 0)
check("L13 Ex1 M at the hooks (N m)", L13, "$M = -F a = -(981)(0.250) = -245$ N m", -245, -Mb / 1000, 0)
check("L13 Ex1 I (mm^4)", L13, r"= 30\,172\ \text{mm}^4$ and", 30172, Ib, 0)
check("L13 Ex1 stress (MPa)", L13, r"= 113.8\ \text{MPa}$,", 113.8, sb, 1)
check("L13 Ex1 factor of safety", L13, "   $n = S_y/\\sigma = 370/113.8 = 3.25$.", 3.25, 370 / sb, 2)
check("L13 Ex1 factor of safety, result", L13, "   so $n = 3.25$ against yielding.**", 3.25, 370 / sb, 2)
check("L13 Ex1 area (mm^2)", L13, r"{3(615.8)}", 615.8, Ab, 1)
check("L13 Ex1 transverse shear (MPa)", L13, r"= 2.12\ \text{MPa}$, 2 percent", 2.12, taub, 2)
check("L13 Ex1 shear share (percent)", L13, r"2.12\ \text{MPa}$, 2 percent", 2, 100 * taub / sb, 0)
check("L13 Ex1 slope at the hooks (rad)", L13, r"= 0.0240\ \text{rad}$", 0.0240, thb, 4)
check("L13 Ex1 middle rise (mm)", L13, r"{8EI} = 7.31\ \text{mm}$", 7.31, ymidb, 2)
check("L13 Ex1 rotation part (mm)", L13, r"= 5.99 + 0.82 = 6.81\ \text{mm}$", 5.99, thb * ab, 2)
check("L13 Ex1 cantilever part (mm)", L13, r"= 5.99 + 0.82 = 6.81\ \text{mm}$", 0.82, Fb * ab ** 3 / (3 * E * Ib), 2)
check("L13 Ex1 plates drop (mm)", L13, r"= 5.99 + 0.82 = 6.81\ \text{mm}$", 6.81, ytipb, 2)
xb = np.linspace(0, lb + 2 * ab, 34401)
Mbx = np.where(xb < ab, -Fb * xb, np.where(xb > ab + lb, -Fb * (lb + 2 * ab - xb), -Mb))
yb = integrate_deflection(xb, Mbx, E * Ib, "cantilever")
iA, iBb = np.searchsorted(xb, ab), np.searchsorted(xb, ab + lb)
yb = yb - (yb[iA] + (yb[iBb] - yb[iA]) * (xb - xb[iA]) / (xb[iBb] - xb[iA]))
second("L13 Ex1 middle rise by numerical integration (mm)", yb[len(xb) // 2], ymidb, 1e-4)
second("L13 Ex1 plate drop by numerical integration (mm)", -yb[0], ytipb, 1e-4)
# check-yourself 1: 140 kg left, 100 kg right
FL, FR = 140 * g, 100 * g
RB = (FR * (lb + ab) - FL * ab) / lb
RA = FL + FR - RB
check("L13 Q1 R_B (N)", L13, "= 900.6$ N,", 900.6, RB, 1)
check("L13 Q1 R_B as written (N)", L13, "= 900.6$ N,", 900.6, (981 * 1470 - 1373.4 * 250) / 1220, 1)
check("L13 Q1 R_A (N)", L13, "$R_A = 1373.4 + 981 - 900.6 = 1453.8$ N", 1453.8, RA, 1)
check("L13 Q1 R_A as written (N)", L13, "$R_A = 1373.4 + 981 - 900.6 = 1453.8$ N", 1453.8, 1373.4 + 981 - 900.6, 1)
check("L13 Q1 left stack (N)", L13, "The stacks weigh $(140)(9.81) = 1373.4$ N", 1373.4, FL, 1)
check("L13 Q1 M at A (N m)", L13, "The moment is $-343$ N m at A", -343, -FL * ab / 1000, 0)
check("L13 Q1 stress (MPa)", L13, r"(343\,350)(14)/30\,172 = 159$ MPa", 159, FL * ab * 14 / Ib, 0)
second("L13 Q1 moments about B balance (N mm)", RA * lb - FL * (lb + ab) + FR * ab, 0.0, 1e-6)
check("L13 Q2 cantilever over simple span", L13, "the cantilever deflects 16 times", 16, (1 / 3) / (1 / 48), 0)

# ------------------------------------------------ L13 Example 2, steering shaft
G, do, di, ls, T = 79300.0, 22.0, 16.0, 600.0, 40000.0
J = math.pi * (do ** 4 - di ** 4) / 32
tau = T * (do / 2) / J
twist = T * ls / (G * J)
Js = math.pi * do ** 4 / 32
check("L13 Ex2 J (mm^4)", L13, r"= 16\,564\ \text{mm}^4$.", 16564, J, 0)
check("L13 Ex2 tau max (MPa)", L13, r"{16\,564} = 26.6\ \text{MPa}$", 26.6, tau, 1)
check("L13 Ex2 tau at the bore (MPa)", L13, "at the bore it is 19.3 MPa", 19.3, T * (di / 2) / J, 1)
check("L13 Ex2 twist (rad)", L13, r"= 0.0183\ \text{rad} = 1.05°$", 0.0183, twist, 4)
check("L13 Ex2 twist (deg)", L13, r"= 0.0183\ \text{rad} = 1.05°$", 1.05, math.degrees(twist), 2)
check("L13 Ex2 solid J (mm^4)", L13, r"= 22\,998\ \text{mm}^4$", 22998, Js, 0)
check("L13 Ex2 solid tau (MPa)", L13, r"$\tau_{\max} = 19.1$ MPa", 19.1, T * (do / 2) / Js, 1)
check("L13 Ex2 material share (percent)", L13, "The tube has 47 percent", 47, 100 * (do ** 2 - di ** 2) / do ** 2, 0)
check("L13 Ex2 J share (percent)", L13, "72 percent of its $J$", 72, 100 * J / Js, 0)
s2 = np.linalg.eigvalsh(np.array([[0, tau], [tau, 0]]))
second("L13 Ex2 principal stresses are +/- tau (MPa)", s2.max(), tau, 1e-9)
th_target = math.radians(0.75)
Jreq = T * ls / (G * th_target)
do_req = (32 * Jreq / math.pi + di ** 4) ** 0.25
J24 = math.pi * (24 ** 4 - di ** 4) / 32
check("L13 Q3 J required (mm^4)", L13, r"= 23\,120\ \text{mm}^4$", 23120, Jreq, -1)
check("L13 Q3 0.75 degrees in rad", L13, r"[(79\,300)(0.01309)]", 0.01309, th_target, 5)
check("L13 Q3 outside diameter (mm)", L13, "and $d_o = 23.4$ mm", 23.4, do_req, 1)
check("L13 Q3 twist at 24 mm (deg)", L13, "twists 0.66 degrees", 0.66, math.degrees(T * ls / (G * J24)), 2)

# ------------------------------------------------ Homework 4, Problem 1
Ew, bw, hw, Fw, lw = 11000.0, 140.0, 38.0, 800.0, 2000.0
Mw = Fw * lw / 4
If, Ie = bw * hw ** 3 / 12, hw * bw ** 3 / 12
sf, se = Mw * (hw / 2) / If, Mw * (bw / 2) / Ie
yf, ye = Fw * lw ** 3 / (48 * Ew * If), Fw * lw ** 3 / (48 * Ew * Ie)
check("P1 moment (N mm)", KEY, r"= 400\,000\ \text{N mm} = 400\ \text{N m}$", 400000, Mw, 0)
check("P1 I flat (mm^4)", KEY, r"= 640\,173\ \text{mm}^4$ and", 640173, If, 0)
check("P1 stress flat (MPa)", KEY, r"= 11.9\ \text{MPa} \le 12", 11.9, sf, 1)
check("P1 sag flat (mm)", KEY, r"= 18.9\ \text{mm}$,", 18.9, yf, 1)
check("P1 limit (mm)", KEY, "against $l/360 = 5.56$ mm", 5.56, lw / 360, 2)
check("P1 over the limit (factor)", KEY, "by a factor of 3.4.", 3.4, yf / (lw / 360), 1)
check("P1 I on edge (mm^4)", KEY, r"= 8\,689\,333\ \text{mm}^4$", 8689333, Ie, 0)
check("P1 stress on edge (MPa)", KEY, r"so $\sigma = 3.22$ MPa", 3.22, se, 2)
check("P1 sag on edge (mm)", KEY, r"and $|y| = 1.39$ mm.", 1.39, ye, 2)
check("P1 stress factor", KEY, "so turning the plank on edge divides the stress by $140/38 = 3.68$ and", 3.68, sf / se, 2)
check("P1 stress factor is 140/38", KEY, "so turning the plank on edge divides the stress by $140/38 = 3.68$ and", 3.68, 140 / 38, 2)
check("P1 sag factor", KEY, "   the sag by $(140/38)^2 = 13.6$: the depth counts once more in the sag.", 13.6, yf / ye, 1)
check("P1 sag factor is (140/38)^2", KEY, "   the sag by $(140/38)^2 = 13.6$: the depth counts once more in the sag.", 13.6, (140 / 38) ** 2, 1)
check("P1 answer stress (MPa)", KEY, r"laid flat, $\sigma = 11.9$ MPa", 11.9, sf, 1)
second("P1 stress by 6M/(bh^2) (MPa)", 6 * Mw / (bw * hw ** 2), sf, 1e-9)
second("P1 sag factor is the square of the stress factor", yf / ye, (sf / se) ** 2, 1e-9)

# ------------------------------------------------ Homework 4, Problem 2
H, sp, tb2 = 1200.0, 500.0, 12.0
q0 = 1000 * g * (H / 1000) * (sp / 1000) / 1000      # N/mm at the floor
Ist = {dd: tb2 * dd ** 3 / 12 for dd in (75, 80, 90, 100)}
ytop = {dd: q0 * H ** 4 / (30 * E * Ist[dd]) for dd in Ist}
check("P2 q0 (N/m)", KEY, r"= 5886\ \text{N/m} = 5.886\ \text{N/mm}$.", 5886, q0 * 1000, 0)
check("P2 I of 75 mm bar (mm^4)", KEY, r"= 421\,875\ \text{mm}^4$:", 421875, Ist[75], 0)
check("P2 top deflection, 75 mm (mm)", KEY, r"= 4.66\ \text{mm} > 3\ \text{mm}$.", 4.66, ytop[75], 2)
check("P2 top deflection, 80 mm (mm)", KEY, "the 80 mm bar gives 3.84 mm", 3.84, ytop[80], 2)
check("P2 top deflection, 90 mm (mm)", KEY, "the 90 mm bar 2.70 mm", 2.70, ytop[90], 2)
check("P2 total force (N)", KEY, "$q_0 H/2 = 3532$ N", 3532, q0 * H / 2, 0)
check("P2 uniform bound (mm)", KEY, "= 8.74$ mm.", 8.74, (q0 / 2) * H ** 4 / (8 * E * Ist[75]), 2)
check("P2 moment at the floor in the figure note (N m)", KEY, "falling from 1413 N m at the floor", 1413,
      q0 * H ** 2 / 6 / 1000, 0)
xh = np.linspace(0, H, 24001)
Mh = q0 * (H - xh) ** 3 / (6 * H)
second("P2 top deflection by numerical integration (mm)",
       integrate_deflection(xh, Mh, E * Ist[75], "cantilever")[-1], ytop[75], 1e-5)
EIy = q0 / (24 * H) * (H ** 4 * H - (H ** 5 - 0.0) / 5)
second("P2 closed-form curve at the top equals q0 H^4/30", EIy, q0 * H ** 4 / 30, 1e-6)

# ------------------------------------------------ Homework 4, Problem 3
Ipb, Fpb, lpb = 6 * 32 ** 3 / 12, 180.0, 400.0
ytp = -Fpb * lpb ** 3 / (3 * E * Ipb)
ymp = -Fpb * 200 ** 2 * (3 * lpb - 200) / (6 * E * Ipb)
check("P3 I (mm^4)", KEY, r"= 16\,384\ \text{mm}^4$.", 16384, Ipb, 0)
check("P3 tip (mm)", KEY, r"= -1.132\ \text{mm}$.", -1.132, ytp, 3)
check("P3 midspan (mm)", KEY, r"= -0.354\ \text{mm}$.", -0.354, ymp, 3)
check("P3 ratio", KEY, "$y(l/2)/y(l) = 5/16 = 0.3125$", 0.3125, ymp / ytp, 4)
check("P3 half the tip (mm)", KEY, "half the tip deflection is 0.566 mm", 0.566, -ytp / 2, 3)
check("P3 higher than half the tip (mm)", KEY, "That is 0.212 mm higher", 0.212, -ytp / 2 + ymp, 3)

# ------------------------------------------------ Homework 4, Problem 4
Es, ls4, bs = 9000.0, 900.0, 250.0
qs, Fs = -22 * g / ls4, 6 * g
yall = ls4 / 360
S = 5 * -qs * ls4 ** 4 / 384 + Fs * ls4 ** 3 / 48
h3 = 12 * S / (bs * Es * yall)
ysh = {hh: S / (Es * bs * hh ** 3 / 12) for hh in (18, 19)}
part = {hh: (5 * -qs * ls4 ** 4 / 384) / (Es * bs * hh ** 3 / 12) for hh in (18, 19)}
Ms4 = -qs * ls4 ** 2 / 8 + Fs * ls4 / 4
check("P4 q (N/mm)", KEY, r"= -0.2398\ \text{N/mm}$ and", -0.2398, qs, 4)
check("P4 F (N)", KEY, "$F = (6)(9.81) = 58.86$ N.", 58.86, Fs, 2)
check("P4 limit (mm)", KEY, "Limit: $l/360 = 2.50$ mm.", 2.50, yall, 2)
check("P4 uniform term (1e9)", KEY, r"{(250)(9000)(2.50)} = 6277", 2.0486, (5 * -qs * ls4 ** 4 / 384) / 1e9, 4)
check("P4 point term (1e9)", KEY, r"{(250)(9000)(2.50)} = 6277", 0.8939, (Fs * ls4 ** 3 / 48) / 1e9, 4)
check("P4 h cubed as written (mm^3)", KEY, r"= 6277\ \text{mm}^3$,", 6277, 12 * (2.0486e9 + 0.8939e9) / (250 * 9000 * 2.50), 0)
check("P4 h cubed (mm^3)", KEY, r"= 6277\ \text{mm}^3$,", 6277, h3, 0)
check("P4 h minimum (mm)", KEY, "so $h = 18.45$ mm.", 18.45, h3 ** (1 / 3), 2)
check("P4 sag at 19 mm (mm)", KEY, "which sags 2.29 mm.", 2.29, ysh[19], 2)
check("P4 I at 18 mm (mm^4)", KEY, r"= 121\,500\ \text{mm}^4$, so", 121500, bs * 18 ** 3 / 12, 0)
check("P4 sag at 18 mm (mm)", KEY, r"= 1.87 + 0.82 = 2.69\ \text{mm}", 2.69, ysh[18], 2)
check("P4 books part at 18 mm (mm)", KEY, r"= 1.87 + 0.82 = 2.69\ \text{mm}", 1.87, part[18], 2)
check("P4 speaker part at 18 mm (mm)", KEY, r"= 1.87 + 0.82 = 2.69\ \text{mm}", 0.82, ysh[18] - part[18], 2)
check("P4 18 mm too much (percent)", KEY, "2.50 mm, 7.6 percent", 7.6, 100 * (ysh[18] / yall - 1), 1)
check("P4 moment (N m)", KEY, "+ F l/4 = 37.5$ N m", 37.5, Ms4 / 1000, 1)
check("P4 stress (MPa)", KEY, r"$\sigma = 6M/(bh^2) = 2.49$ MPa", 2.49, 6 * Ms4 / (bs * 19 ** 2), 2)
check("P4 books share (percent)", KEY, "The\nbooks cause 70 percent".split("\n")[1], 70, 100 * part[19] / ysh[19], 0)
check("P4 sag share of span (percent)", KEY, "the sag found below is 0.3 percent", 0.3, 100 * ysh[18] / ls4, 1)
second("P4 19 mm passes and 18 mm fails", float(ysh[19] <= yall < ysh[18]), 1.0)

# ---------------------------------------------------------------- decks
# Numbers a presentation states that its lecture page does not.
D11, D12 = "slides/l11-deflection-pre-class.html", "slides/l12-worked-deflection-pre-class.html"
check("L11 deck gear limit (mm)", D11, "<b>0.127 mm</b> (0.005 in)", 0.127, 0.005 * 25.4, 3)
check("L11 deck tip deflection ratio, l doubled", D11, "The deflection grows 8 times", 8, 2 ** 3, 0)
second("L11 deck tip deflection ratio by the formula", (1 * 2.0 ** 3 / 3) / (1 * 1.0 ** 3 / 3), 8.0)
check("L12 deck depth 3 percent thinner: more sag (percent)", D12, "sags about 10 percent more", 10, 100 * ((1 / 0.97) ** 3 - 1), 0)
second("L12 deck 11.5 mm lies above the modulus range", float(11.5 > yac * 3.2 / 2.8), 1.0)
second("L12 deck 3 percent thinner at 2.8 GPa reaches 11.5 mm", float(yac * 3.2 / 2.8 / 0.97 ** 3 > 11.5), 1.0)
check("L12 deck 3 percent thinner at 2.8 GPa (mm)", D12, "with the low modulus that makes 11.6 mm", 11.6, yac * 3.2 / 2.8 / 0.97 ** 3, 1)
check("L12 deck reading tested above (mm)", D12, "Suppose the gauge reads 11.5 mm, outside that range", 11.5, 11.5, 1)

# ---------------------------------------------- interactive pieces (slides/week05-pieces.js)
import check_week05_pieces  # noqa: E402
check_week05_pieces.run(check, second, rows)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<30} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<30} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
