"""Recompute every number stated in the Lab 8 handout, key and tutorial index
and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way. Exits non-zero on any mismatch or any text not found.

Inputs that are not hand calculations come from where the pages say they come
from: the start file's geometry (as gmsh reads it in ccx_lab8_keyseat.py), the
August 2026 draft's Ansys Workbench run (with the K_ts its video prints), and the
CalculiX run printed by `python ccx_lab8_keyseat.py --corner 1.0 0.3 0.1`.

Run from anywhere:  python check_lab8.py
"""
import math
import sys
from pathlib import Path

import numpy as np

OPEN = Path(__file__).resolve().parents[3]
WEEK = OPEN / "docs" / "weeks" / "week-08"
LAB, KEY = WEEK / "lab-8.md", WEEK / "lab-8-key.md"
TUT = OPEN / "gitbuilding" / "lab-08-shaft-keyway-kt" / "index.md"
rows, failures = [], 0


def find_line(page, text):
    for n, line in enumerate(page.read_text().splitlines(), 1):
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
    where = f"{page.name}:{line if line else '??'}"
    rows.append((label, where, written, round(computed, decimals + 2), "ok" if ok else "MISMATCH"))


def second(label, value, expected, tol=1e-9):
    """A second-way check that does not depend on any page text."""
    global failures
    ok = abs(value - expected) <= tol
    failures += not ok
    rows.append((label, "(second way)", round(value, 6), round(expected, 6), "ok" if ok else "MISMATCH"))


def pct(a, b):
    return 100 * (a - b) / b


# ------------------------------------------------------------------ inputs
T = 60.0 * 1000                  # N mm, from T = 60 N m
d, D, r = 25.0, 32.0, 0.5        # mm
w_key, t_key = 8.0, 4.0          # keyseat width and depth, mm
Z_FIXED, Z_STEP, Z_FREE = 0.0, 50.0, 150.0   # the two end faces and the step (STEP file)
Z_KEY = (84.0, 116.0)            # keyseat from end to end (STEP file)
KTS_CHART, q = 3.0, 0.7
ANSYS = {3.0: 45.13, 0.30: 48.48, 0.20: 48.72}             # MPa, the August 2026 draft's run
VIDEO_KTS = {3.0: 2.3078, 0.30: 2.4789, 0.20: 2.4913}      # the same run, as the video prints it
CCX = {3.0: 41.87, 0.30: 47.95, 0.20: 48.71, 0.133: 47.95}  # MPa, ccx_lab8_keyseat.py
CCX_FAR, CCX_MZ = 19.569, 60000.0         # far-field surface shear (MPa), reaction moment (N mm)
CCX_MID, CCX_ENDS = 47.95, 42.24          # fillet maximum near mid-length and on the rounded ends
CCX_CORNER = {3.0: 25.59, 1.0: 34.26, 0.3: 61.35, 0.1: 85.56}  # the step's sharp corner, MPa
K2D = 2.567                                # 2D long-keyseat check, same script

# ------------------------------------------------------------------ geometry on the pages
check("r/d", LAB, "$r/d = 0.02$. The torque is", 0.02, r / d, 2)
check("keyseat length (mm)", LAB, "8 mm wide, 4 mm deep and 32 mm long", 32, Z_KEY[1] - Z_KEY[0], 0)
check("fixed face to keyseat (mm)", LAB, "84 mm from the keyseat", 84, Z_KEY[0] - Z_FIXED, 0)
check("fixed face to keyseat, tutorial (mm)", TUT, "32 mm end face, 84 mm from the keyseat", 84, Z_KEY[0] - Z_FIXED, 0)
check("keyseat center from the free end (mm)", KEY, "centered 50 mm from the free end", 50, Z_FREE - sum(Z_KEY) / 2, 0)
check("keyseat center from the free end, tutorial (mm)", TUT, "centered 50 mm from the free end", 50, Z_FREE - sum(Z_KEY) / 2, 0)
check("rounded-end radius is half the width", KEY, "(rounded ends of 4 mm", 4, w_key / 2, 0)
check("32 mm section length, tutorial (mm)", TUT, "32 mm diameter for 50 mm", 50, Z_STEP - Z_FIXED, 0)
check("25 mm section length, tutorial (mm)", TUT, "25 mm diameter for 100 mm; 150 mm long", 100, Z_FREE - Z_STEP, 0)
check("torque in N mm", LAB, "60 000 N mm.", 60000, T, 0)
check("refinement ratio 0.30/0.20", LAB, "0.20 and 0.133 mm, a ratio of 1.5", 1.5, 0.30 / 0.20, 1)
check("refinement ratio 0.20/0.133", LAB, "0.20 and 0.133 mm, a ratio of 1.5", 1.5, 0.20 / 0.133, 1)

# ------------------------------------------------------------------ hand values
tau_nom = 16 * T / (math.pi * d**3)
check("tau_nom (MPa)", KEY, r"{\pi (25\ \text{mm})^3} = 19.56\ \text{MPa}$", 19.56, tau_nom, 2)
check("tau_nom in the table (MPa)", KEY, "| 19.56 MPa |", 19.56, tau_nom, 2)
second("tau_nom as T r / J", T * (d / 2) / (math.pi * d**4 / 32), tau_nom)
check("chart peak (MPa)", KEY, r"$\tau_\max = 3.0(19.56) = 58.7$ MPa", 58.7, KTS_CHART * 19.56, 1)
check("chart peak in the table (MPa)", KEY, "| 58.7 MPa (table) |", 58.7, KTS_CHART * tau_nom, 1)

kts_ansys = {h: v / tau_nom for h, v in ANSYS.items()}
kts_ccx = {h: v / tau_nom for h, v in CCX.items()}
conv = (0.30, 0.20, 0.133)
check("Ansys K_ts, 3 mm", KEY, "| 45.13 MPa (9 960 elements) | 2.31 |", 2.31, kts_ansys[3.0], 2)
check("Ansys K_ts, 0.30 mm", KEY, "| 48.48 MPa (29 040 elements) | 2.48 |", 2.48, kts_ansys[0.30], 2)
check("Ansys K_ts, 0.20 mm", KEY, "| 48.72 MPa (45 773 elements) | 2.49 |", 2.49, kts_ansys[0.20], 2)
for h in (3.0, 0.30, 0.20):  # the key's Ansys peaks against the K_ts the video prints
    second(f"video K_ts against peak / tau_nom, {h} mm", VIDEO_KTS[h], kts_ansys[h], 5e-4)
check("CalculiX K_ts, 3 mm", KEY, "| 41.87 MPa (14 552 elements) | 2.14 |", 2.14, kts_ccx[3.0], 2)
check("CalculiX K_ts, 0.30 mm", KEY, "| 47.95 MPa (23 964 elements) | 2.45 |", 2.45, kts_ccx[0.30], 2)
check("CalculiX K_ts, 0.20 mm", KEY, "| 48.71 MPa (37 212 elements) | 2.49 |", 2.49, kts_ccx[0.20], 2)
check("CalculiX K_ts, 0.133 mm", KEY, "| 47.95 MPa (73 353 elements) | 2.45 |", 2.45, kts_ccx[0.133], 2)
check("K_ts summary, Ansys", KEY, "| 3.0 (table) | 2.49 | 2.45 to 2.49 |", 2.49, kts_ansys[0.20], 2)
check("K_ts summary, CalculiX low", KEY, "| 3.0 (table) | 2.49 | 2.45 to 2.49 |", 2.45, min(kts_ccx[h] for h in conv), 2)
check("K_ts summary, CalculiX high", KEY, "| 3.0 (table) | 2.49 | 2.45 to 2.49 |", 2.49, max(kts_ccx[h] for h in conv), 2)
check("solvers at 3 mm differ (%)", KEY, "The 3 mm rows differ by 7 percent", 7, abs(pct(CCX[3.0], ANSYS[3.0])), 0)
check("refined solvers agree (%)", KEY, "the fillet is refined the two solvers agree within about 1 percent", 1,
      max(abs(pct(CCX[h], ANSYS[h])) for h in (0.30, 0.20)), 0)
check("CalculiX far field (MPa)", KEY, "| 19.57 MPa between the step and the keyseat |", 19.57, CCX_FAR, 2)
second("CalculiX far field within 0.1 percent of the hand value", abs(pct(CCX_FAR, tau_nom)) < 0.1, True)
check("reaction moment (N mm)", KEY, "moment at the fixed face is 60 000 N mm", 60000, abs(CCX_MZ), 0)

kfs_chart = 1 + q * (KTS_CHART - 1)
kfs_model = 1 + q * (2.49 - 1)
check("K_fs with the chart", KEY, r"$K_{fs} = 1 + 0.7(3.0 - 1) = 2.40$", 2.40, kfs_chart, 2)
check("K_fs with the model", KEY, r"$K_{fs} = 1 + 0.7(2.49 - 1) = 2.04$", 2.04, kfs_model, 2)
check("K_fs table, chart", KEY, "| 2.40 (table) | 2.04 | 2.02 to 2.04 |", 2.40, kfs_chart, 2)
check("K_fs table, Ansys", KEY, "| 2.40 (table) | 2.04 | 2.02 to 2.04 |", 2.04, 1 + q * (kts_ansys[0.20] - 1), 2)
check("K_fs table, CalculiX low", KEY, "| 2.40 (table) | 2.04 | 2.02 to 2.04 |", 2.02,
      1 + q * (min(kts_ccx[h] for h in conv) - 1), 2)
check("K_fs table, CalculiX high", KEY, "| 2.40 (table) | 2.04 | 2.02 to 2.04 |", 2.04,
      1 + q * (max(kts_ccx[h] for h in conv) - 1), 2)
check("percent difference, model against chart", KEY, r"\rvert / 3.0 = 17.0$ percent", 17.0, abs(pct(2.49, 3.0)), 1)
check("K_fs gap", KEY, r"$2.40 - 2.04 = 0.36 \approx 0.7(0.51)$", 0.36, 2.40 - 2.04, 2)
check("q times the K_ts gap", KEY, r"$2.40 - 2.04 = 0.36 \approx 0.7(0.51)$", 0.36, q * (3.0 - 2.49), 2)
check("K_ts gap", KEY, r"$2.40 - 2.04 = 0.36 \approx 0.7(0.51)$", 0.51, 3.0 - 2.49, 2)
check("K_fs percent difference", KEY, "difference of about 15 percent", 15, abs(pct(2.04, 2.40)), 0)
second("K_fs gap is q times the K_ts gap", kfs_chart - kfs_model, q * (KTS_CHART - 2.49))

# ------------------------------------------------------------------ where the peak sits, and the gap
check("CalculiX near mid-length (MPa)", KEY, "about 48 MPa at mid-length", 48, CCX_MID, 0)
check("CalculiX on the rounded ends (MPa)", KEY, "at most 42 MPa on the", 42, CCX_ENDS, 0)
check("solvers agree, 0.30 mm (%)", KEY, "Two solvers agree within about 1 percent", 1, abs(pct(CCX[0.30], ANSYS[0.30])), 0)
check("solvers agree, 0.20 mm (%)", KEY, "Two solvers agree within about 1 percent", 0, abs(pct(CCX[0.20], ANSYS[0.20])), 0)
changes = [pct(ANSYS[0.20], ANSYS[0.30]), pct(CCX[0.20], CCX[0.30]), pct(CCX[0.133], CCX[0.20])]
check("every change from 0.30 mm on is under (%)", KEY, "the readings change by under 2 percent", 2,
      math.ceil(max(abs(c) for c in changes)), 0)
check("2D value as printed", KEY, "$K_{ts} = 2.57$, so the", 2.57, K2D, 2)
check("short keyseat against 2D, Ansys (%)", KEY, "by only 3 to 5 percent", -3, pct(2.49, 2.57), 0)
check("short keyseat against 2D, CalculiX (%)", KEY, "by only 3 to 5 percent", -5, pct(2.45, 2.57), 0)

# ------------------------------------------------------------------ the decision
check("Ansys change 0.30 to 0.20 (%)", KEY, "(Ansys $+0.5$ percent from 0.30 to 0.20 mm", 0.5, changes[0], 1)
check("CalculiX change 0.30 to 0.20 (%)", KEY, "CalculiX $+1.6$ then $-1.6$", 1.6, changes[1], 1)
check("CalculiX change 0.20 to 0.133 (%)", KEY, "CalculiX $+1.6$ then $-1.6$", -1.6, changes[2], 1)
second("both reference runs meet 3 percent from 0.30 mm on", max(abs(c) for c in changes) < 3, True)
check("Ansys jump from 3 mm (%)", KEY, "mesh is large ($+7.4$ percent in Ansys)", 7.4, pct(ANSYS[0.30], ANSYS[3.0]), 1)

# ------------------------------------------------------------------ common errors
vm = math.sqrt(3) * ANSYS[0.20]
check("von Mises at the peak (MPa)", KEY, "about 84 MPa and a", 84, vm, 0)
check("von Mises 'factor'", KEY, '"factor" near 4.3', 4.3, vm / tau_nom, 1)
s1, s2, s3 = sorted(np.linalg.eigvalsh(np.array([[0, 1.0, 0], [1.0, 0, 0], [0, 0, 0]])), reverse=True)
second("von Mises of unit pure shear, from its principal stresses, is sqrt(3)",
       math.sqrt(0.5 * ((s1 - s2) ** 2 + (s2 - s3) ** 2 + (s3 - s1) ** 2)), math.sqrt(3))
d_net = d - t_key
tau_net = 16 * T / (math.pi * d_net**3)
check("net diameter (mm)", KEY, "On a 21 mm diameter ($25 - 4$ mm)", 21, d_net, 0)
check("net-section nominal (MPa)", KEY, r"$16T/(\pi d^3) = 33.0$ MPa", 33.0, tau_net, 1)
check("net-section factor", KEY, "the same peak gives 1.48", 1.48, ANSYS[0.20] / tau_net, 2)
second("net-section nominal by the cube of the diameter ratio", tau_nom * (d / d_net) ** 3, tau_net)
check("corner, 3 mm elements (MPa)", KEY, "about 26 MPa with 3 mm elements there", 26, CCX_CORNER[3.0], 0)
for h, val, text in ((1.0, 34, "then 34, 61"), (0.3, 61, "then 34, 61"),
                     (0.1, 86, "and 86 MPa at 1, 0.3 and 0.1 mm")):
    check(f"corner at {h} mm (MPa)", KEY, text, val, CCX_CORNER[h], 0)
corner = list(CCX_CORNER.values())
second("the corner climbs at every refinement", all(a < b for a, b in zip(corner, corner[1:])), True)
tau_32 = 16 * T / (math.pi * D**3)
check("32 mm section (MPa)", KEY, "section carries only 9.33 MPa", 9.33, tau_32, 2)
second("32 mm section by the cube of the diameter ratio", tau_nom * (d / D) ** 3, tau_32)
check("torque typed as 60 (MPa)", KEY, r"$\tau_0 = 0.0196$ MPa", 0.0196, 16 * 60 / (math.pi * d**3), 4)
check("3 mm low against converged (%)", KEY, "2.31 in Ansys, low by 7 percent", -7, pct(ANSYS[3.0], ANSYS[0.20]), 0)


if __name__ == "__main__":
    w = max(len(r[0]) for r in rows)
    for label, where, written, computed, status in rows:
        print(f"{label:<{w}}  {where:<16} {written!s:>10} {computed!s:>12}  {status}")
    print(f"\n{len(rows)} checks, {failures} mismatch(es)")
    sys.exit(1 if failures else 0)
