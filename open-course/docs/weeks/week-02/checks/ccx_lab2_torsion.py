"""Independent CalculiX check of the Lab 2 torsion bar.

Model (units mm, N, MPa): solid round bar, d = 10 mm, L = 80 mm, axis along z,
E = 10,000 MPa, nu = 0.24. Every node on the face z = 0 is fixed in all three
translations. A torque T = 1000 N mm about z acts on the face z = L through a
rigid body: *RIGID BODY ties that face to a reference node on the axis, and
the moment is a *CLOAD on degree of freedom 3 of the rotational node.

Mesh: structured O-grid cross-section (a square core plus four blocks mapped
out to the circle), extruded along z, quadratic C3D20R hexahedra.

Running the script writes the input deck to a scratch folder under
a temporary folder, runs CalculiX if it is found (environment variable CCX,
else `ccx` on the PATH; on Ubuntu, `sudo apt-get install -y calculix-ccx`), reads the .frd and .dat results and prints hand
values next to the CalculiX values.

Hand values: tau_max = 16 T / (pi d^3) and theta = T L / (G J), with
G = E / (2 (1 + nu)) and J = pi d^4 / 32.
"""

import argparse
import glob
import math
import os
import resource
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

# Model data (mm, N, MPa)
D = 10.0
R = D / 2
L = 80.0
T = 1000.0
E = 10000.0
NU = 0.24
CORE_FRAC = 0.45  # half-width of the square core as a fraction of R

JOB = "lab2_torsion"
CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_DIR = Path(tempfile.gettempdir()) / "ccx-lab2-torsion"

# Lattice offsets (di, dj, dk) of the 20 nodes of a C3D20R element, in
# CalculiX order: corners 1-8, then mid-edge nodes 9-20.
C3D20_OFFSETS = np.array([
    (0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0),
    (0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2),
    (1, 0, 0), (2, 1, 0), (1, 2, 0), (0, 1, 0),
    (1, 0, 2), (2, 1, 2), (1, 2, 2), (0, 1, 2),
    (0, 0, 1), (2, 0, 1), (2, 2, 1), (0, 2, 1),
])


def block_lattices(n_core, n_rad):
    """2D node lattices (corner and mid-side points) of the five blocks.

    Each lattice has shape (2a + 1, 2b + 1, 2). Index i runs along the first
    in-plane direction and j along the second, ordered so that (i, j, z) is
    right-handed and every element has a positive volume.
    """
    s = CORE_FRAC * R
    u = np.linspace(-s, s, 2 * n_core + 1)
    cx, cy = np.meshgrid(u, u, indexing="ij")  # core: i along +x, j along +y
    lattices = [np.stack([cx, cy], axis=-1)]
    # Outer block on the +x side: i runs outward, j runs counterclockwise.
    rho = np.linspace(0.0, 1.0, 2 * n_rad + 1)[:, None]
    eta = np.linspace(-1.0, 1.0, 2 * n_core + 1)[None, :]
    phi = 0.25 * math.pi * eta
    bx = (1 - rho) * s + rho * R * np.cos(phi)
    by = (1 - rho) * s * eta + rho * R * np.sin(phi)
    for _ in range(4):
        lattices.append(np.stack([bx, by], axis=-1))
        bx, by = -by, bx  # exact quarter turn about z
    return lattices


def build_mesh(n_core, n_rad, n_z):
    """Return node coordinates (nn, 3) and C3D20R connectivity (ne, 20), 1-based."""
    zl = np.linspace(0.0, L, 2 * n_z + 1)
    pts = []
    for lat in block_lattices(n_core, n_rad):
        na, nb = (lat.shape[0] - 1) // 2, (lat.shape[1] - 1) // 2
        ie, je, ke = np.meshgrid(np.arange(na), np.arange(nb), np.arange(n_z), indexing="ij")
        base = 2 * np.stack([ie.ravel(), je.ravel(), ke.ravel()], axis=1)
        idx = base[:, None, :] + C3D20_OFFSETS[None, :, :]
        xy = lat[idx[..., 0], idx[..., 1]]
        z = zl[idx[..., 2]]
        pts.append(np.concatenate([xy, z[..., None]], axis=-1))
    pts = np.concatenate(pts).reshape(-1, 3)
    key = np.round(pts * 1e6).astype(np.int64)  # merge shared block edges
    _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True)
    nodes = pts[first]
    conn = inv.reshape(-1, 20) + 1
    # Orientation check: signed area of corners 1-2-3-4 in the xy plane.
    p = nodes[conn[:, :4] - 1]
    area = 0.5 * ((p[:, 2, 0] - p[:, 0, 0]) * (p[:, 3, 1] - p[:, 1, 1])
                  - (p[:, 2, 1] - p[:, 0, 1]) * (p[:, 3, 0] - p[:, 1, 0]))
    if np.any(area <= 0):
        sys.exit("mesh error: an element has non-positive area")
    return nodes, conn


def write_set(f, kind, name, ids):
    f.write(f"*{kind}, {kind}={name}\n")
    for k in range(0, len(ids), 10):
        f.write(", ".join(str(v) for v in ids[k:k + 10]) + "\n")


def write_inp(path, nodes, conn):
    nn = len(nodes)
    ref, rot = nn + 1, nn + 2
    z = nodes[:, 2]
    fixed = np.nonzero(np.abs(z) < 1e-6)[0] + 1
    loaded = np.nonzero(np.abs(z - L) < 1e-6)[0] + 1
    with open(path, "w") as f:
        f.write("*HEADING\nLab 2 torsion bar: d 10 mm, L 80 mm, T 1000 N mm, C3D20R\n")
        f.write("*NODE, NSET=NALL\n")
        for i, (x, y, zz) in enumerate(nodes, start=1):
            f.write(f"{i}, {x:.12g}, {y:.12g}, {zz:.12g}\n")
        f.write(f"*NODE, NSET=NRIG\n{ref}, 0, 0, {L:g}\n{rot}, 0, 0, {L:g}\n")
        f.write("*ELEMENT, TYPE=C3D20R, ELSET=EALL\n")
        for e, c in enumerate(conn, start=1):
            f.write(f"{e}, " + ", ".join(map(str, c[:15])) + ",\n")
            f.write(", ".join(map(str, c[15:])) + "\n")
        write_set(f, "NSET", "FIXED", fixed)
        write_set(f, "NSET", "LOADED", loaded)
        f.write(f"*NSET, NSET=NROT\n{rot}\n")
        f.write(f"*MATERIAL, NAME=BAR\n*ELASTIC\n{E:g}, {NU:g}\n")
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=BAR\n")
        f.write(f"*RIGID BODY, NSET=LOADED, REF NODE={ref}, ROT NODE={rot}\n")
        f.write("*STEP\n*STATIC\n")
        f.write("*BOUNDARY\nFIXED, 1, 3\n")
        f.write(f"*CLOAD\n{rot}, 3, {T:g}\n")
        f.write("*NODE PRINT, NSET=NRIG\nU\n")
        f.write("*NODE PRINT, NSET=FIXED\nRF\n")
        f.write("*EL PRINT, ELSET=EALL\nS\n")
        f.write("*NODE FILE\nU\n*EL FILE\nS\n")
        f.write("*END STEP\n")
    return ref, rot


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
    env.setdefault("OMP_NUM_THREADS", "1")  # threaded runs were not repeatable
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


def read_dat(path):
    """Print blocks of a CalculiX .dat file: {(quantity, set): array of rows}."""
    blocks, cur = {}, None
    with open(path) as f:
        for line in f:
            if " for set " in line:
                words = line.split()
                cur = blocks.setdefault((words[0], words[words.index("set") + 1]), [])
                continue
            parts = line.split()
            if cur is not None and parts:
                try:
                    cur.append([float(p) for p in parts])
                except ValueError:
                    cur = None
    return {k: np.array(v) for k, v in blocks.items()}


def principal(sig):
    """Principal stresses, ascending, from rows (xx, yy, zz, xy, yz, zx)."""
    m = np.empty((len(sig), 3, 3))
    m[:, 0, 0], m[:, 1, 1], m[:, 2, 2] = sig[:, 0], sig[:, 1], sig[:, 2]
    m[:, 0, 1] = m[:, 1, 0] = sig[:, 3]
    m[:, 1, 2] = m[:, 2, 1] = sig[:, 4]
    m[:, 0, 2] = m[:, 2, 0] = sig[:, 5]
    return np.linalg.eigvalsh(m)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--n-core", type=int, default=8, help="elements along the core edge")
    ap.add_argument("--n-rad", type=int, default=6, help="radial elements in the outer blocks")
    ap.add_argument("--n-z", type=int, default=32, help="element layers along z (even)")
    args = ap.parse_args()

    G = E / (2 * (1 + NU))
    J = math.pi * D**4 / 32
    tau_hand = 16 * T / (math.pi * D**3)
    theta_hand = math.degrees(T * L / (G * J))

    nodes, conn = build_mesh(args.n_core, args.n_rad, args.n_z)
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    inp = RUN_DIR / f"{JOB}.inp"
    ref, rot = write_inp(inp, nodes, conn)
    print(f"Mesh: {len(conn)} C3D20R elements, {len(nodes)} nodes "
          f"(+2 rigid-body nodes); core {args.n_core}, radial {args.n_rad}, layers {args.n_z}")

    if not (os.path.isfile(CCX) and os.access(CCX, os.X_OK)):
        print(f"CalculiX not found; input written to {inp}")
        return 0

    t0 = time.time()
    with open(RUN_DIR / "ccx.log", "w") as log:
        proc = subprocess.run([CCX, "-i", JOB], cwd=RUN_DIR, env=ccx_env(),
                              stdout=log, stderr=subprocess.STDOUT)
    wall = time.time() - t0
    peak_mb = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024
    frd, dat = RUN_DIR / f"{JOB}.frd", RUN_DIR / f"{JOB}.dat"
    if proc.returncode != 0 or not frd.is_file():
        print(f"ccx failed (exit {proc.returncode}); see {RUN_DIR / 'ccx.log'}")
        return 1
    print(f"ccx run time {wall:.1f} s, peak memory {peak_mb:.0f} MB")

    res = read_frd(frd)
    nn = len(nodes)
    ids = np.arange(1, nn + 1)
    U = np.array([res["DISP"][i][:3] for i in ids])
    S = np.array([res["STRESS"][i][:6] for i in ids])  # xx yy zz xy yz zx
    x, y, z = nodes.T
    r = np.hypot(x, y)
    th = np.arctan2(y, x)
    surf = np.abs(r - R) < 1e-6

    # Mid-length, outer surface (nodal stresses extrapolated by CalculiX)
    mid = surf & (np.abs(z - L / 2) < 1e-6)
    tau_tz = -np.sin(th[mid]) * S[mid, 5] + np.cos(th[mid]) * S[mid, 4]
    p_mid = principal(S[mid])
    tmax_mid = 0.5 * (p_mid[:, 2] - p_mid[:, 0])
    s1_mid = p_mid[:, 2]

    # Largest maximum shear anywhere (nodes)
    p_all = principal(S)
    tmax_all = 0.5 * (p_all[:, 2] - p_all[:, 0])
    k = int(np.argmax(tmax_all))

    # Largest maximum shear at integration points (.dat), located by element centroid
    blocks = read_dat(dat)
    ip = blocks[("stresses", "EALL")]
    p_ip = principal(ip[:, [2, 3, 4, 5, 7, 6]])  # dat order: xx yy zz xy xz yz
    tmax_ip = 0.5 * (p_ip[:, 2] - p_ip[:, 0])
    kip = int(np.argmax(tmax_ip))
    cen = nodes[conn[int(ip[kip, 0]) - 1, :8] - 1].mean(axis=0)

    # Twist of the loaded end from the tangential displacement at r = R
    end = surf & (np.abs(z - L) < 1e-6)
    u_t = -np.sin(th[end]) * U[end, 0] + np.cos(th[end]) * U[end, 1]
    twist = math.degrees(np.mean(u_t / r[end]))
    rot_u = blocks[("displacements", "NRIG")]
    rot_z = math.degrees(rot_u[rot_u[:, 0] == rot, 3][0])

    # Reaction moment about z at the fixed face
    rf = blocks[("forces", "FIXED")]
    fi = rf[:, 0].astype(int) - 1
    mz = np.sum(x[fi] * rf[:, 2] - y[fi] * rf[:, 1])

    def row(label, hand, fe, unit):
        diff = f"{100 * (fe - hand) / hand:+.2f}%" if hand else ""
        h = f"{hand:.4f}" if hand else "-"
        print(f"{label:<44}{h:>10}{fe:>11.4f}  {unit:<4}{diff:>9}")

    print()
    print(f"{'Quantity':<44}{'Hand':>10}{'CalculiX':>11}  {'Unit':<4}{'Diff':>9}")
    row("Surface tau_theta_z at z = 40 mm (mean)", tau_hand, tau_tz.mean(), "MPa")
    row("Max shear (s1 - s3)/2 at z = 40 mm, surface", tau_hand, tmax_mid.mean(), "MPa")
    row("Max principal s1 at z = 40 mm, surface", tau_hand, s1_mid.mean(), "MPa")
    row("Largest max shear anywhere (nodal)", tau_hand, tmax_all[k], "MPa")
    row("Largest max shear anywhere (integ. point)", tau_hand, tmax_ip[kip], "MPa")
    row("Twist at z = 80 mm, u_theta / r at r = 5 mm", theta_hand, twist, "deg")
    row("Twist at z = 80 mm, rigid-body rotation", theta_hand, rot_z, "deg")
    row("Reaction moment Mz at z = 0", -T, mz, "N mm")
    print()
    print(f"Spread over the {mid.sum()} surface nodes at z = 40 mm: tau_theta_z "
          f"{tau_tz.min():.4f} to {tau_tz.max():.4f} MPa")
    ends = [tmax_all[surf & (np.abs(z - zz) < 1e-6)].max() for zz in (0.0, L / 2, L)]
    print("Surface max shear (largest around the circumference) at z = 0, 40, 80 mm: "
          + ", ".join(f"{v:.4f}" for v in ends) + " MPa")
    print(f"Largest nodal max shear at node {k + 1}: r = {r[k]:.3f} mm, z = {z[k]:.3f} mm, "
          f"theta = {math.degrees(th[k]):.1f} deg")
    print(f"Largest integration-point max shear in element {int(ip[kip, 0])} "
          f"(point {int(ip[kip, 1])}), centroid r = {np.hypot(cen[0], cen[1]):.3f} mm, "
          f"z = {cen[2]:.3f} mm")
    return 0


if __name__ == "__main__":
    sys.exit(main())
