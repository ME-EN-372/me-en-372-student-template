"""Independent CalculiX check of the Lab 8 keyseat shaft in torsion.

Model (units mm, N, MPa): the Lab 8 start file, lab08-keyseat-shaft.step, a
shaft stepped from 32 mm to 25 mm diameter along z, with an end-milled keyseat
8 mm wide and 4 mm deep (floor at x = 8.5 mm, from z = 84 to 116 mm) whose
floor fillets have a 0.5 mm radius. Structural steel, E = 200 000 MPa,
nu = 0.3. Every node on the 32 mm end face (z = 0) is fixed in all three
translations. A torque T = 60 000 N mm about z acts on the 25 mm end face
(z = 150 mm) through a rigid body: *RIGID BODY ties that face to a reference
node on the axis, and the moment is a *CLOAD on degree of freedom 3 of the
rotational node. A round shaft's cross sections stay plane in torsion, so a
rigid end face does not disturb the stress, and it is 34 mm from the keyseat.

Mesh: gmsh 5 meshes the STEP file in quadratic tetrahedra (C3D10), 3 mm away
from the keyseat and graded down to the fillet size on the four floor-fillet
faces, the way the handout refines them in Ansys Workbench: 0.30, 0.20 and
0.133 mm, a constant ratio of 1.5.

For each fillet size the script writes the input deck under the temporary
folder, runs CalculiX on one thread (OMP_NUM_THREADS=1; environment variable
CCX, else `ccx` on the PATH; on Ubuntu, `sudo apt-get install -y
calculix-ccx`), reads the nodal stresses from the .frd file and prints the
largest maximum shear stress, (s1 - s3)/2, on the fillet faces, the K_ts it
gives against the gross-section nominal 16 T / (pi d^3) with d = 25 mm, and
four checks: the far-field surface shear against the hand value, the reaction
moment, where the largest value in the whole model sits, and the step's
inside corner (which is sharp in the start file).

A second way, printed at the end: the same cross section solved as 2D
Saint-Venant torsion (the Prandtl stress function, quadratic triangles, scipy),
which gives the factor for a keyseat long enough that its ends do not matter.

Run from a clean folder (gmsh, numpy and scipy from the user site):
    python ccx_lab8_keyseat.py                      # fetches the STEP file
    python ccx_lab8_keyseat.py --step path/to/lab08-keyseat-shaft.step
    python ccx_lab8_keyseat.py --sizes 0.30 0.20    # a shorter ladder
    python ccx_lab8_keyseat.py --corner 1.0 0.3 0.1 # also refine the sharp corner
The three fillet sizes and the 2D check take about two minutes on one thread;
the three corner runs, which the key quotes, add about three more.
"""

import argparse
import math
import os
import resource
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

import numpy as np

T = 60_000.0          # N mm
D_SMALL = 25.0        # mm, the keyed section
E, NU = 200_000.0, 0.3
GLOBAL_SIZE = 3.0     # mm
TAU_NOM = 16 * T / (math.pi * D_SMALL**3)
KTS_CHART = 3.0       # end-milled keyseat in torsion, r/d = 0.02 (Shigley section 7-4)
ANSYS = {0.30: 48.48, 0.20: 48.72}  # Fall 2026 Ansys run, max shear at the fillet, MPa

STEP_URL = ("https://raw.githubusercontent.com/ME-EN-372/me-en-372-student-template/"
            "main/labs/geometry/lab08-keyseat-shaft.step")
CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_DIR = Path(tempfile.gettempdir()) / "ccx-lab8-keyseat"
GMSH_TO_CCX = [0, 1, 2, 3, 4, 5, 6, 7, 9, 8]  # gmsh tet10 edge order -> CalculiX C3D10


def find_step(arg):
    """The start file: the path given, a checkout's main branch, or the web."""
    if arg:
        return Path(arg)
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    dest = RUN_DIR / "lab08-keyseat-shaft.step"
    if dest.is_file():
        return dest
    here = Path(__file__).resolve().parent
    try:
        data = subprocess.run(["git", "show", "origin/main:labs/geometry/lab08-keyseat-shaft.step"],
                              cwd=here, capture_output=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        data = urllib.request.urlopen(STEP_URL, timeout=30).read()
    dest.write_bytes(data)
    return dest


def classify_surfaces(gmsh):
    """Tags of the fixed face, the loaded face and the four keyseat floor fillets,
    found from the geometry rather than hard-coded."""
    fixed = loaded = None
    fillets = []
    for _, tag in gmsh.model.getEntities(2):
        x0, y0, z0, x1, y1, z1 = gmsh.model.getBoundingBox(2, tag)
        kind = gmsh.model.getType(2, tag)
        if kind == "Plane" and z1 - z0 < 1e-6 and abs(z0) < 1e-6:
            fixed = tag
        elif kind == "Plane" and z1 - z0 < 1e-6 and abs(z0 - 150.0) < 1e-6:
            loaded = tag
        elif kind in ("Cylinder", "Torus") and x1 - x0 < 0.6 and x0 > 8.0:
            fillets.append(tag)  # the 0.5 mm fillets between the floor and the walls
    assert fixed and loaded and len(fillets) == 4, (fixed, loaded, fillets)
    return fixed, loaded, sorted(fillets)


def build_mesh(step, h_fillet, h_corner=None):
    import gmsh
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    gmsh.option.setNumber("General.NumThreads", 1)
    gmsh.model.occ.importShapes(str(step))
    gmsh.model.occ.synchronize()
    fixed, loaded, fillets = classify_surfaces(gmsh)
    dist = gmsh.model.mesh.field.add("Distance")
    gmsh.model.mesh.field.setNumbers(dist, "SurfacesList", fillets)
    gmsh.model.mesh.field.setNumber(dist, "Sampling", 60)
    thr = gmsh.model.mesh.field.add("Threshold")
    gmsh.model.mesh.field.setNumber(thr, "InField", dist)
    gmsh.model.mesh.field.setNumber(thr, "SizeMin", h_fillet)
    gmsh.model.mesh.field.setNumber(thr, "SizeMax", GLOBAL_SIZE)
    gmsh.model.mesh.field.setNumber(thr, "DistMin", 0.25)
    gmsh.model.mesh.field.setNumber(thr, "DistMax", 4.0)
    background = thr
    if h_corner:
        # the step's inside corner: the circle r = 12.5 mm at z = 50 mm
        corner = [t for _, t in gmsh.model.getEntities(1)
                  if abs(gmsh.model.getBoundingBox(1, t)[2] - 50.0) < 1e-6
                  and abs(gmsh.model.getBoundingBox(1, t)[5] - 50.0) < 1e-6
                  and abs(gmsh.model.getBoundingBox(1, t)[3] - 12.5) < 1e-3]
        dc = gmsh.model.mesh.field.add("Distance")
        gmsh.model.mesh.field.setNumbers(dc, "CurvesList", corner)
        gmsh.model.mesh.field.setNumber(dc, "Sampling", 200)
        tc = gmsh.model.mesh.field.add("Threshold")
        gmsh.model.mesh.field.setNumber(tc, "InField", dc)
        gmsh.model.mesh.field.setNumber(tc, "SizeMin", h_corner)
        gmsh.model.mesh.field.setNumber(tc, "SizeMax", GLOBAL_SIZE)
        gmsh.model.mesh.field.setNumber(tc, "DistMin", 0.25)
        gmsh.model.mesh.field.setNumber(tc, "DistMax", 4.0)
        background = gmsh.model.mesh.field.add("Min")
        gmsh.model.mesh.field.setNumbers(background, "FieldsList", [thr, tc])
    gmsh.model.mesh.field.setAsBackgroundMesh(background)
    for key, val in [("Mesh.MeshSizeExtendFromBoundary", 0), ("Mesh.MeshSizeFromPoints", 0),
                     ("Mesh.MeshSizeFromCurvature", 0), ("Mesh.MeshSizeMax", GLOBAL_SIZE),
                     ("Mesh.ElementOrder", 2), ("Mesh.HighOrderOptimize", 0)]:
        gmsh.option.setNumber(key, val)
    gmsh.model.mesh.generate(3)

    tags, coords, _ = gmsh.model.mesh.getNodes()
    order = np.argsort(tags)
    tags, nodes = tags[order], coords.reshape(-1, 3)[order]
    assert np.array_equal(tags, np.arange(1, len(tags) + 1)), "gmsh node tags are not 1..n"
    etypes, _, enodes = gmsh.model.mesh.getElements(3)
    assert list(etypes) == [11], f"expected only 10-node tetrahedra, got types {list(etypes)}"
    conn = enodes[0].reshape(-1, 10)[:, GMSH_TO_CCX].astype(int)

    def face_nodes(tag):
        return np.unique(gmsh.model.mesh.getNodes(2, tag, includeBoundary=True)[0]).astype(int)

    sets = {"FIXED": face_nodes(fixed), "LOADED": face_nodes(loaded),
            "FILLET": np.unique(np.concatenate([face_nodes(t) for t in fillets]))}
    gmsh.finalize()
    return nodes, conn, sets


def write_set(f, name, ids):
    f.write(f"*NSET, NSET={name}\n")
    for k in range(0, len(ids), 10):
        f.write(", ".join(str(v) for v in ids[k:k + 10]) + "\n")


def write_inp(path, nodes, conn, sets):
    nn = len(nodes)
    ref, rot = nn + 1, nn + 2
    with open(path, "w") as f:
        f.write("*HEADING\nLab 8 keyseat shaft, T 60 000 N mm, C3D10\n")
        f.write("*NODE, NSET=NALL\n")
        for i, (x, y, z) in enumerate(nodes, start=1):
            f.write(f"{i}, {x:.12g}, {y:.12g}, {z:.12g}\n")
        f.write(f"*NODE, NSET=NRIG\n{ref}, 0, 0, 150\n{rot}, 0, 0, 150\n")
        f.write("*ELEMENT, TYPE=C3D10, ELSET=EALL\n")
        for e, c in enumerate(conn, start=1):
            f.write(f"{e}, " + ", ".join(map(str, c)) + "\n")
        for name, ids in sets.items():
            write_set(f, name, ids)
        f.write(f"*MATERIAL, NAME=STEEL\n*ELASTIC\n{E:g}, {NU:g}\n")
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n")
        f.write(f"*RIGID BODY, NSET=LOADED, REF NODE={ref}, ROT NODE={rot}\n")
        f.write("*STEP\n*STATIC\n")
        f.write("*BOUNDARY\nFIXED, 1, 3\n")
        f.write(f"*CLOAD\n{rot}, 3, {T:g}\n")
        f.write("*NODE PRINT, NSET=FIXED\nRF\n")
        f.write("*NODE FILE\nU\n*EL FILE\nS\n")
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


def fixed_face_moment(dat, nodes):
    """Moment about z of the nodal reaction forces at the fixed face (.dat print)."""
    rows, on = [], False
    with open(dat) as f:
        for line in f:
            if "forces (fx,fy,fz) for set FIXED" in line:
                on, rows = True, []
                continue
            parts = line.split()
            if on and len(parts) == 4:
                try:
                    rows.append([float(p) for p in parts])
                    continue
                except ValueError:
                    pass
            if on and rows and not parts:
                on = False
    rf = np.array(rows)
    i = rf[:, 0].astype(int) - 1
    return float(np.sum(nodes[i, 0] * rf[:, 2] - nodes[i, 1] * rf[:, 1]))


def max_shear(sig):
    """(s1 - s3)/2 from rows (xx, yy, zz, xy, yz, zx)."""
    m = np.empty((len(sig), 3, 3))
    m[:, 0, 0], m[:, 1, 1], m[:, 2, 2] = sig[:, 0], sig[:, 1], sig[:, 2]
    m[:, 0, 1] = m[:, 1, 0] = sig[:, 3]
    m[:, 1, 2] = m[:, 2, 1] = sig[:, 4]
    m[:, 0, 2] = m[:, 2, 0] = sig[:, 5]
    p = np.linalg.eigvalsh(m)
    return 0.5 * (p[:, 2] - p[:, 0])


def run_one(step, h, h_corner=None):
    nodes, conn, sets = build_mesh(step, h, h_corner)
    job = f"keyseat_{str(h).replace('.', 'p')}" + (f"_corner_{str(h_corner).replace('.', 'p')}" if h_corner else "")
    inp = RUN_DIR / f"{job}.inp"
    write_inp(inp, nodes, conn, sets)
    env = dict(os.environ, OMP_NUM_THREADS="1")
    t0 = time.time()
    with open(RUN_DIR / f"{job}.log", "w") as log:
        proc = subprocess.run([CCX, "-i", job], cwd=RUN_DIR, env=env,
                              stdout=log, stderr=subprocess.STDOUT)
    wall = time.time() - t0
    frd = RUN_DIR / f"{job}.frd"
    if proc.returncode != 0 or not frd.is_file():
        raise RuntimeError(f"ccx failed (exit {proc.returncode}); see {RUN_DIR / (job + '.log')}")

    res = read_frd(frd)
    nn = len(nodes)
    S = np.array([res["STRESS"][i][:6] for i in range(1, nn + 1)])
    tmax = max_shear(S)
    vm = np.sqrt(0.5 * ((S[:, 0] - S[:, 1])**2 + (S[:, 1] - S[:, 2])**2 + (S[:, 2] - S[:, 0])**2)
                 + 3 * (S[:, 3]**2 + S[:, 4]**2 + S[:, 5]**2))
    x, y, z = nodes.T
    r = np.hypot(x, y)

    fil = sets["FILLET"] - 1
    kf = fil[int(np.argmax(tmax[fil]))]
    kg = int(np.argmax(tmax))

    # Far field: the 25 mm surface between the step (z = 50) and the keyseat (z = 84)
    far = (np.abs(r - 12.5) < 1e-3) & (z > 62) & (z < 72)
    th = np.arctan2(y[far], x[far])
    tau_tz = -np.sin(th) * S[far, 5] + np.cos(th) * S[far, 4]

    # The fillet split in two: the straight sides (z = 88 to 112 mm) and the rounded ends
    zf = z[fil]
    straight = fil[(zf > 88.0) & (zf < 112.0)]
    ends = fil[(zf <= 88.0) | (zf >= 112.0)]

    # The step's inside corner, r = 12.5 mm at z = 50 mm (sharp in the start file)
    corner = (np.abs(r - 12.5) < 1e-3) & (np.abs(z - 50.0) < 1e-3)

    return {
        "h": h, "elements": len(conn), "nodes": nn, "wall": wall,
        "fillet": tmax[kf], "fillet_at": nodes[kf], "fillet_vm": vm[kf], "global": tmax[kg], "global_at": nodes[kg],
        "far_mean": tau_tz.mean(), "far_min": tau_tz.min(), "far_max": tau_tz.max(),
        "corner": tmax[corner].max() if corner.any() else float("nan"),
        "straight": tmax[straight].max(), "ends": tmax[ends].max(),
        "straight_mid": tmax[straight[np.abs(z[straight] - 100.0) < 4.0]].max(),
        "mz": fixed_face_moment(RUN_DIR / f"{job}.dat", nodes),
    }


# ---------------------------------------------------------------------------
# A second way: the long-keyseat limit. Saint-Venant torsion of the keyed cross
# section (the 25 mm circle less the 8 mm by 4 mm keyseat with its 0.5 mm floor
# fillets), solved with the Prandtl stress function phi: lap(phi) = -2 G theta,
# phi = 0 on the boundary, T = 2 * integral(phi dA), tau = |grad phi|. Quadratic
# triangles from gmsh, solved here with scipy (not CalculiX, which has no 2D
# heat-conduction element in this version). This is the factor a keyseat
# would reach if it were long enough for its ends not to matter.
def section_2d(h_fine, keyed=True, h_max=0.5):
    import gmsh
    import scipy.sparse as sp
    import scipy.sparse.linalg as spla
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
    disk = gmsh.model.occ.addDisk(0, 0, 0, 12.5, 12.5)
    if keyed:
        slot = gmsh.model.occ.addRectangle(8.5, -4.0, 0, 6.0, 8.0, roundedRadius=0.5)
        gmsh.model.occ.cut([(2, disk)], [(2, slot)])
    gmsh.model.occ.synchronize()
    curves = [t for _, t in gmsh.model.getEntities(1)]
    fil = [c for c in curves if (lambda b: b[3] - b[0] < 0.6 and b[4] - b[1] < 0.6 and b[0] > 8.4 and b[3] < 9.1)(gmsh.model.getBoundingBox(1, c))]
    if fil:
        d = gmsh.model.mesh.field.add("Distance"); gmsh.model.mesh.field.setNumbers(d, "CurvesList", fil); gmsh.model.mesh.field.setNumber(d, "Sampling", 400)
        t = gmsh.model.mesh.field.add("Threshold"); gmsh.model.mesh.field.setNumber(t, "InField", d)
        gmsh.model.mesh.field.setNumber(t, "SizeMin", h_fine); gmsh.model.mesh.field.setNumber(t, "SizeMax", h_max)
        gmsh.model.mesh.field.setNumber(t, "DistMin", 0.02); gmsh.model.mesh.field.setNumber(t, "DistMax", 2.0)
        gmsh.model.mesh.field.setAsBackgroundMesh(t)
        for k, v in [("Mesh.MeshSizeExtendFromBoundary", 0), ("Mesh.MeshSizeFromPoints", 0), ("Mesh.MeshSizeFromCurvature", 0)]: gmsh.option.setNumber(k, v)
    gmsh.option.setNumber("Mesh.MeshSizeMax", h_max if fil else h_fine)
    gmsh.option.setNumber("Mesh.ElementOrder", 2)
    gmsh.model.mesh.generate(2)
    tags, coords, _ = gmsh.model.mesh.getNodes(); o = np.argsort(tags); X = coords.reshape(-1, 3)[o][:, :2]
    et, _, en = gmsh.model.mesh.getElements(2)
    idx = np.empty(int(tags.max()) + 1, int); idx[tags[o].astype(int)] = np.arange(len(o))
    conn = idx[en[0].astype(int)].reshape(-1, 6)
    bnd = idx[np.unique(np.concatenate([gmsh.model.mesh.getNodes(1, c, includeBoundary=True)[0] for c in curves])).astype(int)]
    gmsh.finalize()
    # P2 shapes on the reference triangle; gmsh order: 0,1,2 corners, 3=(0,1), 4=(1,2), 5=(2,0)
    def dN(xi, eta):
        l0 = 1 - xi - eta
        dxi = np.array([-(4*l0 - 1), 4*xi - 1, 0, 4*(l0 - xi), 4*eta, -4*eta])
        deta = np.array([-(4*l0 - 1), 0, 4*eta - 1, -4*xi, 4*xi, 4*(l0 - eta)])
        return np.vstack([dxi, deta])
    def N(xi, eta):
        l0 = 1 - xi - eta
        return np.array([l0*(2*l0 - 1), xi*(2*xi - 1), eta*(2*eta - 1), 4*l0*xi, 4*xi*eta, 4*eta*l0])
    a, b = 0.445948490915965, 0.091576213509771
    gp = [(a, a), (1-2*a, a), (a, 1-2*a), (b, b), (1-2*b, b), (b, 1-2*b)]
    gw = [0.223381589678011/2]*3 + [0.109951743655322/2]*3
    ne = len(conn); rows, cols, vals = [], [], []; f = np.zeros(len(X)); area = 0.0
    xe = X[conn]  # ne x 6 x 2
    Ke = np.zeros((ne, 6, 6)); fe = np.zeros((ne, 6)); Ae = np.zeros((ne, 6))
    for (xi, eta), w in zip(gp, gw):
        D = dN(xi, eta); Nv = N(xi, eta)
        J = np.einsum("ak,ekc->eac", D, xe)          # ne x 2 x 2
        det = J[:, 0, 0]*J[:, 1, 1] - J[:, 0, 1]*J[:, 1, 0]
        Ji = np.stack([np.stack([J[:, 1, 1], -J[:, 0, 1]], -1), np.stack([-J[:, 1, 0], J[:, 0, 0]], -1)], 1) / det[:, None, None]
        G = np.einsum("eab,bk->eak", Ji, D)          # ne x 2 x 6 physical gradients
        Ke += w * det[:, None, None] * np.einsum("eai,eaj->eij", G, G)
        fe += w * det[:, None] * 2.0 * Nv[None, :]
        Ae += w * det[:, None] * Nv[None, :]
        area += np.sum(w * det)
    I = np.repeat(conn, 6, axis=1).ravel(); Jc = np.tile(conn, (1, 6)).ravel()
    K = sp.csr_matrix((Ke.ravel(), (I, Jc)), shape=(len(X), len(X)))
    np.add.at(f, conn.ravel(), fe.ravel())
    free = np.setdiff1d(np.arange(len(X)), bnd)
    phi = np.zeros(len(X)); phi[free] = spla.spsolve(K[free][:, free].tocsc(), f[free])
    T = 2 * np.sum(Ae * phi[conn])
    # |grad phi| at every element node (unaveraged)
    ref = [(0, 0), (1, 0), (0, 1), (0.5, 0), (0.5, 0.5), (0, 0.5)]
    gmax = 0.0; at = None
    for n, (xi, eta) in enumerate(ref):
        D = dN(xi, eta); J = np.einsum("ak,ekc->eac", D, xe)
        det = J[:, 0, 0]*J[:, 1, 1] - J[:, 0, 1]*J[:, 1, 0]
        Ji = np.stack([np.stack([J[:, 1, 1], -J[:, 0, 1]], -1), np.stack([-J[:, 1, 0], J[:, 0, 0]], -1)], 1) / det[:, None, None]
        G = np.einsum("eab,bk->eak", Ji, D); g = np.einsum("eak,ek->ea", G, phi[conn]); m = np.hypot(g[:, 0], g[:, 1])
        k = int(np.argmax(m))
        if m[k] > gmax: gmax, at = m[k], X[conn[k, n]]
    tau_nom = 16 * T / (math.pi * 25.0**3)
    return len(conn), area, T, gmax, at, tau_nom


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--step", help="path to lab08-keyseat-shaft.step (fetched if omitted)")
    ap.add_argument("--sizes", type=float, nargs="+", default=[0.30, 0.20, 0.133],
                    help="fillet element sizes in mm")
    ap.add_argument("--no-section", action="store_true",
                    help="skip the 2D cross-section check of the long-keyseat limit")
    ap.add_argument("--corner", type=float, nargs="*", default=[],
                    help="also refine the step's inside corner to these sizes (mm), with the "
                         "last fillet size, to show that the sharp corner never settles")
    args = ap.parse_args()
    if not (os.path.isfile(CCX) and os.access(CCX, os.X_OK)):
        print("CalculiX (ccx) not found; set CCX or install calculix-ccx")
        return 1
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    step = find_step(args.step)

    print(f"Hand: tau_nom = 16 T / (pi d^3) = {TAU_NOM:.4f} MPa; table K_ts (first estimate, §7-4) {KTS_CHART} "
          f"gives {KTS_CHART * TAU_NOM:.2f} MPa at the fillet\n")
    print(f"{'Fillet size':>11} {'Elements':>9} {'Nodes':>8} {'tau_max fillet':>15} {'K_ts':>7} "
          f"{'change':>8} {'Ansys':>7} {'ccx s':>7}")
    prev, results = None, []
    for h in args.sizes:
        out = run_one(step, h)
        results.append(out)
        kts = out["fillet"] / TAU_NOM
        change = f"{100 * (out['fillet'] - prev) / prev:+.1f}%" if prev else "n/a"
        ans = ANSYS.get(round(h, 2))
        print(f"{h:>11.3f} {out['elements']:>9d} {out['nodes']:>8d} {out['fillet']:>13.2f}   "
              f"{kts:>7.3f} {change:>8} {('%.2f' % ans) if ans else '':>7} {out['wall']:>7.0f}")
        prev = out["fillet"]

    last = results[-1]
    fx, fy, fz = last["fillet_at"]
    gx, gy, gz = last["global_at"]
    print()
    print(f"Peak on the fillet faces at x = {fx:.2f}, y = {fy:.2f}, z = {fz:.2f} mm "
          f"(the keyseat's rounded ends are centered at z = 88 and 112 mm)")
    print(f"Fillet maximum on the straight sides {last['straight']:.2f} MPa "
          f"(within 4 mm of mid-length {last['straight_mid']:.2f}); on the rounded ends "
          f"{last['ends']:.2f} MPa")
    print(f"Largest max shear anywhere: {last['global']:.2f} MPa at x = {gx:.2f}, y = {gy:.2f}, "
          f"z = {gz:.2f} mm")
    print(f"Far field, 25 mm surface at z = 62 to 72 mm: tau_theta_z mean {last['far_mean']:.3f} MPa "
          f"(range {last['far_min']:.3f} to {last['far_max']:.3f}) against hand {TAU_NOM:.3f} MPa, "
          f"{100 * (last['far_mean'] - TAU_NOM) / TAU_NOM:+.2f}%")
    print(f"Step's inside corner (sharp, r = 12.5 mm at z = 50 mm), 3 mm mesh there: "
          f"{last['corner']:.2f} MPa")
    print(f"Von Mises at the fillet peak: {last['fillet_vm']:.2f} MPa, "
          f"{last['fillet_vm'] / TAU_NOM:.2f} times tau_nom (the wrong quantity for K_ts)")
    print(f"Reaction moment about z at the fixed face: {last['mz']:.1f} N mm (applied {T:.0f})")
    if not args.no_section:
        ne0, _, T0, g0, _, tn0 = section_2d(0.3, keyed=False)
        ne1, _, T1, g1, at1, tn1 = section_2d(0.02, keyed=True)
        print(f"2D check, plain circle: K = {g0 / tn0:.4f} (exact 1), T/(G theta) {T0:.1f} = J")
        print(f"2D check, keyed section ({ne1} quadratic triangles): K_ts = {g1 / tn1:.3f} for a "
              f"keyseat long enough for its ends not to matter; peak at x = {at1[0]:.2f}, "
              f"y = {at1[1]:.2f} mm, on a floor fillet")
    for hc in args.corner:
        out = run_one(step, args.sizes[-1], hc)
        print(f"Step's inside corner refined to {hc:.3f} mm: max shear there {out['corner']:.2f} MPa "
              f"({out['elements']} elements)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
