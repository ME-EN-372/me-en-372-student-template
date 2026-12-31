"""Independent CalculiX check of the Lab 5 perpendicular beams: a sharp
inside corner whose peak stress never settles.

Model (units mm, N, MPa): the start file lab05-perpendicular-beams.step, two
20 mm by 20 mm square beams in an L, an upright 100 mm tall and an arm that
reaches 120 mm from the back of the upright, with a sharp inside corner where
the underside of the arm meets the upright (the edge x = 20 mm, z = 80 mm).
Structural steel, E = 200,000 MPa, nu = 0.3. As in the lab, the bottom face of
the upright is fixed and the free end face of the arm carries 1,000 N along x,
applied as a uniform traction.

gmsh (pip install gmsh) meshes the start file with quadratic tetrahedra
(C3D10), graded from an element size h along the corner edge to 4 mm far
from it, for a ladder of h. The script prints the largest von Mises stress on
the corner edge for each mesh and the change from the previous one. At a
rounded feature the change shrinks towards zero as h is halved; at this
corner it does not, because the exact stress there is infinite.

The start file is looked for beside this script, then in the folder named by
the environment variable LAB_GEOMETRY. Runs CalculiX if it is found
(environment variable CCX, else `ccx` on the PATH) on one thread.
"""

import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

STEP_NAME = "lab05-perpendicular-beams.step"
E, NU = 200000.0, 0.3
F = 1000.0
H_FAR = 4.0
LADDER = [2.0, 1.0, 0.5, 0.25, 0.125]   # element size along the corner edge, mm
CORNER = (20.0, 80.0)                   # the edge x = 20, z = 80, along y

CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_DIR = Path(tempfile.gettempdir()) / "ccx-lab5-sharp-corner"


def find_step():
    here = Path(__file__).resolve().parent
    for folder in (here, Path(os.environ.get("LAB_GEOMETRY", here))):
        if (folder / STEP_NAME).is_file():
            return folder / STEP_NAME
    sys.exit(f"{STEP_NAME} not found: put it beside this script or set LAB_GEOMETRY "
             "to the folder that holds it (labs/geometry/ in the student template)")


def build_mesh(step, h):
    import gmsh
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.occ.importShapes(str(step))
    gmsh.model.occ.synchronize()
    edges = []
    for _, c in gmsh.model.getEntities(1):
        x0, y0, z0, x1, y1, z1 = gmsh.model.getBoundingBox(1, c)
        if abs(x0 - CORNER[0]) < 1e-6 and abs(x1 - CORNER[0]) < 1e-6 \
                and abs(z0 - CORNER[1]) < 1e-6 and abs(z1 - CORNER[1]) < 1e-6:
            edges.append(c)
    if not edges:
        raise RuntimeError("corner edge not found")
    fd = gmsh.model.mesh.field.add("Distance")
    gmsh.model.mesh.field.setNumbers(fd, "CurvesList", edges)
    gmsh.model.mesh.field.setNumber(fd, "Sampling", 200)
    ft = gmsh.model.mesh.field.add("Threshold")
    gmsh.model.mesh.field.setNumber(ft, "InField", fd)
    gmsh.model.mesh.field.setNumber(ft, "SizeMin", h)
    gmsh.model.mesh.field.setNumber(ft, "SizeMax", H_FAR)
    gmsh.model.mesh.field.setNumber(ft, "DistMin", 2 * h)
    gmsh.model.mesh.field.setNumber(ft, "DistMax", 15.0)
    gmsh.model.mesh.field.setAsBackgroundMesh(ft)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromPoints", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 0)
    gmsh.option.setNumber("Mesh.ElementOrder", 2)
    gmsh.option.setNumber("Mesh.Algorithm3D", 10)
    gmsh.model.mesh.generate(3)
    tags, xyz, _ = gmsh.model.mesh.getNodes()
    etypes, _, enodes = gmsh.model.mesh.getElements(3)
    gmsh.finalize()
    k = list(etypes).index(11)                   # 10-node tetrahedra
    index = {int(t): i for i, t in enumerate(tags)}
    nodes = xyz.reshape(-1, 3)
    conn = np.array([index[int(t)] for t in enodes[k]]).reshape(-1, 10)
    conn = conn[:, [0, 1, 2, 3, 4, 5, 6, 7, 9, 8]]  # gmsh to CalculiX mid-edge order
    return nodes, conn


def write_inp(path, nodes, conn):
    x, z = nodes[:, 0], nodes[:, 2]
    fixed = np.where(np.abs(z) < 1e-6)[0] + 1
    # CalculiX C3D10 faces: 1 = (1,2,3), 2 = (1,4,2), 3 = (2,4,3), 4 = (3,4,1)
    face_nodes = [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)]
    loaded = []
    on_end = np.abs(x - 120.0) < 1e-6
    for e, c in enumerate(conn):
        for k, fn in enumerate(face_nodes):
            if all(on_end[c[i]] for i in fn):
                loaded.append((e + 1, k + 1))
    traction = F / (20.0 * 20.0)
    with open(path, "w") as f:
        f.write("*HEADING\nLab 5 perpendicular beams\n*NODE\n")
        for i, p in enumerate(nodes, 1):
            f.write(f"{i}, {p[0]:.9f}, {p[1]:.9f}, {p[2]:.9f}\n")
        f.write("*ELEMENT, TYPE=C3D10, ELSET=EALL\n")
        for e, c in enumerate(conn, 1):
            f.write(f"{e}, " + ", ".join(str(n + 1) for n in c) + "\n")
        f.write("*NSET, NSET=FIXED\n")
        for i in range(0, len(fixed), 12):
            f.write(", ".join(str(n) for n in fixed[i:i + 12]) + "\n")
        f.write(f"*MATERIAL, NAME=STEEL\n*ELASTIC\n{E}, {NU}\n")
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n")
        f.write("*STEP\n*STATIC\n*BOUNDARY\nFIXED, 1, 3, 0.0\n*DLOAD\n")
        for e, k in loaded:
            f.write(f"{e}, P{k}, {-traction:.9f}\n")
        f.write("*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n")


def read_frd(path):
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
    xx, yy, zz, xy, yz, zx = s.T
    return np.sqrt(0.5 * ((xx - yy)**2 + (yy - zz)**2 + (zz - xx)**2)
                   + 3 * (xy**2 + yz**2 + zx**2))


def run(step, h):
    nodes, conn = build_mesh(step, h)
    job = f"corner_h{h:g}".replace(".", "p")
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    write_inp(RUN_DIR / f"{job}.inp", nodes, conn)
    t0 = time.time()
    with open(RUN_DIR / f"{job}.log", "w") as log:
        proc = subprocess.run([CCX, "-i", job], cwd=RUN_DIR,
                              env=dict(os.environ, OMP_NUM_THREADS="1"),
                              stdout=log, stderr=subprocess.STDOUT)
    frd = RUN_DIR / f"{job}.frd"
    if proc.returncode != 0 or not frd.is_file():
        raise RuntimeError(f"ccx failed for h = {h}; see {RUN_DIR / (job + '.log')}")
    res = read_frd(frd)["STRESS"]
    used = np.unique(conn) + 1
    S = np.zeros((len(nodes), 6))
    for i in used:
        S[i - 1] = res[int(i)][:6]
    vm = von_mises(S)
    x, z = nodes[:, 0], nodes[:, 2]
    edge = (np.abs(x - CORNER[0]) < 1e-6) & (np.abs(z - CORNER[1]) < 1e-6)
    return dict(h=h, n_el=len(conn), corner=vm[edge].max(), wall=time.time() - t0)


def main():
    step = find_step()
    print(f"{'h at corner':>11} {'elements':>9} {'corner von Mises':>17} {'change':>8} {'solve':>7}")
    prev = None
    for h in LADDER:
        out = run(step, h)
        change = "" if prev is None else f"{100 * (out['corner'] - prev) / prev:+.1f}%"
        print(f"{h:>8.3f} mm {out['n_el']:>9d} {out['corner']:>13.2f} MPa {change:>8} {out['wall']:>6.1f}s")
        prev = out["corner"]
    return 0


if __name__ == "__main__":
    sys.exit(main())
