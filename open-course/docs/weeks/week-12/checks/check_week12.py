"""Recompute every number stated in Week 12's L33 and L34 pages and in
Homework 11 and its key, and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: a member stiffness by integrating the pressure cone numerically
instead of the closed form, two equal frusta against the one-material
formula, the Goodman intersection by bisection, the bolt-group forces by
vector sums and equilibrium of the whole plate, and the figure script's own
functions against the formulas here. Exits non-zero on any mismatch or any
text not found.

Run from anywhere:  python check_week12.py
"""
import importlib.util
import math
import re
import sys
sys.dont_write_bytecode = True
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
    the digits printed after the point (negative for a number rounded to
    tens or hundreds), so the tolerance is half the last digit."""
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


L33, L34 = "l33-joint-stiffness.md", "l34-bolt-fatigue-and-patterns.md"
HW, KEY = "homework-11.md", "homework-11-key.md"


# ------------------------------------------------------------ the formulas
def k_bolt(d, At, E, l, L, LT):
    """Bolt stiffness (N/mm): shank and thread in series inside the grip."""
    Ad = math.pi * d ** 2 / 4
    ld = L - LT
    lt = l - ld
    return Ad * At * E / (Ad * lt + At * ld)


def k_frustum(E, d, t, D):
    """One 30 degree frustum (N/mm), the closed form."""
    return 0.5774 * math.pi * E * d / math.log(
        (1.155 * t + D - d) * (D + d) / ((1.155 * t + D + d) * (D - d)))


def k_one_material(E, d, l):
    """Members of one material, washer faces 1.5d (N/mm)."""
    return 0.5774 * math.pi * E * d / (
        2 * math.log(5 * (0.5774 * l + 0.5 * d) / (0.5774 * l + 2.5 * d)))


def k_cone_numeric(E, d, t, D, n=20001):
    """Second way: integrate dx/(E A(x)) through the frustum, A the ring
    between the hole (diameter d) and the cone (diameter D + 2x tan 30)."""
    x = np.linspace(0.0, t, n)
    A = math.pi / 4 * ((D + 2 * x * math.tan(math.radians(30))) ** 2 - d ** 2)
    f = 1.0 / (E * A)
    return 1.0 / float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(x)))


def goodman_Sa(Se, Sut, si):
    return Se * (Sut - si) / (Sut + Se)


def goodman_bisect(Se, Sut, si):
    """Second way: walk up the 45 degree load line from si until the point
    reaches the Goodman line."""
    lo, hi = 0.0, Se
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid / Se + (si + mid) / Sut < 1:
            lo = mid
        else:
            hi = mid
    return lo


def group_forces(bolts, Vvec, M):
    """Forces of the bolts on the plate (N): bolts at (x, y) from the
    centroid (mm), the plate's load Vvec (N), the load's moment about the
    centroid M (N mm, counterclockwise positive)."""
    r2 = sum(x * x + y * y for x, y in bolts)
    prim = -np.array(Vvec, float) / len(bolts)
    return [prim + (-M) * np.array([-y, x]) / r2 for x, y in bolts]


E_ST, E_AL, E_CI = 207000.0, 71000.0, 100000.0           # MPa

# ---------------------------------------------- L33 Example 1, cylinder cap
d, At, Sp, Sut, Se = 12.0, 84.3, 830.0, 1040.0, 162.0
Ac = math.pi * 80 ** 2 / 4
P = 16.0 * Ac / 8                                       # N per bolt
Ad = math.pi * d ** 2 / 4
kb1 = k_bolt(d, At, E_ST, 40, 55, 30)
km1 = k_one_material(E_ST, d, 40)
C1 = kb1 / (kb1 + km1)
Fp = At * Sp
Fi = 0.75 * Fp
Fb1 = C1 * P + Fi
Fm1 = (1 - C1) * P - Fi
P01 = Fi / (1 - C1)
n01 = Fi / (P * (1 - C1))
nL1 = (Fp - Fi) / (C1 * P)
np1 = Fp / (C1 * P + Fi)
check("L33 Ex1 bore area (mm^2)", L33, r"$A_c = \pi(80\ \text{mm})^2/4 = 5027\ \text{mm}^2$", 5027, Ac, 0)
check("L33 Ex1 load per bolt (N)", L33, r"= 10\,053\ \text{N} = 10.05\ \text{kN}$", 10053, P, 0)
check("L33 Ex1 load per bolt (kN)", L33, r"= 10\,053\ \text{N} = 10.05\ \text{kN}$", 10.05, P / 1000, 2)
check("L33 Ex1 l_d (mm)", L33, "$l_d = L - L_T = 55 - 30 = 25$ mm", 25, 55 - 30, 0)
check("L33 Ex1 l_t (mm)", L33, "$l_t = l - l_d = 15$ mm", 15, 40 - 25, 0)
check("L33 Ex1 A_d (mm^2)", L33, r"$A_d = \pi(12\ \text{mm})^2/4 = 113.1\ \text{mm}^2$", 113.1, Ad, 1)
check("L33 Ex1 k_b (N/mm)", L33, r"= 518\,800\ \text{N/mm} = 518.8\ \text{kN/mm}$", 518800, kb1, -2)
check("L33 Ex1 k_b (kN/mm)", L33, r"= 518\,800\ \text{N/mm} = 518.8\ \text{kN/mm}$", 518.8, kb1 / 1000, 1)
check("L33 Ex1 k_m (kN/mm)", L33, r"2.5(12)}\right)} = 2235\ \text{kN/mm}$", 2235, km1 / 1000, 0)
check("L33 Ex1 C", L33, r"\dfrac{518.8}{518.8 + 2235} = 0.188$", 0.188, C1, 3)
check("L33 Ex1 F_p (kN)", L33, r"(830\ \text{MPa}) = 69.97\ \text{kN}$", 69.97, Fp / 1000, 2)
check("L33 Ex1 F_i (kN)", L33, r"$F_i = 0.75F_p = 52.48\ \text{kN}$", 52.48, Fi / 1000, 2)
check("L33 Ex1 C to four places", L33, r"$CP = 0.1884(10.05) = 1.894\ \text{kN}$", 0.1884, C1, 4)
check("L33 Ex1 CP (kN)", L33, r"$CP = 0.1884(10.05) = 1.894\ \text{kN}$", 1.894, C1 * P / 1000, 3)
check("L33 Ex1 F_b (kN)", L33, r"$F_b = 1.894 + 52.48 = 54.37\ \text{kN}$", 54.37, Fb1 / 1000, 2)
check("L33 Ex1 (1 - C)P (kN)", L33, r"$(1 - C)P = 8.16\ \text{kN}$, so", 8.16, (1 - C1) * P / 1000, 2)
check("L33 Ex1 F_m (kN)", L33, r"$F_m = 8.16 - 52.48 = -44.32\ \text{kN}$", -44.32, Fm1 / 1000, 2)
check("L33 Ex1 n_0", L33, r"\dfrac{52.48}{8.16} = 6.43$", 6.43, n01, 2)
check("L33 Ex1 n_L", L33, r"\dfrac{69.97 - 52.48}{1.894} = 9.24$", 9.24, nL1, 2)
check("L33 Ex1 n_p", L33, r"\dfrac{69.97}{54.37} = 1.29$", 1.29, np1, 2)
check("L33 Ex1 P_0 (kN)", L33, "At $P_0 = F_i/(1 - C) = 64.7$ kN per bolt", 64.7, P01 / 1000, 1)
check("L33 Ex1 proof after separation, times P", L33, "at 6.96 times", 6.96, Fp / P, 2)
check("L33 Ex1 rise in tension (kN)", L33, "only 1.89 kN, 3.6 percent of the preload", 1.89, C1 * P / 1000, 2)
check("L33 Ex1 rise in tension (percent)", L33, "only 1.89 kN, 3.6 percent of the preload", 3.6, 100 * C1 * P / Fi, 1)
check("L33 Q3 n_p", L33, "$n_p = 1.29$ while $n_L = 9.24$", 1.29, np1, 2)
check("L33 Q3 n_L", L33, "$n_p = 1.29$ while $n_L = 9.24$", 9.24, nL1, 2)
check("L33 Q3 n_p at P = 0", L33, "$n_p = F_p/F_i = 1/0.75 = 1.33$", 1.33, Fp / Fi, 2)
second("L33 Ex1 separates first: P_0 < F_p", float(P01 < Fp), 1.0)
second("L33 Ex1 members about four times the bolt", km1 / kb1, 4.0, 0.5)
second("L33 Ex1 bolt feels about a fifth", C1, 0.2, 0.025)
second("L33 Ex1 F_m = 0 at P_0 (N)", (1 - C1) * P01 - Fi, 0.0, 1e-6)
second("L33 Ex1 k_m from two steel frusta (N/mm)",
       1 / (2 / k_frustum(E_ST, d, 20, 18)), km1, 0.001 * km1)
second("L33 Ex1 k_m by integrating the cone (N/mm)",
       k_cone_numeric(E_ST, d, 20, 18) / 2, km1, 0.001 * km1)
second("L33 Ex1 k_b as two springs in series (N/mm)",
       1 / (25 / (Ad * E_ST) + 15 / (At * E_ST)), kb1, 1e-6)

# --------------------------------------------- L33 Example 2, pillow block
kb2 = k_bolt(d, At, E_ST, 35, 50, 30)
D3 = 18 + 2 * 15 * math.tan(math.radians(30))
k1 = k_frustum(E_CI, d, 17.5, 18)
k2 = k_frustum(E_AL, d, 15, 18)
k3 = k_frustum(E_CI, d, 2.5, D3)
km2 = 1 / (1 / k1 + 1 / k2 + 1 / k3)
C2 = kb2 / (kb2 + km2)
P2 = 15000 / 2
k2s = k_frustum(E_ST, d, 15, 18)                 # the plate in steel; the foot stays cast iron
km2s = 1 / (1 / k1 + 1 / k2s + 1 / k3)
C2s = kb2 / (kb2 + km2s)
check("L33 Ex2 l_d (mm)", L33, "$l_d = 50 - 30 = 20$ mm", 20, 50 - 30, 0)
check("L33 Ex2 l_t (mm)", L33, "$l_t = 35 - 20 = 15$ mm", 15, 35 - 20, 0)
check("L33 Ex2 k_b (kN/mm)", L33, r"(84.3)(20)} = 583.5\ \text{kN/mm}$", 583.5, kb2 / 1000, 1)
check("L33 Ex2 frustum 3 diameter (mm)", L33, r"$D = 18 + 2(15)\tan 30° = 35.3$ mm", 35.3, D3, 1)
check("L33 Ex2 k_1 (kN/mm)", L33, r"$k_1 = 2269\ \text{kN/mm}$", 2269, k1 / 1000, 0)
check("L33 Ex2 k_2 (kN/mm)", L33, r"$k_2 = 1714\ \text{kN/mm}$", 1714, k2 / 1000, 0)
check("L33 Ex2 k_3 (kN/mm)", L33, r"$k_3 = 37\,860\ \text{kN/mm}$", 37860, k3 / 1000, -1)
check("L33 Ex2 k_m (kN/mm)", L33, r"$k_m = 951.7\ \text{kN/mm}$", 951.7, km2 / 1000, 1)
check("L33 Ex2 C", L33, r"\dfrac{583.5}{583.5 + 951.7} = 0.380$", 0.380, C2, 3)
check("L33 Ex2 CP (kN)", L33, "$CP = 2.85$ kN, so $F_b = 55.33$ kN", 2.85, C2 * P2 / 1000, 2)
check("L33 Ex2 F_b (kN)", L33, "$CP = 2.85$ kN, so $F_b = 55.33$ kN", 55.33, (C2 * P2 + Fi) / 1000, 2)
check("L33 Ex2 F_m (kN)", L33, "(7.5) - 52.48 = -47.83$ kN", -47.83, ((1 - C2) * P2 - Fi) / 1000, 2)
check("L33 Ex2 n_0", L33, "= 11.29$ and", 11.29, Fi / (P2 * (1 - C2)), 2)
check("L33 Ex2 n_L", L33, r"\dfrac{69.97 - 52.48}{2.85} = 6.14$", 6.14, (Fp - Fi) / (C2 * P2), 2)
check("L33 Ex2 k_2, steel plate (kN/mm)", L33, "frustum 2 becomes steel, $k_2 = 4996$ kN/mm", 4996, k2s / 1000, 0)
check("L33 Ex2 k_m, steel plate (kN/mm)", L33, "so $k_m = 1498$ kN/mm and $C = 0.280$", 1498, km2s / 1000, 0)
check("L33 Ex2 C, steel plate", L33, "so $k_m = 1498$ kN/mm and $C = 0.280$", 0.280, C2s, 3)
check("L33 Ex2 C, steel plate (summary)", L33, "$C = 0.280$ to $0.380$", 0.280, C2s, 3)
check("L33 Ex2 C, aluminum (summary)", L33, "$C = 0.280$ to $0.380$", 0.380, C2, 3)
check("L33 Ex2 about a third more", L33, "share by about a third", 1 / 3, C2 / C2s - 1, 1)
second("L33 Ex2 k_2 steel by integrating the cone (N/mm)", k_cone_numeric(E_ST, d, 15, 18), k2s, 0.001 * k2s)
second("L33 Ex2 k_2 steel from aluminum by the modulus ratio", k2 * E_ST / E_AL, k2s, 1e-6 * k2s)
check("L33 Ex2 proof at 6.14P", L33, "its proof load at $6.14P$", 6.14, (Fp - Fi) / (C2 * P2), 2)
check("L33 Ex2 opens at 11.29P", L33, "opens at $11.29P$", 11.29, Fi / (P2 * (1 - C2)), 2)
second("L33 Ex2 k_1 by integrating the cone (N/mm)", k_cone_numeric(E_CI, d, 17.5, 18), k1, 0.001 * k1)
second("L33 Ex2 k_2 by integrating the cone (N/mm)", k_cone_numeric(E_AL, d, 15, 18), k2, 0.001 * k2)
second("L33 Ex2 k_3 by integrating the cone (N/mm)", k_cone_numeric(E_CI, d, 2.5, D3), k3, 0.001 * k3)
second("L33 Ex2 cone 3 continues cone 2: same diameter at the interface (mm)",
       18 + 2 * 15 * 0.5774, D3, 0.01)
second("L33 Ex2 proof before separation: n_L < n_0",
       float((Fp - Fi) / (C2 * P2) < Fi / (P2 * (1 - C2))), 1.0)

# --------------------------------------------- L33 check-yourself questions
kAl = k_frustum(E_AL, d, 20, 18)
kSt = k_frustum(E_ST, d, 20, 18)
kmq = 1 / (1 / kAl + 1 / kSt)
Cq = kb1 / (kb1 + kmq)
check("L33 Q1 k_Al (kN/mm)", L33, "$k_{Al} = 1533$ kN/mm", 1533, kAl / 1000, 0)
check("L33 Q1 k_St (kN/mm)", L33, "$k_{St} = 4470$ kN/mm", 4470, kSt / 1000, 0)
check("L33 Q1 k_m (kN/mm)", L33, "$k_m = 1/(1/1533 + 1/4470) = 1142$ kN/mm", 1142, kmq / 1000, 0)
check("L33 Q1 C", L33, "$C = 518.8/(518.8 + 1142) = 0.312$", 0.312, Cq, 3)
check("L33 Q1 CP (kN)", L33, "$CP = 3.14$ kN instead of 1.89 kN", 3.14, Cq * P / 1000, 2)
check("L33 Q1 two steel frusta (kN/mm)", L33, "$4470/2 = 2235$", 2235, kSt / 2000, 0)
check("L33 Q2 separation pressure (MPa)", L33, "$6.43(16) = 103$ MPa", 103, P01 * 8 / Ac, 0)
check("L33 Q2 P_0 (kN)", L33, "a load of $P_0 = 64.7$ kN per bolt", 64.7, P01 / 1000, 1)
second("L33 Q2 pressure two ways (MPa)", n01 * 16, P01 * 8 / Ac, 1e-9)

# ------------------------------------------ L34 Example 1, cap in fatigue
sa1 = C1 * P / (2 * At)
si1 = Fi / At
sm1 = si1 + sa1
Sa1 = goodman_Sa(Se, Sut, si1)
nf1 = Sa1 / sa1
s0 = P / (2 * At)
nf0 = 1 / (s0 / Se + s0 / Sut)
check("L34 Ex1 P (kN)", L34, "$P = 10.05$ kN. From that example, $C = 0.1884$", 10.05, P / 1000, 2)
check("L34 Ex1 C", L34, "$P = 10.05$ kN. From that example, $C = 0.1884$", 0.1884, C1, 4)
check("L34 Ex1 F_i (kN)", L34, "$C = 0.1884$ and $F_i = 52.48$ kN", 52.48, Fi / 1000, 2)
check("L34 Ex1 sigma_a (MPa)", L34, r"{2(84.3\ \text{mm}^2)} = 11.23\ \text{MPa}$", 11.23, sa1, 2)
check("L34 Ex1 sigma_i (MPa)", L34, r"{84.3\ \text{mm}^2} = 622.5\ \text{MPa}$", 622.5, si1, 1)
check("L34 Ex1 sigma_m (MPa)", L34, r"$\sigma_m = 622.5 + 11.23 = 633.7\ \text{MPa}$", 633.7, sm1, 1)
check("L34 Ex1 S_a (MPa)", L34, r"{1040 + 162} = 56.27\ \text{MPa}$", 56.27, Sa1, 2)
check("L34 Ex1 n_f", L34, r"\dfrac{56.27}{11.23} = 5.01$", 5.01, nf1, 2)
check("L34 Ex1 sigma without preload (MPa)", L34, "P/(2A_t) = 59.6$ MPa", 59.6, s0, 1)
check("L34 Ex1 n_f without preload", L34, r"\right) = 2.35$", 2.35, nf0, 2)
check("L34 Ex1 stress swing (MPa)", L34, r"$\pm 11.2$ MPa", 11.2, sa1, 1)
check("L34 Ex1 n_f, 2.35 to 5.01", L34, "from 2.35 to 5.01", 5.01, nf1, 2)
second("L34 Ex1 S_a by bisection on the load line (MPa)", goodman_bisect(Se, Sut, si1), Sa1, 1e-9)
second("L34 Ex1 sigma_i is 0.75 S_p (MPa)", si1, 0.75 * Sp, 1e-9)
second("L34 Ex1 preload more than doubles n_f", float(nf1 > 2 * nf0), 1.0)
second("L34 Ex1 strength point on the Goodman line", Sa1 / Se + (si1 + Sa1) / Sut, 1.0, 1e-12)

# --------------------------------------------- L34 Example 2, brake rotor
Ft, rw, rpad, rb, Ar, Sy = 785.0, 0.350, 70.0, 22.0, 12.7, 940.0
T = Ft * rw                                             # N m
Fpad = T * 1000 / rpad                                  # N
Mr = Fpad * rpad                                        # N mm
Fprim = Fpad / 6
r2r = 6 * rb ** 2
Fsec = Mr * rb / r2r
Fw = Fprim + Fsec
Fo = Fsec - Fprim
tau_r = Fw / Ar
Ssy = 0.577 * Sy
check("L34 Ex2 tire force from mass and 0.8 g (N)", L34, "pushes back on the road with 785 N", 785, 100 * 9.81 * 0.8, 0)
check("L34 Ex2 torque (N m)", L34, r"= 274.75\ \text{N m}$", 274.75, T, 2)
check("L34 Ex2 pad force (N)", L34, r"= 274.75/0.070 = 3925\ \text{N}$", 3925, Fpad, 0)
check("L34 Ex2 couple (N mm)", L34, r"(70\ \text{mm}) = 274\,750\ \text{N mm}$", 274750, Mr, 0)
check("L34 Ex2 primary (N)", L34, r"$F' = 3925/6 = 654.2\ \text{N}$", 654.2, Fprim, 1)
check("L34 Ex2 sum r^2 (mm^2)", L34, r"\sum r^2 = 6(22)^2 = 2904\ \text{mm}^2$", 2904, r2r, 0)
check("L34 Ex2 secondary (N)", L34, r"{2904} = 2081.4\ \text{N}$", 2081.4, Fsec, 1)
check("L34 Ex2 worst bolt (N)", L34, r"$F = 654.2 + 2081.4 = 2735.6\ \text{N}$", 2735.6, Fw, 1)
check("L34 Ex2 opposite bolt (N)", L34, r"$2081.4 - 654.2 = 1427\ \text{N}$", 1427, Fo, 0)
check("L34 Ex2 shear stress (MPa)", L34, r"{12.7\ \text{mm}^2} = 215.4\ \text{MPa}$", 215.4, tau_r, 1)
check("L34 Ex2 S_sy (MPa)", L34, r"$S_{sy} = 0.577(940) = 542.4\ \text{MPa}$", 542.4, Ssy, 1)
check("L34 Ex2 n", L34, "$n = 542.4/215.4 = 2.52$", 2.52, Ssy / tau_r, 2)
check("L34 Ex2 worst bolt (kN)", L34, "carries the most, 2.74 kN, with", 2.74, Fw / 1000, 2)
check("L34 Ex2 n (summary)", L34, "$n = 2.52$** against yielding", 2.52, Ssy / tau_r, 2)
rotor = [(rb * math.cos(math.radians(60 * k)), rb * math.sin(math.radians(60 * k)))
         for k in range(6)]
# pad force on the rotor at (70, 0) pointing -y: moment about the hub -Fpad*70
fr = group_forces(rotor, (0.0, -Fpad), -Fpad * rpad)
mags = [float(np.linalg.norm(f)) for f in fr]
second("L34 Ex2 worst bolt by vector sum (N)", max(mags), Fw, 1e-6)
second("L34 Ex2 worst bolt is the one at the caliper, +x", float(np.argmax(mags) == 0), 1.0)
second("L34 Ex2 opposite bolt by vector sum (N)", min(mags), Fo, 1e-6)
second("L34 Ex2 bolts balance the pad force (N)", float(sum(f[1] for f in fr)), Fpad, 1e-6)
second("L34 Ex2 bolts balance the couple (N mm)",
       float(sum(x * f[1] - y * f[0] for (x, y), f in zip(rotor, fr))), Fpad * rpad, 1e-6)
second("L34 Ex2 minor-diameter area of M5 x 0.8 (mm^2)",
       math.pi / 4 * (5 - 1.226869 * 0.8) ** 2, Ar, 0.05)

# --------------------------------------------- L34 check-yourself questions
sag = 0.50 * P / (2 * At)
check("L34 Q1 sigma_a (MPa)", L34, r"(2 \times 84.3) = 29.8$ MPa", 29.8, sag, 1)
check("L34 Q1 S_a (MPa)", L34, "so $S_a = 56.27$ MPa still", 56.27, Sa1, 2)
check("L34 Q1 n_f", L34, "$n_f = 56.27/29.8 = 1.89$", 1.89, Sa1 / sag, 2)
check("L34 Q1 P_0 (kN)", L34, "$P_0 = 52.48/0.50 = 105$ kN per", 105, Fi / 0.5 / 1000, 0)
si9 = 0.90 * Sp
Sa9 = goodman_Sa(Se, Sut, si9)
check("L34 Q3 sigma_a unchanged (MPa)", L34, "$\\sigma_a$ stays 11.23 MPa", 11.23, sa1, 2)
check("L34 Q3 sigma_i at 0.90 F_p (MPa)", L34, "$\\sigma_i = 0.90(830) = 747.0$ MPa", 747.0, si9, 1)
check("L34 Q3 S_ut + S_e (MPa)", L34, "(1040 - 747.0)/1202 = 39.49$ MPa", 1202, Sut + Se, 0)
check("L34 Q3 S_a (MPa)", L34, "(1040 - 747.0)/1202 = 39.49$ MPa", 39.49, Sa9, 2)
check("L34 Q3 n_f", L34, "$n_f = 39.49/11.23 = 3.52$, down from 5.01", 3.52, Sa9 / sa1, 2)
check("L34 Q3 P_0 (kN)", L34, "to $P_0 = 77.6$ kN per bolt", 77.6, 0.90 * Fp / (1 - C1) / 1000, 1)
second("L34 Q3 S_a by bisection (MPa)", goodman_bisect(Se, Sut, si9), Sa9, 1e-9)
F60 = Mr * 30 / (6 * 30 ** 2)
check("L34 Q2 secondary (N)", L34, r"(6 \times 30) = 1526.4$ N", 1526.4, F60, 1)
check("L34 Q2 worst bolt (N)", L34, "$654.2 + 1526.4 = 2180.6$ N", 2180.6, Fprim + F60, 1)
check("L34 Q2 percent less", L34, "2180.6$ N, 20 percent less", 20, 100 * (1 - (Fprim + F60) / Fw), 0)

# ---------------------------------------------- Homework 11 points and time
hw = (WEEK / HW).read_text()
heads = re.findall(r"^## Problem \d+:.*\((\d+) points, about (\d+) minutes\)", hw, re.M)
second("HW points add to 100", sum(int(p) for p, _ in heads), 100)
second("HW minutes add to about 70", sum(int(m) for _, m in heads), 70)
check("HW header minutes", HW, "Three problems, 100 points, about 70 minutes.", 70,
      sum(int(m) for _, m in heads), 0)
key = (WEEK / KEY).read_text()
for k, block in enumerate(re.split(r"^## Problem \d+ ", key, flags=re.M)[1:], 1):
    pts = int(re.match(r"\((\d+) points\)", block).group(1))
    rows_pts = sum(int(x) for x in re.findall(r"^\|[^|\n]*\| (\d+) \|$", block, re.M))
    second(f"Key P{k} checklist adds to its points", rows_pts, pts)

# -------------------------------------------------- Key Problem 1, hanger
d10, At10, Sp98 = 10.0, 58.0, 650.0
Ph = 20000 / 2
Ad10 = math.pi * d10 ** 2 / 4
kbh = k_bolt(d10, At10, E_ST, 28, 40, 26)
kmh = k_one_material(E_ST, d10, 28)
Ch = kbh / (kbh + kmh)
Fph = At10 * Sp98
Fih = 0.75 * Fph
n0h = Fih / (Ph * (1 - Ch))
P0h = Fih / (1 - Ch)
nLh = (Fph - Fih) / (Ch * Ph)
check("HW P1 L_T = 2d + 6 (mm)", HW, "for 26 mm. An M10", 26, 2 * d10 + 6, 0)
check("Key P1 n_0 (answer)", KEY, "the hanger meets the rule: $n_0 = 3.53 \\ge 3$", 3.53, n0h, 2)
check("Key P1 P_0 (answer, kN)", KEY, "would open at $P_0 = 35.3$ kN per bolt", 35.3, P0h / 1000, 1)
check("Key P1 hoist load at opening (kN)", KEY, "a hoist load of 70.6 kN", 70.6, 2 * P0h / 1000, 1)
check("Key P1 CP (answer, kN)", KEY, "rises by $CP = 1.99$ kN, from 28.3 kN to 30.3 kN", 1.99, Ch * Ph / 1000, 2)
check("Key P1 F_i (answer, kN)", KEY, "rises by $CP = 1.99$ kN, from 28.3 kN to 30.3 kN", 28.3, Fih / 1000, 1)
check("Key P1 F_b (answer, kN)", KEY, "rises by $CP = 1.99$ kN, from 28.3 kN to 30.3 kN", 30.3, (Fih + Ch * Ph) / 1000, 1)
check("Key P1 rise (percent)", KEY, "or 7.0 percent.", 7.0, 100 * Ch * Ph / Fih, 1)
check("Key P1 l_d (mm)", KEY, "$l_d = L - L_T = 40 - 26 = 14$ mm", 14, 40 - 26, 0)
check("Key P1 l_t (mm)", KEY, "$l_t = l - l_d = 28 - 14 = 14$ mm", 14, 28 - 14, 0)
check("Key P1 A_d (mm^2)", KEY, r"$A_d = \pi(10\ \text{mm})^2/4 = 78.54\ \text{mm}^2$", 78.54, Ad10, 2)
check("Key P1 k_b (kN/mm)", KEY, r"(58.0)(14)} = 493.3\ \text{kN/mm}$", 493.3, kbh / 1000, 1)
check("Key P1 k_m (kN/mm)", KEY, r"2.5(10)}\right)} = 1988\ \text{kN/mm}$", 1988, kmh / 1000, 0)
check("Key P1 C", KEY, r"\dfrac{493.3}{493.3 + 1988} = 0.199$", 0.199, Ch, 3)
check("Key P1 F_p (N)", KEY, r"(650\ \text{MPa}) = 37\,700\ \text{N}$", 37700, Fph, 0)
check("Key P1 F_i (N)", KEY, r"$F_i = 0.75F_p = 28\,275\ \text{N}$", 28275, Fih, 0)
check("Key P1 C to four places", KEY, r"$CP = 0.1988(10\,000\ \text{N}) = 1988\ \text{N}$", 0.1988, Ch, 4)
check("Key P1 CP (N)", KEY, r"$CP = 0.1988(10\,000\ \text{N}) = 1988\ \text{N}$", 1988, Ch * Ph, 0)
check("Key P1 F_b (N)", KEY, r"$F_b = 28\,275 + 1988 = 30\,263\ \text{N}$", 30263, Fih + Ch * Ph, 0)
check("Key P1 (1 - C)P (N)", KEY, r"$(1 - C)P = 8012\ \text{N}$", 8012, (1 - Ch) * Ph, 0)
check("Key P1 F_m (N)", KEY, r"$F_m = 8012 - 28\,275 = -20\,263\ \text{N}$", -20263, (1 - Ch) * Ph - Fih, 0)
check("Key P1 n_0", KEY, r"\dfrac{28\,275}{8012} = 3.53 \ge 3$", 3.53, n0h, 2)
check("Key P1 P_0 (kN)", KEY, "$P_0 = F_i/(1 - C) = 35.29$ kN per bolt", 35.29, P0h / 1000, 2)
check("Key P1 sanity: CP + (1 - C)P (kN)", KEY, "$1.99 + 8.01 = 10.00$ kN", 10.00, Ph / 1000, 2)
check("Key P1 sanity: (1 - C)P (kN)", KEY, "$1.99 + 8.01 = 10.00$ kN", 8.01, (1 - Ch) * Ph / 1000, 2)
check("Key P1 sanity: one frustum (kN/mm)", KEY, "give $3976$ kN/mm each", 3976, k_frustum(E_ST, d10, 14, 15) / 1000, 0)
check("Key P1 sanity: two in series (kN/mm)", KEY, "$1988$ kN/mm in", 1988, k_frustum(E_ST, d10, 14, 15) / 2000, 0)
check("Key P1 sanity: n_L", KEY, "$n_L = 4.74$, above $n_0$", 4.74, nLh, 2)
check("Key P1 checklist k_b", KEY, "and $k_b = 493$ kN/mm", 493, kbh / 1000, 0)
check("Key P1 checklist k_m", KEY, "| $k_m = 1988$ kN/mm |", 1988, kmh / 1000, 0)
check("Key P1 checklist C", KEY, "| $C = 0.199$ and $F_i = 28.3$ kN |", 0.199, Ch, 3)
check("Key P1 checklist F_i", KEY, "| $C = 0.199$ and $F_i = 28.3$ kN |", 28.3, Fih / 1000, 1)
check("Key P1 checklist n_0", KEY, "| $n_0 = 3.53 \\ge 3$, so the rule is met |", 3.53, n0h, 2)
check("Key P1 checklist CP", KEY, "tension, $CP = 1.99$ kN |", 1.99, Ch * Ph / 1000, 2)
second("Key P1 k_m by integrating the cone (N/mm)", k_cone_numeric(E_ST, d10, 14, 15) / 2, kmh, 0.001 * kmh)
second("Key P1 opens before proof: n_0 < n_L", float(n0h < nLh), 1.0)

# -------------------------------------------- Key Problem 2, connecting rod
kbc, kmc, At8 = 280.0, 1100.0, 36.6
Pc = 16000 / 2
Cc = kbc / (kbc + kmc)
Fpc = At8 * Sp
Fic = 0.75 * Fpc
sac = Cc * Pc / (2 * At8)
sic = Fic / At8
smc = sic + sac
Sac = goodman_Sa(Se, Sut, sic)
nfc = Sac / sac
P0c = Fic / (1 - Cc)
check("Key P2 n_f (answer)", KEY, "yes to both. $n_f = 2.54 \\ge 1.5$", 2.54, nfc, 2)
check("Key P2 P_0 (answer, kN)", KEY, "would separate only at $P_0 = 28.6$ kN per bolt", 28.6, P0c / 1000, 1)
check("Key P2 n_0 (answer)", KEY, "3.57 times the peak of 8.0", 3.57, P0c / Pc, 2)
check("Key P2 C", KEY, r"\dfrac{280}{280 + 1100} = 0.2029$", 0.2029, Cc, 4)
check("Key P2 F_p (N)", KEY, r"(830\ \text{MPa}) = 30\,378\ \text{N}$", 30378, Fpc, 0)
check("Key P2 F_i (N)", KEY, r"$F_i = 0.75F_p = 22\,784\ \text{N} = 22.78\ \text{kN}$", 22784, Fic, 0)
check("Key P2 F_i (kN)", KEY, r"$F_i = 0.75F_p = 22\,784\ \text{N} = 22.78\ \text{kN}$", 22.78, Fic / 1000, 2)
check("Key P2 sigma_a (MPa)", KEY, r"{2(36.6\ \text{mm}^2)} = 22.17\ \text{MPa}$", 22.17, sac, 2)
check("Key P2 sigma_i (MPa)", KEY, r"\dfrac{22\,784}{36.6} = 622.5\ \text{MPa}$", 622.5, sic, 1)
check("Key P2 sigma_m (MPa)", KEY, r"$\sigma_m = 622.5 + 22.17 = 644.7\ \text{MPa}$", 644.7, smc, 1)
check("Key P2 S_a (MPa)", KEY, r"{1040 + 162} = 56.27\ \text{MPa}$", 56.27, Sac, 2)
check("Key P2 n_f", KEY, r"\dfrac{56.27}{22.17} = 2.54 \ge 1.5$", 2.54, nfc, 2)
check("Key P2 P_0 (kN)", KEY, r"\dfrac{22.78}{1 - 0.2029} = 28.58\ \text{kN}$", 28.58, P0c / 1000, 2)
check("Key P2 n_0", KEY, "$n_0 = 28.58/8.0 = 3.57$", 3.57, P0c / Pc, 2)
check("Key P2 sanity: S_a / S_e", KEY, "= 0.347 + 0.653 = 1.000$", 0.347, Sac / Se, 3)
check("Key P2 sanity: sigma_m at failure / S_ut", KEY, "= 0.347 + 0.653 = 1.000$", 0.653, (sic + Sac) / Sut, 3)
check("Key P2 sanity: sum", KEY, "= 0.347 + 0.653 = 1.000$", 1.000, Sac / Se + (sic + Sac) / Sut, 3)
check("Key P2 sanity: peak tension (kN)", KEY, "$22.78 + 1.62 = 24.4$ kN", 24.4, (Fic + Cc * Pc) / 1000, 1)
check("Key P2 sanity: CP (kN)", KEY, "$22.78 + 1.62 = 24.4$ kN", 1.62, Cc * Pc / 1000, 2)
check("Key P2 sanity: proof load (kN)", KEY, "proof load of 30.38 kN", 30.38, Fpc / 1000, 2)
check("Key P2 checklist C", KEY, "per bolt and $C = 0.203$", 0.203, Cc, 3)
check("Key P2 checklist F_i", KEY, "| $F_i = 22.8$ kN and", 22.8, Fic / 1000, 1)
check("Key P2 checklist sigma_a", KEY, r"| $\sigma_a = 22.2$ MPa", 22.2, sac, 1)
check("Key P2 checklist S_a", KEY, "| $S_a = 56.3$ MPa on the load line", 56.3, Sac, 1)
check("Key P2 checklist P_0", KEY, "| $P_0 = 28.6$ kN above the 8.0 kN peak ($n_0 = 3.57$)", 28.6, P0c / 1000, 1)
second("Key P2 S_a by bisection (MPa)", goodman_bisect(Se, Sut, sic), Sac, 1e-9)
second("Key P2 peak below proof", float(Fic + Cc * Pc < Fpc), 1.0)

# ------------------------------------------------ Key Problem 3, bracket
bolts3 = [(x, y) for x in (-50, 50) for y in (-75, 75)]
V3, e3 = 15000.0, 400.0
M3 = V3 * e3
r3 = math.hypot(50, 75)
r2s = sum(x * x + y * y for x, y in bolts3)
Fp3 = V3 / 4
Fs3 = M3 * r3 / r2s
f3 = group_forces(bolts3, (0.0, -V3), -M3)          # load at (400, 0) pointing down
m3 = [float(np.linalg.norm(f)) for f in f3]
Fmax3 = max(m3)
Ad12 = math.pi * 12 ** 2 / 4
tau3 = Fmax3 / Ad12
check("Key P3 worst force (answer, kN)", KEY, "carry the most, 19.0 kN each", 19.0, Fmax3 / 1000, 1)
check("Key P3 tau (answer, MPa)", KEY, "shear stress is 167.8 MPa", 167.8, tau3, 1)
check("Key P3 n (answer)", KEY, "and $n = 3.23 \\ge 2.5$, so the bolts are", 3.23, Ssy / tau3, 2)
check("Key P3 M (N mm)", KEY, r"(400\ \text{mm}) = 6.0 \times 10^6\ \text{N mm}$", 6.0e6, M3, -5)
check("Key P3 F' (N)", KEY, r"$F' = V/N = 15\,000/4 = 3750\ \text{N}$", 3750, Fp3, 0)
check("Key P3 r (mm)", KEY, r"$r = \sqrt{50^2 + 75^2} = 90.14\ \text{mm}$", 90.14, r3, 2)
check("Key P3 sum r^2 (mm^2)", KEY, r"= 32\,500\ \text{mm}^2$.", 32500, r2s, 0)
check("Key P3 F'' (N)", KEY, r"{32\,500} = 16\,641\ \text{N}$", 16641, Fs3, 0)
check("Key P3 F'' horizontal (N)", KEY, "$16\\,641(75/90.14) = 13\\,846$ N", 13846, Fs3 * 75 / r3, 0)
check("Key P3 F'' vertical (N)", KEY, "$16\\,641(50/90.14) = 9231$ N", 9231, Fs3 * 50 / r3, 0)
check("Key P3 nearer bolts (N)", KEY, r"(9231 + 3750)^2} = 18\,979\ \text{N}$", 18979, Fmax3, 0)
check("Key P3 farther bolts (N)", KEY, r"(9231 - 3750)^2} = 14\,891\ \text{N}$", 14891, min(m3), 0)
check("Key P3 A_d (mm^2)", KEY, r"$A_d = \pi(12\ \text{mm})^2/4 = 113.1\ \text{mm}^2$", 113.1, Ad12, 1)
check("Key P3 tau (MPa)", KEY, r"$\tau = 18\,979/113.1 = 167.8\ \text{MPa}$", 167.8, tau3, 1)
check("Key P3 S_sy (MPa)", KEY, r"$S_{sy} = 0.577(940) = 542.4\ \text{MPa}$", 542.4, Ssy, 1)
check("Key P3 n", KEY, "$n = 542.4/167.8 = 3.23 \\ge 2.5$", 3.23, Ssy / tau3, 2)
check("Key P3 sanity: vertical (N)", KEY, "$4(3750) = 15\\,000$ N", 15000, 4 * Fp3, 0)
check("Key P3 sanity: moment (N mm)", KEY, "$4(16\\,641)(90.14) = 6.0 \\times 10^6$", 6.0e6, 4 * Fs3 * r3, -5)
check("Key P3 checklist M (kN m)", KEY, "and $M = 6.0$ kN m |", 6.0, M3 / 1e6, 1)
check("Key P3 checklist F'", KEY, "| $F' = 3.75$ kN on each bolt |", 3.75, Fp3 / 1000, 2)
check("Key P3 checklist F''", KEY, "and $F'' = 16.6$ kN |", 16.6, Fs3 / 1000, 1)
check("Key P3 checklist worst", KEY, "| The two bolts nearer the load, 19.0 kN each |", 19.0, Fmax3 / 1000, 1)
check("Key P3 checklist tau", KEY, "| $\\tau = 168$ MPa on", 168, tau3, 0)
check("Key P3 checklist n", KEY, "| $n = 3.23 \\ge 2.5$, adequate |", 3.23, Ssy / tau3, 2)
nearer = sorted(range(4), key=lambda i: -m3[i])[:2]
second("Key P3 the two largest are the bolts nearer the load (x = +50)",
       float(all(bolts3[i][0] > 0 for i in nearer)), 1.0)
second("Key P3 tie between the two nearer bolts (N)", m3[nearer[0]], m3[nearer[1]], 1e-6)
second("Key P3 bolts balance the load (N)", float(sum(f[1] for f in f3)), V3, 1e-6)
second("Key P3 bolts balance the couple (N mm)",
       float(sum(x * f[1] - y * f[0] for (x, y), f in zip(bolts3, f3))), M3, 1e-6)

# ------------------------------- the figure script uses the same formulas
spec = importlib.util.spec_from_file_location("make_diagrams", WEEK / "figures" / "make_diagrams.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
second("Figures: k_b of the cap (N/mm)", fig.k_bolt(d, At, E_ST, 40, 55, 30), kb1, 1e-6)
second("Figures: k_m of the cap (N/mm)", fig.k_members_same(E_ST, d, 40), km1, 1e-6)
second("Figures: k_b of the hanger (N/mm)", fig.k_bolt(d10, At10, E_ST, 28, 40, 26), kbh, 1e-6)
second("Figures: k_m of the hanger (N/mm)", fig.k_members_same(E_ST, d10, 28), kmh, 1e-6)
second("Figures: frustum 2 of the pillow block (N/mm)", fig.k_frustum(E_AL, d, 15, 18), k2, 1e-6)

# ----------------------- statements tightened after the independent check
At8, Sp8, Sut8, Se8, kb8, km8, P8 = 36.6, 830.0, 1040.0, 162.0, 280.0, 1100.0, 8000.0
C8 = kb8 / (kb8 + km8)
sa8 = C8 * P8 / (2 * At8)
sm8 = sa8 + 0.75 * Sp8
check("Key P2 Goodman from the origin (wrong verdict)", KEY, "gives $n_f = 1.32$ and the wrong",
      1.32, 1 / (sa8 / Se8 + sm8 / Sut8), 2)
check("L33 Ex1 washer face 1.5d (mm)", L33, r"with washer faces $1.5d = 18$ mm", 18, 1.5 * 12, 0)
check("L34 Ex2 S_sy factor", L34, r"strength as $S_{sy} = 0.577S_y$", 0.577, 0.577, 3)

# ----------------------- checks other runs keep for Week 12 (if present)
for name in ("l32_checks", "deck_checks_week12"):
    path = Path(__file__).resolve().parent / f"{name}.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.run(check, second)

# ----------------------- interactive pieces (slides/week12-pieces.js)
import check_week12_pieces
check_week12_pieces.run(check, second)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<40} {'written':>10} {'computed':>14}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<40} {r[2]!s:>10} {r[3]!s:>14}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
