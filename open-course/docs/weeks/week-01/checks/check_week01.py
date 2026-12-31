"""Recompute every number stated in Week 1 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: a second formula for the same quantity, an invariant of Mohr's
circle (the sum of the normal stresses on two perpendicular faces), or the
transformation equation evaluated at the angle found. Exits non-zero on any
mismatch or any text not found.

Run from anywhere:  python check_week01.py
"""
import math
import sys
from pathlib import Path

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


def mohr(sx, sy, txy):
    C = (sx + sy) / 2
    R = math.hypot((sx - sy) / 2, txy)
    return C, R, C + R, C - R


def rotate(sx, sy, txy, phi_deg):
    """Shigley Eq. (3-8) and the shear equation beside it."""
    p = math.radians(2 * phi_deg)
    s = (sx + sy) / 2 + (sx - sy) / 2 * math.cos(p) + txy * math.sin(p)
    t = -(sx - sy) / 2 * math.sin(p) + txy * math.cos(p)
    return s, t


L1, L2 = "l1-course-introduction.md", "l2-axial-torsion-mohr.md"
g = 9.81

# ---------------------------------------------- L1 Example 1, winch strap
m_boat, slope, F, F_loss, nd, f = 900.0, 10.0, 2.4, 16.0, 4.0, 0.1   # kg, deg, kN, kN, -, -
n_steady = F_loss / F
F_peak = 2 * F
n_peak = F_loss / F_peak
along = m_boat * g * math.sin(math.radians(slope)) / 1000       # kN
fric = f * m_boat * g * math.cos(math.radians(slope)) / 1000     # kN
check("Ex1 steady n", L1, r"{2.4\ \text{kN}} = 6.7$", 6.7, n_steady, 1)
check("Ex1 peak force (kN)", L1, r"= 2(2.4\ \text{kN}) = 4.8\ \text{kN}$", 4.8, F_peak, 1)
check("Ex1 peak n", L1, r"{4.8\ \text{kN}} = 3.3$", 3.3, n_peak, 1)
check("Ex1 required breaking strength (kN)", L1, r"= 4(4.8\ \text{kN}) = 19.2$ kN", 19.2, nd * F_peak, 1)
check("Ex1 sin 10 deg", L1, r"(9.81\ \text{m/s}^2)(0.174)", 0.174, math.sin(math.radians(slope)), 3)
check("Ex1 cos 10 deg", L1, r"(9.81\ \text{m/s}^2)(0.985)", 0.985, math.cos(math.radians(slope)), 3)
check("Ex1 weight along the bunks (kN)", L1, r"(0.174) = 1.53\ \text{kN}$", 1.53, along, 2)
check("Ex1 friction on the bunks (kN)", L1, r"(0.985) = 0.87\ \text{kN}$", 0.87, fric, 2)
check("Ex1 weight plus friction (kN)", L1, "Together that is 2.40 kN", 2.40, along + fric, 2)
check("Ex1 critical result, steady n", L1, "factor of safety of 6.7 on the", 6.7, n_steady, 1)
check("Ex1 critical result, peak n", L1, "steady pull and at most 3.3 when", 3.3, n_peak, 1)
second("Ex1 peak n is half the steady n", n_peak, n_steady / 2)
second("Ex1 the load cell agrees with weight plus friction (kN)", along + fric, F, 0.05)

# ---------------------------------------------- L1 Example 2, jack stand post
P = 1500 * g                                                  # N
Sy, D, dh = 370.0, 38.0, 13.0


def a_net(t):
    gross = math.pi / 4 * (D ** 2 - (D - 2 * t) ** 2)
    return gross, 2 * dh * t, gross - 2 * dh * t


A_req = nd * P / Sy
g16, h16, n16 = a_net(1.6)
g20, h20, n20 = a_net(2.0)
g30, h30, n30 = a_net(3.0)
n_post = Sy * n20 / P
check("Ex2 load (kN)", L1, r"(9.81\ \text{m/s}^2) = 14.7$ kN", 14.7, P / 1000, 1)
check("Ex2 load (N)", L1, r"\dfrac{4(14\,715\ \text{N})}{370\ \text{MPa}}", 14715, P, 0)
check("Ex2 required net area (mm^2)", L1, r"{370\ \text{MPa}} = 159.1\ \text{mm}^2$", 159.1, A_req, 1)
check("Ex2 t=1.6 gross (mm^2)", L1, r"(38.0^2 - 34.8^2) - 2(13.0)(1.6) = 183.0", 183.0, g16, 1)
check("Ex2 t=1.6 holes (mm^2)", L1, r"= 183.0 - 41.6 = 141.4", 41.6, h16, 1)
check("Ex2 t=1.6 net (mm^2)", L1, r"= 183.0 - 41.6 = 141.4", 141.4, n16, 1)
check("Ex2 t=2.0 gross (mm^2)", L1, r"(38.0^2 - 34.0^2) - 2(13.0)(2.0) = 226.2", 226.2, g20, 1)
check("Ex2 t=2.0 holes (mm^2)", L1, r"= 226.2 - 52.0 = 174.2", 52.0, h20, 1)
check("Ex2 t=2.0 net (mm^2)", L1, r"= 226.2 - 52.0 = 174.2", 174.2, n20, 1)
check("Ex2 n", L1, r"{14\,715\ \text{N}} = 4.38$", 4.38, n_post, 2)
check("Ex2 area ratio", L1, r"= 4 \times 1.095 = 4.38", 1.095, n20 / A_req, 3)
check("Ex2 n from the area ratio", L1, r"= 4 \times 1.095 = 4.38", 4.38, nd * n20 / A_req, 2)
check("Ex2 net-section stress (MPa)", L1, r"14\,715/174.2 = 84.5", 84.5, P / n20, 1)
check("Ex2 full-tube stress (MPa)", L1, r"against $65.1$ MPa on the full tube", 65.1, P / g20, 1)
check("Ex2 stress ratio", L1, "by the area ratio, 1.30", 1.30, g20 / n20, 2)
check("Ex2 critical result n", L1, r"a 2.0 mm wall, $n = 4.38$", 4.38, n_post, 2)
check("Q2 doubled load (kN)", L1, "The load doubles to 29.4 kN", 29.4, 2 * P / 1000, 1)
check("Q2 required area (mm^2)", L1, r"$4(29\,430)/370 = 318.2$", 318.2, nd * 2 * P / Sy, 1)
check("Q2 doubled load (N)", L1, r"$4(29\,430)/370 = 318.2$", 29430, 2 * P, 0)
check("Q2 net area, 3.0 mm wall (mm^2)", L1, r"(38.0^2 - 32.0^2) - 2(13.0)(3.0) = 251.9", 251.9, n30, 1)
second("Ex2 ring area by pi (D - t) t, t=2.0", math.pi * (D - 2.0) * 2.0, g20, 1e-9)
second("Ex2 n as S_y over the net stress", Sy / (P / n20), n_post, 1e-12)
second("Ex2 1.6 mm wall fails, 2.0 mm passes", float(n16 < A_req <= n20), 1.0)
# the true area a hole removes from a curved wall, by integration across the strip
Ro, Ri = D / 2, D / 2 - 2.0
N_int = 20000
dy = dh / N_int
cut = 2 * sum((math.sqrt(Ro ** 2 - y ** 2) - math.sqrt(Ri ** 2 - y ** 2)) * dy
              for y in (-dh / 2 + (k + 0.5) * dy for k in range(N_int)))
check("Ex2 curved wall cuts about 2 percent more", L1, "makes the true cut about 2 percent larger", 2, (cut / h20 - 1) * 100, 0)
check("Ex2 n with the exact cut, within 0.05 of 4.38", L1, "changes $n$ only in the second decimal", 4.38, Sy * (g20 - cut) / P, 1)
second("Ex2 n with the exact cut keeps the first decimal", float(math.floor(10 * Sy * (g20 - cut) / P) == math.floor(10 * n_post)), 1.0)
second("Ex2 n with the exact cut still meets n_d", float(Sy * (g20 - cut) / P >= nd), 1.0)
second("Q2 no wall works: 3.0 mm net area below the need", float(n30 < nd * 2 * P / Sy), 1.0)

# ---------------------------------------------- L2 Example 1, bolt shank
Fb, Tb, db = 30000.0, 35000.0, 12.0                           # N, N mm, mm
A = math.pi * db ** 2 / 4
sx = Fb / A
txy = 16 * Tb / (math.pi * db ** 3)
C, R, s1, s2 = mohr(sx, 0.0, txy)
tan2p = 2 * txy / sx
two_p = math.degrees(math.atan(tan2p))
check("Ex1 shank area (mm^2)", L2, r"= 113.1\ \text{mm}^2$, so", 113.1, A, 1)
check("Ex1 axial stress (MPa)", L2, r"{113.1\ \text{mm}^2} = 265.3\ \text{MPa}$", 265.3, sx, 1)
check("Ex1 torsional shear (MPa)", L2, r"{\pi(12.0\ \text{mm})^3} = 103.2\ \text{MPa}$", 103.2, txy, 1)
check("Ex1 C (MPa)", L2, r"C = \dfrac{265.3 + 0}{2} = 132.6\ \text{MPa}$", 132.6, C, 1)
check("Ex1 R (MPa)", L2, r"R = \sqrt{132.6^2 + 103.2^2} = 168.0\ \text{MPa}$", 168.0, R, 1)
check("Ex1 sigma_A (MPa)", L2, r"$\sigma_A = C + R = 300.7\ \text{MPa}$", 300.7, s1, 1)
check("Ex1 sigma_B (MPa)", L2, r"$\sigma_B = C - R = -35.4\ \text{MPa}$", -35.4, s2, 1)
check("Ex1 ranked third principal (MPa)", L2, r"$\sigma_2 = 0$ and $\sigma_3 = -35.4$ MPa", -35.4, s2, 1)
check("Ex1 largest in-plane shear (MPa)", L2, r"$R = 168.0$ MPa.", 168.0, R, 1)
check("Ex1 tan 2phi_p", L2, r"{265.3 - 0} = 0.778$", 0.778, tan2p, 3)
check("Ex1 2phi_p (deg)", L2, r"$2\phi_p = 37.9°$", 37.9, two_p, 1)
check("Ex1 phi_p (deg)", L2, r"$\phi_p = 18.9°$ counterclockwise", 18.9, two_p / 2, 1)
s_at = 132.6 + 132.6 * math.cos(math.radians(37.9)) + 103.2 * math.sin(math.radians(37.9))
check("Ex1 Eq. (3-8) at 2phi = 37.9 deg, as printed (MPa)", L2,
      r"103.2\sin 37.9° = 300.6$ MPa", 300.6, s_at, 1)
check("Ex1 sum of principal stresses (MPa)", L2, r"$\sigma_A + \sigma_B = 300.7 - 35.4 = 265.3$", 265.3, s1 + s2, 1)
check("Ex1 sigma_A above F/A (percent)", L2, "is $\\sigma_A = 301$ MPa, 13 percent above", 13, (s1 / sx - 1) * 100, 0)
check("Ex1 sigma_A rounded (MPa)", L2, "is $\\sigma_A = 301$ MPa, 13 percent above", 301, s1, 0)
s_p, t_p = rotate(sx, 0.0, txy, two_p / 2)
second("Ex1 Eq. (3-8) at phi_p gives sigma_1 (MPa)", s_p, s1, 1e-9)
second("Ex1 no shear on the principal face (MPa)", t_p, 0.0, 1e-9)
second("Ex1 shear from Tr/J (MPa)", Tb * (db / 2) / (math.pi * db ** 4 / 32), txy, 1e-9)
second("Ex1 invariant sigma_1 + sigma_2 = sigma_x (MPa)", s1 + s2, sx, 1e-9)

# ---------------------------------------------- L2 Example 2, printed link
Fl, w, th, phi = 480.0, 12.0, 8.0, 30.0
sxl = Fl / (w * th)
Cl, Rl, _, _ = mohr(sxl, 0.0, 0.0)
s30, t30 = rotate(sxl, 0.0, 0.0, phi)
s45, t45 = rotate(sxl, 0.0, 0.0, 45.0)
s120, _ = rotate(sxl, 0.0, 0.0, phi + 90)
check("Ex2 axial stress (MPa)", L2, r"{(12\ \text{mm})(8\ \text{mm})} = 5.00\ \text{MPa}$", 5.00, sxl, 2)
check("Ex2 C (MPa)", L2, r"$C = 2.50$ MPa and", 2.50, Cl, 2)
check("Ex2 R (MPa)", L2, r"$R = 2.50$ MPa.", 2.50, Rl, 2)
check("Ex2 normal stress on the layers (MPa)", L2, r"2.50\cos 60° = 3.75\ \text{MPa}$", 3.75, s30, 2)
check("Ex2 shear on the layers (MPa)", L2, r"-2.50\sin 60° = -2.17\ \text{MPa}$", -2.17, t30, 2)
check("Ex2 upright print, stress across layers (MPa)", L2, "carry the full 5.00 MPa straight across", 5.00, rotate(sxl, 0, 0, 0)[0], 2)
check("Ex2 shear peak at 45 deg (MPa)", L2, r"peaks at $R = 2.50$ MPa", 2.50, abs(t45), 2)
check("Ex2 face 90 deg away (MPa)", L2, r"2.50\cos 240° = 1.25$ MPa", 1.25, s120, 2)
check("Ex2 sum on perpendicular faces (MPa)", L2, r"$3.75 + 1.25 = 5.00$ MPa", 5.00, s30 + s120, 2)
check("Ex2 critical result, normal (MPa)", L2, "puts 3.75 MPa of tension and", 3.75, s30, 2)
check("Ex2 critical result, shear (MPa)", L2, "2.17 MPa of shear across its weakest planes", 2.17, abs(t30), 2)
second("Ex2 flat print: no stress across the layers (MPa)", rotate(sxl, 0, 0, 90)[0], 0.0, 1e-12)
second("Ex2 Mohr point at 2phi = 60 deg, shear = R sin 60 (MPa)", abs(t30), Rl * math.sin(math.radians(60)), 1e-12)

# ---------------------------------------------- L2 check-yourself questions
txy_q = 16 * 20000.0 / (math.pi * db ** 3)
_, Rq, s1q, _ = mohr(sx, 0.0, txy_q)
check("Q1 shear at 20 N m (MPa)", L2, r"$\tau_{xy} = 16(20\,000)/(\pi \cdot 12^3) = 58.9$", 58.9, txy_q, 1)
check("Q1 R (MPa)", L2, r"$R = \sqrt{132.6^2 + 58.9^2} = 145.1$", 145.1, Rq, 1)
check("Q1 sigma_A (MPa)", L2, r"$\sigma_A = 277.8$ MPa: 5 percent", 277.8, s1q, 1)
check("Q1 percent above F/A", L2, r"$\sigma_A = 277.8$ MPa: 5 percent", 5, (s1q / sx - 1) * 100, 0)
check("Q2 J ratio", L2, r"810\,000/650\,000 = 1.25", 1.25, 30 ** 4 / (30 ** 4 - 20 ** 4), 2)
check("Q2 J ratio numerator", L2, r"810\,000/650\,000 = 1.25", 810000, 30 ** 4, 0)
check("Q2 J ratio denominator", L2, r"810\,000/650\,000 = 1.25", 650000, 30 ** 4 - 20 ** 4, 0)
check("Q2 shear rise (percent)", L2, "25 percent. The mass scales", 25, 100 * (30 ** 4 / (30 ** 4 - 20 ** 4) - 1), 0)
check("Q2 mass ratio", L2, r"(30^2 - 20^2)/30^2 = 0.56$", 0.56, (30 ** 2 - 20 ** 2) / 30 ** 2, 2)
check("Q2 lighter (percent)", L2, "so the tube is 44 percent lighter", 44, 100 * (1 - (30 ** 2 - 20 ** 2) / 30 ** 2), 0)
check("Q3 shear on the y face (MPa)", L2, "carries $\\sigma = 0$ and the 103.2 MPa shear", 103.2, txy, 1)
sy_face, ty_face = rotate(sx, 0.0, txy, 90.0)
second("Q3 the face at 90 deg has sigma = sigma_y = 0 (MPa)", sy_face, 0.0, 1e-9)
second("Q3 and shear of the opposite sign, clockwise (MPa)", ty_face, -txy, 1e-9)

# ---------------------------------------------- L2 presentation
DECK = "slides/l2-stress-review-pre-class.html"
# the half shaft: 1500 kg car, 60 percent on the front axle, f = 0.9, r_w = 0.31 m
Nn = 0.6 * 1500 * g / 2                                        # N
fN = 0.9 * Nn
Th = fN * 0.31                                                 # N m
tau25 = 16 * Th / (math.pi * 0.025 ** 3) / 1e6                 # MPa
tau30 = 16 * Th / (math.pi * 0.030 ** 3) / 1e6
check("Deck half shaft N (kN)", DECK, r"{2} = 4.41\ \text{kN}\)", 4.41, Nn / 1000, 2)
check("Deck half shaft fN (kN)", DECK, r"\(fF_n = 0.9(4.41) = 3.97\ \text{kN}\)", 3.97, fN / 1000, 2)
check("Deck half shaft T (kN m)", DECK, r"= 3.97(0.31) = 1.23\ \text{kN}", 1.23, Th / 1000, 2)
check("Deck half shaft T as substituted (N m)", DECK, r"\dfrac{16(1230)}{\pi(0.025)^3} = 401", 1230, Th, -1)
check("Deck half shaft shear (MPa)", DECK, r"\dfrac{16(1230)}{\pi(0.025)^3} = 401", 401, tau25, 0)
check("Deck half shaft shear, title (MPa)", DECK, "half shaft carries 401 MPa of shear", 401, tau25, 0)
check("Deck half shaft shear, first answer (MPa)", DECK, "About 400 MPa: more than", 400, tau25, -1)
check("Deck shear at 30 mm (MPa)", DECK, "At 30 mm the shear falls to 232 MPa", 232, tau30, 0)
check("Deck half shaft upper bound (MPa)", DECK, "makes 401 MPa an upper bound", 401, tau25, 0)
second("Deck 16(1230)/(pi 0.025^3) also rounds to 401 (MPa)", round(16 * 1230 / (math.pi * 0.025 ** 3) / 1e6), 401.0)
check("Deck halve d: shear grows (times)", DECK, r"It grows 8 times, because", 8, (1 / 0.5) ** 3, 0)
# the bolt shank (same numbers as L2 Example 1): slide 7 sets it up,
# slide 10 builds its circle, slide 11 its angle, slide 12 reads the result
check("Deck bolt sigma_x (MPa)", DECK, r"{113.1} = 265\ \text{MPa}\)", 265, sx, 0)
check("Deck bolt area (mm^2)", DECK, r"{113.1} = 265\ \text{MPa}\)", 113.1, A, 1)
check("Deck bolt tau_xy (MPa)", DECK, r"{\pi (12)^3} = 103\ \text{MPa}\)", 103, txy, 0)
check("Deck circle card sigma_x (MPa)", DECK, r"from slide 7: \(\sigma_x = 265\)", 265, sx, 0)
check("Deck circle card tau_xy (MPa)", DECK, r"\(\tau_{xy} = 103\) MPa. Clockwise shear is plotted up", 103, txy, 0)
check("Deck circle x face (MPa)", DECK, r"Below, at (265, 103).", 265, sx, 0)
check("Deck circle y face shear (MPa)", DECK, r"above, at (0, 103).", 103, txy, 0)
check("Deck bolt C (MPa)", DECK, r"{2} = 133\ \text{MPa}\)", 133, C, 0)
check("Deck bolt R (MPa)", DECK, r"\tau_{xy}^2} = 168\ \text{MPa}\)", 168, R, 0)
check("Deck bolt sigma_1 (MPa)", DECK, r"C \pm R = 301,\ -35\ \text{MPa}\)", 301, s1, 0)
check("Deck bolt sigma_2 (MPa)", DECK, r"C \pm R = 301,\ -35\ \text{MPa}\)", -35, s2, 0)
check("Deck bolt largest in-plane shear (MPa)", DECK, r"\text{in-plane}} = R = 168\ \text{MPa}\)", 168, R, 0)
check("Deck bolt sigma_2 is sigma_3 in L8 (MPa)", DECK, r"(L8), \(-35\) MPa is \(\sigma_3\)", -35, s2, 0)
check("Deck angle question 2phi_p (deg)", DECK, r"\(\sigma_A\) is 37.9 degrees counterclockwise", 37.9, two_p, 1)
check("Deck angle tan 2phi_p", DECK, r"\dfrac{2(103)}{265} = 0.778\)", 0.778, tan2p, 3)
check("Deck angle 2phi_p (deg)", DECK, r"\(2\phi_p = 37.9^\circ\)</div>", 37.9, two_p, 1)
check("Deck angle phi_p (deg)", DECK, r"Half as far: \(\phi_p = 18.9^\circ\)", 18.9, two_p / 2, 1)
check("Deck angle faces carry sigma_1 (MPa)", DECK, r"Those faces carry 301 and \(-35\) MPa", 301, s1, 0)
check("Deck angle faces carry sigma_2 (MPa)", DECK, r"Those faces carry 301 and \(-35\) MPa", -35, s2, 0)
check("Deck result F/A (MPa)", DECK, r"sees \(\sigma_x = F/A = 265\) MPa", 265, sx, 0)
check("Deck result percent", DECK, r"13 percent: \(\sigma_A = 301\) MPa against 265 MPa", 13, (s1 / sx - 1) * 100, 0)
check("Deck result sigma_A (MPa)", DECK, r"13 percent: \(\sigma_A = 301\) MPa against 265 MPa", 301, s1, 0)
check("Deck result planes (deg)", DECK, r"on planes 18.9 degrees from the axis, for as long", 18.9, two_p / 2, 1)
check("Deck bolt sum of rounded principal stresses", DECK, r"266, which is \(\sigma_x + \sigma_y = 265\)", 266, round(s1) + round(s2), 0)
second("Deck bolt Eq. (3-8) at phi_p gives sigma_1 (MPa)", rotate(sx, 0.0, txy, two_p / 2)[0], s1, 1e-9)
second("Deck bolt shear on the principal faces is zero (MPa)", rotate(sx, 0.0, txy, two_p / 2)[1], 0.0, 1e-9)
second("Deck bolt rounded tan 2phi_p from 206/265", round(2 * 103 / 265, 2), round(tan2p, 2))
# the printed link (same numbers as L2 Example 2)
check("Deck link sigma_x (MPa)", DECK, r"\(\sigma_x = 480/96 = 5.0\ \text{MPa}\)", 5.0, sxl, 1)
check("Deck link C = R (MPa)", DECK, r"\(C = R = 2.5\ \text{MPa}\)", 2.5, Rl, 1)
check("Deck link sigma on layers (MPa)", DECK, r"2.5\cos 60^\circ = 3.75\ \text{MPa}\)", 3.75, s30, 2)
check("Deck link tau on layers (MPa)", DECK, r"-2.5\sin 60^\circ = -2.17\ \text{MPa}\)", -2.17, t30, 2)
check("Deck link most shear at 45 deg (MPa)", DECK, r"\(\tau = R = 2.5\) MPa.", 2.5, abs(t45), 1)
# slide 3: a load offset e = h/6 from the centroid of a rectangular bar,
# sigma = (F/A)(1 + 6 e / h) on the near face and (F/A)(1 - 6 e / h) on the far one
e_over_h = 1 / 6
check("Deck offset h/6 doubles the near side", DECK, r"doubles it there and takes the far side to zero", 2, 1 + 6 * e_over_h, 0)
check("Deck offset h/6 takes the far side to zero", DECK, r"doubles it there and takes the far side to zero", 0, 1 - 6 * e_over_h, 0)
bh = (1.0, 2.0)                                                # any b and h
second("Deck offset: F/A + F e c/I with I = b h^3/12 is twice F/A",
       (1 / (bh[0] * bh[1])) + (bh[1] / 6) * (bh[1] / 2) / (bh[0] * bh[1] ** 3 / 12), 2 / (bh[0] * bh[1]), 1e-12)
# slide 9: the widget's second state, -60 / 0 / -40 MPa, drawn at 2 px per MPa
# with sigma = 0 at x = 650 and tau = 0 at y = 230 in a 1000 x 460 view box
Cw, Rw, s1w, s2w = mohr(-60.0, 0.0, -40.0)
second("Deck widget state circle stays inside the view box, left (px)", float(650 + 2 * s2w >= 428), 1.0)
second("Deck widget state circle stays inside the view box, right (px)", float(650 + 2 * s1w <= 945), 1.0)
second("Deck widget state circle stays inside the view box, height (px)", float(230 - 2 * Rw >= 12 and 230 + 2 * Rw <= 445), 1.0)
second("Deck widget state arrows fit beside the element (px)", float(0.9 * max(abs(s1w), abs(s2w)) <= 109), 1.0)
second("Deck widget state is not Homework 1 Problem 3's (80, -40, 30)", float((-60.0, 0.0, -40.0) != (80.0, -40.0, 30.0)), 1.0)
# pure shear, 87 MPa
check("Deck pure shear principal stresses (MPa)", DECK, r"\pm\,\tau_{xy} = \pm 87\ \text{MPa}\)", 87, rotate(0, 0, 87.0, 45)[0], 0)
check("Deck pure shear ranked sigma_3 (MPa)", DECK, r"\(\sigma_3 = -87\) MPa. The largest", -87, rotate(0, 0, 87.0, 135)[0], 0)
second("Deck pure shear at 135 deg (MPa)", rotate(0, 0, 87.0, 135)[0], -87.0, 1e-9)
second("Deck pure shear largest shear (sigma_1 - sigma_3)/2 (MPa)", (87.0 - (-87.0)) / 2, 87.0, 1e-12)

# ---------------------------------------------- interactive pieces (check_week01_pieces.py)
import check_week01_pieces
check_week01_pieces.run(check, second)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<34} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<34} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
