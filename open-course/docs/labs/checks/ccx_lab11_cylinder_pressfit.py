"""Independent CalculiX check of the Lab 11 models: a thick-walled cylinder and a press fit.

Both models are axisymmetric (units mm, N, MPa), drawn in the x-y plane with x
the radius and y the axis, as in the Ansys models. Elements are quadratic
axisymmetric quadrilaterals (CAX8), so the stress components come out as
SXX = radial, SYY = axial and SZZ = hoop.

Cylinder: r_i = 50 mm, r_o = 80 mm, 50 mm long, internal pressure 40 MPa on the
bore, both axial edges held in y only (the frictionless supports of the lab),
steel E = 200 000 MPa, nu = 0.3. Compared with the Lame stresses at the
axial mid-length.

Press fit: solid shaft drawn at radius 25.05 mm and 60 mm long; hub from radius
25.00 mm to 50 mm and 40 mm long, centered on the shaft, so the two overlap by
0.05 mm on the radius and the overlap is the interference. Surface-to-surface
penalty contact with friction mu = 0.2 between the shaft surface (slave) and
the hub bore (master). Three axial supports are compared:
  ends    y held on both end edges of the shaft (the Fall 2026 Ansys setup),
          which stops the shaft from lengthening as the fit squeezes it;
  oneend  y held on one end edge of the shaft only, the hub held by friction;
  mid     y held on the plane of symmetry (y = 30 mm) of both bodies, which
          is exact for this symmetric fit and loads nothing.
The press-fit mesh has elements of the contact size hc (0.25 or 0.125 mm) along
the interface within 3 mm of each hub end and in the four layers either side of
the interface, growing to 1 mm elsewhere.

The contact pressure along the interface is CalculiX's own contact output
(CPRESS) at the shaft's surface nodes, the quantity the Ansys contact tool
reports; the radial stress at the hub's bore node at mid-length (p mid hub,
-SXX) checks it. The total normal force is the integral of p over the
interface, 2 pi R times the area under p(y). The peak is the largest contact
pressure, which sits at the node on the hub's end face.

Running it writes the input decks to a temporary folder, runs CalculiX on one
thread (environment variable CCX, else `ccx` on the PATH; on Ubuntu
`sudo apt-get install -y calculix-ccx`), and prints hand against CalculiX.
Run from a clean folder:  python ccx_lab11_cylinder_pressfit.py   (about 5 min on one core)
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

E, NU = 200000.0, 0.3
CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_ROOT = Path(tempfile.gettempdir()) / "ccx-lab11"

# Cylinder
RI, RO, LC, PI = 50.0, 80.0, 50.0, 40.0
# Press fit
R, DELTA, RHUB, LSHAFT, LHUB, MU = 25.0, 0.05, 50.0, 60.0, 40.0, 0.2
Y0HUB = (LSHAFT - LHUB) / 2  # 10 mm


# ----------------------------------------------------------------- meshing
def graded(length, h_fine, h_coarse, fine_len=0.0, ratio=1.25):
    """Element edge lengths from the fine end: fine_len covered at h_fine, then a
    geometric growth to h_coarse, then uniform; scaled to fit `length` exactly
    (the fine segment is kept exact)."""
    sizes = [h_fine] * int(round(fine_len / h_fine)) if fine_len else []
    h = h_fine
    while sum(sizes) < length - 1e-9:
        if sizes:
            h = min(h * ratio, h_coarse)
        sizes.append(h)
    nf = int(round(fine_len / h_fine)) if fine_len else 0
    rest = np.array(sizes[nf:])
    rest *= (length - nf * h_fine) / rest.sum()
    out = np.concatenate([np.full(nf, h_fine), rest])
    return out


def coords(start, sizes):
    return start + np.concatenate([[0.0], np.cumsum(sizes)])


class Mesh:
    """Structured CAX8 meshes of rectangles on given x and y node lines."""

    def __init__(self):
        self.nodes = []     # (x, y)
        self.elems = []     # 8 node ids, CalculiX order
        self.sets = {}

    def block(self, name, xs, ys):
        """Quadratic block; xs, ys are the corner-node coordinates."""
        nx, ny = len(xs) - 1, len(ys) - 1
        xx = np.empty(2 * nx + 1)
        xx[0::2] = xs
        xx[1::2] = 0.5 * (xs[:-1] + xs[1:])
        yy = np.empty(2 * ny + 1)
        yy[0::2] = ys
        yy[1::2] = 0.5 * (ys[:-1] + ys[1:])
        ids = -np.ones((2 * nx + 1, 2 * ny + 1), dtype=int)
        for i in range(2 * nx + 1):
            for j in range(2 * ny + 1):
                if i % 2 and j % 2:
                    continue  # no center node in an 8-node element
                self.nodes.append((xx[i], yy[j]))
                ids[i, j] = len(self.nodes)
        first = len(self.elems) + 1
        grid = np.zeros((nx, ny), dtype=int)
        for i in range(nx):
            for j in range(ny):
                a, b = 2 * i, 2 * j
                self.elems.append([ids[a, b], ids[a + 2, b], ids[a + 2, b + 2], ids[a, b + 2],
                                   ids[a + 1, b], ids[a + 2, b + 1], ids[a + 1, b + 2], ids[a, b + 1]])
                grid[i, j] = len(self.elems)
        self.sets[name] = dict(ids=ids, grid=grid, first=first, last=len(self.elems),
                               xx=xx, yy=yy)
        return self.sets[name]


def write_inp(path, mesh, body_sets, extra):
    with open(path, "w") as f:
        f.write("*NODE, NSET=NALL\n")
        for k, (x, y) in enumerate(mesh.nodes, 1):
            f.write(f"{k}, {x:.9f}, {y:.9f}, 0.0\n")
        for name, s in body_sets.items():
            f.write(f"*ELEMENT, TYPE=CAX8, ELSET={name}\n")
            for e in range(s["first"], s["last"] + 1):
                f.write(f"{e}, " + ", ".join(str(n) for n in mesh.elems[e - 1]) + "\n")
        f.write("*MATERIAL, NAME=STEEL\n*ELASTIC\n%g, %g\n" % (E, NU))
        for name in body_sets:
            f.write(f"*SOLID SECTION, ELSET={name}, MATERIAL=STEEL\n1.0\n")
        f.write(extra)


def nset(f, name, ids):
    f.write(f"*NSET, NSET={name}\n")
    ids = sorted(set(int(i) for i in ids))
    for k in range(0, len(ids), 12):
        f.write(", ".join(str(i) for i in ids[k:k + 12]) + "\n")


def elset_lines(name, ids):
    ids = sorted(set(int(i) for i in ids))
    out = f"*ELSET, ELSET={name}\n"
    for k in range(0, len(ids), 12):
        out += ", ".join(str(i) for i in ids[k:k + 12]) + "\n"
    return out


def nset_lines(name, ids):
    ids = sorted(set(int(i) for i in ids))
    out = f"*NSET, NSET={name}\n"
    for k in range(0, len(ids), 12):
        out += ", ".join(str(i) for i in ids[k:k + 12]) + "\n"
    return out


# ----------------------------------------------------------------- running
def run(job, workdir):
    env = dict(os.environ)
    env["OMP_NUM_THREADS"] = "1"  # threaded runs were not repeatable in Lab 2
    env["CCX_NPROC_EQUATION_SOLVER"] = "1"
    t0 = time.time()
    with open(workdir / f"{job}.log", "w") as log:
        proc = subprocess.run([CCX, "-i", job], cwd=workdir, env=env,
                              stdout=log, stderr=subprocess.STDOUT)
    frd = workdir / f"{job}.frd"
    if proc.returncode != 0 or not frd.is_file() or frd.stat().st_size == 0:
        raise RuntimeError(f"ccx failed on {job}; see {workdir / (job + '.log')}")
    return time.time() - t0


def read_frd(path):
    """Last set of each nodal result block in a .frd file: {name: {node: values}}."""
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
    sx, sy, sz, txy = s[..., 0], s[..., 1], s[..., 2], s[..., 3]
    return np.sqrt(0.5 * ((sx - sy) ** 2 + (sy - sz) ** 2 + (sz - sx) ** 2) + 3 * txy ** 2)


# ----------------------------------------------------------------- cylinder
def cylinder(h, workdir):
    m = Mesh()
    nx, ny = int(round((RO - RI) / h)), int(round(LC / h))
    b = m.block("ECYL", np.linspace(RI, RO, nx + 1), np.linspace(0.0, LC, ny + 1))
    ids = b["ids"]
    bottom, top = ids[:, 0], ids[:, -1]
    bore_el = b["grid"][0, :]
    extra = nset_lines("NBOT", bottom[bottom > 0]) + nset_lines("NTOP", top[top > 0])
    extra += elset_lines("EBORE", bore_el)
    extra += ("*STEP\n*STATIC\n*BOUNDARY\nNBOT, 2, 2, 0.\nNTOP, 2, 2, 0.\n"
              f"*DLOAD\nEBORE, P4, {PI}\n"
              "*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n")
    job = f"cyl_h{h:g}".replace(".", "p")
    write_inp(workdir / f"{job}.inp", m, {"ECYL": b}, extra)
    wall = run(job, workdir)
    res = read_frd(workdir / f"{job}.frd")
    xy = np.array(m.nodes)
    S = np.array([res["STRESS"][i][:4] for i in range(1, len(m.nodes) + 1)])
    mid = np.abs(xy[:, 1] - LC / 2) < 1e-6
    bore = mid & (np.abs(xy[:, 0] - RI) < 1e-6)
    od = mid & (np.abs(xy[:, 0] - RO) < 1e-6)
    return dict(elements=len(m.elems), wall=wall,
                hoop_bore=S[bore, 2].mean(), hoop_od=S[od, 2].mean(),
                rad_bore=S[bore, 0].mean(), axial_mid=S[mid, 1].mean(),
                vm_bore=von_mises(S[bore]).mean())


# ----------------------------------------------------------------- press fit
def pressfit(hc, support, mu, workdir, k_pen=None):
    m = Mesh()
    rs = R + DELTA
    # radial lines: shaft fine at its surface, hub fine at its bore
    xs_shaft = coords(0.0, graded(rs, hc, 1.0, fine_len=4 * hc)[::-1])
    xs_hub = coords(R, graded(RHUB - R, hc, 1.0, fine_len=4 * hc))
    # axial lines: hub half from its end (fine for 3 mm) to mid-length, mirrored
    half = graded(LHUB / 2, hc, 1.0, fine_len=3.0)
    ys_hub = coords(Y0HUB, np.concatenate([half, half[::-1]]))
    below = graded(Y0HUB, hc, 1.0, fine_len=1.0)[::-1]
    ys_shaft = np.concatenate([coords(0.0, below)[:-1], ys_hub,
                               coords(Y0HUB + LHUB, below[::-1])[1:]])
    sh = m.block("ESHAFT", xs_shaft, ys_shaft)
    hb = m.block("EHUB", xs_hub, ys_hub)
    xy = np.array(m.nodes)

    extra = ""
    extra += elset_lines("ESURF", sh["grid"][-1, :])      # shaft elements at r = 25.05
    extra += elset_lines("EBORE", hb["grid"][0, :])       # hub elements at r = 25.00
    axis = sh["ids"][0, :]
    extra += nset_lines("NAXIS", axis[axis > 0])
    if support == "ends":        # both end edges of the shaft (Fall 2026 setup)
        held = np.concatenate([sh["ids"][:, 0], sh["ids"][:, -1]])
    elif support == "oneend":    # one end edge of the shaft only
        held = sh["ids"][:, 0]
    else:                        # "mid": the plane of symmetry, y = 30 mm, both bodies
        jm_s = int(np.argmin(np.abs(sh["yy"] - (Y0HUB + LHUB / 2))))
        jm_h = int(np.argmin(np.abs(hb["yy"] - (Y0HUB + LHUB / 2))))
        held = np.concatenate([sh["ids"][:, jm_s], hb["ids"][:, jm_h]])
    extra += nset_lines("NHOLD", held[held > 0])
    k = k_pen if k_pen else 10 * E / hc
    extra += ("*SURFACE, NAME=SSHAFT, TYPE=ELEMENT\nESURF, S2\n"
              "*SURFACE, NAME=SHUB, TYPE=ELEMENT\nEBORE, S4\n"
              "*CONTACT PAIR, INTERACTION=SI1, TYPE=SURFACE TO SURFACE\nSSHAFT, SHUB\n"
              "*SURFACE INTERACTION, NAME=SI1\n"
              f"*SURFACE BEHAVIOR, PRESSURE-OVERCLOSURE=LINEAR\n{k:.6g}, 0., 0.01\n")
    if mu > 0:
        extra += f"*FRICTION\n{mu}, {k / 10:.6g}\n"
    extra += ("*STEP, INC=200\n*STATIC\n0.1, 1.0, 1e-6, 0.25\n"
              "*BOUNDARY\nNAXIS, 1, 1, 0.\nNHOLD, 2, 2, 0.\n"
              "*NODE FILE\nU, RF\n*EL FILE\nS\n*CONTACT FILE\nCSTR, CDIS\n"
              "*NODE PRINT, NSET=NHOLD, TOTALS=ONLY\nRF\n*END STEP\n")
    job = f"pf_{support}_mu{mu:g}_h{hc:g}".replace(".", "p")
    write_inp(workdir / f"{job}.inp", m, {"ESHAFT": sh, "EHUB": hb}, extra)
    wall = run(job, workdir)
    res = read_frd(workdir / f"{job}.frd")
    S = np.array([res["STRESS"][i][:4] for i in range(1, len(m.nodes) + 1)])

    surf = sh["ids"][-1, :]                       # shaft surface nodes, bottom to top
    ys = xy[surf - 1, 1]
    inside = (ys >= Y0HUB - 1e-9) & (ys <= Y0HUB + LHUB + 1e-9)
    contact = res["CONTACT"]                      # COPEN, CSLIP1, CSLIP2, CPRESS, ...
    y_in = ys[inside]
    p_in = np.array([contact[n][3] if n in contact else 0.0 for n in surf[inside]])
    bore_nodes = hb["ids"][0, :]
    p_hub = -S[bore_nodes - 1, 0]
    ymid = Y0HUB + LHUB / 2

    def at(yq, yv, pv):
        return float(np.interp(yq, yv, pv))

    fn = 2 * math.pi * R * np.trapezoid(p_in, y_in)   # N
    mid_bore = bore_nodes[np.argmin(np.abs(xy[bore_nodes - 1, 1] - ymid))]
    hoop_mid = S[mid_bore - 1, 2]
    vm_mid = float(von_mises(S[mid_bore - 1]))
    p_end_peak = float(p_in.max())
    shaft_axial_mid = S[sh["ids"][:, (sh["ids"].shape[1] - 1) // 2][::2] - 1, 1]
    bore_mid = S[mid_bore - 1]                    # SXX, SYY, SZZ, SXY at the hub bore, mid-length
    return dict(elements=len(m.elems), nodes=len(m.nodes), wall=wall,
                u_bore=float(res["DISP"][int(mid_bore)][0]), sr_bore=float(bore_mid[0]),
                sz_bore=float(bore_mid[1]),
                p_mid=at(ymid, y_in, p_in), p_mid_hub=at(ymid, xy[bore_nodes - 1, 1], p_hub),
                p_2mm=0.5 * (at(Y0HUB + 2, y_in, p_in) + at(Y0HUB + LHUB - 2, y_in, p_in)),
                p_peak=p_end_peak, fn=fn, hoop_mid=hoop_mid, vm_mid=vm_mid,
                shaft_axial=float(np.mean(shaft_axial_mid)),
                profile=(y_in, p_in))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--quick", action="store_true", help="coarse meshes only")
    ap.add_argument("--finest", action="store_true",
                    help="add a 0.0625 mm contact mesh with both shaft ends held (about 5 min)")
    ap.add_argument("--profile", type=Path,
                    help="write the contact pressure along the interface (one shaft end held, "
                         "0.25 and 0.125 mm) to this CSV file")
    args = ap.parse_args()
    workdir = RUN_ROOT
    workdir.mkdir(parents=True, exist_ok=True)

    # hand values
    a = PI * RI**2 / (RO**2 - RI**2)
    hand = dict(hoop_bore=a * (1 + RO**2 / RI**2), hoop_od=2 * a, rad_bore=-PI,
                axial_ps=NU * 2 * a)
    st, sr, sz = hand["hoop_bore"], hand["rad_bore"], hand["axial_ps"]
    hand["vm_bore_ps"] = math.sqrt(0.5 * ((st - sr)**2 + (sr - sz)**2 + (sz - st)**2))
    p = E * DELTA * (RHUB**2 - R**2) / (2 * R * RHUB**2)
    hoop_hub = p * (RHUB**2 + R**2) / (RHUB**2 - R**2)
    fn_hand = p * 2 * math.pi * R * LHUB

    print("Cylinder (both axial edges held, so the wall is in plane strain)")
    print(f"{'mesh':>6}{'elements':>10}{'hoop bore':>11}{'hoop OD':>9}{'radial bore':>13}"
          f"{'axial':>8}{'vM bore':>9}{'s':>6}")
    print(f"{'hand':>6}{'':>10}{hand['hoop_bore']:>11.2f}{hand['hoop_od']:>9.2f}"
          f"{hand['rad_bore']:>13.2f}{hand['axial_ps']:>8.2f}{hand['vm_bore_ps']:>9.2f}")
    for h in ((1.0,) if args.quick else (1.0, 0.5)):
        c = cylinder(h, workdir)
        print(f"{h:>6g}{c['elements']:>10}{c['hoop_bore']:>11.2f}{c['hoop_od']:>9.2f}"
              f"{c['rad_bore']:>13.2f}{c['axial_mid']:>8.2f}{c['vm_bore']:>9.2f}{c['wall']:>6.0f}", flush=True)

    print()
    print(f"Press fit, hand: p = {p:.1f} MPa, hub-bore hoop = {hoop_hub:.1f} MPa, "
          f"F_n = p 2 pi R l = {fn_hand / 1000:.0f} kN")
    print(f"{'support':>8}{'mu':>5}{'hc':>7}{'elems':>7}{'p mid':>8}{'p mid hub':>10}{'p 2 mm in':>10}"
          f"{'p peak':>8}{'F_n kN':>8}{'hoop':>7}{'vM':>7}{'shaft sy':>9}{'s':>5}")
    cases = [("ends", MU, 0.25)] if args.quick else [
        ("ends", MU, 0.25), ("ends", MU, 0.125), ("oneend", MU, 0.25), ("oneend", MU, 0.125),
        ("mid", MU, 0.25), ("mid", 0.0, 0.25)]
    if args.finest:
        cases.append(("ends", MU, 0.0625))
    profiles, done = {}, []
    for support, mu, hc in cases:
        try:
            r = pressfit(hc, support, mu, workdir)
        except RuntimeError as err:
            print(f"{support:>8}{mu:>5g}{hc:>7g}  {err}")
            continue
        done.append((support, mu, hc, r))
        if support == "oneend" and mu == MU:
            profiles[hc] = r["profile"]
        print(f"{support:>8}{mu:>5g}{hc:>7g}{r['elements']:>7}{r['p_mid']:>8.1f}{r['p_mid_hub']:>10.1f}"
              f"{r['p_2mm']:>10.1f}{r['p_peak']:>8.0f}{r['fn'] / 1000:>8.0f}{r['hoop_mid']:>7.0f}"
              f"{r['vm_mid']:>7.0f}{r['shaft_axial']:>9.1f}{r['wall']:>5.0f}", flush=True)
    print("\nshaft sy: mean axial stress across the shaft at mid-length (MPa); "
          "p 2 mm in: mean of the two stations 2 mm in from the hub ends")
    u_hand = R / E * (hoop_hub + NU * p)          # plane stress, the hand formula's assumption
    print(f"\nHub bore at mid-length: radial growth u_r (mm) and stresses (MPa); hand, plane stress: "
          f"u_r = {u_hand:.5f}, radial = {-p:.1f}, axial = 0, hoop = {hoop_hub:.1f}")
    print(f"{'support':>8}{'mu':>5}{'hc':>7}{'u_r':>10}{'radial':>9}{'axial':>8}{'hoop':>8}")
    for support, mu, hc, r in done:
        print(f"{support:>8}{mu:>5g}{hc:>7g}{r['u_bore']:>10.5f}{r['sr_bore']:>9.1f}"
              f"{r['sz_bore']:>8.1f}{r['hoop_mid']:>8.1f}")
    if args.profile and profiles:
        with open(args.profile, "w") as f:
            f.write("# Lab 11 press fit, one shaft end held, mu = 0.2: contact pressure along the\n"
                    "# interface from CalculiX (ccx_lab11_cylinder_pressfit.py), y from the shaft's\n"
                    "# held end; the hub runs from y = 10 to 50 mm\n")
            f.write("contact_mesh_mm,y_mm,p_MPa\n")
            for hc, (yv, pv) in sorted(profiles.items(), reverse=True):
                for yy, pp in zip(yv, pv):
                    f.write(f"{hc:g},{yy:.4f},{pp:.3f}\n")
        print(f"profile written to {args.profile}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
