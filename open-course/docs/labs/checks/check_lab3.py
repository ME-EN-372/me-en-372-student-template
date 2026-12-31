"""Recompute every number stated in the Lab 3 handout, key and tutorial.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: the bending stress from Mc/I against 6Fl/(bh^2), the neutral-axis
shear from VQ/(Ib) against 3V/(2A), the tip deflection by integrating M/(EI)
twice, and each threshold length by bisection on the ratio it comes from.

The CalculiX values quoted in the key are held below as printed by
ccx_lab3_beams.py (CalculiX 2.21, one thread, default arguments); the checks
confirm that the key rounds them correctly and that its percentages follow
from the numbers it prints. Exits non-zero on any mismatch or any text not
found.

Run from anywhere:  python check_lab3.py
"""
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]          # the open-course folder
PAGES = {
    "lab-3.md": ROOT / "docs/weeks/week-03/lab-3.md",
    "lab-3-key.md": ROOT / "docs/weeks/week-03/lab-3-key.md",
    "tutorial index.md": ROOT / "gitbuilding/lab-03-shear-versus-bending/index.md",
    "tutorial 01": ROOT / "gitbuilding/lab-03-shear-versus-bending/"
                          "01-stage-a-your-longest-beam-the-theory-where-it-holds.md",
}
LAB, KEY, TUT, TUT1 = PAGES
rows, failures = [], 0


def find_line(page, text):
    for n, line in enumerate(PAGES[page].read_text().splitlines(), 1):
        if text in line:
            return n
    return None


def record(label, page, line, written, computed, ok):
    global failures
    failures += not ok
    rows.append((label, f"{page}:{line if line else '??'}", written, computed,
                 "ok" if ok else "MISMATCH"))


def check(label, page, text, written, computed, decimals):
    """written: the number as printed; computed: recomputed here; decimals:
    the digits printed after the point, so the tolerance is half the last
    digit."""
    line = find_line(page, text)
    tol = 0.5 * 10 ** (-decimals) + 1e-9
    ok = line is not None and abs(written - computed) <= tol
    record(label, page, line, written, round(computed, decimals + 2), ok)


def bound(label, page, text, written, computed):
    """A stated bound ("within 6 percent"): the computed value must not
    exceed the written one."""
    line = find_line(page, text)
    record(label, page, line, written, round(computed, 3),
           line is not None and computed <= written)


def second(label, value, expected, tol=1e-9):
    """A second-way check that does not depend on any page text."""
    ok = abs(value - expected) <= tol
    record(label, "(second way)", None, round(value, 6), round(expected, 6), ok)
    rows[-1] = rows[-1][:1] + ("(second way)",) + rows[-1][2:]


def bisect(f, a, b, n=200):
    """Root of f between a and b, f(a) and f(b) of opposite sign."""
    fa = f(a)
    for _ in range(n):
        m = 0.5 * (a + b)
        if (f(m) > 0) == (fa > 0):
            a, fa = m, f(m)
        else:
            b = m
    return 0.5 * (a + b)


# ------------------------------------------------------------ stated inputs
b = h = 100.0                  # mm, width and depth of the square section
F = 100.0                      # N, at the free end, in -Y
E = 200000.0                   # MPa, Ansys Structural Steel
size = 20.0                    # mm, element size in the lab


def sigma_max(l):              # MPa, H-1, top and bottom faces at the wall
    return 6 * F * l / (b * h**2)


def sigma_at(l, x):            # MPa, the formula at a section x from the wall
    return 6 * F * (l - x) / (b * h**2)


tau_max = 3 * F / (2 * b * h)  # MPa, H-2, on the neutral axis
I = b * h**3 / 12              # mm^4


def pct(model, hand):
    return 100 * (model - hand) / hand


# ------------------------------------------------------------ H-1 to H-3
for l in (50.0, 1000.0, 10000.0):
    second(f"H-1 Mc/I = 6Fl/(bh^2), l = {l:g} mm", F * l * (h / 2) / I, sigma_max(l))
Q = b * (h / 2) * (h / 4)      # first moment of the half section about the neutral axis
second("H-2 VQ/(Ib) at the neutral axis = 3V/(2A)", F * Q / (I * b), tau_max)
for l in (50.0, 500.0, 10000.0):
    second(f"H-3 tau/sigma = h/(4l), l = {l:g} mm", tau_max / sigma_max(l), h / (4 * l))

# ------------------------------------------------------------ handout and tutorial
check("Elements through the depth", LAB, "Five elements through the depth", 5, h / size, 0)
check("Elements through the depth (tutorial)", TUT, "five brick elements through the depth",
      5, h / size, 0)
check("Elements on the 10 m beam", TUT, "about 12 500 elements on the 10 m beam",
      12500, (10000 / size) * (h / size) * (b / size), 0)
check("End-face area (mm^2)", TUT1, "an area of 10 000 mm²", 10000, b * h, 0)
check("Path through the depth starts at Y (mm)", TUT1, "Y = `-50`, Z = `0`", -50, -h / 2, 0)
check("Path through the depth ends at Y (mm)", TUT1, "Y = `50`, Z = `0`", 50, h / 2, 0)
points = []
for line in PAGES[LAB].read_text().splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if line.startswith("|") and len(cells) == 2 and cells[1].isdigit():
        points.append(int(cells[1]))
check("Scoring rows add up to 10 points", LAB, "Scoring (10 points", 10, sum(points), 0)

# ------------------------------------------------------------ key: hand values
check("sigma_max per meter of length (MPa)", KEY, r"$0.6\ \text{MPa}$ per meter", 0.6,
      sigma_max(1000.0), 1)
table = [  # l (mm), the row as printed, h/l, sigma, tau, ratio and their decimals
    (50, "| 50 mm | 2 | 0.030 | 0.015 | 0.50 |", (2, 0), (0.030, 3), (0.015, 3), (0.50, 2)),
    (100, "| 100 mm | 1 | 0.060 | 0.015 | 0.25 |", (1, 0), (0.060, 3), (0.015, 3), (0.25, 2)),
    (250, "| 250 mm | 0.4 | 0.150 | 0.015 | 0.10 |", (0.4, 1), (0.150, 3), (0.015, 3), (0.10, 2)),
    (500, "| 500 mm | 0.2 | 0.300 | 0.015 | 0.050 |", (0.2, 1), (0.300, 3), (0.015, 3), (0.050, 3)),
    (1000, "| 1 m | 0.1 | 0.600 | 0.015 | 0.025 |", (0.1, 1), (0.600, 3), (0.015, 3), (0.025, 3)),
    (2000, "| 2 m | 0.05 | 1.20 | 0.015 | 0.0125 |", (0.05, 2), (1.20, 2), (0.015, 3), (0.0125, 4)),
    (5000, "| 5 m | 0.02 | 3.00 | 0.015 | 0.0050 |", (0.02, 2), (3.00, 2), (0.015, 3), (0.0050, 4)),
    (10000, "| 10 m | 0.01 | 6.00 | 0.015 | 0.0025 |", (0.01, 2), (6.00, 2), (0.015, 3), (0.0025, 4)),
]
for l, text, hl, sg, ta, ra in table:
    check(f"Table, l = {l} mm: h/l", KEY, text, hl[0], h / l, hl[1])
    check(f"Table, l = {l} mm: sigma_max (MPa)", KEY, text, sg[0], sigma_max(l), sg[1])
    check(f"Table, l = {l} mm: tau_max (MPa)", KEY, text, ta[0], tau_max, ta[1])
    check(f"Table, l = {l} mm: tau/sigma", KEY, text, ra[0], tau_max / sigma_max(l), ra[1])
check("Line 1: sigma_max, 10 m beam (MPa)", KEY, r"= 6.00\ \text{MPa}$ for the 10 m beam",
      6.00, sigma_max(10000.0), 2)
check("Line 2: tau_max (MPa)", KEY, r"= 0.015\ \text{MPa}$; $V = F$", 0.015, tau_max, 3)

# ------------------------------------------------------------ key: model readings
# CalculiX, as printed by ccx_lab3_beams.py (20 mm mesh unless "fine": 10 mm
# long and 12 through the section, run on the 500 mm beam).
ccx = {
    "sig_max": {10000: 8.1055, 2000: 1.629, 500: 0.41462, 250: 0.21301, 100: 0.090816,
                50: 0.052055},
    "sig_max_fine_500": 0.51763,
    "top_100_mid_10000": 5.956,       # top face, middle of the width, x = 100 mm
    "top_100_mid_500": 0.2408, "top_100_mid_500_fine": 0.2407,
    "path_dev": {10000: 1.0, 2000: 1.0, 500: 1.1},   # percent, 40 mm out to 60 mm short of the end
    "tau_mid": {10000: -0.01418, 2000: -0.01418, 500: -0.01418, 250: -0.01425,
                100: -0.01545, 50: -0.01439},   # mid-length, mid-depth, middle of the width
    "tau_mid_fine_500": -0.01402, "tau_side_fine_500": -0.01724,
    "tau_side_500": -0.0174, "tau_mean_fine_500": -0.01507,
    "tau_min_10000": -1.593, "tau_pos_10000": 0.947,
    "tau_min_500": -0.08567, "tau_pos_500": 0.0337,
    "tau_min_500_fine": -0.1133, "tau_pos_500_fine": 0.0365,
    "tip_10000": 19.99,
}
row = "| 5.94 MPa | not recorded | 5.96 MPa (0.3 percent high) |"
check("Hand stress 100 mm from the wall, 10 m (MPa)", KEY, row, 5.94, sigma_at(10000, 100), 2)
check("CalculiX there, middle of the width (MPa)", KEY, row, 5.96, ccx["top_100_mid_10000"], 2)
check("  percent high", KEY, row, 0.3, pct(5.96, 5.94), 1)
row = "| 6.00 MPa | not recorded | 8.11 MPa (35 percent high)"
check("CalculiX largest bending stress, 10 m (MPa)", KEY, row, 8.11, ccx["sig_max"][10000], 2)
check("  percent high", KEY, row, 35, pct(8.11, 6.00), 0)
row = "| 0.030 MPa | not recorded | 0.0521 MPa (74 percent high)"
check("CalculiX largest bending stress, 50 mm (MPa)", KEY, row, 0.0521, ccx["sig_max"][50], 4)
check("  percent high", KEY, row, 74, pct(0.0521, 0.030), 0)
row = "| 0.015 MPa | about 0.015 MPa | 0.0140 MPa (7 percent low) |"
check("CalculiX mid-depth shear, 500 mm to 10 m (MPa)", KEY, row, 0.0140,
      -ccx["tau_mid_fine_500"], 4)
check("  percent low", KEY, row, 7, -pct(0.0140, 0.015), 0)
row = "| 0.015 MPa | not recorded | 0.0172 MPa (15 percent high) |"
check("CalculiX mid-depth shear on a side face (MPa)", KEY, row, 0.0172,
      -ccx["tau_side_fine_500"], 4)
check("  percent high", KEY, row, 15, pct(0.0172, 0.015), 0)
row = "| 0.015 MPa | not recorded | 0.0144 MPa (4 percent low) |"
check("CalculiX mid-depth shear, 50 mm (MPa)", KEY, row, 0.0144, -ccx["tau_mid"][50], 4)
check("  percent low", KEY, row, 4, -pct(0.0144, 0.015), 0)
row = "-1.59 and +0.95 MPa, on the fixed face"
check("CalculiX most negative shear, 10 m (MPa)", KEY, row, -1.59, ccx["tau_min_10000"], 2)
check("CalculiX most positive shear, 10 m (MPa)", KEY, row, 0.95, ccx["tau_pos_10000"], 2)
row = "| 20.0 mm | about 20 mm | 19.99 mm |"
defl = F * 10000.0**3 / (3 * E * I)
check("Tip deflection, 10 m (mm)", KEY, row, 20.0, defl, 1)
check("CalculiX tip deflection, 10 m (mm)", KEY, row, 19.99, ccx["tip_10000"], 2)
x = np.linspace(0.0, 10000.0, 200001)            # integrate v'' = M/(EI) twice from the wall
curv = F * (10000.0 - x) / (E * I)
slope = np.concatenate(([0.0], np.cumsum((curv[1:] + curv[:-1]) / 2 * np.diff(x))))
v = np.concatenate(([0.0], np.cumsum((slope[1:] + slope[:-1]) / 2 * np.diff(x))))
second("Tip deflection by integrating M/(EI) twice (mm)", v[-1], defl, 1e-4)

check("Refinement: largest stress, 20 mm mesh (MPa)", KEY, "from 0.415 to 0.518 MPa", 0.415,
      ccx["sig_max"][500], 3)
check("Refinement: largest stress, halved (MPa)", KEY, "from 0.415 to 0.518 MPa", 0.518,
      ccx["sig_max_fine_500"], 3)
check("  first percent above the formula", KEY, "(38 to 73 percent above the formula)", 38,
      pct(0.415, sigma_max(500)), 0)
check("  second percent above the formula", KEY, "(38 to 73 percent above the formula)", 73,
      pct(0.518, sigma_max(500)), 0)
row = "reading 100 mm from the wall stays at 0.241 MPa, against the formula's 0.240."
check("Refinement: top face 100 mm out, 20 mm mesh (MPa)", KEY, row, 0.241,
      ccx["top_100_mid_500"], 3)
check("Refinement: top face 100 mm out, halved (MPa)", KEY, row, 0.241,
      ccx["top_100_mid_500_fine"], 3)
check("Refinement: the formula there (MPa)", KEY, row, 0.240, sigma_at(500, 100), 3)
row = "mesh they are 0.0142 and 0.0174 MPa)."
check("Mid-depth shear, middle of the width, 20 mm mesh (MPa)", KEY, row,
      0.0142, -ccx["tau_mid"][500], 4)
check("Mid-depth shear, side face, 20 mm mesh (MPa)", KEY, row, 0.0174, -ccx["tau_side_500"], 4)
second("H-2 is the width average: CalculiX mean on the fine mesh (MPa)",
       round(-ccx["tau_mean_fine_500"], 3), tau_max, 1e-9)

# ------------------------------------------------------------ key: the decision
for p_, l_text, decimals in ((0.05, "$l > 5h$, 500 mm here", 0),
                             (0.10, "10 percent gives $2.5h$, 250 mm", 0)):
    l_star = h / (4 * p_)
    check(f"{p_:.0%} threshold: l (mm)", KEY, l_text, 500 if p_ == 0.05 else 250, l_star, decimals)
    check(f"{p_:.0%} threshold: l / h", KEY, l_text, 5 if p_ == 0.05 else 2.5, l_star / h, 1)
    second(f"{p_:.0%} threshold by bisection (mm)",
           bisect(lambda l: tau_max / sigma_max(l) - p_, 1.0, 1e5), l_star, 1e-6)
check("5 percent threshold: h/l", KEY, "$h/(4l)$ under 5 percent, so $h/l$ under 0.2", 0.2,
      4 * 0.05, 1)
check("H-3's threshold in meters", KEY, "rather than H-3's 0.5 m", 0.5, 5 * h / 1000, 1)


def vm_face_over_axis(l):
    """Largest von Mises stress through the depth over its value on the faces,
    sigma = sigma_max s and tau = tau_max (1 - s^2), s from 0 to 1."""
    s = np.linspace(0.0, 1.0, 20001)
    r = tau_max / sigma_max(l)
    return np.sqrt(s**2 + 3 * r**2 * (1 - s**2) ** 2).max()


def tresca_face_over_axis(l):
    s = np.linspace(0.0, 1.0, 20001)
    r = tau_max / sigma_max(l)
    return np.sqrt(s**2 / 4 + r**2 * (1 - s**2) ** 2).max() / 0.5


check("Maximum shear stress theory: l (mm)", KEY, "so $l < h/2$, 50 mm", 50, h / 2, 0)
check("Distortion energy: l (mm)", KEY, r"so $l < (\sqrt{3}/4)h$, about 43 mm", 43,
      math.sqrt(3) / 4 * h, 0)
second("Distortion energy by bisection on the depth scan (mm)",
       bisect(lambda l: vm_face_over_axis(l) - 1 - 1e-12, 10.0, 200.0), math.sqrt(3) / 4 * h, 1e-3)
second("Maximum shear stress by bisection on the depth scan (mm)",
       bisect(lambda l: tresca_face_over_axis(l) - 1 - 1e-12, 10.0, 200.0), h / 2, 1e-3)
second("No point inside the depth beats the faces, l = 100 mm (von Mises)",
       vm_face_over_axis(100.0), 1.0, 1e-12)

bound("Top-face path within about 1 percent", KEY,
      "formula within about 1 percent from 40 mm out to 60 mm short of the loaded", 1,
      round(max(ccx["path_dev"].values())))
second("The 1 percent zone starts within half a depth (40 mm <= h/2)", min(40.0, h / 2), 40.0)

# ------------------------------------------------------------ key: the class plot
dev = max(abs(pct(-t, tau_max)) for t in ccx["tau_mid"].values())
bound("Shear points within 6 percent of tau_max", KEY,
      "within 6 percent of 0.015 MPa", 6, dev)
over = [pct(s, sigma_max(l)) for l, s in ccx["sig_max"].items()]
check("Bending points: smallest percent above H-1", KEY, "sit 35 to 74 percent above the H-1 line",
      35, min(over), 0)
check("Bending points: largest percent above H-1", KEY, "sit 35 to 74 percent above the H-1 line",
      74, max(over), 0)
check("Table 35 percent from the unrounded CalculiX value", KEY, "(35 percent high)", 35,
      pct(ccx["sig_max"][10000], sigma_max(10000)), 0)


def plotted_ratio(l, log=True):
    """Shear point over bending point for a beam of length l (mm), with the
    workbook's bending point = H-1 times (1 + the CalculiX overshoot),
    interpolated between the 250 mm and 500 mm beams."""
    a, c = 250.0, 500.0
    t = (math.log(l / a) / math.log(c / a)) if log else (l - a) / (c - a)
    p_a, p_c = pct(ccx["sig_max"][250], sigma_max(250)), pct(ccx["sig_max"][500], sigma_max(500))
    over_l = p_a + t * (p_c - p_a)
    return -ccx["tau_mid"][500] / (sigma_max(l) * (1 + over_l / 100))


l_plot = bisect(lambda l: plotted_ratio(l) - 0.05, 250.0, 500.0) / 1000
check("5 percent read off the class points (m)", KEY, "near 0.34 m rather than", 0.34, l_plot, 2)
second("  the same, interpolating in l instead of log l (m)",
       round(bisect(lambda l: plotted_ratio(l, log=False) - 0.05, 250.0, 500.0) / 1000, 2), 0.34)

# ------------------------------------------------------------ key: common errors
check("Shear Maximum on the fixed face, 10 m (MPa)", KEY, "+0.95 and -1.59 MPa on the 10 m beam",
      0.95, ccx["tau_pos_10000"], 2)
check("Shear Minimum on the fixed face, 10 m (MPa)", KEY, "+0.95 and -1.59 MPa on the 10 m beam",
      -1.59, ccx["tau_min_10000"], 2)
second("Both grow when the elements are halved (500 mm)",
       float(abs(ccx["tau_min_500_fine"]) > abs(ccx["tau_min_500"])
             and ccx["tau_pos_500_fine"] > ccx["tau_pos_500"]), 1.0)
wrong = 6 * F * 10000.0 / (0.1 * 0.1**2) / 1e6          # l in mm, b and h in m, result in MPa
check("Units error: factor", KEY, "factor of a thousand", 1000, wrong / sigma_max(10000.0), 0)
second("c = h instead of h/2 doubles it", (F * 1000 * h / I) / sigma_max(1000.0), 2.0)
check("Force along the length: uniform stress (MPa)", KEY, "0.01 MPa normal stress and no shear",
      0.01, F / (b * h), 2)
check("1 m beam, 100 mm from the wall (MPa)", KEY, "formula gives 0.54 MPa, 10 percent below",
      0.54, sigma_at(1000, 100), 2)
check("  percent below sigma_max", KEY, "formula gives 0.54 MPa, 10 percent below", 10,
      -pct(sigma_at(1000, 100), sigma_max(1000)), 0)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<22} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<22} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
