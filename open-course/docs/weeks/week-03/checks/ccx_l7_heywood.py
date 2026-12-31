"""CalculiX check of Heywood's K_t for a central hole in a strip (L7).

The L7 page says that Heywood's closed form, K_t = 2 + (1 - d/w)^3 with the
nominal stress on the net section, is within about 2 percent of the exact
elastic result, and slightly low, for d/w up to 0.5. This script reproduces
that with a finite element model and stops with an error if it does not hold.

Model (units mm, N, MPa): a strip of width w = 60 mm with a central hole of
diameter d, pulled by a uniform stress of 50 MPa on its gross section at
x = +-5w, far from the hole. A quarter of the strip is modeled, with symmetry
conditions on the planes x = 0 and y = 0. Steel, E = 200,000 MPa, nu = 0.3.
Elements: CPS8, eight-node plane-stress quadrilaterals. CalculiX expands
plane elements into a layer of solid elements of the section's thickness, so
the section is made thin (0.1 mm) to keep the state plane stress; a thicker
layer reads about 2 percent high at the hole. The mesh is an O-grid around the
hole, graded toward the edge of the hole, and a rectangular block out to the
loaded end.

K_t from the model is the axial stress at the edge of the hole, on the line
across the strip, divided by the net-section stress F/((w - d)t). The force
across the net section is integrated as a check on the stresses.

Running the script writes the input decks to a temporary folder, runs
CalculiX (environment variable CCX, else `ccx` on the PATH; on Ubuntu,
`sudo apt-get install -y calculix-ccx`) with one thread, and prints the
finite element and Heywood values side by side. Each run takes a few seconds.
"""

import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

W = 60.0            # strip width, mm
THICK = 0.1         # section thickness, mm (thin, for plane stress)
S_FAR = 50.0        # gross-section stress at the loaded end, MPa
RATIOS = (0.10, 0.25, 0.50)
N_AROUND, N_RADIAL, N_ALONG = 96, 64, 60   # elements: around 90 degrees, radial, along x
GRADE_RADIAL, GRADE_ALONG = 8.0, 6.0       # last element over first element
CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"


def grade(n_el, ratio):
    """Node positions from 0 to 1 for n_el quadratic elements (with midside
    nodes) whose lengths grow geometrically by `ratio` from first to last."""
    q = ratio ** (1 / max(n_el - 1, 1))
    h = np.array([q ** k for k in range(n_el)])
    h /= h.sum()
    e = np.concatenate([[0.0], np.cumsum(h)])
    out = []
    for k in range(n_el):
        out += [e[k], (e[k] + e[k + 1]) / 2]
    out.append(1.0)
    return np.array(out)


def write_deck(path, d):
    r, hw, length = d / 2, W / 2, 5 * W
    index, coords, elems = {}, [], []

    def node(p):
        key = (round(float(p[0]), 6), round(float(p[1]), 6))
        if key not in index:
            index[key] = len(coords) + 1
            coords.append((float(p[0]), float(p[1])))
        return index[key]

    def quad(g, a, b):
        return [g[a, b], g[a + 2, b], g[a + 2, b + 2], g[a, b + 2],
                g[a + 1, b], g[a + 2, b + 1], g[a + 1, b + 2], g[a, b + 1]]

    # O-grid: from the edge of the hole out to the square of side w/2
    s = grade(N_RADIAL, GRADE_RADIAL)
    th = np.linspace(0.0, math.pi / 2, 2 * N_AROUND + 1)
    g = {}
    for a, sa in enumerate(s):
        for b, tb in enumerate(th):
            inner = np.array([r * math.cos(tb), r * math.sin(tb)])
            if tb <= math.pi / 4 + 1e-12:
                outer = np.array([hw, hw * math.tan(tb)])
            elif tb < math.pi / 2 - 1e-12:
                outer = np.array([hw / math.tan(tb), hw])
            else:
                outer = np.array([0.0, hw])
            g[a, b] = node(inner + sa * (outer - inner))
    for a in range(0, 2 * N_RADIAL, 2):
        for b in range(0, 2 * N_AROUND, 2):
            elems.append(quad(g, a, b))

    # Rectangular block from x = w/2 to the loaded end, sharing the O-grid's nodes
    ys = np.array(sorted({c[1] for c in coords if abs(c[0] - hw) < 1e-9}))
    xs = hw + (length - hw) * grade(N_ALONG, GRADE_ALONG)
    g2 = {}
    for a, xa in enumerate(xs):
        for b, yb in enumerate(ys):
            g2[a, b] = node((xa, yb))
    loaded = []
    for a in range(0, len(xs) - 1, 2):
        for b in range(0, len(ys) - 1, 2):
            elems.append(quad(g2, a, b))
            if a == len(xs) - 3:
                loaded.append(len(elems))     # face 2 of these elements lies on x = 5w

    c = np.array(coords)
    with open(path, "w") as f:
        f.write("*NODE, NSET=NALL\n")
        for i, (x, y) in enumerate(c, 1):
            f.write(f"{i}, {x:.9f}, {y:.9f}, 0.0\n")
        f.write("*ELEMENT, TYPE=CPS8, ELSET=EALL\n")
        for k, e in enumerate(elems, 1):
            f.write(f"{k}, " + ", ".join(map(str, e)) + "\n")
        f.write("*NSET, NSET=ON_X_AXIS\n")
        f.write("\n".join(str(i) for i, p in enumerate(c, 1) if abs(p[1]) < 1e-9) + "\n")
        f.write("*NSET, NSET=ON_Y_AXIS\n")
        f.write("\n".join(str(i) for i, p in enumerate(c, 1) if abs(p[0]) < 1e-9) + "\n")
        f.write("*MATERIAL, NAME=STEEL\n*ELASTIC\n200000., 0.3\n")
        f.write(f"*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n{THICK}\n")
        f.write("*BOUNDARY\nON_X_AXIS, 2, 2\nON_Y_AXIS, 1, 1\n")
        f.write("*STEP\n*STATIC\n*DLOAD\n")
        for k in loaded:
            f.write(f"{k}, P2, {-S_FAR}\n")       # negative pressure: tension
        f.write("*NODE FILE\nS\n*END STEP\n")
    return c, index


def read_stress(frd):
    out = {}
    lines = Path(frd).read_text().splitlines()
    for i, line in enumerate(lines):
        if line.startswith(" -4  STRESS"):
            j = i + 1
            while not lines[j].startswith(" -3"):
                if lines[j].startswith(" -1"):
                    nid = int(lines[j][3:13])
                    out[nid] = float(lines[j][13:25])      # sigma_x
                j += 1
            break
    return out


def run(d, folder):
    job = f"hole_d{d:g}".replace(".", "p")
    c, index = write_deck(Path(folder) / f"{job}.inp", d)
    env = dict(os.environ, OMP_NUM_THREADS="1")
    subprocess.run([CCX, "-i", job], cwd=folder, check=True, env=env,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    sx = read_stress(Path(folder) / f"{job}.frd")
    peak = sx[index[(0.0, round(d / 2, 6))]]          # edge of the hole on x = 0
    on_net = sorted((c[n - 1][1], v) for n, v in sx.items() if abs(c[n - 1][0]) < 1e-9)
    y = np.array([p[0] for p in on_net])
    s = np.array([p[1] for p in on_net])
    force = np.trapezoid(s, y) * THICK                  # half the net section
    return peak, force, len(c)


def main():
    if shutil.which(CCX) is None and not Path(CCX).exists():
        sys.exit(f"CalculiX not found ({CCX}); set CCX or install calculix-ccx")
    rows, ok = [], True
    with tempfile.TemporaryDirectory(prefix="ccx_l7_") as folder:
        for ratio in RATIOS:
            d = ratio * W
            peak, force, nodes = run(d, folder)
            s0 = S_FAR * W / (W - d)                    # net-section stress
            kt_fe = peak / s0
            kt_hey = 2 + (1 - ratio) ** 3
            diff = kt_hey / kt_fe - 1
            f_expected = S_FAR * (W / 2) * THICK
            rows.append((ratio, d, nodes, kt_fe, kt_hey, diff, force / f_expected - 1))
            ok &= -0.025 <= diff <= 0.0                 # within about 2 percent, and low
            ok &= abs(force / f_expected - 1) < 0.005   # the stresses carry the load
    print(f"{'d/w':>5} {'d (mm)':>7} {'nodes':>7} {'K_t, CalculiX':>14} {'K_t, Heywood':>13} "
          f"{'Heywood low by':>15} {'net-section force error':>24}")
    for ratio, d, nodes, kfe, khey, diff, ferr in rows:
        print(f"{ratio:5.2f} {d:7.1f} {nodes:7d} {kfe:14.4f} {khey:13.4f} {-100 * diff:14.2f}% "
              f"{100 * ferr:23.3f}%")
    print("\nHeywood within 2.5 percent of CalculiX and low at every d/w: " + ("yes" if ok else "NO"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
