"""Recompute every hand value stated in Lab 12 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. A result is also checked a second way where it is
cheap: the threaded bolt's stiffness as two springs in series, the bolt force
and the clamping force at the separation load, and equilibrium of the upper
plate. The numbers the tutorial types into Ansys (the preload and the areas of
the three load faces) are checked too, and so is every number the key derives
from the CalculiX values it quotes. If a finished run of
ccx_lab12_bolted_joint.py is on this machine, the CalculiX values themselves
are compared with it; without one those rows are skipped, not failed. Exits
non-zero on any mismatch or any text not found.

Run from anywhere:  python check_lab12.py
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]          # open-course/
WEEK = ROOT / "docs" / "weeks" / "week-12"
TUT = ROOT / "gitbuilding" / "lab-12-bolted-joint-fea"
LAB, KEY = "lab-12.md", "lab-12-key.md"
TUT1 = "01-build-the-joint-and-apply-the-preload.md"
TUT2 = "02-pull-the-plates-apart-in-steps.md"
rows, failures = [], 0


def find_line(page, text):
    path = (TUT if page.startswith("0") else WEEK) / page
    for n, line in enumerate(path.read_text().splitlines(), 1):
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


def present(label, page, text):
    """An input or a statement that must appear on the page as written."""
    global failures
    line = find_line(page, text)
    failures += line is None
    rows.append((label, f"{page}:{line if line else '??'}", "", "", "ok" if line else "MISSING"))


def second(label, value, expected, tol=1e-9):
    """A second-way check that does not depend on any page text."""
    global failures
    ok = abs(value - expected) <= tol
    failures += not ok
    rows.append((label, "(second way)", round(value, 6), round(expected, 6),
                 "ok" if ok else "MISMATCH"))


# ------------------------------------------------------------ inputs (mm, N, MPa)
E, d, l = 207000.0, 10.0, 24.0
A_t, S_p = 58.0, 600.0
l_t, l_d = 15.0, 9.0
A_fit, B_fit = 0.78715, 0.62873
P = 12000.0

for page in (LAB, KEY):
    present(f"{page}: grip", page, "$l = 24$ mm")
for text in ("$A_t = 58.0$ mm²", "$S_p = 600$ MPa", "$E = 207$ GPa", "diameter $d = 10$ mm",
             "$l_t = 15$ mm", "$l_d = 9$ mm", "$A = 0.787\\,15$", "$B = 0.628\\,73$",
             "$P = 12$ kN", "11 mm clearance holes", "100 by 60 by 12 mm",
             "16 mm across and 8 mm"):
    present(f"handout input {text}", LAB, text)

# ------------------------------------------------------------ H-1: preload and shank stress
F_p = A_t * S_p
F_i = 0.75 * F_p
A_d = math.pi * d ** 2 / 4
sigma = F_i / A_d
check("H-1 proof load F_p (N)", KEY, r"= 34\,800\ \text{N}", 34800, F_p, 0)
check("H-1 preload F_i (kN)", KEY, r"= 26.1\ \text{kN}$", 26.1, F_i / 1000, 1)
check("H-1 area A_d (mm2)", KEY, r"= 78.54\ \text{mm}^2", 78.54, A_d, 2)
check("H-1 shank stress (MPa)", KEY, r"= 332\ \text{MPa}", 332, sigma, 0)
check("table: shank stress (MPa)", KEY, "| Shank stress at mid-grip, load step 1 | 332 MPa", 332, sigma, 0)
check("table: preload (kN)", KEY, "| Contact force between the plates, load step 1 | 26.1 kN", 26.1, F_i / 1000, 1)
check("preload with ISO 898-1's 580 MPa (kN)", KEY, "$F_i = 25.2$ kN; a report", 25.2, 0.75 * A_t * 580 / 1000, 1)

# ------------------------------------------------------------ H-2: bolt stiffness
kb_rod = A_d * E / l
kb_thr = A_d * A_t * E / (A_d * l_t + A_t * l_d)
check("H-2 k_b plain rod (kN/mm)", KEY, r"= 677\ \text{kN/mm}", 677, kb_rod / 1000, 0)
check("H-2 k_b threaded (kN/mm)", KEY, r"= 555\ \text{kN/mm}", 555, kb_thr / 1000, 0)
second("H-2 threaded bolt is the softer one", kb_thr < kb_rod, True)
# second way: series springs, thread length and shank length
second("H-2 series springs", 1 / (1 / (A_t * E / l_t) + 1 / (A_d * E / l_d)), kb_thr, 1e-6)

# ------------------------------------------------------------ H-3: member stiffness
k_m = E * d * A_fit * math.exp(B_fit * d / l)
check("H-3 k_m (kN/mm)", KEY, r"= 2117\ \text{kN/mm}", 2117, k_m / 1000, 0)

# ------------------------------------------------------------ H-4: joint constant, bolt force, separation
C_rod = kb_rod / (kb_rod + k_m)
C_thr = kb_thr / (kb_thr + k_m)
check("H-4 C plain rod", KEY, r"= 0.242$ for the plain rod", 0.242, C_rod, 3)
check("H-4 C threaded", KEY, r"= 0.208$ for the threaded bolt", 0.208, C_thr, 3)
check("table: C plain rod", KEY, "| 0.242 (plain rod), 0.208 (threaded bolt) |", 0.242, C_rod, 3)
check("table: C threaded", KEY, "| 0.242 (plain rod), 0.208 (threaded bolt) |", 0.208, C_thr, 3)
Fb_rod = F_i + C_rod * P
Fb_thr = F_i + C_thr * P
check("H-4 F_b plain rod (kN)", KEY, r"= 29.0\ \text{kN}$ (plain rod)", 29.0, Fb_rod / 1000, 1)
check("H-4 F_b threaded (kN)", KEY, r"= 28.6\ \text{kN}$ (threaded bolt)", 28.6, Fb_thr / 1000, 1)
check("table: F_b plain rod (kN)", KEY, "| 29.0 kN (plain rod), 28.6 kN (threaded bolt) |", 29.0, Fb_rod / 1000, 1)
check("table: F_b threaded (kN)", KEY, "| 29.0 kN (plain rod), 28.6 kN (threaded bolt) |", 28.6, Fb_thr / 1000, 1)
P0_rod = F_i / (1 - C_rod)
P0_thr = F_i / (1 - C_thr)
check("H-4 P_0 plain rod (kN)", KEY, r"= 34.5\ \text{kN}$ (plain rod)", 34.5, P0_rod / 1000, 1)
check("H-4 P_0 threaded (kN)", KEY, r"= 32.9\ \text{kN}$ (threaded bolt)", 32.9, P0_thr / 1000, 1)
check("H-4 P_0 threaded, C rounded first (kN)", KEY, "or 33.0 kN with $C$ rounded", 33.0,
      F_i / (1 - 0.208) / 1000, 1)
# second way: at P_0 the bolt force equals the external load and the clamp force is zero
second("H-4 at P_0 the bolt carries P_0 (rod)", F_i + C_rod * P0_rod, P0_rod, 1e-6)
second("H-4 at P_0 the clamp force is zero (threaded)", F_i - (1 - C_thr) * P0_thr, 0.0, 1e-6)
# equilibrium of the upper plate: bolt force = external load + contact force
Fc = F_i - (1 - C_thr) * P
second("equilibrium of the upper plate at 12 kN", Fb_thr - (P + Fc), 0.0, 1e-6)

# ------------------------------------------------------------ the 30 degree cone at the interface
D_cone = 16 + 2 * 12 * math.tan(math.radians(30))
check("cone diameter at the interface (mm)", KEY, "| 29.9 mm (a 30 degree cone", 29.9, D_cone, 1)
check("handout: cone diameter at the interface (mm)", LAB, r"$16 + 2(12)\tan 30° = 29.9$ mm", 29.9, D_cone, 1)
check("a 10 kN preload in the video: shank stress (MPa)", KEY, r"= 127\ \text{MPa}", 127, 10000 / A_d, 0)

# ------------------------------------------------------------ the August 2026 draft's Ansys values quoted
for text in ("| 0.205 |", "| 0.058 |", "| 0.011 |"):
    present(f"draft Ansys value {text}", KEY, text)
check("Ansys bolt force at 12 kN from C = 0.205 (kN)", KEY, "| 28.6 kN (from 0.205) |", 28.6,
      (F_i + 0.205 * P) / 1000, 1)

# ------------------------------------------------------------ what the tutorial types into Ansys
check("tutorial: preload typed (N)", TUT1, "**Preload = 26100** N", 26100, F_i, 0)
check("tutorial: annulus 11 to 16 mm (mm2)", TUT2, "(106.0 mm²)", 106.0, math.pi * (8 ** 2 - 5.5 ** 2), 1)
check("tutorial: ring 16 to 30 mm (mm2)", TUT2, "(505.8 mm²)", 505.8, math.pi * (15 ** 2 - 8 ** 2), 1)
check("tutorial: rest of the face (mm2)", TUT2, "(5293.1 mm²)", 5293.1, 100 * 60 - math.pi * 15 ** 2, 1)
# second way: the three faces add up to the plate's face less the hole
second("tutorial: three faces = plate face less the 11 mm hole",
       math.pi * (8 ** 2 - 5.5 ** 2) + math.pi * (15 ** 2 - 8 ** 2) + 100 * 60 - math.pi * 15 ** 2,
       100 * 60 - math.pi * 5.5 ** 2, 1e-9)

# ------------------------------------------------------------ numbers the key derives from CalculiX values
kb_ccx, km_ccx, C_ccx = 506.0, 2035.0, 0.194        # kN/mm, kN/mm, as quoted in the key's table
present("key quotes CalculiX k_b", KEY, "| not recorded | 506 kN/mm |")
check("table: k_b plain rod (kN/mm)", KEY, "| 677 kN/mm (plain rod), 555 kN/mm (threaded bolt) |", 677,
      kb_rod / 1000, 0)
check("table: k_b threaded (kN/mm)", KEY, "| 677 kN/mm (plain rod), 555 kN/mm (threaded bolt) |", 555,
      kb_thr / 1000, 0)
present("key quotes CalculiX k_m", KEY, "| not recorded | 2035 kN/mm |")
check("table: k_m (kN/mm)", KEY, "| Member stiffness $k_m$ | 2117 kN/mm |", 2117, k_m / 1000, 0)
present("key quotes CalculiX C, annulus", KEY, "| 0.205 | 0.194 |")
check("CalculiX k_m below Shigley's fit (percent)", KEY, "is 4 percent below Shigley's fit", 4,
      100 * (1 - km_ccx / (k_m / 1000)), 0)
check("CalculiX k_b below A_d E/l (percent)", KEY, "is 25 percent below $A_d E/l$", 25,
      100 * (1 - kb_ccx / (kb_rod / 1000)), 0)
check("rod length with the CalculiX k_b (mm)", KEY, "plain rod about 32 mm long", 32,
      A_d * E / (kb_ccx * 1000), 0)
check("C from the CalculiX stiffnesses", KEY, "stiffnesses give $C = 0.199$", 0.199,
      kb_ccx / (kb_ccx + km_ccx), 3)
check("CalculiX bolt force at 12 kN from its C (kN)", KEY, "| 28.6 kN (from 0.205) | 28.4 kN |", 28.4,
      (F_i + C_ccx * P) / 1000, 1)
second("CalculiX contact force within half a percent of the bolt force", abs(26.2 / 26.1 - 1) < 0.005, True)
check("clamping force left at 12 kN on the annulus, CalculiX C (kN)", KEY, "about 16.4 kN of the", 16.4,
      (F_i - (1 - C_ccx) * P) / 1000, 1)

# the comparison of the two programs, from the values in the key's table
ans = dict(annulus=0.205, ring=0.058, face=0.011)
cal = dict(annulus=0.194, ring=0.047, face=0.030)
present("key quotes CalculiX C, ring", KEY, "| 0.058 | 0.047 |")
present("key quotes CalculiX C, face", KEY, "| 0.011 | 0.030 |")
check("CalculiX below Ansys on the annulus (percent)", KEY, "reads $C$ 5 percent below Ansys", 5,
      100 * (1 - cal["annulus"] / ans["annulus"]), 0)
check("CalculiX below Ansys on the ring", KEY, "CalculiX is lower by about 0.01", 0.01,
      ans["ring"] - cal["ring"], 2)
check("CalculiX above Ansys on the face", KEY, "higher by about 0.02 on the whole face", 0.02,
      cal["face"] - ans["face"], 2)
present("mesh check quoted", KEY, "gives $C = 0.1938$ there against 0.1942")
second("mesh check: the finer mesh moves C by under 1 percent", abs(0.1938 / 0.1942 - 1) < 0.01, True)
second("mesh check: C at both meshes rounds to the table's 0.194", round(0.1938, 3) == round(0.1942, 3) == cal["annulus"], True)
second("ring and face: C under a third of the annulus value, both programs",
       max(c[k] / c["annulus"] for c in (ans, cal) for k in ("ring", "face")) < 1 / 3, True)
second("ring and face: bolt force changes by less than 1 kN over the sweep",
       max(c[k] for c in (ans, cal) for k in ("ring", "face")) * P / 1000 < 1, True)

# ------------------------------------------------------------ CalculiX values against a finished run, if any
try:
    sys.dont_write_bytecode = True            # leave no __pycache__ beside the pages
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import ccx_lab12_bolted_joint as ccx
    runs = {c: ccx.post(c) for c in ("annulus", "ring", "face") if (ccx.RUN_DIR / c / "lab12.dat").is_file()}
except Exception as exc:                      # no numpy, or an unreadable run: skip, do not fail
    print(f"CalculiX results not read ({exc}); those rows skipped")
    runs = {}
for case, text in (("annulus", "| 0.205 | "), ("ring", "| 0.058 | "), ("face", "| 0.011 | ")):
    res = runs.get(case)
    if not res:
        print(f"no finished CalculiX run for the {case} case in the temporary folder; row skipped")
        continue
    slope = ccx.np.polyfit(ccx.P_STEPS, res["fb"][1:], 1)[0]
    line = next((l for l in (WEEK / KEY).read_text().splitlines() if text in l), "")
    written = float(line.split(text)[1].split("|")[0]) if line else float("nan")
    check(f"CalculiX C, {case} (run on this machine)", KEY, text, written, slope, 3)
    if case == "annulus":
        check("CalculiX contact force, step 1 (kN)", KEY, "| 22.5 kN for a 22.5 kN preload | 26.2 kN |",
              26.2, res["fc"][0] / 1000, 1)
        check("CalculiX shank stress (MPa)", KEY, "| not recorded | 332 MPa |", 332, res["shank"][0], 0)
        check("CalculiX k_b (kN/mm)", KEY, "| 506 kN/mm |", 506, res["kb"] / 1000, 0)
        check("CalculiX k_m (kN/mm)", KEY, "| 2035 kN/mm |", 2035, res["km"] / 1000, 0)
        check("CalculiX bolt force at 12 kN (kN)", KEY, "| 28.4 kN |", 28.4, res["fb"][-1] / 1000, 1)
        check("CalculiX C, annulus, to four places (run on this machine)", KEY, "there against 0.1942", 0.1942,
              slope, 4)
        check("CalculiX clamped-zone diameter, step 1 (mm)", KEY, "| 43 to 46 mm (22.5 kN preload) | 37 mm |", 37,
              res["diam"][1]["closed"], 0)
        second("annulus: the clamped zone keeps its size by step 7 (within 1.5 mm)",
               abs(res["diam"][7]["closed"] - res["diam"][1]["closed"]) < 1.5, True)
    else:
        present(f"{case}: clamped zone at step 7", KEY, "shrinks to under 30 mm across")
        second(f"{case}: clamped zone at step 7 under 30 mm", res["diam"][7]["closed"] < 30, True)
    if case == "face":
        check("face: dip of the bolt force up to P = 4 kN (N)", KEY, "by 65 N up to $P = 4$ kN", 65,
              res["fb"][0] - min(res["fb"][1:3]), 0)

w = max(len(r[0]) for r in rows)
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<18} {str(r[2]):>10} {str(r[3]):>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} failures")
sys.exit(1 if failures else 0)
