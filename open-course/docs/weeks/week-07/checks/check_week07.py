"""Recompute every number stated in Week 7 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: a numerical integration of the moment-curvature relation, a
closed-form case against the superposed parts, equilibrium about a second
point, or a scaling law. Exits non-zero on any mismatch or any text not found.

Run from anywhere:  python check_week07.py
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


L17, L18, L19 = "l17-ductile-failure.md", "l18-brittle-failure.md", "l19-choosing-a-theory.md"
HW, KEY = "homework-6.md", "homework-6-key.md"
SUT, SUC = 214.0, 752.0                               # class 30 gray iron, MPa


def mohr(sx, sy, txy):
    C = (sx + sy) / 2
    R = math.hypot((sx - sy) / 2, txy)
    return C, R, C + R, C - R


def vm(a, b, c=0.0):
    return math.sqrt(((a - b) ** 2 + (b - c) ** 2 + (c - a) ** 2) / 2)


def mss_n(Sy, a, b):
    """MSS factor for in-plane principal stresses a >= b with the third zero."""
    s = sorted([a, b, 0.0])
    return Sy / (s[2] - s[0])


def bcm(sA, sB, Sut=SUT, Suc=SUC):
    if sA >= 0 and sB >= 0:
        return Sut / sA
    if sA <= 0 and sB <= 0:
        return -Suc / sB
    return 1 / (sA / Sut - sB / Suc)


def mm(sA, sB, Sut=SUT, Suc=SUC):
    if sA >= 0 and sB >= 0:
        return Sut / sA
    if sA <= 0 and sB <= 0:
        return -Suc / sB
    if sB >= -sA:
        return Sut / sA
    return 1 / ((Suc - Sut) * sA / (Suc * Sut) - sB / Suc)


def boundary_n(theory, sA, sB):
    """Second way: scale the stress state along its load line until it meets
    the failure boundary, found by bisection on a membership test."""
    def inside(k):
        a, b = k * sA, k * sB
        return theory(a, b) > 1.0 if (a or b) else True
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if inside(mid):
            lo = mid
        else:
            hi = mid
    return lo


# ------------------------------------------------ L17 Example 1, air receiver
p, di, t, Sy = 1.2, 400.0, 3.0, 260.0
st, sl = p * di / (2 * t), p * di / (4 * t)
vm1 = vm(st, sl, 0)
check("L17 Ex1 hoop (MPa)", L17, r"{2(3)} = 80$ MPa and", 80, st, 0)
check("L17 Ex1 axial (MPa)", L17, r"$\sigma_l = \dfrac{p\, d_i}{4t} = 40$ MPa; on the outside surface the", 40, sl, 0)
check("L17 Ex1 t/r (percent)", L17, "**Assumptions.** The wall is thin: $t$ is 1.5 percent of the radius. The", 1.5, 100 * t / (di / 2), 1)
check("L17 Ex1 in-plane radius (MPa)", L17, "3. The circle through $\\sigma_t$ and $\\sigma_l$ has a radius of only 20 MPa,", 20, (st - sl) / 2, 0)
check("L17 Ex1 largest shear (MPa)", L17, r"but the largest shear stress is $(\sigma_1 - \sigma_3)/2 = 40$ MPa, on", 40, st / 2, 0)
check("L17 Ex1 MSS n", L17, r"{\sigma_1 - \sigma_3} = \dfrac{260}{80} = 3.25$.", 3.25, Sy / st, 2)
second("L17 Ex1 MSS by the plane-stress case table", mss_n(Sy, st, sl), Sy / st)
check("L17 Ex1 von Mises (MPa)", L17, r"5. DE: $\sigma' = \sqrt{80^2 - (80)(40) + 40^2} = 69.3$ MPa, so", 69.3, vm1, 1)
check("L17 Ex1 DE n", L17, "   $n = 260/69.3 = 3.75$.", 3.75, Sy / vm1, 2)
check("L17 Ex1 DE higher (percent)", L17, "6. **Critical result: $n = 3.25$ by MSS and 3.75 by DE.** DE's factor is 15", 15, 100 * (st / vm1 - 1), 0)
second("L17 Ex1 ratio equals the pure-shear ratio 2/sqrt(3)", st / vm1, 2 / math.sqrt(3), 1e-12)
check("L17 Ex1 wrong in-plane n", L17, "   reported $n = 6.5$, twice the true value.", 6.5, Sy / (st - sl), 1)
check("L17 Ex1 inside surface sigma1 - sigma3 (MPa)", L17, "which raises $\\sigma_1 - \\sigma_3$ to 81.2 MPa and lowers the MSS factor to", 81.2, st + p, 1)
check("L17 Ex1 inside surface n", L17, "3.20, a 1.5 percent change, the size of the thin-wall approximation itself.", 3.20, Sy / (st + p), 2)
check("L17 Ex1 inside change (percent)", L17, "3.20, a 1.5 percent change, the size of the thin-wall approximation itself.", 1.5, 100 * (1 - st / (st + p)), 1)
# ------------------------------------------------ L17 Example 2, torsion bar
d, T, Sy2 = 12.0, 60000.0, 1100.0
tau = 16 * T / (math.pi * d ** 3)
check("L17 Ex2 tau (MPa)", L17, r"{\pi (12)^3} = 176.8$ MPa.", 176.8, tau, 1)
check("L17 Ex2 MSS denominator (MPa)", L17, r"= \dfrac{1100}{353.7} = 3.11$.", 353.7, 2 * tau, 1)
check("L17 Ex2 MSS n", L17, r"= \dfrac{1100}{353.7} = 3.11$.", 3.11, Sy2 / (2 * tau), 2)
check("L17 Ex2 DE sigma' (MPa)", L17, r"4. DE: $\sigma' = \sqrt{3}\,\tau = 306.3$ MPa, so $n = 1100/306.3 = 3.59$.", 306.3, math.sqrt(3) * tau, 1)
check("L17 Ex2 DE n", L17, r"4. DE: $\sigma' = \sqrt{3}\,\tau = 306.3$ MPa, so $n = 1100/306.3 = 3.59$.", 3.59, Sy2 / (math.sqrt(3) * tau), 2)
second("L17 Ex2 DE n from three principal stresses", Sy2 / vm(tau, 0, -tau), Sy2 / (math.sqrt(3) * tau), 1e-9)
check("L17 Ex2 percent apart", L17, "5. **Critical result: $n = 3.11$ by MSS and 3.59 by DE, 15 percent apart.**", 15, 100 * (2 / math.sqrt(3) - 1), 0)
check("L17 Ex2 MSS lower (percent)", L17, "for a bar sized by DE, MSS reports a factor 13 percent lower.", 13, 100 * (1 - math.sqrt(3) / 2), 0)
check("L17 Ex2 MSS shear yield (MPa)", L17, "$0.5(1100) = 550$ MPa and $550/176.8 = 3.11$; DE $0.577(1100) = 635$ MPa and", 550, 0.5 * Sy2, 0)
check("L17 Ex2 DE shear yield (MPa)", L17, "$0.5(1100) = 550$ MPa and $550/176.8 = 3.11$; DE $0.577(1100) = 635$ MPa and", 635, 0.577 * Sy2, 0)
check("L17 Ex2 DE n by shear yield", L17, "$635/176.8 = 3.59$.", 3.59, 0.577 * Sy2 / tau, 2)
check("L17 Q1 wrong n", L17, r"$n = 260/(2 \times 20) = 6.5$, twice the true 3.25. The zero third", 6.5, Sy / (2 * (st - sl) / 2), 1)
check("L17 Q2 pure-shear DE sigma' (MPa)", L17, r"MSS $300/200 = 1.50$ and DE $\sigma' = 173.2$ MPa, so 1.73.", 173.2, vm(100, -100), 1)
check("L17 Q2 pure-shear DE n", L17, r"MSS $300/200 = 1.50$ and DE $\sigma' = 173.2$ MPa, so 1.73.", 1.73, 300 / vm(100, -100), 2)
check("L17 Q2 pure-shear MSS n", L17, r"MSS $300/200 = 1.50$ and DE $\sigma' = 173.2$ MPa, so 1.73.", 1.50, mss_n(300, 100, -100), 2)
check("L17 Q2 equal biaxial", L17, "Equal biaxial tension: MSS $300/100 = 3.00$ and DE", 3.00, mss_n(300, 100, 100), 2)
second("L17 Q2 equal biaxial DE", 300 / vm(100, 100), 3.0, 1e-12)
check("L17 Q3 diameter (mm)", L17, r"$d = 12\,(2/\sqrt{3})^{1/3} = 12.6$ mm. The theory changes a diameter", 12.6, d * (2 / math.sqrt(3)) ** (1 / 3), 1)
second("L17 Q3 MSS at 12.59 mm gives DE's 3.59", Sy2 / (2 * 16 * T / (math.pi * (d * (2 / math.sqrt(3)) ** (1 / 3)) ** 3)), Sy2 / (math.sqrt(3) * tau), 1e-9)

# ------------------------------------------------ L18 Example 1, coupling hub
T, ri, ro = 1.5e6, 20.0, 30.0
J = math.pi * ((2 * ro) ** 4 - (2 * ri) ** 4) / 32
th = T * ro / J
check("L18 Ex1 J (1e6 mm^4)", L18, r"{32} = 1.021 \times 10^6\ \text{mm}^4$, and at", 1.021, J / 1e6, 3)
check("L18 Ex1 tau (MPa)", L18, r"{1.021 \times 10^6} = 44.07$ MPa.", 44.07, th, 2)
check("L18 Ex1 BCM n", L18, r"$\dfrac{1}{n} = \dfrac{44.07}{214} + \dfrac{44.07}{752}$, so $n = 3.78$.", 3.78, bcm(th, -th), 2)
check("L18 Ex1 BCM n as written", L18, r"$\dfrac{1}{n} = \dfrac{44.07}{214} + \dfrac{44.07}{752}$, so $n = 3.78$.", 3.78, bcm(44.07, -44.07), 2)
check("L18 Ex1 MM n", L18, "   stress alone decides, so $n = 214/44.07 = 4.86$.", 4.86, mm(th, -th), 2)
check("L18 Ex1 MM n as written", L18, "   stress alone decides, so $n = 214/44.07 = 4.86$.", 4.86, 214 / 44.07, 2)
second("L18 Ex1 BCM by the boundary", boundary_n(bcm, th, -th), bcm(th, -th), 1e-6)
second("L18 Ex1 MM by the boundary", boundary_n(mm, th, -th), mm(th, -th), 1e-6)
check("L18 Ex1 MM higher (percent)", L18, "5. **Critical result: $n = 3.78$ by BCM and 4.86 by MM.** MM's factor is 28", 28, 100 * (mm(th, -th) / bcm(th, -th) - 1), 0)
check("L18 Ex1 BCM shear strength (MPa)", L18, "   predicts fracture at $\\tau = (214)(752)/(214 + 752) = 167$ MPa, MM at", 167, SUT * SUC / (SUT + SUC), 0)
check("L18 Ex1 steel shaft tau (MPa)", L18, r"[\pi (40)^3] = 119$ MPa at the jam. The", 119, 16 * T / (math.pi * 40 ** 3), 0)
ratios = [mm(1.0, -k) / bcm(1.0, -k) for k in np.linspace(0.0, 3.0, 3001)]
second("L18 Ex1 largest MM/BCM gap is at pure shear", max(ratios), mm(th, -th) / bcm(th, -th), 1e-9)
# ------------------------------------------------ L18 Example 2, arbor press
F, e, b, h = 10000.0, 150.0, 40.0, 80.0
A = b * h
sa = F / A
sb = 6 * F * e / (b * h ** 2)
sin, sout = sa + sb, sa - sb
check("L18 Ex2 moment (N mm)", L18, r"$M = F e = (10\,000)(150) = 1.5 \times 10^6$ N mm that opens the throat.", 1.5e6, F * e, 0)
check("L18 Ex2 axial (MPa)", L18, r"2. $A = (40)(80) = 3200\ \text{mm}^2$, so $F/A = 3.125$ MPa; and", 3.125, sa, 3)
check("L18 Ex2 bending (MPa)", L18, r"{(40)(80)^2} = 35.16$ MPa.", 35.16, sb, 2)
check("L18 Ex2 inner edge (MPa)", L18, r"3. Inner edge, nearest the ram: $\sigma = 3.125 + 35.16 = 38.3$ MPa, tension.", 38.3, sin, 1)
check("L18 Ex2 inner edge as written (MPa)", L18, r"$\sigma = 3.125 + 35.16 = 38.3$ MPa, tension.", 38.3, 3.125 + 35.16, 1)
check("L18 Ex2 outer edge (MPa)", L18, r"Outer edge: $\sigma = 3.125 - 35.16 = -32.0$ MPa, compression.", -32.0, sout, 1)
check("L18 Ex2 outer edge as written (MPa)", L18, r"$\sigma = 3.125 - 35.16 = -32.0$ MPa, compression.", -32.0, 3.125 - 35.16, 1)
check("L18 Ex2 inner n", L18, "   inner edge $n = 214/38.3 = 5.59$; outer edge $n = 752/32.0 = 23.5$.", 5.59, SUT / sin, 2)
check("L18 Ex2 outer n", L18, "   inner edge $n = 214/38.3 = 5.59$; outer edge $n = 752/32.0 = 23.5$.", 23.5, SUC / abs(sout), 1)
check("L18 Ex2 result n", L18, r"5. **Critical result: $n = 5.6$, at the inner edge, in tension.** The outer", 5.6, SUT / sin, 1)
check("L18 Ex2 margin ratio", L18, "   edge carries nearly as large a stress, but in compression, with 4.2 times", 4.2, (SUC / abs(sout)) / (SUT / sin), 1)
check("L18 Ex2 neutral-axis shift (mm)", L18, "line shifted 3.6 mm toward the outer edge by the axial pull", 3.6, sa * (h / 2) / sb, 1)
check("L18 Ex2 average of the rounded edges (MPa)", L18, "alone: $(38.3 - 32.0)/2 = 3.15$ MPa, which is $F/A = 3.125$ MPa to the", 3.15, (round(sin, 1) + round(sout, 1)) / 2, 2)
check("L18 Ex2 average is F/A (MPa)", L18, "alone: $(38.3 - 32.0)/2 = 3.15$ MPa, which is $F/A = 3.125$ MPa to the", 3.125, (sin + sout) / 2, 3)
second("L18 Ex2 force from the stress distribution (N)", (sin + sout) / 2 * A, F, 1e-6)
check("L18 Q1 BCM", L18, "$\\sigma_B < -\\sigma_A$. BCM: $1/n = 30/214 + 90/752$, so $n = 3.85$. MM:", 3.85, bcm(30, -90), 2)
check("L18 Q1 MM", L18, "$1/n = (752 - 214)(30)/[(752)(214)] + 90/752$, so $n = 4.55$.", 4.55, mm(30, -90), 2)
second("L18 Q1 MM by the boundary", boundary_n(mm, 30, -90), mm(30, -90), 1e-6)
check("L18 Q2 strength ratio", L18, "falls while the compressive stress rises. Gray iron is 3.5 times stronger", 3.5, SUC / SUT, 1)
check("L18 Q3 compression n", L18, "$n = S_{uc}/300 = 752/300 = 2.51$. The same stresses in tension would", 2.51, bcm(-300, -300), 2)
check("L18 Q3 tension n", L18, "break it at once: $214/300 = 0.71$.", 0.71, mm(300, 300), 2)

# ------------------------------------------------ L19 Example 1, lifting lug
w, tl, dh, Fl, Kt = 50.0, 15.0, 20.0, 12000.0, 2.2
An = (w - dh) * tl
sn = Fl / An
check("L19 Ex1 net area (mm^2)", L19, r"1. Net section: $A = (50 - 20)(15) = 450\ \text{mm}^2$, so", 450, An, 0)
check("L19 Ex1 nominal stress (MPa)", L19, r"$\sigma_{\text{nom}} = 12\,000/450 = 26.67$ MPa.", 26.67, sn, 2)
check("L19 Ex1 steel n", L19, "   $n = 260/26.67 = 9.75$.", 9.75, 260 / sn, 2)
check("L19 Ex1 steel n as written", L19, "   $n = 260/26.67 = 9.75$.", 9.75, 260 / 26.67, 2)
check("L19 Ex1 peak (MPa)", L19, r"stress at the hole edge is $2.2 \times 26.67 = 58.7$ MPa, a single tensile", 58.7, Kt * sn, 1)
check("L19 Ex1 gray iron n", L19, "   stress, for which both brittle theories give $n = 214/58.7 = 3.65$.", 3.65, SUT / (Kt * sn), 2)
second("L19 Ex1 BCM and MM agree for a single tensile stress", bcm(Kt * sn, 0.0), mm(Kt * sn, 0.0), 1e-12)
check("L19 Ex1 gray iron without Kt", L19, "   allows, gives $214/26.67 = 8.02$. The iron's margin lies between 3.65 and", 8.02, SUT / sn, 2)
check("L19 Ex1 gray iron without Kt as written", L19, "   allows, gives $214/26.67 = 8.02$. The iron's margin lies between 3.65 and", 8.02, SUT / 26.67, 2)
check("L19 Ex1 margin ratio", L19, "and 214 MPa, yet the margins differ by a factor of 2.7: most of the gap is", 2.7, (260 / sn) / (SUT / (Kt * sn)), 1)
# ------------------------------------------------ L19 Example 2, winch shaft
Fw, lw, Tw, Syw, nd = 1500.0, 120.0, 40000.0, 370.0, 2.5
Mw = Fw * lw / 4
k = 32 * nd / (math.pi * Syw)
dDE = (k * math.sqrt(Mw ** 2 + 0.75 * Tw ** 2)) ** (1 / 3)
dMSS = (k * math.sqrt(Mw ** 2 + Tw ** 2)) ** (1 / 3)
check("L19 Ex2 moment (N mm)", L19, r"1. $M = F l/4 = (1500)(120)/4 = 45\,000$ N mm, and $T = 40\,000$ N mm.", 45000, Mw, 0)
check("L19 Ex2 DE diameter (mm)", L19, r"(40\,000)^2}\right)^{1/3} = 15.75\ \text{mm}$,", 15.75, dDE, 2)
check("L19 Ex2 MSS diameter (mm)", L19, r"\sqrt{45\,000^2 + 40\,000^2}\right)^{1/3} = 16.06\ \text{mm}$,", 16.06, dMSS, 2)


def shaft(dd, M, T_, Sy_):
    s = 32 * M / (math.pi * dd ** 3)
    tt = 16 * T_ / (math.pi * dd ** 3)
    v = math.sqrt(s * s + 3 * tt * tt)
    tr = 2 * math.hypot(s / 2, tt)
    return s, tt, v, Sy_ / v, tr, Sy_ / tr


s16, t16, v16, nDE16, tr16, nMSS16 = shaft(16.0, Mw, Tw, Syw)
check("L19 Ex2 sigma at 16 (MPa)", L19, r"4. Check of the 16 mm shaft: $\sigma = 111.9$ MPa and $\tau = 49.7$ MPa, so", 111.9, s16, 1)
check("L19 Ex2 tau at 16 (MPa)", L19, r"4. Check of the 16 mm shaft: $\sigma = 111.9$ MPa and $\tau = 49.7$ MPa, so", 49.7, t16, 1)
check("L19 Ex2 sigma' at 16 (MPa)", L19, r"$\sigma' = 141.2$ MPa and $n = 2.62$ by DE, but", 141.2, v16, 1)
check("L19 Ex2 DE n at 16", L19, r"$\sigma' = 141.2$ MPa and $n = 2.62$ by DE, but", 2.62, nDE16, 2)
check("L19 Ex2 Tresca at 16 (MPa)", L19, r"$\sigma_1 - \sigma_3 = 149.7$ MPa and $n = 2.47$ by MSS, just short of 2.5.", 149.7, tr16, 1)
check("L19 Ex2 MSS n at 16", L19, r"$\sigma_1 - \sigma_3 = 149.7$ MPa and $n = 2.47$ by MSS, just short of 2.5.", 2.47, nMSS16, 2)
second("L19 Ex2 DE diameter gives exactly n_d", shaft(dDE, Mw, Tw, Syw)[3], nd, 1e-9)
second("L19 Ex2 MSS diameter gives exactly n_d", shaft(dMSS, Mw, Tw, Syw)[5], nd, 1e-9)
check("L19 Ex2 diameters differ (percent)", L19, "   differ by only 2 percent, but they fall on either side of a stock size.", 2, 100 * (dMSS / dDE - 1), 0)
check("L19 Ex2 diameter ratio", L19, "$16.06/15.75 = 1.020$, is below the 5 percent the cube root allows, because", 1.020, dMSS / dDE, 3)
second("L19 cube-root bound on the diameter ratio", (2 / math.sqrt(3)) ** (1 / 3), 1.0491, 1e-4)
s18, t18, v18, nDE18, tr18, nMSS18 = shaft(18.0, Mw, Tw, Syw)
check("L19 Q3 sigma (MPa)", L19, r"$\sigma = 78.6$ MPa and $\tau = 34.9$ MPa. DE: $\sigma' = 99.2$ MPa, so", 78.6, s18, 1)
check("L19 Q3 tau (MPa)", L19, r"$\sigma = 78.6$ MPa and $\tau = 34.9$ MPa. DE: $\sigma' = 99.2$ MPa, so", 34.9, t18, 1)
check("L19 Q3 sigma' (MPa)", L19, r"$\sigma = 78.6$ MPa and $\tau = 34.9$ MPa. DE: $\sigma' = 99.2$ MPa, so", 99.2, v18, 1)
check("L19 Q3 DE n", L19, r"$n = 3.73$. MSS: $\sigma_1 - \sigma_3 = 105.2$ MPa, so $n = 3.52$.", 3.73, nDE18, 2)
check("L19 Q3 Tresca (MPa)", L19, r"$n = 3.73$. MSS: $\sigma_1 - \sigma_3 = 105.2$ MPa, so $n = 3.52$.", 105.2, tr18, 1)
check("L19 Q3 MSS n", L19, r"$n = 3.73$. MSS: $\sigma_1 - \sigma_3 = 105.2$ MPa, so $n = 3.52$.", 3.52, nMSS18, 2)

# ------------------------------------------------ Homework 6 key, Problem 1
db, Fb, Tb, Syb = 10.0, 20000.0, 30000.0, 640.0
sbolt = 4 * Fb / (math.pi * db ** 2)
tbolt = 16 * Tb / (math.pi * db ** 3)
Cb, Rb, s1b, s3b = mohr(sbolt, 0, tbolt)
vmb = math.sqrt(sbolt ** 2 + 3 * tbolt ** 2)
check("P1 sigma (MPa)", KEY, r"{\pi (10)^2} = 254.65$ MPa and", 254.65, sbolt, 2)
check("P1 tau (MPa)", KEY, r"{\pi (10)^3} = 152.79$ MPa,", 152.79, tbolt, 2)
check("P1 C (MPa)", KEY, r"2. Mohr's circle: $C = 127.3$ MPa and $R = \sqrt{127.3^2 + 152.8^2} = 198.9$ MPa,", 127.3, Cb, 1)
check("P1 R (MPa)", KEY, r"2. Mohr's circle: $C = 127.3$ MPa and $R = \sqrt{127.3^2 + 152.8^2} = 198.9$ MPa,", 198.9, Rb, 1)
check("P1 sigma_1 (MPa)", KEY, r"so $\sigma_1 = 326.2$, $\sigma_2 = 0$ and $\sigma_3 = -71.6$ MPa.", 326.2, s1b, 1)
check("P1 sigma_3 (MPa)", KEY, r"so $\sigma_1 = 326.2$, $\sigma_2 = 0$ and $\sigma_3 = -71.6$ MPa.", -71.6, s3b, 1)
check("P1 MSS n", KEY, r"{\sigma_1 - \sigma_3} = \dfrac{640}{397.8} = 1.61$.", 1.61, Syb / (s1b - s3b), 2)
check("P1 Tresca (MPa)", KEY, r"{\sigma_1 - \sigma_3} = \dfrac{640}{397.8} = 1.61$.", 397.8, s1b - s3b, 1)
check("P1 sigma' (MPa)", KEY, r"= \sqrt{254.65^2 + 3(152.79)^2} = 367.3$ MPa,", 367.3, vmb, 1)
check("P1 sigma' as written (MPa)", KEY, r"= \sqrt{254.65^2 + 3(152.79)^2} = 367.3$ MPa,", 367.3, math.sqrt(254.65**2 + 3 * 152.79**2), 1)
check("P1 R as written (MPa)", KEY, r"2. Mohr's circle: $C = 127.3$ MPa and $R = \sqrt{127.3^2 + 152.8^2} = 198.9$ MPa,", 198.9, math.hypot(127.3, 152.8), 1)
check("P1 DE n", KEY, "   so $n = 640/367.3 = 1.74$.", 1.74, Syb / vmb, 2)
check("P1 torque raises sigma' (percent)", KEY, "**1.61 by MSS** and **1.74 by DE**. The torque raises the von Mises stress 44", 44, 100 * (vmb / sbolt - 1), 0)
second("P1 sigma' from the principal stresses", vm(s1b, 0, s3b), vmb, 1e-9)
check("P1 tension alone n", KEY, "The tension alone would give $640/254.65 = 2.51$; once the wrench comes off,", 2.51, Syb / sbolt, 2)
# Problem 2
dp, Fp, Lp, arm = 30.0, 1200.0, 100.0, 150.0
Mp, Tp = Fp * Lp, Fp * arm
sp = 32 * Mp / (math.pi * dp ** 3)
tp = 16 * Tp / (math.pi * dp ** 3)
Cp, Rp, sAt, sBt = mohr(sp, 0, tp)
_, _, sAc, sBc = mohr(-sp, 0, tp)
check("P2 M (N mm)", KEY, r"1. At the wall the boss carries $M = (1200)(100) = 120\,000$ N mm from the", 120000, Mp, 0)
check("P2 T (N mm)", KEY, r"load's lever arm along the boss, and $T = (1200)(150) = 180\,000$ N mm from", 180000, Tp, 0)
check("P2 sigma (MPa)", KEY, r"{\pi (30)^3} = 45.27$ MPa", 45.27, sp, 2)
check("P2 tau (MPa)", KEY, r"{\pi (30)^3} = 33.95$ MPa.", 33.95, tp, 2)
check("P2 top sigma_A (MPa)", KEY, r"   so $\sigma_A = 63.44$ and $\sigma_B = -18.17$ MPa.", 63.44, sAt, 2)
check("P2 top sigma_A as written (MPa)", KEY, r"   so $\sigma_A = 63.44$ and $\sigma_B = -18.17$ MPa.", 63.44, 45.27 / 2 + math.hypot(45.27 / 2, 33.95), 2)
check("P2 top sigma_B as written (MPa)", KEY, r"   so $\sigma_A = 63.44$ and $\sigma_B = -18.17$ MPa.", -18.17, 45.27 / 2 - math.hypot(45.27 / 2, 33.95), 2)
check("P2 top sigma_B (MPa)", KEY, r"   so $\sigma_A = 63.44$ and $\sigma_B = -18.17$ MPa.", -18.17, sBt, 2)
check("P2 top BCM", KEY, r"4. BCM: $1/n = 63.44/214 + 18.17/752$, so $n = 3.12$. MM:", 3.12, bcm(sAt, sBt), 2)
check("P2 top BCM as written", KEY, r"4. BCM: $1/n = 63.44/214 + 18.17/752$, so $n = 3.12$. MM:", 3.12, 1 / (63.44 / 214 + 18.17 / 752), 2)
check("P2 top MM", KEY, "   $n = 214/63.44 = 3.37$.", 3.37, mm(sAt, sBt), 2)
check("P2 top MM as written", KEY, "   $n = 214/63.44 = 3.37$.", 3.37, 214 / 63.44, 2)
check("P2 bottom sigma_B (MPa)", KEY, r"   $\sigma_B = -63.44$ MPa. BCM: $1/n = 18.17/214 + 63.44/752$, so $n = 5.91$.", -63.44, sBc, 2)
check("P2 bottom BCM", KEY, r"   $\sigma_B = -63.44$ MPa. BCM: $1/n = 18.17/214 + 63.44/752$, so $n = 5.91$.", 5.91, bcm(sAc, sBc), 2)
check("P2 bottom BCM as written", KEY, r"   $\sigma_B = -63.44$ MPa. BCM: $1/n = 18.17/214 + 63.44/752$, so $n = 5.91$.", 5.91, 1 / (18.17 / 214 + 63.44 / 752), 2)
check("P2 bottom MM", KEY, r"   $1/n = (752 - 214)(18.17)/[(752)(214)] + 63.44/752$, and $n = 6.89$.", 6.89, mm(sAc, sBc), 2)
check("P2 bottom MM as written", KEY, r"   $1/n = (752 - 214)(18.17)/[(752)(214)] + 63.44/752$, and $n = 6.89$.", 6.89, 1 / ((752 - 214) * 18.17 / (752 * 214) + 63.44 / 752), 2)
second("P2 bottom sigma_A equals minus the top sigma_B", sAc, -sBt, 1e-9)
second("P2 top MM by the boundary", boundary_n(mm, sAt, sBt), mm(sAt, sBt), 1e-6)
second("P2 bottom MM by the boundary", boundary_n(mm, sAc, sBc), mm(sAc, sBc), 1e-6)
check("P2 answer BCM", KEY, "puts it in tension**: **$n = 3.12$ by BCM and 3.37 by MM**. The bottom of the", 3.12, bcm(sAt, sBt), 2)
check("P2 answer bottom", KEY, "root, in compression, has $n = 5.91$ (BCM) and 6.89 (MM).", 6.89, mm(sAc, sBc), 2)
# Problem 3
snl, Ktl = 40.0, 1.9
check("P3 steel n", KEY, "   $n = 370/40 = 9.25$ (DE and MSS agree here).", 9.25, 370 / snl, 2)
check("P3 peak (MPa)", KEY, r"   $\sigma_{\max} = (1.9)(40) = 76$ MPa, a single tensile stress, for which", 76, Ktl * snl, 0)
check("P3 gray iron n", KEY, "   BCM and MM give $n = 214/76 = 2.82$. This is the low end of the iron's", 2.82, SUT / (Ktl * snl), 2)
check("P3 gray iron without Kt", KEY, "   $K_t$ be left out, which gives $214/40 = 5.35$. An answer that leaves", 5.35, SUT / snl, 2)
check("P3 acrylic n", KEY, "   $n = 70/76 = 0.92$, below 1.", 0.92, 70 / (Ktl * snl), 2)
check("P3 acrylic without Kt", KEY, "$70/40 = 1.75$, a safe-looking number for a part that breaks: classifying the", 1.75, 70 / snl, 2)
# Problem 4
Fs, a_s, Ts, Sys, nds, lb = 600.0, 40.0, 25000.0, 390.0, 2.5, 100.0
Ms = Fs * a_s
ks = 32 * nds / (math.pi * Sys)
dDEs = (ks * math.sqrt(Ms ** 2 + 0.75 * Ts ** 2)) ** (1 / 3)
dMSSs = (ks * math.sqrt(Ms ** 2 + Ts ** 2)) ** (1 / 3)
check("P4 upper bearing (N)", KEY, "   $(600)(140)/100 = 840$ N, and the lower bearing carries 240 N the other", 840, Fs * (lb + a_s) / lb, 0)
check("P4 lower bearing (N)", KEY, "   $(600)(140)/100 = 840$ N, and the lower bearing carries 240 N the other", 240, Fs * a_s / lb, 0)
second("P4 bearing forces balance", Fs * (lb + a_s) / lb - Fs * a_s / lb, Fs)
check("P4 moment (N mm)", KEY, r"   $M = (600)(40) = 24\,000$ N mm. $T = 25\,000$ N mm.", 24000, Ms, 0)
check("P4 DE diameter (mm)", KEY, r"(25\,000)^2}\right)^{1/3} = 12.83\ \text{mm}$,", 12.83, dDEs, 2)
check("P4 MSS diameter (mm)", KEY, r"\sqrt{24\,000^2 + 25\,000^2}\right)^{1/3} = 13.13\ \text{mm}$,", 13.13, dMSSs, 2)
s14, t14, v14, nDE14, tr14, nMSS14 = shaft(14.0, Ms, Ts, Sys)
check("P4 sigma at 14 (MPa)", KEY, r"4. Check at 14 mm: $\sigma = 89.1$ MPa, $\tau = 46.4$ MPa, $\sigma' = 120.0$ MPa,", 89.1, s14, 1)
check("P4 tau at 14 (MPa)", KEY, r"4. Check at 14 mm: $\sigma = 89.1$ MPa, $\tau = 46.4$ MPa, $\sigma' = 120.0$ MPa,", 46.4, t14, 1)
check("P4 sigma' at 14 (MPa)", KEY, r"4. Check at 14 mm: $\sigma = 89.1$ MPa, $\tau = 46.4$ MPa, $\sigma' = 120.0$ MPa,", 120.0, v14, 1)
check("P4 DE n at 14", KEY, r"   so $n = 3.25$ by DE; $\sigma_1 - \sigma_3 = 128.6$ MPa, so $n = 3.03$ by MSS.", 3.25, nDE14, 2)
check("P4 Tresca at 14 (MPa)", KEY, r"   so $n = 3.25$ by DE; $\sigma_1 - \sigma_3 = 128.6$ MPa, so $n = 3.03$ by MSS.", 128.6, tr14, 1)
check("P4 MSS n at 14", KEY, r"   so $n = 3.25$ by DE; $\sigma_1 - \sigma_3 = 128.6$ MPa, so $n = 3.03$ by MSS.", 3.03, nMSS14, 2)
s12, t12, v12, nDE12, tr12, nMSS12 = shaft(12.0, Ms, Ts, Sys)
check("P4 sigma' at 12 (MPa)", KEY, r"**Sanity check.** The 12 mm shaft: $\sigma' = 190.5$ MPa and $n = 2.05$, short", 190.5, v12, 1)
check("P4 DE n at 12", KEY, r"**Sanity check.** The 12 mm shaft: $\sigma' = 190.5$ MPa and $n = 2.05$, short", 2.05, nDE12, 2)
check("P4 diameters differ (percent)", KEY, "differ by about 2 percent, within the 5 percent the cube root allows, and both", 2, 100 * (dMSSs / dDEs - 1), 0)
check("P4 answer DE n", KEY, "14 mm**, which has $n = 3.25$ by DE and 3.03 by MSS against the design factor", 3.25, nDE14, 2)
second("P4 DE diameter gives exactly n_d", shaft(dDEs, Ms, Ts, Sys)[3], nds, 1e-9)

# ------------------------------------------------ Homework 6 statement values
check("HW P1 shank (mm)", HW, "the plain round shank, 10 mm in diameter, carries an axial tension of 20 kN", 10, db, 0)
check("HW P2 boss (mm)", HW, "30 mm in diameter, sticks straight out of the wall for 100 mm; at its end an", 100, Lp, 0)
check("HW P4 bearings (mm)", HW, "A riding mower's blade spindle is a solid steel shaft in two bearings 100 mm", 100, lb, 0)

# ------------------------------- presentations: numbers a deck states that
# its page does not
D17 = "slides/l17-ductile-failure-pre-class.html"
D18 = "slides/l18-brittle-failure-pre-class.html"
check("Deck L17 equal biaxial 100 MPa: tau_max (MPa)", D17,
      "and its radius, the largest shear stress, is 50 MPa", 50, (100 - 0) / 2, 0)
check("Deck L17 pure shear: MSS allows tau/S_y", D17,
      "sigma B equal to minus sigma A: the hexagon allows tau equal to 0.500 S_y", 0.500, 0.5, 3)
check("Deck L17 pure shear: DE allows tau/S_y", D17,
      "the hexagon allows tau equal to 0.500 S_y and the ellipse 0.577 S_y\"", 0.577, 1 / math.sqrt(3), 3)
check("Deck L17 sigma_B = sigma_A/2: DE allows sigma_A/S_y", D17,
      "the hexagon allows sigma A equal to S_y and the ellipse 1.155 S_y", 1.155,
      1 / math.sqrt(1 - 0.5 + 0.25), 3)
check("Deck L17 ratio of shear yield strengths", D17,
      r"Their ratio, \(2/\sqrt{3} = 1.155\)", 1.155, 2 / math.sqrt(3), 3)
second("Deck L17 the two ratios are the same", 1 / math.sqrt(1 - 0.5 + 0.25), 2 / math.sqrt(3))

# The as-taught T-section, recomputed: flange 60 x 10 mm, stem 10 x 50 mm,
# class 30 iron.
bf, tf, ts, hs = 60.0, 10.0, 10.0, 50.0
Af, As_ = bf * tf, ts * hs
ybar = (Af * tf / 2 + As_ * (tf + hs / 2)) / (Af + As_)          # from flange face
I_T = (bf * tf**3 / 12 + Af * (ybar - tf / 2)**2
       + ts * hs**3 / 12 + As_ * (tf + hs / 2 - ybar)**2)
c_fl, c_st = ybar, tf + hs - ybar
M_fl = SUT * I_T / c_fl / 1e6                                     # kN m, flange in tension
M_st = SUT * I_T / c_st / 1e6                                     # kN m, stem in tension
check("Deck L18 T-section I (1e5 mm^4)", D18,
      r"\(I = 3.55 \times 10^5\ \text{mm}^4\), neutral axis 18.6 mm", 3.55, I_T / 1e5, 2)
check("Deck L18 T-section neutral axis (mm)", D18,
      r"neutral axis 18.6 mm from the flange face. Class 30 iron", 18.6, ybar, 1)
check("Deck L18 flange down c (mm)", D18, r"<p>Flange down, \(c = 18.6\) mm: \(M = 4.07\) kN m.</p>", 18.6, c_fl, 1)
check("Deck L18 flange down M (kN m)", D18, r"<p>Flange down, \(c = 18.6\) mm: \(M = 4.07\) kN m.</p>", 4.07, M_fl, 2)
check("Deck L18 stem down c (mm)", D18, r"<p>Stem down, \(c = 41.4\) mm: \(M = 1.83\) kN m.</p>", 41.4, c_st, 1)
check("Deck L18 stem down M (kN m)", D18, r"<p>Stem down, \(c = 41.4\) mm: \(M = 1.83\) kN m.</p>", 1.83, M_st, 2)
check("Deck L18 capacity ratio", D18, "Flange on the tension side, for 2.2 times the capacity.", 2.2, M_fl / M_st, 1)
check("Deck L18 compression face at most (MPa)", D18, "either way, at most 475 MPa.", 475,
      M_fl * 1e6 * c_st / I_T, 0)
second("Deck L18 T-section I by the parallel-axis theorem about the flange face",
       bf * tf**3 / 3 + ts * hs**3 / 12 + As_ * (tf + hs / 2)**2 - (Af + As_) * ybar**2, I_T, 1e-6)

# ------------------------------------------------ interactive pieces, slides/week07-pieces.js
from check_week07_pieces import check_pieces  # noqa: E402
check_pieces(check, second, rows)

w_ = max(len(r[0]) for r in rows)
print(f"{'check':<{w_}}  {'where':<30} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w_}}  {r[1]:<30} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
