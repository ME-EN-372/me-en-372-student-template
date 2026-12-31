"""Independent CalculiX check of the Lab 1 bracket.

Model (units mm, N, MPa): the start file lab01-onboarding-bracket.step, a flat
plate 120 mm long (x), 40 mm wide (y) and 6 mm thick (z) with a 12 mm hole
through its thickness on the centerline, 30 mm from the fixed end. Every node
on the end face x = 0 is fixed in all three translations. F = 100 N in -z acts
on the end face x = 120 mm as a uniform traction (consistent nodal loads on the
quadratic face triangles), which is how Ansys spreads a Force over a face.
Structural steel: E = 200,000 MPa, nu = 0.30.

Mesh: gmsh imports the STEP file (or, if it is not found, builds the same
plate), splits it on the planes x = 30 mm, x = 75 mm and y = 0 so that nodes
sit exactly on the three probe points, and meshes it with quadratic
tetrahedra (C3D10). Four meshes are run, each finer than the last at the
hole and at the fixed face (element sizes 6, 1.5, 0.6 and 0.3 mm at the hole;
8, 4, 0.5 and 0.25 mm at the fixed face), to show which numbers settle and
which one keeps climbing. The first is about as coarse as a default mesh,
with six elements around the hole. All four take about three minutes on one
thread.

Probe points, as in the Lab 1 handout:
  1  edge of the hole, top face, at its flank: (30, +-6, 6)
  2  top face, centerline, 75 mm from the support: (75, 0, 6)
  3  center of the loaded end face: (120, 0, 3)

Running the script writes the input decks to a scratch folder under a
temporary folder, runs CalculiX (environment variable CCX, else `ccx` on the
PATH; on Ubuntu, `sudo apt-get install -y calculix-ccx`) on one thread, reads
the nodal results from the .frd files and prints hand values next to the
CalculiX values. It needs the gmsh Python package (`pip install gmsh`).

Hand values: I = b t^3 / 12, sigma = M c / I with c = t / 2, the net section
at the hole with b - d in place of b, and the end deflection F l^3 / (3 E I).
"""

import argparse
import glob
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
LENGTH, WIDTH, THICK = 120.0, 40.0, 6.0
HOLE_D, HOLE_X = 12.0, 30.0
F = 100.0
E, NU = 200_000.0, 0.30

STEP = Path(__file__).resolve().parents[4] / "labs" / "geometry" / "lab01-onboarding-bracket.step"
CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_DIR = Path(tempfile.gettempdir()) / "ccx-lab1-bracket"

# (name, global size, size at the hole, size at the fixed face), mm
MESHES = [("default", 8.0, 6.0, 8.0), ("coarse", 4.0, 1.5, 4.0), ("medium", 3.0, 0.6, 0.5),
          ("fine", 3.0, 0.3, 0.25)]

# gmsh 10-node tetrahedron -> CalculiX C3D10 node order (last two edges swap)
TET10 = [0, 1, 2, 3, 4, 5, 6, 7, 9, 8]


def build_mesh(step, h_glob, h_hole, h_fix):
    """Mesh the plate with gmsh; return nodes, C3D10 connectivity and the
    quadratic triangles of the loaded face."""
    import gmsh
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    occ = gmsh.model.occ
    if step is not None:
        vols = occ.importShapes(str(step))
    else:
        box = occ.addBox(0, -WIDTH / 2, 0, LENGTH, WIDTH, THICK)
        cyl = occ.addCylinder(HOLE_X, 0, -1, 0, 0, THICK + 2, HOLE_D / 2)
        vols, _ = occ.cut([(3, box)], [(3, cyl)])
    occ.synchronize()
    xmin, ymin, zmin, xmax, ymax, zmax = gmsh.model.getBoundingBox(-1, -1)
    assert abs(xmax - xmin - LENGTH) < 1e-6 and abs(ymax - ymin - WIDTH) < 1e-6
    assert abs(zmax - zmin - THICK) < 1e-6

    def plane(p0, p1, p2, p3):
        pts = [occ.addPoint(*p) for p in (p0, p1, p2, p3)]
        lines = [occ.addLine(pts[i], pts[(i + 1) % 4]) for i in range(4)]
        return occ.addPlaneSurface([occ.addCurveLoop(lines)])

    cuts = [plane((x, -30, -1), (x, 30, -1), (x, 30, 7), (x, -30, 7)) for x in (HOLE_X, 75.0)]
    cuts.append(plane((-1, 0, -1), (121, 0, -1), (121, 0, 7), (-1, 0, 7)))
    occ.fragment([v for v in vols if v[0] == 3], [(2, s) for s in cuts])
    occ.synchronize()
    for dim, tag in gmsh.model.getEntities(2):  # drop pieces of the cutting planes outside the plate
        up, _ = gmsh.model.getAdjacencies(dim, tag)
        if len(up) == 0:
            gmsh.model.removeEntities([(dim, tag)], recursive=True)
    occ.synchronize()

    hole = [t for d, t in gmsh.model.getEntities(2) if gmsh.model.getType(d, t) == "Cylinder"]
    fixed = [t for d, t in gmsh.model.getEntities(2)
             if np.allclose(gmsh.model.getBoundingBox(d, t)[0::3], 0.0, atol=1e-4)]
    assert hole and fixed, "the hole or the fixed face was not found"
    loaded = [t for d, t in gmsh.model.getEntities(2)
              if np.allclose(gmsh.model.getBoundingBox(d, t)[0::3], LENGTH, atol=1e-4)]
    f = gmsh.model.mesh.field
    f.add("Distance", 1)
    f.setNumbers(1, "SurfacesList", hole)
    f.add("Threshold", 2)
    f.setNumber(2, "InField", 1)
    f.setNumber(2, "SizeMin", h_hole)
    f.setNumber(2, "SizeMax", h_glob)
    f.setNumber(2, "DistMin", 1.0)
    f.setNumber(2, "DistMax", 12.0)
    f.add("Distance", 3)
    f.setNumbers(3, "SurfacesList", fixed)
    f.add("Threshold", 4)
    f.setNumber(4, "InField", 3)
    f.setNumber(4, "SizeMin", h_fix)
    f.setNumber(4, "SizeMax", h_glob)
    f.setNumber(4, "DistMin", 0.5)
    f.setNumber(4, "DistMax", 10.0)
    f.add("Min", 5)
    f.setNumbers(5, "FieldsList", [2, 4])
    f.setAsBackgroundMesh(5)
    for key in ("MeshSizeExtendFromBoundary", "MeshSizeFromPoints", "MeshSizeFromCurvature"):
        gmsh.option.setNumber("Mesh." + key, 0)
    gmsh.option.setNumber("Mesh.ElementOrder", 2)
    gmsh.option.setNumber("Mesh.SecondOrderLinear", 0)
    gmsh.model.mesh.generate(3)

    tags, coords, _ = gmsh.model.mesh.getNodes()
    order = np.argsort(tags)
    tags, coords = tags[order], coords.reshape(-1, 3)[order]
    index = {int(t): i for i, t in enumerate(tags)}
    conn = []
    for etype, _, enodes in zip(*gmsh.model.mesh.getElements(3)):
        assert etype == 11, "expected 10-node tetrahedra"
        conn.append(enodes.reshape(-1, 10)[:, TET10])
    conn = np.vectorize(index.get)(np.vstack(conn).astype(int))
    tris = []
    for s in loaded:
        for etype, _, enodes in zip(*gmsh.model.mesh.getElements(2, s)):
            assert etype == 9, "expected 6-node triangles"
            tris.append(enodes.reshape(-1, 6))
    tris = np.vectorize(index.get)(np.vstack(tris).astype(int))
    gmsh.finalize()

    # Positive volume for every tetrahedron (CalculiX needs it)
    a, b, c, d = (coords[conn[:, k]] for k in range(4))
    vol = np.einsum("ij,ij->i", np.cross(b - a, c - a), d - a)
    assert (vol > 0).all(), "a tetrahedron is inverted"
    used = np.unique(conn)
    return coords, conn, tris, used


def write_inp(path, coords, conn, tris):
    """Input deck: C3D10, fixed face x = 0, uniform traction in -z on x = 120."""
    # Consistent loads of a uniform traction on a 6-node triangle: the corner
    # nodes carry nothing and each mid-side node a third of the triangle's share.
    load = np.zeros(len(coords))
    p = coords[tris[:, :3]]
    area = 0.5 * np.linalg.norm(np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]), axis=1)
    traction = F / area.sum()
    for k in range(3, 6):
        np.add.at(load, tris[:, k], traction * area / 3)
    fixed = np.where(np.abs(coords[:, 0]) < 1e-6)[0]
    with open(path, "w") as f:
        f.write("*HEADING\nLab 1 bracket, independent check\n*NODE\n")
        for i, (x, y, z) in enumerate(coords, 1):
            f.write(f"{i},{x:.9g},{y:.9g},{z:.9g}\n")
        f.write("*ELEMENT, TYPE=C3D10, ELSET=EALL\n")
        for e, row in enumerate(conn, 1):
            f.write(f"{e}," + ",".join(str(n + 1) for n in row) + "\n")
        f.write("*NSET, NSET=FIXED\n")
        for k in range(0, len(fixed), 12):
            f.write(",".join(str(n + 1) for n in fixed[k:k + 12]) + "\n")
        f.write(f"*MATERIAL, NAME=STEEL\n*ELASTIC\n{E},{NU}\n")
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n")
        f.write("*STEP\n*STATIC\n*BOUNDARY\nFIXED,1,3\n*CLOAD\n")
        for n in np.nonzero(load)[0]:
            f.write(f"{n + 1},3,{-load[n]:.9g}\n")
        f.write("*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n")
    return load.sum()


def ccx_env():
    """Environment for ccx: add the library folders of an extracted install."""
    env = dict(os.environ)
    root = Path(CCX).resolve().parents[2]  # <root>/usr/bin/ccx -> <root>
    libs = []
    for d in sorted(glob.glob(str(root / "usr/lib/*-linux-gnu"))):
        libs += [d] + [p for p in (d + "/blas", d + "/lapack") if os.path.isdir(p)]
    if env.get("LD_LIBRARY_PATH"):
        libs.append(env["LD_LIBRARY_PATH"])
    env["LD_LIBRARY_PATH"] = ":".join(libs)
    env["OMP_NUM_THREADS"] = "1"  # threaded runs were not repeatable in Lab 2
    return env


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


def von_mises(s):
    """Von Mises stress from rows (xx, yy, zz, xy, yz, zx)."""
    xx, yy, zz, xy, yz, zx = s.T
    return np.sqrt(0.5 * ((xx - yy) ** 2 + (yy - zz) ** 2 + (zz - xx) ** 2)
                   + 3 * (xy ** 2 + yz ** 2 + zx ** 2))


def node_at(coords, point, used):
    """The used node nearest to a point, and its distance from it."""
    d = np.linalg.norm(coords[used] - np.asarray(point), axis=1)
    k = int(np.argmin(d))
    return used[k], d[k]


def run(name, sizes, step):
    coords, conn, tris, used = build_mesh(step, *sizes)
    work = RUN_DIR / name
    work.mkdir(parents=True, exist_ok=True)
    job = f"lab1_{name}"
    total = write_inp(work / f"{job}.inp", coords, conn, tris)
    t0 = time.time()
    with open(work / "ccx.log", "w") as log:
        proc = subprocess.run([CCX, "-i", job], cwd=work, env=ccx_env(),
                              stdout=log, stderr=subprocess.STDOUT)
    frd = work / f"{job}.frd"
    if proc.returncode != 0 or not frd.is_file():
        raise RuntimeError(f"ccx failed on the {name} mesh; see {work / 'ccx.log'}")
    res = read_frd(frd)
    ids = used + 1
    U = np.zeros((len(coords), 3))
    S = np.zeros((len(coords), 6))
    U[used] = [res["DISP"][i][:3] for i in ids]
    S[used] = [res["STRESS"][i][:6] for i in ids]
    vm = von_mises(S)
    out = {"name": name, "elements": len(conn), "nodes": len(used),
           "seconds": time.time() - t0, "load": total}
    p1 = [node_at(coords, (HOLE_X, s * HOLE_D / 2, THICK), used) for s in (1, -1)]
    out["p1"] = np.mean([vm[n] for n, _ in p1])
    out["p1_off"] = max(dist for _, dist in p1)
    rim = used[(np.abs(coords[used, 2] - THICK) < 1e-6)
               & (np.abs(np.hypot(coords[used, 0] - HOLE_X, coords[used, 1]) - HOLE_D / 2) < 1e-4)]
    k = rim[np.argmax(vm[rim])]
    out["rim_max"] = vm[k]
    out["rim_max_angle"] = math.degrees(math.atan2(abs(coords[k, 1]), coords[k, 0] - HOLE_X))
    side, _ = node_at(coords, (HOLE_X - HOLE_D / 2, 0.0, THICK), used)
    out["side"] = vm[side]
    n2, out["p2_off"] = node_at(coords, (75.0, 0.0, THICK), used)
    out["p2"], out["p2_sx"] = vm[n2], S[n2, 0]
    edge = used[(np.abs(coords[used, 0] - LENGTH) < 1e-6) & (np.abs(coords[used, 1]) < 1e-6)]
    zs = coords[edge, 2]
    order = np.argsort(zs)
    out["p3"] = abs(np.interp(THICK / 2, zs[order], U[edge[order], 2]))
    face = used[np.abs(coords[used, 0] - LENGTH) < 1e-6]
    out["p3_face_mean"] = abs(U[face, 2].mean())
    wall = used[np.abs(coords[used, 0]) < 1e-6]
    out["wall_max"] = vm[wall].max()
    k = used[np.argmax(vm[used])]
    out["max"], out["max_at"] = vm[k], coords[k]
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--step", type=Path, default=STEP, help="the Lab 1 start file")
    ap.add_argument("--meshes", type=int, default=len(MESHES), help="how many of the four meshes to run")
    args = ap.parse_args()
    step = args.step if args.step.is_file() else None
    print("Geometry:", args.step if step else "built from the stated dimensions (start file not found)")

    b, t, l = WIDTH, THICK, LENGTH
    I = b * t**3 / 12
    I_net = (b - HOLE_D) * t**3 / 12
    c = t / 2
    hand = {"p2": F * (l - 75.0) * c / I,
            "nom1": F * (l - HOLE_X) * c / I_net,
            "p3": F * l**3 / (3 * E * I),
            "wall": F * l * c / I}

    if not (os.path.isfile(CCX) and os.access(CCX, os.X_OK)):
        print("CalculiX not found")
        return 1
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    results = [run(m[0], m[1:], step) for m in MESHES[:args.meshes]]

    print()
    for r in results:
        print(f"{r['name']:>6} mesh: {r['elements']} C3D10 elements, {r['nodes']} nodes, "
              f"ccx {r['seconds']:.1f} s; applied load {r['load']:.3f} N; "
              f"probe nodes within {max(r['p1_off'], r['p2_off']):.2e} mm of the points")
    print()
    head = f"{'Quantity':<52}{'Hand':>9}" + "".join(f"{r['name']:>10}" for r in results)
    print(head)

    def line(label, h, key, fmt="{:10.2f}"):
        hs = f"{h:9.3f}" if h is not None else f"{'-':>9}"
        print(f"{label:<52}{hs}" + "".join(fmt.format(r[key]) for r in results))

    line("Point 2: von Mises, top face, 75 mm (MPa)", hand["p2"], "p2")
    line("Point 2: bending stress sigma_x (MPa)", hand["p2"], "p2_sx")
    line("Point 1: von Mises at the hole flank, top (MPa)", None, "p1")
    line("Largest von Mises on the hole's top edge (MPa)", None, "rim_max")
    line("  its angle from the plate's axis (deg)", None, "rim_max_angle", "{:10.1f}")
    line("Hole edge on the side facing the support (MPa)", None, "side")
    print(f"{'Point 1: net-section nominal stress (MPa)':<52}{hand['nom1']:9.3f}")
    print(f"{'Point 1: K_t = von Mises at point 1 / nominal':<52}{'-':>9}"
          + "".join(f"{r['p1'] / hand['nom1']:10.3f}" for r in results))
    line("Point 3: deflection, center of the end face (mm)", hand["p3"], "p3", "{:10.4f}")
    line("  mean over the end face (mm)", hand["p3"], "p3_face_mean", "{:10.4f}")
    line("Largest von Mises on the fixed face x = 0 (MPa)", None, "wall_max")
    line("Largest von Mises anywhere (MPa)", None, "max")
    print(f"{'  support-section nominal Mc/I (MPa)':<52}{hand['wall']:9.3f}")
    for r in results:
        x, y, z = r["max_at"]
        print(f"  {r['name']} mesh: largest von Mises at x = {x:.2f}, y = {y:.2f}, z = {z:.2f} mm")
    return 0


if __name__ == "__main__":
    sys.exit(main())
