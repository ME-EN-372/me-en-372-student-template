"""Recompute every hand value stated in the Lab 1 handout and key, and compare
it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way. Values the key quotes from the CalculiX run (ccx_lab1_bracket.py)
are checked for consistency with each other (a ratio, a percent), not rerun.
Exits non-zero on any mismatch or any text not found.

Run from anywhere:  python check_lab1.py
"""
import math
import sys
from pathlib import Path

import numpy as np

WEEK = Path(__file__).resolve().parents[2] / "weeks" / "week-01"
rows, failures = [], 0


def find_line(page, text):
    for n, line in enumerate((WEEK / page).read_text(encoding="utf-8").splitlines(), 1):
        if text in line:
            return n
    return None


def check(label, page, text, written, computed, decimals):
    """written: the number as printed; computed: recomputed here; decimals:
    the digits printed after the point, so the tolerance is half the last
    digit (or the stated tolerance when decimals is negative: tens, hundreds)."""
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


LAB, KEY = "lab-1.md", "lab-1-key.md"

# ------------------------------------------------------------ inputs (stated)
l, b, t, d_hole, x_hole = 120.0, 40.0, 6.0, 12.0, 30.0   # mm
F, E, nu = 100.0, 200_000.0, 0.30                         # N, MPa
x2 = 75.0                                                 # mm, point 2

I = b * t**3 / 12
c = t / 2
I_net = (b - d_hole) * t**3 / 12
M2 = F * (l - x2)
M1 = F * (l - x_hole)
M0 = F * l
sig2 = M2 * c / I
sig_nom = M1 * c / I_net
sig0 = M0 * c / I
delta = F * l**3 / (3 * E * I)

# ------------------------------------------------------------ the handout
check("I (mm^4)", LAB, r"$I = bt^3/12 = 720$ mm⁴", 720, I, 0)
check("c (mm)", LAB, r"$c = t/2 = 3$ mm", 3, c, 0)
check("M at point 2 (N mm)", LAB, r"$M = F(l - 75\ \text{mm}) = 4500$ N mm", 4500, M2, 0)
check("sigma at point 2 (MPa)", LAB, r"{720\ \text{mm}^4} = 18.8\ \text{MPa}$$", 18.8, sig2, 1)
check("M at point 1 (N mm)", LAB, r"$M = 9000$ N mm and the net section", 9000, M1, 0)
check("net width (mm)", LAB, r"$b - 12 = 28$ mm wide", 28, b - d_hole, 0)
check("I_net (mm^4)", LAB, r"$I_\text{net} = 504$ mm⁴", 504, I_net, 0)
check("sigma_nom at point 1 (MPa)", LAB, r"{504\ \text{mm}^4} = 53.6\ \text{MPa}$$", 53.6, sig_nom, 1)
check("K_t divisor (MPa)", LAB, "is the stress at point 1 divided by 53.6 MPa", 53.6, sig_nom, 1)
check("y at point 3 (mm, downward)", LAB, r"(720\ \text{mm}^4)} = -0.400\ \text{mm}$$", 0.400, delta, 3)
check("M at the support (N mm)", LAB, r"$M = Fl = 12\,000$ N mm", 12000, M0, 0)
check("sigma at the support (MPa)", LAB, "a nominal bending stress of 50.0 MPa", 50.0, sig0, 1)

# ------------------------------------------------------------ the key
check("key table: point 2 hand (MPa)", KEY, "| 18.8 MPa | 17.5 to 20.0 MPa | 18.8 MPa |", 18.8, sig2, 1)
check("key table: point 1 nominal (MPa)", KEY, "| 53.6 MPa nominal, times $K_t$ |", 53.6, sig_nom, 1)
check("key table: point 3 hand (mm)", KEY, "| 0.400 mm (0.421 mm with the hole) |", 0.400, delta, 3)
check("key table: support nominal (MPa)", KEY, "no finite value (nominal 50.0 MPa)", 50.0, sig0, 1)
check("key 1: I (mm^4)", KEY, r"{12} = 720\ \text{mm}^4$, with $c = 3$ mm", 720, I, 0)
check("key 2: M at point 2 (N mm)", KEY, r"(45\ \text{mm}) = 4500\ \text{N mm}$", 4500, M2, 0)
check("key 2: sigma at point 2 (MPa)", KEY, r"{720} = 18.8\ \text{MPa}$", 18.8, sig2, 1)
check("key 3: M at point 1 (N mm)", KEY, r"$M = (100)(90) = 9000\ \text{N mm}$", 9000, M1, 0)
check("key 3: I_net (mm^4)", KEY, r"{12} = 504\ \text{mm}^4$", 504, I_net, 0)
check("key 3: sigma_nom (MPa)", KEY, r"{504} = 53.6\ \text{MPa}$", 53.6, sig_nom, 1)
check("key 4: y (mm, downward)", KEY, r"{3(200\,000)(720)} = -0.400\ \text{mm}$", 0.400, delta, 3)
check("key 5: M at the support (N mm)", KEY, r"= 12\,000\ \text{N mm}$ and", 12000, M0, 0)
check("key 5: sigma at the support (MPa)", KEY, r"{720} = 50.0\ \text{MPa}$", 50.0, sig0, 1)
check("key decision: nominal at the hole (MPa)", KEY, "net-section stress, 53.6 MPa", 53.6, sig_nom, 1)
check("key errors: point 2 (MPa)", KEY, "far from 18.8 MPa and a bright line", 18.8, sig2, 1)

# Deflection with the hole's narrower section (beam theory, integrated), and shear
x = np.linspace(0.0, l, 1_200_001)
half = np.sqrt(np.clip((d_hole / 2) ** 2 - (x - x_hole) ** 2, 0.0, None))
I_x = (b - 2 * half) * t**3 / 12
f = (l - x) ** 2 / I_x
delta_hole = F / E * float(np.sum((f[1:] + f[:-1]) / 2) * (x[1] - x[0]))
G = E / (2 * (1 + nu))
delta_shear = F * l / ((5 / 6) * G * b * t)
check("key: delta with the hole (mm)", KEY, "(0.421 mm with the hole)", 0.421, delta_hole, 3)
check("key 4: delta with the hole (mm)", KEY, "0.421 mm, and transverse shear adds 0.0008 mm", 0.421, delta_hole, 3)
check("key 4: shear deflection (mm)", KEY, "transverse shear adds 0.0008 mm", 0.0008, delta_shear, 4)
check("key: what the hole adds (mm)", KEY, "which beam theory puts at 0.021 mm", 0.021, delta_hole - delta, 3)
check("key: hole share of the width (%)", KEY, "The hole removes 30 percent of the section", 30, 100 * d_hole / b, 0)
check("key: hole as a fraction of width (tenths)", KEY, "the hole is three tenths of the", 3, 10 * d_hole / b, 0)

# The grading ranges the handout prints for points 2 and 3 hold the hand values
for text in ("a point 2 reading outside 17.5 to", "point 2 from 17.5 to 20.0 MPa, point 3 from 0.40 to 0.43 mm"):
    check(f"handout prints the range: {text[:34]}", LAB, text, 1, 1, 0)
second("point 2 range holds the hand value", float(17.5 <= sig2 <= 20.0), 1.0)
check("key: point 1 range in the table", KEY, "| 53.6 MPa nominal, times $K_t$ | 60 to 90 MPa |", 1, 1, 0)
second("point 3 range holds the hand values, plain and with the hole",
       float(0.40 <= round(delta, 3) <= 0.43 and 0.40 <= delta_hole <= 0.43), 1.0)

# Values the key quotes from CalculiX, as ccx_lab1_bracket.py prints them for
# its four meshes (default, coarse, medium, fine), checked against the page
# and against each other
CCX_P1 = [72.00, 79.40, 80.51, 80.67]      # MPa, point 1 (the two flanks)
CCX_WALL = [38.96, 39.15, 70.92, 86.92]    # MPa, largest on the fixed face
CCX_SIDE_FINE = 11.26                      # MPa, the side facing the support
CCX_NODES = [2233, 194600]                 # coarsest and finest meshes
CCX_RIM_ANGLE = [90.0, 96.4, 92.8, 91.4]   # deg from the axis, largest stress on the hole's top edge
ccx_p1, ccx_p3 = CCX_P1[-1], 0.4262
second("point 1 range holds CalculiX on every mesh", float(60 <= min(CCX_P1) and max(CCX_P1) <= 90), 1.0)
second("point 1 range excludes the side facing the support", float(CCX_SIDE_FINE < 60), 1.0)
check("key: step 10, fixed face from (MPa)", KEY, "70.9 to 86.9 MPa, 23 percent, and passes point 1", 70.9, CCX_WALL[2], 1)
check("key: step 10, fixed face to (MPa)", KEY, "70.9 to 86.9 MPa, 23 percent, and passes point 1", 86.9, CCX_WALL[3], 1)
check("key: step 10, fixed face rise (percent)", KEY, "70.9 to 86.9 MPa, 23 percent", 23,
      100 * (CCX_WALL[3] - CCX_WALL[2]) / CCX_WALL[2], 0)
check("key: step 10, point 1 from (MPa)", KEY, "80.5 to 80.7 MPa, 0.2 percent", 80.5, CCX_P1[2], 1)
check("key: step 10, point 1 change (percent)", KEY, "80.5 to 80.7 MPa, 0.2 percent", 0.2,
      100 * (CCX_P1[3] - CCX_P1[2]) / CCX_P1[2], 1)
check("key: point 1, coarsest mesh (MPa)", KEY, "Point 1 reads 72.0 MPa on the coarsest", 72.0, CCX_P1[0], 1)
check("key: point 1 settles (MPa)", KEY, "and settles at 80.7 MPa", 80.7, CCX_P1[-1], 1)
for i, w in enumerate(("39.0", "39.2", "70.9", "86.9")):
    check(f"key: fixed face, mesh {i + 1} (MPa)", KEY, "fixed face reads 39.0, 39.2, 70.9 and 86.9 MPa",
          float(w), CCX_WALL[i], 1)
check("key table: fixed face range low (MPa)", KEY, "| 39.0 to 86.9 MPa, climbing |", 39.0, CCX_WALL[0], 1)
check("key table: fixed face range high (MPa)", KEY, "| 39.0 to 86.9 MPa, climbing |", 86.9, CCX_WALL[-1], 1)
check("key: nodes, coarsest", KEY, "(2 233 to 194 600 nodes)", 2233, CCX_NODES[0], 0)
check("key: nodes, finest", KEY, "(2 233 to 194 600 nodes)", 194600, CCX_NODES[1], 0)
check("key decision: flank, finest (MPa)", KEY, "flanks, 90 degrees around from the side that faces the support: 80.7 MPa on",
      80.7, CCX_P1[-1], 1)
check("key decision: support side (MPa)", KEY, "against 11.3 MPa on the side that faces the support", 11.3,
      CCX_SIDE_FINE, 1)
check("key errors: support side (MPa)", KEY, "**Point 1 reads about 11 MPa.**", 11, CCX_SIDE_FINE, 0)
check("key decision: fixed face, coarser meshes (MPa)", KEY, "The fixed face reads 39 MPa on the", 39,
      max(CCX_WALL[:2]), 0)
check("key decision: about 81 MPa", KEY, "about 81 MPa, with reasons", 81, CCX_P1[-1], 0)
second("CalculiX: the fixed-face peak passes point 1 only on the finest mesh",
       float(CCX_WALL[-1] > CCX_P1[-1] and all(w < p for w, p in zip(CCX_WALL[:3], CCX_P1[:3]))), 1.0)
second("CalculiX: the hole's top edge peaks at a flank (within 5 degrees of 90) on the two finest meshes",
       float(all(abs(a - 90) < 5 for a in CCX_RIM_ANGLE[2:])), 1.0)
check("key decision: flanks at 90 degrees", KEY, "flanks, 90 degrees around from the side", 90,
      CCX_RIM_ANGLE[-1], -1)
second("CalculiX: point 1 within 0.5 percent between the two finest meshes",
       float(abs(CCX_P1[3] / CCX_P1[2] - 1) < 0.005), 1.0)
check("key table: CalculiX point 3 (mm)", KEY, "| 0.40 to 0.43 mm | 0.426 mm |", 0.426, ccx_p3, 3)
check("key table: CalculiX point 1 (MPa)", KEY, "| 80.7 MPa ($K_t = 1.51$) |", 80.7, ccx_p1, 1)
check("key: K_t from CalculiX", KEY, r"| 80.7 MPa ($K_t = 1.51$) |", 1.51, ccx_p1 / sig_nom, 2)
check("key: K_t, text", KEY, r"converges to 80.7 MPa, $K_t = 1.51$", 1.51, ccx_p1 / sig_nom, 2)
check("key: K_t about 1.5", KEY, "about 1.5.", 1.5, ccx_p1 / sig_nom, 1)
check("key: point 3 percent high", KEY, "**Why point 3 reads 7 percent high.**", 7, 100 * (ccx_p3 / delta - 1), 0)
check("key: with the hole, within about 1 percent", KEY, "agree within about 1 percent", 1,
      100 * (ccx_p3 / delta_hole - 1), 0)
check("key: deflection about 0.43 mm", KEY, "about 0.43 mm; the scale factor", 0.43, ccx_p3, 2)

# Common errors: a factor of 1000, and the load in the plate's plane
I_inplane = t * b**3 / 12
check("key errors: x 1/1000 (MPa)", KEY, "Point 2 reads about 0.019 MPa", 0.019, sig2 / 1000, 3)
check("key errors: x 1000 (MPa)", KEY, "or about 19 000 MPa", 19000, round(sig2 * 1000, -3), 0)
check("key errors: in-plane point 2 (MPa)", KEY, "Point 2 reads about 2.8 MPa", 2.8, M2 * (b / 2) / I_inplane, 1)
check("key errors: in-plane point 3 (mm)", KEY, "point 3 about 0.009 mm", 0.009, F * l**3 / (3 * E * I_inplane), 3)

# Second ways
second("sigma at point 2 from the support stress and the moment ratio", sig0 * (l - x2) / l, sig2)
second("net section: I_net / I = (b - d) / b", I_net / I, (b - d_hole) / b)
second("delta from the moment-area theorem (M/EI times arm)",
       F / (E * I) * (l**2 / 2) * (2 * l / 3), delta)
second("delta_hole above delta (the hole only adds compliance)", float(delta_hole > delta), 1.0)
second("shear deflection under 0.5 percent of delta", float(delta_shear / delta < 0.005), 1.0)

# ------------------------------------------------------------ report
width = max(len(r[0]) for r in rows)
for label, where, written, computed, status in rows:
    print(f"{label:<{width}}  {where:<18} {written!s:>10} {computed!s:>12}  {status}")
print(f"\n{len(rows) - failures} of {len(rows)} checks pass")
sys.exit(1 if failures else 0)
