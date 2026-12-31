"""Independent CalculiX check of the Lab 5 notched rod.

Model (units mm, N, MPa): the start file lab05-notched-rod.step, a round bar
D = 24 mm by 150 mm with a semicircular groove of radius r = 2 mm at
mid-length, which leaves a root diameter d = 20 mm. Structural steel,
E = 200,000 MPa, nu = 0.3. As in the lab, one end face is fixed (both
displacements zero) and the other carries F = 10,000 N of tension, applied as
a uniform traction F / (pi D^2 / 4).

The bar and its load are axisymmetric, so the model is the (r, z) half-plane
of the bar meshed with quadratic axisymmetric quadrilaterals (CAX8). gmsh
(pip install gmsh) makes the mesh, graded from an element size h at the
groove up to 2 mm far from it. The script runs a ladder of five meshes,
halving h each time, the same refine-and-compare loop that Ansys's
Convergence object runs in the lab.

It prints, for each mesh, the peak axial stress at the groove root, the
stress-concentration factor K_t = sigma_max / sigma_0 with the net-section
nominal stress sigma_0 = F / (pi d^2 / 4), and the change from the previous
mesh. Two checks a second way: the axial stress in the shank far from the
groove against F / (pi D^2 / 4), and the axial force carried across the
groove's net section, integrated from the stresses, against F.

Runs CalculiX if it is found (environment variable CCX, else `ccx` on the
PATH; on Ubuntu, `sudo apt-get install -y calculix-ccx`) on one thread.
"""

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
D, d, r_g, L = 24.0, 20.0, 2.0, 150.0
F = 10000.0
E, NU = 200000.0, 0.3
H_FAR = 2.0
LADDER = [0.4, 0.2, 0.1, 0.05, 0.025]      # element size at the groove, mm

CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_DIR = Path(tempfile.gettempdir()) / "ccx-lab5-notched-rod"


def build_mesh(h):
    """CAX8 mesh of the half-plane 0 <= r <= D/2, 0 <= z <= L, groove at z = L/2.
    Returns nodes (n x 2, r and z) and conn (m x 8, CalculiX node order)."""
    import gmsh
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.add("rod")
    occ = gmsh.model.occ
    rect = occ.addRectangle(0, 0, 0, D / 2, L)
    disk = occ.addDisk(D / 2, L / 2, 0, r_g, r_g)
    bar, _ = occ.cut([(2, rect)], [(2, disk)])
    # A line across the net section, so that nodes lie on it for the force check
    p0, p1 = occ.addPoint(0, L / 2, 0), occ.addPoint(d / 2, L / 2, 0)
    occ.fragment(bar, [(1, occ.addLine(p0, p1))])
    occ.synchronize()
    groove = [c for (_, c) in gmsh.model.getEntities(1)
              if gmsh.model.getType(1, c) in ("Circle", "Ellipse")]
    if not groove:
        raise RuntimeError("groove curve not found")
    fd = gmsh.model.mesh.field.add("Distance")
    gmsh.model.mesh.field.setNumbers(fd, "CurvesList", groove)
    gmsh.model.mesh.field.setNumber(fd, "Sampling", 400)
    ft = gmsh.model.mesh.field.add("Threshold")
    gmsh.model.mesh.field.setNumber(ft, "InField", fd)
    gmsh.model.mesh.field.setNumber(ft, "SizeMin", h)
    gmsh.model.mesh.field.setNumber(ft, "SizeMax", H_FAR)
    gmsh.model.mesh.field.setNumber(ft, "DistMin", 4 * h)
    gmsh.model.mesh.field.setNumber(ft, "DistMax", 8.0)
    gmsh.model.mesh.field.setAsBackgroundMesh(ft)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromPoints", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 0)
    gmsh.option.setNumber("Mesh.RecombineAll", 1)
    gmsh.option.setNumber("Mesh.RecombinationAlgorithm", 1)
    gmsh.option.setNumber("Mesh.Algorithm", 8)
    gmsh.option.setNumber("Mesh.SubdivisionAlgorithm", 1)   # all quadrilaterals
    gmsh.option.setNumber("Mesh.ElementOrder", 2)
    gmsh.option.setNumber("Mesh.SecondOrderIncomplete", 1)  # 8-node quadrilaterals
    gmsh.model.mesh.generate(2)
    tags, xyz, _ = gmsh.model.mesh.getNodes()
    etypes, _, enodes = gmsh.model.mesh.getElements(2)
    gmsh.finalize()
    if list(etypes) != [16]:
        raise RuntimeError(f"expected only 8-node quadrilaterals, got types {list(etypes)}")
    index = {int(t): i for i, t in enumerate(tags)}
    nodes = xyz.reshape(-1, 3)[:, :2]
    conn = np.array([index[int(t)] for t in enodes[0]]).reshape(-1, 8)
    # CalculiX wants the corners counterclockwise in the (r, z) plane
    p = nodes[conn[:, :4]]
    area2 = np.sum(p[:, :, 0] * np.roll(p[:, :, 1], -1, 1) - np.roll(p[:, :, 0], -1, 1) * p[:, :, 1], 1)
    flip = area2 < 0
    conn[flip] = conn[flip][:, [0, 3, 2, 1, 7, 6, 5, 4]]
    return nodes, conn


def write_inp(path, nodes, conn):
    r, z = nodes[:, 0], nodes[:, 1]
    fixed = np.where(np.abs(z) < 1e-9)[0] + 1
    # Element faces on z = L: CAX8 face k joins corners k and k+1
    faces = []
    for e, c in enumerate(conn):
        for k in range(4):
            a, b = c[k], c[(k + 1) % 4]
            if abs(z[a] - L) < 1e-9 and abs(z[b] - L) < 1e-9:
                faces.append((e + 1, k + 1))
    traction = F / (math.pi * D**2 / 4)
    with open(path, "w") as f:
        f.write("*HEADING\nLab 5 notched rod, axisymmetric\n*NODE\n")
        for i, (x, y) in enumerate(nodes, 1):
            f.write(f"{i}, {x:.9f}, {y:.9f}, 0.0\n")
        f.write("*ELEMENT, TYPE=CAX8, ELSET=EALL\n")
        for e, c in enumerate(conn, 1):
            f.write(f"{e}, " + ", ".join(str(n + 1) for n in c) + "\n")
        f.write("*NSET, NSET=FIXED\n")
        for i in range(0, len(fixed), 12):
            f.write(", ".join(str(n) for n in fixed[i:i + 12]) + "\n")
        f.write(f"*MATERIAL, NAME=STEEL\n*ELASTIC\n{E}, {NU}\n")
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n")
        f.write("*STEP\n*STATIC\n*BOUNDARY\nFIXED, 1, 2, 0.0\n*DLOAD\n")
        for e, k in faces:
            f.write(f"{e}, P{k}, {-traction:.9f}\n")
        f.write("*NODE FILE, OUTPUT=2D\nU\n*EL FILE, OUTPUT=2D\nS\n*END STEP\n")
    return traction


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


def run(h):
    nodes, conn = build_mesh(h)
    job = f"rod_h{h:g}".replace(".", "p")
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    write_inp(RUN_DIR / f"{job}.inp", nodes, conn)
    env = dict(os.environ, OMP_NUM_THREADS="1")
    t0 = time.time()
    with open(RUN_DIR / f"{job}.log", "w") as log:
        proc = subprocess.run([CCX, "-i", job], cwd=RUN_DIR, env=env,
                              stdout=log, stderr=subprocess.STDOUT)
    frd = RUN_DIR / f"{job}.frd"
    if proc.returncode != 0 or not frd.is_file():
        raise RuntimeError(f"ccx failed for h = {h}; see {RUN_DIR / (job + '.log')}")
    res = read_frd(frd)["STRESS"]
    ids = np.arange(1, len(nodes) + 1)
    S = np.array([res[i][:4] for i in ids])     # rr, zz, hoop, rz
    r, z = nodes[:, 0], nodes[:, 1]
    root = int(np.argmin(np.hypot(r - d / 2, z - L / 2)))
    # Net section z = L/2, 0 <= r <= d/2: the axial force carried across it,
    # integrated edge by edge (Simpson's rule on each quadratic element edge
    # that lies on the section, from the nodal stresses)
    force, seen = 0.0, set()
    on = np.abs(z - L / 2) < 1e-9
    for c in conn:
        for k in range(4):
            a, b, m = c[k], c[(k + 1) % 4], c[4 + k]
            if on[a] and on[b] and r[a] <= d / 2 + 1e-9 and r[b] <= d / 2 + 1e-9:
                key = (min(a, b), max(a, b))
                if key in seen:
                    continue
                seen.add(key)
                f = [2 * math.pi * r[n] * S[n, 1] for n in (a, m, b)]
                force += abs(r[b] - r[a]) / 6 * (f[0] + 4 * f[1] + f[2])
    # Shank far from the groove and the ends: mean axial stress at z = L/4
    shank = np.abs(z - L / 4) < 2.0
    return dict(h=h, n_el=len(conn), n_nodes=len(nodes), smax=S[root, 1],
                at=(r[root], z[root]), largest=S[:, 1].max(),
                largest_at=(r[np.argmax(S[:, 1])], z[np.argmax(S[:, 1])]),
                force=force, shank=S[shank, 1].mean(), wall=time.time() - t0)


def main():
    sigma0 = F / (math.pi * d**2 / 4)
    shank_hand = F / (math.pi * D**2 / 4)
    print(f"Hand: sigma_0 = F / (pi d^2 / 4) = {sigma0:.3f} MPa on the net section; "
          f"shank F / (pi D^2 / 4) = {shank_hand:.3f} MPa; r/d = {r_g / d:.2f}, D/d = {D / d:.2f}")
    if not shutil.which(CCX) and not os.path.isfile(CCX):
        print("CalculiX not found")
        return 1
    print(f"\n{'h at groove':>11} {'elements':>8} {'sigma_max':>10} {'K_t':>7} {'change':>8} "
          f"{'net-section force':>18} {'shank stress':>13}")
    prev, rows = None, []
    for h in LADDER:
        out = run(h)
        kt = out["smax"] / sigma0
        change = "" if prev is None else f"{100 * (out['smax'] - prev) / prev:+.2f}%"
        print(f"{h:>8.3f} mm {out['n_el']:>8d} {out['smax']:>7.2f} MPa {kt:>7.3f} {change:>8} "
              f"{out['force']:>14.1f} N {out['shank']:>9.3f} MPa")
        prev = out["smax"]
        rows.append(out)
    last = rows[-1]
    print(f"\nPeak on the finest mesh at r = {last['at'][0]:.3f} mm, z = {last['at'][1]:.3f} mm "
          f"(the groove root); the largest axial stress anywhere is {last['largest']:.2f} MPa at "
          f"r = {last['largest_at'][0]:.3f} mm, z = {last['largest_at'][1]:.3f} mm.")
    print(f"Converged K_t = {last['smax'] / sigma0:.3f}; net-section force {last['force']:.1f} N "
          f"against F = {F:.0f} N; shank stress {last['shank']:.3f} MPa against {shank_hand:.3f} MPa.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
