"""Independent CalculiX check of the bucket cylinder in L27 and its presentation.

The L27 presentation states that a finite element model of the bucket
cylinder reports 61.7 MPa of hoop stress at the bore. This script builds that
model and compares it with the Lamé values.

Model (units mm, N, MPa): an axisymmetric slice of the barrel wall,
r_i = 25 mm to r_o = 35 mm, 10 mm long, quadratic CAX8 elements (x radial,
y axial, z the hoop direction). Internal pressure p_i = 20 MPa on the bore
face. Every node on y = 0 is held axially; the face y = 10 mm is free, so the
ends are open and the axial stress is zero. The hoop and radial stresses of
the Lamé solution do not depend on the end condition, so the comparison holds
for the closed cylinder too. E = 207,000 MPa and nu = 0.3; the stresses do not
depend on either.

Running the script writes the input deck to a scratch folder under a
temporary folder, runs CalculiX (environment variable CCX, else `ccx` on the
PATH; on Ubuntu, `sudo apt-get install -y calculix-ccx`) on one thread, reads
the nodal stresses from the .frd file and prints them next to the Lamé values.
Exits non-zero if the bore hoop stress differs from Lamé by more than
0.5 percent.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RI, RO, H, P = 25.0, 35.0, 10.0, 20.0
E, NU = 207000.0, 0.3
NR, NZ = 20, 4                      # elements through the wall and along the axis
JOB = "l27_bucket_cylinder"
CCX = os.environ.get("CCX") or shutil.which("ccx") or "ccx"
RUN_DIR = Path(tempfile.gettempdir()) / "ccx-l27-bucket-cylinder"


def lame(r):
    """Hoop and radial stress for internal pressure only."""
    a = P * RI**2 / (RO**2 - RI**2)
    return a * (1 + RO**2 / r**2), a * (1 - RO**2 / r**2)


def build():
    ids, lines = {}, ["*NODE"]
    n = 0
    for j in range(2 * NZ + 1):
        for i in range(2 * NR + 1):
            if i % 2 and j % 2:
                continue                   # no center node in an 8-node element
            n += 1
            ids[i, j] = n
            lines.append(f"{n}, {RI + (RO - RI) * i / (2 * NR):.9f}, {H * j / (2 * NZ):.9f}, 0.0")
    lines.append("*ELEMENT, TYPE=CAX8, ELSET=WALL")
    e, bore = 0, []
    for k in range(NZ):
        for m in range(NR):
            i, j = 2 * m, 2 * k
            e += 1
            corners = [ids[i, j], ids[i + 2, j], ids[i + 2, j + 2], ids[i, j + 2]]
            mids = [ids[i + 1, j], ids[i + 2, j + 1], ids[i + 1, j + 2], ids[i, j + 1]]
            lines.append(f"{e}, " + ", ".join(str(x) for x in corners + mids))
            if m == 0:
                bore.append(e)             # face 4 (nodes 4, 1) lies on r = r_i
    lines.append("*NSET, NSET=BOTTOM")
    lines += [f"{ids[i, 0]}," for i in range(2 * NR + 1)]
    lines += ["*MATERIAL, NAME=STEEL", "*ELASTIC", f"{E}, {NU}",
              "*SOLID SECTION, ELSET=WALL, MATERIAL=STEEL",
              "*BOUNDARY", "BOTTOM, 2, 2",
              "*STEP", "*STATIC", "*DLOAD"]
    lines += [f"{b}, P4, {P}" for b in bore]
    lines += ["*NODE FILE", "U", "*EL FILE", "S", "*END STEP"]
    return "\n".join(lines) + "\n", ids


def read_stress(frd):
    """Nodal stresses (SXX, SYY, SZZ, SXY, SYZ, SZX) from an ASCII .frd file."""
    out, block = {}, False
    for line in frd.read_text().splitlines():
        if line.startswith(" -4"):
            block = line.split()[1] == "STRESS"
            continue
        if block and line.startswith(" -3"):
            block = False
        if block and line.startswith(" -1"):
            node = int(line[3:13])
            out[node] = [float(line[13 + 12 * c: 25 + 12 * c]) for c in range(6)]
    return out


def main():
    deck, ids = build()
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    (RUN_DIR / f"{JOB}.inp").write_text(deck)
    env = dict(os.environ, OMP_NUM_THREADS="1", CCX_NPROC_EQUATION_SOLVER="1")
    subprocess.run([CCX, "-i", JOB], cwd=RUN_DIR, env=env, check=True,
                   stdout=subprocess.DEVNULL)
    s = read_stress(RUN_DIR / f"{JOB}.frd")
    mid = 2 * (NZ // 2)                    # a node row halfway along the slice
    bore, outside = s[ids[0, mid]], s[ids[2 * NR, mid]]
    st_b, sr_b = lame(RI)
    st_o, sr_o = lame(RO)
    rows = [("hoop stress at the bore", bore[2], st_b),
            ("radial stress at the bore", bore[0], sr_b),
            ("hoop stress outside", outside[2], st_o),
            ("radial stress outside", outside[0], sr_o),
            ("axial stress at the bore (open ends)", bore[1], 0.0)]
    print(f"{'quantity':<38} {'CalculiX':>10} {'Lamé':>10}")
    for name, fe, hand in rows:
        print(f"{name:<38} {fe:>10.2f} {hand:>10.2f}")
    err = abs(bore[2] / st_b - 1) * 100
    print(f"\nbore hoop stress: CalculiX {bore[2]:.2f} MPa, Lamé {st_b:.2f} MPa, "
          f"difference {err:.3f} percent")
    sys.exit(0 if err <= 0.5 else 1)


if __name__ == "__main__":
    main()
