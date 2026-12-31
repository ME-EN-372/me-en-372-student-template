"""Independent CalculiX check of the Lab 13 I-beam column (eigenvalue buckling).

Model (units mm, N, MPa): the steel I-beam of lab13-ibeam-straight.step, 1000 mm
long along z, 20 mm deep (y) and 20 mm wide (x), with 2 mm flanges and a 2 mm
web; the web lies in the yz plane, so the weak axis is y and a weak-axis mode
moves in x. E = 200 000 MPa, nu = 0.3 (Ansys's Structural Steel).

Mesh: the cross-section is split into rectangles (two flanges and the web
between them), meshed with quadratic C3D20R bricks and extruded along z.

Supports, two cases:
- pinned-pinned: every node of both end faces is held in x and y, so the end
  faces cannot move sideways or twist but can still rotate about x and y (that
  rotation moves their nodes only along z); one node at the centroid of the
  base face is held in z. A compressive pressure of 1 N / A on both end faces
  loads the column with 1 N and needs no axial reaction.
- fixed-free: every node of the base face is held in x, y and z; the 1 N
  compressive pressure acts on the top face only.

With a 1 N load, each buckling factor is a buckling load in newtons. The script
reads the factors from the .dat file and the mode shapes from the .frd file,
names each mode by what it does (bends the beam in x, bends it in y, or
twists it about its axis) and its number of half-waves (pinned) or
quarter-waves (fixed-free), and prints the hand (Euler) values beside
CalculiX.

Optional bowed beam (--bowed): the pinned beam with every node moved
A0 sin(pi z / l) along x (the 2 mm bow of lab13-ibeam-bowed.step), loaded to
5000 N in 20 equal increments with large deflection on (NLGEOM). Each end face
is tied to a rigid end plate pinned at its center (*RIGID BODY): the plate's
center is held in x and y (and z at the base), the base plate cannot turn
about z, and the 5000 N force acts at the top plate's center. Holding every
end-face node sideways, as the eigenvalue runs do, keeps the end faces from
turning freely once their rotation is no longer small, and makes the beam too
stiff near the eigenvalue load. The script prints the added sideways
deflection at mid-length against the small-deflection formula
a0 (P/P_cr) / (1 - P/P_cr), and the load at which it reaches 10 mm.

Run:  python ccx_lab13_buckling.py              # 4 mm mesh, both cases, 20 modes
      python ccx_lab13_buckling.py --study      # also 8 and 2 mm along the length,
                                                # and a finer section (about 8 min)
      python ccx_lab13_buckling.py --bowed      # the optional bowed beam (about 2.5 min)
CalculiX: environment variable CCX, else `ccx` on the PATH (on Ubuntu,
`sudo apt-get install -y calculix-ccx`). It runs on one thread
(OMP_NUM_THREADS=1), as every course check does.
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

# Model data (mm, N, MPa)
B = 20.0        # flange width, along x
H = 20.0        # overall depth, along y
TF = 2.0        # flange thickness
TW = 2.0        # web thickness
L = 1000.0      # length, along z
E = 200_000.0
NU = 0.3
F_REF = 1.0     # reference axial force, N
A0 = 2.0        # bow at mid-length of the optional bowed beam, along x (mm)
P_BOWED = 5000.0  # largest load of the bowed run, N, reached in N_INC equal steps
N_INC = 20

CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_ROOT = Path(tempfile.gettempdir()) / "ccx-lab13-buckling"

# Lattice offsets (di, dj, dk) of the 20 nodes of a C3D20R element, in
# CalculiX order: corners 1-8, then mid-edge nodes 9-20.
C3D20_OFFSETS = [
    (0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0),
    (0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2),
    (1, 0, 0), (2, 1, 0), (1, 2, 0), (0, 1, 0),
    (1, 0, 2), (2, 1, 2), (1, 2, 2), (0, 1, 2),
    (0, 0, 1), (2, 0, 1), (2, 2, 1), (0, 2, 1),
]


def section_properties():
    """Area, weak-axis and strong-axis second moments, from three rectangles."""
    hw = H - 2 * TF                                   # clear web height
    area = 2 * B * TF + hw * TW
    i_y = 2 * TF * B**3 / 12 + hw * TW**3 / 12         # about y (weak)
    yf = (H - TF) / 2                                 # flange centroid from the axis
    i_x = 2 * (B * TF**3 / 12 + B * TF * yf**2) + TW * hw**3 / 12
    return area, i_y, i_x


def lines(a, b, n):
    return list(np.linspace(a, b, n + 1))


def build_mesh(nx, nt, nw, nz):
    """Structured C3D20R mesh of the I-beam.

    nx: elements across each flange outstand (from the web face to the tip),
    nt: elements through each 2 mm wall, nw: elements along the clear web
    height, nz: element layers along the length.
    Returns nodes (n x 3), connectivity (m x 20, 1-based), lattice index of
    each node, and the lattice positions of the section centroid."""
    xs = lines(-B / 2, -TW / 2, nx)[:-1] + lines(-TW / 2, TW / 2, nt)[:-1] + lines(TW / 2, B / 2, nx)
    ys = lines(-H / 2, -H / 2 + TF, nt)[:-1] + lines(-H / 2 + TF, H / 2 - TF, nw)[:-1] + lines(H / 2 - TF, H / 2, nt)
    zs = lines(0.0, L, nz)

    def refine(c):  # insert mid-points: lattice of corner and mid-side positions
        out = []
        for a, b in zip(c[:-1], c[1:]):
            out += [a, 0.5 * (a + b)]
        return np.array(out + [c[-1]])

    X2, Y2, Z2 = refine(xs), refine(ys), refine(zs)
    web_x = (-TW / 2 - 1e-9, TW / 2 + 1e-9)
    cells = []
    for i in range(len(xs) - 1):
        xc = 0.5 * (xs[i] + xs[i + 1])
        for j in range(len(ys) - 1):
            yc = 0.5 * (ys[j] + ys[j + 1])
            in_flange = abs(yc) > H / 2 - TF
            in_web = web_x[0] < xc < web_x[1]
            if in_flange or in_web:
                cells.append((i, j))

    index, coords, keys = {}, [], []

    def node(ix, iy, iz):
        key = (ix, iy, iz)
        if key not in index:
            index[key] = len(coords) + 1
            coords.append((X2[ix], Y2[iy], Z2[iz]))
            keys.append(key)
        return index[key]

    conn = []
    for k in range(nz):
        for i, j in cells:
            conn.append([node(2 * i + di, 2 * j + dj, 2 * k + dk) for di, dj, dk in C3D20_OFFSETS])
    ix0 = int(np.argmin(np.abs(X2)))
    iy0 = int(np.argmin(np.abs(Y2)))
    return np.array(coords), np.array(conn), np.array(keys), (ix0, iy0), len(cells)


def write_inp(path, nodes, conn, keys, centroid, n_cells, case, n_modes):
    area = section_properties()[0]
    p = F_REF / area
    iz_top = keys[:, 2].max()
    base = np.where(keys[:, 2] == 0)[0] + 1
    top = np.where(keys[:, 2] == iz_top)[0] + 1
    ix0, iy0 = centroid
    c0 = np.where((keys[:, 0] == ix0) & (keys[:, 1] == iy0) & (keys[:, 2] == 0))[0]
    first_layer = range(1, n_cells + 1)
    last_layer = range(len(conn) - n_cells + 1, len(conn) + 1)

    def nset(f, name, ids):
        f.write(f"*NSET, NSET={name}\n")
        ids = list(ids)
        for a in range(0, len(ids), 12):
            f.write(", ".join(str(int(v)) for v in ids[a:a + 12]) + "\n")

    with open(path, "w") as f:
        f.write("*HEADING\nLab 13 I-beam column, eigenvalue buckling, case " + case + "\n")
        f.write("*NODE, NSET=NALL\n")
        for n, (x, y, z) in enumerate(nodes, 1):
            f.write(f"{n}, {x:.9g}, {y:.9g}, {z:.9g}\n")
        f.write("*ELEMENT, TYPE=C3D20R, ELSET=EALL\n")
        for e, c in enumerate(conn, 1):
            vals = [e] + list(c)
            f.write(", ".join(str(v) for v in vals[:16]) + ",\n")
            f.write(", ".join(str(v) for v in vals[16:]) + "\n")
        nset(f, "BASE", base)
        nset(f, "TOP", top)
        f.write("*MATERIAL, NAME=STEEL\n*ELASTIC\n" + f"{E:.6g}, {NU}\n")
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n\n")
        f.write("*BOUNDARY\n")
        if case == "pinned":
            f.write("BASE, 1, 2\nTOP, 1, 2\n")
            f.write(f"{int(c0[0]) + 1}, 3, 3\n")
        else:  # fixed-free
            f.write("BASE, 1, 3\n")
        f.write("*STEP\n*BUCKLE, SOLVER=SPOOLES\n" + f"{n_modes}, 1.e-6\n")
        f.write("*DLOAD\n")
        if case == "pinned":
            for e in first_layer:
                f.write(f"{e}, P1, {p:.12g}\n")
        for e in last_layer:
            f.write(f"{e}, P2, {p:.12g}\n")
        f.write("*NODE FILE\nU\n*END STEP\n")


def ccx_env():
    env = dict(os.environ)
    env["OMP_NUM_THREADS"] = "1"  # threaded runs were not repeatable in Lab 2
    env["CCX_NPROC_EQUATION_SOLVER"] = "1"
    return env


def read_factors(path):
    factors, on = [], False
    with open(path) as f:
        for line in f:
            if "B U C K L I N G" in line:
                on = True
                continue
            parts = line.split()
            if on and len(parts) == 2:
                try:
                    factors.append((int(parts[0]), float(parts[1])))
                except ValueError:
                    pass
    return [v for _, v in sorted(factors)]


def read_modes(path, n_nodes):
    """The mode shapes in the .frd file, as a list of (n x 3) arrays. The file
    opens with the static solution (its header value is 0); each mode block's
    header carries its buckling factor, which tells the two apart."""
    modes, cur, value = [], None, 0.0
    with open(path) as f:
        for line in f:
            tag = line[:6]
            if tag == "  100C":
                value = float(line[12:24])
            elif line[:3] == " -4":
                cur = np.zeros((n_nodes, 3)) if line.split()[1] == "DISP" and value > 0 else None
            elif line[:3] == " -3":
                if cur is not None:
                    modes.append(cur)
                cur = None
            elif line[:3] == " -1" and cur is not None:
                n = int(line[3:13])
                cur[n - 1] = [float(line[13 + 12 * i:25 + 12 * i]) for i in range(3)]
    return modes


def count_extrema(values):
    """Interior extrema of a sampled curve: sign changes of its slope, with
    slopes below 2 percent of the largest ignored (near an extremum the slope
    is small anyway, and a small wiggle at a loaded free end is not a wave)."""
    d = np.diff(values)
    d = d[np.abs(d) > 0.02 * np.abs(d).max()]
    return int(np.sum(np.sign(d[1:]) != np.sign(d[:-1])))


def describe(mode, keys, centroid, nodes, case):
    """What a mode does: bends the whole beam in x or in y, or twists it
    (the section turns about the beam's axis while its centroid stays put),
    and how many half-waves (pinned) or quarter-waves (fixed-free) it has
    along z. Read from the centroid line and, for twisting, from the
    sideways motion of the two flanges' outer faces at x = 0."""
    ix0, iy0 = centroid
    line = np.where((keys[:, 0] == ix0) & (keys[:, 1] == iy0))[0]
    line = line[np.argsort(nodes[line, 2])]
    ux, uy = mode[line, 0], mode[line, 1]
    whole = np.abs(mode[:, :2]).max()
    if max(np.abs(ux).max(), np.abs(uy).max()) > 0.2 * whole:
        kind, curve = ("bends in x", ux) if np.abs(ux).max() >= np.abs(uy).max() else ("bends in y", uy)
    else:
        top = np.where((keys[:, 0] == ix0) & (np.abs(nodes[:, 1] - H / 2) < 1e-9))[0]
        bot = np.where((keys[:, 0] == ix0) & (np.abs(nodes[:, 1] + H / 2) < 1e-9))[0]
        top, bot = top[np.argsort(nodes[top, 2])], bot[np.argsort(nodes[bot, 2])]
        kind, curve = "twists", (mode[top, 0] - mode[bot, 0]) / H
    m = count_extrema(curve)
    waves = f"{m} half-wave(s)" if case == "pinned" else f"{2 * m + 1} quarter-wave(s)"
    return kind, m, waves


def run_case(case, nx, nt, nw, nz, n_modes, tag):
    nodes, conn, keys, centroid, n_cells = build_mesh(nx, nt, nw, nz)
    run_dir = RUN_ROOT / f"{case}-{tag}"
    run_dir.mkdir(parents=True, exist_ok=True)
    job = "lab13"
    write_inp(run_dir / f"{job}.inp", nodes, conn, keys, centroid, n_cells, case, n_modes)
    t0 = time.time()
    with open(run_dir / "ccx.log", "w") as log:
        proc = subprocess.run([CCX, "-i", job], cwd=run_dir, env=ccx_env(),
                              stdout=log, stderr=subprocess.STDOUT)
    wall = time.time() - t0
    if proc.returncode != 0:
        raise SystemExit(f"ccx failed (exit {proc.returncode}); see {run_dir / 'ccx.log'}")
    factors = read_factors(run_dir / f"{job}.dat")
    modes = read_modes(run_dir / f"{job}.frd", len(nodes))
    shapes = [describe(m, keys, centroid, nodes, case) for m in modes]
    return dict(case=case, tag=tag, n_el=len(conn), n_nodes=len(nodes), wall=wall,
                factors=factors, shapes=shapes)


def run_bowed(nz=100):
    """Large-deflection static run of the bowed beam (see the module notes).
    Returns [(load in N, added sideways deflection at mid-length in mm)]."""
    nodes, conn, keys, centroid, _ = build_mesh(3, 1, 4, nz)
    nodes = nodes.copy()
    nodes[:, 0] += A0 * np.sin(np.pi * nodes[:, 2] / L)
    n = len(nodes)
    iz_top = keys[:, 2].max()
    ix0, iy0 = centroid
    mid = np.where((keys[:, 0] == ix0) & (keys[:, 1] == iy0) & (keys[:, 2] == iz_top // 2))[0]
    if len(mid) != 1:
        raise SystemExit("no node at the centroid of mid-length; use an even number of layers")
    run_dir = RUN_ROOT / f"bowed-nz{nz}"
    run_dir.mkdir(parents=True, exist_ok=True)
    with open(run_dir / "lab13.inp", "w") as f:
        f.write("*HEADING\nLab 13 bowed I-beam, pinned, large deflection\n*NODE, NSET=NALL\n")
        for i, (x, y, z) in enumerate(nodes, 1):
            f.write(f"{i}, {x:.9g}, {y:.9g}, {z:.9g}\n")
        # reference and rotation nodes of the two end plates
        f.write(f"{n + 1}, 0, 0, 0\n{n + 2}, 0, 0, 0\n{n + 3}, 0, 0, {L:g}\n{n + 4}, 0, 0, {L:g}\n")
        f.write("*ELEMENT, TYPE=C3D20R, ELSET=EALL\n")
        for e, c in enumerate(conn, 1):
            vals = [e] + list(c)
            f.write(", ".join(str(v) for v in vals[:16]) + ",\n")
            f.write(", ".join(str(v) for v in vals[16:]) + "\n")
        for name, ids in (("BASE", np.where(keys[:, 2] == 0)[0] + 1),
                          ("TOP", np.where(keys[:, 2] == iz_top)[0] + 1), ("MID", mid + 1)):
            f.write(f"*NSET, NSET={name}\n")
            for a in range(0, len(ids), 12):
                f.write(", ".join(str(int(v)) for v in ids[a:a + 12]) + "\n")
        f.write("*MATERIAL, NAME=STEEL\n*ELASTIC\n" + f"{E:.6g}, {NU}\n")
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n")
        f.write(f"*RIGID BODY, NSET=BASE, REF NODE={n + 1}, ROT NODE={n + 2}\n")
        f.write(f"*RIGID BODY, NSET=TOP, REF NODE={n + 3}, ROT NODE={n + 4}\n")
        f.write(f"*BOUNDARY\n{n + 1}, 1, 3\n{n + 2}, 3, 3\n{n + 3}, 1, 2\n")
        f.write(f"*STEP, NLGEOM, INC=1000\n*STATIC, DIRECT\n{1 / N_INC:g}, 1.0\n")
        f.write(f"*CLOAD\n{n + 3}, 3, {-P_BOWED:g}\n*NODE PRINT, NSET=MID\nU\n*END STEP\n")
    t0 = time.time()
    with open(run_dir / "ccx.log", "w") as log:
        proc = subprocess.run([CCX, "-i", "lab13"], cwd=run_dir, env=ccx_env(),
                              stdout=log, stderr=subprocess.STDOUT)
    if proc.returncode != 0:
        raise SystemExit(f"ccx failed (exit {proc.returncode}); see {run_dir / 'ccx.log'}")
    out, text = [], (run_dir / "lab13.dat").read_text().splitlines()
    for i, line in enumerate(text):
        if line.strip().startswith("displacements") and "MID" in line:
            t = float(line.split()[-1])
            for nxt in text[i + 1:i + 4]:
                parts = nxt.split()
                if len(parts) == 4:
                    out.append((t * P_BOWED, float(parts[1])))
                    break
    return out, len(conn), time.time() - t0


def bowed_report():
    area, i_y, _ = section_properties()
    p_cr = math.pi**2 * E * i_y / L**2
    rows, n_el, wall = run_bowed()
    print(f"Bowed beam, a0 = {A0:g} mm: {n_el} C3D20R elements, rigid end plates, ccx {wall:.1f} s")
    print(f"{'Load (N)':>9}{'P/P_cr':>9}{'CalculiX (mm)':>15}{'formula (mm)':>14}")
    for load, d in rows:
        r = load / p_cr
        print(f"{load:>9.0f}{r:>9.3f}{d:>15.4f}{A0 * r / (1 - r):>14.4f}")
    for (p1, d1), (p2, d2) in zip(rows[:-1], rows[1:]):
        if d1 < 10.0 <= d2:
            print(f"Added deflection reaches 10 mm at {p1 + (p2 - p1) * (10 - d1) / (d2 - d1):.0f} N "
                  f"(straight line between increments); the formula gives "
                  f"{p_cr * 10 / (10 + A0):.0f} N, 5/6 of P_cr = {p_cr:.1f} N")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--study", action="store_true",
                    help="also run 8 mm and 2 mm elements along the beam, and a finer section")
    ap.add_argument("--modes", type=int, default=20,
                    help="modes on the 4 mm mesh (the lab asks Ansys for 20)")
    ap.add_argument("--bowed", action="store_true",
                    help="run only the optional bowed beam, with large deflection")
    args = ap.parse_args()

    if not (shutil.which(CCX) or os.path.isfile(CCX)):
        print("CalculiX not found (set CCX or put ccx on the PATH)")
        return 1
    if args.bowed:
        return bowed_report()

    area, i_y, i_x = section_properties()
    k_min = math.sqrt(i_y / area)
    hand = {
        "pinned mode 1 (bends in x, about y)": math.pi**2 * E * i_y / L**2,
        "pinned, bends in y (about x)": math.pi**2 * E * i_x / L**2,
        "pinned, bends in x, two half-waves": 4 * math.pi**2 * E * i_y / L**2,
        "fixed-free mode 1": math.pi**2 * E * i_y / (4 * L**2),
    }
    print(f"Section: A = {area:.1f} mm^2, I_y = {i_y:.1f} mm^4 (the smaller), I_x = {i_x:.1f} mm^4, "
          f"k = {k_min:.3f} mm, l/k = {L / k_min:.1f}")
    for name, v in hand.items():
        print(f"  Euler, {name}: {v:.1f} N")

    # (label, (nx, nt, nw, nz), modes): the study meshes compare mode 1 only
    meshes = [("4 mm", (3, 1, 4, 250), args.modes)]
    if args.study:
        meshes = ([("8 mm", (3, 1, 4, 125), 6)] + meshes
                  + [("2 mm", (3, 1, 4, 500), 6), ("4 mm, finer section", (6, 2, 8, 250), 6)])
    results = []
    for tag, (nx, nt, nw, nz), n_modes in meshes:
        for case in ("pinned", "fixed-free"):
            r = run_case(case, nx, nt, nw, nz, n_modes, tag.replace(" ", "").replace(",", "-"))
            results.append(r)
            print(f"\n{case}, mesh {tag}: {r['n_el']} C3D20R elements, {r['n_nodes']} nodes, "
                  f"ccx {r['wall']:.1f} s")
            for m, (lam, (kind, _, waves)) in enumerate(zip(r["factors"], r["shapes"]), 1):
                print(f"  mode {m:2d}: buckling load {lam:10.1f} N, {kind}, {waves}")

    print("\nHand against CalculiX (4 mm mesh)")
    base = {r["case"]: r for r in results if r["tag"] == "4mm"}
    pp, ff = base["pinned"], base["fixed-free"]

    def pick(r, kind, extrema):
        for n, (lam, (k, m, _)) in enumerate(zip(r["factors"], r["shapes"]), 1):
            if k == kind and m == extrema:
                return n, lam
        return 0, float("nan")

    rows = [
        ("Pinned, bends in x, one half-wave", hand["pinned mode 1 (bends in x, about y)"], pick(pp, "bends in x", 1)),
        ("Pinned, bends in y, one half-wave", hand["pinned, bends in y (about x)"], pick(pp, "bends in y", 1)),
        ("Pinned, bends in x, two half-waves", hand["pinned, bends in x, two half-waves"], pick(pp, "bends in x", 2)),
        ("Fixed-free, bends in x, one quarter-wave", hand["fixed-free mode 1"], pick(ff, "bends in x", 0)),
    ]
    print(f"{'Quantity':<42}{'mode':>5}{'Hand (N)':>11}{'CalculiX (N)':>14}{'Diff':>9}")
    for label, h, (n, c) in rows:
        print(f"{label:<42}{n:>5}{h:>11.1f}{c:>14.1f}{100 * (c - h) / h:>+8.2f}%")
    print(f"{'Ratio fixed-free / pinned, mode 1':<47}{0.25:>11.4f}"
          f"{ff['factors'][0] / pp['factors'][0]:>14.4f}")
    print(f"{'Ratio pinned mode 2 / mode 1':<47}{i_x / i_y:>11.4f}"
          f"{pp['factors'][1] / pp['factors'][0]:>14.4f}")
    for r in (pp, ff):
        twist = [(n, lam) for n, (lam, (k, _, _)) in enumerate(zip(r["factors"], r["shapes"]), 1)
                 if k == "twists"]
        if twist:
            print(f"First twisting mode, {r['case']}: mode {twist[0][0]}, {twist[0][1]:.1f} N")
    if args.study:
        print("\nMesh study, mode 1 (N)")
        for tag, _, _ in meshes:
            t = tag.replace(" ", "").replace(",", "-")
            r1 = next(r for r in results if r["tag"] == t and r["case"] == "pinned")
            r2 = next(r for r in results if r["tag"] == t and r["case"] == "fixed-free")
            print(f"  {tag:<22} pinned {r1['factors'][0]:9.1f}   fixed-free {r2['factors'][0]:9.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
