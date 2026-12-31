"""Recompute every number stated in Lab 11 and compare it with the pages.

Lab 11 is the thick-walled cylinder and the press fit. Each check names the
page, the exact text that carries the number (the script finds and prints its
line), the value as written, and the value recomputed here from the stated
inputs. Results are also checked a second way where it is cheap: the boundary
conditions of the Lame solution, the general two-material press-fit formula,
the radial displacements of hub and shaft against the interference, the von
Mises stress from all three principal stresses, and the geometry of the start
files read from the STEP files themselves. Exits non-zero on any mismatch or
any text or file not found.

The CalculiX values on the key are the ones printed by
ccx_lab11_cylinder_pressfit.py, which sits beside this script; they are typed
in below (CCX) so that every percent and ratio the key quotes from them is
recomputed. Run that script again if the model changes, and update CCX.

Run from anywhere:  python check_lab11.py
"""
import math
import re
import sys
from pathlib import Path

import numpy as np

OC = Path(__file__).resolve().parents[3]          # open-course/
ROOT = OC.parent                                  # the repository
rows, failures = [], 0


def find_line(page, text):
    path = OC / page
    if not path.exists():
        return None
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if text in line:
            return n
    return None


def record(label, where, written, computed, ok):
    global failures
    failures += not ok
    rows.append((label, where, written, computed, "ok" if ok else "MISMATCH"))


def check(label, page, text, written, computed, decimals):
    """written: the number as printed; computed: recomputed here; decimals:
    the digits printed after the point, so the tolerance is half the last
    digit."""
    line = find_line(page, text)
    tol = 0.5 * 10 ** (-decimals) + 1e-9
    ok = line is not None and abs(written - computed) <= tol
    record(label, f"{Path(page).name}:{line if line else '??'}", written,
           round(computed, decimals + 2), ok)


def below(label, page, text, written, computed):
    """A bound such as 'less than 0.3 percent': computed must not exceed it."""
    line = find_line(page, text)
    ok = line is not None and computed <= written
    record(label, f"{Path(page).name}:{line if line else '??'}", f"<= {written}",
           round(computed, 3), ok)


def second(label, value, expected, tol=1e-9):
    """A second-way check that does not depend on any page text."""
    ok = abs(value - expected) <= tol
    record(label, "(second way)", round(value, 6), round(expected, 6), ok)


def step_bodies(name):
    """Bounding box (xmin, xmax, ymin, ymax) of each body in a start file,
    from the three-coordinate points after each surface model."""
    path = ROOT / "labs" / "geometry" / name
    if not path.exists():
        record(f"start file {name}", "(not found)", "", "", False)
        return []
    boxes = []
    for chunk in path.read_text().split("SHELL_BASED_SURFACE_MODEL")[1:]:
        pts = [tuple(float(v) for v in m.group(1).split(","))
               for m in re.finditer(r"CARTESIAN_POINT\('[^']*',\(([^)]*)\)\)", chunk)]
        xy = np.array([p[:2] for p in pts if len(p) == 3])
        boxes.append((xy[:, 0].min(), xy[:, 0].max(), xy[:, 1].min(), xy[:, 1].max()))
    return boxes


WEEK = "docs/weeks/week-11/"
LAB, KEY = WEEK + "lab-11.md", WEEK + "lab-11-key.md"
TUT = "gitbuilding/lab-11-pressure-vessel-press-fit/"
T1, T2 = TUT + "01-the-thick-walled-cylinder.md", TUT + "02-the-press-fit.md"

# --------------------------------------------------- inputs on the handout
E, nu = 200_000.0, 0.3                    # MPa
ri, ro_c, pi_ = 50.0, 80.0, 40.0          # cylinder: mm, mm, MPa
ro, l, R, delta = 50.0, 40.0, 25.0, 0.05  # press fit: mm
Sy, mu = 420.0, 0.2
check("E (GPa)", LAB, r"$E = 200$ GPa and $\nu = 0.3$", 200, E / 1000, 0)
check("cylinder r_i (mm)", LAB, r"inner radius $r_i = 50$ mm", 50, ri, 0)
check("cylinder r_o (mm)", LAB, r"$r_o = 80$ mm, with internal pressure", 80, ro_c, 0)
check("cylinder p_i (MPa)", LAB, r"pressure $p_i = 40$ MPa", 40, pi_, 0)
check("hub r_o (mm)", LAB, r"a hub of outer radius $r_o = 50$ mm", 50, ro, 0)
check("hub length l (mm)", LAB, r"length $l = 40$ mm", 40, l, 0)
check("interface radius R (mm)", LAB, r"interface radius $R = 25$ mm", 25, R, 0)
check("radial interference (mm)", LAB, r"interference $\delta = 0.05$ mm", 0.05, delta, 2)
check("yield strength (MPa)", LAB, r"$S_y = 420$ MPa", 420, Sy, 0)
check("friction coefficient", LAB, r"coefficient $f = 0.2$", 0.2, mu, 1)
check("pressure in step 2 (MPa)", LAB, "Apply 40 MPa to the bore edge", 40, pi_, 0)
check("cylinder wall in step 1 (mm)", LAB, "a 30 by 50 mm rectangle", 30, ro_c - ri, 0)
check("drawn shaft radius in step 4 (mm)", LAB, "a shaft drawn at radius 25.05 mm",
      25.05, R + delta, 2)
check("hub bore in step 4 (mm)", LAB, "a hub from radius 25.00 to 50 mm, 40 mm long",
      25.00, R, 2)
check("overlap in step 4 (mm)", LAB, "The 0.05 mm overlap of the two bodies", 0.05, delta, 2)
check("key: radial, not diametral (mm)", KEY, "The formula uses the radial interference, 0.05 mm",
      0.05, delta, 2)

# ------------------------------------- the start files agree with the pages
cyl = step_bodies("lab11-cylinder-axisym.step")
fit = step_bodies("lab11-pressfit-axisym.step")
if len(cyl) == 1 and len(fit) == 2:
    (cx0, cx1, cy0, cy1), = cyl
    shaft, hub = sorted(fit)                                   # shaft starts at x = 0
    check("STEP cylinder bore (mm)", T1, "from X = 50 to 80 mm and Y = 0 to 50 mm", 50, cx0, 0)
    check("STEP cylinder outside (mm)", T1, "from X = 50 to 80 mm and Y = 0 to 50 mm", 80, cx1, 0)
    check("STEP cylinder length (mm)", T1, "It is a 30 by 50 mm rectangle", 50, cy1 - cy0, 0)
    check("path at mid-length (mm)", T1, "X = 50, Y = 25 and the end point to X = 80, Y = 25",
          25, (cy0 + cy1) / 2, 0)
    check("STEP shaft radius (mm)", T2, "the shaft, X = 0 to 25.05 mm and Y = 0 to 60 mm",
          25.05, shaft[1], 2)
    check("STEP shaft length (mm)", T2, "the shaft, X = 0 to 25.05 mm and Y = 0 to 60 mm",
          60, shaft[3] - shaft[2], 0)
    check("STEP hub bore (mm)", T2, "the hub, X = 25.00 to 50 mm and Y = 10 to 50 mm",
          25.00, hub[0], 2)
    check("STEP hub outside (mm)", T2, "the hub, X = 25.00 to 50 mm and Y = 10 to 50 mm",
          50, hub[1], 0)
    check("STEP hub length (mm)", LAB, "a hub from radius 25.00 to 50 mm, 40 mm long",
          40, hub[3] - hub[2], 0)
    check("STEP overlap (mm)", T2, "The 0.05 mm overlap is the interference", 0.05,
          shaft[1] - hub[0], 2)
    check("hub mid-length (mm)", T2, "at mid-length (Y = 30 mm)", 30, (hub[2] + hub[3]) / 2, 0)
    second("STEP hub centered on the shaft (mm)", (hub[2] + hub[3]) / 2,
           (shaft[2] + shaft[3]) / 2)
    check("STEP shaft length in step 4 (mm)", LAB, "radius 25.05 mm, 60 mm",
          60, shaft[3] - shaft[2], 0)
else:
    record("start files: one cylinder body and two press-fit bodies", "(STEP)",
           f"{len(cyl)}, {len(fit)}", "1, 2", False)

# ------------------------------------------------------ H-1, the cylinder
A = pi_ * ri ** 2 / (ro_c ** 2 - ri ** 2)


def lame(r):
    return A * (1 + ro_c ** 2 / r ** 2), A * (1 - ro_c ** 2 / r ** 2)


st_i, sr_i = lame(ri)
st_o, sr_o = lame(ro_c)
check("H-1 Lame factor (MPa)", KEY, r"{6400 - 2500} = 25.64\ \text{MPa}$", 25.64, A, 2)
check("H-1 bore hoop (MPa)", KEY, r"(1 + 6400/2500) = 91.3\ \text{MPa}$", 91.3, st_i, 1)
check("H-1 bore radial (MPa)", KEY, r"(1 - 6400/2500) = -40.0\ \text{MPa}$, which is", -40.0, sr_i, 1)
check("H-1 outside hoop (MPa)", KEY, r"25.64\,(1 + 1) = 51.3\ \text{MPa}$", 51.3, st_o, 1)
check("table: bore hoop (MPa)", KEY, "| Hoop stress at the bore | 91.3 MPa |", 91.3, st_i, 1)
check("table: outside hoop (MPa)", KEY, "| Hoop stress at the outside | 51.3 MPa |", 51.3, st_o, 1)
check("table: bore radial (MPa)", KEY, "| Radial stress at the bore | -40.0 MPa |", -40.0, sr_i, 1)
second("radial stress at the outside is zero", sr_o, 0.0)
second("radial stress at the bore is -p_i", sr_i, -pi_)
second("sigma_t + sigma_r is the same at bore and outside", st_i + sr_i, st_o + sr_o)
# Held ends: plane strain, so the axial stress is nu (sigma_t + sigma_r).
sz = nu * (st_i + sr_i)
vm3 = lambda s1, s2, s3: math.sqrt(((s1 - s2) ** 2 + (s2 - s3) ** 2 + (s3 - s1) ** 2) / 2)
check("held ends: sigma_t + sigma_r (MPa)", KEY, r"0.3(51.28) = 15.4$ MPa", 51.28, st_i + sr_i, 2)
check("held ends: axial stress (MPa)", KEY, r"0.3(51.28) = 15.4$ MPa", 15.4, sz, 1)
check("held ends: bore von Mises (MPa)", KEY, "von Mises stress is 114.2 MPa against 116.5 MPa", 114.2,
      vm3(st_i, sr_i, sz), 1)
check("open ends: bore von Mises (MPa)", KEY, "against 116.5 MPa for an open-ended", 116.5,
      vm3(st_i, sr_i, 0.0), 1)
check("common error: Y read as hoop (MPa)", KEY, "gives the 15 MPa axial stress", 15, sz, 0)

# ---------------------------------------------------- H-2, the press fit
p = E * delta * (ro ** 2 - R ** 2) / (2 * R * ro ** 2)
st_h = p * (ro ** 2 + R ** 2) / (ro ** 2 - R ** 2)
Fn = 2 * math.pi * R * l * p                               # N
check("H-2 interface pressure (MPa)", KEY, r"{2(25)(2500)} = 150\ \text{MPa}$", 150, p, 0)
check("H-2 hub-bore hoop (MPa)", KEY, r"{2500 - 625} = 250\ \text{MPa}$", 250, st_h, 0)
check("H-2 normal force (N)", KEY, r"= 942\,000\ \text{N} = 942\ \text{kN}$", 942_000, Fn, -3)
check("H-2 normal force (kN)", KEY, r"= 942\,000\ \text{N} = 942\ \text{kN}$", 942, Fn / 1000, 0)
check("table: pressure (MPa)", KEY, "| Contact pressure at mid-length | 150 MPa |", 150, p, 0)
check("table: normal force (kN)", KEY, "| Total normal contact force | 942 kN |", 942, Fn / 1000, 0)
check("table: hub-bore hoop (MPa)", KEY, "| Hoop stress at the hub bore, mid-length | 250 MPa |",
      250, st_h, 0)
# Second way: Shigley's general two-material form with a solid shaft.
ri_s = 0.0
p_general = delta / (R / E * ((ro ** 2 + R ** 2) / (ro ** 2 - R ** 2) + nu)
                     + R / E * ((R ** 2 + ri_s ** 2) / (R ** 2 - ri_s ** 2) - nu))
second("p from the two-material formula, solid shaft (MPa)", p_general, p)
# Second way: the hub bore grows and the shaft surface shrinks by delta in all.
u_hub = R / E * (st_h - nu * (-p))                         # plane stress, sigma_z = 0
u_shaft = R / E * (-p - nu * (-p))                         # solid shaft: sigma_t = sigma_r = -p
second("u_hub - u_shaft = delta (mm)", u_hub - u_shaft, delta)
second("hub-bore hoop from the Lame factor of the hub (MPa)",
       p * R ** 2 / (ro ** 2 - R ** 2) * (1 + ro ** 2 / R ** 2), st_h)
second("F_n as pressure times the interface area (N)", p * (2 * math.pi * R) * l, Fn)
check("common error: diametral interference (MPa)", KEY, "300 MPa. The formula uses the radial",
      300, E * (2 * delta) * (ro ** 2 - R ** 2) / (2 * R * ro ** 2), 0)

# ------------------------------------------------ H-3 and H-4 at the hub bore
vm = math.sqrt(st_h ** 2 - st_h * (-p) + p ** 2)
n = Sy / vm
T = mu * Fn * R                                            # N mm
check("H-3 von Mises (MPa)", KEY, r"+ 150^2} = 350\ \text{MPa}$", 350, vm, 0)
check("H-3 factor of safety", KEY, "$n = 420/350 = 1.2$", 1.2, n, 1)
check("table: von Mises (MPa)", KEY, "| Von Mises stress at the hub bore, mid-length | 350 MPa |",
      350, vm, 0)
second("von Mises from the three principal stresses (MPa)", vm3(st_h, -p, 0.0), vm)
check("H-4 torque (N mm, x 10^6)", KEY, r"= 4.71 \times 10^6\ \text{N mm}", 4.71, T / 1e6, 2)
check("H-4 torque (kN m)", KEY, r"= 4.71\ \text{kN m}$", 4.71, T / 1e6, 2)
check("common error: the 4.7 kN m claim", KEY, "proves the fit carries 4.7 kN m", 4.7, T / 1e6, 1)
second("T = mu p (2 pi R l) R (N mm)", mu * p * 2 * math.pi * R * l * R, T)

# --------------------------- the model values the key quotes, and its ratios
# As printed by ccx_lab11_cylinder_pressfit.py (cylinder at the 1 mm mesh,
# press fit at the 0.125 mm contact mesh unless the name ends in 25, for
# 0.25 mm), and the August 2026 draft's Ansys reference runs. sz_bore, u_bore, sr_bore
# and hoop_exact are the axial stress, radial displacement, radial stress and
# hoop stress at the hub-bore node at mid-length, one shaft end held, read
# from the CalculiX result file.
CCX = {
    "ends": dict(mid=152.2, at2=178.8, F=1024, hoop=275, vm=371, peak25=646, peak125=783,
                 sy=-67.8),
    "oneend": dict(mid=150.3, at2=167.0, F=979, hoop=268, vm=362, peak25=408, peak125=494,
                   sy=-21.7, mid25=150.2, at2_25=167.0, F25=979, hoop25=267, vm25=362,
                   sz_bore=60.3, u_bore=0.03683, hoop_exact=267.5, sr_bore=-150.4),
    "mid25": dict(mid=149.4, at2=166.5, F=975, hoop=266, vm=360, peak=413),
    "cyl1": dict(hoop_i=91.28, hoop_o=51.28, radial=-39.97),
}
ANSYS = dict(mid=151.9, at2=179.4, F=1020, hoop=274, vm=370, peak25=406, peak125=497,
             hoop_i=91.27, hoop_o=51.28, radial=-39.99)
one, ends, midr, cyl1 = CCX["oneend"], CCX["ends"], CCX["mid25"], CCX["cyl1"]
pct = lambda a, b: (a / b - 1) * 100
GRADED = ("mid", "at2", "F", "hoop", "vm")

# The key's note on the end-face peak, both programs held the same way
for v, k in ((646, "peak25"), (783, "peak125")):
    check(f"note: CalculiX both ends, {k} (MPa)", KEY, "with both shaft ends held, CalculiX reads about 1.6 times Ansys (646 and", v, ends[k], 0) if v == 646 else \
    check(f"note: CalculiX both ends, {k} (MPa)", KEY, "783 MPa against 406 and 497 MPa", v, ends[k], 0)
check("note: Ansys peak at 0.25 mm (MPa)", KEY, "783 MPa against 406 and 497 MPa", 406, ANSYS["peak25"], 0)
check("note: Ansys peak at 0.125 mm (MPa)", KEY, "783 MPa against 406 and 497 MPa", 497, ANSYS["peak125"], 0)
check("note: the ratio, about 1.6", KEY, "with both shaft ends held, CalculiX reads about 1.6 times Ansys", 1.6,
      0.5 * (ends["peak25"] / ANSYS["peak25"] + ends["peak125"] / ANSYS["peak125"]), 1)
check("note: CalculiX one end, 0.25 mm (MPa)", KEY, "reads 408 and 494 MPa", 408, one["peak25"], 0)
check("note: CalculiX one end, 0.125 mm (MPa)", KEY, "reads 408 and 494 MPa", 494, one["peak125"], 0)

# The tables, cell by cell.
for name, hand, k, dec in [("Hoop stress at the bore", "91.3", "hoop_i", 2),
                           ("Hoop stress at the outside", "51.3", "hoop_o", 2),
                           ("Radial stress at the bore", "-40.0", "radial", 2)]:
    row = f"| {name} | {hand} MPa | {ANSYS[k]:.{dec}f} MPa | {cyl1[k]:.{dec}f} MPa |"
    line = find_line(KEY, row)
    record(f"cylinder row as recorded: {name}", f"lab-11-key.md:{line if line else '??'}",
           "row", "recorded", line is not None)
    second(f"cylinder {name}: CalculiX within 0.1 percent of hand", float(abs(pct(
        cyl1[k], {"hoop_i": st_i, "hoop_o": st_o, "radial": sr_i}[k])) <= 0.1), 1.0)
fit_rows = [("| Contact pressure at mid-length | 150 MPa |", "mid", "{:.1f}", "MPa"),
            ("| Contact pressure 2 mm in from a hub end | |", "at2", "{:.1f}", "MPa"),
            ("| Total normal contact force | 942 kN |", "F", "{:.0f}", "kN"),
            ("| Hoop stress at the hub bore, mid-length | 250 MPa |", "hoop", "{:.0f}", "MPa"),
            ("| Von Mises stress at the hub bore, mid-length | 350 MPa |", "vm", "{:.0f}", "MPa")]
for head, k, f, unit in fit_rows:
    row = head + "".join(f" {f.format(v[k])} {unit} |" for v in (ANSYS, ends, one))
    line = find_line(KEY, row)
    record(f"press-fit row as recorded: {k}", f"lab-11-key.md:{line if line else '??'}",
           "row", "recorded", line is not None)
row = "0.125 mm contact mesh | |" + "".join(
    f" {v['peak25']}, {v['peak125']} MPa |" for v in (ANSYS, ends, one))
line = find_line(KEY, row)
record("press-fit row as recorded: end-face peak", f"lab-11-key.md:{line if line else '??'}",
       "row", "recorded", line is not None)

# The paragraph under the tables.
below("Ansys and CalculiX, both ends held, agree within (percent)", KEY,
      "Held the same way, the two programs agree within",
      1.0, max(abs(pct(ANSYS[k], ends[k])) for k in GRADED))
check("CalculiX peak over Ansys peak, 0.25 mm", KEY, "CalculiX reads about 1.6 times Ansys",
      1.6, ends["peak25"] / ANSYS["peak25"], 1)
check("CalculiX peak over Ansys peak, 0.125 mm", KEY, "CalculiX reads about 1.6 times Ansys",
      1.6, ends["peak125"] / ANSYS["peak125"], 1)
growth = [pct(v["peak125"], v["peak25"]) for v in (ANSYS, ends, one)]
line = find_line(KEY, "21 to 22 percent from the 0.25 to the 0.125 mm mesh")
record("peak growth, 0.25 to 0.125 mm, every run (percent)",
       f"lab-11-key.md:{line if line else '??'}", "21 to 22",
       f"{min(growth):.1f} to {max(growth):.1f}",
       line is not None and min(growth) >= 20.5 and max(growth) < 22.5)

# The two supports, and the symmetry-plane run.
check("shaft axial stress, both ends held (MPa)", KEY, "a mean axial compression of 67.8 MPa",
      67.8, -ends["sy"], 1)
check("shaft axial stress, one end held (MPa)", KEY, "against 21.7 MPa with one end held",
      21.7, -one["sy"], 1)
check("2 mm station, both ends held over one (percent)", KEY,
      "7 percent higher. The handout holds one end only", 7, pct(ends["at2"], one["at2"]), 0)
below("symmetry-plane run against the one-end run (percent)", KEY,
      "agrees with it within", 1.0,
      max(abs(pct(midr[k], one[k2])) for k, k2 in
          [("mid", "mid25"), ("at2", "at2_25"), ("F", "F25"), ("hoop", "hoop25"), ("vm", "vm25")]))
second("the end-face peak is the exception: symmetry run off by more than 1 percent",
       float(abs(pct(midr["peak"], one["peak25"])) > 1.0), 1.0)

# Why the press fit differs from H-2.
check("total force above F_n (percent)", KEY, "total force reads 3.9 percent above", 3.9,
      pct(one["F"] * 1000, Fn), 1)
check("hub-bore hoop above H-2 (percent)", KEY, "7 percent above H-2 for another reason", 7,
      pct(one["hoop"], st_h), 0)
check("hub-bore axial stress at mid-length (MPa)", KEY, "carries about 60 MPa of", 60,
      one["sz_bore"], 0)
below("hub-bore radial growth against the hand value (percent)", KEY,
      "hand value within 0.2 percent", 0.2, abs(pct(one["u_bore"], u_hub)))
check("nu sigma_z added to the hoop stress (MPa)", KEY, r"$\nu\sigma_z \approx 18$ MPa", 18,
      nu * one["sz_bore"], 0)
second("model hoop = E u/R + nu (sigma_r + sigma_z) at the hub bore (MPa)",
       E * one["u_bore"] / R + nu * (one["sr_bore"] + one["sz_bore"]), one["hoop_exact"], 0.5)
second("H-2 hoop + nu sigma_z = the model's hoop, within the 0.2 percent of growth (MPa)",
       st_h + nu * one["sz_bore"], one["hoop_exact"], 1.0)

# The decision and the mesh check.
check("torque from the model's force (N mm, x 10^6)", KEY,
      r"$T = (0.2)(979\,000)(25) = 4.9 \times 10^6$ N mm", 4.9, mu * one["F"] * 1000 * R / 1e6, 1)
check("that torque above H-4 (percent)", KEY, "3.9 percent above H-4", 3.9,
      pct(mu * one["F"] * 1000 * R, T), 1)
check("2 mm station over mid-length", KEY, "2 mm in reads about", 1.11, one["at2"] / one["mid"], 2)
check("H-3 factor of safety carried to the 2 mm station", KEY, "about 1.08; scaling the model", 1.08,
      n / (one["at2"] / one["mid"]), 2)
check("model von Mises at mid-length, one end held (MPa)", KEY, "von Mises stress (362 MPa)", 362, one["vm"], 0)
check("factor of safety from the model's von Mises at the 2 mm station", KEY, "gives about 1.04, also accepted",
      1.04, Sy / (one["vm"] * one["at2"] / one["mid"]), 2)
check("shaft overhang past each hub end (mm)", KEY, "the shaft runs 10 mm past each end", 10, (60 - l) / 2, 0)
check("mesh check: mid-length at 0.25 mm (MPa)", KEY, "pressure from 150.2 to 150.3 MPa",
      150.2, one["mid25"], 1)
check("mesh check: mid-length at 0.125 mm (MPa)", KEY, "pressure from 150.2 to 150.3 MPa",
      150.3, one["mid"], 1)
check("mesh check: 2 mm station at both meshes (MPa)", KEY, "(167.0 MPa) and the total force (979 kN)", 167.0,
      0.5 * (one["at2"] + one["at2_25"]), 1)
second("mesh check: 2 mm station unchanged", one["at2"], one["at2_25"])
check("mesh check: total force at both meshes (kN)", KEY, "the total force (979 kN)", 979,
      0.5 * (one["F"] + one["F25"]), 0)
second("mesh check: total force unchanged", one["F"], one["F25"])
check("mesh check: the peak grows (percent)", KEY, "grows by 21 percent (408 to 494 MPa)", 21,
      pct(one["peak125"], one["peak25"]), 0)

# The tutorial's note on the earlier video, which held both shaft ends.
check("video: pressure near the hub ends lower (percent)", TUT + "index.md",
      "about 7 percent lower than the video's", 7, -pct(one["at2"], ANSYS["at2"]), 0)
check("video: this version's force over hand (percent)", TUT + "index.md",
      "about 4 percent over the hand value rather than 8", 4, pct(one["F"] * 1000, Fn), 0)
check("video: the earlier force over hand (percent)", TUT + "index.md",
      "about 4 percent over the hand value rather than 8", 8, pct(ANSYS["F"] * 1000, Fn), 0)

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<34} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<34} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
