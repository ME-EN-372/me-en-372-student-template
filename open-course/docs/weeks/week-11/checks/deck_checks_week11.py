"""Recompute every number the three Week 11 pre-class presentations state.

check_week11.py imports this module and calls run(check, second), with the
same two functions check_week02.py defines:

* check(label, page, text, written, computed, decimals): page is relative to
  the week folder, text is an exact piece of the line that carries the
  number, written is the number as printed, computed is the value
  recomputed here, and decimals is the number of digits printed after the
  point (the tolerance is half the last digit).
* second(label, value, expected, tol): a check made a second way, from
  equilibrium, a numerical integral or a second formula, that does not
  depend on any page text.

Inputs a slide gives (a table value, an assumed load, a value read from a
video clip) are entered here exactly as the slide states them.
"""
import math

L29 = "slides/l29-press-and-shrink-fits-pre-class.html"
L30 = "slides/l30-curved-beams-pre-class.html"
L31 = "slides/l31-threads-preload-pre-class.html"


def simpson(fun, a, b, n=2000):
    """Composite Simpson's rule with n (even) intervals."""
    h = (b - a) / n
    total = fun(a) + fun(b)
    for k in range(1, n):
        total += (4 if k % 2 else 2) * fun(a + k * h)
    return total * h / 3


# ------------------------------------------------------------------ L29
def press_fit_pressure(delta, R, ro, ri, Eo, nuo, Ei, nui):
    """General two-material contact pressure, MPa (lengths in mm, E in MPa)."""
    hub = R / Eo * ((ro**2 + R**2) / (ro**2 - R**2) + nuo)
    shaft = R / Ei * ((R**2 + ri**2) / (R**2 - ri**2) - nui)
    return delta / (hub + shaft), hub, shaft


def same_material_pressure(E, delta, R, ro, ri):
    return E * delta / (2 * R**3) * ((ro**2 - R**2) * (R**2 - ri**2) / (ro**2 - ri**2))


def von_mises(s1, s2):
    return math.sqrt(s1**2 - s1 * s2 + s2**2)


def l29(check, second):
    E = 207_000.0                                    # MPa, steel, as stated
    # Slide 3: halve the diametral interference.
    check("L29 radial interference from 0.05 mm diametral", L29,
          r"A diametral interference of 0.05 mm is \(\delta = 0.025\) mm",
          0.025, 0.05 / 2, 3)

    # Slides 5 to 7: the worked fit, d = 50 mm in a hub 100 mm across.
    delta, R, ro, ri, f, l = 0.025, 25.0, 50.0, 0.0, 0.15, 50.0
    p = same_material_pressure(E, delta, R, ro, ri)
    check("L29 worked fit contact pressure, MPa", L29,
          r"\cdot\dfrac{50^2 - 25^2}{50^2} = 77.6\ \text{MPa}", 77.6, p, 1)
    p_general, _, _ = press_fit_pressure(delta, R, ro, ri, E, 0.292, E, 0.292)
    second("L29 worked fit: general equation with E_o = E_i gives the same p",
           p_general, p, 1e-9)
    check("L29 imposed strain delta/R", L29, r"\(\delta/R = 0.001\)",
          0.001, delta / R, 3)
    sig_t = p * (ro**2 + R**2) / (ro**2 - R**2)
    check("L29 hub-bore tangential stress, MPa", L29,
          r"= 129.4\ \text{MPa}", 129.4, sig_t, 1)
    check("L29 hub-bore stresses in the figure (alt text)", L29,
          "At the hub bore the tangential stress is 129.4 megapascals; in the shaft both stresses are minus 77.6",
          -77.6, -p, 1)
    check("L29 hub-bore radial stress, MPa", L29,
          r"\(\sigma_r = -p = -77.6\) MPa", -77.6, -p, 1)
    vm = von_mises(sig_t, -p)
    check("L29 hub-bore von Mises stress, MPa", L29,
          r"+ 77.6^2} = 181\ \text{MPa}", 181, vm, 0)
    # Second way: the principal stresses of the plane state (sig_t, -p, 0)
    # in the full three-dimensional distortion-energy form.
    s1, s2, s3 = sig_t, -p, 0.0
    vm3 = math.sqrt(((s1 - s2)**2 + (s2 - s3)**2 + (s3 - s1)**2) / 2)
    second("L29 von Mises, three-dimensional form", vm3, vm, 1e-9)
    Sy = 490.0                                       # MPa, 1040 CD, as stated
    check("L29 factor of safety of the hub bore", L29,
          r"\(n = 490/181 = 2.7\)", 2.7, Sy / vm, 1)
    F = math.pi * f * p * l * (2 * R)                # N
    check("L29 press force of the worked fit, kN", L29,
          r"(50)(50) = 91.4\ \text{kN}", 91.4, F / 1000, 1)
    T = math.pi / 2 * f * p * l * (2 * R)**2 / 1e6   # kN m
    check("L29 torque the worked fit holds, kN m", L29,
          r"= 91.4(0.025) = 2.29\ \text{kN}\cdot\text{m}", 2.29, T, 2)
    second("L29 T = F d/2", F * R / 1e6, T, 1e-12)
    check("L29 press force in tonnes-force", L29,
          "91.4 kN is about 9.3 tonnes-force", 9.3, F / 9.81 / 1000, 1)

    # Slide 8: the train wheel (all inputs assumed on the slide).
    Tb = 25_000 * 9.81 / 2 * 0.3 * 0.46 / 1000       # kN m per wheel
    check("L29 braking torque per wheel, kN m", L29,
          r"\(= 16.9\ \text{kN}\cdot\text{m}\)",
          16.9, Tb, 1)
    check("L29 braking torque in the figure (alt text)", L29,
          "Braking torque per wheel, 16.9 kilonewton meters", 16.9, Tb, 1)
    second("L29 braking torque exceeds the 10 kN m the question slide states",
           float(Tb > 10), 1.0)
    pw = same_material_pressure(E, 0.125, 100.0, 175.0, 0.0)
    check("L29 wheel seat contact pressure, MPa", L29,
          r"\(= 87.1\ \text{MPa}\)",
          87.1, pw, 1)
    Tw = math.pi / 2 * 0.15 * pw * 180 * 200**2 / 1e6   # kN m
    check("L29 torque the wheel seat holds, kN m", L29,
          r"\(= 147.8\ \text{kN}\cdot\text{m}\)",
          147.8, Tw, 1)
    check("L29 wheel seat torque in the figure (alt text)", L29,
          "The fit holds 147.8 kilonewton meters", 147.8, Tw, 1)
    check("L29 wheel seat holds 8.7 times the braking torque", L29,
          "holds 8.7 times the braking torque", 8.7, Tw / Tb, 1)
    check("L29 title: about nine times", L29,
          "holds about nine times the torque its brakes can apply", 9, Tw / Tb, 0)
    Fw = math.pi * 0.15 * pw * 180 * 200 / 1e6       # MN
    check("L29 wheel press force, MN", L29, r"\(F = 1.48\) MN", 1.48, Fw, 2)
    second("L29 wheel: F d/2 = T", Fw * 0.1 * 1000, Tw, 1e-9)
    check("L29 wheel press force, tonnes-force", L29,
          "about 150 tonnes-force", 150, Fw * 1e6 / 9.81 / 1000, -1)

    # Slide 10: a steel pin in a PVC hub.
    pp, hub, shaft = press_fit_pressure(0.015, 10.0, 20.0, 0.0,
                                        3000.0, 0.38, 207_000.0, 0.292)
    check("L29 PVC hub term, mm per MPa (times 1000)", L29,
          r"+ 0.38\right) = 6.82 \times 10^{-3}", 6.82, hub * 1e3, 2)
    check("L29 steel pin term, mm per MPa (times 100 000)", L29,
          r"(1 - 0.292) = 3.4 \times 10^{-5}", 3.4, shaft * 1e5, 1)
    check("L29 pin contact pressure, MPa", L29,
          r"+ 3.4 \times 10^{-5}} = 2.19\ \text{MPa}", 2.19, pp, 2)
    Fpin = math.pi * 0.20 * pp * 12 * 20
    check("L29 pin press force, N", L29,
          r"(12)(20) = 330\ \text{N}", 330, Fpin, 0)
    check("L29 pin press force, lbf", L29, "About 74 lbf.", 74,
          Fpin / 4.4482216, 0)
    second("L29 pin: the hub takes more than 99 percent of the give",
           float(hub / (hub + shaft) > 0.99), 1.0)

    # Slide 11: shrink fit temperature.
    alpha_st = 10.8e-6                               # per deg C, as stated
    dT = 0.05 / (alpha_st * 50)
    check("L29 shrink-fit temperature to close the gap, deg C", L29,
          r"(50)} = 93\ ^\circ\text{C}", 93, dT, 0)
    check("L29 shrink-fit temperature with 0.05 mm clearance, deg C", L29,
          "takes 185 °C in all", 185, 0.10 / (alpha_st * 50), 0)
    second("L29 hub bore grows by the diametral interference at dT",
           50 * alpha_st * dT, 0.05, 1e-12)

    # Slide 12: aluminum housing on a steel bearing, 20 to 100 deg C.
    lost = (23.9e-6 - 10.8e-6) * 80 * 52
    check("L29 interference lost in an aluminum housing, mm", L29,
          r"(80)(52) = 0.054\ \text{mm}", 0.054, lost, 3)

    # Slides 13 and 13b: a 50H7/s6 fit (deviations as stated).
    hole_hi, shaft_lo, shaft_hi, hole_lo = 0.025, 0.043, 0.059, 0.0
    check("L29 smallest diametral interference of 50H7/s6, mm", L29,
          r"\(0.043 - 0.025 = 0.018\) mm", 0.018, shaft_lo - hole_hi, 3)
    check("L29 largest diametral interference of 50H7/s6, mm", L29,
          r"\(0.059 - 0 = 0.059\) mm", 0.059, shaft_hi - hole_lo, 3)
    T_loose = T * 0.018 / 0.050
    check("L29 torque at the loosest fit, kN m", L29,
          r"\dfrac{0.018}{0.050} = 0.82\ \text{kN}", 0.82, T_loose, 2)
    p_loose = same_material_pressure(E, 0.009, R, ro, ri)
    second("L29 loosest fit torque recomputed from its own pressure",
           math.pi / 2 * f * p_loose * l * (2 * R)**2 / 1e6, T_loose, 1e-12)
    vm_tight = vm * 0.059 / 0.050
    check("L29 hub von Mises stress at the tightest fit, MPa", L29,
          r"\dfrac{0.059}{0.050} = 214\ \text{MPa}", 214, vm_tight, 0)
    p_tight = same_material_pressure(E, 0.0295, R, ro, ri)
    second("L29 tightest fit von Mises recomputed from its own pressure",
           von_mises(p_tight * (ro**2 + R**2) / (ro**2 - R**2), -p_tight),
           vm_tight, 1e-9)
    check("L29 fit band in the figure (alt text), mm", L29,
          "a 50H7/s6 fit can produce, 0.018 to 0.059 millimeters", 0.018,
          shaft_lo - hole_hi, 3)
    check("L29 loosest-fit torque in the figure (alt text), kN m", L29,
          "at the loosest fit the joint holds 0.82 kilonewton meters", 0.82,
          T_loose, 2)
    check("L29 tightest-fit stress in the figure (alt text), MPa", L29,
          "at the tightest fit it is 214 megapascals", 214, vm_tight, 0)
    check("L29 factor of safety at the tightest fit", L29,
          r"214\ \text{MPa}, \quad n = 2.3\)", 2.3, Sy / vm_tight, 1)


# ------------------------------------------------------------------ L30
def rect_rn(ri, ro):
    return (ro - ri) / math.log(ro / ri)


def ratio_rect(k):
    """Inner-fiber curved-beam stress over Mc/I, rectangle, h = 1, rc = k."""
    ri, ro = k - 0.5, k + 0.5
    rn = rect_rn(ri, ro)
    e = k - rn
    return (rn - ri) / (6 * e * ri), e


def l30(check, second):
    b, h, ri, ro, F = 20.0, 30.0, 30.0, 60.0, 5000.0
    A = b * h
    rc = (ri + ro) / 2
    rn = rect_rn(ri, ro)
    e = rc - rn
    check("L30 neutral-axis radius, mm", L30,
          r"\(r_n = 30/\ln 2 = 43.281\) mm", 43.281, rn, 3)
    check("L30 e, mm", L30, r"so \(e = 1.719\) mm", 1.719, e, 3)
    check("L30 r_n in the table, mm", L30, "<td>43.281 mm</td>", 43.281, rn, 3)
    check("L30 e in the table, mm", L30, "<td>1.719 mm</td>", 1.719, e, 3)
    ci, co = rn - ri, ro - rn
    check("L30 c_i in the table, mm", L30, "<td>13.281, 16.719 mm</td>",
          13.281, ci, 3)
    check("L30 c_o in the table, mm", L30, "<td>13.281, 16.719 mm</td>",
          16.719, co, 3)
    # Second way: r_n = A / integral(dA/r) by Simpson's rule.
    rn_num = A / simpson(lambda r: b / r, ri, ro)
    second("L30 r_n by numerical integration", rn_num, rn, 1e-9)

    M = F * rc
    check("L30 hook moment, N mm", L30, r"5000(45) = 225\,000", 225_000, M, 0)
    check("L30 F/A, MPa", L30, r"\dfrac{5000}{600} = 8.3\ \text{MPa}", 8.3, F / A, 1)
    I = b * h**3 / 12
    check("L30 I, mm^4", L30, r"\(I = bh^3/12 = 45\,000", 45_000, I, 0)
    straight = M * (h / 2) / I + F / A
    check("L30 straight-beam estimate, MPa", L30, r"+ 8.3 = 83.3\ \text{MPa}",
          83.3, straight, 1)
    sig_i_b = M * ci / (A * e * ri)
    sig_o_b = -M * co / (A * e * ro)
    check("L30 inner-fiber bending stress, MPa", L30,
          r"\(= 96.6 + 8.3 = 104.9\ \text{MPa}\)", 96.6, sig_i_b, 1)
    check("L30 inner-fiber stress, MPa", L30,
          r"\(= 96.6 + 8.3 = 104.9\ \text{MPa}\)", 104.9, sig_i_b + F / A, 1)
    check("L30 inner-fiber stress in the title, MPa", L30,
          "The inner fiber sees 104.9 MPa", 104.9, sig_i_b + F / A, 1)
    check("L30 outer-fiber bending stress, MPa", L30,
          r"\(= -60.78 + 8.33 = -52.45\ \text{MPa}\)", -60.78, sig_o_b, 2)
    check("L30 F/A to two decimals, MPa", L30,
          r"\(= -60.78 + 8.33 = -52.45\ \text{MPa}\)", 8.33, F / A, 2)
    check("L30 outer-fiber stress, MPa", L30,
          r"\(= -60.78 + 8.33 = -52.45\ \text{MPa}\)", -52.45, sig_o_b + F / A, 2)
    check("L30 bending stresses in the figure (alt text)", L30,
          "96.6 megapascals at the inner fiber and minus 60.8 at the outer, against 75.0",
          75.0, M * (h / 2) / I, 1)
    # Second way: Shigley's form sigma = My / (Ae(r_n - y)) with y = c_i,
    # and equilibrium of the bending stress over the section.
    second("L30 inner fiber from sigma = My/(Ae(r_n - y))",
           M * ci / (A * e * (rn - ci)), sig_i_b, 1e-9)
    sig = lambda r: M * (rn - r) / (A * e * r)
    second("L30 bending stress has no net force",
           simpson(lambda r: sig(r) * b, ri, ro), 0.0, 1e-6)
    second("L30 bending stress has moment M about the neutral axis",
           simpson(lambda r: sig(r) * (rn - r) * b, ri, ro), M, 1e-3)
    check("L30 curved beam is 26 percent above Mc/I + F/A", L30,
          "104.9 against 83.3 MPa is 26 percent", 26,
          100 * ((sig_i_b + F / A) / straight - 1), 0)
    # Rounding r_n to 43 mm.
    e43 = rc - 43.0
    check("L30 e with r_n rounded to 43 mm", L30,
          r"Round \(r_n\) to 43 mm and \(e\) becomes 2.000 mm", 2.000, e43, 3)
    low = 100 * (1 - (M * (43.0 - ri) / (A * e43 * ri)) / sig_i_b)
    check("L30 rounding r_n makes the inner stress low, percent", L30,
          "comes out 16 percent low", 16, low, 0)

    # Slides 9 and 10: the sweep and the slider.
    r15, _ = ratio_rect(1.5)
    check("L30 ratio at the worked hook (alt text)", L30,
          "The ratio falls from 1.29 at the worked hook toward 1", 1.29, r15, 2)
    second("L30 worked hook ratio equals bending sigma_i over Mc/I",
           r15, sig_i_b / (M * (h / 2) / I), 1e-9)
    r10, _ = ratio_rect(10)
    check("L30 ratio at r_c/h = 10 (alt text)", L30,
          "At r c over h of 10 the ratio is 1.034", 1.034, r10, 3)
    check("L30 3.4 percent above Mc/I at r_c/h = 10", L30,
          "the inner fiber is 3.4 percent above", 3.4, 100 * (r10 - 1), 1)
    check("L30 summary: 3.4 percent at r_c/h = 10", L30,
          "For a rectangle, the inner fiber is 3.4 percent above", 3.4,
          100 * (r10 - 1), 1)
    lo, hi = 10.0, 13.0                              # bisection for 3 percent
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ratio_rect(mid)[0] > 1.03 else (lo, mid)
    check("L30 within 3 percent from r_c/h of about 11.4", L30,
          r"inside 3 percent from about \(r_c/h = 11.4\)", 11.4, lo, 1)
    r5, _ = ratio_rect(5)
    check("L30 7.1 percent high at r_c/h = 5", L30,
          "At 5 it is still 7.1 percent high", 7.1, 100 * (r5 - 1), 1)
    r115, e115 = ratio_rect(11.5)
    check("L30 slider reads 1.030 at r_c/h = 11.5", L30,
          "the inner fiber reads 1.030", 1.030, r115, 3)
    check("L30 e/h about 0.007 at r_c/h = 11.5", L30,
          r"\(e/h\) is about 0.007", 0.007, e115, 3)
    second("L30 slider step 11.0 is still above 3 percent",
           float(ratio_rect(11.0)[0] > 1.03), 1.0)

    # Slide 11: a trapezoid of the same area, 28 mm wide inside, 12 outside.
    bi, bo = 28.0, 12.0
    At = (bi + bo) / 2 * h
    second("L30 trapezoid has the rectangle's area", At, A, 1e-12)
    rct = ri + h * (bi + 2 * bo) / (3 * (bi + bo))
    rnt = At / ((bi * ro - bo * ri) / h * math.log(ro / ri) - (bi - bo))
    et = rct - rnt
    check("L30 trapezoid r_c, mm", L30, r"\(r_c = 43.00\) mm", 43.00, rct, 2)
    check("L30 trapezoid r_n, mm", L30, r"\(r_n = 41.38\) mm", 41.38, rnt, 2)
    check("L30 trapezoid e, mm", L30, r"\(e = 1.616\) mm", 1.616, et, 3)
    width = lambda r: bi + (bo - bi) * (r - ri) / h
    second("L30 trapezoid r_n by numerical integration",
           At / simpson(lambda r: width(r) / r, ri, ro), rnt, 1e-9)
    second("L30 trapezoid centroid by numerical integration",
           simpson(lambda r: width(r) * r, ri, ro) / At, rct, 1e-9)
    Mt = F * rct
    sit = Mt * (rnt - ri) / (At * et * ri) + F / At
    sot = -Mt * (ro - rnt) / (At * et * ro) + F / At
    check("L30 trapezoid inner fiber, MPa", L30,
          "The inner fiber falls from 104.9 to 92.5 MPa", 92.5, sit, 1)
    check("L30 trapezoid outer fiber, MPa", L30,
          "rises from 52.4 to 60.5 MPa", 60.5, -sot, 1)
    check("L30 rectangle outer fiber, magnitude, MPa", L30,
          "rises from 52.4 to 60.5 MPa", 52.4, -(sig_o_b + F / A), 1)
    check("L30 figure: trapezoid inner fiber (alt text)", L30,
          "inner 92.5 and outer minus 60.5", 92.5, sit, 1)
    check("L30 figure: rectangle outer fiber (alt text)", L30,
          "outer minus 52.4 megapascals", -52.4, sig_o_b + F / A, 1)


# ------------------------------------------------------------------ L31
def raise_torque(F, dm, l, f):
    return F * dm / 2 * (l + math.pi * f * dm) / (math.pi * dm - f * l)


def lower_torque(F, dm, l, f):
    return F * dm / 2 * (math.pi * f * dm - l) / (math.pi * dm + f * l)


def stress_area(d, p):
    """Tensile-stress area of a metric thread, mm^2 (the formula under
    Shigley Table 8-1)."""
    return math.pi / 4 * (d - 0.9382 * p)**2


def l31(check, second):
    # Slide 4: two starts.
    check("L31 lead of a two-start thread, mm", L31,
          r"\(l = 2p = 10\) mm", 10, 2 * 5, 0)

    # Slides 8 and 9: the screw jack.
    F, d, p = 5000.0, 25.0, 5.0
    l, dm = p, d - p / 2
    f = fc = 0.08
    dc = 35.0
    check("L31 jack mean diameter, mm", L31, r"\(d_m = 22.5\) mm", 22.5, dm, 1)
    T0 = F * l / (2 * math.pi) / 1000
    check("L31 jack useful lift torque, N m", L31,
          r"{2\pi} = 3.98\ \text{N}\cdot\text{m}", 3.98, T0, 2)
    TR = raise_torque(F, dm, l, f) / 1000
    check("L31 jack thread raising torque, N m", L31,
          r"gives \(T_R = 8.53\) N·m at the thread", 8.53, TR, 2)
    check("L31 jack thread friction, N m", L31,
          "of which 4.55 N·m is friction", 4.55, TR - T0, 2)
    Tc = F * fc * dc / 2 / 1000
    check("L31 jack collar torque, N m", L31,
          r"{2} = 7.00\ \text{N}\cdot\text{m}", 7.00, Tc, 2)
    check("L31 jack total torque in the title, N m", L31,
          "on a 25 mm square thread takes 15.5 N·m to turn", 15.5, TR + Tc, 1)
    check("L31 jack efficiency", L31, r"= 3.98/15.5 = 0.26\)", 0.26,
          T0 / (TR + Tc), 2)
    check("L31 jack budget figure, step 2 (alt text)", L31,
          "for T R of 8.53 at the thread", 8.53, TR, 2)
    check("L31 jack budget figure, step 3 (alt text)", L31,
          "for T R plus T c of 15.5 in all", 15.5, TR + Tc, 1)
    # Second way: the force balance on the unwrapped thread.
    lam = math.atan(l / (math.pi * dm))
    PR = F * (math.sin(lam) + f * math.cos(lam)) / (math.cos(lam) - f * math.sin(lam))
    second("L31 T_R from the incline force balance", PR * dm / 2 / 1000, TR, 1e-12)
    second("L31 efficiency as F l / (2 pi T)",
           F * l / (2 * math.pi * (TR + Tc) * 1000), T0 / (TR + Tc), 1e-12)
    tanlam = l / (math.pi * dm)
    check("L31 jack tan(lambda)", L31,
          r"\dfrac{5}{\pi(22.5)} = 0.0707\)", 0.0707, tanlam, 4)
    check("L31 jack friction margin over tan(lambda), percent", L31,
          "with only 13 percent to spare", 13, 100 * (f / tanlam - 1), 0)
    TL = lower_torque(F, dm, l, f) / 1000
    check("L31 jack lowering torque at the thread, N m", L31,
          r"Lowering takes \(T_L = 0.52\) N·m", 0.52, TL, 2)
    PL = F * (f * math.cos(lam) - math.sin(lam)) / (math.cos(lam) + f * math.sin(lam))
    second("L31 T_L from the incline force balance", PL * dm / 2 / 1000, TL, 1e-12)
    second("L31 jack self-locks: pi f d_m > l", float(math.pi * f * dm > l), 1.0)

    # Slide 10: 3D printer lead screws, d_m = 7 mm, f = 0.15, alpha = 15 deg.
    dmp, fp = 7.0, 0.15
    fsec = fp / math.cos(math.radians(15))
    check("L31 printer tan(lambda), 2 mm lead", L31,
          r"The 2 mm lead holds: \(\tan\lambda = 0.091\)", 0.091,
          2 / (math.pi * dmp), 3)
    check("L31 printer f sec(alpha)", L31, r"\(f\sec\alpha = 0.155\)", 0.155, fsec, 3)
    check("L31 printer tan(lambda), 8 mm lead", L31,
          r"slides: \(\tan\lambda = 0.364\)", 0.364, 8 / (math.pi * dmp), 3)
    second("L31 printer 2 mm lead self-locks (T_L > 0)",
           float(lower_torque(20, dmp, 2, fsec) > 0), 1.0)
    second("L31 printer 8 mm lead back-drives (T_L < 0)",
           float(lower_torque(20, dmp, 8, fsec) < 0), 1.0)

    # Slide 11: K for an M12 x 1.75 with f = f_c = 0.15.
    d12, p12 = 12.0, 1.75
    dm12 = d12 - 0.649519 * p12                      # pitch diameter
    check("L31 M12 x 1.75 pitch diameter, mm", L31,
          "the pitch diameter, 10.86 mm here", 10.86, dm12, 2)
    tl = p12 / (math.pi * dm12)
    sec30 = 1 / math.cos(math.radians(30))
    thread = dm12 / (2 * d12) * (tl + 0.15 * sec30) / (1 - 0.15 * tl * sec30)
    face = 0.625 * 0.15
    K = thread + face
    stretch = p12 / (2 * math.pi * d12)
    check("L31 K budget: friction under the nut face (alt text)", L31,
          "Friction under the nut face: 0.094 of K", 0.094, face, 3)
    check("L31 K budget: thread friction (alt text)", L31,
          "Thread friction adds 0.079", 0.079, thread - stretch, 3)
    check("L31 K budget: the part that stretches the bolt", L31,
          r"Only \(l/(2\pi d) = 0.023\)", 0.023, stretch, 3)
    check("L31 K for the M12", L31, r"of \(K = 0.20\) stretches the bolt",
          0.20, K, 2)
    second("L31 lead term of K equals l/(2 pi d)", dm12 / (2 * d12) * tl, stretch, 1e-12)
    check("L31 share of K that is friction, percent", L31,
          "The other 88 percent is friction", 88, 100 * (1 - stretch / K), 0)
    second("L31 roughly 90 percent friction (slide 2 and summary)",
           100 * (1 - stretch / K), 90, 2.5)
    # Slide 2: about a tenth of the lug nut torque stretches the stud.
    lug_stretch = 1.5 / (2 * math.pi * 12) / 0.20
    second("L31 lug stud: about a tenth of the torque stretches it",
           lug_stretch, 0.10, 0.02)

    # Slide 12: 100 N m on M12 lug studs, K as stated (Table 8-15).
    T = 100.0
    Fi = {K_: T / (K_ * 0.012) / 1000 for K_ in (0.30, 0.20, 0.18, 0.12)}
    check("L31 lug preload, zinc-plated, kN", L31,
          r"\dfrac{100}{0.20(0.012)} = 41.7\ \text{kN}", 41.7, Fi[0.20], 1)
    check("L31 lug preload in the title, kN", L31,
          "M12 stud gives 41.7 kN of preload", 41.7, Fi[0.20], 1)
    for K_, w in ((0.30, 27.8), (0.20, 41.7), (0.18, 46.3), (0.12, 69.4)):
        check(f"L31 lug preload at K = {K_:.2f} (alt text), kN", L31,
              "27.8, 41.7, 46.3 and 69.4 kilonewtons", w, Fi[K_], 1)
    check("L31 lug preload with anti-seize, kN", L31,
          r"No: \(K = 0.12\) gives 69.4 kN", 69.4, Fi[0.12], 1)
    second("L31 anti-seize preload is two-thirds more than dry",
           Fi[0.12] / Fi[0.20] - 1, 2 / 3, 1e-9)
    second("L31 M12 x 1.5 stress area by the Table 8-1 formula",
           stress_area(12, 1.5), 88.13, 0.01)

    # Slide 13: numbers read from the clip, 3/8 in grade 5 bolt.
    dq = 0.375                                       # in
    check("L31 torque table's K", L31, r"the table assumes \(K = 0.20\)", 0.20,
          31 * 12 / (5000 * dq), 2)
    check("L31 reused bolt K to reach 5000 lbf", L31, r"(\(K = 0.38\))", 0.38,
          60 * 12 / (5000 * dq), 2)
    check("L31 reused bolt K at 31 lbf ft", L31, r"behaved like \(K = 0.66\)",
          0.66, 31 * 12 / (1500 * dq), 2)
    check("L31 reused bolt got 30 percent of its clamp", L31,
          "gave 30 percent of the clamp it promised", 30, 100 * 1500 / 5000, 0)

    # Slide 14: M10 x 1.5, property class 10.9 (A_t, S_p as stated).
    At10, Sp = 58.0, 830.0
    second("L31 M10 x 1.5 stress area by the Table 8-1 formula",
           stress_area(10, 1.5), At10, 0.05)
    Fp = At10 * Sp / 1000
    Fi10 = 0.75 * Fp
    check("L31 M10 proof load (alt text), kN", L31, "Proof load 48.1 kilonewtons",
          48.1, Fp, 1)
    check("L31 M10 preload (alt text), kN", L31, "Preload 36.1 kilonewtons",
          36.1, Fi10, 1)
    T10 = 0.20 * Fi10 * 1000 * 0.010
    check("L31 M10 wrench setting, N m", L31,
          r"(0.010) = 72\ \text{N}\cdot\text{m}", 72, T10, 0)
    check("L31 M10 preload in the answer, kN", L31,
          r"0.20(36.1 \times 10^3)(0.010)", 36.1, Fi10, 1)
    check("L31 M10 wrench setting (alt text), N m", L31,
          "Wrench setting 72 newton meters", 72, T10, 0)
    second("L31 M10 preload stress is three quarters of S_p",
           Fi10 * 1000 / At10, 0.75 * Sp, 1e-9)


def run(check, second):
    l29(check, second)
    l30(check, second)
    l31(check, second)
