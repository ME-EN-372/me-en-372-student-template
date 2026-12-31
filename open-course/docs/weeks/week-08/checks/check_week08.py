"""Recompute every number stated in Week 8 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: the life from the other form of the S-N line, the Goodman factor
from the load line's intersection, the factor of safety at the chosen size
against the size solved for, or a second formula. Exits non-zero on any
mismatch or any text not found.

Run from anywhere:  python check_week08.py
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


def check_sig(label, page, text, written, computed, sig=3):
    """For a number printed to sig significant figures (a life in cycles)."""
    global failures
    line = find_line(page, text)
    k = math.floor(math.log10(abs(computed)))
    tol = 0.5 * 10 ** (k - sig + 1) + 1e-9
    ok = line is not None and abs(written - computed) <= tol
    failures += not ok
    rows.append((label, f"{page}:{line if line else '??'}", written,
                 float(f"{computed:.{sig + 1}g}"), "ok" if ok else "MISMATCH"))


def second(label, value, expected, tol=1e-9):
    """A second-way check that does not depend on any page text."""
    global failures
    ok = abs(value - expected) <= tol
    failures += not ok
    rows.append((label, "(second way)", round(value, 6), round(expected, 6),
                 "ok" if ok else "MISMATCH"))


# ------------------------------------------------------------- the models
KPSI = 6.894757                                       # MPa per kpsi


def f_frac(sut):
    """Fatigue strength fraction, Shigley's fit of the curve in §6-8
    (S_ut in kpsi inside the fit)."""
    s = sut / KPSI
    return 1.06 - 2.8e-3 * s + 6.9e-6 * s * s


def line_ab(fsut, se):
    return fsut ** 2 / se, -math.log10(fsut / se) / 3


def life(sar, a, b):
    return (sar / a) ** (1 / b)


def ka_machined(sut):
    return 3.04 * sut ** -0.217


def ka_hot_rolled(sut):
    return 38.6 * sut ** -0.650


def kb(d):
    assert 2.79 <= d <= 254
    return (d / 7.62) ** -0.107 if d <= 51 else 1.51 * d ** -0.157


def sqrt_a(sut):
    """Neuber's constant for bending or axial loading of steel, sqrt(in),
    S_ut in kpsi inside the fit."""
    s = sut / KPSI
    return 0.246 - 3.08e-3 * s + 1.51e-5 * s ** 2 - 2.67e-8 * s ** 3


def q_neuber(sut, r_mm):
    return 1 / (1 + sqrt_a(sut) / math.sqrt(r_mm / 25.4))


L20, L21, L22 = "l20-fatigue-sn-curves.md", "l21-marin-notch.md", "l22-goodman.md"
HW, KEY = "homework-7.md", "homework-7-key.md"

# ------------------------------------------------- L20 concept section
check("L20 1800 rev/min, 10^6 revolutions (h)", L20,
      "1800 rev/min turns a million times in about nine hours", 9, 1e6 / 1800 / 60, 0)
check("L20 f for steels below 480 MPa", L20, "(0.9 for steels below", 0.9, f_frac(480), 1)

# ------------------------------------------------- L20 Example 1, bracket
E, eps, sut, se, f = 207000.0, 300e-6, 380.0, 146.0, 0.9
sa = E * eps
nf = se / sa
sar = 3 * sa
fsut = f * sut
a, b = line_ab(fsut, se)
N = life(round(sar, 1), round(a, 1), round(b, 5))
check("L20 Ex1 sigma_a (MPa)", L20, r"(300 \times 10^{-6}) = 62.1\ \text{MPa}$", 62.1, sa, 1)
check("L20 Ex1 n_f", L20, r"$n_f = S_e/\sigma_a = 146/62.1 = 2.35$", 2.35, nf, 2)
check("L20 Ex1 tripled sigma_ar (MPa)", L20, r"$\sigma_{ar} = 186.3\ \text{MPa}$: above", 186.3, sar, 1)
check("L20 Ex1 f S_ut (MPa)", L20, r"$f S_{ut} = 0.9(380) = 342\ \text{MPa}$", 342, fsut, 0)
check("L20 Ex1 a (MPa)", L20, r"{146} = 801.1\ \text{MPa}$", 801.1, a, 1)
check("L20 Ex1 b", L20, r"\log\dfrac{342}{146} = -0.12322$", -0.12322, b, 5)
check_sig("L20 Ex1 N (cycles)", L20, r"^{1/(-0.12322)} = 1.38 \times 10^{5}", 1.38e5, N)
check("L20 Ex1 time (s, nearest 100)", L20, r"1.38 \times 10^5/30 = 4600\ \text{s}", 4600,
      round(N / 30, -2), 0)
check("L20 Ex1 time (h)", L20, "**1.3 hours**", 1.3, N / 30 / 3600, 1)
check("L20 Ex1 1/b", L20, r"(186.3/146)^{-8.115}", -8.115, 1 / b, 3)
second("L20 Ex1 life from 10^6 (s_ar/S_e)^(1/b)", 1e6 * (sar / se) ** (1 / b) / 1e5,
       life(sar, a, b) / 1e5, 1e-6)
second("L20 Ex1 line passes through (10^3, f S_ut)", a * 1e3 ** b, fsut, 1e-6)

# ------------------------------------------------- L20 Example 2, wagon axle
Fb, arm, d, sut, se, f, D_wheel = 3.0e3, 60.0, 20.0, 590.0, 203.0, 0.871, 125.0
M = Fb * arm                                           # N mm
Z = math.pi * d ** 3 / 32
s2 = M / Z
fsut2 = f * sut
a2, b2 = line_ab(fsut2, se)
N2 = life(round(s2, 1), round(a2), round(b2, 5))
check("L20 f at 590 MPa", L20, r"and $f = 0.871$. The wheels", 0.871, f_frac(590), 3)
check("L20 Ex2 bearing load (kN)", L20, "each bearing pushes down with 3.0 kN", 3.0, 6.0 / 2, 1)
check("L20 Ex2 M (N m)", L20, r"(60\ \text{mm}) = 180\ \text{N m}$", 180, M / 1000, 0)
check("L20 Ex2 sigma (MPa)", L20, r"{\pi (20\ \text{mm})^3} = 229.2\ \text{MPa}$", 229.2, s2, 1)
check("L20 Ex2 f S_ut (MPa)", L20, r"$f S_{ut} = 0.871(590) = 513.9\ \text{MPa}$", 513.9, fsut2, 1)
check("L20 Ex2 a (MPa)", L20, r"{203} = 1301\ \text{MPa}$", 1301, a2, 0)
check("L20 Ex2 b", L20, r"\log\dfrac{513.9}{203} = -0.13446$", -0.13446, b2, 5)
check_sig("L20 Ex2 N (rev)", L20, r"^{1/(-0.13446)} = 4.06 \times 10^{5}", 4.06e5, N2)
circ = math.pi * D_wheel / 1000
check("L20 Ex2 roll per revolution (m)", L20, r"(0.125\ \text{m}) = 0.393\ \text{m}$", 0.393, circ, 3)
check("L20 Ex2 distance (km)", L20, "**159 km**", 159, N2 * circ / 1000, 0)
check("L20 Ex2 sigma at 3.6 kN (MPa)", L20, r"$\sigma_{ar} = 137.5$ MPa is below", 137.5,
      1.8e3 * arm / Z, 1)
check("L20 Ex2 1/b", L20, r"(229.2/203)^{-7.437}", -7.437, 1 / b2, 3)
second("L20 Ex2 life from 10^6 (s/S_e)^(1/b)", 1e6 * (s2 / se) ** (1 / b2) / 1e5,
       life(s2, a2, b2) / 1e5, 1e-6)
second("L20 Ex2 moment from the rail side: reaction x 60 mm (N mm)", 3.0e3 * 60, M)

# ------------------------------------------------- L20 check-yourself
check("L20 Q1 seconds to 10^6", L20, r"$10^6/30 = 33\,300\ \text{s}$", 33300,
      round(1e6 / 30, -2), 0)
check("L20 Q1 hours", L20, r"\text{s}$, about 9.3 hours", 9.3, 1e6 / 30 / 3600, 1)
Mse = se * Z
check("L20 Q2 Z (mm^3)", L20, r"(203)(785.4\ \text{mm}^3)", 785.4, Z, 1)
check("L20 Q2 M at S_e (N m)", L20, r"= 159.4\ \text{N m}$, so", 159.4, Mse / 1000, 1)
check("L20 Q2 per bearing (kN)", L20, "$159.4/0.060 = 2.66$ kN", 2.66, 159.4 / 0.060 / 1000, 2)
check("L20 Q2 axle load (kN)", L20, "and the axle 5.31 kN", 5.31, 2 * Mse / 60 / 1000, 2)

# ------------------------------------------------- L21 Example 1, head pulley
sut = 500.0
se0 = 0.5 * sut
ka1, kb1, ke = ka_hot_rolled(sut), kb(60), 0.814
se1 = ka1 * kb1 * ke * se0
check("L21 Ex1 S_e' (MPa)", L21, r"$S_e' = 0.5\,S_{ut} = 0.5(500) = 250\ \text{MPa}$", 250, se0, 0)
check("L21 Ex1 k_a", L21, r"$k_a = 38.6(500)^{-0.650} = 0.680$", 0.680, ka1, 3)
check("L21 Ex1 k_b", L21, r"$k_b = 1.51(60)^{-0.157} = 0.794$", 0.794, kb1, 3)
check("L21 Ex1 S_e (MPa)", L21, r"(0.814)(250\ \text{MPa}) = 110\ \text{MPa}$", 110, se1, 0)
check("L21 Ex1 percent of S_e'", L21, r"$S_e = 110$ MPa, 44 percent of", 44, 100 * se1 / se0, 0)
check("L21 Ex1 percent of S_ut", L21, "and 22 percent of", 22, 100 * se1 / sut, 0)
check("L21 Ex1 S_e at 50 percent (MPa)", L21, "reliability the same factors give 134.9 MPa",
      134.9, ka1 * kb1 * se0, 1)
second("L21 Ex1 S_e as 0.814 x the 50 percent value", 0.814 * (ka1 * kb1 * se0), se1)
check("L21 table k_e at 50 percent", L21, "as 1.000 at 50 percent", 1.000, 1 - 0.08 * 0.0, 3)
check("L21 table k_e at 90 percent", L21, "reliability, 0.897 at 90", 0.897, 1 - 0.08 * 1.288, 3)
check("L21 table k_e at 99 percent", L21, "0.814 at 99 and", 0.814, 1 - 0.08 * 2.326, 3)
check("L21 table k_e at 99.9 percent", L21, "0.753 at 99.9 percent", 0.753, 1 - 0.08 * 3.091, 3)
check("L21 kpsi conversion", L21, "(1 kpsi = 6.895 MPa)", 6.895, KPSI, 3)

# ------------------------------------------------- L21 Example 2, wheel seat
sut, Kt, r_f, d = 590.0, 2.07, 1.0, 20.0
se0 = 0.5 * sut
ka2, kb2 = ka_machined(sut), kb(d)
se2 = ka2 * kb2 * se0
s_kpsi = sut / KPSI
terms = (0.246, 3.08e-3 * s_kpsi, 1.51e-5 * s_kpsi ** 2, 2.67e-8 * s_kpsi ** 3)
q2 = q_neuber(sut, r_f)
Kf2 = 1 + round(q2, 3) * (Kt - 1)
M21 = 1.8e3 * 60
s0 = M21 / (math.pi * d ** 3 / 32)
sar21 = round(Kf2, 3) * round(s0, 1)
N21 = life(round(sar21, 1), 1301, -0.13446)
check("L21 Ex2 D/d", L21, "$D/d = 30/20 = 1.5$", 1.5, 30 / 20, 1)
check("L21 Ex2 r/d", L21, "$r/d = 0.05$", 0.05, r_f / d, 2)
check("L21 Ex2 S_e' (MPa)", L21, r"$S_e' = 0.5(590) = 295\ \text{MPa}$", 295, se0, 0)
check("L21 Ex2 k_a", L21, r"$k_a = 3.04(590)^{-0.217} = 0.761$", 0.761, ka2, 3)
check("L21 Ex2 k_b", L21, r"$k_b = (20/7.62)^{-0.107} = 0.902$", 0.902, kb2, 3)
check("L21 Ex2 S_e (MPa)", L21, r"(0.902)(295) = 203\ \text{MPa}$", 203, se2, 0)
check("L21 Ex2 S_ut (kpsi)", L21, r"590\ \text{MPa} = 85.6\ \text{kpsi}", 85.6, s_kpsi, 1)
check("L21 Ex2 Neuber term 2", L21, r"0.246 - 0.2636 + 0.1106 - 0.0167", 0.2636, terms[1], 4)
check("L21 Ex2 Neuber term 3", L21, r"0.246 - 0.2636 + 0.1106 - 0.0167", 0.1106, terms[2], 4)
check("L21 Ex2 Neuber term 4", L21, r"0.246 - 0.2636 + 0.1106 - 0.0167", 0.0167, terms[3], 4)
check("L21 Ex2 sqrt(a)", L21, r"= 0.0763\ \sqrt{\text{in}}$.", 0.0763, sqrt_a(sut), 4)
check("L21 Ex2 r (in)", L21, r"$r = 1.0\ \text{mm} = 0.0394\ \text{in}$", 0.0394, r_f / 25.4, 4)
check("L21 Ex2 sqrt(r)", L21, r"$\sqrt{r} = 0.198\ \sqrt{\text{in}}$", 0.198, math.sqrt(r_f / 25.4), 3)
check("L21 Ex2 q", L21, r"{1 + 0.0763/0.198} = 0.722$", 0.722, q2, 3)
check("L21 Ex2 K_f", L21, r"$K_f = 1 + 0.722(2.07 - 1) = 1.773$", 1.773, Kf2, 3)
check("L21 Ex2 M (N m)", L21, r"(60\ \text{mm}) = 108\ \text{N m}$", 108, M21 / 1000, 0)
check("L21 Ex2 sigma_0 (MPa)", L21, r"{\pi (20)^3} = 137.5\ \text{MPa}$", 137.5, s0, 1)
check("L21 Ex2 sigma_ar (MPa)", L21, r"= 1.773(137.5) = 243.8\ \text{MPa}$", 243.8, sar21, 1)
check_sig("L21 Ex2 N (rev)", L21, r"\right)^{1/(-0.13446)} = 2.56 \times 10^{5}$", 2.56e5, N21)
check("L21 Ex2 distance (km)", L21, "revolutions, about 101 km.", 101,
      N21 * math.pi * 0.125 / 1000, 0)
check("L21 Ex2 K_f to two places", L21, "and $K_f = 1.77$. The plain body", 1.77, Kf2, 2)
check("L21 Ex2 plain body n_f", L21, "($n_f = 203/137.5 = 1.48$)", 1.48, 203 / 137.5, 2)
check("L21 Ex2 life rounded (rev)", L21, r"cracks after about $2.6 \times 10^5$", 2.6e5, N21, -4)
check("L21 Ex2 K_t sigma_0 (MPa)", L21, "$2.07(137.5) = 284.6$ MPa", 284.6, Kt * 137.5, 1)
second("L21 Ex2 q from r and sqrt(a) directly", 1 / (1 + 0.0763 / 0.198), q2, 6e-4)
second("L21 Ex2 K_f between 1 and K_t", float(1 < Kf2 < Kt), 1.0)

# ------------------------------------------------- L21 check-yourself
ka_m = ka_machined(500)
se_m = ka_m * kb(60) * 0.814 * 250
check("L21 Q1 k_a machined", L21, r"$k_a = 3.04(500)^{-0.217} = 0.789$", 0.789, ka_m, 3)
check("L21 Q1 S_e (MPa)", L21, r"(0.814)(250) = 127.5$ MPa", 127.5, se_m, 1)
check("L21 Q1 percent more", L21, "127.5$ MPa, 16 percent more", 16, 100 * (se_m / se1 - 1), 0)
s0max = 203 / round(Kf2, 3)
check("L21 Q2 sigma_0 (MPa)", L21, r"$\sigma_0 = 203/1.773 = 114.5$ MPa", 114.5, s0max, 1)
check("L21 Q2 M (N m)", L21, r"$M = 114.5(785.4\ \text{mm}^3) = 89.9$ N m", 89.9,
      114.5 * 785.4 / 1000, 1)
check("L21 Q2 per bearing (kN)", L21, "$89.9/0.060 = 1.50$ kN", 1.50, 89.9 / 0.060 / 1000, 2)
check("L21 Q2 axle (kN)", L21, "and the axle 3.0 kN", 3.0, 2 * 89.9 / 0.060 / 1000, 1)
check("L21 Q3 factor", L21, "so it comes out 1.77 times too small", 1.77, Kf2, 2)

# ------------------------------------------------- L22 Example 1, leaf spring
sm, sa, se, sut, sy = 420.0, 120.0, 330.0, 1400.0, 1250.0
smax, smin = sm + sa, sm - sa
inv = sa / se + sm / sut
nf1 = 1 / inv
sa_allow = se * (1 - sm / sut)
ny1 = sy / (sa + sm)
check("L22 Ex1 sigma_max (MPa)", L22, r"$\sigma_{\max} = 420 + 120 = 540\ \text{MPa}$", 540, smax, 0)
check("L22 Ex1 sigma_min (MPa)", L22, r"$\sigma_{\min} = 420 - 120 = 300\ \text{MPa}$", 300, smin, 0)
check("L22 Ex1 sigma_m (MPa)", L22, r"{2} = 420\ \text{MPa}$ and", 420, (smax + smin) / 2, 0)
check("L22 Ex1 sigma_a (MPa)", L22, r"{2} = 120\ \text{MPa}$.", 120, (smax - smin) / 2, 0)
check("L22 Ex1 term 1", L22, "= 0.364 + 0.300 = 0.664$", 0.364, sa / se, 3)
check("L22 Ex1 term 2", L22, "= 0.364 + 0.300 = 0.664$", 0.300, sm / sut, 3)
check("L22 Ex1 1/n_f", L22, "= 0.364 + 0.300 = 0.664$", 0.664, inv, 3)
check("L22 Ex1 n_f", L22, "so $n_f = 1.51$.", 1.51, nf1, 2)
check("L22 Ex1 sigma_a,allow (MPa)", L22, r"\right) = 231\ \text{MPa}$", 231, sa_allow, 0)
check("L22 Ex1 bump ratio", L22, "so the bumps can grow $231/120 = 1.93$ times", 1.93, sa_allow / sa, 2)
check("L22 Ex1 n_y", L22, r"$n_y = \dfrac{1250}{120 + 420} = 2.31$", 2.31, ny1, 2)
check("L22 Ex1 check point mean (MPa)", L22, r"= (634,\ 181)$ MPa", 634, 1.51 * 420, 0)
check("L22 Ex1 check point amplitude (MPa)", L22, r"= (634,\ 181)$ MPa", 181, 1.51 * 120, 0)
check("L22 Ex1 check sum", L22, "$181/330 + 634/1400 = 1.00$", 1.00, 181 / 330 + 634 / 1400, 2)
second("L22 Ex1 load line meets Goodman at n_f", (nf1 * sa) / se + (nf1 * sm) / sut, 1.0)

# ------------------------------------------------- L22 Example 2, sucker rod
d, Fmax, Fmin, sut, sy = 22.0, 48e3, 20e3, 800.0, 620.0
A = math.pi * d ** 2 / 4
smax, smin = Fmax / A, Fmin / A
sm2, sa2 = (smax + smin) / 2, (smax - smin) / 2
ka3 = ka_hot_rolled(sut)
se3 = ka3 * 1 * 0.85 * 1 * 0.814 * 0.5 * sut
t1, t2 = round(sa2, 1) / round(se3, 1), round(sm2, 1) / sut
nf2 = 1 / (sa2 / se3 + sm2 / sut)
ny2 = sy / smax
check("L22 Ex2 A (mm^2)", L22, r"{4} = 380.1\ \text{mm}^2$", 380.1, A, 1)
check("L22 Ex2 sigma_max (MPa)", L22, r"{380.1} = 126.3\ \text{MPa}$", 126.3, smax, 1)
check("L22 Ex2 sigma_min (MPa)", L22, r"{380.1} = 52.6\ \text{MPa}$", 52.6, smin, 1)
check("L22 Ex2 sigma_m (MPa)", L22, r"$\sigma_m = 89.4\ \text{MPa}$", 89.4, sm2, 1)
check("L22 Ex2 sigma_a (MPa)", L22, r"$\sigma_a = 36.8\ \text{MPa}$", 36.8, sa2, 1)
check("L22 Ex2 S_e' (MPa)", L22, "$S_e' = 0.5(800) = 400$ MPa", 400, 0.5 * sut, 0)
check("L22 Ex2 k_a", L22, r"$k_a = 38.6(800)^{-0.650} = 0.501$", 0.501, ka3, 3)
check("L22 Ex2 S_e (MPa)", L22, r"(0.814)(400) = 138.6\ \text{MPa}$", 138.6, se3, 1)
check("L22 Ex2 term 1", L22, "= 0.2655 + 0.1118 = 0.3773$", 0.2655, t1, 4)
check("L22 Ex2 term 2", L22, "= 0.2655 + 0.1118 = 0.3773$", 0.1118, t2, 4)
check("L22 Ex2 1/n_f", L22, "= 0.2655 + 0.1118 = 0.3773$", 0.3773, t1 + t2, 4)
check("L22 Ex2 n_f", L22, "so $n_f = 2.65$.", 2.65, nf2, 2)
check("L22 Ex2 n_y", L22, r"$n_y = \dfrac{620}{126.3} = 4.91$", 4.91, ny2, 2)
check("L22 Ex2 sigma_a + sigma_m (MPa)", L22, r"$\sigma_a + \sigma_m = 126.2$ MPa", 126.2,
      round(sa2, 1) + round(sm2, 1), 1)
second("L22 Ex2 sigma_a + sigma_m equals sigma_max unrounded", sa2 + sm2, smax)

# ------------------------------------------------- L22 check-yourself
inv_q1 = 120 / 330 + 504 / 1400
check("L22 Q1 mean (MPa)", L22, "rises to 504 MPa while", 504, 1.2 * 420, 0)
check("L22 Q1 term 2", L22, "= 0.364 + 0.360 = 0.724$", 0.360, 504 / 1400, 3)
check("L22 Q1 1/n_f", L22, "= 0.364 + 0.360 = 0.724$", 0.724, inv_q1, 3)
check("L22 Q1 n_f", L22, "so $n_f = 1.38$,", 1.38, 1 / inv_q1, 2)
inv_q2 = round(sa2, 1) / round(se3, 1) + round(sm2, 1) / sy
check("L22 Q2 term 1", L22, "= 0.266 + 0.144 = 0.410$", 0.266, round(sa2, 1) / round(se3, 1), 3)
check("L22 Q2 term 2", L22, "= 0.266 + 0.144 = 0.410$", 0.144, round(sm2, 1) / sy, 3)
check("L22 Q2 1/n_f", L22, "= 0.266 + 0.144 = 0.410$", 0.410, inv_q2, 3)
check("L22 Q2 n_f", L22, "$n_f = 2.44$, smaller than 2.65", 2.44, 1 / inv_q2, 2)

# ------------------------------------------------- HW7 P1, feeder springs
E, l, w, t, dl, sut, sy, se, f, hz = 207000.0, 60.0, 30.0, 4.0, 0.70, 1300.0, 1100.0, 420.0, 0.777, 60
I = w * t ** 3 / 12
Mclamp = 6 * E * I * dl / l ** 2
sa_p1 = Mclamp * (t / 2) / I
fsut = f * sut
a1, b1 = line_ab(fsut, se)
N1 = life(round(sa_p1, 1), round(a1, 1), round(b1, 5))
t_max = (se / 1.5) * l ** 2 / (3 * E * dl)
sa_2 = 3 * E * dl * 2.0 / l ** 2
check("HW7 P1 f at 1300 MPa (statement)", HW, "fraction is $f = 0.777$", 0.777, f_frac(1300), 3)
check("HW7 P1 sigma_a (MPa)", KEY, r"{(60\ \text{mm})^2} = 483.0\ \text{MPa}$", 483.0, sa_p1, 1)
check("HW7 P1 f S_ut (MPa)", KEY, r"$fS_{ut} = 0.777(1300) = 1010.1\ \text{MPa}$", 1010.1, fsut, 1)
check("HW7 P1 a (MPa)", KEY, r"{420} = 2429.3\ \text{MPa}$", 2429.3, a1, 1)
check("HW7 P1 b", KEY, r"\log\dfrac{1010.1}{420} = -0.12704$", -0.12704, b1, 5)
check_sig("HW7 P1 N (cycles)", KEY, r"^{1/(-0.12704)} = 3.33 \times 10^{5}", 3.33e5, N1)
check("HW7 P1 seconds (nearest 50)", KEY, r"3.33 \times 10^5/60 = 5550\ \text{s}", 5550,
      round(N1 / hz / 50) * 50, 0)
check("HW7 P1 minutes", KEY, r"5550\ \text{s} = 92$", 92, N1 / hz / 60, 0)
check("HW7 P1 answer minutes", KEY, "cycles, 92 minutes at 60 Hz", 92, N1 / hz / 60, 0)
check("HW7 P1 allowed sigma_a (MPa)", KEY, r"$\sigma_a \le 420/1.5 = 280$ MPa", 280, se / 1.5, 0)
check("HW7 P1 t_max (mm)", KEY, r"{3(207\,000)(0.70)} = 2.32\ \text{mm}$", 2.32, t_max, 2)
check("HW7 P1 sigma_a at 2.0 mm (MPa)", KEY, r"(2.0)/60^2 = 241.5$ MPa", 241.5, sa_2, 1)
check("HW7 P1 n_f at 2.0 mm", KEY, "$n_f = 420/241.5 = 1.74$", 1.74, se / sa_2, 2)
check("HW7 P1 stiffness ratio", KEY, "$(2.0/4.0)^3 = 1/8$ as stiff", 1 / 8, (2.0 / 4.0) ** 3, 3)
check("HW7 P1 width for equal stiffness (mm)", KEY, "but would need to be 240 mm wide", 240,
      w * (4.0 / 2.0) ** 3, 0)
l_scaled = l * sa_p1 / (se / 1.5)
check("HW7 P1 scaled length (mm)", KEY, "(for example $l = 104$ mm and $t = 6.9$ mm)", 104,
      math.ceil(l_scaled), 0)
check("HW7 P1 scaled thickness (mm)", KEY, "(for example $l = 104$ mm and $t = 6.9$ mm)", 6.9,
      104 * 4 / 60, 1)
check("HW7 P1 1/b", KEY, r"(483/420)^{-7.872}", -7.872, 1 / b1, 3)
second("HW7 P1 sigma from 3 E delta t / l^2", 3 * E * dl * t / l ** 2, sa_p1)
second("HW7 P1 life from 10^6 (s/S_e)^(1/b)", 1e6 * (sa_p1 / se) ** (1 / b1) / 1e5,
       life(sa_p1, a1, b1) / 1e5, 1e-6)
second("HW7 P1 stiffness with 8 leaves of 2 mm (ratio)", 8 * (2.0 / 4.0) ** 3, 1.0)
second("HW7 P1 scaled spring keeps k (ratio)", (6.9333 / 104) ** 3 / (4 / 60) ** 3, 1.0, 1e-3)
second("HW7 P1 scaled spring at the allowed stress (MPa)",
       3 * E * dl * (104 * 4 / 60) / 104 ** 2, 278.7, 0.1)

# ------------------------------------------------- HW7 P2, screen hanger rods
sut, sy, Kf, nreq, Fm, Fa = 470.0, 390.0, 1.6, 2.0, 11e3, 7e3
ka4 = ka_machined(sut)
se4 = ka4 * 1 * 0.85 * 1 * 0.897 * 0.5 * sut
A_req = nreq * Kf * (Fa / se4 + Fm / sut)
d_req = math.sqrt(4 * A_req / math.pi)


def rod(dd):
    A_ = math.pi * dd ** 2 / 4
    sa_, sm_ = Kf * Fa / A_, Kf * Fm / A_
    return 1 / (sa_ / se4 + sm_ / sut), sa_, sm_, A_


nf18, sa18, sm18, A18 = rod(18)
nf17 = rod(17)[0]
Sa_line = 1 / (1 / se4 + (Fm / Fa) / sut)
check("HW7 P2 S_e' (MPa)", KEY, r"$S_e' = 0.5(470) = 235\ \text{MPa}$", 235, 0.5 * sut, 0)
check("HW7 P2 k_a", KEY, r"$k_a = 3.04(470)^{-0.217} = 0.800$", 0.800, ka4, 3)
check("HW7 P2 S_e (MPa)", KEY, r"(0.897)(235) = 143.3\ \text{MPa}$", 143.3, se4, 1)
check("HW7 P2 A required (mm^2)", KEY, r"{470}\right) = 231.2\ \text{mm}^2$", 231.2, A_req, 1)
check("HW7 P2 d required (mm)", KEY, r"$d = \sqrt{4A/\pi} = 17.2$ mm", 17.2, d_req, 1)
check("HW7 P2 A at 18 mm (mm^2)", KEY, r"$A = 254.5\ \text{mm}^2$", 254.5, A18, 1)
check("HW7 P2 sigma_a at 18 mm (MPa)", KEY, r"{254.5} = 44.0\ \text{MPa}$", 44.0, sa18, 1)
check("HW7 P2 sigma_m at 18 mm (MPa)", KEY, r"{254.5} = 69.2\ \text{MPa}$", 69.2, sm18, 1)
check("HW7 P2 Goodman term 1", KEY, "= 0.307 + 0.147 = 0.454$", 0.307, round(sa18, 1) / round(se4, 1), 3)
check("HW7 P2 Goodman term 2", KEY, "= 0.307 + 0.147 = 0.454$", 0.147, round(sm18, 1) / sut, 3)
check("HW7 P2 1/n_f", KEY, "= 0.307 + 0.147 = 0.454$", 0.454, 1 / nf18, 3)
check("HW7 P2 n_f at 18 mm", KEY, "and $n_f = 2.20$. At 17 mm", 2.20, nf18, 2)
check("HW7 P2 n_f at 17 mm", KEY, "At 17 mm, $n_f = 1.96$", 1.96, nf17, 2)
check("HW7 P2 answer n_f", KEY, "with $n_f = 2.20$ (17 mm gives 1.96)", 2.20, nf18, 2)
check("HW7 P2 first-cycle peak (MPa)", KEY, r"$\sigma_a + \sigma_m = 113.2$ MPa", 113.2, sa18 + sm18, 1)
check("HW7 P2 n_y", KEY, r"$n_y = \dfrac{390}{113.2} = 3.45$", 3.45, sy / (sa18 + sm18), 2)
check("HW7 P2 Goodman on the load line (MPa)", KEY, r"/S_{ut}\right) = 96.9$ MPa", 96.9, Sa_line, 1)
check("HW7 P2 second-way n_f", KEY, "$96.9/44.0 = 2.20$", 2.20, Sa_line / sa18, 2)
check("HW7 P2 nominal peak (MPa)", KEY, "The nominal peak stress, 70.7 MPa", 70.7, (Fm + Fa) / A18, 1)
check("HW7 P2 cycles per day", KEY, "passes $10^6$ cycles in under a day", 1, float(15 * 86400 > 1e6), 0)
second("HW7 P2 n_f at the solved d equals 2.0", rod(d_req)[0], 2.0, 1e-9)
second("HW7 P2 second way equals first", Sa_line / sa18, nf18, 1e-9)
second("HW7 P2 tension stays positive (kN)", float(Fm - Fa > 0), 1.0)

# ------------------------------------------------- HW7 P3, spindle
sut, sy, D, d, r_f, Kt, arm = 590.0, 490.0, 30.0, 25.0, 2.5, 1.63, 60.0
Mmin, Mmax = 0.4e3 * arm, 2.8e3 * arm
Z3 = math.pi * d ** 3 / 32
s_min0, s_max0 = Mmin / Z3, Mmax / Z3
sm0, sa0 = (s_max0 + s_min0) / 2, (s_max0 - s_min0) / 2
q3 = q_neuber(sut, r_f)
Kf3 = 1 + q3 * (Kt - 1)
sm3, sa3 = Kf3 * sm0, Kf3 * sa0
de = 0.370 * d
kb3 = kb(de)
se5 = ka_machined(sut) * kb3 * 1 * 1 * 0.814 * 0.5 * sut
inv3 = sa3 / se5 + sm3 / sut
nf3 = 1 / inv3
ny3 = sy / (sa3 + sm3)
cycles = 2000 * 8000 * 1
Sa_ll = 1 / (1 / se5 + (sm3 / sa3) / sut)
nf_kt = 1 / (Kt * sa0 / se5 + Kt * sm0 / sut)
check("HW7 P3 D/d (statement)", HW, "for $D/d = 1.2$ and $r/d = 0.10$", 1.2, D / d, 1)
check("HW7 P3 r/d (statement)", HW, "for $D/d = 1.2$ and $r/d = 0.10$", 0.10, r_f / d, 2)
check("HW7 P3 cycles", KEY, r"(1\ \text{cycle/m}) = 1.6 \times 10^7$", 1.6e7, cycles, -5)
check("HW7 P3 M_min (N m)", KEY, r"(60\ \text{mm}) = 24\ \text{N m}$", 24, Mmin / 1000, 0)
check("HW7 P3 M_max (N m)", KEY, r"(60\ \text{mm}) = 168\ \text{N m}$", 168, Mmax / 1000, 0)
check("HW7 P3 Z (mm^3)", KEY, r"{32} = 1534\ \text{mm}^3$", 1534, Z3, 0)
check("HW7 P3 sigma_min0 (MPa)", KEY, "nominal stresses are $15.6$ and $109.5$ MPa", 15.6, s_min0, 1)
check("HW7 P3 sigma_max0 (MPa)", KEY, "nominal stresses are $15.6$ and $109.5$ MPa", 109.5, s_max0, 1)
check("HW7 P3 sigma_m0 (MPa)", KEY, r"$\sigma_{m0} = 62.6$ MPa and", 62.6, sm0, 1)
check("HW7 P3 sigma_a0 (MPa)", KEY, r"$\sigma_{a0} = 46.9$ MPa.", 46.9, sa0, 1)
check("HW7 P3 sqrt(a)", KEY, r"$\sqrt{a} = 0.0763\ \sqrt{\text{in}}$ at 85.6 kpsi", 0.0763, sqrt_a(sut), 4)
check("HW7 P3 r (in)", KEY, r"$r = 2.5\ \text{mm} = 0.0984\ \text{in}$", 0.0984, r_f / 25.4, 4)
check("HW7 P3 sqrt(r)", KEY, r"$\sqrt{r} = 0.314\ \sqrt{\text{in}}$", 0.314, math.sqrt(r_f / 25.4), 3)
check("HW7 P3 q", KEY, "$q = 1/(1 + 0.0763/0.314) = 0.804$", 0.804, q3, 3)
check("HW7 P3 K_f", KEY, "$K_f = 1 + 0.804(0.63) = 1.507$", 1.507, Kf3, 3)
check("HW7 P3 sigma_m (MPa)", KEY, r"$\sigma_m = 1.507(62.6) = 94.3$ MPa", 94.3, sm3, 1)
check("HW7 P3 sigma_a (MPa)", KEY, r"$\sigma_a = 1.507(46.9) = 70.7$ MPa", 70.7, sa3, 1)
check("HW7 P3 d_e (mm)", KEY, "$d_e = 0.370(25) = 9.25$ mm", 9.25, de, 2)
check("HW7 P3 k_b", KEY, "$k_b = (9.25/7.62)^{-0.107} = 0.979$", 0.979, kb3, 3)
check("HW7 P3 k_a", KEY, "$k_a = 0.761$;", 0.761, ka_machined(sut), 3)
check("HW7 P3 S_e (MPa)", KEY, "(0.814)(295) = 179.1$ MPa", 179.1, se5, 1)
check("HW7 P3 Goodman term 1", KEY, "= 0.395 + 0.160 = 0.555$", 0.395, sa3 / se5, 3)
check("HW7 P3 Goodman term 2", KEY, "= 0.395 + 0.160 = 0.555$", 0.160, sm3 / sut, 3)
check("HW7 P3 1/n_f", KEY, "= 0.395 + 0.160 = 0.555$", 0.555, inv3, 3)
check("HW7 P3 n_f", KEY, "so $n_f = 1.80$.", 1.80, nf3, 2)
check("HW7 P3 n_y", KEY, r"{70.7 + 94.3} = 2.97$", 2.97, ny3, 2)
check("HW7 P3 answer n_f", KEY, "infinite life with $n_f = 1.80$ by the", 1.80, nf3, 2)
check("HW7 P3 answer n_y", KEY, "and $n_y = 2.97$ against first-cycle yield", 2.97, ny3, 2)
check("HW7 P3 load-line amplitude (MPa)", KEY, "meets the Goodman line at an amplitude of 127.5 MPa",
      127.5, Sa_ll, 1)
check("HW7 P3 second-way n_f", KEY, "$127.5/70.7 = 1.80$", 1.80, Sa_ll / sa3, 2)
check("HW7 P3 n_f with K_t", KEY, "$n_f = 1.67$, slightly lower", 1.67, nf_kt, 2)
check("HW7 P3 nominal peak (MPa)", KEY, "110 MPa, is a fifth of", 110, s_max0, 0)
check("HW7 P3 rubric q", KEY, r"$q \approx 0.80$ and $K_f = 1.51$", 0.80, q3, 2)
check("HW7 P3 rubric K_f", KEY, r"$q \approx 0.80$ and $K_f = 1.51$", 1.51, Kf3, 2)
second("HW7 P3 second way equals first", Sa_ll / sa3, nf3, 1e-9)
second("HW7 P3 cycles exceed 10^6", float(cycles > 1e6), 1.0)
second("HW7 P3 S_e from the 50 percent value times k_e",
       0.814 * ka_machined(sut) * kb3 * 295, se5, 1e-9)

# ------------------------------------------------- the presentations
D20 = "slides/l20-fatigue-sn-pre-class.html"
D21 = "slides/l21-marin-notch-pre-class.html"
D22 = "slides/l22-goodman-pre-class.html"
check("D20 test time at 2000 rev/min (min)", D20, r"10^6/2000 = 500", 500, 1e6 / 2000, 0)
check("D20 test time (h)", D20, "About 8.3 hours", 8.3, 1e6 / 2000 / 60, 1)
check("D20 S_e' of hot-rolled 1045 (MPa)", D20, "0.5(570) = 285", 285, 0.5 * 570, 0)
fs = 0.849 * 690
a20, b20 = line_ab(fs, 345)
check("D20 f at 690 MPa", D20, "0.849 at", 0.849, f_frac(690), 3)
check("D20 f S_ut (MPa)", D20, "fS_{ut} = 0.849(690) = 585.8", 585.8, fs, 1)
check("D20 a (MPa)", D20, "a = 585.8^2/345 = 994.7", 994.7, a20, 1)
check("D20 b", D20, "= -0.07665", -0.07665, b20, 5)
check("D20 percent above S_e'", D20, "16 percent above", 16, 100 * (400 / 345 - 1), 0)
check("D20 1/b", D20, r"\right)^{-13.046} = 1.45", -13.046, 1 / -0.07665, 3)
N400 = life(400, 994.7, -0.07665)
check_sig("D20 N at 400 MPa", D20, r"\right)^{-13.046} = 1.45 \times 10^{5}", 1.45e5, N400)
check("D20 minutes at 2000 rev/min", D20, "At the machine's 2,000 revolutions per minute that is 73 minutes", 73, N400 / 2000, 0)
check_sig("D20 N at 360 MPa (unrounded line)", D20, r"to \(5.74 \times 10^5\) cycles", 5.74e5, life(360, a20, b20))
check("D20 life ratio", D20, "0.9^{-13.046} = 3.95", 3.95, 0.9 ** (1 / -0.07665), 2)
check("D20 valve spring hours", D20, "200{,}000 / 40 = 5000", 5000, 200000 / 40, 0)
check("D20 valve openings per minute", D20, "2500/2 = 1250", 1250, 2500 / 2, 0)
check_sig("D20 valve spring cycles", D20, r"= 3.75 \times 10^{8}", 3.75e8, 5000 * 60 * 1250)
check("D20 times the knee", D20, "That is 375 times", 375, 3.75e8 / 1e6, 0)
ka50 = ka_machined(690)
kb40 = kb(40)
se40 = ka50 * kb40 * 345
check("D21 k_a machined 1050", D21, r"k_a = 3.04(690)^{-0.217} = 0.736", 0.736, ka50, 3)
check("D21 k_a as-forged 1050", D21, "0.387: less than 40 percent", 0.387, 54.9 * 690 ** -0.758, 3)
check("D21 k_b at 40 mm", D21, r"k_b = (40/7.62)^{-0.107} = 0.837", 0.837, kb40, 3)
check("D21 k_b at 100 mm", D21, r"k_b = 1.51(100)^{-0.157} = 0.733", 0.733, kb(100), 3)
check("D21 1/sqrt(3)", D21, r"1/\sqrt{3} = 0.577", 0.577, 1 / math.sqrt(3), 3)
check("D21 S_e of the 40 mm shaft (MPa)", D21, r"\(= 213\ \text{MPa}\)", 213, se40, 0)
check("D21 percent lost", D21, "cost this 690 MPa steel 38 percent", 38, 100 * (1 - se40 / 345), 0)
check("D21 fraction of S_ut", D21, r"That is \(0.31\,S_{ut}\)", 0.31, se40 / 690, 2)
check("D21 with rounded factors (MPa)", D21, "0.84 first gives 214 MPa", 214, 0.74 * 0.84 * 345, 0)
check("D21 tank pressurizations", D21, "After 3,057 pressurizations (1,221 in service, then 1,836", 3057, 1221 + 1836, 0)
check("D21 D/d", D21, "D/d = 60/40 = 1.5", 1.5, 60 / 40, 1)
check("D21 r/d", D21, "r/d = 2/40 = 0.05", 0.05, 2 / 40, 2)
t = 690 / KPSI
check("D21 Neuber term 2", D21, r"0.246 - 0.308 + 0.151 - 0.027", 0.308, 3.08e-3 * t, 3)
check("D21 Neuber term 3", D21, r"0.246 - 0.308 + 0.151 - 0.027", 0.151, 1.51e-5 * t * t, 3)
check("D21 Neuber term 4", D21, r"0.246 - 0.308 + 0.151 - 0.027", 0.027, 2.67e-8 * t ** 3, 3)
check("D21 sqrt(a)", D21, r"= 0.0622\ \sqrt{\text{in}}", 0.0622, sqrt_a(690), 4)
check("D21 r (in)", D21, r"r = 2\ \text{mm} = 0.0787\ \text{in}", 0.0787, 2 / 25.4, 4)
check("D21 sqrt(r)", D21, r"\sqrt{r} = 0.281\ \sqrt{\text{in}}", 0.281, math.sqrt(2 / 25.4), 3)
check("D21 q", D21, "0.0622/0.281} = 0.82", 0.82, q_neuber(690, 2), 2)
check("D21 K_f", D21, "K_f = 1 + 0.82(2.07 - 1) = 1.88", 1.88, 1 + q_neuber(690, 2) * 1.07, 2)
check("D21 forged S_e (MPa)", D21, "from 213 to 112 MPa", 112, 54.9 * 690 ** -0.758 * kb40 * 345, 0)
check("D21 150 mm S_e (MPa)", D21, "The 150 mm section gives 175 MPa", 175, ka50 * kb(150) * 345, 0)
check("D21 99.9 percent S_e (MPa)", D21, "the reliability 160 MPa", 160, se40 * 0.753, 0)
check("D22 sigma_m (MPa)", D22, r"\sigma_m = (250 + (-50))/2 = 100", 100, (250 - 50) / 2, 0)
check("D22 sigma_a (MPa)", D22, r"\sigma_a = (250 - (-50))/2 = 150", 150, (250 + 50) / 2, 0)
check("D22 R", D22, "R = -50/250 = -0.2", -0.2, -50 / 250, 1)
g = 150 / 213 + 100 / 690
check("D22 Goodman term 1", D22, "= 0.704 + 0.145 = 0.849", 0.704, 150 / 213, 3)
check("D22 Goodman term 2", D22, "= 0.704 + 0.145 = 0.849", 0.145, 100 / 690, 3)
check("D22 1/n_f", D22, "= 0.704 + 0.145 = 0.849", 0.849, g, 3)
check("D22 n_f", D22, r"Fatigue governs: report \(n_f = 1.18\)", 1.18, 1 / g, 2)
check("D22 n_y", D22, "{150 + 100} = 2.32", 2.32, 580 / 250, 2)
check("D22 Soderberg", D22, "Soderberg gives 1.14 and Gerber 1.36", 1.14, 1 / (150 / 213 + 100 / 580), 2)
A_, B_ = (100 / 690) ** 2, 150 / 213
gerber = (-B_ + math.sqrt(B_ * B_ + 4 * A_)) / (2 * A_)
check("D22 Gerber", D22, "Soderberg gives 1.14 and Gerber 1.36", 1.36, gerber, 2)
# The slider on this slide computes with the unrounded S_e of its script
# (var SE=212.6, part of the unchanged engine), so the answer quotes what
# the slider shows.
_se_line = next(l for l in (WEEK / D22).read_text().splitlines() if "var SE=" in l)
SE_SLIDER = float(_se_line.split("var SE=")[1].split(",")[0])
check("D22 fully reversed n_f", D22, "falls from 1.42 to 1.08", 1.42, SE_SLIDER / 150, 2)
check("D22 zero-to-max n_f", D22, "falls from 1.42 to 1.08", 1.08, 1 / (150 / SE_SLIDER + 150 / 690), 2)
second("D22 slider S_e rounds to the card's 213 MPa", round(SE_SLIDER), 213, 0)
# Second way: the machined 40 mm 1050 shaft of L21, S_e = k_a k_b (0.5 S_ut).
second("D22 slider S_e is the L21 shaft's (k_a k_b 0.5 S_ut)", SE_SLIDER,
       3.04 * 690 ** -0.217 * (40 / 7.62) ** -0.107 * 0.5 * 690, 0.05)
check("D22 pen spring R", D22, "R = 4/10 = 0.4", 0.4, 4 / 10, 1)
check("D22 pen spring mean", D22, "(10 + 4)/2 = 7", 7, (10 + 4) / 2, 0)
check("D22 pen spring amplitude", D22, "(10 - 4)/2 = 3", 3, (10 - 4) / 2, 0)
second("D22 Gerber root satisfies its equation", gerber * B_ + A_ * gerber ** 2, 1.0, 1e-9)

# ---------------------------------------------- interactive pieces (checks/check_week08_pieces.py)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_week08_pieces  # noqa: E402
check_week08_pieces.run(check, second)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<34} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<34} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
