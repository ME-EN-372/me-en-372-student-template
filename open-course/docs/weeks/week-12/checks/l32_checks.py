"""Checks for L32 (the review from stress state to fatigue life), imported by
check_week12.py.

run(check, second) recomputes every number stated on the L32 page and in the
L32 presentation from the stated inputs and passes it to the two functions of
check_week02.py's pattern:

    check(label, page, text, written, computed, decimals)
    second(label, value, expected, tol)

page is relative to the week-12 folder and text is an exact substring of the
line that carries the number. The presentation shows its intermediate values
rounded (for example b = -0.139 in the S-N line), and its later numbers follow
from those rounded values; the checks below do the same and say so.

Run alone for a quick test:  python l32_checks.py
"""
import math

L32 = "l32-review-stress-to-fatigue.md"
DECK = "slides/l32-exam-review-pre-class.html"


def neuber_sqrt_a(sut_kpsi, torsion=False):
    """Neuber constant sqrt(a), in sqrt(in), for steel (Shigley Section 6-10)."""
    if torsion:
        return 0.190 - 2.51e-3 * sut_kpsi + 1.35e-5 * sut_kpsi ** 2 - 2.67e-8 * sut_kpsi ** 3
    return 0.246 - 3.08e-3 * sut_kpsi + 1.51e-5 * sut_kpsi ** 2 - 2.67e-8 * sut_kpsi ** 3


def n_on_edge(a, b, sut, suc):
    """Scale factor at which the ray from the origin through (a, b) meets the
    straight edge from (sut, 0) to (0, -suc), found by intersecting the two
    lines with numpy rather than from the Coulomb-Mohr formula."""
    import numpy as np
    # ray: t (a, b); edge: (sut, 0) + u ((0, -suc) - (sut, 0))
    A = np.array([[a, sut], [b, suc]])
    rhs = np.array([sut, 0.0])
    t, u = np.linalg.solve(A, rhs)
    assert 0 <= u <= 1
    return t


def principal(sx, sy, txy):
    c = (sx + sy) / 2
    r = math.hypot((sx - sy) / 2, txy)
    return c, r, c + r, c - r


def run(check, second):
    kpsi = 6.894757                                  # MPa per kpsi

    # ------------------------------------------ Example 1, outboard shaft
    d, T, F, M, Sy = 20.0, 60e3, 1500.0, 20e3, 490.0  # mm, N mm, N, N mm, MPa
    A = math.pi * d ** 2 / 4
    s_ax = F / A
    s_b = 32 * M / (math.pi * d ** 3)
    tau = 16 * T / (math.pi * d ** 3)
    sx = -s_ax - s_b
    C, R, sA, sB = principal(sx, 0.0, tau)
    s1, s2, s3 = sorted([sA, sB, 0.0], reverse=True)
    vm = math.sqrt(sx ** 2 + 3 * tau ** 2)
    sx_other = -s_ax + s_b
    vm_other = math.sqrt(sx_other ** 2 + 3 * tau ** 2)
    check("Ex1 area (mm^2)", L32, r"$A = \pi d^2/4 = 314.2$ mm²", 314.2, A, 1)
    check("Ex1 thrust stress (MPa)", L32, r"$F/A = 1500/314.2 = 4.77$ MPa", 4.77, s_ax, 2)
    check("Ex1 bending stress (MPa)", L32, r"[\pi(20\ \text{mm})^3] = 25.46$ MPa", 25.46, s_b, 2)
    check("Ex1 torsional stress (MPa)", L32, r"$\tau = 16(60 \times 10^3)/[\pi(20)^3] = 38.20$ MPa", 38.20, tau, 2)
    check("Ex1 sigma_x worst side (MPa)", L32, r"$\sigma_x = -4.77 - 25.46 = -30.24$ MPa", -30.24, sx, 2)
    check("Ex1 sigma_x other side (MPa)", L32, r"On the opposite side $\sigma_x = +20.69$ MPa", 20.69, sx_other, 2)
    check("Ex1 Mohr center (MPa)", L32, r"$C = -30.24/2 = -15.12$ MPa", -15.12, C, 2)
    check("Ex1 Mohr radius (MPa)", L32, r"$R = \sqrt{15.12^2 + 38.20^2} = 41.08$ MPa", 41.08, R, 2)
    check("Ex1 sigma_A (MPa)", L32, r"$\sigma_A = -15.12 + 41.08 = 25.96$ MPa", 25.96, sA, 2)
    check("Ex1 sigma_B (MPa)", L32, r"$\sigma_B = -15.12 - 41.08 = -56.20$ MPa", -56.20, sB, 2)
    check("Ex1 sigma_1 (MPa)", L32, r"Ordered with the surface's zero: $\sigma_1 = 25.96$", 25.96, s1, 2)
    check("Ex1 sigma_2 (MPa)", L32, r"$\sigma_2 = 0$,", 0, s2, 0)
    check("Ex1 sigma_3 (MPa)", L32, r"$\sigma_3 = -56.20$ MPa, and", -56.20, s3, 2)
    check("Ex1 tau_max (MPa)", L32, r"$\tau_{\max} = (25.96 + 56.20)/2 = 41.08$ MPa", 41.08, (s1 - s3) / 2, 2)
    check("Ex1 von Mises (MPa)", L32, r"$\sigma' = \sqrt{30.24^2 + 3(38.20)^2} = 72.7$ MPa", 72.7, vm, 1)
    check("Ex1 n, distortion energy", L32, r"$n = 490/72.7 = 6.74$", 6.74, Sy / vm, 2)
    check("Ex1 sigma_1 - sigma_3 (MPa)", L32, r"$n = 490/(25.96 + 56.20) = 490/82.16 = 5.96$", 82.16, s1 - s3, 2)
    check("Ex1 n, maximum shear stress", L32, r"$n = 490/(25.96 + 56.20) = 490/82.16 = 5.96$", 5.96, Sy / (s1 - s3), 2)
    check("Ex1 von Mises other side (MPa)", L32, r"$\sigma' = \sqrt{20.69^2 + 3(38.20)^2} = 69.3$ MPa", 69.3, vm_other, 1)
    check("Ex1 worst side higher by percent", L32, "so the compression side is the worst point, by 5 percent",
          5, (vm / vm_other - 1) * 100, 0)
    check("Ex1 MSS below DE by percent", L32, "11 percent here.", 11, (1 - (Sy / (s1 - s3)) / (Sy / vm)) * 100, 0)
    second("Ex1 von Mises from the principal stresses",
           math.sqrt(sA ** 2 - sA * sB + sB ** 2), vm)
    second("Ex1 invariant: sigma_A + sigma_B = sigma_x", sA + sB, sx)
    second("Ex1 invariant: sigma_A sigma_B = -tau^2", sA * sB, -tau ** 2)
    second("Ex1 torque share of sigma'^2 above 0.8", float(3 * tau ** 2 / vm ** 2 > 0.8), 1.0)

    # ---------------------------------------- check yourself 1 (Example 1)
    check("Q1 sigma_A sigma_B (MPa^2)", L32, r"Example 1, $(25.96)(-56.20) = -1459$", -1459, sA * sB, 0)
    check("Q1 tau^2 (MPa^2)", L32, r"and $38.20^2 = 1459$.", 1459, tau ** 2, 0)

    # --------------------------------------------- Example 2, saw arbor
    P, a_over, span, x_fil = 600.0, 25.0, 102.0, 92.0  # N, mm, mm, mm from A
    T2, d2, Sut, Sy2 = 3e3, 20.0, 630.0, 530.0
    Kt, Kts, r_mm = 1.72, 1.41, 1.6
    RA = P * a_over / span
    Mf = RA * x_fil
    sig_a = 32 * Mf / (math.pi * d2 ** 3)
    tau_m = 16 * T2 / (math.pi * d2 ** 3)
    sut_k = Sut / kpsi
    sa_b, sa_t = neuber_sqrt_a(sut_k), neuber_sqrt_a(sut_k, torsion=True)
    r_in = r_mm / 25.4
    q = 1 / (1 + sa_b / math.sqrt(r_in))
    qs = 1 / (1 + sa_t / math.sqrt(r_in))
    Kf, Kfs = 1 + q * (Kt - 1), 1 + qs * (Kts - 1)
    ka = 3.04 * Sut ** -0.217
    kb = (d2 / 7.62) ** -0.107
    Sep = 0.5 * Sut
    Se = ka * kb * Sep
    sa_p = Kf * sig_a
    sm_p = math.sqrt(3) * Kfs * tau_m
    inv_nf = sa_p / Se + sm_p / Sut
    nf = 1 / inv_nf
    vmax = math.sqrt((Kf * sig_a) ** 2 + 3 * (Kfs * tau_m) ** 2)
    ny = Sy2 / vmax
    check("Ex2 D/d", L32, r"$d = 20$ mm to $D = 24$ mm with a fillet radius $r = 1.6$ mm, so $D/d = 1.2$",
          1.2, 24 / 20, 1)
    check("Ex2 r/d", L32, r"and $r/d = 0.08$. At those ratios", 0.08, r_mm / d2, 2)
    check("Ex2 R_A (N)", L32, r"$R_A = F(25)/102 = 147.06$ N", 147.06, RA, 2)
    check("Ex2 fillet distance from A (mm)", L32, "92 mm from A, is", 92, span - 10, 0)
    check("Ex2 M at fillet (N mm)", L32, r"(92\ \text{mm}) = 13\,529$ N mm", 13529, Mf, 0)
    check("Ex2 sigma_a (MPa)", L32, r"$\sigma_a = 32(13\,529)/[\pi(20)^3] = 17.23$ MPa", 17.23, sig_a, 2)
    check("Ex2 tau_m (MPa)", L32, r"$\tau_m = 16(3000)/[\pi(20)^3] = 1.910$ MPa", 1.910, tau_m, 3)
    check("Ex2 S_ut (kpsi)", L32, r"$S_{ut} = 630$ MPa $= 91.4$ kpsi", 91.4, sut_k, 1)
    check("Ex2 sqrt(a) bending", L32, r"$\sqrt{a} = 0.0703\ \sqrt{\text{in}}$ in bending", 0.0703, sa_b, 4)
    check("Ex2 sqrt(a) torsion", L32, r"in bending and $0.0530$ in torsion", 0.0530, sa_t, 4)
    check("Ex2 r (in)", L32, r"and $r = 1.6$ mm $= 0.0630$ in. Then", 0.0630, r_in, 4)
    check("Ex2 q", L32, r"$q = 1/(1 + 0.0703/\sqrt{0.0630}) = 0.781$", 0.781, q, 3)
    check("Ex2 q from the rounded inputs", L32, r"$q = 1/(1 + 0.0703/\sqrt{0.0630}) = 0.781$",
          0.781, 1 / (1 + 0.0703 / math.sqrt(0.0630)), 3)
    check("Ex2 q_s", L32, r"and $q_s = 0.826$, so", 0.826, qs, 3)
    check("Ex2 K_f", L32, r"$K_f = 1 + 0.781(0.72) = 1.56$", 1.56, Kf, 2)
    check("Ex2 K_fs", L32, r"$K_{fs} = 1 + 0.826(0.41) = 1.34$", 1.34, Kfs, 2)
    check("Ex2 S_e' (MPa)", L32, r"$S_e' = 0.5(630) = 315$ MPa", 315, Sep, 0)
    check("Ex2 k_a", L32, r"$k_a = 3.04(630)^{-0.217} = 0.751$", 0.751, ka, 3)
    check("Ex2 k_b", L32, r"$k_b = (20/7.62)^{-0.107} = 0.902$", 0.902, kb, 3)
    check("Ex2 S_e (MPa)", L32, r"$S_e = (0.751)(0.902)(315) = 213$ MPa", 213, Se, 0)
    check("Ex2 S_e from the rounded factors (MPa)", L32, r"$S_e = (0.751)(0.902)(315) = 213$ MPa",
          213, 0.751 * 0.902 * 315, 0)
    check("Ex2 sigma_a' (MPa)", L32, r"$\sigma_a' = K_f\sigma_a = (1.56)(17.23) = 26.9$ MPa", 26.9, sa_p, 1)
    check("Ex2 sigma_m' (MPa)", L32, r"$\sigma_m' = \sqrt{3}K_{fs}\tau_m = \sqrt{3}(1.34)(1.910) = 4.43$ MPa",
          4.43, sm_p, 2)
    check("Ex2 1/n_f", L32, r"$1/n_f = 26.9/213 + 4.43/630 = 0.133$", 0.133, inv_nf, 3)
    check("Ex2 n_f", L32, r"so $n_f = 7.5$.", 7.5, nf, 1)
    check("Ex2 sigma'_max (MPa)", L32, r"= \sqrt{26.9^2 + 4.43^2} = 27.3$ MPa", 27.3, vmax, 1)
    check("Ex2 n_y", L32, r"so $n_y = 530/27.3 = 19.4$.", 19.4, ny, 1)
    second("Ex2 M at the fillet from bearing B's moment, scaled", P * a_over * x_fil / span, Mf, 1e-9)
    second("Ex2 reactions balance the belt pull", P + RA - P * (span + a_over) / span, 0.0, 1e-9)
    second("Ex2 sigma_m' as von Mises of the midrange parts",
           math.sqrt((Kf * 0.0) ** 2 + 3 * (Kfs * tau_m) ** 2), sm_p)
    second("Ex2 fatigue governs: n_f below half of n_y", float(nf < 0.5 * ny), 1.0)
    second("Ex2 q by the Neuber form q = sqrt(r)/(sqrt(r) + sqrt(a))",
           math.sqrt(r_in) / (math.sqrt(r_in) + sa_b), q)

    # ---------------------------------------- check yourself 2 (Example 2)
    sa2 = 2 * sa_p
    nf2 = 1 / (sa2 / Se + sm_p / Sut)
    vmax2 = math.sqrt(sa2 ** 2 + sm_p ** 2)
    check("Q2 sigma_a' doubled (MPa)", L32, r"The moment and $\sigma_a'$ double, to $53.8$ MPa", 53.8, sa2, 1)
    check("Q2 sigma_m' unchanged (MPa)", L32, "    4.43 MPa. Goodman gives", 4.43, sm_p, 2)
    check("Q2 n_f", L32, r"$n_f = 3.85$: a little more than half of 7.5", 3.85, nf2, 2)
    check("Q2 sigma'_max (MPa)", L32, r"$\sigma'_{max} = \sqrt{53.8^2 + 4.43^2} = 54.0$ MPa", 54.0, vmax2, 1)
    check("Q2 n_y", L32, r"$n_y = 530/54.0 = 9.8$.", 9.8, Sy2 / vmax2, 1)
    second("Q2 n_f is more than half of Example 2's", float(nf2 > nf / 2), 1.0)

    # ---------------------------------------- check yourself 3 (Miner)
    D = 1e4 / 5e4 + 1e5 / 1e6
    check("Q3 damage per block", L32, r"+ 0 = 0.2 + 0.1 = 0.3$ per block", 0.3, D, 1)
    check("Q3 blocks to failure", L32, r"so about $1/0.3 = 3.3$ blocks.", 3.3, 1 / D, 1)

    # ------------------------------------------------ the presentation
    Md, Td, dd = 150.0, 100.0, 0.025                  # N m, N m, m
    sxd = 32 * Md / (math.pi * dd ** 3) / 1e6
    td = 16 * Td / (math.pi * dd ** 3) / 1e6
    Cd, Rd, sAd, sBd = principal(sxd, 0.0, td)
    check("Deck sigma_x (MPa)", DECK, r"\dfrac{32(150)}{\pi(0.025)^3} = 97.8\ \text{MPa}", 97.8, sxd, 1)
    check("Deck tau_xy (MPa)", DECK, r"\dfrac{16(100)}{\pi(0.025)^3} = 32.6\ \text{MPa}", 32.6, td, 1)
    check("Deck Mohr center (MPa)", DECK, r"\dfrac{97.8 + 0}{2} = 48.9\)", 48.9, Cd, 1)
    check("Deck Mohr radius (MPa)", DECK, r"\sqrt{48.9^2 + 32.6^2} = 58.8\)", 58.8, Rd, 1)
    check("Deck sigma_A (MPa)", DECK, r"\(\sigma_A, \sigma_B = C \pm R = 107.7,\ -9.9\ \text{MPa}\)", 107.7, sAd, 1)
    check("Deck sigma_B (MPa)", DECK, r"\(\sigma_A, \sigma_B = C \pm R = 107.7,\ -9.9\ \text{MPa}\)", -9.9, sBd, 1)
    check("Deck ordered sigma_3 (MPa)", DECK, r"\(\sigma_3 = -9.9\) MPa.", -9.9, min(sAd, sBd, 0.0), 1)
    check("Deck check: sum of principals (MPa)", DECK, r"<p>Check: \(\sigma_A + \sigma_B = \sigma_x + \sigma_y = 97.8\)",
          97.8, sAd + sBd, 1)
    check("Deck third circle (MPa)", DECK, r"\dfrac{60 - 0}{2} = 30\ \text{MPa}\)", 30, (60 - 0) / 2, 0)
    check("Deck tau_max at A (MPa)", DECK, r"the in-plane circle is already the largest: \(\tau_{\max} = 58.8\) MPa",
          58.8, (max(sAd, 0) - min(sBd, 0)) / 2, 1)
    check("Deck widget equal stresses (MPa)", DECK, r"\(\tau_{\max} = (50 - 0)/2 = 25\) MPa", 25, 25, 0)
    vmd = math.sqrt(sxd ** 2 + 3 * td ** 2)
    check("Deck von Mises (MPa)", DECK, r"\sqrt{97.8^2 + 3(32.6)^2} = 112.9\ \text{MPa}", 112.9, vmd, 1)
    check("Deck n, distortion energy", DECK, r"\(n = S_y/\sigma' = 580/112.9 = 5.1\)", 5.1, 580 / vmd, 1)
    check("Deck n, maximum shear stress", DECK, r"\dfrac{580}{107.7 + 9.9} = 4.9\)", 4.9, 580 / (sAd - sBd), 1)
    ncm = 1 / (sAd / 293 - sBd / 965)
    check("Deck n, Coulomb-Mohr", DECK, r"\(n = 2.65\)", 2.65, ncm, 2)
    check("Deck Coulomb-Mohr frame: sigma_A (MPa)", DECK, "Point A at 107.7 and minus 9.9 megapascals, on axes",
          107.7, sAd, 1)
    check("Deck Coulomb-Mohr frame: sigma_B (MPa)", DECK, "Point A at 107.7 and minus 9.9 megapascals, on axes",
          -9.9, sBd, 1)
    check("Deck Coulomb-Mohr frame: load line meets the envelope", DECK,
          "meeting the envelope at 2.65 times the stresses at A", 2.65, ncm, 2)
    # The envelope's fourth-quadrant edge runs from (S_ut, 0) to (0, -S_uc); n times A lies on it.
    second("Deck Coulomb-Mohr: n times A on the envelope", n_on_edge(sAd, sBd, 293, 965), ncm, 1e-9)
    second("Deck von Mises from sigma_A and sigma_B", math.sqrt(sAd ** 2 - sAd * sBd + sBd ** 2), vmd)
    # notch at the shoulder, 690 MPa steel, r = 2 mm
    sut_d = 690 / kpsi
    sab_d, sat_d = neuber_sqrt_a(sut_d), neuber_sqrt_a(sut_d, torsion=True)
    rd_in = 2 / 25.4
    qd = 1 / (1 + sab_d / math.sqrt(rd_in))
    qsd = 1 / (1 + sat_d / math.sqrt(rd_in))
    check("Deck S_ut in kpsi", DECK, r"Neuber constant for \(S_{ut} = 100\) kpsi", 100, sut_d, 0)
    check("Deck sqrt(a) bending", DECK, r"\dfrac{1}{1 + 0.0622/\sqrt{0.0787}}\)", 0.0622, sab_d, 4)
    check("Deck r (in)", DECK, r"\dfrac{1}{1 + 0.0622/\sqrt{0.0787}}\)", 0.0787, rd_in, 4)
    check("Deck q", DECK, r"\(\phantom{q} = 0.82\)", 0.82, qd, 2)
    check("Deck sqrt(a) torsion", DECK, r"In torsion \(\sqrt{a} = 0.0473\)", 0.0473, sat_d, 4)
    check("Deck q_s", DECK, r"and \(q_s = 0.86\).", 0.86, qsd, 2)
    check("Deck r/d", DECK, r"\(r/d = 0.08\)", 0.08, 2 / 25, 2)
    check("Deck K_f", DECK, r"\(\phantom{K_f} = 1 + 0.82(0.72) = 1.59\)", 1.59, 1 + 0.82 * 0.72, 2)
    check("Deck K_fs", DECK, r"\(K_{fs} = 1 + 0.86(0.41) = 1.35\)", 1.35, 1 + 0.86 * 0.41, 2)
    second("Deck K_f from unrounded q", round(1 + qd * 0.72, 2), 1.59, 1e-9)
    second("Deck K_fs from unrounded q_s", round(1 + qsd * 0.41, 2), 1.35, 1e-9)
    # Marin
    kad = 3.04 * 690 ** -0.217
    kbd = (25 / 7.62) ** -0.107
    Sed = kad * kbd * 345
    check("Deck S_e' (MPa)", DECK, r"\(\quad S_e' = 0.5\,S_{ut} = 345\)", 345, 0.5 * 690, 0)
    check("Deck k_a", DECK, r"\(k_a = a S_{ut}^{\,b} = 3.04(690)^{-0.217} = 0.736\)", 0.736, kad, 3)
    check("Deck k_b", DECK, r"\(\phantom{k_b} = (25/7.62)^{-0.107} = 0.881\)", 0.881, kbd, 3)
    check("Deck after the surface factor (MPa)", DECK, "Times the surface factor 0.736: 254 megapascals",
          254, 0.736 * 345, 0)
    check("Deck S_e (MPa)", DECK, r"\(S_e = 0.736(0.881)(345) = 224\) MPa.", 224, Sed, 0)
    # the stroke and Goodman
    sm = sa = sxd / 2
    tm = ta = td / 2
    sap = math.sqrt((1.59 * sa) ** 2 + 3 * (1.35 * ta) ** 2)
    plain = math.sqrt(sa ** 2 + 3 * ta ** 2)
    check("Deck sigma_m (MPa)", DECK, r"\(\sigma_m = \dfrac{\sigma_{\max} + \sigma_{\min}}{2} = 48.9\ \text{MPa}\)", 48.9, sm, 1)
    check("Deck sigma_a (MPa)", DECK, r"\(\sigma_a = \dfrac{\sigma_{\max} - \sigma_{\min}}{2} = 48.9\ \text{MPa}\)", 48.9, sa, 1)
    check("Deck tau_m = tau_a (MPa)", DECK, r"\(\tau_m = \tau_a = 16.3\) MPa", 16.3, tm, 1)
    check("Deck sigma_a' at the shoulder (MPa)", DECK, r"\(= 86.6\ \text{MPa}\)",
          86.6, sap, 1)
    check("Deck plain-surface n_f", DECK, r"\dfrac{56.5}{690}\), \(n_f = 2.99\)", 2.99, 1 / (56.5 / 224 + 56.5 / 690), 2)
    check("Deck plain-surface sigma' (MPa)", DECK, r"\dfrac{56.5}{224}", 56.5, plain, 1)
    check("Deck shoulder n_f", DECK, r"\dfrac{86.6}{690}\), \(n_f = 1.95\)", 1.95, 1 / (86.6 / 224 + 86.6 / 690), 2)
    check("Deck first-cycle yield", DECK, r"= 580/173 = 3.35\)", 3.35, 580 / (86.6 + 86.6), 2)
    check("Deck first-cycle yield denominator", DECK, r"= 580/173 = 3.35\)", 173, 2 * 86.6, 0)
    second("Deck shoulder n_f from unrounded stresses", round(1 / (sap / Sed + sap / 690), 2), 1.95, 1e-9)
    # S-N line and Miner. The presentation rounds f, a and b and computes N
    # from the rounded a = 1532 and b = -0.139, as a reader would.
    fd = 1.06 - 2.8e-3 * sut_d + 6.9e-6 * sut_d ** 2
    ad = (fd * 690) ** 2 / 224
    bd = -math.log10(fd * 690 / 224) / 3
    N300 = (300 / 1532) ** (1 / -0.139)
    N260 = (260 / 1532) ** (1 / -0.139)
    Dd = 20000 / 124300 + 100000 / 348000
    check("Deck f", DECK, r"\(f = 0.849\) at 100 kpsi", 0.849, fd, 3)
    check("Deck S-N a (MPa)", DECK, r"\dfrac{(0.849 \cdot 690)^2}{224} = 1532\ \text{MPa}", 1532, (0.849 * 690) ** 2 / 224, 0)
    check("Deck S-N b", DECK, r"\log\dfrac{f S_{ut}}{S_e} = -0.139\)", -0.139, bd, 3)
    check("Deck N at 300 MPa (rounded b)", DECK, "300 megapascals lasts 124,300 cycles", 124300, N300, -2)
    check("Deck N at 260 MPa (rounded b)", DECK, "260 megapascals lasts 348,000", 348000, N260, -3)
    check("Deck damage D", DECK, r"\dfrac{100\,000}{348\,000} = 0.45\)", 0.45, Dd, 2)
    check("Deck repeats of the block", DECK, r"\(1/0.45 = 2.2\) repeats", 2.2, 1 / 0.45, 1)
    check("Deck slip: sum of the wrong principals", DECK, "here it is 87.9", 87.9, 107.7 - 19.8, 1)
    second("Deck S-N a from unrounded f", round(ad, -1), 1530.0, 1e-9)
    second("Deck N at 300 MPa with unrounded a and b, within 2 percent",
           float(abs((300 / ad) ** (1 / bd) / N300 - 1) < 0.02), 1.0)
    # Carried with every value unrounded (S_e = 223.6 MPa as well), the lives
    # are about 2 percent shorter and D comes to 0.46: within rounding of 0.45.
    a_u = (fd * 690) ** 2 / Sed
    b_u = -math.log10(fd * 690 / Sed) / 3
    D_u = 20000 / (300 / a_u) ** (1 / b_u) + 100000 / (260 / a_u) ** (1 / b_u)
    second("Deck damage with every value unrounded, within 0.015 of 0.45",
           float(abs(D_u - 0.45) < 0.015), 1.0)


if __name__ == "__main__":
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
        global failures
        line = find_line(page, text)
        tol = 0.5 * 10 ** (-decimals) + 1e-9
        ok = line is not None and abs(written - computed) <= tol
        failures += not ok
        rows.append((label, f"{page}:{line if line else '??'}", written,
                     round(computed, decimals + 2), "ok" if ok else "MISMATCH"))

    def second(label, value, expected, tol=1e-9):
        global failures
        ok = abs(value - expected) <= tol
        failures += not ok
        rows.append((label, "(second way)", round(value, 6), round(expected, 6),
                     "ok" if ok else "MISMATCH"))

    run(check, second)
    w = max(len(r[0]) for r in rows)
    for r in rows:
        print(f"{r[0]:<{w}}  {r[1]:<46} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
    print(f"\n{len(rows)} checks, {failures} mismatches")
    sys.exit(1 if failures else 0)
