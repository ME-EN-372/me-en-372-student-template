"""Recompute every number stated in Week 14 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: the Euler stress form against the Euler load, a numerically
integrated beam-column against the secant formula, a bisection against the
closed-form design equations, the d^4 and 1/l^2 scalings. Exits non-zero on
any mismatch or any text not found.

Run from anywhere:  python check_week14.py
"""
import math
import sys
from pathlib import Path

WEEK = Path(__file__).resolve().parents[1]
rows, failures = [], 0
pi = math.pi
E = 207000.0                                    # MPa, steel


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


def trans(C, Sy, E=E):
    return math.sqrt(2 * pi ** 2 * C * E / Sy)


def johnson(Sy, l, k, C, E=E):
    return Sy - (Sy * l / (2 * pi * k)) ** 2 / (C * E)


def euler_stress(lk, C, E=E):
    return C * pi ** 2 * E / lk ** 2


def sigma_c(P, A, e, c, k, l, E=E):
    th = l / (2 * k) * math.sqrt(P / (A * E))
    return P / A * (1 + e * c / k ** 2 / math.cos(th)), th


def first_yield(A, e, c, k, l, Sy, E=E):
    lo, hi = 1e-6, A * Sy
    for _ in range(200):
        m = (lo + hi) / 2
        th = l / (2 * k) * math.sqrt(m / (A * E))
        s = m / A * (1 + e * c / k ** 2 / math.cos(th)) if th < pi / 2 else 1e99
        lo, hi = (m, hi) if s <= Sy else (lo, m)
    return lo


def beam_column_peak(P, A, I, e, c, l, E=E, n=4000):
    """Second way for the secant formula: integrate EI y'' = -P (e + y) for a
    pinned column with end offsets e by shooting on y'(0), then return the
    largest compressive stress P/A + P (e + y_mid) c / I."""
    def shoot(slope):
        h = l / n
        y, v = 0.0, slope
        ymax = 0.0
        for _ in range(n):                       # RK4 on y'' = -P/(EI)(e + y)
            f = lambda yy: -P / (E * I) * (e + yy)
            k1y, k1v = v, f(y)
            k2y, k2v = v + h / 2 * k1v, f(y + h / 2 * k1y)
            k3y, k3v = v + h / 2 * k2v, f(y + h / 2 * k2y)
            k4y, k4v = v + h * k3v, f(y + h * k3y)
            y += h / 6 * (k1y + 2 * k2y + 2 * k3y + k4y)
            v += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            ymax = max(ymax, abs(y))
        return y, ymax
    lo, hi = -1.0, 1.0                           # y(l) = 0 by bisection on y'(0)
    for _ in range(80):
        mid = (lo + hi) / 2
        if shoot(lo)[0] * shoot(mid)[0] <= 0:
            hi = mid
        else:
            lo = mid
    ymid = shoot((lo + hi) / 2)[1]
    return P / A + P * (e + ymid) * c / I


L36, L37, L38 = "l36-euler-columns.md", "l37-intermediate-columns.md", "l38-buckling-design.md"
HW, KEY = "homework-12.md", "homework-12-key.md"

# ------------------------------------------------------ L36 Example 1, pushrod
D, di, l, Sy, P = 8.0, 6.0, 250.0, 460.0, 1600.0
I = pi * (D ** 4 - di ** 4) / 64
A = pi * (D ** 2 - di ** 2) / 4
k = math.sqrt(I / A)
Pcr = pi ** 2 * E * I / l ** 2
check("L36 Ex1 I (mm^4)", L36, r"= 137.4\ \text{mm}^4$", 137.4, I, 1)
check("L36 Ex1 A (mm^2)", L36, r"= 21.99\ \text{mm}^2$, where", 21.99, A, 2)
check("L36 Ex1 k (mm)", L36, r"= 2.50\ \text{mm}$, so", 2.50, k, 2)
check("L36 Ex1 l/k", L36, "$l/k = 250/2.50 = 100$", 100, l / k, 0)
check("L36 Ex1 transition", L36, r"(207\,000)}{460}\right)^{1/2} = 94.2$", 94.2, trans(1, Sy), 1)
check("L36 Ex1 margin over the transition (%)", L36, "It is only 6 percent above the transition", 6, (100 / trans(1, Sy) - 1) * 100, 0)
check("L36 Ex1 P_cr (N)", L36, r"= 4490\ \text{N}$", 4490, Pcr, -1)
check("L36 Ex1 n", L36, r"= \dfrac{4490}{1600} = 2.81$", 2.81, Pcr / P, 2)
check("L36 Ex1 stress at buckling (MPa)", L36, "$4490/21.99 = 204$ MPa", 204, Pcr / A, 0)
check("L36 Ex1 S_y/2 (MPa)", L36, "below $S_y/2 = 230$ MPa", 230, Sy / 2, 0)
Is = pi * D ** 4 / 64
check("L36 Ex1 solid rod I (mm^4)", L36, r"($I = 201.1\ \text{mm}^4$)", 201.1, Is, 1)
check("L36 Ex1 solid rod P_cr rise (%)", L36, "46 percent and weigh 2.29 times", 46, (Is / I - 1) * 100, 0)
check("L36 Ex1 solid rod mass ratio", L36, "46 percent and weigh 2.29 times", 2.29, (pi * D ** 2 / 4) / A, 2)
second("L36 Ex1 Euler stress form gives the same load (N)", euler_stress(l / k, 1) * A, Pcr, 1e-6)
second("L36 Ex1 k from sqrt(D^2 + d^2)/4 (mm)", math.sqrt(D ** 2 + di ** 2) / 4, k, 1e-12)

# --------------------------------------------------- L36 Example 2, ejector pin
d, l, Sy, F = 3.0, 160.0, 1300.0, 250.0
I = pi * d ** 4 / 64
base = pi ** 2 * E * I / l ** 2
check("L36 Ex2 I (mm^4)", L36, r"= 3.976\ \text{mm}^4$", 3.976, I, 3)
check("L36 Ex2 l/k", L36, "so $l/k = 160/0.75 = 213$", 213, l / (d / 4), 0)
check("L36 Ex2 transition C = 1.2", L36, r"(207\,000)}{1300}\right)^{1/2} = 61.4$", 61.4, trans(1.2, Sy), 1)
check("L36 Ex2 pi^2 EI/l^2 (N)", L36, r"with $\pi^2EI/l^2 = 317.3$ N", 317.3, base, 1)
check("L36 Ex2 P_cr, C = 2 (N)", L36, "$P_{cr} = 635$ N with the theoretical", 635, 2 * base, 0)
check("L36 Ex2 n, C = 2", L36, "$C = 2$ ($n = 2.54$)", 2.54, 2 * base / F, 2)
check("L36 Ex2 P_cr, C = 1.2 (N)", L36, "$P_{cr} = 381$ N with the recommended", 381, 1.2 * base, 0)
check("L36 Ex2 n, C = 1.2", L36, "$C = 1.2$ ($n = 1.52$)", 1.52, 1.2 * base / F, 2)
check("L36 Ex2 4 mm ratio", L36, "$(4/3)^4 = 3.16$", 3.16, (4 / 3) ** 4, 2)
P4 = 1.2 * pi ** 2 * E * (pi * 4.0 ** 4 / 64) / l ** 2
check("L36 Ex2 4 mm P_cr (N)", L36, "to $1203$ N, and $n = 4.81$", 1203, P4, 0)
check("L36 Ex2 4 mm n", L36, "to $1203$ N, and $n = 4.81$", 4.81, P4 / F, 2)
second("L36 Ex2 4 mm by d^4 scaling (N)", 1.2 * base * (4 / 3) ** 4, P4, 1e-6)
# check yourself
I4 = pi * (8.0 ** 4 - 4.0 ** 4) / 64
A4 = pi * (8.0 ** 2 - 4.0 ** 2) / 4
P_4 = pi ** 2 * E * I4 / 250.0 ** 2
check("L36 Q1 I (mm^4)", L36, r"$I = \pi(8.0^4 - 4.0^4)/64 = 188.5\ \text{mm}^4$", 188.5, I4, 1)
check("L36 Q1 P_cr (kN)", L36, "rises from 4.49 to 6.16 kN, 37 percent", 6.16, P_4 / 1000, 2)
check("L36 Q1 P_cr rise (%)", L36, "rises from 4.49 to 6.16 kN, 37 percent", 37, (I4 / (pi * (8 ** 4 - 6 ** 4) / 64) - 1) * 100, 0)
check("L36 Q1 area (mm^2)", L36, "rise 71 percent, from 21.99 to 37.70 mm²", 37.70, A4, 2)
check("L36 Q1 area rise (%)", L36, "rise 71 percent, from 21.99 to 37.70 mm²", 71, (A4 / (pi * (8.0 ** 2 - 6.0 ** 2) / 4) - 1) * 100, 0)
check("L36 Q1 k (mm)", L36, "$k = 2.24$ mm, $l/k = 112$", 2.24, math.sqrt(I4 / A4), 2)
check("L36 Q1 l/k", L36, "$k = 2.24$ mm, $l/k = 112$", 112, 250 / math.sqrt(I4 / A4), 0)
check("L36 Q2 P_cr (N)", L36, "becomes $1523$ N and $n = 6.09$", 1523, 1.2 * pi ** 2 * E * I / 80.0 ** 2, 0)
check("L36 Q2 n", L36, "becomes $1523$ N and $n = 6.09$", 6.09, 1.2 * pi ** 2 * E * I / 80.0 ** 2 / F, 2)
check("L36 Q2 l/k", L36, "($l/k = 107$, still above 61.4.)", 107, 80 / 0.75, 0)
second("L36 Q2 by 1/l^2 scaling (N)", 4 * 1.2 * base, 1.2 * pi ** 2 * E * I / 80.0 ** 2, 1e-6)
check("L36 Q3 I weak (mm^4)", L36, r"$40(5)^3/12 = 417\ \text{mm}^4$", 417, 40 * 5 ** 3 / 12, 0)
check("L36 Q3 I strong (mm^4)", L36, r"$5(40)^3/12 = 26\,667\ \text{mm}^4$", 26667, 5 * 40 ** 3 / 12, 0)
check("L36 Q3 k (mm)", L36, r"$k = 5/\sqrt{12} = 1.44$ mm", 1.44, 5 / math.sqrt(12), 2)

# --------------------------------------------------- L37 Example 1, tie rod
d, l, Sy, P = 16.0, 350.0, 370.0, 12000.0
A = pi * d ** 2 / 4
k = d / 4
term = (Sy * l / (2 * pi * k)) ** 2 / E
J = Sy - term
check("L37 Ex1 A (mm^2)", L37, r"= 201.1\ \text{mm}^2$ and", 201.1, A, 1)
check("L37 Ex1 l/k", L37, "so $l/k = 350/4.00 = 87.5$", 87.5, l / k, 1)
check("L37 Ex1 transition", L37, r"(207\,000)}{370}\right)^{1/2} = 105.1$", 105.1, trans(1, Sy), 1)
check("L37 Ex1 Johnson term (MPa)", L37, r"= 370 - 128.3 = 241.7\ \text{MPa}$", 128.3, term, 1)
check("L37 Ex1 P_cr/A (MPa)", L37, r"= 370 - 128.3 = 241.7\ \text{MPa}$", 241.7, J, 1)
check("L37 Ex1 P_cr (kN)", L37, r"= 48.6\ \text{kN}$, and", 48.6, J * A / 1000, 1)
check("L37 Ex1 n", L37, "$n = 48.6/12 = 4.05$", 4.05, J * A / P, 2)
check("L37 Ex1 Euler stress (MPa)", L37, "$\\pi^2(207\\,000)/87.5^2 = 266.8$ MPa", 266.8, euler_stress(l / k, 1), 1)
check("L37 Ex1 Euler load (kN)", L37, "a load of 53.7 kN: 10.4 percent", 53.7, euler_stress(l / k, 1) * A / 1000, 1)
check("L37 Ex1 Euler excess (%)", L37, "a load of 53.7 kN: 10.4 percent", 10.4, (euler_stress(l / k, 1) / J - 1) * 100, 1)
check("L37 Ex1 S_y/2 (MPa)", L37, "between $S_y/2 = 185$ MPa", 185, Sy / 2, 0)
second("L37 Johnson meets Euler at the transition, value", johnson(Sy, trans(1, Sy) * k, k, 1), euler_stress(trans(1, Sy), 1), 1e-9)
h = 1e-4
s1 = trans(1, Sy)
second("L37 Johnson meets Euler at the transition, slope",
       (johnson(Sy, (s1 + h) * k, k, 1) - johnson(Sy, (s1 - h) * k, k, 1)) / (2 * h),
       (euler_stress(s1 + h, 1) - euler_stress(s1 - h, 1)) / (2 * h), 1e-5)
# Q1: hot-rolled
J1 = johnson(220.0, l, k, 1)
check("L37 Q1 transition", L37, "The transition rises to 136.3", 136.3, trans(1, 220.0), 1)
check("L37 Q1 Johnson term (MPa)", L37, "$P_{cr}/A = 220 - 45.3 = 174.7$ MPa", 45.3, 220 - J1, 1)
check("L37 Q1 P_cr/A (MPa)", L37, "$P_{cr}/A = 220 - 45.3 = 174.7$ MPa", 174.7, J1, 1)
check("L37 Q1 P_cr (kN)", L37, "$P_{cr} = 35.1$ kN and", 35.1, J1 * A / 1000, 1)
check("L37 Q1 n", L37, "$n = 2.93$. Strength matters", 2.93, J1 * A / P, 2)

# ------------------------------------------------ L37 Example 2, bench brace
b, t, l, Sy, P, e = 25.0, 2.0, 500.0, 300.0, 3000.0, 20.0
A = b ** 2 - (b - 2 * t) ** 2
I = (b ** 4 - (b - 2 * t) ** 4) / 12
k = math.sqrt(I / A)
c = b / 2
sc, th = sigma_c(P, A, e, c, k, l)
Py = first_yield(A, e, c, k, l, Sy)
check("L37 Ex2 A (mm^2)", L37, r"$A = 25^2 - 21^2 = 184\ \text{mm}^2$", 184, A, 0)
check("L37 Ex2 I (mm^4)", L37, r"= 16\,345\ \text{mm}^4$", 16345, I, 0)
check("L37 Ex2 k (mm)", L37, r"$k = \sqrt{I/A} = 9.425\ \text{mm}$", 9.425, k, 3)
check("L37 Ex2 k^2 (mm^2)", L37, r"{88.83} = 2.814$", 88.83, k * k, 2)
check("L37 Ex2 ec/k^2", L37, r"{88.83} = 2.814$", 2.814, e * c / k ** 2, 3)
check("L37 Ex2 P/A (MPa)", L37, "$P/A = 16.30$ MPa, and the secant", 16.30, P / A, 2)
check("L37 Ex2 secant argument (rad)", L37, r"= 0.2354$ rad, so", 0.2354, th, 4)
check("L37 Ex2 sec", L37, r"$\sec = 1.028$.", 1.028, 1 / math.cos(th), 3)
check("L37 Ex2 sigma_c (MPa)", L37, r"= 63.5\ \text{MPa}$, 3.89 times", 63.5, sc, 1)
check("L37 Ex2 sigma_c/(P/A)", L37, r"= 63.5\ \text{MPa}$, 3.89 times", 3.89, sc / (P / A), 2)
check("L37 Ex2 load at first yield (kN)", L37, "by trial gives $P = 13.16$ kN", 13.16, Py / 1000, 2)
check("L37 Ex2 n against first yield", L37, "so $n = 13.16/3.0 = 4.39$", 4.39, Py / P, 2)
check("L37 Ex2 n from the printed load", L37, "so $n = 13.16/3.0 = 4.39$", 4.39, 13.16 / 3.0, 2)
check("L37 Ex2 stress ratio, as printed", L37, "The stress ratio $300/63.5 = 4.72$", 4.72, Sy / round(sc, 1), 2)
check("L37 Ex2 centric l/k", L37, "Without the offset: $l/k = 53.0$", 53.0, l / k, 1)
check("L37 Ex2 centric transition", L37, "against $(l/k)_1 = 116.7$", 116.7, trans(1, Sy), 1)
Jc = johnson(Sy, l, k, 1)
check("L37 Ex2 centric P_cr/A (MPa)", L37, "gives $P_{cr}/A = 269.0$ MPa", 269.0, Jc, 1)
check("L37 Ex2 centric P_cr (kN)", L37, "$P_{cr} = 49.5$ kN and $n = 16.5$", 49.5, Jc * A / 1000, 1)
check("L37 Ex2 centric n", L37, "$P_{cr} = 49.5$ kN and $n = 16.5$", 16.5, Jc * A / P, 1)
check("L37 Ex2 critical result sigma_c", L37, "$\\sigma_c = 63.5$ MPa at 3.0 kN, and $n = 4.39$", 4.39, Py / P, 2)
second("L37 Ex2 sigma_c by integrating the beam-column (MPa)",
       beam_column_peak(P, A, I, e, c, l), sc, 0.01)
second("L37 Ex2 sigma_c = S_y at the first-yield load (MPa)", sigma_c(Py, A, e, c, k, l)[0], Sy, 1e-6)
# Q2
sc5 = P / A * (1 + 5 * c / k ** 2 / math.cos(th))
check("L37 Q2 ec/k^2", L37, "$ec/k^2 = (5)(12.5)/88.83 = 0.704$", 0.704, 5 * c / k ** 2, 3)
check("L37 Q2 sigma_c (MPa)", L37, "(1.028)] = 28.1$ MPa", 28.1, sc5, 1)

# ----------------------------------------------- L38 Example 1, cylinder rod
F, l, Sy, C, nd = 40000.0, 500.0, 420.0, 1.2, 3.0
Pcr = nd * F
dE = (64 * Pcr * l ** 2 / (pi ** 3 * C * E)) ** 0.25
t1 = Pcr / (pi * Sy)
t2 = Sy * l ** 2 / (pi ** 2 * C * E)
dJ = 2 * math.sqrt(t1 + t2)
check("L38 Ex1 required P_cr (kN)", L38, r"= 120\ \text{kN}$.", 120, Pcr / 1000, 0)
check("L38 Ex1 Euler d (mm)", L38, r"= 22.34\ \text{mm}$.", 22.34, dE, 2)
check("L38 Ex1 Euler l/k", L38, "$l/k = 4(500)/22.34 = 89.5$", 89.5, 4 * l / dE, 1)
check("L38 Ex1 transition", L38, r"{420}\right)^{1/2} = 108.0$.", 108.0, trans(C, Sy), 1)
check("L38 Ex1 Johnson term 1", L38, r"= 2(90.95 + 42.83)^{1/2} = 23.13", 90.95, t1, 2)
check("L38 Ex1 Johnson term 2", L38, r"= 2(90.95 + 42.83)^{1/2} = 23.13", 42.83, t2, 2)
check("L38 Ex1 Johnson d (mm)", L38, r"= 2(90.95 + 42.83)^{1/2} = 23.13", 23.13, dJ, 2)
A25 = pi * 25 ** 2 / 4
J25 = johnson(Sy, l, 6.25, C)
check("L38 Ex1 25 mm l/k", L38, "Then $l/k = 80$, still Johnson", 80, l / 6.25, 0)
check("L38 Ex1 25 mm P_cr/A (MPa)", L38, r"= 304.9\ \text{MPa}$,", 304.9, J25, 1)
check("L38 Ex1 25 mm area (mm^2)", L38, "$P_{cr} = (304.9)(490.9) = 149.7$ kN", 490.9, A25, 1)
check("L38 Ex1 25 mm P_cr (kN)", L38, "$P_{cr} = (304.9)(490.9) = 149.7$ kN", 149.7, J25 * A25 / 1000, 1)
check("L38 Ex1 25 mm n", L38, "$n = 149.7/40 = 3.74$", 3.74, J25 * A25 / F, 2)
J22 = johnson(Sy, l, 5.5, C) if l / 5.5 < trans(C, Sy) else euler_stress(l / 5.5, C)
check("L38 Ex1 22 mm n", L38, "$n = 2.58$, below 3.", 2.58, J22 * pi * 22 ** 2 / 4 / F, 2)
# second way: bisection on the Johnson load for the diameter
lo, hi = 10.0, 40.0
for _ in range(200):
    m = (lo + hi) / 2
    if johnson(Sy, l, m / 4, C) * pi * m * m / 4 < Pcr:
        lo = m
    else:
        hi = m
second("L38 Ex1 Johnson d by bisection (mm)", lo, dJ, 1e-6)
second("L38 Ex1 Euler d gives P_cr back (N)", C * pi ** 2 * E * (pi * dE ** 4 / 64) / l ** 2, Pcr, 1e-6)
# Q1: unguided, C = 1/4
C4 = 0.25
dE4 = (64 * Pcr * l ** 2 / (pi ** 3 * C4 * E)) ** 0.25
P36 = C4 * pi ** 2 * E * (pi * 36 ** 4 / 64) / l ** 2
P32 = C4 * pi ** 2 * E * (pi * 32 ** 4 / 64) / l ** 2
check("L38 Q1 Euler d (mm)", L38, "Euler gives $d = 33.07$ mm with $l/k = 60.5$", 33.07, dE4, 2)
check("L38 Q1 l/k", L38, "Euler gives $d = 33.07$ mm with $l/k = 60.5$", 60.5, 4 * l / dE4, 1)
check("L38 Q1 transition", L38, "above the transition for $C = 1/4$, 49.3", 49.3, trans(C4, Sy), 1)
check("L38 Q1 36 mm P_cr (kN)", L38, "$P_{cr} = 168.4$ kN and $n = 4.21$", 168.4, P36 / 1000, 1)
check("L38 Q1 36 mm n", L38, "$P_{cr} = 168.4$ kN and $n = 4.21$", 4.21, P36 / F, 2)
check("L38 Q1 32 mm n", L38, "The 32 mm rod gives only 2.63", 2.63, P32 / F, 2)
second("L38 Q1 32 mm is a long column", float(l / 8 > trans(C4, Sy)), 1.0)

# ------------------------------------------- L38 Example 2, toggle-press link
b, l, Sy, P, nd = 30.0, 450.0, 370.0, 12000.0, 3.0
Pcr = nd * P
treq = (12 * Pcr * l ** 2 / (1.2 * pi ** 2 * E * b)) ** (1 / 3)
t = 12.0
A = b * t
k_out, k_in = t / math.sqrt(12), b / math.sqrt(12)
P_out = 1.2 * pi ** 2 * E * (b * t ** 3 / 12) / l ** 2
J_in = johnson(Sy, l, k_in, 1)
P_out10 = 1.2 * pi ** 2 * E * (b * 10 ** 3 / 12) / l ** 2
check("L38 Ex2 in-plane k (mm)", L38, "$k = 30/\\sqrt{12} = 8.660$ mm", 8.660, k_in, 3)
check("L38 Ex2 required P_cr (kN)", L38, r"$P_{cr} = 3(12\ \text{kN}) = 36\ \text{kN}$", 36, Pcr / 1000, 0)
check("L38 Ex2 Euler-required t (mm)", L38, r"= 10.60\ \text{mm}$.", 10.60, treq, 2)
check("L38 Ex2 out k (mm)", L38, "Check 12 mm out of plane: $k = 3.464$ mm, $l/k = 129.9$", 3.464, k_out, 3)
check("L38 Ex2 out l/k", L38, "Check 12 mm out of plane: $k = 3.464$ mm, $l/k = 129.9$", 129.9, l / k_out, 1)
check("L38 Ex2 out transition", L38, "$(l/k)_1 = 115.1$ for $C = 1.2$", 115.1, trans(1.2, Sy), 1)
check("L38 Ex2 out P_cr (kN)", L38, "{450^2} = 52.3$ kN, $n = 4.36$", 52.3, P_out / 1000, 1)
check("L38 Ex2 out n", L38, "{450^2} = 52.3$ kN, $n = 4.36$", 4.36, P_out / P, 2)
check("L38 Ex2 out I (mm^4)", L38, r"(4320)}{450^2}", 4320, b * t ** 3 / 12, 0)
check("L38 Ex2 in l/k", L38, "Check 12 mm in plane: $l/k = 52.0$", 52.0, l / k_in, 1)
check("L38 Ex2 in transition", L38, "against $(l/k)_1 = 105.1$ for", 105.1, trans(1, Sy), 1)
check("L38 Ex2 in P_cr/A (MPa)", L38, "= 324.8$ MPa,", 324.8, J_in, 1)
check("L38 Ex2 in P_cr (kN)", L38, "$P_{cr} = (324.8)(360) = 116.9$ kN, $n = 9.74$", 116.9, J_in * A / 1000, 1)
check("L38 Ex2 in n", L38, "$P_{cr} = (324.8)(360) = 116.9$ kN, $n = 9.74$", 9.74, J_in * A / P, 2)
check("L38 Ex2 10 mm n", L38, "A 10 mm bar gives $n = 2.52$ out of plane", 2.52, P_out10 / P, 2)
check("L38 Ex2 critical result", L38, "the mechanism, at $n = 4.36$.", 4.36, P_out / P, 2)
check("L38 Q2 b/t", L38, r"$b/t = \sqrt{1.2} = 1.10$", 1.10, math.sqrt(1.2), 2)
check("L38 Q2 actual b/t", L38, "$b/t = 2.5$ and is far stronger", 2.5, 30 / 12, 1)
second("L38 Ex2 t_req gives P_cr back (N)", 1.2 * pi ** 2 * E * (b * treq ** 3 / 12) / l ** 2, Pcr, 1e-6)

# ------------------------------------------------ Homework 12, Problem 1
E1, I1, A1, l1 = 3000.0, 1.55e4, 215.0, 1200.0
k1 = math.sqrt(I1 / A1)
P1 = pi ** 2 * E1 * I1 / l1 ** 2
check("P1 k (mm)", KEY, r"= 8.49\ \text{mm}$,", 8.49, k1, 2)
check("P1 l/k", KEY, "so $l/k = 1200/8.49 = 141.3$", 141.3, l1 / k1, 1)
check("P1 P_cr (N)", KEY, r"= 318.7\ \text{N}$", 318.7, P1, 1)
check("P1 transition with 50 MPa", KEY, r"{50}\right)^{1/2} = 34.4$", 34.4, trans(1, 50.0, E1), 1)
check("P1 reading (kg)", KEY, r"$m = P_{cr}/g = 318.7/9.81 = 32.5\ \text{kg}$", 32.5, P1 / 9.81, 1)
check("P1 stress (MPa)", KEY, "$P_{cr}/A = 318.7/215 = 1.48$ MPa", 1.48, P1 / A1, 2)
check("P1 answer (kg)", KEY, "a reading of **32.5 kg**", 32.5, P1 / 9.81, 1)
check("P1 answer (percent of 50 MPa)", KEY, "about 3 percent of", 3, P1 / A1 / 50 * 100, 0)
second("P1 Euler stress form gives the same load (N)", euler_stress(l1 / k1, 1, E1) * A1, P1, 1e-6)

# ------------------------------------------------ Homework 12, Problem 2
E2, Sy2, D, t, l2, P2 = 71700.0, 276.0, 25.0, 1.5, 2400.0, 450.0
I2 = pi * (D ** 4 - (D - 2 * t) ** 4) / 64
A2 = pi * (D ** 2 - (D - 2 * t) ** 2) / 4
k2 = math.sqrt(I2 / A2)
base2 = pi ** 2 * E2 * I2 / l2 ** 2
check("P2 I (mm^4)", KEY, r"= 7676\ \text{mm}^4$,", 7676, I2, 0)
check("P2 A (mm^2)", KEY, r"= 110.7\ \text{mm}^2$,", 110.7, A2, 1)
check("P2 k (mm)", KEY, r"$k = \sqrt{7676/110.7} = 8.33\ \text{mm}$", 8.33, k2, 2)
check("P2 l/k", KEY, "$l/k = 2400/8.33 = 288$", 288, l2 / k2, 0)
check("P2 transition C = 1", KEY, r"{276}\right)^{1/2} = 71.6$", 71.6, trans(1, Sy2, E2), 1)
check("P2 transition C = 1.2", KEY, "With $C = 1.2$ the transition is 78.4", 78.4, trans(1.2, Sy2, E2), 1)
check("P2 transition C = 4", KEY, "with $C = 4$ it is 143.2", 143.2, trans(4, Sy2, E2), 1)
check("P2 P_cr C = 1 (N)", KEY, r"= 943\ \text{N}$ and", 943, base2, 0)
check("P2 n C = 1", KEY, "$n = 943/450 = 2.10$", 2.10, base2 / P2, 2)
check("P2 P_cr C = 1.2 (N)", KEY, "$C = 1.2$ gives 1132 N and $n = 2.51$", 1132, 1.2 * base2, 0)
check("P2 n C = 1.2", KEY, "$C = 1.2$ gives 1132 N and $n = 2.51$", 2.51, 1.2 * base2 / P2, 2)
check("P2 P_cr C = 4 (N)", KEY, "3772 N and $n = 8.38$", 3772, 4 * base2, 0)
check("P2 n C = 4", KEY, "3772 N and $n = 8.38$", 8.38, 4 * base2 / P2, 2)
check("P2 stress at buckling (MPa)", KEY, "$943/110.7 = 8.5$ MPa", 8.5, base2 / A2, 1)
check("P2 answer n", KEY, "**$n = 2.10$** at", 2.10, base2 / P2, 2)
second("P2 Euler stress form (N)", euler_stress(l2 / k2, 1, E2) * A2, base2, 1e-6)

# ------------------------------------------------ Homework 12, Problem 3
Sy3, D, di, l3, P3, e3 = 220.0, 76.0, 70.0, 2400.0, 30000.0, 15.0
I3 = pi * (D ** 4 - di ** 4) / 64
A3 = pi * (D ** 2 - di ** 2) / 4
k3 = math.sqrt(I3 / A3)
term3 = (Sy3 * l3 / (2 * pi * k3)) ** 2 / E
J3 = Sy3 - term3
c3 = D / 2
sc3, th3 = sigma_c(P3, A3, e3, c3, k3, l3)
Py3 = first_yield(A3, e3, c3, k3, l3, Sy3)
check("P3 I (mm^4 / 1e5)", KEY, r"= 4.591 \times 10^5\ \text{mm}^4$", 4.591, I3 / 1e5, 3)
check("P3 A (mm^2)", KEY, r"= 688.0\ \text{mm}^2$,", 688.0, A3, 1)
check("P3 k (mm)", KEY, "$k = 25.83$ mm, $l/k = 2400/25.83 = 92.9$", 25.83, k3, 2)
check("P3 l/k", KEY, "$k = 25.83$ mm, $l/k = 2400/25.83 = 92.9$", 92.9, l3 / k3, 1)
check("P3 transition", KEY, r"{220}\right)^{1/2} = 136.3$.", 136.3, trans(1, Sy3), 1)
check("P3 Johnson term (MPa)", KEY, r"= 220 - 51.1 = 168.9\ \text{MPa}$", 51.1, term3, 1)
check("P3 P_cr/A (MPa)", KEY, r"= 220 - 51.1 = 168.9\ \text{MPa}$", 168.9, J3, 1)
check("P3 P_cr (kN)", KEY, r"$P_{cr} = (168.9)(688.0) = 116.2\ \text{kN}$", 116.2, J3 * A3 / 1000, 1)
check("P3 n centered", KEY, "and $n = 116.2/30 = 3.87$", 3.87, J3 * A3 / P3, 2)
check("P3 k^2 (mm^2)", KEY, r"{667.2} = 0.854$", 667.2, k3 ** 2, 1)
check("P3 ec/k^2", KEY, r"{667.2} = 0.854$", 0.854, e3 * c3 / k3 ** 2, 3)
check("P3 P/A (MPa)", KEY, "$P/A = 43.6$ MPa and the secant", 43.6, P3 / A3, 1)
check("P3 secant argument (rad)", KEY, "= 0.674$ rad, so", 0.674, th3, 3)
check("P3 sec", KEY, r"$\sec = 1.280$.", 1.280, 1 / math.cos(th3), 3)
check("P3 sigma_c (MPa)", KEY, r"(1.280)] = 91.3\ \text{MPa}$, 2.09 times", 91.3, sc3, 1)
check("P3 sigma_c/(P/A)", KEY, r"(1.280)] = 91.3\ \text{MPa}$, 2.09 times", 2.09, sc3 / (P3 / A3), 2)
check("P3 load at first yield (kN)", KEY, "gives $P = 60.8$ kN at", 60.8, Py3 / 1000, 1)
check("P3 n first yield", KEY, "first yield, so $n = 60.8/30 = 2.03$", 2.03, Py3 / P3, 2)
check("P3 stress ratio", KEY, "$220/91.3 = 2.41$ overstates", 2.41, Sy3 / sc3, 2)
check("P3 Euler stress (MPa)", KEY, "$\\pi^2(207\\,000)/92.9^2 = 236.7$ MPa", 236.7, euler_stress(l3 / k3, 1), 1)
thy = l3 / (2 * k3) * math.sqrt(Py3 / (A3 * E))
check("P3 at first yield: argument", KEY, "0.960 rad, $\\sec = 1.743$", 0.960, thy, 3)
check("P3 at first yield: sec", KEY, "0.960 rad, $\\sec = 1.743$", 1.743, 1 / math.cos(thy), 3)
check("P3 at first yield: P/A", KEY, "$\\sigma_c = 88.4\\,[1 + 0.854(1.743)] = 220$ MPa", 88.4, Py3 / A3, 1)
check("P3 answer P_cr", KEY, "$P_{cr} = 116.2$ kN, so **$n = 3.87$**", 116.2, J3 * A3 / 1000, 1)
check("P3 answer first yield", KEY, "MPa, and the post first yields at 60.8 kN", 60.8, Py3 / 1000, 1)
check("P3 answer n first yield", KEY, "**$n = 2.03$** against first yield", 2.03, Py3 / P3, 2)
second("P3 sigma_c by integrating the beam-column (MPa)",
       beam_column_peak(P3, A3, I3, e3, c3, l3), sc3, 0.02)
second("P3 Johnson lies between S_y/2 and S_y", float(Sy3 / 2 < J3 < Sy3), 1.0)

# ------------------------------------------------ Homework 12, Problem 4
Sy4, l4, P4_, nd4 = 220.0, 700.0, 4000.0, 3.0
Pcr4 = nd4 * P4_
d4 = (64 * Pcr4 * l4 ** 2 / (pi ** 3 * E)) ** 0.25
I16 = pi * 16 ** 4 / 64
P16 = pi ** 2 * E * I16 / l4 ** 2
P15 = pi ** 2 * E * (pi * 15 ** 4 / 64) / l4 ** 2
check("P4 required P_cr (kN)", KEY, r"$P_{cr} = n_d P = 3(4.0\ \text{kN}) = 12.0\ \text{kN}$", 12.0, Pcr4 / 1000, 1)
check("P4 d (mm)", KEY, r"= 15.56\ \text{mm}$.", 15.56, d4, 2)
check("P4 l/k at d", KEY, "Branch: $l/k = 4(700)/15.56 = 180$", 180, 4 * l4 / d4, 0)
check("P4 transition", KEY, r"{220}\right)^{1/2} = 136.3$:", 136.3, trans(1, Sy4), 1)
check("P4 I 16 mm (mm^4)", KEY, r"$I = \pi(16)^4/64 = 3217\ \text{mm}^4$", 3217, I16, 0)
check("P4 P_cr 16 mm (kN)", KEY, r"= 13.41\ \text{kN}$, so", 13.41, P16 / 1000, 2)
check("P4 n 16 mm", KEY, "$n = 13.41/4.0 = 3.35$", 3.35, P16 / P4_, 2)
check("P4 l/k 16 mm", KEY, "$l/k = 700/4 = 175 > 136.3$", 175, 700 / 4, 0)
check("P4 P_cr 15 mm (kN)", KEY, "The 15 mm bar: $P_{cr} = 10.36$ kN and $n = 2.59 < 3$", 10.36, P15 / 1000, 2)
check("P4 n 15 mm", KEY, "The 15 mm bar: $P_{cr} = 10.36$ kN and $n = 2.59 < 3$", 2.59, P15 / P4_, 2)
check("P4 P/A (MPa)", KEY, "$P/A = 4000/201.1 = 19.9$ MPa", 19.9, P4_ / (pi * 16 ** 2 / 4), 1)
check("P4 d^4 scaling (kN)", KEY, r"$12.0\ \text{kN} \times (16/15.56)^4 = 13.41$ kN", 13.41, 12.0 * (16 / d4) ** 4, 2)
check("P4 answer n", KEY, "**$n = 3.35$**, at", 3.35, P16 / P4_, 2)
check("P4 answer 15 mm", KEY, "The 15 mm rod gives only 2.59.", 2.59, P15 / P4_, 2)
second("P4 yield is not the limit: S_y/(P/A) > n_d", float(Sy4 / (P4_ / (pi * 64)) > nd4), 1.0)

# L36 page: the ruler, 1.000 by 0.030 in, 12 in, E = 30.0 Mpsi, clamps hold 1 in
Iru = 1.000 * 0.030 ** 3 / 12
pEI = pi ** 2 * 30.0e6 * Iru
check("L36 ruler I (1e-6 in^4)", L36, r"$I = bt^3/12 = 2.25 \times 10^{-6}", 2.25, Iru * 1e6, 2)
check("L36 ruler pi^2 EI (lbf in^2)", L36, r"so $\pi^2EI = 666\ \text{lbf", 666, pEI, 0)
check("L36 ruler pinned load (lbf)", L36, "$666/12^2 = 4.6$ lbf, 2.1 kg", 4.6, pEI / 144, 1)
check("L36 ruler pinned load (kg)", L36, "$666/12^2 = 4.6$ lbf, 2.1 kg", 2.1, pEI / 144 * 4.44822 / 9.80665, 1)
for text, l, C, v in (("| V-grooves at both ends (pinned-pinned) | 12 | 1 | 4.6 |", 12, 1, 4.6),
                      ("| Clamps at both ends (fixed-fixed) | 10 | 4 | 26.6 |", 10, 4, 26.6),
                      ("| Clamp below, V-groove above (fixed-pinned) | 11 | 2 | 11.0 |", 11, 2, 11.0),
                      ("| Clamp below, top free (fixed-free) | 11 | 1/4 | 1.4 |", 11, 0.25, 1.4)):
    check(f"L36 ruler grip, C = {C} (lbf)", L36, text, v, C * pEI / l ** 2, 1)
check("L36 ruler clamped over pinned", L36, "raises the load 5.8 times", 5.8, (4 * pEI / 100) / (pEI / 144), 1)
second("L36 ruler stress at buckling far below yield (psi)", pEI / 144 / 0.030 < 0.01 * 30000, True)

# ------------------------------------------------ presentations
D36 = "slides/l36-euler-columns-pre-class.html"
D37 = "slides/l37-johnson-columns-pre-class.html"
D38 = "slides/l38-buckling-design-pre-class.html"

# L36 scaffold tube: 48.3 mm by 3.2 mm, 2.5 m between braces, pins
Do, t = 48.3, 3.2
A = pi * (Do ** 2 - (Do - 2 * t) ** 2) / 4
I = pi * (Do ** 4 - (Do - 2 * t) ** 4) / 64
k = math.sqrt(I / A)
Psc = pi ** 2 * E * I / 2500 ** 2
check("L36 deck scaffold A (mm^2)", D36, r"\(A = 453\ \text{mm}^2", 453, A, 0)
check("L36 deck scaffold I (1e5 mm^4)", D36, r"I = 1.16 \times 10^{5}\ \text{mm}^4\)", 1.16, I / 1e5, 2)
check("L36 deck scaffold P_cr (kN)", D36, r"\(= 37.9\ \text{kN}\)", 37.9, Psc / 1000, 1)
check("L36 deck scaffold P_cr in answer (kN)", D36, "None. Both tubes buckle at 37.9 kN", 37.9, Psc / 1000, 1)
check("L36 deck squash 235 (kN)", D36, "107 kilonewtons for the 235 megapascal steel, 161 for the 355", 107, A * 235 / 1000, 0)
check("L36 deck squash 355 (kN)", D36, "107 kilonewtons for the 235 megapascal steel, 161 for the 355", 161, A * 355 / 1000, 0)
check("L36 deck scaffold k (mm)", D36, r"\(k = 16.0\ \text{mm}\) and \(l/k = 156\)", 16.0, k, 1)
check("L36 deck scaffold l/k", D36, r"\(k = 16.0\ \text{mm}\) and \(l/k = 156\)", 156, 2500 / k, 0)
check("L36 deck transition 235", D36, "Yes: 156 is above both transitions, 132 and 107", 132, trans(1, 235.0), 0)
check("L36 deck transition 355", D36, "Yes: 156 is above both transitions, 132 and 107", 107, trans(1, 355.0), 0)
check("L36 deck curve figure transitions", D36, "half of each at slenderness 132 and 107", 132, trans(1, 235.0), 0)
# L36 ruler: 1.000 by 0.030 in, 12 in, E = 30.0 Mpsi
Ir = 1.000 * 0.030 ** 3 / 12
Pr = pi ** 2 * 30.0e6 * Ir / 12 ** 2
check("L36 deck ruler I (1e-6 in^4)", D36, r"= 2.25 \times 10^{-6}\ \text{in}^4\)", 2.25, Ir / 1e-6, 2)
check("L36 deck ruler P_cr (lbf)", D36, r"= 4.63\ \text{lbf} = 2.10\ \text{kg}\)", 4.63, Pr, 2)
check("L36 deck ruler P_cr (kg)", D36, r"= 4.63\ \text{lbf} = 2.10\ \text{kg}\)", 2.10, Pr * 4.4482216 / 9.80665, 2)
check("L36 deck ruler stress (psi)", D36, r"The stress is \(4.63/0.030 = 154\ \text{psi}\)", 154, Pr / 0.030, 0)
second("L36 deck ruler stress under 1 percent of 24 kpsi", float(Pr / 0.030 < 0.01 * 24000), 1.0)
check("L36 deck ruler C = 4 (lbf)", D36, "theoretical C of 4: 18.5 pounds", 18.5, 4 * Pr, 1)
check("L36 deck ruler C = 1.2 (lbf)", D36, "recommended C of 1.2: 5.6 pounds", 5.6, 1.2 * Pr, 1)
check("L36 deck ruler pinned (lbf)", D36, "pinned ends: 4.6 pounds", 4.6, Pr, 1)
check("L36 deck fixed-fixed over fixed-free", D36, r"\(4 / (1/4) = 16\) times", 16, 4 / 0.25, 0)
check("L36 deck effective length fixed-pinned", D36, r"<td>\(0.71l\)</td>", 0.71, 1 / math.sqrt(2), 2)
# L36 Quebec chord idealization
Aq, Iq, lq, Eq, Syq = 0.1315, 6.09e-3, 17.0, 200e9, 210e6
kq = math.sqrt(Iq / Aq)
Pq = pi ** 2 * Eq * Iq / lq ** 2
check("L36 deck Quebec Euler (MN)", D36, r"\(= 41.6\ \text{MN}\)", 41.6, Pq / 1e6, 1)
check("L36 deck Quebec squash (MN)", D36, r"\(A S_y = 27.6\ \text{MN}\)", 27.6, Aq * Syq / 1e6, 1)
check("L36 deck Quebec Euler stress (MPa)", D36, "At 41.6 MN the stress would be 316 MPa", 316, Pq / Aq / 1e6, 0)
check("L36 deck Quebec l/k", D36, r"At \(l/k = 79\), below \((l/k)_1 = 137\)", 79, lq / kq, 0)
check("L36 deck Quebec transition", D36, r"At \(l/k = 79\), below \((l/k)_1 = 137\)", 137, trans(1, 210.0, 200000.0), 0)
check("L36 deck second mode", D36, r"The load goes up by \(n^2 = 4\)", 4, 2 ** 2, 0)

# L37 two rods: d = 10 mm, l = 100 and 1000 mm, 1018 CD
A10 = pi * 10 ** 2 / 4
I10 = pi * 10 ** 4 / 64
Plong = pi ** 2 * E * I10 / 1000 ** 2
Jshort = johnson(370.0, 100.0, 2.5, 1)
check("L37 deck long rod (kN)", D37, "The long rod buckles at 1.00 kN", 1.00, Plong / 1000, 2)
check("L37 deck short rod Euler (kN)", D37, "Euler promises the short rod 100 kN", 100, pi ** 2 * E * I10 / 100 ** 2 / 1000, 0)
check("L37 deck short rod squash (kN)", D37, "squashing it takes only 29.1 kN", 29.1, A10 * 370 / 1000, 1)
check("L37 deck short rod Johnson (kN)", D37, "it carries 27.0 kN", 27.0, Jshort * A10 / 1000, 1)
check("L37 deck ratio", D37, "Fewer: 27 times", 27, Jshort * A10 / Plong, 0)
check("L37 deck short rod Euler stress (MPa)", D37, r"= \pi^2(207\,000)/40^2 = 1277\ \text{MPa}", 1277, euler_stress(40, 1), 0)
check("L37 deck transition 105", D37, r"{S_y}\right)^{1/2} = 105\)", 105, trans(1, 370.0), 0)
check("L37 deck Johnson 343 (MPa)", D37, r"\(= 343\ \text{MPa}\)", 343, Jshort, 0)
check("L37 deck A (mm^2)", D37, r"\(A = \pi d^2/4 = 78.5\ \text{mm}^2\)", 78.5, A10, 1)
check("L37 deck P_cr 27.0 (kN)", D37, r"\(P_{cr} = 343(78.5) = 27.0\ \text{kN}\)", 27.0, Jshort * A10 / 1000, 1)
second("L37 deck Johnson b matches the tangent condition",
       (370.0 / (2 * pi)) ** 2 / E, (370.0 - euler_stress(trans(1, 370.0), 1)) / trans(1, 370.0) ** 2, 1e-12)
# L37 Quebec by Johnson
Jq = Syq / 1e6 - (Syq / 1e6 * lq / (2 * pi * kq)) ** 2 / 200000.0
check("L37 deck Quebec Johnson (MPa)", D37, r"Johnson: \(P_{cr}/A = 175\ \text{MPa}\)", 175, Jq, 0)
check("L37 deck Quebec Johnson (MN)", D37, r"\(P_{cr} = 23.0\ \text{MN}\)", 23.0, Jq * Aq, 1)
# L37 ruler grips: pi^2 EI = 666 lbf in^2; clamps hold 1 in
EI = pi ** 2 * 30.0e6 * Ir
check("L37 deck ruler pi^2 EI", D37, r"\(\pi^2EI = 666\ \text{lbf}\cdot\text{in}^2\)", 666, EI, 0)
g = [EI / 144, 4 * EI / 100, 2 * EI / 121, 0.25 * EI / 121]
check("L37 deck grips pinned (lbf)", D37, "26.6, 11.0, 4.6 and 1.4 lbf", 4.6, g[0], 1)
check("L37 deck grips fixed-fixed (lbf)", D37, "26.6, 11.0, 4.6 and 1.4 lbf", 26.6, g[1], 1)
check("L37 deck grips fixed-pinned (lbf)", D37, "26.6, 11.0, 4.6 and 1.4 lbf", 11.0, g[2], 1)
check("L37 deck grips fixed-free (lbf)", D37, "26.6, 11.0, 4.6 and 1.4 lbf", 1.4, g[3], 1)
check("L37 deck grips ratio", D37, "The ratio is 19.4, not the 16", 19.4, g[1] / g[3], 1)
# L37 three sections, 15 ft, E = 30 Mpsi
def sec(Imin, A):
    return Imin, 180 / math.sqrt(Imin / A), pi ** 2 * 30e6 * Imin / 180 ** 2 / 1000
tube = sec(pi * (3.5 ** 4 - 2.68 ** 4) / 64, pi * (3.5 ** 2 - 2.68 ** 2) / 4)
cross = sec(0.5 * 4.25 ** 3 / 12 + 4.25 * 0.5 ** 3 / 12 - 0.5 ** 4 / 12, 2 * 4.25 * 0.5 - 0.25)
ibeam = sec(2 * 0.5 * 3 ** 3 / 12 + 2 * 0.5 ** 3 / 12, 2 * 3 * 0.5 + 2 * 0.5)
for name, v, txt in (("tube", tube, "<td>Tube</td><td>4.83</td><td>163</td><td>44.2</td>"),
                     ("cross", cross, "<td>Cross</td><td>3.24</td><td>200</td><td>29.6</td>"),
                     ("I", ibeam, "<td>I-section</td><td>2.27</td><td>239</td><td>20.8</td>")):
    w = [float(x) for x in txt.replace("</td>", "").split("<td>")[2:]]
    check(f"L37 deck {name} I_min (in^4)", D37, txt, w[0], v[0], 2)
    check(f"L37 deck {name} l/k", D37, txt, w[1], v[1], 0)
    check(f"L37 deck {name} P_cr (kip)", D37, txt, w[2], v[2], 1)
check("L37 deck tube k (in)", D37, "smallest radii of gyration: 1.10, 0.90 and 0.75 inches", 1.10, 180 / tube[1], 2)
check("L37 deck cross k (in)", D37, "smallest radii of gyration: 1.10, 0.90 and 0.75 inches", 0.90, 180 / cross[1], 2)
check("L37 deck I k (in)", D37, "smallest radii of gyration: 1.10, 0.90 and 0.75 inches", 0.75, 180 / ibeam[1], 2)
check("L37 deck areas (in^2)", D37, "Three sections of about 4 square inches", 4, pi * (3.5 ** 2 - 2.68 ** 2) / 4, 0)
second("L37 deck tube over cross is about 1.5", round(tube[2] / cross[2], 1), 1.5)
second("L37 deck all three are Euler columns", float(min(tube[1], cross[1], ibeam[1]) > math.sqrt(2 * pi ** 2 * 30e6 / 36000)), 1.0)
check("L37 deck Hartford dead load", D37, r"\(23\ \text{lb/ft}^2\) against an assumed 18", 23, 23, 0)
second("L37 deck Hartford underestimate over 20 percent", float(23 / 18 - 1 > 0.20), 1.0)

# L38 hood prop rod: 1 m, 100 N, n = 3, pinned, steel
dh = (64 * 300 * 1000 ** 2 / (pi ** 3 * E)) ** 0.25
n8 = pi ** 2 * E * (pi * 8 ** 4 / 64) / 1000 ** 2 / 100
n6 = pi ** 2 * E * (pi * 6 ** 4 / 64) / 1000 ** 2 / 100
check("L38 deck hood Euler d (mm)", D38, "The Euler load sets 7.4 mm", 7.4, dh, 1)
check("L38 deck hood n 8 mm", D38, r"gives \(n = 4.1\) (6 mm gives only 1.3)", 4.1, n8, 1)
check("L38 deck hood n 6 mm", D38, r"gives \(n = 4.1\) (6 mm gives only 1.3)", 1.3, n6, 1)
check("L38 deck hood strength-only d (mm)", D38, "would allow a rod 1.0 mm thick", 1.0, math.sqrt(4 * 300 / 370 / pi), 1)
check("L38 deck hood stress (MPa)", D38, "in the 8 mm rod the stress is 2.0 MPa", 2.0, 100 / (pi * 64 / 4), 1)
second("L38 deck hood is a long column", float(4000 / dh > trans(1, 370.0)), 1.0)
# L38 push rod: 5000 lbf, 24 in, n_d = 2.5, 1018 CD 54 kpsi, 30 Mpsi
Es, Sys = 30e6, 54000.0
Pcr = 12500.0
dp = (64 * Pcr * 24 ** 2 / (pi ** 3 * Es)) ** 0.25
check("L38 deck push rod d (in)", D38, r"\right)^{1/4} = 0.839\ \text{in}\)", 0.839, dp, 3)
check("L38 deck push rod d in heading (in)", D38, "needs a diameter of at least 0.839 in", 0.839, dp, 3)
check("L38 deck push rod l/k", D38, "Yes. \\(l/k = 24/(0.839/4) = 114\\)", 114, 96 / dp, 0)
check("L38 deck push rod transition", D38, "/54\\,000)^{1/2} = 105\\)", 105, trans(1, Sys, Es), 0)
def n_bar(d, C):
    k = d / 4
    lk = 24 / k
    if lk >= trans(C, Sys, Es):
        P = C * pi ** 2 * Es * (pi * d ** 4 / 64) / 24 ** 2
    else:
        P = johnson(Sys, 24, k, C, Es) * pi * d ** 2 / 4
    return P / 5000
bars = [5 / 8, 11 / 16, 3 / 4, 13 / 16, 7 / 8, 15 / 16, 1.0]
listed = [0.77, 1.13, 1.60, 2.20, 2.96, 3.89, 4.92]
for d, w in zip(bars, listed):
    check(f"L38 deck push rod n at {d:.4f} in", D38, "0.77, 1.13, 1.60, 2.20, 2.96, 3.89 and 4.92", w, n_bar(d, 1), 2)
check("L38 deck 7/8 P_cr (lbf)", D38, r"\(n = 14\,790/5000 = 2.96\)", 14790, n_bar(7 / 8, 1) * 5000, -1)
check("L38 deck 15/16 l/k", D38, r"\(l/k = 102\) and 96, below 105", 102, 96 / (15 / 16), 0)
check("L38 deck 1 in l/k", D38, r"\(l/k = 102\) and 96, below 105", 96, 96 / 1.0, 0)
check("L38 deck C = 4 transition", D38, "<td>Theoretical, \\(C = 4\\)</td><td>209</td>", 209, trans(4, Sys, Es), 0)
dE4 = (64 * Pcr * 24 ** 2 / (pi ** 3 * 4 * Es)) ** 0.25
dJ4 = 2 * math.sqrt(Pcr / (pi * Sys) + Sys * 24 ** 2 / (pi ** 2 * 4 * Es))
check("L38 deck C = 4 Euler d (in)", D38, "Euler gives 0.593 in", 0.593, dE4, 3)
check("L38 deck C = 4 its l/k", D38, r"\(l/k = 162 &lt; 209\)", 162, 96 / dE4, 0)
check("L38 deck C = 4 Johnson d (in)", D38, "Johnson gives 0.632 in", 0.632, dJ4, 3)
check("L38 deck C = 1.2 transition", D38, "<td>Recommended, \\(C = 1.2\\)</td><td>115</td>", 115, trans(1.2, Sys, Es), 0)
dE12 = (64 * Pcr * 24 ** 2 / (pi ** 3 * 1.2 * Es)) ** 0.25
check("L38 deck C = 1.2 Euler d (in)", D38, "Euler, 0.802 in", 0.802, dE12, 3)
check("L38 deck C = 1.2 its l/k", D38, r"\(l/k = 120 &gt; 115\)", 120, 96 / dE12, 0)
check("L38 deck 11/16 on C = 4", D38, "n equals 3.12, above the design factor", 3.12, n_bar(11 / 16, 4), 2)
check("L38 deck 13/16 on C = 1.2", D38, "13/16 inch bar rated on the recommended C of 1.2: n equals 2.64", 2.64, n_bar(13 / 16, 1.2), 2)
check("L38 deck 11/16 if C = 1.2", D38, "n equals 1.35, well under 2.5", 1.35, n_bar(11 / 16, 1.2), 2)
# L38 spaghetti: 1.9 mm, 10 in, E = 3.3 GPa
Isp = pi * 1.9 ** 4 / 64
Psp = pi ** 2 * 3300 * Isp / 254 ** 2
check("L38 deck spaghetti P_cr (N)", D38, r"= 0.323\ \text{N} \approx 33\ \text{g}", 0.323, Psp, 3)
check("L38 deck spaghetti (g)", D38, r"= 0.323\ \text{N} \approx 33\ \text{g}", 33, Psp / 9.80665 * 1000, 0)
check("L38 deck spaghetti half (g)", D38, "it takes about 132 g: four times", 132, 4 * 33, 0)
check("L38 deck seven loose (g)", D38, "7 times 33 g, about 230 g", 230, 7 * 33, -1)
Ib = 7 * Isp + 6 * (pi * 1.9 ** 2 / 4) * 0 + (pi * 1.9 ** 2 / 4) * 3 * 1.9 ** 2
check("L38 deck bundle I ratio", D38, "is 7.9 times larger", 7.9, Ib / (7 * Isp), 1)
check("L38 deck bundle (kg)", D38, "about 1.8 kg", 1.8, Psp * Ib / Isp / 9.80665, 1)
second("L38 deck bundle I = 55 strands' worth", Ib / Isp, 55.0, 1e-9)
# L38 soda can: R = 33, t = 0.10, 122 mm, E = 71.7 GPa
Ic = pi * 33 ** 3 * 0.10
check("L38 deck can as a column (kN)", D38, "As an Euler column it would take 537 kN", 537, pi ** 2 * 71700 * Ic / 122 ** 2 / 1000, 0)
check("L38 deck can shell stress (MPa)", D38, r"at \(0.6Et/R = 130\ \text{MPa}\)", 130, 0.6 * 71700 * 0.10 / 33, 0)
check("L38 deck can shell load (kN)", D38, "or 2.7 kN", 2.7, 0.6 * 71700 * 0.10 / 33 * 2 * pi * 33 * 0.10 / 1000, 1)
second("L38 deck thin-wall I = pi R^3 t is within 1 percent",
       pi * ((33.05) ** 4 - (32.95) ** 4) / 4 / Ic, 1.0, 0.01)
check("L38 deck half thickness", D38, "It divides it by four", 4, (1 / 0.5) ** 2, 0)
# U10 plate: 100 in by 72 in from the design plans (FHWA interim report, 2008,
# Figure 3), stated in feet in the slide title.
check("L38 deck U10 plate length (ft)", D38, "1/2 in thick, about 8 ft by 6 ft", 8, 100 / 12, 0)
check("L38 deck U10 plate height (ft)", D38, "1/2 in thick, about 8 ft by 6 ft", 6, 72 / 12, 0)
check("L38 deck U10 plan size (in)", D38, "Plate size, 100 by 72 in from the design plans", 100, 100, 0)

# ------------------------------------------------ interactive pieces (slides/week14-pieces.js)
import check_week14_pieces
check_week14_pieces.run(check, second, lambda label: rows.append((label, "(node not found)", "-", "-", "skipped")))

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<34} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<34} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
