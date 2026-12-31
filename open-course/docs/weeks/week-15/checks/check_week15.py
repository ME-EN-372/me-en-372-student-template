"""Recompute every number stated in Week 15 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here. The finite element numbers of Lecture 39 come from CalculiX:
ccx_l39.py builds and solves the models and writes ccx_l39_results.json
beside this script, which is read here. Where it is cheap, a result is also
checked a second way: the reactions against the loads, the corner's growth
against Williams' exponent, the hole against Heywood's formula, the section
stress against Mc/I and the tip deflection against two cantilever bounds; for
Lecture 40, the sag by the unit-load method and the bearing life by
F L^(1/a) = constant. Exits non-zero on any mismatch or any text not found.

Run from anywhere:  python check_week15.py   (after python ccx_l39.py)
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEEK = HERE.parent
rows, failures = [], 0
pi = math.pi
E = 207000.0                                    # MPa, steel

P39 = "l39-fea-credibility.md"
P40 = "l40-course-review.md"
D39 = "slides/l39-fea-credibility-pre-class.html"
D40 = "slides/l40-course-review-pre-class.html"


def find_line(page, text):
    for n, line in enumerate((WEEK / page).read_text().splitlines(), 1):
        if text in line:
            return n
    return None


def check(label, page, text, written, computed, decimals):
    """written: the number as printed; computed: recomputed here; decimals:
    the digits printed after the point (negative for tens, hundreds), so the
    tolerance is half the last digit."""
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


def pct(a, b):
    """Change from a to b, as a percentage of b (the finer mesh)."""
    return abs(b - a) / abs(b) * 100


res = json.loads((HERE / "ccx_l39_results.json").read_text())
B = {r["h"]: r for r in res["bracket"]}                  # held on the whole face
S = {r["h"]: r for r in res["restraint"]}                # screwed at the top
PL = {r["elements"]: r for r in res["plate"]}
hs = [4, 2, 1, 0.5, 0.25, 0.125]
peak = [B[h]["peak_vm"] for h in hs]
tip = [-B[h]["tip_uy"] for h in hs]
s48 = [B[h]["top_sxx_48"] for h in hs]
ne = [16, 64, 256, 1024, 4096, 16384]
kt = [PL[n]["kt"] for n in ne]
smax = [PL[n]["smax"] for n in ne]
lam = 0.544                                              # Williams, 270 degree corner
grow = 2 ** (1 - lam)
heywood = 2 + (1 - 10 / 40) ** 3

# ------------------------------------------------- L39: the ideas
check("L39 corner exponent 1 - lambda", P39, r"$2^{0.456} = 1.37$, without end", 0.456, 1 - lam, 3)
check("L39 growth per halving", P39, r"$2^{0.456} = 1.37$, without end", 1.37, grow, 2)

# --------------------------------- L39 Example 1, hanger strap (CalculiX)
check("Ex1 gross stress (MPa)", P39, r"$20\,000/(40 \times 5) = 100$ MPa", 100, 20000 / (40 * 5), 0)
check("Ex1 net-section stress (MPa)", P39, r"= 133.3\ \text{MPa}$", 133.3, 20000 / ((40 - 10) * 5), 1)
table1 = [("| 16 | 314.0 | 2.355 | |", 314.0, 2.355, None),
          ("| 64 | 328.7 | 2.465 | 4.45 % |", 328.7, 2.465, 4.45),
          ("| 256 | 325.4 | 2.441 | 1.00 % |", 325.4, 2.441, 1.00),
          ("| 1024 | 324.9 | 2.437 | 0.17 % |", 324.9, 2.437, 0.17),
          ("| 4096 | 324.8 | 2.436 | 0.02 % |", 324.8, 2.436, 0.02),
          ("| 16 384 | 324.8 | 2.436 | under 0.01 % |", 324.8, 2.436, None)]
for i, (text, s, k, ch) in enumerate(table1):
    check(f"Ex1 sigma_max, {ne[i]} elements", P39, text, s, smax[i], 1)
    check(f"Ex1 K_t, {ne[i]} elements", P39, text, k, kt[i], 3)
    if ch is not None:
        check(f"Ex1 change at {ne[i]} elements (%)", P39, text, ch, pct(kt[i - 1], kt[i]), 2)
check("Ex1 last change under 0.01 %", P39, "| 16 384 | 324.8 | 2.436 | under 0.01 % |",
      1, float(pct(kt[4], kt[5]) < 0.01), 0)
first = next(i for i in range(1, 6) if pct(kt[i - 1], kt[i]) < 2)
check("Ex1 rule first met on mesh number", P39, "first met at 256 elements, the third mesh", 3, first + 1, 0)
check("Ex1 Heywood K_t", P39, r"= 2 + (0.75)^3 = 2.42$", 2.42, heywood, 2)
check("Ex1 Heywood below converged (%)", P39, "is 0.6 percent below the", 0.6, (kt[5] - heywood) / kt[5] * 100, 1)
check("Ex1 converged K_t", P39, "converged 2.436.", 2.436, kt[5], 3)
check("Ex1 critical K_t", P39, r"**Critical result: $K_t = 2.44$", 2.44, kt[5], 2)
check("Ex1 critical sigma_max (MPa)", P39, r"$\sigma_{\max} = 325$ MPa at the edge", 325, smax[5], 0)
check("Ex1 peak over gross stress", P39, "the peak is about 3.2 times", 3.2, smax[5] / 100, 1)
check("Ex1 formula agrees within (%)", P39, "agrees within", 1, math.ceil((kt[5] - heywood) / kt[5] * 100), 0)
check("Ex1 figure alt K_t settles", P39, "from six meshes settling at 2.436", 2.436, kt[5], 3)
second("Ex1 reactions on the symmetry line = -10 kN (half of 20 kN)",
       max(abs(PL[n]["reaction_x"] + 10000) for n in ne), 0.0, 0.05)
second("Ex1 Heywood within 1 percent of the converged K_t",
       abs(kt[5] - heywood) / kt[5] < 0.01, True)
second("Ex1 each change after the second mesh smaller than the one before",
       all(pct(kt[i - 1], kt[i]) < pct(kt[i - 2], kt[i - 1]) for i in range(2, 6)), True)

# ------------------------------- L39 Example 2, shelf bracket (CalculiX)
check("Ex2 coarsest element count", P39, "(117 to 119 808", 117, B[4]["elements"], 0)
check("Ex2 finest element count", P39, "(117 to 119 808", 119808, B[0.125]["elements"], 0)
table2 = [("| 4 | 217 | 0.4095 | 100.0 |", 217, 0.4095, 100.0),
          ("| 2 | 268 | 0.4123 | 100.0 |", 268, 0.4123, 100.0),
          ("| 1 | 368 | 0.4136 | 100.0 |", 368, 0.4136, 100.0),
          ("| 0.5 | 503 | 0.4142 | 100.0 |", 503, 0.4142, 100.0),
          ("| 0.25 | 689 | 0.4145 | 100.0 |", 689, 0.4145, 100.0),
          ("| 0.125 | 942 | 0.4146 | 100.0 |", 942, 0.4146, 100.0)]
for i, (text, pk, tp, sx) in enumerate(table2):
    check(f"Ex2 peak, h = {hs[i]} mm (MPa)", P39, text, pk, peak[i], 0)
    check(f"Ex2 tip, h = {hs[i]} mm (mm)", P39, text, tp, tip[i], 4)
    check(f"Ex2 sigma_x at 48 mm, h = {hs[i]} mm", P39, text, sx, s48[i], 1)
for i in range(2, 6):
    check(f"Ex2 peak ratio, h = {hs[i - 1]} to {hs[i]}", P39, "on, each halving multiplies it by 1.37",
          1.37, peak[i] / peak[i - 1], 2)
check("Ex2 Williams growth", P39, r"on, each halving multiplies it by 1.37, the $2^{0.456} = 1.37$", 1.37, grow, 2)
check("Ex2 tip change, 2 to 1 mm (%)", P39, "changes 0.31 percent from the 2 mm to the 1 mm mesh",
      0.31, pct(tip[1], tip[2]), 2)
check("Ex2 converged tip (mm)", P39, "converged at 0.414 mm", 0.414, tip[2], 3)
check("Ex2 finer meshes move it (%)", P39, "meshes move it 0.25 percent more", 0.25, pct(tip[2], tip[5]), 2)
check("Ex2 hand M c / I (MPa)", P39, r"{(20)(12)^3/12} = 100\ \text{MPa}$", 100,
      1000 * (96 - 48) * 6 / (20 * 12 ** 3 / 12), 0)
check("Ex2 model section stress (MPa)", P39, "against 100.0 MPa from the model", 100.0, s48[5], 1)
EI = E * 20 * 12 ** 3 / 12
check("Ex2 EI (1e8 N mm^2)", P39, r"$EI = (207\,000)(2880) = 5.96 \times 10^8", 5.96, EI / 1e8, 2)
check("Ex2 I of the arm (mm^4)", P39, r"$EI = (207\,000)(2880)", 2880, 20 * 12 ** 3 / 12, 0)
yb = lambda l: 1000 * l ** 3 / (3 * EI)
check("Ex2 bound, l = 84 mm", P39, "0.33 mm with $l = 84$ mm from the corner", 0.33, yb(96 - 12), 2)
check("Ex2 bound, l = 96 mm", P39, "0.49 mm with $l = 96$ mm from the", 0.49, yb(96), 2)
check("Ex2 model tip between", P39, "The model's 0.414 mm lies between", 0.414, tip[2], 3)
f05, f025, s05 = tip[3], tip[4], -S[0.5]["tip_uy"]
check("Ex2 screwed tip (mm)", P39, "the tip deflection on the 0.5 mm mesh is 0.444 mm", 0.444, s05, 3)
check("Ex2 restraint change (%)", P39, "is 0.444 mm, 7.3 percent more", 7.3, (s05 / f05 - 1) * 100, 1)
check("Ex2 refinement change (%)", P39, "deflection 0.07 percent: the restraint", 0.07, pct(f05, f025), 2)
check("Ex2 restraint over refinement", P39, "the restraint matters about 100 times more than",
      100, (s05 / f05 - 1) * 100 / pct(f05, f025), -2)
check("Ex2 bottom bearing force (N)", P39, "with 339 N, so the bearing", 339, S[0.5]["bottom_rx"], 0)
check("Ex2 critical tip (mm)", P39, "report the tip deflection, 0.414 mm (0.444 mm if only", 0.414, tip[2], 3)
check("Ex2 critical tip, screwed (mm)", P39, "report the tip deflection, 0.414 mm (0.444 mm if only", 0.444, s05, 3)
check("Ex2 critical bending stress (MPa)", P39, "the arm's bending stress, 100 MPa", 100, s48[5], 0)
check("Ex2 figure alt peaks 217 to 942", P39, "climbing from 217 to 942 MPa", 942, peak[5], 0)
check("Ex2 figure alt tip from 0.4095", P39, "settling from 0.4095 to 0.4146 mm", 0.4095, tip[0], 4)
check("Ex2 figure alt tip to 0.4146", P39, "settling from 0.4095 to 0.4146 mm", 0.4146, tip[5], 4)
check("Ex2 contours alt coarse peak", P39, "117 elements of 4 mm, peak 217 MPa", 217, peak[0], 0)
check("Ex2 contours alt fine peak", P39, "29,952 elements of 0.25 mm, peak 689 MPa", 689, peak[4], 0)
second("Ex2 reactions balance the 1000 N load, every mesh and hold",
       max(abs(r["reaction_y"] - 1000) for r in res["bracket"] + res["restraint"]), 0.0, 0.01)
second("Ex2 reaction moment balances 1000 N at 96 mm",
       max(abs(r["reaction_mz"] - 96000) for r in res["bracket"] + res["restraint"]), 0.0, 1.0)
second("Ex2 bottom of the screwed bracket pushes on the wall (Rx > 0)", S[0.5]["bottom_rx"] > 0, True)
second("Ex2 tip lies between the two cantilever bounds", yb(84) < tip[5] < yb(96), True)
second("Ex2 corner growth within 0.5 percent of Williams on the fine meshes",
       max(abs(peak[i] / peak[i - 1] / grow - 1) for i in range(2, 6)) < 0.005, True)
lin = B[0.125]["section_48"]
second("Ex2 sigma_x through the depth on the Mc/I line (largest gap, MPa)",
       max(abs(sx - 1000 * 48 * (y - 66) / (20 * 12 ** 3 / 12)) for y, sx in lin), 0.0, 0.05)

# ------------------------------------------------- L39 check yourself
check("CY1 ratio", P39, "The ratio $410/300 = 1.37$", 1.37, 410 / 300, 2)
check("CY1 next halving (MPa)", P39, "another halving would give about 560 MPa", 560, 410 * grow, -1)
check("CY2 change that a 5 percent rule accepts (%)", P39, "where the change was 4.45 percent", 4.45, pct(kt[0], kt[1]), 2)
second("CY2 a 5 percent rule stops at the 64-element mesh",
       next(i for i in range(1, 6) if pct(kt[i - 1], kt[i]) < 5), 1)
check("CY2 K_t at 64 elements", P39, "have reported $K_t = 2.465$, a peak of 328.7 MPa", 2.465, kt[1], 3)
check("CY2 peak at 64 elements", P39, "have reported $K_t = 2.465$, a peak of 328.7 MPa", 328.7, smax[1], 1)
check("CY2 64 elements above converged (%)", P39, "1.2 percent above the converged 324.8 MPa", 1.2,
      (smax[1] / smax[5] - 1) * 100, 1)
check("CY2 converged peak (MPa)", P39, "1.2 percent above the converged 324.8 MPa", 324.8, smax[5], 1)
second("CY2 peak = K_t x net-section stress, 64 elements", kt[1] * 20000 / (30 * 5), smax[1], 1e-6)
check("CY2 256 elements above converged (%)", P39, "256 elements, 0.2 percent above it", 0.2,
      (smax[2] / smax[5] - 1) * 100, 1)
check("CY3 test more flexible (%)", P39, "the real bracket is 11 percent more flexible", 11, (0.46 / tip[2] - 1) * 100, 0)
check("CY3 screwed model (mm)", P39, "the model gives 0.444 mm", 0.444, s05, 3)
check("L39 summary lambda", P39, r"$\sigma \propto r^{\lambda - 1}$, $\lambda = 0.544$", 0.544, lam, 3)

# ------------------------------------------------- L39 presentation
check("D39 question, coarse peak", D39, "217 or 689 MPa", 217, peak[0], 0)
check("D39 question, fine peak", D39, "217 or 689 MPa", 689, peak[4], 0)
check("D39 alt, color bars", D39, "tops out at 217 megapascals, the right at 689", 689, peak[4], 0)
check("D39 peaks three times apart", D39, "peak stresses three times apart", 3, peak[4] / peak[0], 0)
for i, k in enumerate([2.355, 2.465, 2.441, 2.437, 2.436, 2.436]):
    check(f"D39 alt K_t, {ne[i]} elements", D39, "2.355, 2.465, 2.441, 2.437, 2.436 and 2.436", k, kt[i], 3)
check("D39 change at the third mesh (%)", D39, r"{2.441} = 1.0\%", 1.0, pct(2.465, 2.441), 1)
check("D39 converged K_t", D39, "Finer meshes settle at 2.436", 2.436, kt[5], 3)
check("D39 Heywood", D39, r"\(2 + (1 - d/w)^3 = 2.42\)", 2.42, heywood, 2)
check("D39 Heywood below (%)", D39, "is 0.6 percent below", 0.6, (kt[5] - heywood) / kt[5] * 100, 1)
for i, v in enumerate([217, 268, 368, 503, 689, 942]):
    check(f"D39 alt corner peak, h = {hs[i]}", D39, "climbing 217, 268, 368, 503, 689 and 942", v, peak[i], 0)
check("D39 alt elements to 119,808", D39, "from 117 to 119,808", 119808, B[0.125]["elements"], 0)
check("D39 alt tip from 0.4095", D39, "settling from 0.4095 to 0.4146", 0.4095, tip[0], 4)
check("D39 alt tip to 0.4146", D39, "settling from 0.4095 to 0.4146", 0.4146, tip[5], 4)
for i in range(2, 6):
    check(f"D39 corner growth, h = {hs[i]} (%)", D39, "raises the corner's peak 37 percent", 37,
          (peak[i] / peak[i - 1] - 1) * 100, 0)
check("D39 lambda", D39, "0.544 for a square inside corner", 0.544, lam, 3)
check("D39 Williams growth", D39, r"\(2^{0.456} = 1.37\), and from the 2 mm mesh", 1.37, grow, 2)
for i, v in zip((3, 4, 5), (0.4142, 0.4145, 0.4146)):
    check(f"D39 last meshes' tip, h = {hs[i]}", D39, "settles: 0.4142, 0.4145 and 0.4146 mm", v, tip[i], 4)
check("D39 finest peak (MPa)", D39, "942 MPa at 0.125 mm", 942, peak[5], 0)
check("D39 alt, coarse mesh", D39, "117 elements of 4 millimeters on the left, 29,952", 117, B[4]["elements"], 0)
check("D39 alt, fine mesh", D39, "117 elements of 4 millimeters on the left, 29,952", 29952, B[0.25]["elements"], 0)
check("D39 converged tip", D39, "The tip deflection, 0.414 mm, which has converged", 0.414, tip[2], 3)
check("D39 hand check heading", D39, "100 MPa against 100.0 MPa", 100.0, s48[5], 1)
check("D39 hand M c / I", D39, r"{20(12)^3/12} = 100\ \text{MPa}", 100, 1000 * 48 * 6 / 2880, 0)
check("D39 model stress", D39, "The mesh gives 100.0 MPa", 100.0, s48[5], 1)
check("D39 bound from the corner", D39, "0.33 mm with \\(l\\) from the corner", 0.33, yb(84), 2)
check("D39 bound from the wall", D39, "0.49 mm with \\(l\\) from the wall", 0.49, yb(96), 2)
check("D39 model between", D39, "and the model's 0.414 mm between", 0.414, tip[2], 3)
check("D39 restraint over refinement", D39, "about 100 times more than one more refinement", 100,
      (s05 / f05 - 1) * 100 / pct(f05, f025), -2)
check("D39 screwed tip", D39, "the tip moves 0.444 mm against 0.414 mm", 0.444, s05, 3)
check("D39 face tip, 0.5 mm mesh", D39, "the tip moves 0.444 mm against 0.414 mm", 0.414, f05, 3)
check("D39 restraint change (%)", D39, "both on the 0.5 mm mesh: 7.3 percent", 7.3, (s05 / f05 - 1) * 100, 1)
check("D39 refinement change (%)", D39, "against 0.07 percent for refining", 0.07, pct(f05, f025), 2)
check("D39 alt restraint bars, refine (%)", D39, "0.07 percent for refining the mesh from 0.5 to 0.25", 0.07, pct(f05, f025), 2)
check("D39 alt restraint bars, hold (%)", D39, "7.3 percent for changing the restraint", 7.3, (s05 / f05 - 1) * 100, 1)

# ------------------------------------------ L40 Example 1, closet rod
w = 25 * 9.81 / 1000                                     # N/mm
wp = 0.245                                               # as printed
check("Ex1 q (N/m), downward", P40, r"= -245\ \text{N/m} = -0.245\ \text{N/mm}$", -245, -w * 1000, 0)
check("Ex1 q (N/mm), downward", P40, r"= -245\ \text{N/m} = -0.245\ \text{N/mm}$", -0.245, -w, 3)
Ar = pi / 4 * (25.0 ** 2 - 22.6 ** 2)
second("Ex1 rod's own weight under 1 kg (7850 kg/m^3)", Ar * 1200 * 7.85e-6 < 1, True)
I25 = pi * (25.0 ** 4 - 22.6 ** 4) / 64
check("Ex1 I (mm^4)", P40, r"{64} = 6369\ \text{mm}^4$", 6369, I25, 0)
second("Ex1 bore = 25.0 - 2(1.2)", 25.0 - 2 * 1.2, 22.6, 1e-9)
M = wp * 1200 ** 2 / 8
check("Ex1 M (N mm)", P40, r"{8} = 44\,100\ \text{N·mm}$", 44100, M, 0)
sig = 44100 * 12.5 / 6369
check("Ex1 sigma (MPa)", P40, r"{6369} = 86.6\ \text{MPa}$", 86.6, sig, 1)
check("Ex1 n", P40, "$n = S_y/\\sigma = 250/86.6 = 2.89$", 2.89, 250 / 86.6, 2)
ysag = lambda I: 5 * wp * 1200 ** 4 / (384 * E * I)
check("Ex1 midspan deflection, q < 0 (mm)", P40, r"(6369)} = -5.02\ \text{mm}$", -5.02,
      5 * -wp * 1200 ** 4 / (384 * E * I25), 2)
check("Ex1 sag (mm)", P40, "a sag of 5.02 mm, more than the 3 mm wanted", 5.02, ysag(I25), 2)
check("Ex1 I needed (mm^4)", P40, r"6369(5.02/3) = 10\,660", 10660, 6369 * 5.02 / 3, -1)
I32 = pi * (32 ** 4 - 29 ** 4) / 64
check("Ex1 I, 32 x 1.5 (mm^4)", P40, r"wall has $I = 16\,750\ \text{mm}^4$", 16750, I32, -1)
check("Ex1 sag, 32 x 1.5 (mm)", P40, "sag 1.91 mm, stress 42 MPa", 1.91, ysag(I32), 2)
check("Ex1 stress, 32 x 1.5 (MPa)", P40, "sag 1.91 mm, stress 42 MPa", 42, 44100 * 16 / I32, 0)
check("Ex1 stress, 32 x 1.5, unrounded w (MPa)", P40, "sag 1.91 mm, stress 42 MPa", 42, w * 1200 ** 2 / 8 * 16 / I32, 0)
check("Ex1 critical n", P40, "strong enough ($n = 2.89$)", 2.89, 250 / sig, 2)
check("Ex1 critical sag (mm)", P40, "5.0 mm; stiffness governs", 5.0, ysag(I25), 1)
check("Ex1 critical new sag (mm)", P40, "tube sags 1.9 mm", 1.9, ysag(I32), 1)
check("Ex1 sag cut (%)", P40, "cutting the sag by 62 percent", 62, (1 - ysag(I32) / ysag(I25)) * 100, 0)
check("Ex1 I ratio", P40, "took 2.6 times the $I$", 2.6, I32 / I25, 1)
A32 = pi / 4 * (32 ** 2 - 29 ** 2)
check("Ex1 steel ratio", P40, "but only 1.60", 1.60, A32 / Ar, 2)
# second way: the unit-load method, 2 * integral of M(x) m(x) / EI over half the span
n_, l_ = 2000, 1200.0
h_ = l_ / 2 / n_
f = lambda x: (wp * x * (l_ - x) / 2) * (x / 2) / (E * I25)
simpson = h_ / 3 * (f(0) + f(l_ / 2) + sum((4 if k % 2 else 2) * f(k * h_) for k in range(1, n_)))
second("Ex1 sag by the unit-load method (mm)", 2 * simpson, ysag(I25), 1e-6)

# ------------------------------------- L40 Example 2, inline-skate bearings
FD = 75 * 9.81 / 8
check("Ex2 F_D (N)", P40, r"{8} = 91.97\ \text{N}$", 91.97, FD, 2)
LD = (3450 / 91.97) ** 3 * 1e6
check("Ex2 L_D (1e10 rev)", P40, r"\right)^{3}(10^6) = 5.28 \times 10^{10}$", 5.28, LD / 1e10, 2)
second("Ex2 L_D by F L^(1/3) = C10 L10^(1/3)", 91.97 * LD ** (1 / 3), 3450 * 1e6 ** (1 / 3), 1e-6)
check("Ex2 pi d (m)", P40, r"$\pi d = \pi(0.080) = 0.251$ m", 0.251, pi * 0.080, 3)
dist = LD * pi * 0.080
check("Ex2 distance (1e10 m)", P40, r"$L_D\,\pi d = 1.33 \times 10^{10}$ m", 1.33, dist / 1e10, 2)
check("Ex2 distance (million km)", P40, "m, about 13 million km.", 13, dist / 1e9, 0)
check("Ex2 critical distance", P40, "about 13 million km to rolling-contact fatigue", 13, dist / 1e9, 0)
check("Ex2 more than 2500 years, 52.18-week year", P40, "that is more than 2500 years", 1,
      float(2500 < dist / 1000 / 100 / (365.25 / 7) < 2600), 0)
check("Ex2 more than 2500 years, 52-week year", P40, "that is more than 2500 years", 1,
      float(2500 < dist / 1000 / 100 / 52 < 2600), 0)

# ------------------------------------------------- L40 check yourself
check("CY1 tau_max (MPa)", P40, "60 MPa, not 40.", 60, (120 - 0) / 2, 0)
check("CY1 in-plane (MPa)", P40, r"The in-plane value $(\sigma_A - \sigma_B)/2 = 40$ MPa", 40, (120 - 40) / 2, 0)
check("CY1 ordered stresses", P40, r"is zero, so $\sigma_1 = 120$, $\sigma_2 = 40$ and $\sigma_3 = 0$ MPa", 120,
      sorted([120, 40, 0])[-1], 0)
I24 = pi * (25 ** 4 - (25 - 4.8) ** 4) / 64
check("CY2 I, 25 x 2.4 (mm^4)", P40, r"Just: $I = 11\,000\ \text{mm}^4$", 11000, I24, -2)
check("CY2 sag (mm)", P40, "and the sag is 2.9 mm", 2.9, ysag(I24), 1)
check("CY2 sag by scaling the printed 5.02 (mm)", P40, "and the sag is 2.9 mm", 2.9, 5.02 * 6369 / 11000, 1)
A24 = pi / 4 * (25 ** 2 - 20.2 ** 2)
check("CY2 steel ratio", P40, "But it takes 1.90", 1.90, A24 / Ar, 2)
I28 = pi * (28 ** 4 - 25 ** 4) / 64
second("CY2 28 x 1.5 has the same I (within 0.1 percent)", abs(I28 / I24 - 1) < 0.001, True)
A28 = pi / 4 * (28 ** 2 - 25 ** 2)
check("CY2 28 x 1.5 steel ratio", P40, "same $I$ with 1.39 times the steel", 1.39, A28 / Ar, 2)
check("CY3 life divided by", P40, "It divides it by $2^3 = 8$", 8, 2 ** 3, 0)

# ------------------------------------------------- L40 presentation
check("D40 free surface tau_max (MPa)", D40, "50 MPa, not 25.", 50, (100 - 0) / 2, 0)
check("D40 in-plane (MPa)", D40, "50 MPa, not 25.", 25, (100 - 50) / 2, 0)
FDs = 80 * 9.81 / 8
check("D40 F_D (N)", D40, r"{8} = 98.1\ \text{N}", 98.1, FDs, 1)
LDs = (3450 / 98.1) ** 3 * 1e6
check("D40 L_D (1e10 rev)", D40, r"(10^6) = 4.35 \times 10^{10}\ \text{rev}", 4.35, LDs / 1e10, 2)
check("D40 distance (1e9 m)", D40, r"\pi(0.054) = 7.4 \times 10^{9}\ \text{m}", 7.4, 4.35e10 * pi * 0.054 / 1e9, 1)
check("D40 pi d (m)", D40, r"\(\pi d = 0.17\) m", 0.17, pi * 0.054, 2)
check("D40 million km", D40, "About 7 million kilometers.", 7, 4.35e10 * pi * 0.054 / 1e9, 0)
check("D40 C10 (kN)", D40, "3.45 kN for a 608", 3.45, 3450 / 1000, 2)
check("D40 current ratio as percent", D40, "drew 30 percent more current than its twin", 30, (1.3 - 1) * 100, 0)
check("D40 alt current ratio", D40, "The starboard joint drew about 1.3 times as much", 1.3, 1 + 30 / 100, 1)
check("D40 fourth of L39's five questions", D39, '<span class="n">4</span><div><p><b>Inside the tolerance you declared, and explained?', 4, 4, 0)

# ------------------------------------------ interactive pieces (slides/week15-pieces.js)
import check_week15_pieces
check_week15_pieces.run(check, second)

# ---------------------------------------------------------------- report
w_ = max(len(r[0]) for r in rows)
print(f"{'check':<{w_}}  {'where':<46} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w_}}  {r[1]:<46} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
