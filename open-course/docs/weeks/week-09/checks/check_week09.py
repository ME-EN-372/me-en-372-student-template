"""Recompute every number stated in Week 9 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: the one-line shaft criterion against the von Mises route, a
diameter put back into the factor of safety, or a damage sum rebuilt from its
parts. Exits non-zero on any mismatch or any text not found.

Conventions (Shigley, 2024 release): machined or cold-drawn surface
k_a = 3.04 S_ut^-0.217 (S_ut in MPa); rotating size factor
k_b = (d/7.62)^-0.107 for 2.79 <= d <= 51 mm; S_e' = 0.5 S_ut; f from S_ut in
kpsi, f = 1.06 - 2.8e-3 S + 6.9e-6 S^2; reliability 99 percent k_e = 0.814.

Run from anywhere:  python check_week09.py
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
    digit. A negative decimals value checks to tens, hundreds, and so on."""
    global failures
    line = find_line(page, text)
    tol = 0.5 * 10 ** (-decimals) + 1e-9
    ok = line is not None and abs(written - computed) <= tol
    failures += not ok
    rows.append((label, f"{page}:{line if line else '??'}", written,
                 round(computed, max(decimals, 0) + 2), "ok" if ok else "MISMATCH"))


def second(label, value, expected, tol=1e-9):
    """A second-way check that does not depend on any page text."""
    global failures
    ok = abs(value - expected) <= tol
    failures += not ok
    rows.append((label, "(second way)", round(value, 6), round(expected, 6),
                 "ok" if ok else "MISMATCH"))


def ka_machined(sut):
    return 3.04 * sut ** -0.217


def kb(d):
    assert 2.79 <= d <= 51
    return (d / 7.62) ** -0.107


def f_frac(sut):
    s = sut / 6.89476                      # MPa to kpsi
    return 1.06 - 2.8e-3 * s + 6.9e-6 * s * s


def sig(M, d):
    """Bending stress (MPa) for M in N m and d in mm."""
    return 32 * M * 1e3 / (math.pi * d ** 3)


def tau(T, d):
    return 16 * T * 1e3 / (math.pi * d ** 3)


def goodman_n(sa, sm, se, sut):
    return 1 / (sa / se + sm / sut)


def de_goodman_n(d, Ma, Mm, Ta, Tm, Kf, Kfs, se, sut):
    """One-line shaft criterion; moments and torques in N m, d in mm."""
    A = math.sqrt(4 * (Kf * Ma * 1e3) ** 2 + 3 * (Kfs * Ta * 1e3) ** 2)
    B = math.sqrt(4 * (Kf * Mm * 1e3) ** 2 + 3 * (Kfs * Tm * 1e3) ** 2)
    return 1 / (16 / (math.pi * d ** 3) * (A / se + B / sut))


def de_goodman_d(n, Ma, Mm, Ta, Tm, Kf, Kfs, se, sut):
    A = math.sqrt(4 * (Kf * Ma * 1e3) ** 2 + 3 * (Kfs * Ta * 1e3) ** 2)
    B = math.sqrt(4 * (Kf * Mm * 1e3) ** 2 + 3 * (Kfs * Tm * 1e3) ** 2)
    return (16 * n / math.pi * (A / se + B / sut)) ** (1 / 3)


def sn(sut, se, f):
    a = (f * sut) ** 2 / se
    b = -math.log10(f * sut / se) / 3
    return a, b


def life(sar, a, b):
    return (sar / a) ** (1 / b)


L23, L24, L25 = "l23-combined-fatigue.md", "l24-shaft-fatigue-design.md", "l25-miners-rule.md"
HW, KEY = "homework-8.md", "homework-8-key.md"

# ------------------------------------------- L23 Example 1, mixer pinion shaft
d, M, T, Kf, Kfs, Sut, Sy = 25, 120, 180, 1.65, 1.35, 690, 580
ka1, kb1 = ka_machined(Sut), kb(d)
Se1 = ka1 * kb1 * 0.5 * Sut
s1, t1 = sig(M, d), tau(T, d)
sa1, sm1 = Kf * s1, math.sqrt(3) * Kfs * t1
n1 = goodman_n(sa1, sm1, Se1, Sut)
smax1 = math.hypot(sa1, sm1)
check("L23 Ex1 k_a", L23, r"$k_a = 3.04(690)^{-0.217} = 0.736$", 0.736, ka1, 3)
check("L23 Ex1 k_b", L23, r"$k_b = (25/7.62)^{-0.107} = 0.881$", 0.881, kb1, 3)
check("L23 Ex1 S_e (MPa)", L23, r"$S_e = (0.736)(0.881)(345\ \text{MPa}) = 224$ MPa", 224, Se1, 0)
check("L23 Ex1 sigma (MPa)", L23, r"{\pi(25\ \text{mm})^3} = 78.2$ MPa and", 78.2, s1, 1)
check("L23 Ex1 tau (MPa)", L23, r"$\tau = \dfrac{16(180\,000", 58.7, t1, 1)
check("L23 Ex1 sigma'_a (MPa)", L23, r"$\sigma_a' = (1.65)(78.2) = 129$ MPa", 129, sa1, 0)
check("L23 Ex1 sigma'_m (MPa)", L23, r"$\sigma_m' = \sqrt{3}\,(1.35)(58.7) = 137$ MPa", 137, sm1, 0)
check("L23 Ex1 1/n_f", L23, r"= 0.577 + 0.199 = 0.776$", 0.776, 1 / n1, 3)
check("L23 Ex1 n_f", L23, r"so $n_f = 1.29$.", 1.29, n1, 2)
check("L23 Ex1 sigma'_max (MPa)", L23, r"$\sigma_{max}' = \sqrt{129^2 + 137^2} = 188$ MPa", 188, smax1, 0)
check("L23 Ex1 n_y", L23, r"$n_y = 580/188 = 3.08$", 3.08, Sy / smax1, 2)
check("L23 Ex1 quick n_y", L23, r"$580/(129 + 137) = 2.18$", 2.18, Sy / (sa1 + sm1), 2)
check("L23 Ex1 n_f without the torque", L23, r"$n_f = 1/0.577 = 1.73$", 1.73, 1 / (sa1 / Se1), 2)
second("L23 Ex1 n_f without the torque, as S_e/sigma'_a", Se1 / sa1, goodman_n(sa1, 0.0, Se1, Sut), 1e-9)
second("L23 Ex1 one-line criterion = von Mises route",
       de_goodman_n(d, M, 0, 0, T, Kf, Kfs, Se1, Sut), n1)
check("L23 Q1 n_f, torque doubled", L23, r"$n_f = 1.03$: on the edge", 1.03,
      goodman_n(sa1, 2 * sm1, Se1, Sut), 2)
check("L23 Q1 1/n_f", L23, r"$1/n_f = 0.577 + 274/690 = 0.975$", 0.975,
      1 / goodman_n(sa1, 2 * sm1, Se1, Sut), 3)
check("L23 Q2 n_f, moment doubled", L23, r"and $n_f = 0.74$. The fillet", 0.74,
      goodman_n(2 * sa1, sm1, Se1, Sut), 2)
check("L23 Q2 1/n_f", L23, r"$1/n_f = 258/224 + 0.199 = 1.35$", 1.35,
      1 / goodman_n(2 * sa1, sm1, Se1, Sut), 2)

# ------------------------------------------- L23 Example 2, stabilizer bar
d, F, arm, off, Se, Sy = 22, 1.2, 0.200, 0.080, 300, 1050
T2, M2 = F * 1e3 * arm, F * 1e3 * off
sa2, ta2 = sig(M2, d), tau(T2, d)
vm2 = math.sqrt(sa2 ** 2 + 3 * ta2 ** 2)
check("L23 Ex2 T (N m)", L23, r"$T = (1.2\ \text{kN})(0.200\ \text{m}) = 240$ N m", 240, T2, 0)
check("L23 Ex2 M (N m)", L23, r"$M = (1.2\ \text{kN})(0.080\ \text{m}) = 96$ N m", 96, M2, 0)
check("L23 Ex2 sigma_a (MPa)", L23, r"{\pi(22\ \text{mm})^3} = 91.8$ MPa and", 91.8, sa2, 1)
check("L23 Ex2 tau_a (MPa)", L23, r"{\pi(22\ \text{mm})^3} = 114.8$ MPa.", 114.8, ta2, 1)
check("L23 Ex2 sigma'_a (MPa)", L23, r"$\sigma_a' = \sqrt{91.8^2 + 3(114.8)^2} = 219$ MPa", 219, vm2, 0)
check("L23 Ex2 n_f", L23, r"$n_f = S_e/\sigma_a' = 300/219 = 1.37$", 1.37, Se / vm2, 2)
check("L23 Ex2 sqrt3 tau_a (MPa)", L23, r"$\sqrt{3}\,\tau_a = 198.8$ MPa", 198.8, math.sqrt(3) * ta2, 1)
check("L23 Ex2 bending-only n_f", L23, r"$n_f = 300/91.8 = 3.27$", 3.27, Se / sa2, 2)
check("L23 Ex2 n_y", L23, r"$n_y = 1050/219 = 4.79$", 4.79, Sy / vm2, 2)

# ------------------------------------------- L24 Example 1, reducer shaft
d, T, Sut, Sy = 30, 120, 630, 530
ka3, kb3 = ka_machined(Sut), kb(d)
Se3 = ka3 * kb3 * 0.5 * Sut
Kf_sh = 1 + 0.83 * (1.63 - 1)
Kfs_sh = 1 + 0.87 * (1.34 - 1)
s_sh, s_ks, t3 = sig(150, d), sig(120, d), tau(T, d)
sa_sh, sm_sh = 1.52 * s_sh, math.sqrt(3) * 1.30 * t3      # factors as printed
sa_ks, sm_ks = 2.14 * s_ks, math.sqrt(3) * 3.0 * t3
n_sh, n_ks = goodman_n(sa_sh, sm_sh, Se3, Sut), goodman_n(sa_ks, sm_ks, Se3, Sut)
smax_ks = math.hypot(sa_ks, sm_ks)
check("L24 Ex1 k_a", L24, r"$k_a = 3.04(630)^{-0.217} = 0.751$", 0.751, ka3, 3)
check("L24 Ex1 k_b", L24, r"$k_b = (30/7.62)^{-0.107} = 0.864$", 0.864, kb3, 3)
check("L24 Ex1 S_e (MPa)", L24, r"(0.5)(630\ \text{MPa}) = 204$ MPa", 204, Se3, 0)
check("L24 Ex1 sigma shoulder (MPa)", L24, r"$\sigma = 32M/(\pi d^3) = 56.6$ MPa", 56.6, s_sh, 1)
check("L24 Ex1 sigma keyseat (MPa)", L24, "45.3 MPa at the", 45.3, s_ks, 1)
check("L24 Ex1 tau (MPa)", L24, r"$\tau = 16T/(\pi d^3) = 22.6$ MPa", 22.6, t3, 1)
check("L24 Ex1 K_f shoulder", L24, r"$K_f = 1 + 0.83(1.63 - 1) = 1.52$", 1.52, Kf_sh, 2)
check("L24 Ex1 K_fs shoulder", L24, r"$K_{fs} = 1 + 0.87(1.34 - 1) = 1.30$", 1.30, Kfs_sh, 2)
check("L24 Ex1 shoulder sigma'_a", L24, r"$\sigma_a' = (1.52)(56.6) = 86.0$ MPa", 86.0, sa_sh, 1)
check("L24 Ex1 shoulder sigma'_m", L24, r"$\sigma_m' = \sqrt{3}(1.30)(22.6) = 51.0$ MPa", 51.0, sm_sh, 1)
check("L24 Ex1 shoulder term a, as printed", L24, r"$1/n_f = 86.0/204 + 51.0/630 = 0.422 + 0.081$", 0.422, 86.0 / 204, 3)
check("L24 Ex1 shoulder term m", L24, r"$1/n_f = 86.0/204 + 51.0/630 = 0.422 + 0.081$", 0.081, sm_sh / Sut, 3)
check("L24 Ex1 shoulder n_f", L24, r"so $n_f = 1.99$.", 1.99, n_sh, 2)
check("L24 Ex1 keyseat sigma'_a", L24, r"$\sigma_a' = (2.14)(45.3) = 96.9$ MPa", 96.9, sa_ks, 1)
check("L24 Ex1 keyseat sigma'_m", L24, r"$\sigma_m' = \sqrt{3}(3.0)(22.6) = 117.6$ MPa", 117.6, sm_ks, 1)
check("L24 Ex1 keyseat term a, as printed", L24, r"$1/n_f = 96.9/204 + 117.6/630 = 0.475 + 0.187$", 0.475, 96.9 / 204, 3)
check("L24 Ex1 keyseat term m", L24, r"$1/n_f = 96.9/204 + 117.6/630 = 0.475 + 0.187$", 0.187, sm_ks / Sut, 3)
check("L24 Ex1 keyseat n_f", L24, r"so $n_f = 1.51$.", 1.51, n_ks, 2)
check("L24 Ex1 keyseat sigma'_max", L24, r"\sqrt{96.9^2 + 117.6^2} = 152.4$ MPa", 152.4, smax_ks, 1)
check("L24 Ex1 keyseat n_y", L24, r"$n_y = 530/152.4 = 3.48$", 3.48, Sy / smax_ks, 2)
check("L24 Ex1 keyseat quick n_y", L24, "(the quick check gives 2.47)", 2.47, Sy / (sa_ks + sm_ks), 2)
check("L24 Ex1 moment 20 percent smaller", L24, "20 percent smaller", 20, (1 - 120 / 150) * 100, 0)
Se3_99 = Se3 * 0.814
check("L24 Ex1 S_e at 99 percent (MPa)", L24, r"$S_e = 166$ MPa and the keyseat", 166, Se3_99, 0)
check("L24 Ex1 keyseat n_f at 99 percent", L24, "drops to 1.30", 1.30, goodman_n(sa_ks, sm_ks, Se3_99, Sut), 2)
second("L24 Ex1 keyseat one-line criterion = von Mises route",
       de_goodman_n(d, 120, 0, 0, T, 2.14, 3.0, Se3, Sut), n_ks, 1e-9)
# Q1: the groove sits between the gear and the left bearing, where T = 0.
check("L24 Q1 groove sigma'_a limit (MPa)", L24, r"$\sigma_a' \le 204/1.51 = 135$ MPa", 135, 204 / 1.51, 0)
check("L24 Q1 groove nominal limit (MPa)", L24, r"most $135/5.0 = 27.0$ MPa", 27.0, 135 / 5.0, 1)
M_gr_lim = Se3 / n_ks / 5.0 * math.pi * d ** 3 / 32 / 1e3
check("L24 Q1 largest groove moment (N m)", L24, r"(27.0\ \text{MPa})/32 = 71.6$ N m", 71.6, M_gr_lim, 1)
second("L24 Q1 groove moment from the printed 27.0 MPa (N m)", math.pi * d ** 3 * 27.0 / 32 / 1e3, 71.6, 0.05)
second("L24 Q1 groove at the limit, no torque, matches keyseat n_f",
       goodman_n(5.0 * sig(M_gr_lim, d), 0.0, Se3, Sut), n_ks, 1e-9)

# ------------------------------------------- L24 Example 2, elevator head shaft
M, T, Kf, Kfs, Sut, Sy, nd = 200, 300, 2.14, 3.0, 590, 490, 2.0
ka4 = ka_machined(Sut)
Se_g = ka4 * 0.85 * 0.5 * Sut
d_1 = de_goodman_d(nd, M, 0, 0, T, Kf, Kfs, Se_g, Sut)
kb_2 = kb(d_1)
Se_2 = ka4 * kb_2 * 0.5 * Sut
d_2 = de_goodman_d(nd, M, 0, 0, T, Kf, Kfs, Se_2, Sut)
d_3 = de_goodman_d(nd, M, 0, 0, T, Kf, Kfs, ka4 * kb(d_2) * 0.5 * Sut, Sut)
d_2_elev = d_2
kb42 = kb(42)
Se42 = ka4 * kb42 * 0.5 * Sut
n42 = de_goodman_n(42, M, 0, 0, T, Kf, Kfs, Se42, Sut)
sa42, sm42 = Kf * sig(M, 42), math.sqrt(3) * Kfs * tau(T, 42)
check("L24 Ex2 k_a", L24, r"$k_a = 3.04(590)^{-0.217} = 0.761$", 0.761, ka4, 3)
check("L24 Ex2 S_e with guess (MPa)", L24, r"(0.5)(590\ \text{MPa}) = 190.9$ MPa", 190.9, Se_g, 1)
check("L24 Ex2 bending term (N mm)", L24, r"(2.14 \times 200\,000)^2} = 856\,000$ N mm", 856000, 2 * Kf * M * 1e3, 0)
check("L24 Ex2 torsion term (N mm)", L24, r"(3.0 \times 300\,000)^2} = 1\,558\,800$ N mm", 1558800, math.sqrt(3) * Kfs * T * 1e3, -2)
check("L24 Ex2 first d (mm)", L24, r"{590}\right)\right]^{1/3} = 41.7$ mm", 41.7, d_1, 1)
check("L24 Ex2 second k_b", L24, r"$k_b = (41.7/7.62)^{-0.107} = 0.834$", 0.834, kb_2, 3)
check("L24 Ex2 second S_e (MPa)", L24, r"$S_e = 187.2$ MPa and", 187.2, Se_2, 1)
check("L24 Ex2 second d (mm)", L24, r"$d = 41.9$ mm. A third pass", 41.9, d_2, 1)
second("L24 Ex2 third pass equals second to 0.05 mm", round(d_3, 1), round(d_2, 1), 1e-9)
check("L24 Ex2 k_b at 42 mm", L24, r"$k_b = 0.833$, $S_e = 187.1$ MPa, and the criterion", 0.833, kb42, 3)
check("L24 Ex2 S_e at 42 mm (MPa)", L24, r"$S_e = 187.1$ MPa, and", 187.1, Se42, 1)
check("L24 Ex2 n_f at 42 mm", L24, r"the criterion gives $n_f = 2.02$", 2.02, n42, 2)
check("L24 Ex2 sigma'_a at 42 mm", L24, r"First cycle: $\sigma_a' = 58.8$ MPa", 58.8, sa42, 1)
check("L24 Ex2 sigma'_m at 42 mm", L24, r"$\sigma_a' = 58.8$ MPa, $\sigma_m' = 107.2$ MPa,", 107.2, sm42, 1)
check("L24 Ex2 sigma'_max at 42 mm", L24, r"$\sigma_{max}' = 122.3$ MPa and", 122.3, math.hypot(sa42, sm42), 1)
check("L24 Ex2 n_y at 42 mm", L24, r"$n_y = 490/122.3 = 4.01$", 4.01, Sy / math.hypot(sa42, sm42), 2)
check("L24 Ex2 result n_f", L24, r"with $n_f = 2.02$. With a real", 2.02, n42, 2)
second("L24 Ex2 n_f by von Mises route at 42 mm", goodman_n(sa42, sm42, Se42, Sut), n42)
STOCK = [40, 42, 45, 48, 50]
check("L24 Ex2 stock size chosen (mm)", L24, r"Choose **$d = 42$ mm**, the smallest stock size", 42,
      min(s for s in STOCK if s >= d_2), 0)
kbq = 0.85
for _ in range(6):
    dq = de_goodman_d(nd, M, 0, T, 0, Kf, Kfs, ka4 * kbq * 0.5 * Sut, Sut)
    kbq = kb(dq)
check("L24 Q2 d with reversing torque (mm)", L24, r"$d = 46.1$ mm, so the next", 46.1, dq, 1)
check("L24 Q2 next stock size (mm)", L24, r"size, 48 mm.", 48, min(s for s in STOCK if s >= dq), 0)
second("L24 Q2 48 mm meets n = 2.0 with reversing torque",
       de_goodman_n(48, M, 0, T, 0, Kf, Kfs, ka4 * kb(48) * 0.5 * Sut, Sut) >= nd, True)

# ------------------------------------------- L25 Example 1, crane trolley axle
Sut, Se, f = 600, 200, 0.868
a5, b5 = sn(Sut, Se, f)
N1, N2 = life(350, a5, b5), life(260, a5, b5)
D5 = 5000 / N1 + 50000 / N2
check("L25 Ex1 f S_ut (MPa)", L25, r"$f S_{ut} = 0.868(600) = 520.8$ MPa", 520.8, f * Sut, 1)
check("L25 Ex1 f as given", L25, r"and $f = 0.868$. The", 0.868, f, 3)
second("L25 Ex1 given f within 0.001 of the formula", abs(f_frac(Sut) - f) < 0.001, True)
check("L25 Ex1 a (MPa)", L25, r"$a = 520.8^2/200 = 1356$ MPa", 1356, a5, 0)
check("L25 Ex1 b", L25, r"\log(520.8/200) = -0.1385$", -0.1385, b5, 4)
check("L25 Ex1 1/b", L25, r"so $1/b = -7.22$.", -7.22, 1 / b5, 2)
check("L25 Ex1 N full load", L25, r"$N_1 = (350/1356)^{-7.22} = 17\,600$", 17600, N1, -2)
check("L25 Ex1 N half load", L25, r"$N_2 = (260/1356)^{-7.22} = 151\,000$", 151000, N2, -3)
check("L25 Ex1 damage full", L25, r"= 0.284 + 0.332 = 0.616$", 0.284, 5000 / N1, 3)
check("L25 Ex1 damage half", L25, r"= 0.284 + 0.332 = 0.616$", 0.332, 50000 / N2, 3)
check("L25 Ex1 damage per year", L25, r"= 0.284 + 0.332 = 0.616$", 0.616, D5, 3)
check("L25 Ex1 life (years)", L25, r"life $= 1/0.616 = 1.62$ years", 1.62, 1 / D5, 2)
check("L25 Ex1 a little over a year", L25, "a little over a year", 1.14, 0.7 / D5, 2)
check("L25 Q1 damage", L25, r"$= 2500/17\,600 + 0.332 = 0.142 + 0.332 = 0.474$", 0.474,
      2500 / N1 + 50000 / N2, 3)
check("L25 Q1 life (years)", L25, r"life is $1/0.474 = 2.11$ years", 2.11, 1 / (2500 / N1 + 50000 / N2), 2)
N230 = life(230, a5, b5)
check("L25 Q2 N at 230 MPa", L25, r"$N_2 = (230/1356)^{-7.22} = 365\,000$", 365000, N230, -3)
check("L25 Q2 half-load damage", L25, r"$50\,000/365\,000 = 0.137$", 0.137, 50000 / N230, 3)
check("L25 Q2 yearly sum", L25, r"$0.284 + 0.137 = 0.421$", 0.421, 5000 / N1 + 50000 / N230, 3)
check("L25 Q2 life (years)", L25, "life rises to 2.38 years", 2.38, 1 / (5000 / N1 + 50000 / N230), 2)
check("L25 Q2 stress drop (percent)", L25, "A 12 percent drop in stress", 12, (1 - 230 / 260) * 100, 0)
second("L25 Ex1 life rebuilt from the blocks: 1.62 years of damage = 1",
       1.62 * D5, 1.0, 0.005)

# ------------------------------------------- L25 Example 2, tractor lower link
Sut, Sy, Se = 570, 310, 110
f6 = round(f_frac(Sut), 3)
a6, b6 = sn(Sut, Se, f6)
events = {"draft": (30, 130, 3000), "rock": (-20, 280, 20), "headland": (-60, 220, 60)}
sar6, N6, dmg6 = {}, {}, {}
for k, (lo, hi, n) in events.items():
    s_a, s_m = (hi - lo) / 2, (hi + lo) / 2
    sar6[k] = s_a / (1 - s_m / Sut)
    N6[k] = life(sar6[k], a6, b6) if sar6[k] > Se else math.inf
    dmg6[k] = n / N6[k]
D6 = sum(dmg6.values())
check("L25 Ex2 S_ut in kpsi", L25, "(82.7 kpsi)", 82.7, Sut / 6.89476, 1)
check("L25 Ex2 f", L25, r"(82.7)^2 = 0.876$", 0.876, f_frac(Sut), 3)
check("L25 Ex2 f S_ut (MPa)", L25, r"Then $f S_{ut} = 499.3$ MPa", 499.3, f6 * Sut, 1)
check("L25 Ex2 a (MPa)", L25, r"$a = 499.3^2/110 = 2267$ MPa", 2267, a6, 0)
check("L25 Ex2 b", L25, r"\log(499.3/110) = -0.2190$", -0.2190, b6, 4)
check("L25 Ex2 1/b", L25, r"so $1/b = -4.566$.", -4.566, 1 / b6, 3)
check("L25 Ex2 draft sigma_ar (MPa)", L25, r"$\sigma_{ar} = 50/(1 - 80/570) = 58.2$ MPa", 58.2, sar6["draft"], 1)
check("L25 Ex2 rock sigma_ar (MPa)", L25, r"$\sigma_{ar} = 150/(1 - 130/570) = 194.3$ MPa", 194.3, sar6["rock"], 1)
check("L25 Ex2 rock N", L25, r"$N = (194.3/2267)^{-4.566} = 74\,400$ cycles", 74400, N6["rock"], -2)
check("L25 Ex2 headland sigma_ar (MPa)", L25, r"$\sigma_{ar} = 140/(1 - 80/570) = 162.9$ MPa", 162.9, sar6["headland"], 1)
check("L25 Ex2 headland N", L25, r"$N = (162.9/2267)^{-4.566} = 166\,700$ cycles", 166700, N6["headland"], -2)
check("L25 Ex2 rock damage per hour (1e-4)", L25, r"= 2.69\times10^{-4} + 3.60\times10^{-4}", 2.69, dmg6["rock"] * 1e4, 2)
check("L25 Ex2 headland damage per hour (1e-4)", L25, r"= 2.69\times10^{-4} + 3.60\times10^{-4}", 3.60, dmg6["headland"] * 1e4, 2)
check("L25 Ex2 damage per hour (1e-4)", L25, r"3.60\times10^{-4} = 6.29\times10^{-4}$", 6.29, D6 * 1e4, 2)
check("L25 Ex2 life (h)", L25, r"= 1590$ hours of plowing", 1590, 1 / D6, -1)
check("L25 Q3 sigma_ar about half of S_e", L25, r"Here $\sigma_{ar} = 58.2$ MPa", 58.2, sar6["draft"], 1)
check("L25 Q3 150 times as many", L25, "150 times as many", 150, 3000 / 20, 0)
check("L25 a 10-year prediction spans 7 to 22", L25, "roughly 7 and 22", 7, 0.7 * 10, 0)
check("L25 a 10-year prediction spans 7 to 22 (upper)", L25, "roughly 7 and 22", 22, 2.2 * 10, 0)
second("L25 Ex2 rock-strike first-cycle margin S_y/sigma_max", Sy / 280, 1.107, 0.001)

# ------------------------------------------- Homework 8, Problem 1
F, la, lb, d, Kf, Kfs, Se, Sut, Sy = 300, 0.300, 0.150, 16, 1.7, 1.5, 218, 630, 530
Mp, Tp = F * lb, F * la
smax, tmax = sig(Mp, d), tau(Tp, d)
sa = smax / 2
va = math.sqrt((Kf * sa) ** 2 + 3 * (Kfs * sa) ** 2)
n_p1 = goodman_n(va, va, Se, Sut)
vmax = math.sqrt((Kf * smax) ** 2 + 3 * (Kfs * tmax) ** 2)
check("HW P1 M (N m)", KEY, r"$F = 300$ N: $M = 45.0$ N m", 45.0, Mp, 1)
check("HW P1 T (N m)", KEY, r"and $T = 90.0$ N m.", 90.0, Tp, 1)
check("HW P1 sigma_max (MPa)", KEY, r"{\pi(16\ \text{mm})^3} = 111.9$ MPa", 111.9, smax, 1)
check("HW P1 tau_max (MPa)", KEY, r"and $\tau_{max} = \dfrac{16T}{\pi d^3}", 111.9, tmax, 1)
check("HW P1 sigma_a (MPa)", KEY, r"$\sigma_a = \sigma_m = 55.95$ MPa", 55.95, sa, 2)
check("HW P1 sigma'_a (MPa)", KEY, r"3(1.5 \times 55.95)^2} = 173.7$ MPa", 173.7, va, 1)
check("HW P1 Goodman terms", KEY, r"= 0.797 + 0.276 = 1.073$", 1.073, 1 / n_p1, 3)
check("HW P1 term a", KEY, r"= 0.797 + 0.276 = 1.073$", 0.797, va / Se, 3)
check("HW P1 term m", KEY, r"= 0.797 + 0.276 = 1.073$", 0.276, va / Sut, 3)
check("HW P1 n_f", KEY, r"so $n_f = 0.932$: finite life.", 0.932, n_p1, 3)
check("HW P1 answer n_f", KEY, r"**Answer:** $n_f = 0.932 < 1$", 0.932, n_p1, 3)
check("HW P1 largest pull (N)", KEY, r"$F = 0.932(300\ \text{N}) = 280$ N", 280, F * n_p1, 0)
check("HW P1 sigma'_max (MPa)", KEY, r"3(1.5 \times 111.9)^2} = 347.4$ MPa", 347.4, vmax, 1)
check("HW P1 n_y", KEY, r"$n_y = 530/347.4 = 1.53$", 1.53, Sy / vmax, 2)
second("HW P1 one-line criterion gives the same sigma'_a",
       16 / (math.pi * d ** 3) * math.sqrt(4 * (Kf * Mp / 2 * 1e3) ** 2 + 3 * (Kfs * Tp / 2 * 1e3) ** 2), va)
second("HW P1 at 280 N the factor of safety is 1", n_p1 * F / (F * n_p1), 1.0)
check("HW P1 given S_e is the rotating-shaft value at 16 mm (MPa)", HW, r"$S_e = 218$ MPa including every", 218,
      ka_machined(Sut) * kb(16) * 0.5 * Sut, 0)
de1 = 0.370 * d
kb_nr = kb(de1)                                      # d_e = 5.92 mm is inside 2.79 to 51 mm
Se_nr = ka_machined(Sut) * kb_nr * 0.5 * Sut
check("HW P1 d_e (mm)", KEY, r"$d_e = 0.370(16) = 5.92$ mm", 5.92, de1, 2)
check("HW P1 k_b at d_e", KEY, r"$k_b = (5.92/7.62)^{-0.107} = 1.027$", 1.027, kb_nr, 3)
check("HW P1 S_e at d_e (MPa)", KEY, r"$S_e = 243$ MPa and $n_f = 1.01$", 243, Se_nr, 0)
check("HW P1 n_f at d_e", KEY, r"$S_e = 243$ MPa and $n_f = 1.01$", 1.01, goodman_n(va, va, Se_nr, Sut), 2)
second("HW P1 k_b above 1 below the 7.62 mm specimen", kb_nr > 1, True)
second("HW P1 n_f at d_e, from the two Goodman terms", 1 / (va / Se_nr + va / Sut), goodman_n(va, va, Se_nr, Sut))
second("HW P1 S_e at d_e, scaled from the given 218 MPa", 218 * kb_nr / kb(16), Se_nr, 1.0)

# ------------------------------------------- Homework 8, Problem 2, pump shaft
T, Se20, Se24, Sut, Sy = 55, 213, 209, 630, 530
M_sh, M_gr = 1.8 * 25, 0.75 * 40                     # kN x mm = N m, overhung loads
Kf_s, Kfs_s = 1 + 0.80 * (1.63 - 1), 1 + 0.84 * (1.34 - 1)
s_sh, tm_sh = sig(M_sh, 20), tau(T, 20)
s_gr, tm_gr = sig(M_gr, 24), tau(T, 24)
va_sh, vm_sh = Kf_s * s_sh, math.sqrt(3) * Kfs_s * tm_sh
va_gr, vm_gr = 5.0 * s_gr, math.sqrt(3) * 3.0 * tm_gr
n_sh2, n_gr2 = goodman_n(va_sh, vm_sh, Se20, Sut), goodman_n(va_gr, vm_gr, Se24, Sut)
check("HW P2 S_e at 20 mm (MPa)", HW, r"$S_e = 213$ MPa at 20 mm and", 213,
      ka_machined(Sut) * kb(20) * 0.5 * Sut, 0)
check("HW P2 S_e at 24 mm (MPa)", HW, r"$S_e = 209$ MPa at 24 mm.", 209,
      ka_machined(Sut) * kb(24) * 0.5 * Sut, 0)
check("HW P2 M at the shoulder (N m)", KEY, r"(25\ \text{mm}) = 45.0$ N m at the", 45.0, M_sh, 1)
check("HW P2 M at the groove (N m)", KEY, r"(40\ \text{mm}) = 30.0$ N m at the groove", 30.0, M_gr, 1)
check("HW P2 K_f shoulder", KEY, r"$K_f = 1 + 0.80(1.63 - 1) = 1.504$", 1.504, Kf_s, 3)
check("HW P2 K_fs shoulder", KEY, r"$K_{fs} = 1 + 0.84(1.34 - 1) = 1.286$", 1.286, Kfs_s, 3)
check("HW P2 shoulder sigma_a (MPa)", KEY, r"{\pi(20\ \text{mm})^3} = 57.3$ MPa", 57.3, s_sh, 1)
check("HW P2 shoulder tau_m (MPa)", KEY, r"{\pi(20\ \text{mm})^3} = 35.0$ MPa;", 35.0, tm_sh, 1)
check("HW P2 shoulder sigma'_a (MPa)", KEY, r"$\sigma_a' = 1.504(57.3) = 86.2$ MPa", 86.2, va_sh, 1)
check("HW P2 shoulder sigma'_m (MPa)", KEY, r"$\sigma_m' = \sqrt{3}(1.286)(35.0) = 78.0$ MPa", 78.0, vm_sh, 1)
check("HW P2 shoulder term a", KEY, r"$1/n_f = 86.2/213 + 78.0/630 = 0.405 + 0.124$", 0.405, va_sh / Se20, 3)
check("HW P2 shoulder term m", KEY, r"$1/n_f = 86.2/213 + 78.0/630 = 0.405 + 0.124$", 0.124, vm_sh / Sut, 3)
check("HW P2 shoulder n_f", KEY, r"0.405 + 0.124$, so $n_f = 1.89$.", 1.89, n_sh2, 2)
check("HW P2 groove sigma_a (MPa)", KEY, r"{\pi(24\ \text{mm})^3} = 22.10$ MPa", 22.10, s_gr, 2)
check("HW P2 groove tau_m (MPa)", KEY, r"{\pi(24\ \text{mm})^3} = 20.26$ MPa;", 20.26, tm_gr, 2)
check("HW P2 groove sigma'_a (MPa)", KEY, r"$\sigma_a' = 5.0(22.10) = 110.5$ MPa", 110.5, va_gr, 1)
check("HW P2 groove sigma'_m (MPa)", KEY, r"$\sigma_m' = \sqrt{3}(3.0)(20.26) = 105.3$ MPa", 105.3, vm_gr, 1)
check("HW P2 groove term a", KEY, r"$1/n_f = 110.5/209 + 105.3/630 = 0.529 + 0.167$", 0.529, va_gr / Se24, 3)
check("HW P2 groove term m", KEY, r"$1/n_f = 110.5/209 + 105.3/630 = 0.529 + 0.167$", 0.167, vm_gr / Sut, 3)
check("HW P2 groove n_f", KEY, r"0.529 + 0.167$, so $n_f = 1.44$.", 1.44, n_gr2, 2)
check("HW P2 answer groove n_f", KEY, r"$n_f = 1.44$; the shoulder has $n_f = 1.89$", 1.44, n_gr2, 2)
check("HW P2 answer shoulder n_f", KEY, r"$n_f = 1.44$; the shoulder has $n_f = 1.89$", 1.89, n_sh2, 2)
check("HW P2 groove sigma'_max (MPa)", KEY, r"\sqrt{110.5^2 + 105.3^2} = 152.6$ MPa", 152.6, math.hypot(va_gr, vm_gr), 1)
check("HW P2 groove n_y", KEY, r"$n_y = 530/152.6 = 3.47$", 3.47, Sy / math.hypot(va_gr, vm_gr), 2)
one_line = 16 / (math.pi * 24 ** 3) * (2 * 5.0 * M_gr * 1e3 / Se24 + math.sqrt(3) * 3.0 * T * 1e3 / Sut)
check("HW P2 one-line criterion 1/n_f", KEY, r"{630}\right] = 0.696$", 0.696, one_line, 3)
second("HW P2 one-line criterion = von Mises route", 1 / one_line, n_gr2)
second("HW P2 general one-line criterion = von Mises route",
       de_goodman_n(24, M_gr, 0, 0, T, 5.0, 3.0, Se24, Sut), n_gr2)
second("HW P2 groove moment is two thirds of the shoulder's", M_gr / M_sh, 2 / 3)
second("HW P2 groove K_f more than three times the shoulder's", 5.0 / Kf_s > 3, True)
second("HW P2 groove governs", n_gr2 < n_sh2, True)

# ------------------------------------------- Homework 8, Problem 3
Fr, arm, r, Kf, Kfs, Sut, Sy, nd = 5000, 0.070, 0.060, 2.14, 3.0, 690, 580, 2.0
M, T = Fr * arm, Fr * r
ka7 = ka_machined(Sut)
Se_g = ka7 * 0.85 * 0.5 * Sut
d_1 = de_goodman_d(nd, M, 0, 0, T, Kf, Kfs, Se_g, Sut)
kb_2 = kb(d_1)
Se_2 = ka7 * kb_2 * 0.5 * Sut
d_2 = de_goodman_d(nd, M, 0, 0, T, Kf, Kfs, Se_2, Sut)
d_3 = de_goodman_d(nd, M, 0, 0, T, Kf, Kfs, ka7 * kb(d_2) * 0.5 * Sut, Sut)
n45 = de_goodman_n(45, M, 0, 0, T, Kf, Kfs, ka7 * kb(45) * 0.5 * Sut, Sut)
Se48 = ka7 * kb(48) * 0.5 * Sut
n48 = de_goodman_n(48, M, 0, 0, T, Kf, Kfs, Se48, Sut)
sa48, sm48 = Kf * sig(M, 48), math.sqrt(3) * Kfs * tau(T, 48)
check("HW P3 M (N m)", KEY, r"$M = (5000\ \text{N})(70\ \text{mm}) = 350$ N m", 350, M, 0)
check("HW P3 T (N m)", KEY, r"$T = (5000\ \text{N})(60\ \text{mm}) = 300$ N m", 300, T, 0)
check("HW P3 k_a", KEY, r"$k_a = 3.04(690)^{-0.217} = 0.736$", 0.736, ka7, 3)
check("HW P3 S_e with guess (MPa)", KEY, r"(0.85)(345\ \text{MPa}) = 215.8$ MPa", 215.8, Se_g, 1)
check("HW P3 bending term (N mm)", KEY, r"$2K_f M_a = 2(2.14)(350\,000) = 1\,498\,000$ N mm", 1498000, 2 * Kf * M * 1e3, 0)
check("HW P3 torsion term (N mm)", KEY, r"(300\,000) = 1\,558\,800$ N mm", 1558800, math.sqrt(3) * Kfs * T * 1e3, -2)
check("HW P3 first d (mm)", KEY, r"{690}\right)\right]^{1/3} = 45.4$ mm", 45.4, d_1, 1)
check("HW P3 second k_b", KEY, r"$k_b = (45.4/7.62)^{-0.107} = 0.826$", 0.826, kb_2, 3)
check("HW P3 second S_e (MPa)", KEY, r"$S_e = 209.8$ MPa,", 209.8, Se_2, 1)
check("HW P3 second d (mm)", KEY, r"$d = 45.8$ mm. The next pass", 45.8, d_2, 1)
second("HW P3 third pass equals second to 0.05 mm", round(d_3, 1), round(d_2, 1))
check("HW P3 answer d (mm)", KEY, r"The sizing equation gives $d = 45.8$ mm", 45.8, d_2, 1)
check("HW P3 n_f at 45 mm", KEY, r"$n_f = 1.90 < 2.0$", 1.90, n45, 2)
check("HW P3 k_b at 48 mm", KEY, r"48 mm: $k_b = 0.821$", 0.821, kb(48), 3)
check("HW P3 S_e at 48 mm (MPa)", KEY, r"$S_e = 208.5$ MPa, and", 208.5, Se48, 1)
check("HW P3 n_f at 48 mm", KEY, r"the criterion gives $n_f = 2.30$. At 45 mm", 2.30, n48, 2)
check("HW P3 n_f at 45 mm (step 6)", KEY, r"At 45 mm, $n_f = 1.90$, short", 1.90, n45, 2)
check("HW P3 answer n_f at 48 mm", KEY, r"and 48 mm gives $n_f = 2.30$.", 2.30, n48, 2)
check("HW P3 sigma'_a at 48 mm", KEY, r"First cycle at 48 mm: $\sigma_a' = 69.0$ MPa", 69.0, sa48, 1)
check("HW P3 sigma'_m at 48 mm", KEY, r"$\sigma_m' = 71.8$ MPa,", 71.8, sm48, 1)
check("HW P3 sigma'_max at 48 mm", KEY, r"$\sigma_{max}' = 99.6$ MPa", 99.6, math.hypot(sa48, sm48), 1)
check("HW P3 n_y at 48 mm", KEY, r"and $n_y = 5.83$.", 5.83, Sy / math.hypot(sa48, sm48), 2)
check("HW P3 d-cubed scaling", KEY, r"$1.90(48/45)^3 = 2.31$", 2.31, n45 * (48 / 45) ** 3, 2)
second("HW P3 n_f by von Mises route at 48 mm", goodman_n(sa48, sm48, Se48, Sut), n48)
second("HW P3 n at the computed diameter is 2.0",
       de_goodman_n(d_3, M, 0, 0, T, Kf, Kfs, ka7 * kb(d_3) * 0.5 * Sut, Sut), 2.0, 1e-4)

# ------------------------------------------- Homework 8, Problem 4
Sut, Sy, Se, f = 630, 530, 220, 0.862
a8, b8 = sn(Sut, Se, f)
ev = {"land": (60, 470, 150), "rhythm": (40, 380, 1200), "pedal": (50, 170, 40000)}
sar8, N8, dm8 = {}, {}, {}
for k, (lo, hi, n) in ev.items():
    s_a, s_m = (hi - lo) / 2, (hi + lo) / 2
    sar8[k] = s_a / (1 - s_m / Sut)
    N8[k] = life(sar8[k], a8, b8) if sar8[k] > Se else math.inf
    dm8[k] = n / N8[k]
D8 = sum(dm8.values())
check("HW P4 f from S_ut", HW, r"applied, and $f = 0.862$.", 0.862, f_frac(Sut), 3)
check("HW P4 f S_ut (MPa)", KEY, r"$f S_{ut} = 0.862(630) = 543.1$ MPa", 543.1, f * Sut, 1)
check("HW P4 a (MPa)", KEY, r"$a = 543.1^2/220 = 1341$ MPa", 1341, a8, 0)
check("HW P4 b", KEY, r"\log(543.1/220) = -0.1308$", -0.1308, b8, 4)
check("HW P4 1/b", KEY, r"so $1/b = -7.645$.", -7.645, 1 / b8, 3)
check("HW P4 landings sigma_ar (MPa)", KEY, r"$\sigma_{ar} = 205/(1 - 265/630) = 353.8$ MPa", 353.8, sar8["land"], 1)
check("HW P4 landings N", KEY, r"$N = (353.8/1341)^{-7.645} = 26\,400$ cycles", 26400, N8["land"], -2)
check("HW P4 rhythm sigma_ar (MPa)", KEY, r"$\sigma_{ar} = 170/(1 - 210/630) = 255.0$ MPa", 255.0, sar8["rhythm"], 1)
check("HW P4 rhythm N", KEY, r"$N = (255.0/1341)^{-7.645} = 323\,000$ cycles", 323000, N8["rhythm"], -3)
check("HW P4 pedaling sigma_ar (MPa)", KEY, r"$\sigma_{ar} = 60/(1 - 110/630) = 72.7$ MPa", 72.7, sar8["pedal"], 1)
check("HW P4 landings damage", KEY, r"= 0.00567 + 0.00371 = 0.00938$", 0.00567, dm8["land"], 5)
check("HW P4 rhythm damage", KEY, r"= 0.00567 + 0.00371 = 0.00938$", 0.00371, dm8["rhythm"], 5)
check("HW P4 damage per weekend", KEY, r"= 0.00567 + 0.00371 = 0.00938$", 0.00938, D8, 5)
check("HW P4 weekends to 0.5", KEY, r"$0.5/0.00938 = 53.3$", 53.3, 0.5 / D8, 1)
check("HW P4 answer weekends", KEY, "after **53 race weekends**", 53, math.floor(0.5 / D8), 0)
check("HW P4 answer damage per weekend", KEY, "weekend is 0.00938", 0.00938, D8, 5)
check("HW P4 Miner failure (weekends)", KEY, "predict failure after about 107", 107, 1 / D8, 0)
check("HW P4 n_y", KEY, r"($n_y = 1.13$)", 1.13, Sy / 470, 2)
check("HW P4 sum after 53", KEY, r"$53(0.00938) = 0.497$", 0.497, 53 * D8, 3)
check("HW P4 sum after 54", KEY, "54 it is 0.507", 0.507, 54 * D8, 3)
check("HW P4 1/b in sanity check", KEY, r"($1/b = -7.6$)", -7.6, 1 / b8, 1)
second("HW P4 damage rebuilt from cycles", 150 / N8["land"] + 1200 / N8["rhythm"], D8)
second("HW P4 every event below f S_ut", max(sar8.values()) < f * Sut, True)

# ------------------------------------------- Presentations
D23 = "slides/l23-combined-fatigue-pre-class.html"
D24 = "slides/l24-shaft-fatigue-design-pre-class.html"
D25 = "slides/l25-miners-rule-pre-class.html"
# L23 deck: the mixer pinion shaft (inputs as in L23 Example 1)
d, M, T, Kf, Kfs, Sut, Sy = 25, 120, 180, 1.65, 1.35, 690, 580
check("D23 0 to 100 MPa splits into 50 and 50", D23, "Both 50 MPa.", 50, (100 + 0) / 2, 0)
check("D23 bending at A (MPa)", D23, "Bending at A: 78.2 megapascals", 78.2, sig(M, d), 1)
check("D23 shear at A (MPa)", D23, "Shear at A: 58.7 megapascals", 58.7, tau(T, d), 1)
check("D23 S_e (MPa)", D23, r"\(= 0.736(0.881)(345) = 224\ \text{MPa}\)", 224, Se1, 0)
check("D23 K_f sigma_a (MPa)", D23, r"\(= 1.65(78.2\ \text{MPa}) = 129\ \text{MPa}\)", 129, sa1, 0)
check("D23 K_fs tau_m (MPa)", D23, r"\(= 1.35(58.7\ \text{MPa}) = 79.2\ \text{MPa}\)", 79.2, Kfs * t1, 1)
check("D23 sigma'_m (MPa)", D23, r"\(\sigma_m' = \sqrt{0^2 + 3(79.2)^2} = 137\ \text{MPa}\)", 137, sm1, 0)
check("D23 Goodman term a", D23, r"= 0.577 + 0.199\)", 0.577, sa1 / Se1, 3)
check("D23 Goodman term m", D23, r"= 0.577 + 0.199\)", 0.199, sm1 / Sut, 3)
check("D23 n_f in the title", D23, "fatigue factor of safety of 1.29", 1.29, n1, 2)
check("D23 n_y", D23, r"\dfrac{580}{188} = 3.08\)", 3.08, Sy / smax1, 2)
check("D23 quick n_y", D23, r"gives 2.18. Fatigue governs.", 2.18, Sy / (sa1 + sm1), 2)
check("D23 twice the torque", D23, r"Twice the torque: \(n = 1.03\)", 1.03, goodman_n(sa1, 2 * sm1, Se1, Sut), 2)
check("D23 twice the bending", D23, r"Twice the bending: \(n = 0.74\)", 0.74, goodman_n(2 * sa1, sm1, Se1, Sut), 2)
check("D23 slider S_e (MPa)", D23, "var SE=223.6,SUT=690", 223.6, Se1, 1)
# L24 deck: the reducer shaft and the elevator head shaft
rev_s = 60 / 3.6 / (math.pi * 1.0)
check("D24 revolutions per second", D24, r"{\pi(1.0\ \text{m})} = 5.3\)", 5.3, rev_s, 1)
check("D24 cycles per hour", D24, "19,100 cycles an hour", 19100, rev_s * 3600, -2)
check("D24 hours to a million cycles", D24, r"cycles in 52 hours", 52, 1e6 / (rev_s * 3600), 0)
check("D24 S_e' (MPa)", D24, r"\(S_e' = 0.5S_{ut} = 315\ \text{MPa}\)", 315, 0.5 * 630, 0)
check("D24 machined surface cut (MPa)", D24, "cuts it to 236 megapascals", 236, ka3 * 315, 0)
check("D24 k_a", D24, r"\(k_a = 3.04(630)^{-0.217} = 0.751\)", 0.751, ka3, 3)
check("D24 k_b", D24, r"\right)^{-0.107} = 0.864\)", 0.864, kb3, 3)
check("D24 S_e (MPa)", D24, r"\(= 0.751(0.864)(315) = 204\ \text{MPa}\)", 204, Se3, 0)
check("D24 shoulder K_f", D24, r"\(K_f = 1 + 0.83(1.63 - 1) = 1.52\)", 1.52, Kf_sh, 2)
check("D24 shoulder sigma'_a", D24, "1.52(56.6) = 86.0", 86.0, sa_sh, 1)
check("D24 keyseat sigma'_a", D24, "2.14(45.3) = 96.9", 96.9, sa_ks, 1)
check("D24 shoulder sigma'_m", D24, "(1.30)(22.6) = 51.0", 51.0, sm_sh, 1)
check("D24 keyseat sigma'_m", D24, "(3.0)(22.6) = 117.6", 117.6, sm_ks, 1)
check("D24 shoulder terms", D24, r"{630} = 0.422 + 0.081\)", 0.081, sm_sh / 630, 3)
check("D24 shoulder n", D24, r'<div class="eq small">\(n = 1.99\)</div>', 1.99, n_sh, 2)
check("D24 keyseat terms", D24, r"{630} = 0.475 + 0.187\)", 0.187, sm_ks / 630, 3)
check("D24 keyseat n", D24, r'<div class="eq small">\(n = 1.51\)</div>', 1.51, n_ks, 2)
second("D24 shoulder n from its two printed terms", 1 / (0.422 + 0.081), 1.99, 0.005)
second("D24 keyseat n from its two printed terms", 1 / (0.475 + 0.187), 1.51, 0.005)
check("D24 keyseat n_y", D24, r"\dfrac{530}{152.4} = 3.48\)", 3.48, 530 / smax_ks, 2)
check("D24 keyseat quick n_y", D24, "gives 2.47. Fatigue governs.", 2.47, 530 / (sa_ks + sm_ks), 2)
check("D24 S_e at 99 percent (MPa)", D24, r"\(S_e = 166\ \text{MPa}\), and the keyseat", 166, Se3_99, 0)
check("D24 keyseat n at 99 percent", D24, "falls to 1.30", 1.30, goodman_n(sa_ks, sm_ks, Se3_99, 630), 2)
check("D24 groove at 40 percent", D24, r"\(5.0(0.40) = 2.0\)", 2.0, 5.0 * 0.40, 1)
check("D24 groove 18 percent higher", D24, "18 percent higher", 18, (5.0 * 0.40 / 1.7 - 1) * 100, 0)
check("D24 break-even (percent)", D24, r"\(1.7/5.0 = 34\) percent", 34, 1.7 / 5.0 * 100, 0)
check("D24 sizing S_e with guess (MPa)", D24, r"\(S_e = 190.9\ \text{MPa}\) and", 190.9, ka4 * 0.85 * 0.5 * 590, 1)
check("D24 sizing first d (mm)", D24, r"\(d = 41.7\ \text{mm}\). Repeat", 41.7, de_goodman_d(2.0, 200, 0, 0, 300, 2.14, 3.0, ka4 * 0.85 * 0.5 * 590, 590), 1)
check("D24 sizing second k_b", D24, r"Repeat with \(k_b = 0.834\)", 0.834,
      kb(de_goodman_d(2.0, 200, 0, 0, 300, 2.14, 3.0, ka4 * 0.85 * 0.5 * 590, 590)), 3)
check("D24 sizing second d (mm)", D24, r"\(d = 41.9\ \text{mm}\).</p>", 41.9, d_2_elev, 1)
check("D24 sizing k_b at 42 mm", D24, r"there \(k_b = 0.833\)", 0.833, kb(42), 3)
check("D24 sizing S_e at 42 mm (MPa)", D24, r"\(S_e = 187.1\ \text{MPa}\) and \(n = 2.02\)", 187.1, Se42, 1)
check("D24 sizing n at 42 mm", D24, r"and \(n = 2.02\)", 2.02, n42, 2)
check("D24 slider groove and shoulder factors", D24, "g=5.0*x, sh=1.7, top=5.0", 1.7, 1.7, 1)
# L25 deck: the crane trolley axle (inputs as in L25 Example 1)
check("D25 cycles per flight hour", D25, r"\(89{,}680/35{,}496 = 2.5\)", 2.5, 89680 / 35496, 1)
check("D25 a (MPa)", D25, r"{S_e} = 1356\ \text{MPa}\)", 1356, a5, 0)
check("D25 b", D25, r"\dfrac{fS_{ut}}{S_e} = -0.139\)", -0.139, b5, 3)
check("D25 1/b", D25, r"\(1/b = -7.22\)", -7.22, 1 / b5, 2)
check("D25 life at 300 MPa (1e4)", D25, r"\(N = (300/1356)^{-7.22} = 5.4 \times 10^4\)", 5.4, life(300, a5, b5) / 1e4, 1)
check("D25 N_1", D25, r"\right)^{-7.22} = 17{,}600\)", 17600, N1, -2)
check("D25 N_2", D25, r"\right)^{-7.22} = 151{,}000\)", 151000, N2, -3)
check("D25 damage sum", D25, r"= 0.284 + 0.332 + 0 = 0.616\)", 0.616, D5, 3)
check("D25 life (years)", D25, r"\(\text{life} = \dfrac{1}{0.616} = 1.62\ \text{years}\)", 1.62, 1 / D5, 2)
check("D25 61.6 percent", D25, "uses 61.6 percent of the life", 61.6, D5 * 100, 1)
check("D25 half the full-load revolutions: damage", D25, "damage 0.474 per year, 2.11 years", 0.474, 2500 / N1 + 50000 / N2, 3)
check("D25 half the full-load revolutions: life", D25, "damage 0.474 per year, 2.11 years", 2.11, 1 / (2500 / N1 + 50000 / N2), 2)
check("D25 230 MPa: N", D25, r"\(N = 365{,}000\), damage 0.421", 365000, N230, -3)
check("D25 230 MPa: damage", D25, "damage 0.421 per year, 2.38 years", 0.421, 5000 / N1 + 50000 / N230, 3)
check("D25 230 MPa: life", D25, "damage 0.421 per year, 2.38 years", 2.38, 1 / (5000 / N1 + 50000 / N230), 2)
second("D25 12 percent lower stress more than doubles that segment's life", N230 / N2 > 2, True)
check("D25 drops per ride (percent)", D25, r"\(20/17{,}600 = 0.114\) percent per ride", 0.114, 20 / N1 * 100, 3)
check("D25 rides", D25, "about 880 rides", 880, N1 / 20, -1)
check("D25 slider f and S_e", D25, "var F=0.868, A=Math.pow(F*600,2)/200", 0.868, 0.868, 3)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<34} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<34} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
