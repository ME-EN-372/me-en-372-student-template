"""Independent CalculiX run behind the example checkpoint in the Lab 10 key.

The part is the steel crank arm of a hand-crank pencil sharpener (the arm the
partner team asks about in the Lab 9 key), idealized as a cantilever.

Model (units mm, N, MPa): a rectangular bar, x along its length from the root
(x = 0) to the knob's force line (x = 40), width 8 mm in y (the plane of
rotation), thickness 3 mm in z. E = 200 000 MPa and nu = 0.3, the values of
Ansys's default structural steel. Every node on the root face x = 0 is fixed
in all three translations (the arm pressed onto the shaft, taken as rigid).
The knob's 60 N acts in +y as a uniform shear traction on the end face x = 40,
applied as consistent nodal forces (corner nodes -1/12 and mid-side nodes 1/3
of each element face's share).

Meshes: three structured meshes of quadratic hexahedra (C3D20R), each halving
the element size of the one before in every direction.

Read from each mesh:
- the quantity of interest: the bending stress sigma_xx on the tension face
  (y = -4 mm) at x = 8 mm, one section depth from the fixed face, mid-thickness;
- the von Mises stress at the root's tension corner (x = 0, y = -4, z = -1.5),
  on the edge of the fixed face, and the largest von Mises stress anywhere
  with its location;
- the reactions at the root, and the displacement at the centre of the end face.

Hand values: sigma = M c / I with M = F (40 - x), c = 4 mm and I = t w^3 / 12;
tip deflection F L^3 / (3 E I) plus the shear term F L / (k G A), k = 5/6.

Writes ccx_lab10_crank_arm.json beside this file; check_project.py compares
the numbers in the Lab 10 key against it. CalculiX runs on one thread
(OMP_NUM_THREADS=1), as PATTERN.md asks. On Ubuntu:
sudo apt-get install -y calculix-ccx.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LB, W, TH = 40.0, 8.0, 3.0          # mm: length to the force line, width, thickness
F = 60.0                             # N
E, NU = 200_000.0, 0.3               # MPa
X_READ = 8.0                         # mm from the root
MESHES = [(20, 4, 2), (40, 8, 4), (80, 16, 8)]   # elements in x, y, z
CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_DIR = Path(tempfile.gettempdir()) / "ccx-lab10-crank-arm"

# Lattice offsets of the 20 nodes of a C3D20R element, in CalculiX order.
OFF = np.array([
    (0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0),
    (0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2),
    (1, 0, 0), (2, 1, 0), (1, 2, 0), (0, 1, 0),
    (1, 0, 2), (2, 1, 2), (1, 2, 2), (0, 1, 2),
    (0, 0, 1), (2, 0, 1), (2, 2, 1), (0, 2, 1),
])


def build(nx, ny, nz):
    """Nodes (lattice points used by C3D20 elements) and connectivity."""
    gx, gy, gz = 2 * nx + 1, 2 * ny + 1, 2 * nz + 1
    i, j, k = np.meshgrid(np.arange(gx), np.arange(gy), np.arange(gz), indexing="ij")
    odd = (i % 2) + (j % 2) + (k % 2)
    used = odd <= 1                      # corners and mid-edges, no face or body centres
    num = -np.ones((gx, gy, gz), dtype=np.int64)
    num[used] = np.arange(1, used.sum() + 1)
    xyz = np.stack([i[used] * LB / (2 * nx), j[used] * W / (2 * ny) - W / 2,
                    k[used] * TH / (2 * nz) - TH / 2], axis=1)
    conn = []
    for a in range(nx):
        for b in range(ny):
            for c in range(nz):
                conn.append([num[2 * a + di, 2 * b + dj, 2 * c + dk] for di, dj, dk in OFF])
    conn = np.array(conn)
    assert (conn > 0).all()
    return xyz, conn, num


def end_face_loads(nx, ny, nz, num):
    """Consistent nodal forces for a uniform traction on the face x = LB."""
    loads = {}
    i = 2 * nx
    for b in range(ny):
        for c in range(nz):
            share = F / (ny * nz)
            for dj in (0, 1, 2):
                for dk in (0, 1, 2):
                    if dj == 1 and dk == 1:
                        continue
                    corner = dj != 1 and dk != 1
                    n = int(num[i, 2 * b + dj, 2 * c + dk])
                    loads[n] = loads.get(n, 0.0) + share * (-1 / 12 if corner else 1 / 3)
    return loads


def write_inp(path, xyz, conn, loads):
    fixed = np.nonzero(np.abs(xyz[:, 0]) < 1e-9)[0] + 1
    with open(path, "w") as f:
        f.write("*HEADING\nLab 10 key: crank arm cantilever, C3D20R\n*NODE, NSET=NALL\n")
        for n, (x, y, z) in enumerate(xyz, start=1):
            f.write(f"{n}, {x:.12g}, {y:.12g}, {z:.12g}\n")
        f.write("*ELEMENT, TYPE=C3D20R, ELSET=EALL\n")
        for e, c in enumerate(conn, start=1):
            f.write(f"{e}, " + ", ".join(map(str, c[:15])) + ",\n" + ", ".join(map(str, c[15:])) + "\n")
        f.write("*NSET, NSET=FIXED\n")
        for k in range(0, len(fixed), 10):
            f.write(", ".join(map(str, fixed[k:k + 10])) + "\n")
        f.write(f"*MATERIAL, NAME=STEEL\n*ELASTIC\n{E:g}, {NU:g}\n")
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL\n*STEP\n*STATIC\n")
        f.write("*BOUNDARY\nFIXED, 1, 3\n*CLOAD\n")
        for n, v in sorted(loads.items()):
            f.write(f"{n}, 2, {v:.15g}\n")
        f.write("*NODE PRINT, NSET=FIXED, TOTALS=ONLY\nRF\n")
        f.write("*NODE FILE\nU, RF\n*EL FILE\nS\n*END STEP\n")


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
                out[name][int(line[3:13])] = [float(line[13 + 12 * q:25 + 12 * q]) for q in range(ncomp)]
    return out


def read_totals(path):
    """The total reaction force (fx, fy, fz) on the fixed set, from the .dat file."""
    lines = Path(path).read_text().split("total force")[-1].splitlines()[1:]
    return [float(v) for v in next(ln for ln in lines if ln.strip()).split()]


def von_mises(s):
    xx, yy, zz, xy, yz, zx = s
    return np.sqrt(0.5 * ((xx - yy) ** 2 + (yy - zz) ** 2 + (zz - xx) ** 2) + 3 * (xy ** 2 + yz ** 2 + zx ** 2))


def run(nx, ny, nz):
    xyz, conn, num = build(nx, ny, nz)
    loads = end_face_loads(nx, ny, nz, num)
    job = f"arm_{nx}x{ny}x{nz}"
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    write_inp(RUN_DIR / f"{job}.inp", xyz, conn, loads)
    env = dict(os.environ, OMP_NUM_THREADS="1")
    t0 = time.time()
    proc = subprocess.run([CCX, job], cwd=RUN_DIR, env=env, capture_output=True, text=True)
    if proc.returncode != 0 or not (RUN_DIR / f"{job}.frd").is_file():
        sys.exit(f"ccx failed for {job}:\n{proc.stdout[-2000:]}\n{proc.stderr[-2000:]}")
    res = read_frd(RUN_DIR / f"{job}.frd")
    stress, disp = res["STRESS"], res["DISP"]
    n_read = int(num[round(X_READ / LB * 2 * nx), 0, nz])          # x = 8, y = -4, z = 0
    n_tip = int(num[2 * nx, ny, nz])                                 # centre of the end face
    vm = {n: von_mises(s[:6]) for n, s in stress.items()}
    n_peak = max(vm, key=vm.get)
    n_corner = int(num[0, 0, 0])                                     # root edge: x = 0, y = -4, z = -1.5
    rf = read_totals(RUN_DIR / f"{job}.dat")
    fixed = np.nonzero(np.abs(xyz[:, 0]) < 1e-9)[0] + 1
    rfn = res["FORC"]
    mz = sum(xyz[n - 1][0] * rfn[n][1] - xyz[n - 1][1] * rfn[n][0] for n in fixed)
    return {
        "elements_xyz": [nx, ny, nz],
        "elements": int(len(conn)),
        "nodes": int(len(xyz)),
        "size_mm": LB / nx,
        "sigma_xx_read_MPa": stress[n_read][0],
        "read_at_mm": [float(v) for v in xyz[n_read - 1]],
        "vm_peak_MPa": float(vm[n_peak]),
        "vm_peak_at_mm": [float(v) for v in xyz[n_peak - 1]],
        "peak_on_root_face": bool(abs(xyz[n_peak - 1][0]) < 1e-9),
        "vm_root_corner_MPa": float(vm[n_corner]),
        "root_corner_at_mm": [float(v) for v in xyz[n_corner - 1]],
        "reaction_N": rf,
        "reaction_moment_z_Nmm": float(mz),
        "tip_uy_mm": disp[n_tip][1],
        "seconds": round(time.time() - t0, 1),
        "fixed_nodes": int(len(fixed)),
    }


def hand():
    I = TH * W ** 3 / 12
    G = E / (2 * (1 + NU))
    return {
        "I_mm4": I,
        "sigma_read_MPa": F * (LB - X_READ) * (W / 2) / I,
        "sigma_root_MPa": F * LB * (W / 2) / I,
        "tip_bending_mm": F * LB ** 3 / (3 * E * I),
        "tip_shear_mm": F * LB / (5 / 6 * G * W * TH),
    }


def main():
    h = hand()
    rows = []
    for m in MESHES:
        r = run(*m)
        rows.append(r)
        print(f"{r['elements']:>7} elements, size {r['size_mm']:.3g} mm: sigma_xx at x = 8 mm "
              f"{r['sigma_xx_read_MPa']:.3f} MPa, root corner {r['vm_root_corner_MPa']:.1f} MPa, peak von Mises {r['vm_peak_MPa']:.1f} MPa at "
              f"{r['vm_peak_at_mm']}, reaction {r['reaction_N']}, tip {r['tip_uy_mm']:.5f} mm, "
              f"{r['seconds']} s", flush=True)
    for a, b in zip(rows, rows[1:]):
        b["change_read_pct"] = abs(b["sigma_xx_read_MPa"] - a["sigma_xx_read_MPa"]) / abs(b["sigma_xx_read_MPa"]) * 100
        b["change_peak_pct"] = abs(b["vm_peak_MPa"] - a["vm_peak_MPa"]) / abs(b["vm_peak_MPa"]) * 100
        b["change_corner_pct"] = abs(b["vm_root_corner_MPa"] - a["vm_root_corner_MPa"]) / abs(b["vm_root_corner_MPa"]) * 100
    out = {"model": {"L_mm": LB, "w_mm": W, "t_mm": TH, "F_N": F, "E_MPa": E, "nu": NU,
                     "x_read_mm": X_READ}, "hand": h, "meshes": rows}
    (HERE / "ccx_lab10_crank_arm.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(h, indent=1))
    for r in rows[1:]:
        print(f"change at x = 8 mm {r['change_read_pct']:.2f} %, change at the root corner "
              f"{r['change_corner_pct']:.2f} %, change of the peak {r['change_peak_pct']:.2f} %")


if __name__ == "__main__":
    main()
