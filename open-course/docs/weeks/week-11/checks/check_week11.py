"""Recompute every number stated in Week 11 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: the general two-material pressure equation against the
same-material one, the three-principal-stress von Mises form, a numerical
integral over a curved section, the tan(lambda + phi) form of the screw
torque, or the proportionality of a result to its load. The three pre-class
presentations are checked by deck_checks_week11.py, which this script runs
too. Exits non-zero on any mismatch or any text not found.

Run from anywhere:  python check_week11.py
"""
import math
import sys
from pathlib import Path

WEEK = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True       # keep __pycache__ out of the site folder
sys.path.insert(0, str(Path(__file__).resolve().parent))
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


def simpson(fun, a, b, n=4000):
    h = (b - a) / n
    s = fun(a) + fun(b)
    for k in range(1, n):
        s += (4 if k % 2 else 2) * fun(a + k * h)
    return s * h / 3


def p_same(E, delta, R, ro, ri=0.0):
    """Contact pressure, both members of one material (Shigley 3-16)."""
    return E * delta / (2 * R ** 3) * ((ro ** 2 - R ** 2) * (R ** 2 - ri ** 2)
                                       / (ro ** 2 - ri ** 2))


def p_general(delta, R, ro, ri, Eo, nuo, Ei, nui):
    """Contact pressure, two materials."""
    outer = R / Eo * ((ro ** 2 + R ** 2) / (ro ** 2 - R ** 2) + nuo)
    if ri == 0:
        inner = R / Ei * (1 - nui)
    else:
        inner = R / Ei * ((R ** 2 + ri ** 2) / (R ** 2 - ri ** 2) - nui)
    return delta / (outer + inner)


def vm2(s1, s2):
    return math.sqrt(s1 ** 2 - s1 * s2 + s2 ** 2)


def vm3(s1, s2, s3):
    return math.sqrt(((s1 - s2) ** 2 + (s2 - s3) ** 2 + (s3 - s1) ** 2) / 2)


def curved(M, F, A, e, rn, ci, co, ri, ro):
    """Inner and outer fiber stresses, M about the centroidal axis, positive
    opening the curve, plus F/A."""
    return M * ci / (A * e * ri) + F / A, -M * co / (A * e * ro) + F / A


def rect_rn(h, ri, ro):
    return h / math.log(ro / ri)


def round_rn(rc, d):
    return 0.5 * (rc + math.sqrt(rc ** 2 - d ** 2 / 4))


def screw(F, dm, l, f):
    TR = F * dm / 2 * (l + math.pi * f * dm) / (math.pi * dm - f * l)
    TL = F * dm / 2 * (math.pi * f * dm - l) / (math.pi * dm + f * l)
    return TR, TL


L29, L30, L31 = ("l29-press-and-shrink-fits.md", "l30-curved-beams.md",
                 "l31-threads-torque-preload.md")
HW, KEY = "homework-10.md", "homework-10-key.md"

# ======================================================================= L29
# ---------------------------------------------- Example 1, thrust collar
E, Sy = 207000.0, 530.0
d, D, l_c, dia_int = 50.0, 80.0, 20.0, 0.050
R, ro = d / 2, D / 2
delta = dia_int / 2
p1 = p_same(E, delta, R, ro)
st1 = p1 * (ro ** 2 + R ** 2) / (ro ** 2 - R ** 2)
vm1 = vm2(st1, -p1)
F1 = math.pi * 0.12 * p1 * l_c * d
dT = (dia_int + 0.025) / (12e-6 * d)
check("L29 Ex1 p (MPa)", L29, r"\left(1 - \dfrac{25^2}{40^2}\right) = 63.1", 63.1, p1, 1)
check("L29 Ex1 hoop at bore (MPa)", L29, r"= 143.9\ \text{MPa}$", 143.9, st1, 1)
check("L29 Ex1 ratio 2225/975", L29, r"\left(\dfrac{2225}{975}\right)", 2225 / 975,
      (ro ** 2 + R ** 2) / (ro ** 2 - R ** 2), 6)
check("L29 Ex1 von Mises (MPa)", L29, r"63.1^2} = 183.8", 183.8, vm1, 1)
check("L29 Ex1 n yield", L29, r"so $n = 530/183.8 = 2.88$", 2.88, Sy / vm1, 2)
check("L29 Ex1 holding force (kN)", L29, r"(50\ \text{mm}) = 23.8\ \text{kN}$", 23.8, F1 / 1000, 1)
check("L29 Ex1 n slip", L29, r"$23.8/8.0 = 2.97$", 2.97, F1 / 8000, 2)
check("L29 Ex1 heating (C)", L29, r"(50)} = 125\ °\text{C}$", 125, dT, 0)
second("L29 Ex1 p from the two-material equation", p_general(delta, R, ro, 0, E, 0.3, E, 0.3), p1, 1e-9)
second("L29 Ex1 von Mises, three principal stresses", vm3(st1, 0, -p1), vm1, 1e-9)
# check-yourself 1: band 0.035 to 0.065 mm
pl, pt = p_same(E, 0.035 / 2, R, ro), p_same(E, 0.065 / 2, R, ro)
check("L29 Q1 p loosest (MPa)", L29, r"$p = 63.1(0.035/0.050) = 44.1$", 44.1, pl, 1)
check("L29 Q1 F loosest (kN)", L29, r"$F = 23.8(0.7) = 16.6$ kN", 16.6, math.pi * 0.12 * pl * l_c * d / 1000, 1)
check("L29 Q1 p tightest (MPa)", L29, r"$p = 63.1(1.3) = 82.0$ MPa", 82.0, pt, 1)
vmt = vm2(pt * (ro ** 2 + R ** 2) / (ro ** 2 - R ** 2), -pt)
check("L29 Q1 von Mises tightest (MPa)", L29, r"\sigma' = 183.8(1.3) = 238.9", 238.9, vmt, 1)
check("L29 Q1 n tightest", L29, r"$n = 530/238.9 = 2.22$", 2.22, Sy / vmt, 2)
check("L29 Q1 heating, tightest (C)", L29, r"(50)] = 150$ °C", 150, (0.065 + 0.025) / (12e-6 * d), 0)
second("L29 Q1 holding force is linear in the interference", math.pi * 0.12 * pl * l_c * d, F1 * 0.7, 1e-6)

# ---------------------------------------------- Example 2, bronze bushing
dl2, R2, ro2, ri2 = 0.025, 15.0, 30.0, 12.0
Eo, nuo, Ei, nui = 71000.0, 0.33, 110000.0, 0.34
term_o = R2 / Eo * ((ro2 ** 2 + R2 ** 2) / (ro2 ** 2 - R2 ** 2) + nuo)
term_i = R2 / Ei * ((R2 ** 2 + ri2 ** 2) / (R2 ** 2 - ri2 ** 2) - nui)
p2 = dl2 / (term_o + term_i)
st_o = p2 * (ro2 ** 2 + R2 ** 2) / (ro2 ** 2 - R2 ** 2)
st_i = -p2 * (R2 ** 2 + ri2 ** 2) / (R2 ** 2 - ri2 ** 2)
st_bore = -2 * p2 * R2 ** 2 / (R2 ** 2 - ri2 ** 2)
u_bore = ri2 * st_bore / Ei
F2 = math.pi * 0.10 * p2 * 20.0 * 30.0
check("L29 Ex2 housing term (1e-4 mm/MPa)", L29, r"= 4.218 \times 10^{-4}", 4.218, term_o * 1e4, 3)
check("L29 Ex2 bushing term (1e-4 mm/MPa)", L29, r"= 5.748 \times 10^{-4}", 5.748, term_i * 1e4, 3)
check("L29 Ex2 ratio 1.667", L29, r"(1.667 + 0.33)", 1.667, (ro2 ** 2 + R2 ** 2) / (ro2 ** 2 - R2 ** 2), 3)
check("L29 Ex2 ratio 4.556", L29, r"(4.556 - 0.34)", 4.556, (R2 ** 2 + ri2 ** 2) / (R2 ** 2 - ri2 ** 2), 3)
check("L29 Ex2 p (MPa)", L29, r"= 25.1\ \text{MPa}$", 25.1, p2, 1)
check("L29 Ex2 housing hoop (MPa)", L29, r"= 25.1(1.667) = 41.8$", 41.8, st_o, 1)
check("L29 Ex2 bushing hoop at interface (MPa)", L29, r"= -25.1(4.556) = -114$", -114, st_i, 0)
check("L29 Ex2 bushing hoop at bore (MPa)", L29, r"{225 - 144} = -139$", -139, st_bore, 0)
check("L29 Ex2 bore closes, radius (mm)", L29, r"110\,000 = 0.015$ mm", 0.015, -u_bore, 3)
check("L29 Ex2 bore closes, diameter (mm)", L29, "on the radius, 0.030 mm on the diameter", 0.030, -2 * u_bore, 3)
check("L29 Ex2 press force (kN)", L29, r"(30\ \text{mm}) = 4.73\ \text{kN}$", 4.73, F2 / 1000, 2)
second("L29 Ex2 interference closes: housing grows + bushing shrinks = delta",
       p2 * term_o + p2 * term_i, dl2, 1e-12)
# bore hoop from the Lame solution for external pressure p on (ri2, R2)
lame_t = lambda r, a, b_, pi_, po: (pi_ * a ** 2 - po * b_ ** 2
                                   - a ** 2 * b_ ** 2 * (po - pi_) / r ** 2) / (b_ ** 2 - a ** 2)
second("L29 Ex2 bore hoop, general Lame form at r = r_i", lame_t(ri2, ri2, R2, 0.0, p2), st_bore, 1e-9)
second("L29 Ex2 interface hoop, general Lame form at r = R", lame_t(R2, ri2, R2, 0.0, p2), st_i, 1e-9)
# check-yourself 3: steel housing
term_s = R2 / 207000.0 * ((ro2 ** 2 + R2 ** 2) / (ro2 ** 2 - R2 ** 2) + 0.30)
p3 = dl2 / (term_s + term_i)
check("L29 Q3 steel housing term (1e-4)", L29, r"= 1.425 \times 10^{-4}$", 1.425, term_s * 1e4, 3)
check("L29 Q3 p steel housing (MPa)", L29, r"\times 10^{4} = 34.8$ MPa", 34.8, p3, 1)
check("L29 Q3 percent higher", L29, "34.8$ MPa, 39 percent higher", 39, (p3 / p2 - 1) * 100, 0)

# ======================================================================= L30
# ---------------------------------------------- Example 1, hoist hook
dh, rih, Fh, Syh = 25.0, 25.0, 5000.0, 310.0
rch, roh = rih + dh / 2, rih + dh
Ah = math.pi * dh ** 2 / 4
rnh = round_rn(rch, dh)
eh, cih, coh = rch - rnh, rnh - rih, roh - rnh
Mh = Fh * rch
si_h, so_h = curved(Mh, Fh, Ah, eh, rnh, cih, coh, rih, roh)
Ih = math.pi * dh ** 4 / 64
straight_h = Mh * (dh / 2) / Ih
check("L30 Ex1 r_c (mm)", L30, r"$r_c = r_i + d/2 = 37.5$ mm", 37.5, rch, 1)
check("L30 Ex1 A (mm^2)", L30, r"A = \pi d^2/4 = 490.9", 490.9, Ah, 1)
check("L30 Ex1 r_n (mm)", L30, r"12.5^2}\right) = 36.428$ mm", 36.428, rnh, 3)
check("L30 Ex1 e (mm)", L30, r"so $e = 1.0723$ mm", 1.0723, eh, 4)
check("L30 Ex1 c_i (mm)", L30, r"$c_i = 11.428$ mm", 11.428, cih, 3)
check("L30 Ex1 c_o (mm)", L30, r"$c_o = 13.572$ mm", 13.572, coh, 3)
check("L30 Ex1 M (N mm)", L30, r"= 187\,500\ \text{N mm}$", 187500, Mh, 0)
check("L30 Ex1 F/A (MPa)", L30, r"$F/A = 10.2$ MPa", 10.2, Fh / Ah, 1)
check("L30 Ex1 inner bending (MPa)", L30, r"+ 10.2 = 162.8 + 10.2 = 173.0", 162.8, si_h - Fh / Ah, 1)
check("L30 Ex1 inner total (MPa)", L30, r"= 162.8 + 10.2 = 173.0\ \text{MPa}$", 173.0, si_h, 1)
check("L30 Ex1 outer bending (MPa)", L30, r"= -96.7 + 10.2 = -86.5", -96.7, so_h - Fh / Ah, 1)
check("L30 Ex1 outer total (MPa)", L30, r"= -96.7 + 10.2 = -86.5\ \text{MPa}$", -86.5, so_h, 1)
check("L30 Ex1 n", L30, r"$n = S_y/\sigma_i = 310/173.0 = 1.79$", 1.79, Syh / si_h, 2)
check("L30 Ex1 straight Mc/I (MPa)", L30, r"+ 10.2 = 122.2 + 10.2 = 132.4$ MPa", 122.2, straight_h, 1)
check("L30 Ex1 straight total (MPa)", L30, r"= 122.2 + 10.2 = 132.4$ MPa", 132.4, straight_h + Fh / Ah, 1)
check("L30 Ex1 curvature raises stress (%)", L30, "inner fiber's stress by 31 percent", 31,
      (si_h / (straight_h + Fh / Ah) - 1) * 100, 0)
# r_n by numerical integration of dA/r over the circle
rn_num = Ah / simpson(lambda r: 2 * math.sqrt(max((dh / 2) ** 2 - (r - rch) ** 2, 0.0)) / r, rih, roh, 20000)
second("L30 Ex1 r_n by integrating dA/r", rn_num, rnh, 2e-3)
# zero net force and moment M from the bending stress (sigma = M(rn - r)/(A e r))
dA = lambda r: 2 * math.sqrt(max((dh / 2) ** 2 - (r - rch) ** 2, 0.0))
sb = lambda r: Mh * (rnh - r) / (Ah * eh * r)
second("L30 Ex1 bending stress sums to zero force (N)", simpson(lambda r: sb(r) * dA(r), rih, roh, 20000), 0.0, 5.0)
second("L30 Ex1 bending stress gives M about the centroid (N mm)",
       simpson(lambda r: sb(r) * dA(r) * (rch - r), rih, roh, 20000), Mh, 0.002 * Mh)
# check-yourself 3: tighter bowl, r_i = 15 mm
ri3 = 15.0
rc3, ro3 = ri3 + dh / 2, ri3 + dh
rn3 = round_rn(rc3, dh)
e3 = rc3 - rn3
M3 = Fh * rc3
si3, _ = curved(M3, Fh, Ah, e3, rn3, rn3 - ri3, ro3 - rn3, ri3, ro3)
check("L30 Q3 r_n (mm)", L30, r"$r_n = 25.997$ mm", 25.997, rn3, 3)
check("L30 Q3 e (mm)", L30, r"$e = 1.5026$ mm", 1.5026, e3, 4)
check("L30 Q3 inner stress (MPa)", L30, "It falls, to 146.9 MPa", 146.9, si3, 1)
check("L30 Q3 bending factor, tight bowl", L30, "stress is now 1.52 times", 1.52,
      (si3 - Fh / Ah) / (M3 * (dh / 2) / Ih), 2)
check("L30 Q3 bending factor, Example 1", L30, r"times $Mc/I$, against 1.33", 1.33,
      (si_h - Fh / Ah) / straight_h, 2)
check("L30 Q3 moment drop (%)", L30, "drops 27 percent", 27, (1 - M3 / Mh) * 100, 0)
check("L30 Q2 neutral axis inside the centroid (mm)", L30, "the neutral axis sits 1.07 mm", 1.07, eh, 2)

# ---------------------------------------------- Example 2, shelf bracket
b, h, rib, W, Syb = 40.0, 6.0, 6.0, 200.0, 210.0
rob, rcb = rib + h, rib + h / 2
Ab = b * h
rnb = rect_rn(h, rib, rob)
eb, cib, cob = rcb - rnb, rnb - rib, rob - rnb
arm = 120.0 - h / 2
Mb = -W * arm
si_b, so_b = curved(Mb, -W, Ab, eb, rnb, cib, cob, rib, rob)
straight_b = 6 * abs(Mb) / (b * h ** 2)
check("L30 Ex2 A (mm^2)", L30, r"$A = bh = 240\ \text{mm}^2$", 240, Ab, 0)
check("L30 Ex2 r_n (mm)", L30, r"{\ln 2} = 8.6562$ mm", 8.6562, rnb, 4)
check("L30 Ex2 e (mm)", L30, r"$e = 0.3438$ mm", 0.3438, eb, 4)
check("L30 Ex2 c_i (mm)", L30, r"$c_i = 2.6562$ mm", 2.6562, cib, 4)
check("L30 Ex2 c_o (mm)", L30, r"$c_o = 3.3438$ mm", 3.3438, cob, 4)
check("L30 Ex2 lever arm (mm)", L30, r"$120 - 3 = 117$ mm", 117, arm, 0)
check("L30 Ex2 M (N mm)", L30, r"= -23\,400\ \text{N mm}$", -23400, Mb, 0)
check("L30 Ex2 -W/A (MPa)", L30, r"$-W/A = -0.83$ MPa", -0.83, -W / Ab, 2)
check("L30 Ex2 inside bending (MPa)", L30, r"- 0.83 = -125.5 - 0.8 = -126.4", -125.5, si_b + W / Ab, 1)
check("L30 Ex2 inside total (MPa)", L30, r"= -125.5 - 0.8 = -126.4\ \text{MPa}$", -126.4, si_b, 1)
check("L30 Ex2 outside bending (MPa)", L30, r"- 0.83 = 79.0 - 0.8 = 78.2", 79.0, so_b + W / Ab, 1)
check("L30 Ex2 outside total (MPa)", L30, r"= 79.0 - 0.8 = 78.2\ \text{MPa}$", 78.2, so_b, 1)
check("L30 Ex2 n", L30, r"$n = S_y/|\sigma_i| = 210/126.4 = 1.66$", 1.66, Syb / abs(si_b), 2)
check("L30 Ex2 straight bar (MPa)", L30, r"$6|M|/(bh^2) = 97.5$ MPa", 97.5, straight_b, 1)
check("L30 Ex2 bend raises stress (%)", L30, "the inner fiber's stress by 29 percent", 29,
      (abs(si_b + W / Ab) / straight_b - 1) * 100, 0)
rn_num_b = Ab / simpson(lambda r: b / r, rib, rob)
second("L30 Ex2 r_n by integrating dA/r", rn_num_b, rnb, 1e-6)
# the moment along the bend is largest at the leg end (phi = 0)
Mphi = [W * (120.0 - (rib + h + 0.0) + rcb * math.cos(math.radians(a))) for a in range(0, 91)]
second("L30 Ex2 largest |M| along the bend is at the leg end (N mm)", max(Mphi), abs(Mb), 1e-9)
# check-yourself 1: sharp bend, r_i = 2 mm
ri4 = 2.0
ro4, rc4 = ri4 + h, ri4 + h / 2
rn4 = rect_rn(h, ri4, ro4)
e4 = rc4 - rn4
si4, _ = curved(Mb, -W, Ab, e4, rn4, rn4 - ri4, ro4 - rn4, ri4, ro4)
check("L30 Q1 r_n (mm)", L30, r"$r_n = 6/\ln 4 = 4.3281$ mm", 4.3281, rn4, 4)
check("L30 Q1 e (mm)", L30, r"so $e = 0.6719$ mm", 0.6719, e4, 4)
check("L30 Q1 c_i (mm)", L30, r"$c_i = 2.3281$ mm", 2.3281, rn4 - ri4, 4)
check("L30 Q1 inside bending (MPa)", L30, r"$\sigma_i = -168.9 - 0.8 = -169.7$", -168.9, si4 + W / Ab, 1)
check("L30 Q1 inside total (MPa)", L30, r"-168.9 - 0.8 = -169.7$ MPa", -169.7, si4, 1)
check("L30 Q1 increase (%)", L30, "-169.7$ MPa, 34 percent more", 34, (si4 / si_b - 1) * 100, 0)
# when r_c = 10 h, Mc/I is within about 4 percent of the curved-beam inner stress
rc10 = 10 * h
ri10, ro10 = rc10 - h / 2, rc10 + h / 2
rn10 = rect_rn(h, ri10, ro10)
ratio10 = ((rn10 - ri10) / (Ab * (rc10 - rn10) * ri10)) / (6 / (b * h ** 2))
check("L30 when r_c = 10h, within about 3 percent", L30, "about 3 percent for a rectangle", 3,
      (ratio10 - 1) * 100, 0)

# ======================================================================= L31
# ---------------------------------------------- Example 1, lead screw
Fg, dm, f = 20.0, 7.0, 0.15
TR8, TL8 = screw(Fg, dm, 8.0, f)
TR2, TL2 = screw(Fg, dm, 2.0, f)
lam8 = math.degrees(math.atan(8.0 / (math.pi * dm)))
lam2 = math.degrees(math.atan(2.0 / (math.pi * dm)))
check("L31 Ex1 tan lambda", L31, r"{\pi(7)} = 0.364$", 0.364, 8.0 / (math.pi * dm), 3)
check("L31 Ex1 lambda (deg)", L31, r"$\lambda = 20.0°$", 20.0, lam8, 1)
check("L31 Ex1 friction angle (deg)", L31, r"\tan^{-1} 0.15 = 8.5°$", 8.5, math.degrees(math.atan(f)), 1)
check("L31 Ex1 pi f d_m (mm)", L31, r"(7\ \text{mm}) = 3.30$ mm", 3.30, math.pi * f * dm, 2)
check("L31 Ex1 T_L (N mm)", L31, r"= -14.2\ \text{N mm}$", -14.2, TL8, 1)
check("L31 Ex1 T_R (N mm)", L31, r"= 38.0\ \text{N mm}$", 38.0, TR8, 1)
check("L31 Ex1 2 pi T_R", L31, r"$Fl/(2\pi T_R) = 160/239.0", 239.0, 2 * math.pi * TR8, 1)
check("L31 Ex1 efficiency (%)", L31, r"160/239.0 = 67$ percent", 67, Fg * 8 / (2 * math.pi * TR8) * 100, 0)
check("L31 Ex1 TR8x2 T_L (N mm)", L31, r"$T_L = +4.08$ N mm", 4.08, TL2, 2)
check("L31 Ex1 TR8x2 lambda (deg)", L31, r"$\lambda = 5.2°$", 5.2, lam2, 1)
check("L31 Ex1 TR8x2 T_R (N mm)", L31, r"$T_R = 17.1$ N mm", 17.1, TR2, 1)
check("L31 Ex1 TR8x2 efficiency (%)", L31, "its efficiency is 37 percent", 37, Fg * 2 / (2 * math.pi * TR2) * 100, 0)
check("L31 Ex1 sec 15 deg", L31, r"$\sec 15° = 1.035$", 1.035, 1 / math.cos(math.radians(15)), 3)
phi = math.atan(f)
second("L31 Ex1 T_R by tan(lambda + phi) (N mm)", Fg * dm / 2 * math.tan(math.atan(8 / (math.pi * dm)) + phi), TR8, 1e-9)
second("L31 Ex1 T_L by tan(phi - lambda) (N mm)", Fg * dm / 2 * math.tan(phi - math.atan(8 / (math.pi * dm))), TL8, 1e-9)
second("L31 Ex1 self-locking <=> phi > lambda (TR8x2)", float(phi > math.atan(2 / (math.pi * dm))), 1.0)

# ---------------------------------------------- Example 2, pump cover bolts
At, Sp, K, dn, pitch = 157.0, 600.0, 0.20, 16.0, 2.0
Fp = At * Sp
Fi = 0.75 * Fp
T = K * Fi * dn / 1000
lead_term = Fi * pitch / (2 * math.pi) / 1000
check("L31 Ex2 F_p (kN)", L31, r"(600\ \text{MPa}) = 94.2\ \text{kN}$", 94.2, Fp / 1000, 1)
check("L31 Ex2 F_i (kN)", L31, r"$F_i = 0.75 F_p = 70.7$ kN", 70.7, Fi / 1000, 1)
check("L31 Ex2 F_i (N) in the torque line", L31, r"0.20(70\,650\ \text{N})", 70650, Fi, 0)
check("L31 Ex2 stress at preload (MPa)", L31, r"$F_i/A_t = 450$ MPa", 450, Fi / At, 0)
check("L31 Ex2 torque (N m)", L31, r"(0.016\ \text{m}) = 226\ \text{N m}$", 226, T, 0)
check("L31 Ex2 lead term (N m)", L31, r"/(2\pi) = 22.5$ N m", 22.5, lead_term, 1)
check("L31 Ex2 lead share (%)", L31, "22.5$ N m, 10 percent of the", 10, lead_term / T * 100, 0)
check("L31 Ex2 friction share (%)", L31, "90 percent, which is why", 90, (1 - lead_term / T) * 100, 0)
second("L31 Ex2 lead share = p/(2 pi K d), preload-free", lead_term / T, pitch / (2 * math.pi * K * dn), 1e-12)
Fi9 = 0.90 * Fp
check("L31 Q2 F_i permanent (kN)", L31, r"0.90(94.2) = 84.8$ kN", 84.8, Fi9 / 1000, 1)
check("L31 Q2 torque permanent (N m)", L31, r"(0.016) = 271$ N m", 271, K * Fi9 * dn / 1000, 0)
second("L31 Q2 torque scales with preload (N m)", K * Fi9 * dn / 1000, T * 0.90 / 0.75, 1e-9)

# ======================================================= Homework 10 and key
# ---------------------------------------------- P1 sprocket
Rs, ros, ls, ds = 5.0, 15.0, 15.0, 10.0
k_p = E / (2 * Rs) * (1 - Rs ** 2 / ros ** 2)          # MPa per mm of delta
pL, pT, pN = k_p * 0.005, k_p * 0.015, k_p * 0.010
T_of = lambda p: math.pi / 2 * 0.15 * p * ls * ds ** 2
ratio_t = (ros ** 2 + Rs ** 2) / (ros ** 2 - Rs ** 2)
vm_of = lambda p: vm2(ratio_t * p, -p)
check("Key P1 MPa per mm", KEY, r"= (18\,400\ \text{MPa/mm})\,\delta$", 18400, k_p, 0)
check("Key P1 p loosest (MPa)", KEY, r"$p = (18\,400)(0.005) = 92.0$ MPa", 92.0, pL, 1)
check("Key P1 T loosest (N mm)", KEY, r"= 32\,515\ \text{N mm} = 32.5\ \text{N m}$", 32515, T_of(pL), 0)
check("Key P1 T loosest (N m)", KEY, "holds 32.5 N m, enough", 32.5, T_of(pL) / 1000, 1)
check("Key P1 p tightest (MPa)", KEY, r"$p = (18\,400)(0.015) = 276$ MPa", 276, pT, 0)
check("Key P1 hoop tightest (MPa)", KEY, r"{225 - 25} = 345\ \text{MPa}$", 345, ratio_t * pT, 0)
check("Key P1 von Mises tightest (MPa)", KEY, r"+ 276^2} = 538.9\ \text{MPa}$", 538.9, vm_of(pT), 1)
check("Key P1 n tightest", KEY, r"{538.9} = 0.98$", 0.98, Sy / vm_of(pT), 2)
check("Key P1 answer von Mises (MPa)", KEY, "stress of 539 MPa at the hub bore", 539, vm_of(pT), 0)
pmin = 30000 / (math.pi / 2 * 0.15 * ls * ds ** 2)
check("Key P1 p_min (MPa)", KEY, r"(100)\ \text{mm}^3} = 84.9\ \text{MPa}$", 84.9, pmin, 1)
check("Key P1 delta_min (mm)", KEY, r"$\delta_{\min} = 84.9/18\,400 = 0.00461$", 0.00461, pmin / k_p, 5)
check("Key P1 window low (mm)", KEY, "of 0.0092 mm.", 0.0092, 2 * pmin / k_p, 4)
factor = vm_of(1.0)
pmax = Sy / (1.5 * factor)
check("Key P1 von Mises factor", KEY, r"$\sigma' = 1.953\,p$", 1.953, factor, 3)
check("Key P1 1.5 x 1.953", KEY, r"\dfrac{530}{2.929}", 2.929, 1.5 * factor, 3)
check("Key P1 p_max (MPa)", KEY, r"{2.929} = 181.0\ \text{MPa}$", 181.0, pmax, 1)
check("Key P1 delta_max (mm)", KEY, r"$\delta_{\max} = 181.0/18\,400 = 0.00983$", 0.00983, pmax / k_p, 5)
check("Key P1 window high (mm)", KEY, "0.0197 mm.", 0.0197, 2 * pmax / k_p, 4)
check("Key P1 MSS n tightest", KEY, "it gives $n = 0.85$", 0.85, Sy / (pT * (ratio_t + 1)), 2)
check("Key P1 MSS window high (mm)", KEY, "0.0171 mm.", 0.0171, 2 * Sy / (1.5 * (ratio_t + 1)) / k_p, 4)
check("Key P1 sanity 3 x T (N m)", KEY, r"$3 \times 32.5 = 97.5$ N m", 97.5, 3 * T_of(pL) / 1000, 1)
check("Key P1 sanity loosest von Mises (MPa)", KEY, r"$3 \times 179.6 = 538.9$ MPa", 179.6, vm_of(pL), 1)
check("Key P1 sanity 3-stress von Mises (MPa)", KEY, r"(621)^2\right]/2} = 538.9$", 538.9, vm3(ratio_t * pT, 0, -pT), 1)
second("Key P1 p from the general equation (MPa)", p_same(E, 0.005, Rs, ros), pL, 1e-9)
second("Key P1 the drawn band 0.010 to 0.019 sits in the window",
       float(2 * pmin / k_p <= 0.010 and 0.019 <= 2 * pmax / k_p), 1.0)

# ---------------------------------------------- P2 C-clamp
bc, hc, ric, roc, Fc, Syc = 8.0, 20.0, 10.0, 30.0, 2000.0, 530.0
Ac, rcc = bc * hc, (ric + roc) / 2
rnc = rect_rn(hc, ric, roc)
ec, cic, coc = rcc - rnc, rnc - ric, roc - rnc
a_c = rcc + (40.0 - ric)            # centroid to center + center to screw line
Mc_ = Fc * a_c
si_c, so_c = curved(Mc_, Fc, Ac, ec, rnc, cic, coc, ric, roc)
check("Key P2 A (mm^2)", KEY, r"$A = bh = (8)(20) = 160\ \text{mm}^2$", 160, Ac, 0)
check("Key P2 r_n (mm)", KEY, r"{\ln(30/10)} = 18.20\ \text{mm}$", 18.20, rnc, 2)
check("Key P2 e (mm)", KEY, r"$e = r_c - r_n = 1.795$ mm", 1.795, ec, 3)
check("Key P2 c_i (mm)", KEY, r"$c_i = r_n - r_i = 8.205$ mm", 8.205, cic, 3)
check("Key P2 c_o (mm)", KEY, r"$c_o = r_o - r_n = 11.795$ mm", 11.795, coc, 3)
check("Key P2 lever arm (mm)", KEY, r"$a = 20 + 30 = 50$ mm", 50, a_c, 0)
check("Key P2 M (N mm)", KEY, r"= 100\,000\ \text{N mm}$, opening", 100000, Mc_, 0)
check("Key P2 inner bending (MPa)", KEY, r"{160} = 285.6 + 12.5 = 298.1", 285.6, si_c - Fc / Ac, 1)
check("Key P2 inner total (MPa)", KEY, r"= 285.6 + 12.5 = 298.1\ \text{MPa}$", 298.1, si_c, 1)
check("Key P2 outer bending (MPa)", KEY, r"+ 12.5 = -136.9 + 12.5 = -124.4", -136.9, so_c - Fc / Ac, 1)
check("Key P2 outer total (MPa)", KEY, r"= -136.9 + 12.5 = -124.4\ \text{MPa}$", -124.4, so_c, 1)
check("Key P2 n", KEY, r"{298.1} = 1.78$, below 2", 1.78, Syc / si_c, 2)
check("Key P2 stress per newton (MPa/N)", KEY, r"$\sigma_i/F = 298.1/2000 = 0.1491$", 0.1491, si_c / Fc, 4)
Fmax_c = Syc / (2 * si_c / Fc)
check("Key P2 F_max (N)", KEY, r"= 1778\ \text{N} = 1.78\ \text{kN}$", 1778, Fmax_c, 0)
check("Key P2 answer F_max (kN)", KEY, "$n = 2$ is 1.78 kN", 1.78, Fmax_c / 1000, 2)
check("Key P2 straight beam (MPa)", KEY, r"+ 12.5 = 187.5 + 12.5 = 200$", 187.5, Mc_ * (hc / 2) / (bc * hc ** 3 / 12), 1)
check("Key P2 curved / straight", KEY, "285.6 MPa, is 1.52", 1.52, (si_c - Fc / Ac) / (Mc_ * (hc / 2) / (bc * hc ** 3 / 12)), 2)
check("Key P2 answer sigma_i (MPa)", KEY, r"$\sigma_i = 298$ MPa, so $n = 1.78$", 298, si_c, 0)
rn_num_c = Ac / simpson(lambda r: bc / r, ric, roc)
second("Key P2 r_n by integrating dA/r (mm)", rn_num_c, rnc, 1e-6)
sbc = lambda r: Mc_ * (rnc - r) / (Ac * ec * r)
second("Key P2 bending stress sums to zero force (N)", simpson(lambda r: sbc(r) * bc, ric, roc), 0.0, 1e-3)
second("Key P2 bending stress gives M about the centroid (N mm)",
       simpson(lambda r: sbc(r) * bc * (rcc - r), ric, roc), Mc_, 1e-3)
second("Key P2 rating keeps n = 2 (MPa)", si_c * Fmax_c / Fc, Syc / 2, 1e-9)

# ---------------------------------------------- P3 bench vise
Fv, dv, pv, dc, fv, Lh = 4000.0, 22.0, 5.0, 30.0, 0.15, 200.0
dmv = dv - pv / 2
TRv, TLv = screw(Fv, dmv, pv, fv)
Tcv = Fv * fv * dc / 2
Tv = TRv + Tcv
check("Key P3 d_m (mm)", KEY, r"$d_m = d - p/2 = 22 - 2.5 = 19.5$ mm", 19.5, dmv, 1)
check("Key P3 F d_m / 2 (N mm)", KEY, r"= (39\,000)\dfrac{14.189}{60.511}", 39000, Fv * dmv / 2, 0)
check("Key P3 numerator (mm)", KEY, r"\dfrac{14.189}{60.511}", 14.189, pv + math.pi * fv * dmv, 3)
check("Key P3 denominator (mm)", KEY, r"{60.511} = 9145", 60.511, math.pi * dmv - fv * pv, 3)
check("Key P3 T_R (N mm)", KEY, r"{60.511} = 9145\ \text{N mm}$", 9145, TRv, 0)
check("Key P3 T_c (N mm)", KEY, r"{2} = 9000\ \text{N mm}$", 9000, Tcv, 0)
check("Key P3 T (N mm)", KEY, r"$T = T_R + T_c = 18\,145\ \text{N mm}", 18145, Tv, 0)
check("Key P3 T (N m)", KEY, r"18\,145\ \text{N mm} = 18.1\ \text{N m}$", 18.1, Tv / 1000, 1)
check("Key P3 handle force (N)", KEY, r"{200} = 90.7\ \text{N}$", 90.7, Tv / Lh, 1)
check("Key P3 answer handle force (N)", KEY, "push with **90.7 N**", 90.7, Tv / Lh, 1)
check("Key P3 pi f d_m (mm)", KEY, r"$\pi f d_m = \pi(0.15)(19.5) = 9.19$ mm", 9.19, math.pi * fv * dmv, 2)
check("Key P3 T_L thread only (N mm)", KEY, r"{61.261 + 0.75} = 2635\ \text{N mm}$", 2635, TLv, 0)
check("Key P3 lead angle (deg)", KEY, r"{\pi(19.5)} = 4.67°$", 4.67, math.degrees(math.atan(pv / (math.pi * dmv))), 2)
check("Key P3 friction angle (deg)", KEY, r"\arctan 0.15 = 8.53°$", 8.53, math.degrees(math.atan(fv)), 2)
check("Key P3 lambda + phi (deg)", KEY, r"\tan 13.20° = 9145$", 13.20,
      math.degrees(math.atan(pv / (math.pi * dmv)) + math.atan(fv)), 2)
check("Key P3 efficiency (%)", KEY, r"18\,145) = 17.5$ percent", 17.5, Fv * pv / (2 * math.pi * Tv) * 100, 1)
second("Key P3 T_R by tan(lambda + phi) (N mm)",
       Fv * dmv / 2 * math.tan(math.atan(pv / (math.pi * dmv)) + math.atan(fv)), TRv, 1e-9)
second("Key P3 sum of the torques by hand (N m)", (TRv + Tcv) / 1000, 18.145, 5e-4)

# ---------------------------------------------- P4 stem bolts
Ts, ds5, At5, Sp5 = 6000.0, 5.0, 14.2, 830.0
Fi_dry, Fi_as = Ts / (0.20 * ds5), Ts / (0.12 * ds5)
Fp5 = At5 * Sp5
check("Key P4 dry preload (N)", KEY, r"{(0.20)(5\ \text{mm})} = 6000\ \text{N}", 6000, Fi_dry, 0)
check("Key P4 anti-seize preload (N)", KEY, r"{(0.12)(5)} = 10\,000\ \text{N}", 10000, Fi_as, 0)
check("Key P4 ratio", KEY, r"$10.0/6.00 = 1.67$ times", 1.67, Fi_as / Fi_dry, 2)
check("Key P4 proof load (N)", KEY, r"(830\ \text{MPa}) = 11\,786\ \text{N}", 11786, Fp5, 0)
check("Key P4 proof load (kN)", KEY, r"= 11\,786\ \text{N} = 11.8\ \text{kN}$", 11.8, Fp5 / 1000, 1)
check("Key P4 fraction of proof", KEY, r"$10.0/11.8 = 0.85$", 0.85, Fi_as / Fp5, 2)
check("Key P4 bolt stress (MPa)", KEY, r"$10\,000/14.2 = 704$ MPa", 704, Fi_as / At5, 0)
check("Key P4 dry percent of proof", KEY, "Dry, the bolt sits at 51", 51, Fi_dry / Fp5 * 100, 0)
check("Key P4 answer percent of proof", KEY, "load (85 percent of it)", 85, Fi_as / Fp5 * 100, 0)
check("Key P4 percent more clamp", KEY, "clamped 67 percent harder", 67, (Fi_as / Fi_dry - 1) * 100, 0)
second("Key P4 ratio = K_dry / K_anti-seize", Fi_as / Fi_dry, 0.20 / 0.12, 1e-12)

# --------------------------------------------- homework statement inputs
check("HW P1 band low (mm)", HW, "interference from 0.010 mm to 0.030 mm", 0.010, 0.010, 3)
check("HW P2 rating (kN)", HW, "good for a clamping force of 2.0 kN", 2.0, Fc / 1000, 1)
check("HW P3 clamp (kN)", HW, "clamp a workpiece with 4.0 kN", 4.0, Fv / 1000, 1)
check("HW P4 torque (N m)", HW, "tightens each bolt to the marked 6 N m", 6, Ts / 1000, 0)
check("HW points add to 100", HW, "Four problems, 100 points", 100, 30 + 30 + 25 + 15, 0)

# --------------------------------------------------------------- the decks
try:
    import deck_checks_week11
    deck_checks_week11.run(check, second)
except ImportError:
    rows.append(("deck checks", "deck_checks_week11.py", "-", "-", "MISSING"))
    failures += 1

# --------------------------------------------------- the interactive pieces
import check_week11_pieces
check_week11_pieces.run(check, second)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<42} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<42} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
