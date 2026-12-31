"""Independent CalculiX check of the Lab 12 bolted joint.

Model (units mm, N, MPa), the dimensions the Lab 12 handout states, which are
those of lab12-bolted-joint.step: two steel plates 100 x 60 x 12 mm with an
11 mm clearance hole, clamped by a bolt drawn as a plain 10 mm rod through the
24 mm grip with a cylindrical head and nut 16 mm across and 8 mm thick. All
steel, E = 207 000 MPa, nu = 0.29. Only a quarter is modeled (the planes x = 0
and y = 0 are planes of symmetry), so every force the solver reports is
multiplied by 4.

- Plate to plate: frictional contact, mu = 0.2, surface to surface, defined
  out to 30 mm from the bolt's axis; the pressure ends well inside that at
  every step (the script prints where).
- Head and nut to the plates: tied (bonded) on the 11 to 16 mm annulus.
- The preload: the shank is cut at z = 0, each node on the cut is doubled,
  and *EQUATION joins the two sides: the same x and y motion, and an overlap
  in z equal to the first degree of freedom of a reference node. Step 1 puts
  F_i / 4 on that node (the Bolt Pretension "Load"); the later steps hold it
  where step 1 left it (*BOUNDARY, FIXED, the "Lock"). CalculiX's own
  *PRE-TENSION SECTION, tried first on this tetrahedral mesh, put under a
  tenth of the preload into the shank, so the cut is made here instead.
- The external load P pulls the plates apart in steps 2 to 7 (P = 2 to 12 kN),
  as a negative pressure on the outer face of each plate: on the 11 to 16 mm
  bearing annulus under the head and nut, or on the 16 to 30 mm ring, or on the
  whole outer face, one run each (--case annulus, ring, face; default all).
- No support but symmetry and one node held in z: the preload and the two
  external loads are equal and opposite, so nothing outside the joint carries
  load (the Weak Springs setting does the same job in Ansys Workbench).

Mesh: gmsh (pip install gmsh) builds the quarter geometry from the dimensions
and meshes it with quadratic tetrahedra (C3D10): 2 mm out to 18 mm from the
bolt's axis, growing to 6 mm from 38 mm out (--h-fine, --h-coarse), 7668
elements. The key's mesh check is --case annulus --h-fine 1.5 --h-coarse 5
(15 404 elements, about 22 minutes): C = 0.1938 against 0.1942.

Results printed against the hand values, for each load case: the bolt force
at each step (4 times the axial force across the cut, from *SECTION PRINT;
CalculiX does not report a reaction at a node that only *EQUATION holds), the
contact force between the plates (the same, on the upper plate's interface
face), C_FEA = slope of bolt force against P over steps 2 to 7, the axial
stress in the shank at preload, the model's own bolt and member stiffnesses
from the step 1 displacements, and the outer diameter of the clamped zone at
step 1 and step 7. --post-only reads a finished run again without solving.

Running it writes the input decks to a temporary folder and runs CalculiX if
it is found (environment variable CCX, else `ccx` on the PATH; on Ubuntu,
`sudo apt-get install -y calculix-ccx`), on one thread (OMP_NUM_THREADS=1).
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

# ---------------------------------------------------------------- model data
E, NU, MU = 207000.0, 0.29, 0.2
T_PLATE, W_HALF, H_HALF = 12.0, 50.0, 30.0       # plate thickness; half of 100 and 60
R_HOLE, R_SHANK, R_HEAD = 5.5, 5.0, 8.0
H_HEAD = 8.0
R_RING = 15.0                                    # 16 to 30 mm ring, outer radius
R_CONTACT = 30.0                                 # contact surfaces cover r <= 30 mm
A_T, S_P = 58.0, 600.0                           # tensile-stress area, proof strength
F_P = A_T * S_P
F_I = 0.75 * F_P                                 # preload, 26 100 N
P_STEPS = [2000.0, 4000.0, 6000.0, 8000.0, 10000.0, 12000.0]

JOB = "lab12"
CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_DIR = Path(tempfile.gettempdir()) / "ccx-lab12-bolted-joint"

# gmsh orders the edge nodes of a 10-node tetrahedron 01 12 20 30 32 31;
# CalculiX (Abaqus) orders them 01 12 20 03 13 23.
TET10_PERM = [0, 1, 2, 3, 4, 5, 6, 7, 9, 8]
# Faces of a C3D10 by corner nodes (0-based), CalculiX face labels S1 to S4.
TET_FACES = [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)]


def hand_values():
    l = 2 * T_PLATE
    a_d = math.pi * (2 * R_SHANK) ** 2 / 4
    kb_rod = a_d * E / l
    l_d, l_t = 9.0, 15.0
    kb_thr = a_d * A_T * E / (a_d * l_t + A_T * l_d)
    d = 2 * R_SHANK
    km = E * d * 0.78715 * math.exp(0.62873 * d / l)
    return dict(a_d=a_d, kb_rod=kb_rod, kb_thr=kb_thr, km=km,
                c_rod=kb_rod / (kb_rod + km), c_thr=kb_thr / (kb_thr + km),
                sigma_shank=F_I / a_d)


# ---------------------------------------------------------------- geometry and mesh
def build_mesh(h_fine, h_coarse):
    import gmsh
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    occ = gmsh.model.occ
    box = lambda z0, dz: occ.addBox(0, 0, z0, W_HALF, H_HALF, dz)
    cyl = lambda z0, dz, r: occ.addCylinder(0, 0, z0, 0, 0, dz, r)

    def plate(z0):
        # a quarter plate in three rings, so its outer face and the interface
        # are split at 16 and 30 mm, as in the start file
        def quarter(vol):
            out, _ = occ.intersect(vol, [(3, box(z0, T_PLATE))])
            return out
        inner = quarter(occ.cut([(3, cyl(z0, T_PLATE, R_HEAD))], [(3, cyl(z0, T_PLATE, R_HOLE))])[0])
        mid = quarter(occ.cut([(3, cyl(z0, T_PLATE, R_RING))], [(3, cyl(z0, T_PLATE, R_HEAD))])[0])
        rest = occ.cut([(3, box(z0, T_PLATE))], [(3, cyl(z0, T_PLATE, R_RING))])[0]
        frag, _ = occ.fragment(inner, mid + rest)
        return [t for d_, t in frag if d_ == 3]

    def bolt():
        shank = cyl(-T_PLATE, 2 * T_PLATE, R_SHANK)
        head = cyl(T_PLATE, H_HEAD, R_HEAD)
        nut = cyl(-T_PLATE - H_HEAD, H_HEAD, R_HEAD)
        body, _ = occ.fuse([(3, shank)], [(3, head), (3, nut)])
        q = occ.addBox(0, 0, -T_PLATE - H_HEAD, R_HEAD, R_HEAD, 2 * (T_PLATE + H_HEAD))
        body, _ = occ.intersect(body, [(3, q)])
        # cut the shank at z = 0: the pretension section
        rect = occ.addRectangle(0, 0, 0, R_HEAD, R_HEAD)
        frag, _ = occ.fragment(body, [(2, rect)])
        for d_, t in frag:
            if d_ == 2 and occ.getBoundingBox(2, t)[3] > R_SHANK + 1e-3:
                occ.remove([(2, t)])            # the part of the plane outside the shank
        return [t for d_, t in frag if d_ == 3]

    lower = plate(-T_PLATE)
    upper = plate(0.0)
    bvols = bolt()
    occ.synchronize()

    # mesh size: fine near the axis, coarse far away
    f = gmsh.model.mesh.field
    dist = f.add("MathEval")
    f.setString(dist, "F", f"{h_fine} + ({h_coarse} - {h_fine}) * "
                           f"Min(1, Max(0, (Sqrt(x*x + y*y) - {R_RING + 3}) / 20))")
    f.setAsBackgroundMesh(dist)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromPoints", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 0)
    gmsh.option.setNumber("Mesh.ElementOrder", 2)
    gmsh.option.setNumber("Mesh.HighOrderOptimize", 0)
    gmsh.model.mesh.generate(3)

    tags, coords, _ = gmsh.model.mesh.getNodes()
    nodes = {int(t): coords[3 * i:3 * i + 3] for i, t in enumerate(tags)}
    bodies = {}
    for name, vols in (("PLATE_LOW", lower), ("PLATE_UP", upper), ("BOLT", bvols)):
        conn = []
        for v in vols:
            types, etags, enodes = gmsh.model.mesh.getElements(3, v)
            for ty, et, en in zip(types, etags, enodes):
                assert ty == 11, "expected 10-node tetrahedra"
                en = np.array(en, dtype=int).reshape(-1, 10)
                conn += [list(row[TET10_PERM]) for row in en]
        bodies[name] = conn
    gmsh.finalize()
    return nodes, bodies


def cut_shank(nodes, bodies):
    """Double every bolt node on the plane z = 0 and give the copies to the
    bolt elements above it, so the shank is cut right through. Returns the
    pairs (node below, node above)."""
    sec = sorted({n for el in bodies["BOLT"] for n in el if abs(nodes[n][2]) < 1e-6})
    top = max(nodes) + 1
    dup = {n: top + k for k, n in enumerate(sec)}
    for n in sec:
        nodes[dup[n]] = np.array(nodes[n])
    for k, el in enumerate(bodies["BOLT"]):
        if np.mean([nodes[n][2] for n in el]) > 0:
            bodies["BOLT"][k] = [dup.get(n, n) for n in el]
    return [(n, dup[n]) for n in sec]


# ---------------------------------------------------------------- input deck
def faces_where(conn, eid0, nodes, test):
    """Element faces (element id, label) whose three corners all pass test(x, y, z)."""
    out = []
    for k, el in enumerate(conn):
        for j, (a, b, c) in enumerate(TET_FACES):
            pts = [nodes[el[a]], nodes[el[b]], nodes[el[c]]]
            if all(test(*p) for p in pts):
                out.append((eid0 + k, j + 1))
    return out


def write_inp(path, nodes, bodies, pairs, case):
    tol = 1e-6
    r = lambda x, y: math.hypot(x, y)
    # renumber nodes 1..n
    ids = sorted(nodes)
    new = {t: i + 1 for i, t in enumerate(ids)}
    xyz = np.array([nodes[t] for t in ids])
    ref = len(ids) + 1
    eid, ranges = 1, {}
    for name in ("PLATE_LOW", "PLATE_UP", "BOLT"):
        ranges[name] = (eid, eid + len(bodies[name]) - 1)
        eid += len(bodies[name])

    P = {t: nodes[t] for t in ids}
    plate_nodes = {new[n] for nm in ("PLATE_LOW", "PLATE_UP") for el in bodies[nm] for n in el}
    def surf(name, test):
        e0 = ranges[name][0]
        return faces_where(bodies[name], e0, P, test)

    on = lambda zz: (lambda x, y, z: abs(z - zz) < tol)
    # contact only where the plates can touch: the interface out to R_CONTACT (the
    # plates open well inside it; the script checks that the gap is open at its edge)
    near0 = lambda x, y, z: abs(z) < tol and r(x, y) <= R_CONTACT + tol
    s_low_top = surf("PLATE_LOW", near0)
    s_up_bot = surf("PLATE_UP", near0)
    ann = lambda zz: (lambda x, y, z: abs(z - zz) < tol and r(x, y) <= R_HEAD + tol)
    ring = lambda zz: (lambda x, y, z: abs(z - zz) < tol and R_HEAD - tol <= r(x, y) <= R_RING + tol)
    s_up_ann = surf("PLATE_UP", ann(T_PLATE))
    s_low_ann = surf("PLATE_LOW", ann(-T_PLATE))
    s_head = surf("BOLT", on(T_PLATE))
    s_nut = surf("BOLT", on(-T_PLATE))
    # the cut's faces on the elements below it, for the bolt force
    s_sec = [(e, j) for e, j in surf("BOLT", on(0.0))
             if np.mean([P[n][2] for n in bodies["BOLT"][e - ranges["BOLT"][0]]]) < 0]
    if case == "annulus":
        load_up, load_low = s_up_ann, s_low_ann
        area = math.pi * (R_HEAD ** 2 - R_HOLE ** 2)
    elif case == "ring":
        load_up, load_low = surf("PLATE_UP", ring(T_PLATE)), surf("PLATE_LOW", ring(-T_PLATE))
        area = math.pi * (R_RING ** 2 - R_HEAD ** 2)
    else:
        load_up, load_low = surf("PLATE_UP", on(T_PLATE)), surf("PLATE_LOW", on(-T_PLATE))
        area = 4 * W_HALF * H_HALF - math.pi * R_HOLE ** 2

    with open(path, "w") as f:
        f.write("*HEADING\nLab 12 bolted joint, quarter model\n*NODE, NSET=NALL\n")
        for i, (x, y, z) in enumerate(xyz, 1):
            f.write(f"{i}, {x:.6f}, {y:.6f}, {z:.6f}\n")
        f.write(f"*NODE, NSET=NREF\n{ref}, 0., 0., 0.\n")
        for name in ("PLATE_LOW", "PLATE_UP", "BOLT"):
            f.write(f"*ELEMENT, TYPE=C3D10, ELSET={name}\n")
            for k, el in enumerate(bodies[name]):
                f.write(f"{ranges[name][0] + k}, " + ", ".join(str(new[n]) for n in el) + "\n")
        f.write("*ELSET, ELSET=EALL\nPLATE_LOW, PLATE_UP, BOLT\n")

        def wsurf(nm, faces):
            f.write(f"*SURFACE, NAME={nm}, TYPE=ELEMENT\n")
            for e, j in faces:
                f.write(f"{e}, S{j}\n")
        wsurf("S_LOWTOP", s_low_top)
        wsurf("S_UPBOT", s_up_bot)
        wsurf("S_UPANN", s_up_ann)
        wsurf("S_LOWANN", s_low_ann)
        wsurf("S_HEAD", s_head)
        wsurf("S_NUT", s_nut)
        wsurf("S_SEC", s_sec)

        symx = [i for i, p in enumerate(xyz, 1) if abs(p[0]) < tol]
        symy = [i for i, p in enumerate(xyz, 1) if abs(p[1]) < tol]
        far = max(range(len(xyz)), key=lambda i: (xyz[i][0] + xyz[i][1] - abs(xyz[i][2] + T_PLATE)))
        f.write("*NSET, NSET=NSYMX\n" + "".join(f"{i},\n" for i in symx))
        f.write("*NSET, NSET=NSYMY\n" + "".join(f"{i},\n" for i in symy))
        f.write(f"*NSET, NSET=NHOLD\n{far + 1},\n")
        # bearing-plane nodes for the stiffness measurement
        for nm, zz in (("NUPANN", T_PLATE), ("NLOWANN", -T_PLATE)):
            ids_ = [i for i, (x, y, z) in enumerate(xyz, 1) if abs(z - zz) < tol and r(x, y) <= R_HEAD + tol
                    and i in plate_nodes]
            f.write(f"*NSET, NSET={nm}\n" + "".join(f"{i},\n" for i in ids_))

        f.write(f"*MATERIAL, NAME=STEEL\n*ELASTIC\n{E}, {NU}\n")
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n")
        # the cut: overlap in z = first degree of freedom of the reference node
        f.write("*EQUATION\n")
        for lo, up in pairs:
            a, b = new[lo], new[up]
            f.write(f"3\n{a}, 3, 1., {b}, 3, -1., {ref}, 1, -1.\n")
            if abs(P[lo][0]) > tol:
                f.write(f"2\n{b}, 1, 1., {a}, 1, -1.\n")
            if abs(P[lo][1]) > tol:
                f.write(f"2\n{b}, 2, 1., {a}, 2, -1.\n")
        f.write("*TIE, NAME=THEAD, POSITION TOLERANCE=0.01, ADJUST=NO\nS_UPANN, S_HEAD\n")
        f.write("*TIE, NAME=TNUT, POSITION TOLERANCE=0.01, ADJUST=NO\nS_LOWANN, S_NUT\n")
        f.write("*SURFACE INTERACTION, NAME=SI\n*SURFACE BEHAVIOR, PRESSURE-OVERCLOSURE=LINEAR\n"
                "2.E6, 1.E-3\n*FRICTION\n%g, 2.E5\n" % MU)
        f.write("*CONTACT PAIR, INTERACTION=SI, TYPE=SURFACE TO SURFACE\nS_UPBOT, S_LOWTOP\n")
        f.write("*BOUNDARY\nNSYMX, 1, 1\nNSYMY, 2, 2\nNHOLD, 3, 3\n")

        def outputs():
            f.write("*NODE PRINT, NSET=NREF\nU\n*NODE PRINT, NSET=NUPANN\nU\n*NODE PRINT, NSET=NLOWANN\nU\n")
            f.write("*SECTION PRINT, SURFACE=S_SEC, NAME=SBOLT\nSOF\n"
                    "*SECTION PRINT, SURFACE=S_UPBOT, NAME=SCONT\nSOF\n")
            f.write("*NODE FILE\nU\n*EL FILE\nS\n*CONTACT FILE\nCSTR\n")

        f.write("*STEP, NLGEOM=NO, INC=200\n*STATIC\n0.25, 1., 1.e-5, 0.5\n")
        f.write(f"*CLOAD\n{ref}, 1, {F_I / 4:.3f}\n")
        outputs()
        f.write("*END STEP\n")
        for k, p_ext in enumerate(P_STEPS):
            f.write("*STEP, NLGEOM=NO, INC=200\n*STATIC\n1., 1., 1.e-5, 1.\n")
            if k == 0:
                f.write("*CLOAD, OP=NEW\n*BOUNDARY, FIXED\n%d, 1, 1\n" % ref)
            pr = -p_ext / area          # negative pressure pulls the face outward
            f.write("*DLOAD, OP=NEW\n")
            for e, j in load_up + load_low:
                f.write(f"{e}, P{j}, {pr:.6f}\n")
            outputs()
            f.write("*END STEP\n")
    return ref, xyz


# ---------------------------------------------------------------- results
def ccx_env():
    env = dict(os.environ)
    env["OMP_NUM_THREADS"] = "1"   # threaded runs were not repeatable (PATTERN.md)
    return env


def read_dat(path):
    """Node prints and section prints of a CalculiX .dat file, in order.
    Node prints: (quantity, set, time, rows). Section prints: ("section", set,
    time, [area, normal force (+ = tension), shear, torque, bending])."""
    blocks, cur, want_section = [], None, None
    with open(path) as f:
        for line in f:
            w = line.split()
            if "statistics for surface set" in line:
                want_section = (w[w.index("set") + 1], float(w[-1]))
                cur = None
                continue
            if want_section and "area, normal force" in line:
                cur = ("section", want_section[0], want_section[1], [])
                blocks.append(cur)
                want_section = None
                continue
            if " for set " in line and "time" in line:
                cur = (w[0], w[w.index("set") + 1], float(w[-1]), [])
                blocks.append(cur)
                continue
            if cur is not None and w:
                try:
                    cur[3].append([float(v) for v in w])
                except ValueError:
                    cur = None
                if cur is not None and cur[0] == "section":
                    cur = None
    return blocks


def read_frd(path, name):
    """Every block of one nodal result in a .frd file: list of (time, {node: values})."""
    out, cur, t = [], None, None
    with open(path) as f:
        for line in f:
            if line.startswith("  100CL"):
                t = float(line[12:24])
                continue
            tag = line[:3]
            if tag == " -4":
                cur = {} if line.split()[1] == name else None
                if cur is not None:
                    out.append((t, cur))
            elif tag == " -3":
                cur = None
            elif tag == " -1" and cur is not None:
                line = line.rstrip("\n")
                ncomp = (len(line) - 13) // 12
                cur[int(line[3:13])] = [float(line[13 + 12 * i:25 + 12 * i]) for i in range(ncomp)]
    return out


def read_inp_nodes(path):
    """Node coordinates and the bolt's nodes, from the deck this script wrote."""
    xyz, bolt, mode = {}, set(), None
    with open(path) as f:
        for line in f:
            s = line.strip()
            if s.startswith("*"):
                mode = s.upper().replace(" ", "")
                continue
            w = [v for v in s.split(",") if v.strip()]
            if mode.startswith("*NODE,NSET=NALL"):
                xyz[int(w[0])] = np.array([float(v) for v in w[1:4]])
            elif mode.startswith("*ELEMENT") and "ELSET=BOLT" in mode:
                bolt.update(int(v) for v in w[1:])
    return xyz, bolt


def post(case):
    """Read a finished run: bolt force and contact force at the end of every
    step, the model's stiffnesses at preload, the shank stress and the
    clamped zone."""
    d = RUN_DIR / case
    blocks = read_dat(d / f"{JOB}.dat")
    n_steps = 1 + len(P_STEPS)
    at_end = lambda t: abs(t - round(t)) < 1e-9 and 0.5 < t < n_steps + 0.5
    fb = {round(t): 4 * rows[0][1] for q, s, t, rows in blocks if q == "section" and s == "S_SEC" and at_end(t)}
    fc = {round(t): -4 * rows[0][1] for q, s, t, rows in blocks if q == "section" and s == "S_UPBOT" and at_end(t)}
    if len(fb) < n_steps:
        return None
    u = lambda st: {round(t): rows for q, s, t, rows in blocks if q == "displacements" and s == st and at_end(t)}
    adj = u("NREF")[1][0][1]
    delta_m = np.mean([r[3] for r in u("NLOWANN")[1]]) - np.mean([r[3] for r in u("NUPANN")[1]])
    res = dict(fb=[fb[k] for k in range(1, n_steps + 1)], fc=[fc[k] for k in range(1, n_steps + 1)],
               kb=F_I / (adj - delta_m), km=F_I / delta_m, adj=adj)
    xyz, bolt = read_inp_nodes(d / f"{JOB}.inp")
    stress = {round(t): v for t, v in read_frd(d / f"{JOB}.frd", "STRESS") if at_end(t)}
    shank = [stress[1][n][2] for n in bolt if n in stress[1] and math.hypot(*xyz[n][:2]) <= R_SHANK + 1e-6
             and 2.0 <= abs(xyz[n][2]) <= 10.0]
    res["shank"] = (np.mean(shank), min(shank), max(shank))
    res["diam"] = {}
    for t, cst in read_frd(d / f"{JOB}.frd", "CONTACT"):
        if at_end(t) and round(t) in (1, n_steps):
            pts = [(math.hypot(*xyz[n][:2]), v[3]) for n, v in cst.items() if n in xyz]
            pmax = max(p for _, p in pts)
            res["diam"][round(t)] = dict(pmax=pmax, **{
                f"{int(frac * 100)} %": 2 * max(rr for rr, p in pts if p >= frac * pmax) for frac in (0.01, 0.05)},
                closed=2 * max(rr for rr, p in pts if p > 0))
    return res


def run_case(case, nodes, bodies, pairs):
    d = RUN_DIR / case
    d.mkdir(parents=True, exist_ok=True)
    write_inp(d / f"{JOB}.inp", nodes, bodies, pairs, case)
    t0 = time.time()
    with open(d / "ccx.log", "w") as log:
        proc = subprocess.run([CCX, "-i", JOB], cwd=d, env=ccx_env(), stdout=log, stderr=subprocess.STDOUT)
    if proc.returncode != 0 or not (d / f"{JOB}.dat").is_file():
        print(f"  ccx failed for case {case} (exit {proc.returncode}); see {d / 'ccx.log'}")
        return None
    return time.time() - t0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--case", choices=["annulus", "ring", "face", "all"], default="all")
    ap.add_argument("--h-fine", type=float, default=2.0)
    ap.add_argument("--h-coarse", type=float, default=6.0)
    ap.add_argument("--post-only", action="store_true", help="read finished runs in " + str(RUN_DIR))
    args = ap.parse_args()
    h = hand_values()
    print("Hand values (mm, N, MPa):")
    print(f"  F_i = 0.75 A_t S_p = {F_I:.0f} N; shank stress F_i/A_d = {h['sigma_shank']:.1f} MPa")
    print(f"  k_b plain rod = {h['kb_rod']:.0f} N/mm; k_b threaded M10 = {h['kb_thr']:.0f} N/mm; k_m = {h['km']:.0f} N/mm")
    print(f"  C plain rod = {h['c_rod']:.4f}; C threaded = {h['c_thr']:.4f}")
    cases = ["annulus", "ring", "face"] if args.case == "all" else [args.case]
    if not args.post_only:
        nodes, bodies = build_mesh(args.h_fine, args.h_coarse)
        pairs = cut_shank(nodes, bodies)
        print(f"Mesh: {sum(len(v) for v in bodies.values())} C3D10 elements, {len(nodes)} nodes "
              f"(quarter model), {len(pairs)} node pairs on the cut")
        if not shutil.which(CCX) and not os.path.isfile(CCX):
            print("CalculiX not found; nothing run")
            return 0
    ok = True
    for case in cases:
        if not args.post_only:
            wall = run_case(case, nodes, bodies, pairs)
            if wall is None:
                ok = False
                continue
            print(f"Case {case}: solved in {wall:.0f} s")
        res = post(case)
        if res is None:
            print(f"Case {case}: no complete result in {RUN_DIR / case}")
            ok = False
            continue
        fb, fc = res["fb"], res["fc"]
        slope = np.polyfit(P_STEPS, fb[1:], 1)[0]
        print(f"Case {case}:")
        print("  P (kN):                " + "  ".join(f"{p / 1000:6.0f}" for p in [0.0] + P_STEPS))
        print("  bolt force (kN):       " + "  ".join(f"{v / 1000:6.2f}" for v in fb))
        print("  contact force (kN):    " + "  ".join(f"{v / 1000:6.2f}" for v in fc))
        print("  bolt - P - contact (N): " + "  ".join(f"{b - p - c:6.0f}" for b, p, c in zip(fb, [0.0] + P_STEPS, fc)))
        print(f"  C_FEA (slope, steps 2 to 7) = {slope:.5f}")
        print(f"  shank axial stress at preload, 2 to 10 mm from mid-grip: mean {res['shank'][0]:.1f} MPa "
              f"(nodes {res['shank'][1]:.0f} to {res['shank'][2]:.0f})")
        print(f"  model k_b = {res['kb']:.0f} N/mm, k_m = {res['km']:.0f} N/mm, "
              f"C from them = {res['kb'] / (res['kb'] + res['km']):.4f} (step 1 displacements)")
        for st, dd in sorted(res["diam"].items()):
            print(f"  step {st}: peak contact pressure {dd['pmax']:.0f} MPa; clamped-zone outer diameter "
                  f"{dd['1 %']:.1f} mm at 1 % of peak, {dd['5 %']:.1f} mm at 5 %, {dd['closed']:.1f} mm where any pressure")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
