"""Independent CalculiX check of the Lab 3 cantilevers (shear against bending).

Model (units mm, N, MPa): a steel beam of square section, b = h = 100 mm, and
length l along x, with E = 200,000 MPa and nu = 0.3 (Ansys Structural Steel).
Every node on the face x = 0 is fixed in all three translations (the Ansys
Fixed Support). The face x = l carries a uniform traction in -y that adds up to
F = 100 N (the Ansys Force on a face), applied as consistent nodal loads of the
8-node element faces. The section is centered: y runs from -50 to 50 mm through
the depth and z from -50 to 50 mm across the width.

Mesh: structured quadratic hexahedra (C3D20R, the analog of the Ansys 20-node
brick), 20 mm long as in the lab, and six through the depth and the width
(16.7 mm) rather than the lab's five, so that nodes sit on the neutral axis and
on the middle plane of the width, where the readings below are taken.

For each length the script prints the hand values next to:
  - the largest bending stress sigma_x anywhere (the Ansys "Maximum");
  - sigma_x on the top face one depth (100 mm) from the wall, against the
    beam formula at that section, 6 F (l - x) / (b h^2), where the beam is long
    enough to have such a section, and along the tutorial's top-face path
    (middle of the width) the ratio of sigma_x to that formula near each end
    and its largest departure from 1 between 40 mm from the wall and 60 mm
    short of the loaded end;
  - tau_xy at mid-length on the neutral axis, at the middle of the width (the
    tutorial's path, z = 0) and on a side face (z = 50 mm), and the average
    across the width;
  - the most negative and most positive tau_xy anywhere (with the load in -y,
    tau_xy is negative through the beam, so the largest shear stress is the
    Minimum of the Ansys result).
With --refine it also solves one length at half the element size, to show that
the overall maximum at the fixed face grows with refinement while the reading
one depth from the wall does not.

Running it writes the input decks to a scratch folder under a temporary folder,
runs CalculiX if it is found (environment variable CCX, else `ccx` on the
PATH; on Ubuntu, `sudo apt-get install -y calculix-ccx`) on one thread, and
prints the comparison. Hand values: sigma_max = 6 F l / (b h^2) at the wall and
tau_max = 3 F / (2 b h) on the neutral axis.
"""

import argparse
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

B = H = 100.0      # mm, width and depth
F = 100.0          # N, total transverse load, applied in -y
E = 200000.0       # MPa
NU = 0.3
CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_DIR = Path(tempfile.gettempdir()) / "ccx-lab3-beams"

# Lattice offsets (di, dj, dk) of the 20 nodes of a C3D20R element, in
# CalculiX order: corners 1-8, then mid-edge nodes 9-20. i runs along x
# (length), j along y (depth), k along z (width).
C3D20_OFFSETS = np.array([
    (0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0),
    (0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2),
    (1, 0, 0), (2, 1, 0), (1, 2, 0), (0, 1, 0),
    (1, 0, 2), (2, 1, 2), (1, 2, 2), (0, 1, 2),
    (0, 0, 1), (2, 0, 1), (2, 2, 1), (0, 2, 1),
])


def build_mesh(length, size, n_sec):
    """Nodes and C3D20R connectivity of a box l x h x b: elements about `size` mm
    long, n_sec (even) elements through the depth and through the width."""
    nx = max(1, math.ceil(length / size - 1e-9))
    ny = nz = n_sec
    xs = np.linspace(0.0, length, 2 * nx + 1)
    ys = np.linspace(-H / 2, H / 2, 2 * ny + 1)
    zs = np.linspace(-B / 2, B / 2, 2 * nz + 1)
    ii, jj, kk = np.meshgrid(np.arange(2 * nx + 1), np.arange(2 * ny + 1),
                             np.arange(2 * nz + 1), indexing="ij")
    used = (ii % 2 + jj % 2 + kk % 2) <= 1        # serendipity: no face or body centers
    number = np.zeros(used.shape, dtype=np.int64)
    number[used] = np.arange(1, used.sum() + 1)
    nodes = np.column_stack([xs[ii[used]], ys[jj[used]], zs[kk[used]]])
    conn = []
    for i in range(nx):
        for j in range(ny):
            for k in range(nz):
                o = C3D20_OFFSETS + (2 * i, 2 * j, 2 * k)
                conn.append(number[o[:, 0], o[:, 1], o[:, 2]])
    conn = np.array(conn)
    if np.any(conn == 0):
        sys.exit("mesh error: an element uses a node that was not created")
    return nodes, conn, (nx, ny, nz), number


def end_face_loads(number, nx, ny, nz, ys, zs):
    """Consistent nodal loads (N, in y) of a uniform traction on the face x = l."""
    loads = {}
    i = 2 * nx
    for j in range(ny):
        for k in range(nz):
            area = (ys[2 * j + 2] - ys[2 * j]) * (zs[2 * k + 2] - zs[2 * k])
            t_area = -F * area / (B * H)            # this face's share of the load
            corners = [(2 * j, 2 * k), (2 * j + 2, 2 * k), (2 * j + 2, 2 * k + 2), (2 * j, 2 * k + 2)]
            mids = [(2 * j + 1, 2 * k), (2 * j + 2, 2 * k + 1), (2 * j + 1, 2 * k + 2), (2 * j, 2 * k + 1)]
            for (a, c) in corners:
                n = number[i, a, c]
                loads[n] = loads.get(n, 0.0) - t_area / 12
            for (a, c) in mids:
                n = number[i, a, c]
                loads[n] = loads.get(n, 0.0) + t_area / 3
    return loads


def write_inp(path, nodes, conn, fixed, loads, title):
    with open(path, "w") as f:
        f.write(f"*HEADING\n{title}\n")
        f.write("*NODE, NSET=NALL\n")
        for n, (x, y, z) in enumerate(nodes, start=1):
            f.write(f"{n}, {x:.12g}, {y:.12g}, {z:.12g}\n")
        f.write("*ELEMENT, TYPE=C3D20R, ELSET=EALL\n")
        for e, c in enumerate(conn, start=1):
            f.write(f"{e}, " + ", ".join(map(str, c[:15])) + ",\n")
            f.write(", ".join(map(str, c[15:])) + "\n")
        f.write("*NSET, NSET=FIXED\n")
        for k in range(0, len(fixed), 10):
            f.write(", ".join(str(v) for v in fixed[k:k + 10]) + "\n")
        f.write(f"*MATERIAL, NAME=STEEL\n*ELASTIC\n{E:g}, {NU:g}\n")
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n")
        f.write("*STEP\n*STATIC\n*BOUNDARY\nFIXED, 1, 3\n*CLOAD\n")
        for n, v in sorted(loads.items()):
            f.write(f"{n}, 2, {v:.12g}\n")
        f.write("*NODE FILE\nU\n*EL FILE\nS\n*NODE PRINT, NSET=FIXED, TOTALS=ONLY\nRF\n")
        f.write("*END STEP\n")


def read_frd(path):
    """Nodal result blocks of a CalculiX .frd file: {name: {node: values}}."""
    out, name = {}, None
    with open(path) as f:
        for line in f:
            tag = line[:3]
            if tag == " -4":
                name = line.split()[1]
                out[name] = {}
            elif tag == " -3":
                name = None
            elif tag == " -1" and name is not None:
                line = line.rstrip("\n")
                ncomp = (len(line) - 13) // 12
                out[name][int(line[3:13])] = [float(line[13 + 12 * i:25 + 12 * i])
                                              for i in range(ncomp)]
    return out


def ccx_env():
    env = dict(os.environ)
    env["OMP_NUM_THREADS"] = "1"   # threaded runs were not repeatable (PATTERN.md)
    return env


def solve(length, size, n_sec):
    nodes, conn, (nx, ny, nz), number = build_mesh(length, size, n_sec)
    xs = np.linspace(0.0, length, 2 * nx + 1)
    ys = np.linspace(-H / 2, H / 2, 2 * ny + 1)
    zs = np.linspace(-B / 2, B / 2, 2 * nz + 1)
    fixed = np.nonzero(np.abs(nodes[:, 0]) < 1e-9)[0] + 1
    loads = end_face_loads(number, nx, ny, nz, ys, zs)
    if abs(sum(loads.values()) + F) > 1e-9:
        sys.exit("load error: the nodal loads do not add up to F")
    job = f"beam_{int(round(length))}mm_{size:g}_{n_sec}"
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    write_inp(RUN_DIR / f"{job}.inp", nodes, conn, fixed, loads,
              f"Lab 3 cantilever l = {length:g} mm, {size:g} mm C3D20R, {n_sec} through the section")
    t0 = time.time()
    with open(RUN_DIR / f"{job}.log", "w") as log:
        proc = subprocess.run([CCX, "-i", job], cwd=RUN_DIR, env=ccx_env(),
                              stdout=log, stderr=subprocess.STDOUT)
    frd = RUN_DIR / f"{job}.frd"
    if proc.returncode != 0 or not frd.is_file():
        sys.exit(f"ccx failed (exit {proc.returncode}); see {RUN_DIR / (job + '.log')}")
    res = read_frd(frd)
    ids = np.arange(1, len(nodes) + 1)
    S = np.array([res["STRESS"][i][:6] for i in ids])  # xx yy zz xy yz zx
    U = np.array([res["DISP"][i][:3] for i in ids])
    return nodes, S, U, len(conn), time.time() - t0


def simpson(f, x):
    """Integral of nodal values at equally spaced points, odd count (quadratic
    elements: corner, mid-side, corner, ...), by the composite Simpson rule."""
    w = np.ones(len(x))
    w[1:-1:2], w[2:-1:2] = 4.0, 2.0
    return (x[1] - x[0]) / 3.0 * np.dot(w, f)


def near(a, b, tol=1e-6):
    return np.abs(a - b) < tol


def report(length, size, n_sec):
    nodes, S, U, n_el, wall = solve(length, size, n_sec)
    x, y, z = nodes.T
    sig_hand = 6 * F * length / (B * H**2)
    tau_hand = 3 * F / (2 * B * H)
    I = B * H**3 / 12
    defl_hand = F * length**3 / (3 * E * I)
    out = {"l": length, "size": size, "n_sec": n_sec, "elements": n_el, "time": wall,
           "sig_hand": sig_hand, "tau_hand": tau_hand}

    k = int(np.argmax(S[:, 0]))
    out["sig_max"], out["sig_max_at"] = S[k, 0], nodes[k]
    k = int(np.argmin(S[:, 3]))
    out["tau_min"], out["tau_min_at"] = S[k, 3], nodes[k]
    k = int(np.argmax(S[:, 3]))
    out["tau_pos"], out["tau_pos_at"] = S[k, 3], nodes[k]

    # One depth from the wall, top face, if the beam is long enough to have it
    xs = np.unique(np.round(x, 9))
    if length >= 3 * H:
        xr = xs[np.argmin(np.abs(xs - H))]
        top = near(x, xr) & near(y, H / 2)
        out["x_read"] = xr
        out["sig_read_hand"] = 6 * F * (length - xr) / (B * H**2)
        out["sig_read_mid"] = S[top & near(z, 0.0), 0][0]
        out["sig_read_mean"] = S[top, 0].mean()
        # The tutorial's top-face path (middle of the width): sigma_x over the
        # formula near each end, and the largest departure in between.
        path = near(y, H / 2) & near(z, 0.0)
        order = np.argsort(x[path])
        xp, sp = x[path][order], S[path, 0][order]
        ratio = sp[:-1] / (6 * F * (length - xp[:-1]) / (B * H**2))
        at = lambda d: ratio[np.argmin(np.abs(xp[:-1] - d))]
        out["path_wall"] = [(d, at(d)) for d in (0, 20, 40, 60, 100)]
        out["path_tip"] = [(d, at(length - d)) for d in (60, 40, 20)]
        inside = (xp[:-1] >= 40 - 1e-6) & (xp[:-1] <= length - 60 + 1e-6)
        out["path_dev"] = np.abs(ratio[inside] - 1).max()

    # Mid-length, neutral axis: middle of the width and side face
    xm = xs[np.argmin(np.abs(xs - length / 2))]
    na = near(x, xm) & near(y, 0.0)
    out["x_mid"] = xm
    out["tau_mid_center"] = S[na & near(z, 0.0), 3][0]
    out["tau_mid_side"] = S[na & near(z, B / 2), 3][0]
    zs = z[na]
    order = np.argsort(zs)
    out["tau_mid_mean"] = simpson(S[na, 3][order], zs[order]) / B
    face = near(x, xm) & near(z, 0.0) & (near(y, H / 2) | near(y, -H / 2))
    out["tau_mid_faces"] = np.abs(S[face, 3]).max()
    tip = near(x, length)
    out["defl_hand"], out["defl"] = defl_hand, -U[tip, 1].mean()
    return out


def show(r):
    pct = lambda fe, hand: 100 * (fe - hand) / hand
    l = r["l"]
    print(f"\nl = {l:g} mm (h/l = {H / l:.3g}), {r['elements']} C3D20R elements, "
          f"{r['size']:g} mm long and {r['n_sec']} through the section, solved in {r['time']:.1f} s")
    print(f"  hand: sigma_max = {r['sig_hand']:.4g} MPa, tau_max = {r['tau_hand']:.4g} MPa, "
          f"ratio tau/sigma = h/(4 l) = {H / (4 * l):.4g}")
    at = r["sig_max_at"]
    print(f"  largest sigma_x anywhere   {r['sig_max']:.5g} MPa ({pct(r['sig_max'], r['sig_hand']):+.1f}%)"
          f" at x = {at[0]:.0f}, y = {at[1]:.0f}, z = {at[2]:.0f} mm")
    if "x_read" in r:
        print(f"  sigma_x, top face, x = {r['x_read']:.0f} mm: middle of width {r['sig_read_mid']:.4g} MPa, "
              f"mean across width {r['sig_read_mean']:.4g} MPa; formula there "
              f"{r['sig_read_hand']:.4g} MPa ({pct(r['sig_read_mean'], r['sig_read_hand']):+.2f}%)")
        wall = ", ".join(f"{v:.3f} at {d} mm" for d, v in r["path_wall"])
        tip = ", ".join(f"{v:.3f} at {d} mm" for d, v in r["path_tip"])
        print(f"  top-face path, middle of width, sigma_x / formula: from the wall {wall}; "
              f"short of the loaded end {tip}; largest departure from 40 mm out to "
              f"60 mm short of the loaded end {100 * r['path_dev']:.1f}%")
    print(f"  tau_xy at x = {r['x_mid']:.0f} mm on the neutral axis: middle of width "
          f"{r['tau_mid_center']:.4g} MPa, side face {r['tau_mid_side']:.4g} MPa, "
          f"mean across width {r['tau_mid_mean']:.4g} MPa; top and bottom faces "
          f"|tau| <= {r['tau_mid_faces']:.2g} MPa")
    at, ap = r["tau_min_at"], r["tau_pos_at"]
    print(f"  most negative tau_xy {r['tau_min']:.4g} MPa at x = {at[0]:.0f}, y = {at[1]:.0f}, z = {at[2]:.0f};"
          f" most positive {r['tau_pos']:.3g} MPa at x = {ap[0]:.0f}, y = {ap[1]:.0f}, z = {ap[2]:.0f}")
    print(f"  tip deflection {r['defl']:.4g} mm, bending formula F l^3/(3 E I) {r['defl_hand']:.4g} mm")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lengths", type=float, nargs="+", default=[10000, 2000, 500, 250, 100, 50],
                    help="beam lengths in mm")
    ap.add_argument("--size", type=float, default=20.0, help="element length in mm")
    ap.add_argument("--n-sec", type=int, default=6, help="elements through depth and width (even)")
    ap.add_argument("--refine", type=float, default=500.0,
                    help="length (mm) solved again at half the element size; 0 to skip")
    args = ap.parse_args()
    if not shutil.which(CCX) and not os.path.isfile(CCX):
        print("CalculiX (ccx) not found")
        return 1
    if args.n_sec % 2:
        sys.exit("--n-sec must be even, so that nodes sit on the neutral axis")
    results = []
    for l in args.lengths:
        results.append(report(l, args.size, args.n_sec))
        show(results[-1])
        sys.stdout.flush()
    if args.refine:
        fine = report(args.refine, args.size / 2, 2 * args.n_sec)
        show(fine)
        coarse = next((r for r in results if r["l"] == args.refine), None)
        if coarse and "x_read" in coarse:
            print(f"\nRefinement at l = {args.refine:g} mm: largest sigma_x "
                  f"{coarse['sig_max']:.4g} -> {fine['sig_max']:.4g} MPa; "
                  f"top face one depth from the wall, middle of the width, "
                  f"{coarse['sig_read_mid']:.4g} -> {fine['sig_read_mid']:.4g} MPa "
                  f"(formula {fine['sig_read_hand']:.4g} MPa); shear at mid-length, "
                  f"middle of the width {coarse['tau_mid_center']:.4g} -> "
                  f"{fine['tau_mid_center']:.4g} MPa; most negative and most positive shear "
                  f"{coarse['tau_min']:.4g} -> {fine['tau_min']:.4g} and "
                  f"{coarse['tau_pos']:.3g} -> {fine['tau_pos']:.3g} MPa")
    return 0


if __name__ == "__main__":
    sys.exit(main())
