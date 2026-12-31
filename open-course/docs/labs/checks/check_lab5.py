"""Recompute every number stated in the Lab 5 handout and key and compare it
with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Values that come from a finite element run (the
Fall 2026 Ansys run, and the two CalculiX scripts beside this one) are entered
below as data, and the script checks that the pages quote them and every
ratio and percent built on them correctly. Where it is cheap, a result is also
checked a second way. The key's figure script and the two CalculiX scripts
are read as text, never run, to check that the figure plots these same values
on the scripts' own mesh ladders. Exits non-zero on any mismatch or any text
not found.

Run from anywhere:  python check_lab5.py
"""
import ast
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEEK = HERE.parents[1] / "weeks" / "week-05"
FIGURE = HERE.parent / "figures" / "make_lab05_figures.py"
ROD, CORNER = HERE / "ccx_lab5_notched_rod.py", HERE / "ccx_lab5_sharp_corner.py"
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


def present(label, page, text):
    """Text that must appear on the page (an input or a quoted run value)."""
    global failures
    line = find_line(page, text)
    failures += line is None
    rows.append((label, f"{page}:{line if line else '??'}", "", "",
                 "ok" if line else "NOT FOUND"))


def second(label, value, expected, tol=1e-9):
    """A second-way check that does not depend on any page text."""
    global failures
    ok = abs(value - expected) <= tol
    failures += not ok
    rows.append((label, "(second way)", round(value, 6), round(expected, 6),
                 "ok" if ok else "MISMATCH"))


def literal(path, name):
    """A top-level constant in a script (NAME = value, or one name of a
    tuple assignment), read from its text without running the script."""
    for node in ast.parse(path.read_text()).body:
        if not isinstance(node, ast.Assign):
            continue
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id == name:
                return ast.literal_eval(node.value)
            if isinstance(target, ast.Tuple) and isinstance(node.value, ast.Tuple):
                for t, v in zip(target.elts, node.value.elts):
                    if isinstance(t, ast.Name) and t.id == name:
                        return ast.literal_eval(v)
    raise KeyError(f"{name} is not a constant in {path.name}")


LAB, KEY = "lab-5.md", "lab-5-key.md"

# ------------------------------------------------------------ inputs
D, d, r, length = 24.0, 20.0, 2.0, 150.0      # mm
F = 10_000.0                                  # N
Kt_chart = 2.2                                # the as-taught chart reading
present("Inputs on the handout", LAB, "$D = 24$ mm in diameter and 150 mm long")
present("Groove radius and root", LAB, "of radius $r = 2$ mm at mid-length that leaves a root diameter $d = 20$ mm")
present("Force", LAB, "force $F = 10$ kN pulls it")
check("Groove distance from each end (mm)", LAB, "groove is 75 mm from each end", 75, length / 2, 0)

# ------------------------------------------------------------ hand values
sigma0 = F / (math.pi * d**2 / 4)             # MPa
sigma_gross = F / (math.pi * D**2 / 4)
check("sigma_0, key hand line (MPa)", KEY, r"(20\ \text{mm})^2/4} = 31.8\ \text{MPa}$", 31.8, sigma0, 1)
check("sigma_0, key table (MPa)", KEY, r"| Nominal stress on the net section, $\sigma_0$ | 31.8 MPa |", 31.8, sigma0, 1)
check("sigma_0 to three decimals (MPa)", KEY, "73.825/31.831", 31.831, sigma0, 3)
check("r/d", KEY, "$r/d = 2/20 = 0.10$", 0.10, r / d, 2)
check("D/d", KEY, "$D/d = 24/20 = 1.2$", 1.2, D / d, 1)
check("Chart peak K_t sigma_0 (MPa), key line", KEY, r"2.2 \times 31.8 = 70.0", 70.0, Kt_chart * 31.8, 1)
check("Chart peak in the table (MPa)", KEY, "| 70.0 MPa ($K_t$ of 2.2 from the chart) |", 70.0, Kt_chart * 31.8, 1)
second("sigma_0 times the net area gives F back (N)", sigma0 * math.pi * d**2 / 4, F, 1e-6)

# ------------------------------------------------------------ the Fall 2026 Ansys run
ansys_peak = 73.825                           # MPa, last loop of the recorded run
kt_ansys = ansys_peak / sigma0
present("Ansys peak quoted", KEY, "73.825 MPa on its last loop")
check("Ansys K_t", KEY, "$K_t = 73.825/31.831 = 2.32$", 2.32, kt_ansys, 2)
check("Ansys K_t in the table", KEY, "| 2.32 | 2.32 |", 2.32, kt_ansys, 2)
check("Ansys peak in the table (MPa)", KEY, "| 73.8 MPa, settled at 2 percent |", 73.8, ansys_peak, 1)
check("Ansys K_t above the chart (percent)", KEY, "which is 5.4", 5.4,
      100 * (kt_ansys - Kt_chart) / Kt_chart, 1)
check("Gross-section stress (MPa), common error", KEY, "F/(\\pi D^2/4) = 22.1$ MPa", 22.1, sigma_gross, 1)
check("K_t on the gross section, common error", KEY, "$73.8/22.1 = 3.34$", 3.34, 73.8 / 22.1, 2)
second("K_t on the gross section from unrounded values", ansys_peak / sigma_gross, 3.34, 0.005)
check("Peak with the force typed as 10 N (MPa)", KEY, "is near 0.07 MPa", 0.07, ansys_peak / 1000, 2)
check("K_t from that peak over 31.8 MPa", KEY, "$K_t$ near 0.002", 0.002, ansys_peak / 1000 / 31.8, 3)

# ------------------------------------------------------------ CalculiX, ccx_lab5_notched_rod.py
rod = [73.98, 73.87, 73.83, 73.81, 73.81]     # MPa, h = 0.4 to 0.025 mm at the groove
present("CalculiX rod ladder quoted", KEY, "73.98, 73.87, 73.83, 73.81,")
changes = [100 * (b - a) / a for a, b in zip(rod, rod[1:])]
second("Every rod change under 0.2 percent", float(max(abs(c) for c in changes) < 0.2), 1.0)
check("CalculiX K_t", KEY, "settles at $K_t = 2.32$", 2.32, rod[-1] / sigma0, 2)
check("CalculiX peak in the table (MPa)", KEY, "| 73.8 MPa, finest of five meshes |", 73.8, rod[-1], 1)
check("CalculiX below Ansys (percent)", KEY, "2.32$, 0.02", 0.02, 100 * (ansys_peak - rod[-1]) / ansys_peak, 2)
shank_ccx = 22.103                            # MPa, CalculiX, far from the groove
check("Shank stress, CalculiX (MPa)", KEY, "reads 22.10 MPa", 22.10, shank_ccx, 2)
check("Shank stress, hand F/(pi D^2/4) (MPa)", KEY, "reads 22.10 MPa", 22.10, sigma_gross, 2)
net_force_ccx = 9993.3                        # N, integrated across the net section
check("Net-section force, CalculiX (N)", KEY, "net section is 9,993 N", 9993, net_force_ccx, 0)
second("Net-section force within 0.1 percent of F", float(abs(net_force_ccx - F) / F < 1e-3), 1.0)

# ------------------------------------------------------------ CalculiX, ccx_lab5_sharp_corner.py
corner = [9.63, 11.01, 13.29, 13.97, 17.10]   # MPa, h = 2, 1, 0.5, 0.25, 0.125 mm
present("Corner ladder quoted", KEY, "9.6, 11.0, 13.3, 14.0, 17.1 MPa")
for i, (a, b) in enumerate(zip(corner, corner[1:])):
    second(f"Corner rises at halving {i + 1}", float(b > a), 1.0)
pct = [round(100 * (b - a) / a) for a, b in zip(corner, corner[1:])]
present(f"Corner changes {pct} quoted", KEY,
        f"{pct[0]}, {pct[1]}, {pct[2]} and {pct[3]} percent")
second("No corner change under 2 percent", float(min(pct) >= 2), 1.0)

# ------------------------------------------------------------ mesh ladders and the key's figure
rod_h, corner_h = literal(ROD, "LADDER"), literal(CORNER, "LADDER")
present("Rod ladder ends quoted", KEY, f"{rod_h[0]:g} mm to {rod_h[-1]:g} mm at the groove")
present("Corner ladder ends quoted", KEY, f"halves from {corner_h[0]:g} to {corner_h[-1]:g} mm")
second("Rod ladder halves at every step", float(all(b == a / 2 for a, b in zip(rod_h, rod_h[1:]))), 1.0)
second("Corner ladder halves at every step", float(all(b == a / 2 for a, b in zip(corner_h, corner_h[1:]))), 1.0)
present("Key shows the figure", KEY, "(../../labs/figures/lab05-convergence-histories.png)")
for name, expected in [("GROOVE_H", rod_h), ("GROOVE_PEAK", rod),
                       ("CORNER_H", corner_h), ("CORNER_PEAK", corner),
                       ("F", F), ("d", d), ("KT_CHART", Kt_chart)]:
    second(f"Figure script {name} agrees", float(literal(FIGURE, name) == expected), 1.0)

# ------------------------------------------------------------ report
w = max(len(r[0]) for r in rows)
for label, where, written, computed, status in rows:
    print(f"{label:<{w}}  {where:<16} {str(written):>10} {str(computed):>12}  {status}")
print(f"\n{len(rows)} checks, {failures} failure(s)")
sys.exit(1 if failures else 0)
