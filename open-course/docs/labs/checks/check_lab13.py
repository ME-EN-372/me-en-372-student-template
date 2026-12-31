"""Recompute every number stated in the Lab 13 handout and key, and compare it
with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Results are also checked a second way: the
section by subtraction (an outer square less two cut-outs) and by numerical
integration, the buckling loads by a finite-difference solution of the beam
equation, the bowed beam by solving its equation directly, and the geometry
against the start file. The CalculiX values are the ones
ccx_lab13_buckling.py prints; with --ccx this script runs it and compares.
Exits non-zero on any mismatch or any text not found.

Run from anywhere:  python check_lab13.py          (a second or two)
                    python check_lab13.py --ccx    (adds the CalculiX run, about 2 minutes)
"""
import math
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WEEK = HERE.parents[1] / "weeks" / "week-13"
REPO = HERE.parents[3]
LAB, KEY = "lab-13.md", "lab-13-key.md"
rows, failures = [], 0


def find_line(page, text):
    for n, line in enumerate((WEEK / page).read_text().splitlines(), 1):
        if text in line:
            return n
    return None


def check(label, page, text, written, computed, decimals):
    """written: the number as printed; computed: recomputed here; decimals:
    the digits printed after the point, so the tolerance is half the last
    digit (negative decimals for a number rounded to tens or hundreds)."""
    global failures
    line = find_line(page, text)
    tol = 0.5 * 10 ** (-decimals) + 1e-9
    ok = line is not None and abs(written - computed) <= tol
    failures += not ok
    rows.append((label, f"{page}:{line if line else '??'}", written,
                 round(computed, max(decimals, 0) + 2), "ok" if ok else "MISMATCH"))


def text(label, page, fragment):
    """A statement with no number to recompute (an input, a claim checked
    elsewhere in this script): it must still be on the page as written."""
    global failures
    line = find_line(page, fragment)
    failures += line is None
    rows.append((label, f"{page}:{line if line else '??'}", "", "", "ok" if line else "NOT FOUND"))


def second(label, value, expected, tol):
    """A second-way check that does not depend on any page text."""
    global failures
    ok = abs(value - expected) <= tol
    failures += not ok
    rows.append((label, "(second way)", round(value, 6), round(expected, 6),
                 "ok" if ok else "MISMATCH"))


def pct(a, b):
    return 100 * (a - b) / b


# ------------------------------------------------------------------ inputs
B, H, T, L = 20.0, 20.0, 2.0, 1000.0        # mm; flanges and web are both T thick
E, SY, F = 200_000.0, 250.0, 1.0            # MPa, MPa, N
A0 = 2.0                                    # mm, bow of the optional part
text("Handout: geometry", LAB, "a steel I-beam $l = 1000$ mm long, 20 mm wide and 20 mm deep, with flanges and")
text("Handout: material", LAB, "$\\nu = 0.3$ and a yield strength $S_y = 250$ MPa.")
text("Handout: 1 N force", LAB, "4. **Apply a 1 N force on the loaded end face, pushing along the beam ($z$")
text("Handout: loaded end at z = 1000 mm", LAB, "$z = 1000$ mm, hold $x$ and $y$ and leave $z$ and all three rotations free;")
text("Handout: 2 mm bow", LAB, "is the same beam with a 2 mm bow at mid-length in the $x$ direction. Loaded in")
text("Key: geometry", KEY, "For [Lab 13](lab-13.md). Model: steel I-beam, $l = 1000$ mm long, 20 mm wide")
text("Key: material", KEY, "Steel, $E = 200$ GPa, $\\nu = 0.3$, $S_y = 250$ MPa; a 1 N compressive force on")
scores = [int(m) for m in re.findall(r"\| (\d) \|$", (WEEK / LAB).read_text(), re.M)]
second("Handout: the scoring rows add to 10 points", sum(scores), 10, 0)

# --------------------------------------------------------------- the section
hw = H - 2 * T                               # clear web height, 16 mm
yf = (H - T) / 2                             # flange centroid from the x axis, 9 mm
A = 2 * B * T + hw * T
Iy_fl, Iy_web = 2 * T * B**3 / 12, hw * T**3 / 12
Ix_fl, Ix_web = 2 * (B * T**3 / 12 + B * T * yf**2), T * hw**3 / 12
Iy, Ix = Iy_fl + Iy_web, Ix_fl + Ix_web
k = math.sqrt(Iy / A)
check("H-1 area (mm^2)", KEY, r"$A = 2(20)(2) + (16)(2) = 112\ \text{mm}^2$", 112, A, 0)
check("H-1 I_y, flanges (mm^4)", KEY, r"= 2666.7 + 10.7 = 2677\ \text{mm}^4$", 2666.7, Iy_fl, 1)
check("H-1 I_y, web (mm^4)", KEY, r"= 2666.7 + 10.7 = 2677\ \text{mm}^4$", 10.7, Iy_web, 1)
check("H-1 I_y (mm^4)", KEY, r"= 2666.7 + 10.7 = 2677\ \text{mm}^4$", 2677, Iy, 0)
check("H-1 I_x, flanges (mm^4)", KEY, r"= 6506.7 + 682.7 = 7189\ \text{mm}^4$", 6506.7, Ix_fl, 1)
check("H-1 I_x, web (mm^4)", KEY, r"= 6506.7 + 682.7 = 7189\ \text{mm}^4$", 682.7, Ix_web, 1)
check("H-1 I_x (mm^4)", KEY, r"= 6506.7 + 682.7 = 7189\ \text{mm}^4$", 7189, Ix, 0)
check("H-1 k (mm)", KEY, r"= 4.89\ \text{mm}$ and $l/k = 204.5$.", 4.89, k, 2)
check("H-1 l/k", KEY, r"= 4.89\ \text{mm}$ and $l/k = 204.5$.", 204.5, L / k, 1)
check("H-2 I_x / I_y", KEY, "$I_x/I_y = 2.685$. Two half-waves", 2.685, Ix / Iy, 3)
check("Figure 1: I_y is 2.7 times smaller", KEY, "$x$ uses only their 20 mm width, so $I_y$ is 2.7 times smaller.", 2.7, Ix / Iy, 1)
text("Key: flange centroids at 9 mm", KEY, "1. Flanges 20 × 2 mm with their centroids at $y = \\pm 9$ mm, web 2 × 16 mm:")
second("I_x as a 20 mm square less two cut-outs (mm^4)", B * H**3 / 12 - 2 * ((B - T) / 2) * hw**3 / 12, Ix, 1e-9)
second("I_y as a 20 mm square less two cut-outs (mm^4)",
       H * B**3 / 12 - 2 * (hw * ((B - T) / 2) ** 3 / 12 + hw * (B - T) / 2 * ((B + T) / 4) ** 2), Iy, 1e-9)
# numerical integration over a fine grid of the section
n = 2000
xs = (np.arange(n) + 0.5) * B / n - B / 2
ys = (np.arange(n) + 0.5) * H / n - H / 2
X, Y = np.meshgrid(xs, ys)
inside = (np.abs(Y) >= H / 2 - T) | (np.abs(X) <= T / 2)
dA = (B / n) * (H / n)
second("A by numerical integration (mm^2)", inside.sum() * dA, A, 0.05)
second("I_y by numerical integration (mm^4)", (X**2 * inside).sum() * dA, Iy, 0.5)
second("I_x by numerical integration (mm^4)", (Y**2 * inside).sum() * dA, Ix, 0.5)

# the start file: its corner coordinates give the same section
step = REPO / "labs" / "geometry" / "lab13-ibeam-straight.step"
if step.exists():
    pts = [tuple(float(v) for v in m.group(1).split(","))
           for m in re.finditer(r"CARTESIAN_POINT\('[^']*',\(([^)]*)\)\)", step.read_text())]
    pts = np.array([p for p in pts if len(p) == 3])
    second("Start file: width along x (mm)", pts[:, 0].max() - pts[:, 0].min(), B, 1e-6)
    second("Start file: depth along y (mm)", pts[:, 1].max() - pts[:, 1].min(), H, 1e-6)
    second("Start file: length along z (mm)", pts[:, 2].max() - pts[:, 2].min(), L, 1e-6)
    xu = sorted(set(np.round(pts[:, 0], 6)))
    yu = sorted(set(np.round(pts[:, 1], 6)))
    second("Start file: web thickness, x = -1 to 1 (mm)", xu[-2] - xu[1] if len(xu) == 5 else xu[-1], T, 1e-6)
    second("Start file: flange thickness, y = 8 to 10 (mm)", yu[-1] - yu[-2] if len(yu) == 5 else 0, T, 1e-6)
else:
    print(f"(start file not found at {step}; geometry checks skipped)")

# ------------------------------------------------------- Euler and its limit
Pe = math.pi**2 * E * Iy / L**2               # C = 1
P_strong = math.pi**2 * E * Ix / L**2
P_two = 4 * Pe
P_ff = Pe / 4                                 # C = 1/4
C_fp = None
lo, hi = 4.0, 4.6                             # first root of tan(x) = x, fixed-pinned
for _ in range(80):
    mid = 0.5 * (lo + hi)
    lo, hi = (mid, hi) if math.tan(mid) - mid < 0 else (lo, mid)
C_fp = (lo / math.pi) ** 2
P_fp = C_fp * Pe
check("H-2 P_cr pinned (N)", KEY, r"{(1000\ \text{mm})^2} = 5285\ \text{N}$.", 5285, Pe, 0)
check("H-2 P_cr strong axis (N)", KEY, "load at which it would bend in $y$ is 14 191 N, larger by", 14191, P_strong, 0)
# The strong-axis mode sits at the transition slenderness (key, hand value 4)
kx = math.sqrt(Ix / A)
r_x = L / kx
sig_x = P_strong / A
johnson = SY - (SY / (2 * math.pi)) ** 2 * r_x ** 2 / E
euler_x = math.pi ** 2 * E / r_x ** 2
check("H-4 note: k_x (mm)", KEY, r"$k_x = \sqrt{I_x/A} = 8.01$ mm", 8.01, kx, 2)
check("H-4 note: l/k_x", KEY, "$l/k_x = 124.8$, just under 125.7", 124.8, r_x, 1)
check("H-4 note: stress of the strong-axis load (MPa)", KEY, r"$14\,191/112 = 126.7$ MPa, just", 126.7, sig_x, 1)
check("H-4 note: Johnson (MPa)", KEY, "126.68 MPa against Euler's 126.71 MPa", 126.68, johnson, 2)
check("H-4 note: Euler (MPa)", KEY, "126.68 MPa against Euler's 126.71 MPa", 126.71, euler_x, 2)
check("H-4 note: apart (percent)", KEY, "0.02 percent apart", 0.02, 100 * (euler_x - johnson) / johnson, 2)
check("H-2 two half-waves (N)", KEY, r"long: $4(5285) = 21\,139$ N.", 21139, P_two, 0)
check("H-3 P_cr fixed-free (N)", KEY, "Fixed-free, $C = 1/4$: $P_\\text{cr} = 5285/4 = 1321$ N. The ratio is", 1321, P_ff, 0)
check("H-4 (l/k)_1 pinned", KEY, "/250\\right]^{1/2} = 125.7$ pinned and", 125.7,
      math.sqrt(2 * math.pi**2 * 1 * E / SY), 1)
check("H-4 (l/k)_1 fixed-free", KEY, "/250\\right]^{1/2} = 62.8$ fixed-free, both", 62.8,
      math.sqrt(2 * math.pi**2 * 0.25 * E / SY), 1)
check("H-4 critical stress pinned (MPa)", KEY, "$5285/112 = 47.2$ MPa pinned and 11.8 MPa fixed-free, both below", 47.2, Pe / A, 1)
check("H-4 critical stress fixed-free (MPa)", KEY, "$5285/112 = 47.2$ MPa pinned and 11.8 MPa fixed-free, both below", 11.8, P_ff / A, 1)
check("H-4 S_y / 2 (MPa)", KEY, "$S_y/2 = 125$ MPa. Euler's formula applies to both.", 125, SY / 2, 0)
check("Figure 1: 47.2 MPa", KEY, "critical stress, 47.2 MPa, is 19 percent of $S_y$. A stronger steel buckles", 47.2, Pe / A, 1)
check("Figure 1: 19 percent of S_y", KEY, "critical stress, 47.2 MPa, is 19 percent of $S_y$. A stronger steel buckles", 19, 100 * Pe / A / SY, 0)
check("Error: fixed-pinned load (N)", KEY, "that is fixed at one end and pinned at the other, about 10 800 N, 2.05 times", 10800, P_fp, -2)
check("Error: fixed-pinned over pinned", KEY, "that is fixed at one end and pinned at the other, about 10 800 N, 2.05 times", 2.05, C_fp, 2)
check("Error: the ratio is about 2", KEY, "the pinned load. The ratio, about 2 instead of 0.25, shows it.", 2, P_fp / Pe, 0)
check("Error: mode 2 load (N)", KEY, "14 100 N or 14 191 N. The beam does not wait for the stiffer direction.", 14191, P_strong, 0)
check("Error: E in pascals, a million times too large", KEY, "million times too large or a thousand times too small. The hand value",
      1e6, (E * 1e6) / E, 0)
check("Error: E in GPa, a thousand times too small", KEY, "million times too large or a thousand times too small. The hand value",
      1e3, E / (E / 1e3), 0)
second("(l/k)_1 gives an Euler stress of S_y/2 (MPa)",
       math.pi**2 * E / (math.sqrt(2 * math.pi**2 * E / SY)) ** 2, SY / 2, 1e-9)
second("Euler stress from l/k equals P_cr / A (MPa)", math.pi**2 * E / (L / k) ** 2, Pe / A, 1e-9)


def fd_buckling(n, bc):
    """Smallest buckling load of EI w'' + P w = 0 by finite differences on n
    intervals: bc 'pinned' (w = 0 at both ends) or 'fixed-free' written for
    u = delta - w (u' = 0 at the fixed end, u = 0 at the free end)."""
    h = L / n
    if bc == "pinned":
        m = n - 1
        D = (np.diag(-2 * np.ones(m)) + np.diag(np.ones(m - 1), 1) + np.diag(np.ones(m - 1), -1)) / h**2
    else:
        m = n                                  # unknowns u_0 .. u_{n-1}; u_n = 0
        D = (np.diag(-2 * np.ones(m)) + np.diag(np.ones(m - 1), 1) + np.diag(np.ones(m - 1), -1)) / h**2
        D[0, 1] = 2 / h**2                     # ghost node: u_{-1} = u_1
    lam = np.sort(np.linalg.eigvalsh(-D) if bc == "pinned" else np.real(np.linalg.eigvals(-D)))
    return E * Iy * lam[0]


def fd_fixed_pinned(n):
    """Smallest P of EI w'''' + P w'' = 0, fixed at z = 0 and pinned at z = l,
    by finite differences with ghost nodes (w_-1 = w_1; w_n+1 = -w_n-1)."""
    h = L / n
    m = n - 1                                  # interior unknowns w_1 .. w_n-1
    D2 = (np.diag(-2 * np.ones(m)) + np.diag(np.ones(m - 1), 1) + np.diag(np.ones(m - 1), -1)) / h**2
    D4 = (np.diag(6 * np.ones(m)) + np.diag(-4 * np.ones(m - 1), 1) + np.diag(-4 * np.ones(m - 1), -1)
          + np.diag(np.ones(m - 2), 2) + np.diag(np.ones(m - 2), -2)) / h**4
    D4[0, 0] += 1 / h**4                       # fixed: w_-1 = w_1
    D4[-1, -1] -= 1 / h**4                     # pinned: w_n+1 = -w_n-1
    lam = np.linalg.eigvals(np.linalg.solve(-D2, D4))
    lam = np.sort(np.real(lam[np.abs(np.imag(lam)) < 1e-9]))
    return E * Iy * lam[lam > 0][0]


second("P_cr pinned by finite differences (N)", fd_buckling(2000, "pinned"), Pe, 0.5)
second("P_cr fixed-free by finite differences (N)", fd_buckling(2000, "fixed-free"), P_ff, 0.5)
second("P_cr fixed-pinned by finite differences (N)", fd_fixed_pinned(400), P_fp, 0.002 * P_fp)
second("Fixed-free over pinned, by finite differences",
       fd_buckling(2000, "fixed-free") / fd_buckling(2000, "pinned"), 0.25, 1e-4)

# ------------------------------------------- CalculiX and the Fall 2026 walkthrough
# Printed by ccx_lab13_buckling.py: the 4 mm mesh with 20 modes, and the
# mode-1 mesh study (--study). Loads in N.
CCX_PINNED = [5268.831, 14083.5, 20999.8, 46973.1, 55329.2, 82822.2, 120879.4, 128039.3, 139563.3]
CCX_FF = 1321.687
CCX_STUDY_PP = {"8 mm": 5267.890, "4 mm": 5268.831, "2 mm": 5268.231, "finer section": 5269.147}
CCX_STUDY_FF = {"8 mm": 1321.355, "4 mm": 1321.687, "2 mm": 1321.351, "finer section": 1321.702}
CCX_FIRST_TWIST = 9                          # the first mode in which the section twists
CCX_ELEMENTS, CCX_NODES = 4500, 32843
ANSYS = 5280.0                               # walkthrough video, mode 1, both ends pinned

check("Key: 1321 N in the Fixed Support error", KEY, "near 1321 N appears.", 1321, P_ff, 0)
check("Table: Ansys mode 1 (N)", KEY, "| 5285 N | about 5280 N (0.1 percent low) | 5269 N (0.3 percent low) |", 5280, ANSYS, 0)
check("Table: Ansys 0.1 percent low", KEY, "| 5285 N | about 5280 N (0.1 percent low) |", -0.1, pct(ANSYS, Pe), 1)
check("Table: hand pinned (N)", KEY, "| Pinned, mode 1: one half-wave, moves in $x$ | 5285 N |", 5285, Pe, 0)
check("Table: CalculiX mode 1 (N)", KEY, "| 5269 N (0.3 percent low) |", 5269, CCX_PINNED[0], 0)
check("Table: CalculiX mode 1, 0.3 percent low", KEY, "| 5269 N (0.3 percent low) |", -0.3, pct(CCX_PINNED[0], Pe), 1)
check("Table: hand strong axis (N)", KEY, "(mode 2) | 14 191 N | | 14 084 N (0.8 percent low) |", 14191, P_strong, 0)
check("Table: CalculiX mode 2 (N)", KEY, "(mode 2) | 14 191 N | | 14 084 N (0.8 percent low) |", 14084, CCX_PINNED[1], 0)
check("Table: CalculiX mode 2, 0.8 percent low", KEY, "| 14 084 N (0.8 percent low) |", -0.8, pct(CCX_PINNED[1], P_strong), 1)
check("Table: hand two half-waves (N)", KEY, "(mode 3) | 21 139 N | | 21 000 N (0.7 percent low) |", 21139, P_two, 0)
check("Table: CalculiX mode 3 (N)", KEY, "(mode 3) | 21 139 N | | 21 000 N (0.7 percent low) |", 21000, CCX_PINNED[2], 0)
check("Table: CalculiX mode 3, 0.7 percent low", KEY, "| 21 000 N (0.7 percent low) |", -0.7, pct(CCX_PINNED[2], P_two), 1)
check("Table: hand fixed-free (N)", KEY, "| Fixed-free, mode 1 | 1321 N |", 1321, P_ff, 0)
check("Table: CalculiX fixed-free (N)", KEY, "| 1322 N (0.04 percent high) |", 1322, CCX_FF, 0)
check("Table: CalculiX fixed-free, 0.04 percent high", KEY, "| 1322 N (0.04 percent high) |", 0.04, pct(CCX_FF, P_ff), 2)
check("Table: hand ratio", KEY, "| Fixed-free load over pinned load | 0.250 | about 0.25 | 0.251 |", 0.250, P_ff / Pe, 3)
check("Table: CalculiX ratio", KEY, "| Fixed-free load over pinned load | 0.250 | about 0.25 | 0.251 |", 0.251, CCX_FF / CCX_PINNED[0], 3)
check("CalculiX mesh: elements", KEY, "(C3D20R), 4 mm long and one through each wall: 4500 elements and 32 843 nodes.", 4500, CCX_ELEMENTS, 0)
check("CalculiX mesh: nodes", KEY, "(C3D20R), 4 mm long and one through each wall: 4500 elements and 32 843 nodes.", 32843, CCX_NODES, 0)
for i, key in enumerate(["8 mm", "4 mm", "2 mm", "finer section"]):
    printed = [5268, 5269, 5268, 5269][i]
    check(f"Mesh study pinned, {key} (N)", KEY, "split twice as finely, mode 1 is 5268, 5269, 5268 and 5269 N pinned, and",
          printed, CCX_STUDY_PP[key], 0)
    printed = [1321.4, 1321.7, 1321.4, 1321.7][i]
    check(f"Mesh study fixed-free, {key} (N)", KEY, "1321.4, 1321.7, 1321.4 and 1321.7 N fixed-free.", printed, CCX_STUDY_FF[key], 1)
spread = max(max(abs(pct(v, CCX_STUDY_PP["4 mm"])) for v in list(CCX_STUDY_PP.values())[:3]),
             max(abs(pct(v, CCX_STUDY_FF["4 mm"])) for v in list(CCX_STUDY_FF.values())[:3]))
second("Mesh study: 8, 4 and 2 mm within 0.03 percent of 4 mm", min(spread, 0.03), spread, 1e-12)
text("Key: 0.03 percent or less", KEY, "row. In CalculiX, mode 1 changes by 0.03 percent or less between 8 mm, 4 mm")
check("Walkthrough against CalculiX, 0.2 percent", KEY, "0.2 percent; the two programs make the pin differently (a Remote Displacement,",
      0.2, pct(ANSYS, CCX_PINNED[0]), 1)
text("Key: 5280 N and 5269 N", KEY, "longest wave of all. The walkthrough's 5280 N and CalculiX's 5269 N differ by")
check("Decision: mode 2 over mode 1 in CalculiX", KEY, "Mode 2 is one half-wave moving in $y$, at 2.67 times mode 1 in CalculiX", 2.67,
      CCX_PINNED[1] / CCX_PINNED[0], 2)
check("Decision: I_x / I_y", KEY, "against $I_x/I_y = 2.685$; mode 3 is two half-waves in $x$, at 3.99 times", 2.685, Ix / Iy, 3)
check("Decision: mode 3 over mode 1 in CalculiX", KEY, "against $I_x/I_y = 2.685$; mode 3 is two half-waves in $x$, at 3.99 times", 3.99,
      CCX_PINNED[2] / CCX_PINNED[0], 2)
check("Decision: first twisting mode (kN)", KEY, "140 kN, is the first in which the section twists about the beam's axis. Full",
      140, CCX_PINNED[CCX_FIRST_TWIST - 1] / 1000, 0)
text("Decision: mode 9 is the first twisting mode", KEY, "against 4. In CalculiX, modes 1 to 8 all bend the whole beam; mode 9, at about")
second("Within 1 percent: CalculiX mode 1 against Euler (percent)", abs(pct(CCX_PINNED[0], Pe)) < 1, True, 0)
second("Within 1 percent: CalculiX mode 2 / mode 1 against I_x / I_y (percent)",
       abs(pct(CCX_PINNED[1] / CCX_PINNED[0], Ix / Iy)) < 1, True, 0)
second("Within 1 percent: CalculiX fixed-free / pinned against 0.25 (percent)",
       abs(pct(CCX_FF / CCX_PINNED[0], 0.25)) < 1, True, 0)
text("Key: any load within 2 percent", KEY, "in Table 1 within 2 percent of its hand value is right; mode 1 lands within")
text("Key: mode 1 within 1 percent in both programs", KEY, "1 percent of 5285 N in both programs.")
second("Within 1 percent: Ansys walkthrough mode 1 against Euler (percent)", abs(pct(5280, Pe)) < 1, True, 0)

# ------------------------------------------------------ the optional bowed beam
def delta(P):
    r = P / Pe
    return A0 * r / (1 - r)


check("Bow: 0.47 mm at 1000 N", KEY, "{1 - P/P_\\text{cr}}$: 0.47 mm at 1000 N,", 0.47, delta(1000), 2)
check("Bow: 2.63 mm at 3000 N", KEY, "2.63 mm at 3000 N and 11.5 mm at 4500 N with $P_\\text{cr} = 5285$ N. It", 2.63, delta(3000), 2)
check("Bow: 11.5 mm at 4500 N", KEY, "2.63 mm at 3000 N and 11.5 mm at 4500 N with $P_\\text{cr} = 5285$ N. It", 11.5, delta(4500), 1)
check("Bow: 10 mm at P/P_cr = 5/6", KEY, "passes 10 mm at $P/P_\\text{cr} = 5/6$, about 4400 N, and grows without limit as",
      5 / 6, 10 / (10 + A0), 4)
check("Bow: about 4400 N", KEY, "passes 10 mm at $P/P_\\text{cr} = 5/6$, about 4400 N, and grows without limit as",
      4400, Pe * 10 / (10 + A0), -2)


def bowed_fd(P, n=2000):
    """Added mid-length deflection of a pinned beam with a half-sine bow, from
    EI (w - w0)'' + P w = 0 by finite differences."""
    h = L / n
    z = np.arange(1, n) * h
    w0 = A0 * np.sin(np.pi * z / L)
    m = n - 1
    D = (np.diag(-2 * np.ones(m)) + np.diag(np.ones(m - 1), 1) + np.diag(np.ones(m - 1), -1)) / h**2
    w = np.linalg.solve(E * Iy * D + P * np.eye(m), E * Iy * D @ w0)
    return w[m // 2] - w0[m // 2]


for P in (1000, 3000, 4500):
    second(f"Bow at {P} N by finite differences (mm)", bowed_fd(P), delta(P), 0.002 * delta(P))

# printed by ccx_lab13_buckling.py --bowed: added deflection at mid-length (mm)
# with large deflection on, and the load at 10 mm read with a straight line
# between the 250 N increments
CCX_BOWED = {1000: 0.4671, 3000: 2.6312, 4250: 8.2541, 4500: 11.5370}
CCX_BOWED_P10 = 4250 + 250 * (10 - CCX_BOWED[4250]) / (CCX_BOWED[4500] - CCX_BOWED[4250])
check("Bow: CalculiX at 1000 N, same digits (mm)", KEY, "{1 - P/P_\\text{cr}}$: 0.47 mm at 1000 N,", 0.47, CCX_BOWED[1000], 2)
check("Bow: CalculiX at 3000 N, same digits (mm)", KEY, "2.63 mm at 3000 N and 11.5 mm at 4500 N", 2.63, CCX_BOWED[3000], 2)
check("Bow: CalculiX at 4500 N, same digits (mm)", KEY, "2.63 mm at 3000 N and 11.5 mm at 4500 N", 11.5, CCX_BOWED[4500], 1)
check("Bow: CalculiX passes 10 mm at about 4380 N", KEY, "same three deflections to the digits shown, and passes 10 mm at about 4380 N",
      4380, CCX_BOWED_P10, -1)
text("Bow: 250 N steps", KEY, "read with a straight line between its 250 N steps. A model that stops near the")
second("Bow: 250 N steps are 5000 N in 20", 5000 / 20, 250, 0)
for P in (1000, 3000, 4500):
    second(f"Bow: CalculiX within 1 percent of the formula at {P} N", abs(pct(CCX_BOWED[P], delta(P))) < 1, True, 0)

# ---------------------------------------------------------- optional CalculiX
if "--ccx" in sys.argv:
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(HERE))
    import ccx_lab13_buckling as ccx
    for case in ("pinned", "fixed-free"):
        r = ccx.run_case(case, 3, 1, 4, 250, 20, "4mm-check")
        if case == "pinned":
            for i, v in enumerate(CCX_PINNED):
                second(f"CalculiX rerun, pinned mode {i + 1} (N)", r["factors"][i], v, 0.0005 * v)
            first = next(i for i, s in enumerate(r["shapes"], 1) if s[0] == "twists")
            second("CalculiX rerun, first twisting mode", first, CCX_FIRST_TWIST, 0)
            second("CalculiX rerun, elements", r["n_el"], CCX_ELEMENTS, 0)
            second("CalculiX rerun, nodes", r["n_nodes"], CCX_NODES, 0)
        else:
            second("CalculiX rerun, fixed-free mode 1 (N)", r["factors"][0], CCX_FF, 0.0005 * CCX_FF)

# ------------------------------------------------------------------ report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<20} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<20} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
