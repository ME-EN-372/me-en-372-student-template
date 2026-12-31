"""CalculiX runs behind every finite element result in Lecture 39.

Two plane-stress models, both meshed here with eight-node quadrilaterals
(CPS8), solved with CalculiX, and read back from the .frd
file (nodal stresses as CalculiX extrapolates and averages them).

1. Wall bracket (mm, N, MPa). An L-shaped steel bracket 20 mm thick: a back
   plate 12 mm wide and 72 mm tall against the wall (x = 0), and an arm 12 mm
   deep along its top, reaching to x = 96 mm. The inside corner at (12, 60)
   is sharp. F = 1000 N acts down, spread evenly over the arm's end face.
   E = 207 GPa, nu = 0.30. Square elements of side h = 4, 2, 1, 0.5, 0.25
   and 0.125 mm. Held two ways:
     "face": every node on the back face fixed;
     "screwed": back-face nodes in the top 12 mm fixed, and back-face nodes in
     the bottom 4 mm held against moving into the wall (x only).
   Reported: the largest nodal von Mises stress (at the corner), the tip
   deflection (mean vertical displacement of the end face), and the bending
   stress at the top fiber 48 mm from the wall.

2. Plate with a central hole in tension (mm, MPa), one quarter by symmetry:
   width w = 40, hole d = 10 (d/w = 0.25), length 120; 100 MPa on the gross
   section at the far end. Each mesh level halves the element size. Reported:
   K_t = sigma_max / sigma_nom on the net section.

CalculiX expands each plane-stress element into a 3D layer as thick as the
section, and a thick layer is not in plane stress where the stress changes
quickly: a 1 mm layer moves K_t about 0.4 percent and the corner peak several
percent. Both models are therefore solved on a layer T = 0.01 mm thick that
carries the matching share of the load, and the reactions are scaled back to
the full part.

Running the script writes the input decks to a temporary folder, runs
CalculiX (environment variable CCX, else `ccx` on the PATH; on Ubuntu,
`sudo apt-get install -y calculix-ccx`), and writes ccx_l39_results.json
beside this script (check_week15.py reads it), and leaves the nodal fields
for the figure script in the temporary folder.
"""

import glob
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN = Path(tempfile.gettempdir()) / "ccx-l39"
OUT = Path(__file__).resolve().with_name("ccx_l39_results.json")
E, NU = 207000.0, 0.30
ETYPE = "CPS8"
T = 0.01  # mm, thickness of the solved layer (see the docstring)
# Lattice offsets of the 8 nodes of a CPS8 element: corners counterclockwise,
# then the mid-side nodes of edges 1-2, 2-3, 3-4 and 4-1.
Q8 = [(0, 0), (2, 0), (2, 2), (0, 2), (1, 0), (2, 1), (1, 2), (0, 1)]


def ccx_env():
    env = dict(os.environ)
    root = Path(CCX).resolve().parents[2]
    libs = []
    for d in sorted(glob.glob(str(root / "usr/lib/*-linux-gnu"))):
        libs += [d] + [p for p in (d + "/blas", d + "/lapack") if os.path.isdir(p)]
    if env.get("LD_LIBRARY_PATH"):
        libs.append(env["LD_LIBRARY_PATH"])
    env["LD_LIBRARY_PATH"] = ":".join(libs)
    env["OMP_NUM_THREADS"] = "1"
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
                out[name][int(line[3:13])] = [float(line[13 + 12 * i:25 + 12 * i]) for i in range(ncomp)]
    return out


def write_set(f, name, ids):
    f.write(f"*NSET, NSET={name}\n")
    ids = list(ids)
    for k in range(0, len(ids), 10):
        f.write(", ".join(str(v) for v in ids[k:k + 10]) + "\n")


def solve(job, nodes, conn, thick, fixed12, fixed1, fixed2, forces):
    """Write, run and read one plane-stress model. Returns U, S and RF per node."""
    RUN.mkdir(parents=True, exist_ok=True)
    with open(RUN / f"{job}.inp", "w") as f:
        f.write(f"*HEADING\n{job}\n*NODE, NSET=NALL\n")
        for i, (x, y) in enumerate(nodes, 1):
            f.write(f"{i}, {x:.12g}, {y:.12g}, 0\n")
        f.write(f"*ELEMENT, TYPE={ETYPE}, ELSET=EALL\n")
        for e, c in enumerate(conn, 1):
            f.write(f"{e}, " + ", ".join(str(v) for v in c) + "\n")
        for name, ids in (("FIX12", fixed12), ("FIX1", fixed1), ("FIX2", fixed2)):
            if len(ids):
                write_set(f, name, ids)
        f.write(f"*MATERIAL, NAME=STEEL\n*ELASTIC\n{E:g}, {NU:g}\n")
        f.write(f"*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n{thick:g}\n")
        f.write("*STEP\n*STATIC\n*BOUNDARY\n")
        if len(fixed12):
            f.write("FIX12, 1, 2\n")
        if len(fixed1):
            f.write("FIX1, 1, 1\n")
        if len(fixed2):
            f.write("FIX2, 2, 2\n")
        f.write("*CLOAD\n")
        for n, dof, val in forces:
            f.write(f"{n}, {dof}, {val:.12g}\n")
        f.write("*NODE FILE\nU, RF\n*EL FILE\nS\n*END STEP\n")
    with open(RUN / f"{job}.log", "w") as log:
        proc = subprocess.run([CCX, "-i", job], cwd=RUN, env=ccx_env(), stdout=log, stderr=subprocess.STDOUT)
    if proc.returncode != 0:
        sys.exit(f"ccx failed on {job}; see {RUN / (job + '.log')}")
    res = read_frd(RUN / f"{job}.frd")
    ids = range(1, len(nodes) + 1)
    U = np.array([res["DISP"][i][:2] for i in ids])
    S = np.array([res["STRESS"][i][:6] for i in ids])  # xx yy zz xy yz zx
    RF = np.array([res["FORC"][i][:2] for i in ids]) if "FORC" in res else None
    return U, S, RF


def von_mises(S):
    sx, sy, sz, txy, tyz, tzx = S.T
    return np.sqrt(0.5 * ((sx - sy) ** 2 + (sy - sz) ** 2 + (sz - sx) ** 2)
                   + 3 * (txy ** 2 + tyz ** 2 + tzx ** 2))


# ------------------------------------------------------------- the bracket
def bracket_mesh(h):
    """Square CPS8 elements of side h on a lattice of spacing h/2."""
    nx, ny = round(96 / h), round(72 / h)
    xs, ys = np.arange(2 * nx + 1) * h / 2, np.arange(2 * ny + 1) * h / 2
    inside = lambda x, y: x <= 12 + 1e-9 or y >= 60 - 1e-9
    cells = [(i, j) for i in range(nx) for j in range(ny) if inside((i + 0.5) * h, (j + 0.5) * h)]
    num, nodes, conn = {}, [], []
    for i, j in cells:
        c = []
        for di, dj in Q8:
            key = (2 * i + di, 2 * j + dj)
            if key not in num:
                num[key] = len(nodes) + 1
                nodes.append((xs[key[0]], ys[key[1]]))
            c.append(num[key])
        conn.append(c)
    return np.array(nodes), np.array(conn)


def edge_weights(coord):
    """Consistent nodal shares of a uniform traction on a quadratic edge, for
    nodes at sorted coordinates (corner, mid, corner, mid, ..., corner)."""
    w = np.zeros(len(coord))
    for k in range(0, len(coord) - 2, 2):
        L = coord[k + 2] - coord[k]
        w[k] += L / 6
        w[k + 1] += 4 * L / 6
        w[k + 2] += L / 6
    return w


def bracket(h, hold):
    nodes, conn = bracket_mesh(h)
    x, y = nodes[:, 0], nodes[:, 1]
    back = np.abs(x) < 1e-9
    if hold == "face":
        fixed12, fixed1 = np.nonzero(back)[0] + 1, []
    else:
        fixed12 = np.nonzero(back & (y >= 60 - 1e-9))[0] + 1
        fixed1 = np.nonzero(back & (y <= 4 + 1e-9))[0] + 1
    tip = np.nonzero(np.abs(x - 96) < 1e-9)[0]
    tip = tip[np.argsort(y[tip])]
    w = edge_weights(y[tip])
    # The layer T thick carries T/20 of the 20 mm bracket's 1000 N, so its
    # stresses and displacements are the bracket's; reactions scale by 20/T.
    forces = [(n + 1, 2, -1000.0 * T / 20 * wi / 12) for n, wi in zip(tip, w)]
    U, S, RF = solve(f"bracket_{hold}_{h:g}".replace(".", "p"), nodes, conn, T, fixed12, fixed1, [], forces)
    RF = RF * 20 / T
    held = np.asarray(list(fixed12) + list(fixed1), dtype=int) - 1  # RF also lists the loads
    vm = von_mises(S)
    k = int(np.argmax(vm))
    sec = np.nonzero(np.abs(x - 48) < 1e-9)[0]
    top = sec[np.argmax(y[sec])]
    out = {
        "h": h, "hold": hold, "elements": len(conn), "nodes": len(nodes),
        "peak_vm": float(vm[k]), "peak_at": [float(x[k]), float(y[k])],
        "tip_uy": float(np.sum(U[tip, 1] * w) / 12.0),
        "top_sxx_48": float(S[top, 0]),
        "section_48": [[float(y[n]), float(S[n, 0])] for n in sec[np.argsort(y[sec])]],
        # equilibrium of the 20 mm bracket: the reactions should be +1000 N up,
        # 0 across, and +96 000 N*mm about the origin against the tip load's moment
        "reaction_x": float(np.sum(RF[held, 0])),
        "reaction_y": float(np.sum(RF[held, 1])),
        "reaction_mz": float(np.sum(x[held] * RF[held, 1] - y[held] * RF[held, 0])),
    }
    if hold == "screwed":
        out["bottom_rx"] = float(np.sum(RF[np.asarray(fixed1) - 1, 0]))
    if hold == "face" and h in (4, 0.25):  # fields for the contour figures
        np.savez(RUN / f"field_bracket_{h:g}.npz", nodes=nodes, conn=conn - 1, vm=vm, u=U)
    return out


# ---------------------------------------------------------- the plate
def plate_mesh(n):
    """Quarter plate, hole radius 5 at the origin, half-width 20, half-length 60.
    n CPS8 elements along each 45-degree arc; n radial elements, graded toward
    the hole; 2n elements along the 40 mm extension."""
    r, a, L = 5.0, 20.0, 60.0
    tc = np.linspace(0, 1, n + 1) ** 1.6  # element corners, finer at the hole
    t = np.empty(2 * n + 1)
    t[0::2], t[1::2] = tc, (tc[:-1] + tc[1:]) / 2
    s = np.linspace(0, 1, 2 * n + 1)
    pts, cells = {}, []

    def node(p):
        key = (round(p[0], 9), round(p[1], 9))
        if key not in pts:
            pts[key] = len(pts) + 1
        return pts[key]

    th = s * math.pi / 4  # block A: arc 0..45 deg to the edge x = a
    A = [[((1 - tj) * r * math.cos(ti) + tj * a, (1 - tj) * r * math.sin(ti) + tj * a * si)
          for tj in t] for ti, si in zip(th, s)]
    th = math.pi / 4 + s * math.pi / 4  # block B: arc 45..90 deg to the edge y = a
    B = [[((1 - tj) * r * math.cos(ti) + tj * a * (1 - si), (1 - tj) * r * math.sin(ti) + tj * a)
          for tj in t] for ti, si in zip(th, s)]
    for G in (A, B):
        for i in range(n):
            for j in range(n):
                cells.append([node(G[2 * i + di][2 * j + dj]) for di, dj in Q8])
    xs = np.linspace(a, L, 4 * n + 1)
    ys = s * a
    for i in range(2 * n):
        for j in range(n):
            cells.append([node((xs[2 * i + di], ys[2 * j + dj])) for di, dj in Q8])
    nodes = np.zeros((len(pts), 2))
    for (px, py), k in pts.items():
        nodes[k - 1] = (px, py)
    conn = np.array(cells)
    p = nodes[conn[:, :4] - 1]
    area = 0.5 * ((p[:, 2, 0] - p[:, 0, 0]) * (p[:, 3, 1] - p[:, 1, 1])
                  - (p[:, 2, 1] - p[:, 0, 1]) * (p[:, 3, 0] - p[:, 1, 0]))
    bad = area <= 0  # flip to counterclockwise: corners 1 4 3 2, mid-sides 8 7 6 5
    conn[bad] = conn[bad][:, [0, 3, 2, 1, 7, 6, 5, 4]]
    return nodes, conn


def plate(n):
    nodes, conn = plate_mesh(n)
    x, y = nodes[:, 0], nodes[:, 1]
    fix1 = np.nonzero(np.abs(x) < 1e-9)[0] + 1
    fix2 = np.nonzero(np.abs(y) < 1e-9)[0] + 1
    end = np.nonzero(np.abs(x - 60) < 1e-9)[0]
    end = end[np.argsort(y[end])]
    w = edge_weights(y[end])
    sigma = 100.0
    forces = [(k + 1, 1, sigma * T * wi) for k, wi in zip(end, w)]
    U, S, RF = solve(f"plate_{n}", nodes, conn, T, [], fix1, fix2, forces)
    RF = RF * 5 / T  # reactions of the full 5 mm strap
    np.savez(RUN / f"field_plate_{n}.npz", nodes=nodes, conn=conn - 1, sxx=S[:, 0])
    top = int(np.nonzero((np.abs(x) < 1e-9) & (np.abs(y - 5) < 1e-9))[0][0])
    s_nom = sigma * 20 / 15
    return {"n": n, "elements": len(conn), "nodes": len(nodes), "smax": float(S[top, 0]),
            "kt": float(S[top, 0] / s_nom),
            # equilibrium of the quarter: -10 kN, half the strap's 20 kN, on x = 0
            "reaction_x": float(np.sum(RF[fix1 - 1, 0])), "reaction_y": float(np.sum(RF[fix2 - 1, 1]))}


def main():
    if not (os.path.isfile(CCX) or shutil.which(CCX)):
        sys.exit("CalculiX (ccx) not found")
    t0 = time.time()
    res = {"bracket": [], "restraint": [], "plate": []}
    for h in (4, 2, 1, 0.5, 0.25, 0.125):
        r = bracket(h, "face")
        res["bracket"].append(r)
        print(f"bracket h={h:<6g} elems={r['elements']:>6} peak vM={r['peak_vm']:8.1f} at {r['peak_at']}"
              f"  tip uy={r['tip_uy']:.4f}  sxx(48, top)={r['top_sxx_48']:.2f}")
    for h in (0.5, 0.25):
        r = bracket(h, "screwed")
        res["restraint"].append(r)
        print(f"screwed h={h:<6g} tip uy={r['tip_uy']:.4f} peak vM={r['peak_vm']:.1f} bottom Rx={r['bottom_rx']:.1f}")
    for n in (2, 4, 8, 16, 32, 64):
        r = plate(n)
        res["plate"].append(r)
        print(f"plate n={n:<3} elems={r['elements']:>5} smax={r['smax']:.2f} Kt={r['kt']:.4f}")
    OUT.write_text(json.dumps(res))
    print(f"wrote {OUT.name}; {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
