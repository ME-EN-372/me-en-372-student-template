"""Recompute every number stated in Week 10 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: the Lamé boundary conditions sigma_r(r_i) = -p_i and
sigma_r(r_o) = -p_o, the constant sum sigma_t + sigma_r, the thin-wall limit
of the Lamé equations, a design factor substituted back into the
interference equation, or a Goodman factor found from the load line. Exits
non-zero on any mismatch or any text not found.

Run from anywhere:  python check_week10.py
"""
import math
import sys
from pathlib import Path

from statistics import NormalDist

# The standard normal and a root finder from the standard library, so the
# checks run on the course's requirements.txt alone (no scipy).
_N = NormalDist()


class norm:
    cdf = staticmethod(_N.cdf)
    ppf = staticmethod(_N.inv_cdf)


def brentq(f, a, b, tol=1e-12, maxiter=300):
    """Bisection on [a, b], where f changes sign."""
    fa = f(a)
    assert fa * f(b) <= 0, "no sign change on the interval"
    for _ in range(maxiter):
        m = 0.5 * (a + b)
        fm = f(m)
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
        if b - a < tol:
            break
    return 0.5 * (a + b)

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
    value, expected = float(value), float(expected)
    ok = abs(value - expected) <= tol
    failures += not ok
    rows.append((label, "(second way)", round(value, 6), round(expected, 6),
                 "ok" if ok else "MISMATCH"))


def interference(mu_S, sd_S, mu_s, sd_s):
    """z and p_f for normal, independent strength and stress."""
    z = -(mu_S - mu_s) / math.hypot(sd_S, sd_s)
    return z, norm.cdf(z)


def design_factor(z, CS, Cs):
    """Mean design factor for a target z, both normal."""
    return (1 + math.sqrt(1 - (1 - z**2 * CS**2) * (1 - z**2 * Cs**2))) / (1 - z**2 * CS**2)


def lame(pi, po, ri, ro, r):
    """Lamé hoop and radial stress at radius r."""
    k = ro**2 - ri**2
    st = (pi * ri**2 - po * ro**2 - ri**2 * ro**2 * (po - pi) / r**2) / k
    sr = (pi * ri**2 - po * ro**2 + ri**2 * ro**2 * (po - pi) / r**2) / k
    return st, sr


def sigma_l(pi, po, ri, ro):
    return (pi * ri**2 - po * ro**2) / (ro**2 - ri**2)


def vm3(a, b, c):
    return math.sqrt(((a - b)**2 + (b - c)**2 + (c - a)**2) / 2)


def vm2(a, b):
    return math.sqrt(a * a - a * b + b * b)


def ke(R):
    return 1 - 0.08 * norm.ppf(R)


L26, L27, L28 = "l26-reliability.md", "l27-pressure-vessels.md", "l28-thick-walled-cylinders.md"
HW, KEY = "homework-9.md", "homework-9-key.md"

# ---------------------------------------------- book values used this week
TABLE_6_4 = {0.50: 1.000, 0.90: 0.897, 0.95: 0.868, 0.99: 0.814, 0.999: 0.753, 0.9999: 0.702}
for R, k in TABLE_6_4.items():
    second(f"Table 6-4 k_e at {R} from 1 - 0.08 z_a", ke(R), k, 0.0005)
check("L26 Table 6-4 list", L26, "0.897, 0.868, 0.814, 0.753 and 0.702", 0.702,
      TABLE_6_4[0.9999], 3)
check("L26 z_a at 99.9 percent", L26, "a positive number: 3.09 for 99.9 percent", 3.09, norm.ppf(0.999), 2)
check("L26 z at 99.9 percent", L26, "$z = -3.09$. Table 6-4 lists", -3.09, norm.ppf(1 - 0.999), 2)
second("L26 z_a = -z, both ways", -norm.ppf(1 - 0.999), norm.ppf(0.999), 1e-9)

# ---------------------------------------------- L26 Example 1, ladder rung
mS, sS, ms, ss = 200.0, 12.0, 120.0, 18.0
z1, pf1 = interference(mS, sS, ms, ss)
CS1, Cs1 = sS / mS, ss / ms
z_t = norm.ppf(1e-6)
n_t = design_factor(z_t, CS1, Cs1)
check("Ex1 mean design factor", L26, "= 200/120 = 1.67$", 1.67, mS / ms, 2)
check("Ex1 margin mean (MPa)", L26, r"\mu_m = 200 - 120 = 80", 80, mS - ms, 0)
check("Ex1 margin sd (MPa)", L26, r"\sqrt{12^2 + 18^2} = 21.6", 21.6, math.hypot(sS, ss), 1)
check("Ex1 z", L26, "= -80/21.6 = -3.70$", -3.70, z1, 2)
check("Ex1 p_f (x 1e-4)", L26, r"= 1.09 \times 10^{-4}$", 1.09, pf1 * 1e4, 2)
check("Ex1 R", L26, "so $R = 0.99989$: about one step", 0.99989, 1 - pf1, 5)
check("Ex1 one step in (hundreds)", L26, "in 9200 bends a rung", 92, 1 / pf1 / 100, 0)
check("Ex1 z for one in a million", L26, "and $z = -4.75$", -4.75, z_t, 2)
check("Ex1 C_S", L26, "$C_S = 12/200 = 0.06$", 0.06, CS1, 2)
check("Ex1 C_sigma", L26, r"$C_\sigma = 18/120 = 0.15$", 0.15, Cs1, 2)
check("Ex1 design factor for 1e-6", L26, r"gives $\bar n = 1.89$", 1.89, n_t, 2)
check("Ex1 mean strength needed (MPa)", L26, "$1.89(120) = 227$ MPa", 227, n_t * ms, 0)
check("Ex1 mean stress allowed (MPa)", L26, "$200/1.89 = 106$ MPa", 106, mS / n_t, 0)
check("Ex1 strength spread that grows with the mean (MPa)", L26, r"so $\hat\sigma_S = 13.6$ MPa", 13.6, CS1 * n_t * ms, 1)
for mu_try in (227.0, 1.89 * 120):
    pf_fixed = norm.cdf(-(mu_try - ms) / math.hypot(sS, ss))
    check(f"Ex1 at {mu_try:.1f} MPa with the spread held at 12 MPa (per 10 million)", L26,
          "227 MPa gives about 4 failures in 10 million", 4, pf_fixed * 1e7, 0)
second("Ex1 C_S fixed: the exact mean strength gives exactly one in a million",
       norm.cdf(-(n_t * ms - ms) / math.hypot(CS1 * n_t * ms, ss)), 1e-6, 1e-12)
second("Ex1 spread held at 12 MPa: better than one in a million",
       norm.cdf(-(n_t * ms - ms) / math.hypot(sS, ss)) < 1e-6, True)
second("Ex1 n-bar back in the interference equation gives z",
       -(n_t - 1) / math.sqrt(n_t**2 * CS1**2 + Cs1**2), z_t, 1e-9)
second("Ex1 mean strength 227 MPa in the interference equation gives z",
       interference(n_t * ms, CS1 * n_t * ms, ms, ss)[0], z_t, 1e-9)

# ---------------------------------------------- L26 Example 2, sign arm
Do, Di, Mmin, Mmax, Kf2 = 76.0, 68.0, 180e3, 720e3, 2.2     # mm, N mm
Sut2, Sy2, Se2 = 470.0, 390.0, 164.0
I2 = math.pi * (Do**4 - Di**4) / 64
Z2 = I2 / (Do / 2)
smin2, smax2 = Mmin / Z2, Mmax / Z2
sa2, sm2 = Kf2 * (smax2 - smin2) / 2, Kf2 * (smax2 + smin2) / 2
nf50_2 = 1 / (sa2 / Se2 + sm2 / Sut2)
ke999 = TABLE_6_4[0.999]
nf999_2 = 1 / (sa2 / (ke999 * Se2) + sm2 / Sut2)
ny2 = Sy2 / (sa2 + sm2)
check("Ex2 I (hundreds of mm^4)", L26, r"= 588\,100\ \text{mm}^4$", 5881, I2 / 100, 0)
check("Ex2 I/c (tens of mm^3)", L26, r"$I/c = 15\,480\ \text{mm}^3$", 1548, Z2 / 10, 0)
check("Ex2 sigma_min (MPa)", L26, r"180\,000/15\,480 = 11.6", 11.6, smin2, 1)
check("Ex2 sigma_max (MPa)", L26, r"720\,000/15\,480 = 46.5", 46.5, smax2, 1)
check("Ex2 sigma_a (MPa)", L26, r"\dfrac{46.5 - 11.6}{2} = 38.4", 38.4, sa2, 1)
check("Ex2 sigma_m (MPa)", L26, r"\dfrac{46.5 + 11.6}{2} = 64.0", 64.0, sm2, 1)
check("Ex2 n_f at 50 percent", L26, "so $n_f = 2.70$", 2.70, nf50_2, 2)
check("Ex2 k_e at 99.9 percent", L26, "1 - 0.08(3.09) = 0.753", 0.753, ke(0.999), 3)
check("Ex2 k_e S_e (MPa)", L26, "$k_e S_e = 0.753(164) = 123.5$", 123.5, ke999 * Se2, 1)
check("Ex2 n_f at 99.9 percent", L26, "$n_f = 2.24$.", 2.24, nf999_2, 2)
check("Ex2 n_y", L26, "390/102.4 = 3.81", 3.81, ny2, 2)
check("Ex2 S_e cut (percent)", L26, "cut $S_e$ by 25 percent but $n_f$ by", 25, (1 - ke999) * 100, 0)
check("Ex2 n_f cut (percent)", L26, "only 17 percent", 17, (1 - nf999_2 / nf50_2) * 100, 0)
# Torsion from the hinged hangers (CAD: hangers centered at x = 1015 and 1935 mm,
# the clamp's outer face at x = 175 mm; the push acts at the tube's underside).
lever2 = ((1015 + 1935) / 2 - 175) / 1000                # m
tw2 = (Do / 2 / 1000) / lever2                           # torque over bending moment
check("Ex2 hangers from the clamp (m)", L26, "on average 1.3 m out from the", 1.3, lever2, 1)
check("Ex2 push offset = tube radius (mm)", L26, "38 mm below the tube's axis", 38, Do / 2, 0)
check("Ex2 twist to bending (percent)", L26, "twists the arm with about 3 percent", 3, tw2 * 100, 0)
second("Ex2 twist raises von Mises by under 1 percent (tau/sigma = T/2M, J = 2I)",
       float(math.sqrt(1 + 3 * (tw2 / 2)**2) - 1 < 0.01), 1.0)
second("Ex2 twist, tau/sigma from the section properties",
       (tw2 * Mmax * (Do / 2) / (2 * I2)) / (Mmax * (Do / 2) / I2), tw2 / 2, 1e-12)
ka2 = 3.04 * Sut2**-0.217                    # machined or cold-drawn, Table 6-2
kb2 = (0.370 * Do / 7.62)**-0.107            # non-rotating round, d_e = 0.370 d
second("Ex2 S_e = 164 MPa from the Marin factors (within 1 MPa)",
       0.5 * Sut2 * ka2 * kb2, Se2, 1.0)
r2 = sa2 / sm2
second("Ex2 n_f at 99.9 percent from the load line",
       (1 / (r2 / (ke999 * Se2) + 1 / Sut2)) / sm2, nf999_2, 1e-9)

# ---------------------------------------------- L26 check yourself
check("Q1 each bearing needs", L26, "$R_b = 0.95^{1/40} = 0.9987$", 0.9987, 0.95**(1 / 40), 4)
check("Q1 line with 0.995 bearings", L26, "$0.995^{40} = 0.82$", 0.82, 0.995**40, 2)
second("Ex2 midrange term is more than a third of 1/n_f at 50 percent",
       float((sm2 / Sut2) / (sa2 / Se2 + sm2 / Sut2) > 1 / 3), 1.0)
zq2, pfq2 = interference(mS, sS / 2, ms, ss / 2)
check("Q2 margin sd, halved spreads (MPa)", L26, "spread halves to 10.8 MPa", 10.8,
      math.hypot(sS, ss) / 2, 1)
check("Q2 z, halved spreads", L26, "$z = -80/10.8 = -7.40$", -7.40, zq2, 2)
check("Q2 p_f (x 1e-14)", L26, r"about $7 \times 10^{-14}$", 7, pfq2 * 1e14, 0)
check("Q3 k_e ratio", L26, "$0.753/0.897 = 0.839$", 0.839, 0.753 / 0.897, 3)

# ---------------------------------------------- L27 thin-wall validity
pr = 1.0
ri_, t_ = 10.0, 1.0
exact = lame(pr, 0, ri_, ri_ + t_, ri_)[0]
check("L27 average formula error at r_i/t = 10 (percent)", L27,
      "formula is within 5 percent of the exact peak", 5, (1 - pr * ri_ / t_ / exact) * 100, 0)
err_md = (1 - pr * (2 * ri_ + t_) / (2 * t_) / exact) * 100
second("L27 mean-diameter error at r_i/t = 10 is under 0.3 percent", float(err_md < 0.3), 1.0)
st_10, sr_10 = lame(pr, 0, ri_, ri_ + t_, ri_)
vm_lame10 = vm3(st_10, sr_10, sigma_l(pr, 0, ri_, ri_ + t_))
vm_thin10 = vm2(pr * (2 * ri_ + t_) / (2 * t_), pr * 2 * ri_ / (4 * t_))   # mean-diameter hoop, sigma_l, sigma_r = 0
check("L27 thin-wall von Mises low at r_i/t = 10 (percent)", L27, "is 8.8 percent below the exact",
      8.8, (1 - vm_thin10 / vm_lame10) * 100, 1)
second("L27 Lamé von Mises at the bore, closed form sqrt(3) p r_o^2/(r_o^2 - r_i^2)",
       math.sqrt(3) * pr * (ri_ + t_)**2 / ((ri_ + t_)**2 - ri_**2), vm_lame10, 1e-9)

# ---------------------------------------------- L27 Example 1, propane cylinder
p1, di1, t1, Sy1, E1, nu1 = 1.65, 300.0, 2.5, 345.0, 207000.0, 0.29
st1 = p1 * di1 / (2 * t1)
st1x = p1 * (di1 + t1) / (2 * t1)
sl1 = p1 * di1 / (4 * t1)
vm1 = vm2(st1x, sl1)
et1 = (st1 - nu1 * sl1) / E1 * 1e6
check("P-Ex1 r_i/t", L27, "$r_i/t = 150/2.5 = 60$", 60, di1 / 2 / t1, 0)
check("P-Ex1 hoop, average (MPa)", L27, r"\dfrac{(1.65)(300)}{2(2.5)} = 99.0", 99.0, st1, 1)
check("P-Ex1 hoop, mean diameter (MPa)", L27, r"\dfrac{(1.65)(300 + 2.5)}{2(2.5)} = 99.8", 99.8, st1x, 1)
check("P-Ex1 longitudinal (MPa)", L27, r"\dfrac{(1.65)(300)}{4(2.5)} = 49.5", 49.5, sl1, 1)
second("P-Ex1 radial stress under 2 percent of hoop", float(p1 / st1 < 0.02), 1.0)
st1_out = lame(p1, 0, di1 / 2, di1 / 2 + t1, di1 / 2 + t1)[0]
check("P-Ex1 Lame hoop at the outside, where the gauge is (MPa)", L27, "equations above give 98.2 MPa there", 98.2, st1_out, 1)
second("P-Ex1 the average hoop stress is closer to the outside value than the peak is",
       abs(st1 - st1_out) < abs(st1x - st1_out), True)
second("P-Ex1 the mean-diameter value equals Lame at the bore to 0.1 MPa",
       abs(st1x - lame(p1, 0, di1 / 2, di1 / 2 + t1, di1 / 2)[0]) < 0.1, True)
check("P-Ex1 von Mises (MPa)", L27, r"(99.8)(49.5) + 49.5^2} = 86.5", 86.5, vm1, 1)
check("P-Ex1 n", L27, "$n = S_y/\\sigma' = 345/86.5 = 3.99$", 3.99, Sy1 / vm1, 2)
check("P-Ex1 hoop strain (microstrain)", L27, r"{207\,000} = 409 \times 10^{-6}", 409, et1, 0)
second("P-Ex1 von Mises for sigma_l = sigma_t/2 is (sqrt 3/2) sigma_t",
       vm2(st1, sl1), math.sqrt(3) / 2 * st1, 1e-9)

# ---------------------------------------------- L27 Example 2, bucket cylinder
ri2, ro2, p2 = 25.0, 35.0, 20.0
t2 = ro2 - ri2
thin_av = p2 * 2 * ri2 / (2 * t2)
thin_md = p2 * (2 * ri2 + t2) / (2 * t2)
st_b, sr_b = lame(p2, 0, ri2, ro2, ri2)
st_o, sr_o = lame(p2, 0, ri2, ro2, ro2)
check("B-Ex2 r_i/t", L27, "$r_i/t = 25/10 = 2.5$", 2.5, ri2 / t2, 1)
check("B-Ex2 thin average (MPa)", L27, r"\dfrac{(20)(50)}{2(10)} = 50.0", 50.0, thin_av, 1)
check("B-Ex2 thin mean diameter (MPa)", L27, r"\dfrac{(20)(50 + 10)}{2(10)} = 60.0", 60.0, thin_md, 1)
check("B-Ex2 Lamé hoop at bore (MPa)", L27, r"20\,\dfrac{35^2 + 25^2}{35^2 - 25^2} = 61.7", 61.7, st_b, 1)
check("B-Ex2 radial at bore (MPa)", L27, r"with $\sigma_r = -20.0$ MPa.", -20.0, sr_b, 1)
check("B-Ex2 hoop outside (MPa)", L27, r"\dfrac{2(20)(25^2)}{35^2 - 25^2} = 41.7", 41.7, st_o, 1)
check("B-Ex2 average formula low (percent)", L27, "formula is 18.9 percent low", 18.9,
      (1 - thin_av / st_b) * 100, 1)
check("B-Ex2 mean-diameter formula low (percent)", L27, "mean-diameter formula 2.7 percent low", 2.7,
      (1 - thin_md / st_b) * 100, 1)
second("B-Ex2 boundary condition at the bore", sr_b, -p2)
second("B-Ex2 boundary condition outside", sr_o, 0.0)
second("B-Ex2 sum sigma_t + sigma_r constant", st_b + sr_b, st_o + sr_o)

# ---------------------------------------------- L27 check yourself
check("Q1 open-ended tube n", L27, "$n = 345/99.8 = 3.46$", 3.46, Sy1 / st1x, 2)
check("Q1 open-ended tube von Mises (MPa)", L27, r"$\sigma' = \sigma_t = 99.8$ MPa", 99.8, vm2(st1x, 0.0), 1)
pq = 4 * t1 * E1 * 300e-6 / (di1 * (2 - nu1))
check("Q2 pressure from 300 microstrain (MPa)", L27, r"{300(2 - 0.29)} = 1.21", 1.21, pq, 2)
check("Q2 pressure by ratio (MPa)", L27, r"$1.65 \times 300/409 = 1.21$", 1.21, p1 * 300 / et1, 2)
st_q3 = lame(p2, 0, ri2, 45.0, ri2)[0]
check("Q3 hoop at bore, 20 mm wall (MPa)", L27, r"20\,\dfrac{45^2 + 25^2}{45^2 - 25^2} = 37.9", 37.9, st_q3, 1)
check("Q3 fraction of 61.7 (percent)", L27, "= 37.9$ MPa, 61", 61, st_q3 / st_b * 100, 0)

# ---------------------------------------------- L28 Example 1, boom cylinder
ri3, ro3, p3, Sy3 = 40.0, 60.0, 30.0, 490.0
A3 = p3 * ri3**2 / (ro3**2 - ri3**2)
B3 = A3 * ro3**2
st3, sr3 = lame(p3, 0, ri3, ro3, ri3)
st3o, sr3o = lame(p3, 0, ri3, ro3, ro3)
sl3 = sigma_l(p3, 0, ri3, ro3)
vm3_ = vm3(st3, sr3, sl3)
t3 = ro3 - ri3
st3_thin = p3 * (2 * ri3 + t3) / (2 * t3)
sl3_thin = p3 * 2 * ri3 / (4 * t3)
vm3_thin = vm2(st3_thin, sl3_thin)
check("Boom r_i/t", L28, "$r_i/t = 40/20 = 2$", 2, ri3 / t3, 0)
check("Boom A (MPa)", L28, r"\dfrac{30(40^2)}{60^2 - 40^2} = 24.0", 24.0, A3, 1)
check("Boom B (MPa mm^2)", L28, r"24.0(60^2) = 86\,400", 86400, B3, 0)
check("Boom hoop at bore (MPa)", L28, r"86\,400/40^2 = 78.0", 78.0, st3, 1)
check("Boom radial at bore (MPa)", L28, "24.0 - 54.0 = -30.0", -30.0, sr3, 1)
check("Boom hoop outside (MPa)", L28, r"86\,400/60^2 = 48.0", 48.0, st3o, 1)
check("Boom longitudinal (MPa)", L28, r"Closed ends: $\sigma_l = A = 24.0$ MPa.", 24.0, sl3, 1)
check("Boom von Mises (MPa)", L28, r"(24.0 - 78.0)^2}{2}} = 93.5", 93.5, vm3_, 1)
check("Boom n", L28, "$n = 490/93.5 = 5.24$", 5.24, Sy3 / vm3_, 2)
check("Boom thin hoop (MPa)", L28, r"\dfrac{30(80 + 20)}{2(20)} = 75.0", 75.0, st3_thin, 1)
check("Boom thin longitudinal (MPa)", L28, r"\dfrac{p\,d_i}{4t} = 30.0", 30.0, sl3_thin, 1)
check("Boom thin von Mises (MPa)", L28, r"(75.0)(30.0) + 30.0^2} = 65.4", 65.4, vm3_thin, 1)
check("Boom thin n", L28, "and $n = 7.49$", 7.49, Sy3 / vm3_thin, 2)
check("Boom thin von Mises low (percent)", L28, "30 percent low and $n$ 43 percent high", 30,
      (1 - vm3_thin / vm3_) * 100, 0)
check("Boom thin n high (percent)", L28, "30 percent low and $n$ 43 percent high", 43,
      (vm3_ / vm3_thin - 1) * 100, 0)
second("Boom thin hoop within 4 percent", float((1 - st3_thin / st3) * 100 < 4), 1.0)
second("Boom boundary condition at the bore", sr3, -p3)
second("Boom boundary condition outside", sr3o, 0.0)
second("Boom sum sigma_t + sigma_r = 2A at the bore", st3 + sr3, 2 * A3)
second("Boom sum sigma_t + sigma_r = 2A outside", st3o + sr3o, 2 * A3)

# ---------------------------------------------- L28 Example 2, housing
ri4, ro4, po4, Sy4 = 60.0, 75.0, 20.0, 276.0
A4 = -po4 * ro4**2 / (ro4**2 - ri4**2)
B4 = A4 * ri4**2
st4, sr4 = lame(0, po4, ri4, ro4, ri4)
st4o, sr4o = lame(0, po4, ri4, ro4, ro4)
sl4 = sigma_l(0, po4, ri4, ro4)
vm4 = vm3(st4, sr4, sl4)
vm4o = vm3(st4o, sr4o, sl4)
check("Housing r_i/t", L28, "$r_i/t = 60/15 = 4$", 4, ri4 / (ro4 - ri4), 0)
check("Housing A (MPa)", L28, r"\dfrac{-20(75^2)}{75^2 - 60^2} = -55.6", -55.6, A4, 1)
check("Housing B (MPa mm^2)", L28, r"-55.6(60^2) = -200\,000", -200000, B4, 0)
check("Housing hoop at bore (MPa)", L28, r"200\,000/60^2 = -111.1", -111.1, st4, 1)
check("Housing radial at bore (MPa)", L28, "-55.6 + 55.6 = 0", 0, sr4, 0)
check("Housing hoop outside (MPa)", L28, r"200\,000/75^2 = -91.1", -91.1, st4o, 1)
check("Housing radial outside (MPa)", L28, r"$\sigma_r = -20.0$ MPa, which equals $-p_o$", -20.0, sr4o, 1)
check("Housing longitudinal (MPa)", L28, r"Closed ends: $\sigma_l = A = -55.6$ MPa.", -55.6, sl4, 1)
check("Housing von Mises at bore (MPa)", L28, r"(-55.6 + 111.1)^2}{2}} = 96.2", 96.2, vm4, 1)
check("Housing von Mises outside (MPa)", L28, "formula gives 61.6 MPa", 61.6, vm4o, 1)
check("Housing n", L28, "$n = 276/96.2 = 2.87$", 2.87, Sy4 / vm4, 2)
check("Housing depth (hundreds of m)", L28, "lander at about 2000 m", 20,
      po4 * 1e6 / (1025 * 9.81) / 100, 0)
second("Housing boundary condition at the bore", sr4, 0.0)
second("Housing boundary condition outside", sr4o, -po4)
second("Housing bore hoop from the external-only formula",
       -2 * po4 * ro4**2 / (ro4**2 - ri4**2), st4)

# ---------------------------------------------- L28 check yourself
st_q1, sr_q1 = lame(p3, 0, ri3, 80.0, ri3)
sl_q1 = sigma_l(p3, 0, ri3, 80.0)
vm_q1 = vm3(st_q1, sr_q1, sl_q1)
check("Q1 hoop, doubled wall (MPa)", L28, r"30\,\dfrac{80^2 + 40^2}{80^2 - 40^2} = 50.0", 50.0, st_q1, 1)
check("Q1 longitudinal, doubled wall (MPa)", L28, r"$\sigma_l = 10.0$ MPa", 10.0, sl_q1, 1)
check("Q1 von Mises, doubled wall (MPa)", L28, r"so $\sigma' = 69.3$ MPa", 69.3, vm_q1, 1)
check("Q1 n, doubled wall", L28, "and $n = 7.07$", 7.07, Sy3 / vm_q1, 2)
check("Q1 von Mises cut (percent)", L28, "by only 26 percent", 26, (1 - vm_q1 / vm3_) * 100, 0)
check("Q1 limit sqrt(3) p (MPa)", L28, r"$\sqrt{3}(30) = 52.0$ MPa", 52.0, math.sqrt(3) * p3, 1)
st50, sr50 = lame(p3, 0, ri3, ro3, 50.0)
check("Q2 hoop at r = 50 (MPa)", L28, r"86\,400/50^2 = 58.6", 58.6, st50, 1)
check("Q2 radial at r = 50 (MPa)", L28, "24.0 - 34.6 = -10.6", -10.6, sr50, 1)
check("Q2 sum (MPa)", L28, "which add to 48.0 MPa", 48.0, st50 + sr50, 1)
st30, sr30 = lame(0, 30.0, ri4, ro4, ri4)
vm30 = vm3(st30, sr30, sigma_l(0, 30.0, ri4, ro4))
check("Q3 housing at 30 MPa, von Mises (MPa)", L28, "$\\sigma' = 96.2(30/20) = 144.3$ MPa", 144.3, vm30, 1)
check("Q3 housing at 30 MPa, n", L28, "$n = 276/144.3 = 1.91$", 1.91, Sy4 / vm30, 2)
check("Q3 depth for 30 MPa (hundreds of m)", L28, "sent to about 3000 m", 30, 30e6 / (1025 * 9.81) / 100, 0)
second("Solid bar under external pressure: sigma_t = -p_o at any radius",
       lame(0, 1.0, 1e-9, 1.0, 0.5)[0], -1.0, 1e-9)

# ---------------------------------------------- thin-wall limit of Lamé
for ratio in (10, 100, 1000):
    st_l = lame(1.0, 0, ratio, ratio + 1, ratio)[0]
    second(f"Lamé bore hoop over mean-diameter formula, r_i/t = {ratio}",
           st_l / ((2 * ratio + 1) / 2), 1.0, 0.003)
st_inf, sr_inf = lame(1.0, 0, 1.0, 1e4, 1.0)
second("Thick-wall limit: von Mises at the bore tends to sqrt(3) p",
       vm3(st_inf, sr_inf, sigma_l(1.0, 0, 1.0, 1e4)), math.sqrt(3), 1e-6)

# ---------------------------------------------- givens from Table A-20 on the lecture pages
check("L28 S_y of 1040 CD (MPa)", L28, "cold-drawn steel, $S_y = 490$ MPa", 490, 490, 0)
check("L26 S_ut of 1020 CD (MPa)", L26, "$S_{ut} = 470$ MPa and $S_y = 390$ MPa", 470, 470, 0)

# ---------------------------------------------- Homework 9, Problem 1, shear bolt
muL, sdL, muB, sdB, muG, sdG = 600.0, 120.0, 1100.0, 80.0, 1600.0, 150.0
check("HW P1 clay peak given", HW, "mean 600 N m,", 600, muL, 0)
check("HW P1 bolt given", HW, "mean 1100 N m, standard", 1100, muB, 0)
check("HW P1 gearbox given", HW, "mean 1600 N m,", 1600, muG, 0)
check("HW P1 half spread given", HW, "a standard deviation of 40 N m,", 40, sdB / 2, 0)
sdm1, sdm2 = math.hypot(sdB, sdL), math.hypot(sdG, sdB)
z1, p1 = interference(muB, sdB, muL, sdL)
z2, p2 = interference(muG, sdG, muB, sdB)
zt1, zt2 = norm.ppf(1e-4), norm.ppf(1e-3)
lo1, hi1 = muL - zt1 * sdm1, muG + zt2 * sdm2
sdm1h, sdm2h = math.hypot(sdB / 2, sdL), math.hypot(sdG, sdB / 2)
lo2, hi2 = muL - zt1 * sdm1h, muG + zt2 * sdm2h
z1h, p1h = interference(muB, sdB / 2, muL, sdL)
z2h, p2h = interference(muG, sdG, muB, sdB / 2)
check("HW P1 answer p_f clay (x1e-4)", KEY, r"($p_f = 2.63 \times 10^{-4}$), and a rock strike", 2.63, p1 / 1e-4, 2)
check("HW P1 answer 1 bite in", KEY, "breaks needlessly in about 1 bite in 3800", 3800, 1 / p1, -2)
check("HW P1 answer 1 strike in", KEY, "1 strike in 610", 610, 1 / p2, -1)
check("HW P1 answer p_f gearbox (x1e-3)", KEY, r"1 strike in 610 ($p_f = 1.63 \times 10^{-3}$)", 1.63, p2 / 1e-3, 2)
check("HW P1 answer clay bound", KEY, "breaking torque of at least 1136 N m", 1136, lo1, 0)
check("HW P1 answer gearbox bound", KEY, "1075 N m. A bolt with half the spread", 1075, hi1, 0)
check("HW P1 answer window low (lower bound rounded up)", KEY, "for any mean from **1071 to", 1071, math.ceil(lo2), 0)
check("HW P1 answer window high (upper bound rounded down)", KEY, "1120 N m**, which includes", 1120, math.floor(hi2), 0)
check("HW P1 sd margin, clay", KEY, r"$\hat\sigma_m = \sqrt{80^2 + 120^2} = 144.2$ N m", 144.2, sdm1, 1)
check("HW P1 z, clay", KEY, r"$z = -500/144.2 = -3.47$", -3.47, z1, 2)
check("HW P1 p_f, clay (x1e-4)", KEY, r"$p_f = \Phi(-3.47) = 2.63 \times 10^{-4}$", 2.63, p1 / 1e-4, 2)
check("HW P1 sd margin, strike", KEY, r"$\hat\sigma_m = \sqrt{150^2 + 80^2} = 170.0$ N m", 170.0, sdm2, 1)
check("HW P1 z, strike", KEY, r"$z = -500/170.0 = -2.94$", -2.94, z2, 2)
check("HW P1 p_f, strike (x1e-3)", KEY, r"$p_f = \Phi(-2.94) = 1.63 \times 10^{-3}$", 1.63, p2 / 1e-3, 2)
check("HW P1 target z, 1e-4", KEY, r"$\Phi(z) = 10^{-4}$ at $z = -3.72$", -3.72, zt1, 2)
check("HW P1 target z, 1e-3", KEY, r"at $z = -3.09$.", -3.09, zt2, 2)
check("HW P1 same spread, low bound", KEY, r"$\mu_B \ge 600 + 3.72(144.2) = 1136$ N m", 1136, lo1, 0)
check("HW P1 same spread, high bound", KEY, r"$\mu_B \le 1600 - 3.09(170.0) = 1075$ N m", 1075, hi1, 0)
check("HW P1 half spread sd, clay", KEY, r"$\sqrt{40^2 + 120^2} = 126.5$ N m", 126.5, sdm1h, 1)
check("HW P1 half spread sd, strike", KEY, r"$\sqrt{150^2 + 40^2} = 155.2$ N m", 155.2, sdm2h, 1)
check("HW P1 half spread, low bound as printed", KEY, r"$\mu_B \ge 600 + 3.72(126.5) = 1070.6$ N m", 1070.6, 600 + 3.72 * 126.5, 1)
check("HW P1 half spread, high bound as printed", KEY, r"$\mu_B \le 1600 - 3.09(155.2) = 1120.4$ N m", 1120.4, 1600 - 3.09 * 155.2, 1)
second("HW P1 exact low bound rounds up to the same 1071", math.ceil(lo2), 1071)
second("HW P1 exact high bound rounds down to the same 1120", math.floor(hi2), 1120)
check("HW P1 step 8 window low", KEY, "and a mean from 1071", 1071, math.ceil(lo2), 0)
check("HW P1 step 8 window high", KEY, "to 1120 N m meets both targets", 1120, math.floor(hi2), 0)
check("HW P1 checklist window", KEY, "the window 1071 to 1120 N m", 1071, math.ceil(lo2), 0)
check("HW P1 1070 N m is just outside", KEY, "at 1070 N m the clay rate is just over one in 10,000", 1070, math.floor(lo2), 0)
second("HW P1 at 1070 N m the clay rate exceeds 1e-4", interference(1070, sdB / 2, muL, sdL)[1] > 1e-4, True)
second("HW P1 at 1071 N m the clay rate is under 1e-4", interference(1071, sdB / 2, muL, sdL)[1] < 1e-4, True)
check("HW P1 sanity z clay, half spread", KEY, r"$z = -500/126.5 = -3.95$", -3.95, z1h, 2)
check("HW P1 sanity p_f clay (x1e-5)", KEY, r"$p_f = 3.9 \times 10^{-5}$", 3.9, p1h / 1e-5, 1)
check("HW P1 sanity z strike, half spread", KEY, r"$z = -500/155.2 = -3.22$", -3.22, z2h, 2)
check("HW P1 sanity p_f strike (x1e-4)", KEY, r"$p_f = 6.4 \times 10^{-4}$", 6.4, p2h / 1e-4, 1)
check("HW P1 checklist p_f clay", KEY, r"$p_f = 2.6 \times 10^{-4}$ | 5", 2.6, p1 / 1e-4, 1)
check("HW P1 checklist p_f strike", KEY, r"$p_f = 1.6 \times 10^{-3}$ | 5", 1.6, p2 / 1e-3, 1)
second("HW P1 same spread: no window (low bound above high)", lo1 > hi1, True)
second("HW P1 window edge back in: clay p_f at the low bound", interference(lo2, sdB / 2, muL, sdL)[1], 1e-4, 1e-10)
second("HW P1 window edge back in: strike p_f at the high bound", interference(muG, sdG, hi2, sdB / 2)[1], 1e-3, 1e-9)
second("HW P1 present mean inside the half-spread window", lo2 < muB < hi2, True)
second("HW P1 both targets met at 1100 with half spread", p1h < 1e-4 and p2h < 1e-3, True)
grid = [m for m in range(900, 1300) if interference(m, sdB, muL, sdL)[1] <= 1e-4
        and interference(muG, sdG, m, sdB)[1] <= 1e-3]
second("HW P1 grid search, same spread: no mean works", len(grid), 0)
grid = [m for m in range(900, 1300) if interference(m, sdB / 2, muL, sdL)[1] <= 1e-4
        and interference(muG, sdG, m, sdB / 2)[1] <= 1e-3]
second("HW P1 grid search, half spread: lowest mean", grid[0], 1071)
second("HW P1 grid search, half spread: highest mean", grid[-1], 1120)

# ---------------------------------------------- Homework 9, Problem 2, water tank
gam, Dt, Sy2, n2, H2, hr = 9.81e-3, 12000.0, 250.0, 2.5, 12.0, 2.5
stock = [5, 6, 8, 10, 12]
check("HW P2 diameter given", HW, "It is 12 m across", 12, Dt / 1000, 0)
check("HW P2 ring height given", HW, "each 2.5 m tall", 2.5, hr, 1)
check("HW P2 water weight given", HW, "Water weighs 9.81 kN per cubic meter", 9.81, gam * 1000, 2)
check("HW P2 yield given", HW, "yield strength of 250 MPa", 250, Sy2, 0)
check("HW P2 rule given", HW, "at least 2.5 against yielding", 2.5, n2, 1)
depths = [H2 - k * hr for k in range(5)]
ps = [gam * d for d in depths]
treq = [n2 * p * Dt / (2 * Sy2) for p in ps]
chosen = [min(t for t in stock if t >= tr) for tr in treq]
check("HW P2 thin check", KEY, "$r_i/t = 6000/12 = 500$", 500, Dt / 2 / 12, 0)
check("HW P2 largest water pressure (MPa)", KEY, "than the 0.12 MPa water", 0.12, ps[0], 2)
check("HW P2 allowed stress (MPa)", KEY, r"\dfrac{250}{2.5} = 100$ MPa", 100, Sy2 / n2, 0)
check("HW P2 ring 1 pressure (MPa)", KEY, "$p = 0.00981(12.0) = 0.1177$ MPa", 0.1177, ps[0], 4)
check("HW P2 ring 1 t required (mm)", KEY, r"{2(250)} = 7.06$ mm, so **8 mm**", 7.06, treq[0], 2)
check("HW P2 ring 2 pressure (MPa)", KEY, "$p = 0.0932$ MPa and $t \\ge 5.59$ mm", 0.0932, ps[1], 4)
check("HW P2 ring 2 t required (mm)", KEY, "$p = 0.0932$ MPa and $t \\ge 5.59$ mm", 5.59, treq[1], 2)
check("HW P2 ring 3 pressure (MPa)", KEY, "$p = 0.0687$ MPa and $t \\ge 4.12$ mm", 0.0687, ps[2], 4)
check("HW P2 ring 3 t required (mm)", KEY, "$p = 0.0687$ MPa and $t \\ge 4.12$ mm", 4.12, treq[2], 2)
check("HW P2 ring 4 t required (mm)", KEY, "$t \\ge 2.65$ mm and 1.18 mm", 2.65, treq[3], 2)
check("HW P2 ring 5 t required (mm)", KEY, "$t \\ge 2.65$ mm and 1.18 mm", 1.18, treq[4], 2)
check("HW P2 total ring thickness (mm)", KEY, "$8 + 6 + 5 + 5 + 5 = 29$ mm", 29, sum(chosen), 0)
check("HW P2 all at 8 mm (mm)", KEY, "$5(8) = 40$ mm", 40, 5 * chosen[0], 0)
check("HW P2 saving (percent)", KEY, "$11/40 = 27.5$ percent", 27.5, 100 * (1 - sum(chosen) / (5 * chosen[0])), 1)
check("HW P2 answer saving (percent)", KEY, "saves **27.5 percent**", 27.5, 100 * (1 - sum(chosen) / 40), 1)
st2 = [p * Dt / (2 * t) for p, t in zip(ps, chosen)]
check("HW P2 ring 1 stress (MPa)", KEY, r"(2 \times 8) = 88.3$ MPa and $n = 2.83$", 88.3, st2[0], 1)
check("HW P2 ring 1 n", KEY, r"(2 \times 8) = 88.3$ MPa and $n = 2.83$", 2.83, Sy2 / st2[0], 2)
check("HW P2 ring 2 stress (MPa)", KEY, "93.2 MPa and $n = 2.68$", 93.2, st2[1], 1)
check("HW P2 ring 2 n", KEY, "93.2 MPa and $n = 2.68$", 2.68, Sy2 / st2[1], 2)
check("HW P2 ring 3 stress (MPa)", KEY, "82.4 MPa and $n = 3.03$", 82.4, st2[2], 1)
check("HW P2 ring 3 n", KEY, "82.4 MPa and $n = 3.03$", 3.03, Sy2 / st2[2], 2)
check("HW P2 linear in depth (mm)", KEY, "$7.06(9.5/12) = 5.59$ mm", 5.59, treq[0] * 9.5 / 12, 2)
second("HW P2 plates 8, 6, 5, 5, 5", chosen == [8, 6, 5, 5, 5], True)
second("HW P2 every chosen plate meets n >= 2.5", all(Sy2 / s_ >= n2 for s_ in st2), True)
second("HW P2 next thinner stock fails in rings 1 and 2",
       all(Sy2 / (p * Dt / (2 * t)) < n2 for p, t in ((ps[0], 6), (ps[1], 5))), True)
second("HW P2 mean-diameter formula changes ring 1 by under 0.1 percent",
       (ps[0] * (Dt + 8) / 16) / st2[0] - 1 < 0.001, True)
second("HW P2 radial stress under 0.2 percent of hoop in ring 1", ps[0] / st2[0] < 0.002, True)

# ---------------------------------------------- Homework 9, Problem 3, tie-rod cylinder
h_ri, h_ro, h_Sy, h_n = 50.0, 60.0, 480.0, 3.0
check("HW P3 bore given", HW, "with a 100 mm bore and a 120 mm outside", 100, 2 * h_ri, 0)
check("HW P3 yield given", HW, "strength of 480 MPa", 480, h_Sy, 0)
check("HW P3 rule given", HW, "factor of safety of at least 3 against", 3, h_n, 0)
h_kt = (h_ro**2 + h_ri**2) / (h_ro**2 - h_ri**2)
h_vmp = vm3(h_kt, -1.0, 0.0)
h_p = h_Sy / h_n / h_vmp
h_st, h_sr = lame(h_p, 0, h_ri, h_ro, h_ri)
h_sto, h_sro = lame(h_p, 0, h_ri, h_ro, h_ro)
h_A = h_p * h_ri**2 / (h_ro**2 - h_ri**2)
h_B = h_A * h_ro**2
h_F = h_p * math.pi * h_ri**2
check("HW P3 r_i/t", KEY, "$t = 10$ mm and $r_i/t = 5$, below 10", 5, h_ri / (h_ro - h_ri), 0)
check("HW P3 sigma_t per unit p", KEY, r"{60^2 - 50^2} = 5.545$", 5.545, h_kt, 3)
check("HW P3 von Mises per unit p", KEY, r"{2}} = 6.107$.", 6.107, h_vmp, 3)
check("HW P3 allowed von Mises (MPa)", KEY, "$\\sigma' \\le S_y/n = 480/3 = 160$ MPa", 160, h_Sy / h_n, 0)
check("HW P3 rated pressure (MPa)", KEY, "$p_i \\le 160/6.107 = 26.2$ MPa", 26.2, h_p, 1)
check("HW P3 sigma_t at the bore (MPa)", KEY, "$\\sigma_t = 5.545(26.2) = 145.3$ MPa", 145.3, h_st, 1)
check("HW P3 sigma_t outside (MPa)", KEY, r"{r_o^2 - r_i^2} = 119.1$ MPa", 119.1, h_sto, 1)
check("HW P3 von Mises outside (MPa)", KEY, "so $\\sigma' = 119.1$ MPa there", 119.1, vm3(h_sto, h_sro, 0), 1)
check("HW P3 force on the caps (kN)", KEY, r"$F = p_i\pi r_i^2 = 26.2\,\pi(50^2) = 205.8$ kN", 205.8, h_F / 1000, 1)
check("HW P3 force per rod (kN)", KEY, "$F_{rod} = 205.8/4 = 51.4$ kN", 51.4, h_F / 4000, 1)
check("HW P3 answer rated pressure", KEY, "rate the cylinder at **26.2 MPa**", 26.2, h_p, 1)
check("HW P3 answer sigma_t", KEY, "$\\sigma_t = 145.3$ MPa, $\\sigma_r = -26.2$ MPa and $\\sigma_l = 0$", 145.3, h_st, 1)
check("HW P3 answer sigma_r", KEY, "$\\sigma_t = 145.3$ MPa, $\\sigma_r = -26.2$ MPa and $\\sigma_l = 0$", -26.2, h_sr, 1)
check("HW P3 answer von Mises", KEY, "$\\sigma' = 160.0$ MPa and $n = 3.00$", 160.0, vm3(h_st, h_sr, 0), 1)
check("HW P3 answer n", KEY, "$\\sigma' = 160.0$ MPa and $n = 3.00$", 3.00, h_Sy / vm3(h_st, h_sr, 0), 2)
check("HW P3 answer rod force", KEY, "each tie rod carries **51.4 kN**", 51.4, h_F / 4000, 1)
check("HW P3 sanity first Lame constant (MPa)", KEY, r"$p_i r_i^2/(r_o^2 - r_i^2) = 59.5$ MPa and the second", 59.5, h_A, 1)
check("HW P3 sanity second Lame constant (MPa mm^2)", KEY, r"$59.5\,r_o^2 = 214\,400\ \text{MPa mm}^2$", 214400, h_B, -2)
check("HW P3 sanity sigma_t from the constants", KEY, "$\\sigma_t = 59.5 + 214\\,400/r_i^2 = 145.3$ MPa", 145.3, h_A + h_B / h_ri**2, 1)
check("HW P3 sanity sigma_r from the constants", KEY, "$\\sigma_r = 59.5 - 214\\,400/r_i^2 = -26.2$ MPa", -26.2, h_A - h_B / h_ri**2, 1)
check("HW P3 closed-end sigma_l is the first constant (MPa)", KEY, "would equal the first constant, 59.5 MPa", 59.5, h_A, 1)
check("HW P3 sanity von Mises, two-stress form", KEY, r"\sigma_r + \sigma_r^2} = 160.0$ MPa", 160.0,
      vm2(h_A + h_B / h_ri**2, h_A - h_B / h_ri**2), 1)
check("HW P3 wall area (mm^2)", KEY, r"$\pi(60^2 - 50^2) = 3456$ mm²", 3456, math.pi * (h_ro**2 - h_ri**2), 0)
check("HW P3 closed-end force (kN)", KEY, "that is 205.8 kN. Had the barrel", 205.8, h_A * math.pi * (h_ro**2 - h_ri**2) / 1000, 1)
h_vmc = vm3(h_kt, -1.0, h_ri**2 / (h_ro**2 - h_ri**2))
check("HW P3 closed-end von Mises per unit p", KEY, r"(\sigma_t - \sigma_r) = 5.669\,p_i$", 5.669, h_vmc, 3)
check("HW P3 closed-end rating (MPa)", KEY, "and the rating 28.2 MPa", 28.2, h_Sy / h_n / h_vmc, 1)
check("HW P3 open ends cost (percent)", KEY, "the open ends cost about 7 percent", 7, 100 * (1 - h_vmc / h_vmp), 0)
check("HW P3 thin-wall estimate per unit p", KEY, r"(2t) = 5.5\,p_i$", 5.5, (2 * h_ri + (h_ro - h_ri)) / (2 * (h_ro - h_ri)), 1)
check("HW P3 thin-wall rating (MPa)", KEY, "rate the barrel at 29.1 MPa", 29.1, h_Sy / h_n / 5.5, 1)
check("HW P3 thin-wall error (percent)", KEY, "29.1 MPa, 11 percent too high", 11, 100 * (h_Sy / h_n / 5.5 / h_p - 1), 0)
second("HW P3 sigma_r at the bore = -p_i", h_sr, -h_p, 1e-9)
second("HW P3 sigma_r outside = 0", h_sro, 0.0, 1e-9)
second("HW P3 sigma_t + sigma_r = 2A at the bore", h_st + h_sr, 2 * h_A, 1e-9)
second("HW P3 sigma_t + sigma_r = 2A outside", h_sto + h_sro, 2 * h_A, 1e-9)
second("HW P3 closed ends: von Mises = (sqrt3/2)(sigma_t - sigma_r)", h_vmc, math.sqrt(3) / 2 * (h_kt + 1), 1e-9)
second("HW P3 n = 3 at the rated pressure", h_Sy / vm2(h_st, h_sr), 3.0, 1e-9)
second("HW P3 rated pressure by root finding",
       brentq(lambda pp: vm3(*lame(pp, 0, h_ri, h_ro, h_ri), 0.0) - h_Sy / h_n, 1, 100), h_p, 1e-6)

# ---------------------------------------------- Homework 9, Problem 4, tie bars
Fc, d4, Kf4, Sut4, Sy4, Se4, nr4 = 4000.0, 100.0, 2.2, 900.0, 750.0, 265.0, 1.25
check("HW P4 clamping force given", HW, "a clamping force of 4000 kN", 4000, Fc, 0)
check("HW P4 S_ut, S_y given", HW, "$S_{ut} = 900$ MPa and", 900, Sut4, 0)
check("HW P4 S_e given", HW, "is $S_e = 265$ MPa.", 265, Se4, 0)
check("HW P4 rule given", HW, "of at least 1.25", 1.25, nr4, 2)
A4 = math.pi * d4**2 / 4
smax4 = Fc / 4 * 1000 / A4
sa4 = Kf4 * smax4 / 2
n50 = 1 / (sa4 / Se4 + sa4 / Sut4)
ke4 = sa4 / (Se4 * (1 / nr4 - sa4 / Sut4))
za4 = (1 - ke4) / 0.08
R4 = norm.cdf(za4)
n999 = 1 / (sa4 / (TABLE_6_4[0.999] * Se4) + sa4 / Sut4)
check("HW P4 area (mm^2)", KEY, r"$A = \pi(100^2)/4 = 7854$ mm²", 7854, A4, 0)
check("HW P4 peak force per bar (kN)", KEY, "$4000/4 = 1000$ kN", 1000, Fc / 4, 0)
check("HW P4 sigma_max (MPa)", KEY, r"$\sigma_{\max} = 1\,000\,000/7854 = 127.3$ MPa", 127.3, smax4, 1)
check("HW P4 sigma_a = sigma_m (MPa)", KEY, r"$\sigma_a = \sigma_m = 2.2(127.3/2) = 140.1$ MPa", 140.1, sa4, 1)
check("HW P4 Goodman term a at 50%", KEY, r"= 0.529 + 0.156$", 0.529, sa4 / Se4, 3)
check("HW P4 Goodman term m", KEY, r"= 0.529 + 0.156$", 0.156, sa4 / Sut4, 3)
check("HW P4 n_f at 50%", KEY, "so $n_f = 1.46$.", 1.46, n50, 2)
check("HW P4 term needed", KEY, "= 0.800 - 0.156 = 0.644$ and $k_e = 0.820$", 0.644, 1 / nr4 - sa4 / Sut4, 3)
check("HW P4 k_e for n_f = 1.25", KEY, "= 0.800 - 0.156 = 0.644$ and $k_e = 0.820$", 0.820, ke4, 3)
check("HW P4 z_a", KEY, "$z_a = (1 - 0.820)/0.08 = 2.25$", 2.25, za4, 2)
check("HW P4 reliability", KEY, r"$R = \Phi(2.25) = 0.988$", 0.988, R4, 3)
check("HW P4 k_e S_e at 99.9% (MPa)", KEY, "$k_e S_e = 199.5$ MPa and", 199.5, TABLE_6_4[0.999] * Se4, 1)
check("HW P4 n_f at 99.9%", KEY, "$n_f = 1.166$, short of 1.25", 1.166, n999, 3)
check("HW P4 largest clamping force (kN)", KEY, "$4000(1.166/1.25) = 3730$ kN", 3730, Fc * n999 / nr4, -1)
check("HW P4 n_y", KEY, r"\dfrac{750}{280.1} = 2.68$", 2.68, Sy4 / (2 * sa4), 2)
check("HW P4 answer reliability (percent)", KEY, "up to a reliability of **98.8", 98.8, 100 * R4, 1)
check("HW P4 answer k_e", KEY, "($k_e = 0.820$, $z_a = 2.25$)", 0.820, ke4, 3)
check("HW P4 answer z_a", KEY, "($k_e = 0.820$, $z_a = 2.25$)", 2.25, za4, 2)
check("HW P4 answer n_f at 99.9%", KEY, "At 99.9 percent a bar has $n_f = 1.17$", 1.17, n999, 2)
check("HW P4 answer force (kN)", KEY, "clamping force of **3730 kN**", 3730, Fc * n999 / nr4, -1)
check("HW P4 answer n_y", KEY, "$n_y = 2.68$.", 2.68, Sy4 / (2 * sa4), 2)
s125 = nr4 * sa4
Sreq = s125 / (1 - s125 / Sut4)
check("HW P4 sanity stresses at n_f = 1.25 (MPa)", KEY, "$1.25(140.1) = 175.1$ MPa", 175.1, s125, 1)
check("HW P4 sanity required intercept (MPa)", KEY, "175.1/900) = 217.3$ MPa", 217.3, Sreq, 1)
check("HW P4 sanity k_e from the intercept", KEY, "$217.3/265 = 0.820$", 0.820, Sreq / Se4, 3)
s3730 = sa4 * 3730 / 4000
check("HW P4 sanity stresses at 3730 kN (MPa)", KEY, "$140.1(3730/4000) = 130.6$ MPa", 130.6, s3730, 1)
check("HW P4 sanity Goodman sum at 3730 kN", KEY, "$130.6/199.5 + 130.6/900 = 0.800$", 0.800,
      s3730 / (TABLE_6_4[0.999] * Se4) + s3730 / Sut4, 3)
check("HW P4 figure alt text 3730 kN point (MPa)", KEY, "the point at 130.6 MPa for 3730 kN", 130.6, s3730, 1)
check("HW P4 figure alt text 98.8% intercept (MPa)", KEY, "the 98.8 percent line from 217.3 MPa", 217.3, ke4 * Se4, 1)
second("HW P4 k_e from the intercept equals k_e from the rule", Sreq / Se4, ke4, 1e-9)
second("HW P4 n_f = 1.25 at the reliability found", 1 / (sa4 / (ke4 * Se4) + sa4 / Sut4), nr4, 1e-9)
second("HW P4 Table 6-4: 99 percent (0.814) is just below k_e", TABLE_6_4[0.99] < ke4 < TABLE_6_4[0.95], True)
second("HW P4 rating by root finding (kN)",
       brentq(lambda F: 1 / (Kf4 * F / 4 * 1000 / A4 / 2 * (1 / (TABLE_6_4[0.999] * Se4) + 1 / Sut4)) - nr4,
              1000, 8000), Fc * n999 / nr4, 1e-6)

# ---------------------------------------------- L26 presentation
D26 = "slides/l26-reliability-pre-class.html"
mu_clip, sd_clip = math.log10(14), 0.12
z10 = norm.ppf(0.10)
logN10 = mu_clip + z10 * sd_clip
check("D26 clips: mean of log N", D26, r"\(\mu = \log_{10} 14 = 1.146\)", 1.146, mu_clip, 3)
check("D26 z for 10 percent", D26, r"\(\Phi(z) = 0.10 \;\Rightarrow\; z = -1.282\)", -1.282, z10, 3)
check("D26 log N at 10 percent", D26, r"\(\log_{10} N = 1.146 - 1.282(0.12) = 0.992\)", 0.992, logN10, 3)
check("D26 N at 10 percent (cycles)", D26, r"\(N = 10^{0.992} = 9.8\)", 9.8, 10**logN10, 1)
check("D26 carabiner z", D26, r"\(z = \dfrac{30 - 33}{1} = -3\)", -3, (30 - 33) / 1, 0)
check("D26 sign arm n_y", D26, r"\(n_y = 390/102.4 = 3.81\)", 3.81, ny2, 2)
check("D26 sign arm S_y (MPa)", D26, r"first-cycle yield, \(S_y = 390\) MPa", 390, 390, 0)
second("D26 sign arm: n_f at 99.9 percent is below n_y, so fatigue governs", nf999_2 < ny2, True)
check("D26 carabiner p_f", D26, r"\(p_f = \Phi(-3) = 0.00135\)", 0.00135, norm.cdf(-3), 5)
check("D26 carabiner 1 in", D26, "About 1 in 741. Of the 100", 741, 1 / norm.cdf(-3), 0)
check("D26 carabiner, at least one of 100 breaks (percent)", D26, "at least one breaks is 12.6 percent", 12.6, 100 * (1 - (1 - norm.cdf(-3)) ** 100), 1)
check("D26 carabiner, at least one of 100, 1 in", D26, "12.6 percent, about 1 in 8.", 8, 1 / (1 - (1 - norm.cdf(-3)) ** 100), 0)
second("D26 carabiner, expected number of 100 under one half, so none is most likely", 100 * norm.cdf(-3) < 0.5 and (1 - norm.cdf(-3)) ** 100 > 0.5, True)
check("D26 k_e at 99 percent", D26, r"\(= 1 - 0.08(2.326) = 0.814\)", 0.814, ke(0.99), 3)
check("D26 99 percent cost (percent of S_e)", D26, "99 percent costs 18.6 percent", 18.6,
      (1 - TABLE_6_4[0.99]) * 100, 1)
check("D26 S-N limit at 99 percent (MPa)", D26, "and 166 at 99 percent", 166, TABLE_6_4[0.99] * 204, 0)
check("D26 sign arm n_f at 99.9 percent", D26, r"\(n_f = 2.24\), down from 2.70", 2.24, nf999_2, 2)
check("D26 sign arm n_f at 50 percent", D26, r"\(n_f = 2.24\), down from 2.70", 2.70, nf50_2, 2)
zD, pfD = interference(400, 40, 300, 30)
check("D26 interference margin sd (MPa)", D26, r"\sqrt{40^2 + 30^2} = 50\)", 50, math.hypot(40, 30), 0)
check("D26 interference z", D26, r"-\dfrac{100}{50} = -2.00\)", -2.00, zD, 2)
check("D26 interference R", D26, r"\(R = 1 - \Phi(z) = 1 - 0.023 = 0.977\)", 0.977, 1 - pfD, 3)
check("D26 interference failures (percent)", D26, "2.3 percent of parts fail", 2.3, pfD * 100, 1)
check("D26 slider start R", D26, r'<b id="rel-r">0.9772</b>', 0.9772, 1 - pfD, 4)
check("D26 slider start per million", D26, r'<b id="rel-ppm">22,750</b>', 22750, pfD * 1e6, 0)
zH, pfH = interference(400, 20, 300, 15)
check("D26 halved spreads z", D26, r"\(z\) goes to \(-4.00\)", -4.00, zH, 2)
check("D26 halved spreads R", D26, r"and \(R\) to 0.99997", 0.99997, 1 - pfH, 5)
check("D26 halved spreads per million", D26, "0.99997: 32 failures per million", 32, pfH * 1e6, 0)
check("D26 design factor at z = -2", D26, r"<p>1.33, the same ratio of means", 1.33,
      design_factor(-2.0, 0.10, 0.10), 2)
check("D26 design factor at R = 0.999", D26, r"\(z = -3.09\) and \(\bar n = 1.58\)", 1.58,
      design_factor(norm.ppf(0.001), 0.10, 0.10), 2)
check("D26 lug studs", D26, r"= 0.9999^{20} = 0.9980\)", 0.9980, 0.9999**20, 4)
check("D26 lug studs per million cars", D26, "About 2000 cars in a million", 2000,
      (1 - 0.9999**20) * 1e6, -1)
check("D26 each stud needs", D26, r"\(0.9999^{1/20} = 0.999995\)", 0.999995, 0.9999**(1 / 20), 6)
check("D26 Challenger answer, engineers (percent)", D26, "About 22 percent from the engineers", 22,
      (1 - 0.99**25) * 100, 0)
check("D26 Challenger answer, management (percent)", D26, "and 0.025 percent from management", 0.025,
      (1 - (1 - 1e-5)**25) * 100, 3)
check("D26 Challenger, engineers", D26, r"\(1 - (1 - 0.01)^{25} = 0.22\)", 0.22, 1 - 0.99**25, 2)
check("D26 Challenger, management", D26, r"\(1 - (1 - 10^{-5})^{25} = 0.00025\)", 0.00025,
      1 - (1 - 1e-5)**25, 5)
check("D26 Challenger, flown", D26, "about 1 in 68 per flight", 68, 135 / 2, 0)

# ---------------------------------------------- L27 presentation
D27 = "slides/l27-pressure-vessels-pre-class.html"
pc, dc, tc, Ea, nua = 0.30, 66.0, 0.10, 71700.0, 0.333
stc, slc = pc * dc / (2 * tc), pc * dc / (4 * tc)
check("D27 can hoop (MPa)", D27, r"\dfrac{0.30(66)}{2(0.10)} = 99\ \text{MPa}", 99, stc, 0)
check("D27 can longitudinal (MPa)", D27, r"\(\sigma_l = \dfrac{p\,d_i}{4t} = 49.5\ \text{MPa}\)", 49.5, slc, 1)
check("D27 can d_i/t", D27, r"because \(d_i/t = 660\)", 660, dc / tc, 0)
check("D27 can pressure (psi)", D27, "(about 44 psi)", 44, pc * 145.0377, 0)
check("D27 can hoop strain (microstrain, 3 figures)", D27, r"{71\,700} = 1150 \times 10^{-6}", 1150,
      (stc - nua * slc) / Ea * 1e6, -1)
check("D27 can axial strain (microstrain)", D27, r"{71\,700} = 231 \times 10^{-6}", 231,
      (slc - nua * stc) / Ea * 1e6, 0)
check("D27 option (c), sigma_t/E (microstrain, 3 figures)", D27, "or (c) 1380 microstrain", 1380,
      stc / Ea * 1e6, -1)
check("D27 strain ratio", D27, "The strain ratio is 5 to 1", 5, (stc - nua * slc) / (slc - nua * stc), 0)
for ratio, txt, val in ((10, r"is 5.0 percent below the exact bore stress", 5.0),
                        (20, "At 20 the average formula is 2.5 percent low", 2.5)):
    exact_r = lame(1.0, 0, ratio, ratio + 1, ratio)[0]
    check(f"D27 thin-wall error at r_i/t = {ratio} (percent)", D27, txt, val, (1 - ratio / exact_r) * 100, 1)
check("D27 mean-diameter error at r_i/t = 10 is within 0.3 percent", D27, "is within 0.3 percent. At 20", 0.3,
      0.3 if err_md < 0.3 else err_md, 1)
check("D27 can r_i/t", D27, r"The can, at \(r_i/t = 330\)", 330, dc / 2 / tc, 0)
check("D27 bucket cylinder bore (MPa)", D27, "Too low: 50 MPa against 61.7 MPa at the bore, 19 percent", 61.7, st_b, 1)
check("D27 bucket cylinder gap (percent)", D27, "Too low: 50 MPa against 61.7 MPa at the bore, 19 percent", 19,
      (1 - thin_av / st_b) * 100, 0)
check("D27 bucket cylinder, finite element value (MPa)", D27, "reports 61.7 MPa at the bore", 61.7, st_b, 1)
check("D27 bucket cylinder, mean-diameter formula (MPa)", D27, "gives 60.0 MPa, 2.7 percent low", 60.0, thin_md, 1)
check("D27 bucket cylinder, mean-diameter gap (percent)", D27, "gives 60.0 MPa, 2.7 percent low", 2.7,
      (1 - thin_md / st_b) * 100, 1)
check("D27 bucket cylinder, radial stress at the bore (MPa)", D27, r"the radial stress, \(-20\) MPa at the bore", -20,
      sr_b, 0)

# ---------------------------------------------- L28 presentation
D28 = "slides/l28-thick-walled-cylinders-pre-class.html"
check("D28 cooker r/t", D28, r"at \(r/t \approx 37\)", 37, 110 / 3, 0)
check("D28 cooker hoop (MPa)", D28, r"\(\sigma_t = pr/t \approx 3.7\) MPa", 3.7, 0.1 * 110 / 3, 1)
check("D28 boom constant (MPa)", D28, r"= \dfrac{40^2(30)}{60^2 - 40^2} = 24.0\ \text{MPa}", 24.0, A3, 1)
check("D28 boom hoop at bore (MPa)", D28, r"\(\sigma_t = 24.0(1 + 2.25) = 78.0\)", 78.0, st3, 1)
check("D28 boom hoop outside (MPa)", D28, r"At the outside, \(\sigma_t = 48.0\) MPa", 48.0, st3o, 1)
check("D28 boom longitudinal (MPa)", D28, r"{r_o^2 - r_i^2} = 24.0\ \text{MPa}\)</div>", 24.0, sl3, 1)
check("D28 boom von Mises (MPa)", D28, r"(\sigma_3 - \sigma_1)^2}{2}} = 93.5\ \text{MPa}", 93.5, vm3_, 1)
check("D28 boom n", D28, r"\dfrac{490}{93.5} = 5.2\)", 5.2, Sy3 / vm3_, 1)
check("D28 thin hoop (MPa)", D28, r"\(= \dfrac{30(80 + 20)}{2(20)} = 75.0\ \text{MPa}\)", 75.0, st3_thin, 1)
check("D28 thin longitudinal (MPa)", D28, r"\(\sigma_l = pd_i/(4t) = 30.0\) MPa", 30.0, sl3_thin, 1)
check("D28 thin von Mises (MPa)", D28, "stress is 65.4 MPa, 30 percent low", 65.4, vm3_thin, 1)
check("D28 thin n", D28, "would read 7.5 instead of 5.2", 7.5, Sy3 / vm3_thin, 1)
st10l, sr10l = lame(1.0, 0, 10, 11, 10)
vm10l = vm3(st10l, sr10l, sigma_l(1.0, 0, 10, 11))
vm10t = vm2(1.0 * 21 / 2, 1.0 * 20 / 4)
check("D28 slider r_i/t = 10, hoop (percent)", D28, "The mean-diameter hoop stress is off by only 0.2 percent", 0.2,
      (1 - 10.5 / st10l) * 100, 1)
check("D28 slider r_i/t = 10, average formula (percent)", D28, r"the average formula, \(p\,r_i/t\), is 5 percent low", 5,
      (1 - 10 / st10l) * 100, 0)
check("D28 slider r_i/t = 10, von Mises (percent)", D28, "still 9 percent low", 9, (1 - vm10t / vm10l) * 100, 0)
st_ext, _ = lame(0, 30.0, ri3, ro3, ri3)
st_exto, _ = lame(0, 30.0, ri3, ro3, ro3)
check("D28 external, bore (MPa)", D28, r"= -\dfrac{2(30)(60^2)}{60^2 - 40^2} = -108\ \text{MPa}", -108, st_ext, 0)
check("D28 external, outside (MPa)", D28, r"against \(-78\) MPa", -78, st_exto, 0)
check("D28 limit pressure for 1040 CD (MPa)", D28, "283 MPa for 1040 cold-drawn steel", 283,
      Sy3 / math.sqrt(3), 0)


def vm_bore_over_p(k):
    st, sr = lame(1.0, 0, 1.0, k, 1.0)
    return vm3(st, sr, sigma_l(1.0, 0, 1.0, k))


check("D28 von Mises at r_o/r_i = 1.5 (times p_i)", D28, r"from \(3.12\,p_i\)", 3.12, vm_bore_over_p(1.5), 2)
check("D28 von Mises at r_o/r_i = 3 (times p_i)", D28, r"to \(1.95\,p_i\)", 1.95, vm_bore_over_p(3.0), 2)
check("D28 vacuum tank hoop (MPa)", D28, r"= -\dfrac{0.101(1506)}{11} = -13.8\ \text{MPa}", -13.8,
      -0.101 * 1506 / 11, 1)
check("D28 vacuum tank r/t", D28, r"At \(r/t \approx 137\)", 137, 1506 / 11, 0)

# ---------------------------------------------- interactive pieces (checks/check_week10_pieces.py)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_week10_pieces  # noqa: E402
check_week10_pieces.run(check, second)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<38} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<38} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
