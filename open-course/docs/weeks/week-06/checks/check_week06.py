"""Recompute every number stated in Week 6 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: a numerical integration of the moment-curvature relation, a
closed-form case against the superposed parts, equilibrium about a second
point, or a scaling law. Exits non-zero on any mismatch or any text not found.

Run from anywhere:  python check_week06.py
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


L14, L15, L16 = "l14-combined-loading.md", "l15-indeterminate.md", "l16-von-mises.md"
HW, KEY = "homework-5.md", "homework-5-key.md"
E = 207000.0                                          # MPa, steel


def mohr(sx, sy, txy):
    C = (sx + sy) / 2
    R = math.hypot((sx - sy) / 2, txy)
    return C, R, C + R, C - R


def vm3(s1, s2, s3):
    return math.sqrt(((s1 - s2) ** 2 + (s2 - s3) ** 2 + (s3 - s1) ** 2) / 2)


# ------------------------------------------------ L14 Example 1, mixer shaft
d, l, a, F, T = 25.0, 150.0, 600.0, 150.0, 60000.0    # mm, mm, mm, N, N mm
I = math.pi * d ** 4 / 64
EI = E * I
M = F * a
sig = 32 * M / (math.pi * d ** 3)
tau = 16 * T / (math.pi * d ** 3)
C, R, s1, s3 = mohr(sig, 0, tau)
phi = math.degrees(math.atan2(2 * tau, sig)) / 2
yC = F * a ** 2 * (l + a) / (3 * EI)
ycant, ytilt = F * a ** 3 / (3 * EI), F * a ** 2 * l / (3 * EI)
check("Ex1 power at 240 rev/min (kW)", L14, "(1.5 kW at 240 rev/min)", 1.5, T / 1e6 * 240 * 2 * math.pi / 60, 1)
check("Ex1 R_A (N)", L14, r"$R_A = F a/l = (150)(600)/150 = 600$ N", 600, F * a / l, 0)
check("Ex1 R_B (N)", L14, r"$R_B = F(l + a)/l = (150)(750)/150 = 750$ N", 750, F * (l + a) / l, 0)
second("Ex1 bearing forces balance F", F * (l + a) / l - F * a / l, F)
check("Ex1 moment at B (N m)", L14, r"M = F a = (150)(0.600) = 90$ N m", 90, M / 1000, 0)
check("Ex1 bending stress (MPa)", L14, r"= 58.67\ \text{MPa}$ and", 58.67, sig, 2)
check("Ex1 torsional shear (MPa)", L14, r"= 19.56\ \text{MPa}$.", 19.56, tau, 2)
second("Ex1 sigma = Mc/I", M * (d / 2) / I, sig)
second("Ex1 tau = Tr/J", T * (d / 2) / (math.pi * d ** 4 / 32), tau)
check("Ex1 C (MPa)", L14, "$C = 58.67/2 = 29.34$ MPa", 29.34, C, 2)
check("Ex1 R (MPa)", L14, r"$R = \sqrt{29.34^2 + 19.56^2} = 35.26$ MPa", 35.26, R, 2)
check("Ex1 R as written (MPa)", L14, r"$R = \sqrt{29.34^2 + 19.56^2} = 35.26$ MPa", 35.26, math.hypot(29.34, 19.56), 2)
check("Ex1 sigma_1 as written: C + R (MPa)", L14, r"$R = \sqrt{29.34^2 + 19.56^2} = 35.26$ MPa, so $\sigma_1 = 64.6$ MPa,", 64.6, 29.34 + 35.26, 1)
check("Ex1 sigma_1 (MPa)", L14, r"$\sigma_1 = 64.6$ MPa,", 64.6, s1, 1)
check("Ex1 sigma_3 (MPa)", L14, r"$\sigma_2 = 0$ and $\sigma_3 = -5.9$ MPa, with", -5.9, s3, 1)
check("Ex1 tau_max (MPa)", L14, r"$\tau_{\max} = 35.3$ MPa.", 35.3, (s1 - s3) / 2, 1)
check("Ex1 phi_p (deg)", L14, r"gives $\phi_p = 16.8°$", 16.8, phi, 1)
check("Ex1 phi_p in text (deg)", L14, "16.8° from the shaft axis toward", 16.8, phi, 1)
second("Ex1 tan 2phi = T/M", math.tan(math.radians(2 * phi)), T / M, 1e-12)
check("Ex1 I (mm^4)", L14, r"$I = \pi d^4/64 = 19\,175\ \text{mm}^4$", 19175, I, 0)
check("Ex1 EI (1e9 N mm^2)", L14, r"$EI = 3.969 \times 10^9\ \text{N mm}^2$:", 3.969, EI / 1e9, 3)
check("Ex1 paddle deflection (mm)", L14, r"= 3.40\ \text{mm}$,", 3.40, yC, 2)
check("Ex1 overhang bending part (mm)", L14, "of which 2.72 mm is the overhang bending", 2.72, ycant, 2)
check("Ex1 tilt part (mm)", L14, "and 0.68 mm (20 percent) is the", 0.68, ytilt, 2)
check("Ex1 tilt share (percent)", L14, "and 0.68 mm (20 percent) is the", 20, 100 * ytilt / yC, 0)
second("Ex1 parts add to the overhang formula", ycant + ytilt, yC, 1e-12)
check("Ex1 clearance used (percent)", L14, "the paddle moves 3.40 mm, 68 percent of its", 68, 100 * yC / 5, 0)
check("Ex1 sigma_1 in result (MPa)", L14, r"**Critical result: $\sigma_1 = 64.6$ MPa and $\sigma_3 = -5.9$ MPa at the", 64.6, s1, 1)
x = np.linspace(0, l + a, 75001)                      # from bearing A (x = 0) to the paddle
Mx = np.where(x <= l, -F * a / l * x, -F * (l + a - x))
yx = integrate_deflection(x, Mx, EI, "cantilever")
yx = yx - yx[np.searchsorted(x, l)] * x / l           # rigid rotation so y = 0 at A and B
second("Ex1 paddle deflection by integration (mm)", -yx[-1], yC, 1e-5)
# Check yourself 1 and 2
check("Q1 sigma_1 unchanged (MPa)", L14, r"Their values do not change: $\sigma_1 = 64.6$ MPa and", 64.6, mohr(sig, 0, -tau)[2], 1)
d2 = 30.0
sig2, tau2 = 32 * M / (math.pi * d2 ** 3), 16 * T / (math.pi * d2 ** 3)
s12 = mohr(sig2, 0, tau2)[2]
yC2 = F * a ** 2 * (l + a) / (3 * E * math.pi * d2 ** 4 / 64)
check("Q2 sigma (MPa)", L14, r"$\sigma = 34.0$ MPa, $\tau = 11.3$ MPa, so", 34.0, sig2, 1)
check("Q2 tau (MPa)", L14, r"$\sigma = 34.0$ MPa, $\tau = 11.3$ MPa, so", 11.3, tau2, 1)
check("Q2 sigma_1 (MPa)", L14, r"= 37.4$ MPa, which is", 37.4, s12, 1)
second("Q2 sigma_1 by 1/d^3 scaling", s1 * (25 / 30) ** 3, s12, 1e-9)
check("Q2 paddle deflection (mm)", L14, r"(25/30)^4 = 1.64$ mm, a third of", 1.64, yC2, 2)
second("Q2 deflection by 1/d^4 scaling", yC * (25 / 30) ** 4, yC2, 1e-12)

# ------------------------------------------------ L14 Example 2, lathe bar between centers
Fl, Ll, b = 300.0, 400.0, 100.0
al = Ll - b
ytool = Fl * al ** 2 * b ** 2 / (3 * EI * Ll)
ymid = Fl * Ll ** 3 / (48 * EI)
check("Ex2 deflection under tool (mm)", L14, r"= 0.0567\ \text{mm}$.", 0.0567, ytool, 4)
check("Ex2 diameter error at tool (mm)", L14, "$2(0.0567) = 0.113$ mm.", 0.113, 2 * ytool, 3)
check("Ex2 midspan deflection (mm)", L14, r"= 2(0.1008) = 0.202\ \text{mm}$.", 0.1008, ymid, 4)
check("Ex2 largest error (mm)", L14, r"= 2(0.1008) = 0.202\ \text{mm}$.", 0.202, 2 * ymid, 3)
check("Ex2 result at tool (mm)", L14, "4. **Critical result: 0.113 mm oversize at the tool, and 0.202 mm at", 0.113, 2 * ytool, 3)
xs = np.linspace(0, Ll, 40001)
Ms = np.where(xs <= al, Fl * b / Ll * xs, Fl * al / Ll * (Ll - xs))   # sagging-positive magnitude
ys = integrate_deflection(xs, Ms, EI, "simple")
second("Ex2 tool deflection by integration (mm)", abs(ys[30000]), ytool, 1e-6)
err = [2 * Fl * xa ** 2 * (Ll - xa) ** 2 / (3 * EI * Ll) for xa in np.linspace(1, Ll - 1, 3999)]
second("Ex2 largest error over the travel (mm)", max(err), 2 * ymid, 1e-6)
xmax = math.sqrt((Ll ** 2 - b ** 2) / 3)
ymax = Fl * b * (Ll ** 2 - b ** 2) ** 1.5 / (9 * math.sqrt(3) * EI * Ll)
check("Q3 location of largest deflection (mm)", L14, "= 223.6$ mm from the headstock center, and", 223.6, xmax, 1)
check("Q3 largest deflection (mm)", L14, r"(9\sqrt{3}\,EIl) = 0.0704$ mm. It does", 0.0704, ymax, 4)
second("Q3 largest deflection by integration (mm)", abs(ys).max(), ymax, 1e-6)
second("Q3 its location by integration (mm)", xs[abs(ys).argmax()], xmax, 0.05)

# ------------------------------------------------ L15 Example 1, shaft held at both bearings
d, L, dT, alpha, kh = 40.0, 400.0, 30.0, 12e-6, 100000.0
A = math.pi * d ** 2 / 4
ks = A * E / L
dfree = alpha * dT * L
Frig = A * E * alpha * dT
Fh = dfree / (1 / ks + 1 / kh)
check("L15 Ex1 free growth (mm)", L15, r"= (12 \times 10^{-6})(30)(400) = 0.144$ mm.", 0.144, dfree, 3)
check("L15 Ex1 rigid stress (MPa)", L15, r"= -(207\,000)(12 \times 10^{-6})(30) = -74.5$ MPa,", -74.5, -E * alpha * dT, 1)
check("L15 Ex1 area (mm^2)", L15, r"$A = \pi d^2/4 = 1257\ \text{mm}^2$", 1257, A, 0)
check("L15 Ex1 rigid force (kN)", L15, r"$F = 74.5 \times 1257 = 93.6$ kN.", 93.6, Frig / 1000, 1)
check("L15 Ex1 shaft stiffness (kN/mm)", L15, r"$k_s = AE/l = (1257)(207\,000)/400 = 650$ kN/mm, so", 650, ks / 1000, 0)
check("L15 Ex1 force, real housing (N)", L15, r"= 12\,480\ \text{N} = 12.5\ \text{kN}$", 12480, Fh, -1)
check("L15 Ex1 force, real housing (kN)", L15, r"= 12\,480\ \text{N} = 12.5\ \text{kN}$", 12.5, Fh / 1000, 1)
check("L15 Ex1 stress, real housing (MPa)", L15, r"$\sigma = -12\,480/1257 = -9.93$ MPa.", -9.93, -Fh / A, 2)
check("L15 Ex1 housing stretch (mm)", L15, "the housing stretches $F/k_h = 0.125$ mm and the", 0.125, Fh / kh, 3)
check("L15 Ex1 shaft squeeze (mm)", L15, "shaft is squeezed back $F/k_s = 0.019$ mm, which add to 0.144 mm.", 0.019, Fh / ks, 3)
second("L15 Ex1 stretch + squeeze = free growth", Fh / kh + Fh / ks, dfree, 1e-12)
check("L15 Ex1 result thrust (kN)", L15, "6. **Critical result: 12.5 kN of thrust on each bearing and $-9.9$ MPa in", 12.5, Fh / 1000, 1)
check("L15 Ex1 result stress (MPa)", L15, "6. **Critical result: 12.5 kN of thrust on each bearing and $-9.9$ MPa in", -9.9, -Fh / A, 1)
check("L15 Ex1 rigid thrust in check (kN)", L15, "the rigid-housing 93.6 kN, and because", 93.6, Frig / 1000, 1)
Fh2 = dfree / (1 / ks + 1 / 200000.0)
check("L15 Ex1 doubled housing stiffness (kN)", L15, "thrust to 22.0 kN, so the estimate", 22.0, Fh2 / 1000, 1)
check("L15 Q1 thrust (kN)", L15, r"200\,000) = 22.0$ kN. Against", 22.0, Fh2 / 1000, 1)
# second way: solve the compatibility by bisection on the shaft's shortening
lo, hi = 0.0, dfree
for _ in range(200):
    mid = (lo + hi) / 2
    if ks * mid > kh * (dfree - mid):
        hi = mid
    else:
        lo = mid
second("L15 Ex1 force by bisection on compatibility (N)", ks * lo, Fh, 1e-6)

# ------------------------------------------------ L15 Example 2, chuck and tailstock
l2, a2, F2 = 400.0, 200.0, 300.0
ytipF = F2 * a2 ** 2 * (3 * l2 - a2) / (6 * EI)
flex = l2 ** 3 / (3 * EI)
Rt = ytipF / flex
yF = F2 * a2 ** 3 / (3 * EI)
yR = Rt * a2 ** 2 * (3 * l2 - a2) / (6 * EI)
ycent = F2 * l2 ** 3 / (48 * EI)
check("L15 Ex2 free-end movement (mm)", L15, r"= 0.5039\ \text{mm}$.", 0.5039, ytipF, 4)
check("L15 Ex2 flexibility (1e-3 mm/N)", L15, r"$5.375 \times 10^{-3}$ mm per newton.", 5.375, flex * 1000, 3)
check("L15 Ex2 tailstock force (N)", L15, r"$R_B = 0.5039/(5.375 \times 10^{-3}) = 93.75$ N, which is $5F/16$.", 93.75, Rt, 2)
check("L15 Ex2 tailstock force as written (N)", L15, r"$R_B = 0.5039/(5.375 \times 10^{-3}) = 93.75$ N, which is $5F/16$.", 93.75, 0.5039 / 5.375e-3, 2)
second("L15 Ex2 R = 5F/16", Rt, 5 * F2 / 16, 1e-9)
check("L15 Ex2 chuck force (N)", L15, "$R_A = F - R_B = 206.25$ N and a moment", 206.25, F2 - Rt, 2)
check("L15 Ex2 chuck moment (N mm)", L15, r"$M_A = F a - R_B l = 60\,000 - 37\,500 = 22\,500$ N mm, or 22.5 N m.", 22500, F2 * a2 - Rt * l2, 0)
second("L15 Ex2 chuck moment = 3Fl/16", F2 * a2 - Rt * l2, 3 * F2 * l2 / 16, 1e-6)
check("L15 Ex2 cantilever at tool (mm)", L15, "Under the tool, the cantilever moves $F a^3/(3EI) = 0.2016$ mm under $F$,", 0.2016, yF, 4)
check("L15 Ex2 pull-back at tool (mm)", L15, r"$R_B a^2 (3l - a)/(6EI) = 0.1575$ mm, so the net movement is", 0.1575, yR, 4)
check("L15 Ex2 net at tool (mm)", L15, "$0.2016 - 0.1575 = 0.0441$ mm.", 0.0441, yF - yR, 4)
second("L15 Ex2 net = 7Fl^3/(768EI)", yF - yR, 7 * F2 * l2 ** 3 / (768 * EI), 1e-12)
check("L15 Ex2 result tailstock (N)", L15, "7. **Critical result: the tailstock center carries 93.75 N, and the bar moves", 93.75, Rt, 2)
check("L15 Ex2 ratio to centers", L15, "0.044 mm under the tool, 0.44 times the 0.101 mm between centers and less", 0.44, (yF - yR) / ycent, 2)
check("L15 Ex2 centers (mm)", L15, "0.044 mm under the tool, 0.44 times the 0.101 mm between centers and less", 0.101, ycent, 3)
second("L15 Ex2 chuck only is under a quarter... ratio", (yF - yR) / yF, 0.21875, 1e-9)
check("L15 Ex2 diameter error (mm)", L15, "movements are the diameter errors at midspan: 0.088 mm with the chuck and", 0.088, 2 * (yF - yR), 3)
check("L15 Ex2 diameter error between centers (mm)", L15, "tailstock, against 0.202 mm between centers and 0.403 mm in the chuck", 0.202, 2 * ycent, 3)
check("L15 Ex2 diameter error chuck alone (mm)", L15, "tailstock, against 0.202 mm between centers and 0.403 mm in the chuck", 0.403, 2 * yF, 3)
# numerical second way: fixed at 0, R at l, F at a
xc = np.linspace(0, l2, 40001)
Mc = -F2 * np.clip(a2 - xc, 0, None) + Rt * (l2 - xc)
yc = integrate_deflection(xc, Mc, EI, "cantilever")
second("L15 Ex2 tailstock end does not move (mm)", yc[-1], 0.0, 1e-6)
second("L15 Ex2 tool movement by integration (mm)", -yc[20000], yF - yR, 1e-6)

# ------------------------------------------------ L16 Example 1, mixer shaft against yield
Sy = 370.0
vm = math.sqrt(sig ** 2 + 3 * tau ** 2)
check("L16 Ex1 sigma' from components (MPa)", L16, r"$\sigma' = \sqrt{58.67^2 + 3(19.56)^2} = 67.75$ MPa.", 67.75, vm, 2)
check("L16 Ex1 sigma' as written (MPa)", L16, r"$\sigma' = \sqrt{58.67^2 + 3(19.56)^2} = 67.75$ MPa.", 67.75, math.sqrt(58.67**2 + 3 * 19.56**2), 2)
check("L16 Ex1 sigma' from principal (MPa)", L16, r"(-5.9)^2} = 67.7$ MPa.", 67.7, math.sqrt(s1 ** 2 - s1 * s3 + s3 ** 2), 1)
second("L16 Ex1 sigma' from three principal stresses", vm3(s1, 0, s3), vm, 1e-9)
check("L16 Ex1 n", L16, r"$n = S_y/\sigma' = 370/67.75 = 5.46$.", 5.46, Sy / vm, 2)
check("L16 Ex1 n as written", L16, r"$n = S_y/\sigma' = 370/67.75 = 5.46$.", 5.46, 370 / 67.75, 2)
check("L16 Ex1 n by sigma_1 alone", L16, "Comparing $\\sigma_1$ alone with $S_y$ would give $370/64.6 = 5.73$, 4.9", 5.73, Sy / s1, 2)
check("L16 Ex1 percent high", L16, "Comparing $\\sigma_1$ alone with $S_y$ would give $370/64.6 = 5.73$, 4.9", 4.9, 100 * (vm / s1 - 1), 1)
check("L16 Ex1 result n", L16, r"4. **Critical result: $\sigma' = 67.7$ MPa and $n = 5.5$ against yielding.**", 5.5, Sy / vm, 1)
# ------------------------------------------------ L16 Example 2, excavator cylinder
p, ri, ro, Sy2 = 25.0, 40.0, 50.0, 450.0
st = p * (ro ** 2 + ri ** 2) / (ro ** 2 - ri ** 2)
sr = -p
sl = p * ri ** 2 / (ro ** 2 - ri ** 2)
vmc = vm3(st, sl, sr)
vmp = math.sqrt(st ** 2 - st * sl + sl ** 2)
sav = (st + sr + sl) / 3
check("L16 Ex2 sigma_t (MPa)", L16, r"= 25\,\dfrac{4100}{900} = 113.9$ MPa,", 113.9, st, 1)
check("L16 Ex2 sigma_l (MPa)", L16, r"$\sigma_l = 25\,\dfrac{40^2}{900} = 44.4$ MPa.", 44.4, sl, 1)
check("L16 Ex2 sigma' (MPa)", L16, r"{2}} = 120.3$ MPa.", 120.3, vmc, 1)
check("L16 Ex2 n", L16, "4. $n = 450/120.3 = 3.74$.", 3.74, Sy2 / vmc, 2)
check("L16 Ex2 hydrostatic part (MPa)", L16, r"$(\sigma_1 + \sigma_2 + \sigma_3)/3 = 44.4$ MPa; what remains is", 44.4, sav, 1)
check("L16 Ex2 deviator (MPa)", L16, r"$+69.44$, $0$ and $-69.44$ MPa, a pure shear of 69.44 MPa, for which", 69.44, st - sav, 2)
second("L16 Ex2 deviator middle value is zero", sl - sav, 0.0, 1e-9)
check("L16 Ex2 sigma' from the deviator (MPa)", L16, r"$\sigma' = \sqrt{3}\,(69.44) = 120.3$ MPa.", 120.3, math.sqrt(3) * (st - sav), 1)
check("L16 Ex2 sigma' from the deviator as written (MPa)", L16, r"$\sigma' = \sqrt{3}\,(69.44) = 120.3$ MPa.", 120.3, math.sqrt(3) * 69.44, 1)
check("L16 Ex2 plane-stress sigma' (MPa)", L16, r"= 99.4$ MPa, 17 percent", 99.4, vmp, 1)
check("L16 Ex2 plane-stress low (percent)", L16, r"= 99.4$ MPa, 17 percent", 17, 100 * (1 - vmp / vmc), 0)
check("L16 Ex2 plane-stress n", L16, "low, and $n = 4.53$.", 4.53, Sy2 / vmp, 2)
check("L16 Ex2 result n", L16, r"7. **Critical result: $\sigma' = 120.3$ MPa at the bore and $n = 3.7$.**", 3.7, Sy2 / vmc, 1)
check("L16 Ex2 plane-stress n rounded", L16, "Dropping the radial stress would report $n = 4.5$, 21 percent too high,", 4.5, Sy2 / vmp, 1)
check("L16 Ex2 percent too high", L16, "Dropping the radial stress would report $n = 4.5$, 21 percent too high,", 21, 100 * (vmc / vmp - 1), 0)
check("L16 Ex2 average hoop (MPa)", L16, r"averages $p\, r_i/t = (25)(40)/10 = 100$ MPa across the wall, and the Lamé", 100, p * ri / (ro - ri), 0)
st_out = 2 * p * ri ** 2 / (ro ** 2 - ri ** 2)
check("L16 Ex2 hoop at outside (MPa)", L16, "values run from 113.9 MPa at the bore to 88.9 MPa at the outside, around that", 88.9, st_out, 1)
check("L16 Ex2 von Mises at outside (MPa), alt text", L16, "120.3 MPa at the bore falling to 77.0 MPa at the outside", 77.0, vm3(st_out, sl, 0.0), 1)
rr = np.linspace(ri, ro, 100001)
st_r = p * ri ** 2 * (1 + ro ** 2 / rr ** 2) / (ro ** 2 - ri ** 2)
second("L16 Ex2 hoop stress averages p ri/t (equilibrium)", np.trapezoid(st_r, rr) / (ro - ri), p * ri / (ro - ri), 1e-6)
# Check yourself
pdeep = 1025 * 9.81 * 11000 / 1e6
check("L16 Q1 pressure (MPa)", L16, r"$\sigma_1 = \sigma_2 = \sigma_3 = -110.6$ MPa (from", -110.6, -pdeep, 1)
second("L16 Q1 hydrostatic sigma' is zero", vm3(-pdeep, -pdeep, -pdeep), 0.0)
check("L16 Q2 shear yield (MPa)", L16, r"$\tau = S_y/\sqrt{3} = 370/\sqrt{3} = 214$ MPa, which is $0.577\,S_y$.", 214, Sy / math.sqrt(3), 0)
check("L16 Q3 pressure for n = 2 (MPa)", L16, r"$p = 25 \times 3.74/2 = 46.8$ MPa. A relief valve", 46.8, p * (Sy2 / vmc) / 2, 1)
second("L16 Q3 sigma' at 46.8 MPa gives n = 2", Sy2 / (vmc * (p * (Sy2 / vmc) / 2) / p), 2.0, 1e-12)

# ------------------------------------------------ Homework 5 key, Problem 1
Ap = math.pi * (50 ** 2 - 42 ** 2) / 4
Fp, ap, bp = 12000.0, 800.0, 1600.0
Rtop, Rbot = Fp * bp / (ap + bp), Fp * ap / (ap + bp)
check("P1 R_t (kN)", KEY, "$R_t = F b/(a + b) = (12)(1.6)/2.4 = 8$ kN and", 8, Rtop / 1000, 0)
check("P1 R_b (kN)", KEY, "$R_b = F a/(a + b) = 4$ kN.", 4, Rbot / 1000, 0)
check("P1 area (mm^2)", KEY, r"(50^2 - 42^2) = 578.1\ \text{mm}^2$.", 578.1, Ap, 1)
check("P1 upper stress (MPa)", KEY, r"above the bracket $\sigma = 8000/578.1 = +13.8$ MPa (tension), and", 13.8, Rtop / Ap, 1)
check("P1 lower stress (MPa)", KEY, r"below it $\sigma = -4000/578.1 = -6.9$ MPa (compression).", -6.9, -Rbot / Ap, 1)
check("P1 answer upper (MPa)", KEY, r"$\sigma = +13.8$ MPa**; below it, **4 kN in compression, $\sigma = -6.9$ MPa**.", 13.8, Rtop / Ap, 1)
check("P1 bracket movement (mm)", KEY, r"(578.1)(207\,000)] = 0.0535$ mm", 0.0535, Rtop * ap / (Ap * E), 4)
second("P1 compatibility: both parts give the same movement", Rbot * bp / (Ap * E), Rtop * ap / (Ap * E), 1e-12)
second("P1 share by stiffness (upper part)", (Ap * E / ap) / (Ap * E / ap + Ap * E / bp), 2 / 3, 1e-12)
# Problem 2
d, Mf, Tf, Syf = 30.0, 2000.0 * 400 / 4, 80000.0, 370.0
sf, tf = 32 * Mf / (math.pi * d ** 3), 16 * Tf / (math.pi * d ** 3)
vmf = math.sqrt(sf ** 2 + 3 * tf ** 2)
_, _, sAf, sBf = mohr(sf, 0, tf)
check("P2 moment (N mm)", KEY, r"$M = F l/4 = (2000)(400)/4 = 200\,000$ N mm $= 200$ N m, and zero", 200000, Mf, 0)
check("P2 sigma (MPa)", KEY, r"{\pi(30)^3} = 75.5$ MPa and", 75.5, sf, 1)
check("P2 tau (MPa)", KEY, r"{\pi(30)^3} = 15.1$ MPa.", 15.1, tf, 1)
check("P2 sigma' (MPa)", KEY, r"= \sqrt{75.5^2 + 3(15.1)^2} = 79.9$ MPa,", 79.9, vmf, 1)
check("P2 n", KEY, "and $n = 370/79.9 = 4.63$.", 4.63, Syf / vmf, 2)
check("P2 answer n", KEY, "**Answer:** $n = 4.63$ against yielding. The critical section is **at the", 4.63, Syf / vmf, 2)
check("P2 sigma_A (MPa)", KEY, r"$\sigma_A = 78.4$ and $\sigma_B = -2.9$ MPa, and", 78.4, sAf, 1)
check("P2 sigma_B (MPa)", KEY, r"$\sigma_A = 78.4$ and $\sigma_B = -2.9$ MPa, and", -2.9, sBf, 1)
second("P2 sigma' from principal stresses", math.sqrt(sAf ** 2 - sAf * sBf + sBf ** 2), vmf, 1e-9)
check("P2 torque adds (percent)", KEY, "only 6 percent to $\\sigma'$ here; bending dominates, as it usually does on a", 6, 100 * (vmf / sf - 1), 0)
second("P2 other side of the pulley is less critical", sf < vmf, True)
second("P2 bearing B is less critical", math.sqrt(3) * tf < vmf, True)
# Problem 3
Ir = math.pi * (25 ** 4 - 22 ** 4) / 64
qr, lr = 0.1, 1200.0
Mb = qr * lr ** 2 / 8
y5 = 5 * qr * lr ** 4 / (384 * E * Ir)
Rm = y5 / (lr ** 3 / (48 * E * Ir))
Re = (qr * lr - Rm) / 2
MB = Re * 600 - qr * 600 ** 2 / 2
x0 = Re / qr
Mpos = Re * x0 - qr * x0 ** 2 / 2
check("P3 I (mm^4)", KEY, r"(25^4 - 22^4) = 7676\ \text{mm}^4$, $c = 12.5$ mm. Total", 7676, Ir, 0)
check("P3 load (N)", KEY, r"load $|q|\,l = (0.1)(1200) = 120$ N.", 120, qr * lr, 0)
check("P3 moment before (N mm)", KEY, r"$M_{\max} = |q|\,l^2/8 = (0.1)(1200)^2/8 = 18\,000$ N mm, so", 18000, Mb, 0)
check("P3 stress before (MPa)", KEY, r"$\sigma = (18\,000)(12.5)/7676 = 29.3$ MPa.", 29.3, Mb * 12.5 / Ir, 1)
check("P3 sag before (mm)", KEY, r"$\dfrac{5|q|\,l^4}{384EI}$ (1.70 mm). The bracket force $R_B$ pushes midspan", 1.70, y5, 2)
check("P3 middle force (N)", KEY, r"\dfrac{5}{8}|q|\,l = 75$ N.", 75, Rm, 0)
second("P3 R = 5ql/8", Rm, 5 * qr * lr / 8, 1e-9)
check("P3 end brackets (N)", KEY, "4. End brackets: $R_A = R_C = (120 - 75)/2 = 22.5$ N.", 22.5, Re, 1)
check("P3 moment over middle (N mm)", KEY, r"$M = (22.5)(600) - (0.1)(600)^2/2 = -4500$ N mm $= -4.50$ N m; in each", -4500, MB, 0)
check("P3 location of span peak (mm)", KEY, "span the moment peaks where the shear is zero, $22.5/0.1 = 225$ mm from the", 225, x0, 0)
check("P3 span peak (N m)", KEY, "end, at $+2.53$ N m. The largest is the $-4.50$ N m.", 2.53, Mpos / 1000, 2)
check("P3 stress after (MPa)", KEY, r"6. After: $\sigma = (4500)(12.5)/7676 = 7.33$ MPa; factor $18.0/4.50 = 4.0$.", 7.33, abs(MB) * 12.5 / Ir, 2)
check("P3 factor", KEY, r"6. After: $\sigma = (4500)(12.5)/7676 = 7.33$ MPa; factor $18.0/4.50 = 4.0$.", 4.0, Mb / abs(MB), 1)
check("P3 answer share (percent)", KEY, "**Answer:** the middle bracket carries **75 N, 62.5 percent** of the 120 N of", 62.5, 100 * Rm / (qr * lr), 1)
xr = np.linspace(0, lr, 120001)
Mr = Re * xr - qr * xr ** 2 / 2 + Rm * np.clip(xr - 600, 0, None)
yr = integrate_deflection(xr, Mr, E * Ir, "simple")
second("P3 rod does not move at the middle bracket (mm)", yr[60000], 0.0, 1e-6)
second("P3 largest moment magnitude by sampling (N mm)", abs(Mr).max(), abs(MB), 1e-6)
# Problem 4
qj, lj, Ew = 1.5, 1600.0, 11000.0
Ij = 38 * 140 ** 3 / 12
Rp = (qj * lj ** 4 / (8 * Ew * Ij)) / (lj ** 3 / (3 * Ew * Ij))
Rw = qj * lj - Rp
Mw = Rp * lj - qj * lj ** 2 / 2
xp = Rp / qj
Mp = Rp * xp - qj * xp ** 2 / 2
sj = abs(Mw) * 70 / Ij
Mcant = qj * lj ** 2 / 2
check("P4 post force (N)", KEY, r"\dfrac{3}{8}(1.5)(1600) = 900$ N at", 900, Rp, 0)
second("P4 R = 3ql/8", Rp, 3 * qj * lj / 8, 1e-9)
check("P4 trunk force (N)", KEY, "2. Statics: the trunk carries $R_A = (1.5)(1600) - 900 = 1500$ N and a moment", 1500, Rw, 0)
check("P4 trunk moment (N mm)", KEY, r"(1.5)(1600)^2/2 = -480\,000$ N mm", -480000, Mw, 0)
check("P4 span peak location (mm)", KEY, "3. In the span the moment peaks where the shear is zero, $900/1.5 = 600$ mm", 600, xp, 0)
check("P4 span peak (N m)", KEY, r"from the post: $M = (900)(600) - (1.5)(600)^2/2 = +270$ N m, smaller than", 270, Mp / 1000, 0)
check("P4 I (mm^4)", KEY, r"$I = (38)(140)^3/12 = 8\,689\,333\ \text{mm}^4$, $c = 70$ mm, so at the trunk", 8689333, Ij, 0)
check("P4 stress with post (MPa)", KEY, r"$\sigma = (480\,000)(70)/8\,689\,333 = 3.87$ MPa $\le 12$ MPa.", 3.87, sj, 2)
check("P4 cantilever moment (N mm)", KEY, r"$M = |q|\,l^2/2 = (1.5)(1600)^2/2 = 1\,920\,000$ N mm, so", 1920000, Mcant, 0)
check("P4 stress without post (MPa)", KEY, r"$\sigma = (1\,920\,000)(70)/8\,689\,333 = 15.5$ MPa $> 12$ MPa.", 15.5, Mcant * 70 / Ij, 1)
check("P4 answer percent of allowable", KEY, "trunk, 32 percent of the 12 MPa allowable: **within it**. Without the post the", 32, 100 * sj / 12, 0)
check("P4 answer percent over", KEY, "joist is a cantilever with **15.5 MPa** at the trunk, 29 percent over the", 29, 100 * (Mcant * 70 / Ij / 12 - 1), 0)
check("P4 cantilever tip (mm)", KEY, r"$|q|\, l^4/(8EI) = 12.9$ mm, while the propped joist sags at most 0.56 mm,", 12.9, qj * lj ** 4 / (8 * Ew * Ij), 1)
xj = np.linspace(0, lj, 160001)
Mj = Mw + Rw * xj - qj * xj ** 2 / 2
yj = integrate_deflection(xj, Mj, Ew * Ij, "cantilever")
second("P4 joist does not move at the post (mm)", yj[-1], 0.0, 1e-6)
check("P4 largest sag with post (mm)", KEY, r"$|q|\, l^4/(8EI) = 12.9$ mm, while the propped joist sags at most 0.56 mm,", 0.56, -yj.min(), 2)
check("P4 its distance from the post (mm)", KEY, "674 mm from the post.", 674, lj - xj[yj.argmin()], 0)
second("P4 reactions add to the load", Rw + Rp, qj * lj, 1e-9)

# ------------------------------------------------ Homework 5 statement values
check("HW P1 span (m)", HW, "A steel tube post, 50 mm outside diameter with a 4 mm wall, stands 2.4 m tall", 2.4, (ap + bp) / 1000, 1)
check("HW P2 bearing spacing (mm)", HW, "diameter, runs in bearings A and B, 400 mm apart, which act as simple", 400, 400, 0)
check("HW P3 rod length (m)", HW, "A closet rod is a steel tube, 25 mm outside diameter with a 1.5 mm wall, 1.2 m", 1.2, lr / 1000, 1)
check("HW P4 span (m)", HW, "set on edge. It spans 1.6 m: one end is bolted between steel plates fixed to", 1.6, lj / 1000, 1)

# ---------------------------------------------- interactive pieces (slides/week06-pieces.js)
import check_week06_pieces  # noqa: E402
check_week06_pieces.run(check, second, rows)

w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<30} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<30} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
