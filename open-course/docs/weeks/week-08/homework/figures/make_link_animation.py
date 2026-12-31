#!/usr/bin/env python3
"""HW 7 Problem 3 (the compactor drive link) for the Wed Oct 21, 2026 class
(Lecture 21, stress concentrations in fatigue): a 3D animation with real
photographs cut in between its segments.

    python make_link_animation.py --step      # STEP files in board-link/cad/
    python make_link_animation.py --solve     # gmsh + CalculiX, writes the summary
    xvfb-run -a python make_link_animation.py               # the MP4, GIF and stills
    xvfb-run -a python make_link_animation.py --preview 3,9,20     # a few frames

Needs cadquery, gmsh, pyvista, scipy, matplotlib, pillow and imageio-ffmpeg
(pip install ...), and CalculiX's ccx on PATH (apt install calculix-ccx).
PyVista renders offscreen, which on a Linux runner needs a virtual display,
hence xvfb-run. Units are millimetres, newtons and MPa throughout.

What it shows, in order (captions six words at most, no numbers, five seconds
or more each, as in the Oct 19 CalculiX clips):

1. a photograph of a real forward plate compactor;
2. an illustrative model of one: engine on a frame that sits on rubber mounts,
   a belt down to the exciter, the exciter bolted to the base plate, and the
   handle. The belt guard comes off, the exciter housing turns see-through and
   its eccentric weight spins, and the plate shakes while the engine stays
   put. That spinning weight is why the load in a compactor goes up and down
   with no mean: the force it puts on its shaft points around the circle;
3. HW 7 Problem 3's link on its own, 40 mm wide, 5 mm thick, with the 8 mm
   hole, pushed and pulled along its length. Real plate compactors drive the
   plate through that eccentric and have no such link; the problem's link is
   a stand-in, so the model does not pretend to place it in the machine;
4. CalculiX's stress on the link, cycling with the load, in multiples of the
   nominal net-section stress F/A_net, so no answer to the problem is shown;
5. a photograph of photoelastic fringes crowding at a hole;
6. the net section cut open at the peak of the cycle, with the stress across
   it drawn standing up from the cut: the peak at the hole's edge against the
   nominal line;
7. a photograph of the Comet G-ALYP skin (the cracks started at rivet holes);
8. a photograph of a bicycle crank that cracked through at its pedal hole.

The compactor's geometry is illustrative, sized like a 60 to 90 kg forward
plate with a 50 cm plate. The link's numbers are the problem's (Shigley
Figure A-15-1 gives K_t = 2.5 on the net section for d/w = 0.2); CalculiX
checks that value, and the summary JSON holds its answer.
"""

from __future__ import annotations

import json
import math
import os
import subprocess
import sys
from pathlib import Path

import cadquery as cq
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "board-link"
WORK = Path(os.environ.get("CCX_WORK", "/tmp/link-ccx"))
SUMMARY = OUT / "link-fea-summary.json"
FIELD = WORK / "link-field.npz"

# ------------------------------------------------------------------ the link
# HW 7 Problem 3: w = 40, t = 5, an 8 mm hole at the middle, F = +/-6.4 kN.
# The problem gives no length; 240 mm puts the ends three widths from the hole.
L_LINK, W_LINK, T_LINK, D_HOLE = 240.0, 40.0, 5.0, 8.0
F_LINK = 6400.0
E_STEEL, NU_STEEL = 207000.0, 0.29
KT_CHART = 2.5                          # Figure A-15-1 at d/w = 0.2, net section
S_NOM = F_LINK / ((W_LINK - D_HOLE) * T_LINK)   # 40.0 MPa, never drawn as a number


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, cq.Vector(x0, y0, z0))


def cyl(p, axis, r, h):
    return cq.Solid.makeCylinder(r, h, cq.Vector(*p), cq.Vector(*axis))


def link():
    """The link, centred on the origin: x along it, y across, z through."""
    bar = box(-L_LINK / 2, L_LINK / 2, -W_LINK / 2, W_LINK / 2, -T_LINK / 2, T_LINK / 2)
    return bar.cut(cyl((0, 0, -T_LINK), (0, 0, 1), D_HOLE / 2, 2 * T_LINK))


# --------------------------------------------------------- the plate compactor
# x forward (the exciter is at the front), y across, z up; the plate's
# underside is z = 0.
def tube(points, r):
    """A tube of radius r through straight segments between points."""
    out = None
    for a, b in zip(points[:-1], points[1:]):
        a, b = np.array(a, float), np.array(b, float)
        seg = cyl(tuple(a), tuple(b - a), r, float(np.linalg.norm(b - a)))
        joint = cq.Solid.makeSphere(r, cq.Vector(*b))
        out = seg.fuse(joint) if out is None else out.fuse(seg).fuse(joint)
    return out


def base_plate():
    """The plate in side view (x, z), 12 thick, with both ends turned up,
    extruded across y."""
    prof = [(-305, 52), (-262, 0), (232, 0), (300, 62), (290, 69), (226, 12),
            (-256, 12), (-295, 58)]
    return (cq.Workplane("XZ").polyline(prof).close().extrude(210, both=True).val())


EXC = (165.0, 0.0, 118.0)               # the exciter shaft's axis, along y
R_HOUSING, HALF_HOUSING = 74.0, 150.0


def exciter_housing():
    x, _, z = EXC
    foot = box(70, 262, -160, 160, 12, 40)
    web = box(95, 237, -150, 150, 40, z)
    drum = cyl((x, -HALF_HOUSING, z), (0, 1, 0), R_HOUSING, 2 * HALF_HOUSING)
    caps = [cyl((x, s * HALF_HOUSING - (8 if s > 0 else 0), z), (0, 1, 0), 84, 8)
            for s in (1, -1)]
    h = foot.fuse(web).fuse(drum)
    for c in caps:
        h = h.fuse(c)
    return h


def eccentric():
    """The shaft and its eccentric weight: a half disc, about the shaft axis."""
    x, _, z = EXC
    shaft = cyl((x, -175, z), (0, 1, 0), 15, 350)
    half = (cq.Workplane("XZ", origin=(0, 45, 0)).center(x, z)
            .circle(60).extrude(90).val())
    keep = box(x - 70, x + 70, -60, 60, z, z + 70)
    return shaft.fuse(half.intersect(keep))


def exciter_pulley():
    x, _, z = EXC
    return cyl((x, 170, z), (0, 1, 0), 46, 24).cut(cyl((x, 168, z), (0, 1, 0), 30, 4))


CLUTCH = (-110.0, 0.0, 150.0)


def clutch_drum():
    x, _, z = CLUTCH
    return cyl((x, 150, z), (0, 1, 0), 38, 36).fuse(cyl((x, 112, z), (0, 1, 0), 12, 40))


def belt():
    """A flat loop round the clutch drum and the exciter pulley, at y = 182."""
    a, b = np.array([CLUTCH[0], CLUTCH[2]]), np.array([EXC[0], EXC[2]])
    d = b - a
    ang = math.degrees(math.atan2(d[1], d[0]))
    length = float(np.linalg.norm(d))

    def loop(r1, r2):
        wp = cq.Workplane("XZ", origin=(0, 194, 0))
        c1 = wp.center(*a).circle(r1).extrude(24).val()
        c2 = cq.Workplane("XZ", origin=(0, 194, 0)).center(*b).circle(r2).extrude(24).val()
        # the straight spans: a hull of the two circles is near enough
        mid = (cq.Workplane("XZ", origin=(0, 194, 0)).center(*((a + b) / 2))
               .transformed(rotate=(0, 0, ang)).rect(length, 2 * min(r1, r2) + 4)
               .extrude(24).val())
        return c1.fuse(c2).fuse(mid)
    return loop(44, 52).cut(loop(39, 47))


def belt_guard():
    """A sheet-metal cover over the belt on the +y side: a slot shape."""
    a, b = np.array([CLUTCH[0], CLUTCH[2]]), np.array([EXC[0], EXC[2]])
    d = b - a
    ang = math.degrees(math.atan2(d[1], d[0]))
    length = float(np.linalg.norm(d))
    outer = (cq.Workplane("XZ", origin=(0, 220, 0)).center(*((a + b) / 2))
             .transformed(rotate=(0, 0, ang)).slot2D(length + 150, 150).extrude(46).val())
    inner = (cq.Workplane("XZ", origin=(0, 214, 0)).center(*((a + b) / 2))
             .transformed(rotate=(0, 0, ang)).slot2D(length + 138, 138).extrude(46).val())
    return outer.cut(inner)


MOUNTS = [(-215.0, 125.0), (-215.0, -125.0), (-25.0, 125.0), (-25.0, -125.0)]


def rubber_mounts():
    return [cyl((x, y, 12), (0, 0, 1), 26, 36) for x, y in MOUNTS]


def frame_plate():
    return box(-250, 20, -165, 165, 48, 60)


def engine():
    """A small single-cylinder engine: crankcase, finned cylinder leaning to
    -y, fuel tank on top, air cleaner and the recoil-starter cover."""
    case = box(-200, -30, -95, 112, 60, 205)
    cylinder = (cq.Workplane("YZ", origin=(-115, 0, 0)).center(-110, 160)
                .rect(80, 92).extrude(68, both=True).val())
    fins = None
    for k in range(6):
        f = box(-180, -50, -175, -100, 120 + 13 * k, 125 + 13 * k)
        fins = f if fins is None else fins.fuse(f)
    tank = (cq.Workplane("XY").box(150, 190, 72).edges().fillet(14).val()
            .translate(cq.Vector(-112, 25, 246)))
    cleaner = (cq.Workplane("XY").box(90, 80, 92).edges().fillet(10).val()
               .translate(cq.Vector(-150, -150, 232)))
    starter = cyl((-112, -98, 140), (0, -1, 0), 62, 22)
    return case.fuse(cylinder).fuse(fins).fuse(starter), tank, cleaner


def handle():
    """Two side tubes from pivots at the frame's back, up to a grip."""
    pts = []
    for s in (1, -1):
        pts.append([(-255, s * 140, 70), (-470, s * 165, 420), (-700, s * 175, 820)])
    sides = [tube(p, 13) for p in pts]
    grip = tube([(-700, -175, 820), (-700, 175, 820)], 15)
    bar = tube([(-470, -165, 420), (-470, 165, 420)], 11)
    h = sides[0].fuse(sides[1]).fuse(grip).fuse(bar)
    for s in (1, -1):
        h = h.fuse(cyl((-255, s * 140 - 18, 70), (0, 1, 0), 22, 36))
    return h


def hoop():
    """The lifting hoop over the engine."""
    return tube([(45, -150, 60), (45, -150, 330), (45, 150, 330), (45, 150, 60)], 13)


YELLOW, STEEL = "#e8b923", "#9ca3af"
INK = "#111827"
COLORS = {
    "base plate": YELLOW, "exciter housing": YELLOW, "belt guard": YELLOW,
    "eccentric": "#b91c1c", "exciter pulley": "#4b5563", "clutch drum": "#4b5563",
    "belt": "#1f2937", "rubber mount": "#111827", "frame": "#57534e",
    "engine": "#6b7280", "fuel tank": "#1f2937", "air cleaner": "#374151",
    "handle": "#1f2937", "hoop": "#1f2937",
    "link": "#f59e0b",                  # the part on the board, amber as before
}
# What moves with the plate (the lower mass) and what stays (the upper mass).
LOWER = {"base plate", "exciter housing", "eccentric", "exciter pulley"}


def compactor():
    """[(name, solid, group)] for every part of the illustrative compactor."""
    eng, tank, cleaner = engine()
    parts = [("base plate", base_plate(), "base plate"),
             ("exciter housing", exciter_housing(), "exciter housing"),
             ("eccentric", eccentric(), "eccentric"),
             ("exciter pulley", exciter_pulley(), "exciter pulley"),
             ("clutch drum", clutch_drum(), "clutch drum"),
             ("belt", belt(), "belt"),
             ("belt guard", belt_guard(), "belt guard"),
             ("frame", frame_plate(), "frame"),
             ("engine", eng, "engine"), ("fuel tank", tank, "fuel tank"),
             ("air cleaner", cleaner, "air cleaner"),
             ("handle", handle(), "handle"), ("hoop", hoop(), "hoop")]
    parts += [(f"rubber mount {i}", m, "rubber mount")
              for i, m in enumerate(rubber_mounts(), 1)]
    return parts


def rgb(hex_color):
    return tuple(int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5))


def write_step():
    cad = OUT / "cad"
    cad.mkdir(parents=True, exist_ok=True)
    asm = cq.Assembly(name="plate-compactor-illustrative")
    for name, solid, group in compactor():
        asm.add(cq.Workplane().add(solid), name=name, color=cq.Color(*rgb(COLORS[group])))
    asm.export(str(cad / "plate-compactor-illustrative.step"))
    cq.exporters.export(cq.Workplane().add(link()), str(cad / "hw7-p3-link.step"))
    print("wrote", sorted(p.name for p in cad.glob("*.step")))


# ------------------------------------------------------------------ CalculiX
def mesh_link():
    """gmsh plane-stress mesh of the link's mid-plane, 6-node triangles:
    (nodes (n, 2), tris (m, 6), 0-based, CalculiX CPS6 order)."""
    import gmsh
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.add("link")
    occ = gmsh.model.occ
    rect = occ.addRectangle(-L_LINK / 2, -W_LINK / 2, 0, L_LINK, W_LINK)
    hole = occ.addDisk(0, 0, 0, D_HOLE / 2, D_HOLE / 2)
    occ.cut([(2, rect)], [(2, hole)])
    occ.synchronize()
    f = gmsh.model.mesh.field
    dist = f.add("Distance")
    curves = [c for _, c in gmsh.model.getEntities(1)
              if abs(gmsh.model.occ.getMass(1, c) - math.pi * D_HOLE) < 1e-3]
    f.setNumbers(dist, "CurvesList", curves)
    f.setNumber(dist, "Sampling", 400)
    th = f.add("Threshold")
    f.setNumber(th, "InField", dist)
    f.setNumber(th, "SizeMin", float(os.environ.get("LINK_HMIN", 0.12)))
    f.setNumber(th, "SizeMax", 2.5)
    f.setNumber(th, "DistMin", 0.4)
    f.setNumber(th, "DistMax", 28.0)
    f.setAsBackgroundMesh(th)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromPoints", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 0)
    gmsh.option.setNumber("Mesh.ElementOrder", 2)
    gmsh.option.setNumber("Mesh.SecondOrderLinear", 0)
    gmsh.model.mesh.generate(2)
    tags, xyz, _ = gmsh.model.mesh.getNodes()
    xyz = xyz.reshape(-1, 3)[:, :2]
    idx = np.full(int(tags.max()) + 1, -1)
    idx[tags.astype(int)] = np.arange(len(tags))
    etypes, _, enodes = gmsh.model.mesh.getElements(2)
    tris = idx[np.asarray(enodes[list(etypes).index(9)], int)].reshape(-1, 6)
    gmsh.finalize()
    used = np.unique(tris)
    remap = np.full(len(xyz), -1)
    remap[used] = np.arange(len(used))
    nodes, tris = xyz[used], remap[tris]
    p = nodes[tris[:, :3]]
    e1, e2 = p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]
    area = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]
    flip = area < 0                     # counterclockwise corners
    tris[flip] = tris[flip][:, [0, 2, 1, 5, 4, 3]]
    return nodes, tris


def solve():
    """Mesh, run CalculiX at +F (tension), save the nodal field and summary.
    The load reverses, and the model is linear, so -F is the same field with
    the sign changed."""
    import time
    WORK.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    nodes, tris = mesh_link()
    n = len(nodes)
    x, y = nodes.T
    left = np.where(np.abs(x + L_LINK / 2) < 1e-6)[0]
    right = np.where(np.abs(x - L_LINK / 2) < 1e-6)[0]
    centre = left[np.argmin(np.abs(y[left]))]
    # consistent nodal forces on the right edge: each quadratic edge takes
    # 1/6, 2/3, 1/6 of its share of F
    force = np.zeros(n)
    on_right = np.isin(tris, right)
    for row, mask in zip(tris, on_right):
        for a, b, m in ((0, 1, 3), (1, 2, 4), (2, 0, 5)):
            if mask[a] and mask[b] and mask[m]:
                share = F_LINK * abs(y[row[a]] - y[row[b]]) / W_LINK
                force[row[a]] += share / 6
                force[row[b]] += share / 6
                force[row[m]] += 2 * share / 3

    L = ["*HEADING", "HW 7 Problem 3 link, plane stress (make_link_animation.py)",
         "*NODE, NSET=NALL"]
    L += [f"{k + 1}, {a:.6f}, {b:.6f}, 0.0" for k, (a, b) in enumerate(nodes)]
    L.append("*ELEMENT, TYPE=CPS6, ELSET=EALL")
    L += [f"{e + 1}, " + ", ".join(str(v + 1) for v in row) for e, row in enumerate(tris)]
    L += ["*MATERIAL, NAME=STEEL", "*ELASTIC", f"{E_STEEL}, {NU_STEEL}",
          "*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL", f"{T_LINK}",
          "*BOUNDARY"]
    L += [f"{i + 1}, 1, 1, 0.0" for i in left]
    L += [f"{centre + 1}, 2, 2, 0.0", "*STEP", "*STATIC", "*CLOAD"]
    L += [f"{i + 1}, 1, {force[i]:.6f}" for i in np.where(force != 0)[0]]
    L += ["*NODE FILE", "U, S", "*END STEP"]
    (WORK / "link.inp").write_text("\n".join(L) + "\n")
    t_mesh = time.time() - t0
    proc = subprocess.run(["ccx", "-i", "link"], cwd=WORK, capture_output=True, text=True,
                          env={**os.environ, "OMP_NUM_THREADS": "2"})
    if proc.returncode != 0 or "Job finished" not in proc.stdout:
        print(proc.stdout[-3000:], proc.stderr[-2000:])
        raise RuntimeError("ccx failed")
    t_solve = time.time() - t0 - t_mesh
    s = read_frd_stress(WORK / "link.frd", n)
    np.savez_compressed(FIELD, nodes=nodes, tris=tris[:, :3], tris6=tris, sxx=s[:, 0],
                        syy=s[:, 1], sxy=s[:, 3])
    summarize(nodes, tris, s, force, t_mesh, t_solve)


def read_frd_stress(path, n):
    """Nodal stresses (SXX, SYY, SZZ, SXY, SYZ, SZX) in MPa from the .frd."""
    s = np.full((n, 6), np.nan)
    block = None
    with open(path) as f:
        for line in f:
            if line.startswith(" -4"):
                block = line.split()[1]
            elif line.startswith(" -3"):
                block = None
            elif block == "STRESS" and line.startswith(" -1"):
                nid = int(line[3:13])
                if nid <= n:
                    s[nid - 1] = [float(line[13 + 12 * k:25 + 12 * k]) for k in range(6)]
    assert not np.isnan(s).any(), "missing nodal stresses in the .frd"
    return s


def summarize(nodes, tris, s, force, t_mesh, t_solve):
    x, y = nodes.T
    sxx = s[:, 0]
    r = np.hypot(x, y)
    rim = np.abs(r - D_HOLE / 2) < 1e-3
    peak = float(sxx[rim].max())
    i_peak = np.where(rim)[0][np.argmax(sxx[rim])]
    # the stress across the net section, x = 0, from the hole to the edge,
    # interpolated on the mesh (few nodes fall exactly on x = 0)
    from matplotlib.tri import LinearTriInterpolator, Triangulation
    f = LinearTriInterpolator(Triangulation(x, y, tris[:, :3]), sxx)
    ys = np.linspace(D_HOLE / 2 + 1e-4, W_LINK / 2 - 1e-4, 321)
    ss = np.asarray(f(np.zeros_like(ys), ys).filled(np.nan), float)
    far = np.abs(np.abs(x) - 80) < 1.5
    out = {
        "what": "HW 7 Problem 3 link, CalculiX 2.21 linear static, plane stress CPS6, "
                "thickness 5 mm; see make_link_animation.py for the model.",
        "nodes": int(len(nodes)), "elements_CPS6": int(len(tris)),
        "mesh_s": round(t_mesh, 1), "solve_s": round(t_solve, 1),
        "geometry_mm": {"length": L_LINK, "width": W_LINK, "thickness": T_LINK,
                        "hole_diameter": D_HOLE},
        "material": {"E_MPa": E_STEEL, "nu": NU_STEEL},
        "load_N": F_LINK, "applied_force_check_N": round(float(force.sum()), 3),
        "nominal_net_MPa": round(S_NOM, 2),
        "nominal_gross_MPa": round(F_LINK / (W_LINK * T_LINK), 2),
        "calculix_peak_at_hole_MPa": round(peak, 2),
        "peak_at": {"x_mm": round(float(x[i_peak]), 3), "y_mm": round(float(y[i_peak]), 3)},
        "Kt_net_calculix": round(peak / S_NOM, 3),
        "Kt_net_chart": KT_CHART,
        "far_field_sxx_MPa": round(float(sxx[far].mean()), 2),
        "net_section_mean_MPa": round(float(np.trapezoid(ss, ys) / (ys[-1] - ys[0])), 2),
        "net_section": {"y_mm": [round(float(v), 3) for v in ys[::8]],
                        "sxx_MPa": [round(float(v), 2) for v in ss[::8]]},
    }
    SUMMARY.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY.write_text(json.dumps(out, indent=2) + "\n")
    brief = {k: v for k, v in out.items() if k != "net_section"}
    print(json.dumps(brief, indent=2))


# ----------------------------------------------------------------- animation
FPS = 20
VIEW = (1280, 640)                      # the 3D view; the caption band goes under it
BAND = 80
TENSION, NEUTRAL, COMPRESSION = "#b40426", "#dddddd", "#3b4cc0"   # coolwarm ends
AMBER = np.array(rgb(COLORS["link"]))
PHOTOS = OUT / "photos"

# (start, end, kind, caption). Captions: six words at most, no numbers.
SEGMENTS = [
    (0.0, 5.0, "photo:compactor", "A vibratory plate compactor"),
    (5.0, 11.0, "compactor", "Engine, belt, exciter, base plate"),
    (11.0, 17.5, "shake", "A spinning eccentric shakes the plate"),
    (17.5, 23.0, "link", "The homework's link: pushed, then pulled"),
    (23.0, 31.0, "stress", "CalculiX: stress peaks at the hole"),
    (31.0, 36.0, "photo:fringes", "Real fringes crowd near a hole"),
    (36.0, 43.0, "section", "Across the net section: a peak"),
    (43.0, 48.5, "photo:comet", "Comet: cracks began at rivet holes"),
    (48.5, 54.0, "photo:crank", "Cracked through at the pedal hole"),
]
DURATION = SEGMENTS[-1][1]
FADE = 0.5                              # crossfade into each segment, s

# The photographs: file, credit printed small under the photo (the full source
# is in board-link/photo-sources.md), and an optional crop box in fractions.
PHOTO_CARDS = {
    "compactor": ("photo-plate-compactor.jpg",
                  "Photo: Mr.checker, CC BY-SA 3.0, Wikimedia Commons", None),
    "fringes": ("photo-isochromatics-polariscope.jpg",
                "Photo: Trociny-fotografujo, CC0, Wikimedia Commons",
                (0.20, 0.27, 0.68, 0.56)),
    "comet": ("photo-comet-g-alyp-skin.jpg",
              "Photo: Krelnik, CC BY-SA 3.0, Wikimedia Commons; Science Museum, London",
              None),
    "crank": ("photo-crank-pedal-hole.jpg",
              "Photo: LoKiLeCh, CC BY-SA 3.0, Wikimedia Commons", (0.0, 0.52, 1.0, 1.0)),
}


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def phase(t, t0, t1):
    return ease((t - t0) / (t1 - t0))


def unit(*v):
    v = np.array(v, float)
    return v / np.linalg.norm(v)


def font(size, bold=False):
    from matplotlib import font_manager
    from PIL import ImageFont
    name = "DejaVu Sans:bold" if bold else "DejaVu Sans"
    return ImageFont.truetype(font_manager.findfont(name), size)


def caption(img, text, k=1.0):
    """The picture with a plain caption band under it."""
    from PIL import Image, ImageDraw
    w, h = img.size
    strip = int(BAND * k)
    out = Image.new("RGB", (w, h + strip), "#f3f4f6")
    out.paste(img, (0, 0))
    d = ImageDraw.Draw(out)
    size = int(30 * k)
    while d.textlength(text, font=font(size)) > w - 60 * k:
        size -= 1
    d.text((w / 2, h + strip / 2), text, fill=INK, font=font(size), anchor="mm")
    return out


def photo_card(key, size=VIEW, k=1.0):
    """A photograph fitted into the view on white, its credit under it in
    small 50% gray type."""
    from PIL import Image, ImageDraw
    name, credit, crop = PHOTO_CARDS[key]
    im = Image.open(PHOTOS / name).convert("RGB")
    if crop:
        w, h = im.size
        im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    W, H = size
    cred_h = int(30 * k)
    box_w, box_h = W - int(40 * k), H - cred_h - int(16 * k)
    s = min(box_w / im.width, box_h / im.height)
    im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    card = Image.new("RGB", (W, H), "white")
    x0, y0 = (W - im.width) // 2, int(10 * k)
    card.paste(im, (x0, y0))
    d = ImageDraw.Draw(card)
    d.text((x0 + im.width, y0 + im.height + int(6 * k)), credit, fill="#808080",
           font=font(int(17 * k)), anchor="ra")
    return card


def to_mesh(solid, tol=0.5, ang=0.15):
    import pyvista as pv
    v, tri = solid.tessellate(tol, ang)
    pts = np.array([q.toTuple() for q in v])
    faces = np.hstack([np.full((len(tri), 1), 3), np.array(tri)]).ravel()
    mesh = pv.PolyData(pts, faces).clean()
    edges = mesh.extract_feature_edges(feature_angle=35, boundary_edges=False,
                                       non_manifold_edges=False, manifold_edges=False)
    return mesh.compute_normals(split_vertices=True, feature_angle=35), edges


def project(pl, p):
    pl.renderer.SetWorldPoint(*p, 1.0)
    pl.renderer.WorldToDisplay()
    x, y, _ = pl.renderer.GetDisplayPoint()
    return x, pl.window_size[1] - y


def callout(img, pl, p, dx, dy, text, color=INK, k=1.0, anchor=None, size=23):
    """A label offset (dx, dy) px from 3D point p, with a leader line and a
    white halo so it reads over the parts."""
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    x, y = project(pl, p)
    dx, dy = dx * k, dy * k
    d.line([(x, y), (x + dx, y + dy)], fill=color, width=max(2, round(3 * k)))
    if anchor is None:
        anchor = ("r" if dx < 0 else "l") + "m"
        pos = (x + dx + (-8 if dx < 0 else 8) * k, y + dy)
    else:
        pos = (x + dx, y + dy + (-6 if dy < 0 else 6) * k)
    d.text(pos, text, fill=color, font=font(round(size * k)), anchor=anchor,
           stroke_width=round(4 * k), stroke_fill="white")


def text_at(img, pl, p, text, color=INK, k=1.0, anchor="mm", size=23, dy=0):
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    x, y = project(pl, p)
    d.text((x, y + dy * k), text, fill=color, font=font(round(size * k)), anchor=anchor,
           stroke_width=round(4 * k), stroke_fill="white")


# -- the stress field on the link ---------------------------------------------
class Field:
    """CalculiX's sxx at +F, interpolated linearly on the plane-stress mesh at
    any (x, y) of the link."""

    def __init__(self):
        from matplotlib.tri import LinearTriInterpolator, Triangulation
        z = np.load(FIELD)
        self.tri = Triangulation(z["nodes"][:, 0], z["nodes"][:, 1], z["tris"])
        self.f = LinearTriInterpolator(self.tri, z["sxx"])
        self.nodes, self.sxx = z["nodes"], z["sxx"]

    def __call__(self, xy):
        v = self.f(xy[:, 0], xy[:, 1])
        out = np.asarray(v.filled(np.nan), float)
        bad = np.isnan(out)
        if bad.any():                    # points a hair outside the mesh
            from scipy.spatial import cKDTree
            tree = cKDTree(self.nodes)
            _, i = tree.query(xy[bad])
            out[bad] = self.sxx[i]
        return out


def cmap(u):
    """coolwarm at u in [-1, 1]."""
    import matplotlib
    c = matplotlib.colormaps["coolwarm"]((np.clip(u, -1, 1) + 1) / 2)[..., :3]
    return c


def colorbar(img, k=1.0, x0=None, label="stress ÷ nominal F/A_net"):
    """A vertical color bar in multiples of the nominal net-section stress."""
    from PIL import Image, ImageDraw
    w, h = img.size
    bw, bh = int(26 * k), int(300 * k)
    x0 = int(w - 150 * k) if x0 is None else x0
    y0 = int((h - bh) / 2)
    u = np.linspace(1, -1, bh)[:, None]
    bar = (cmap(np.repeat(u, bw, axis=1)) * 255).astype(np.uint8)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([x0 - 128 * k, y0 - 44 * k, x0 + bw + 70 * k, y0 + bh + 34 * k],
                        radius=10 * k, fill=(255, 255, 255, 225))
    img.paste(Image.fromarray(bar), (x0, y0))
    d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x0 + bw, y0 + bh], outline=INK, width=max(1, round(1.5 * k)))
    vmax = COLOR_LIMIT
    for v in (vmax, 1.0, 0, -1.0, -vmax):
        yy = y0 + (1 - (v / vmax + 1) / 2) * bh
        d.line([(x0 + bw, yy), (x0 + bw + 6 * k, yy)], fill=INK, width=max(1, round(2 * k)))
        txt = (f"{v:+.1f}" if v % 1 else f"{v:+.0f}") if v else "0"
        d.text((x0 + bw + 10 * k, yy), txt, fill=INK, font=font(round(19 * k)), anchor="lm")
    d.text((x0 + bw / 2, y0 - 14 * k), label, fill=INK, font=font(round(18 * k)),
           anchor="ms")
    d.text((x0 + bw / 2, y0 + bh + 12 * k), "tension red, compression blue", fill="#4b5563",
           font=font(round(15 * k)), anchor="ma")


COLOR_LIMIT = 2.5                       # multiples of the nominal net-section stress


# -- the scene ----------------------------------------------------------------
LINK_AT = np.array([60.0, 0.0, 420.0])  # where the link appears, above the machine


def link_transform(scale=1.0):
    m = np.eye(4)
    m[:3, :3] *= scale
    m[:3, 3] = LINK_AT
    return m


def build_scene(size):
    import pyvista as pv
    pl = pv.Plotter(off_screen=True, window_size=size)
    pl.set_background("white")
    pl.enable_depth_peeling(number_of_peels=6)
    pl.enable_anti_aliasing("ssaa")
    parts = []
    for name, solid, group in compactor():
        mesh, edges = to_mesh(solid, 0.6, 0.2)
        a = [pl.add_mesh(mesh, color=COLORS[group], smooth_shading=True, specular=0.3,
                         specular_power=20, render=False)]
        if edges.n_points:
            a.append(pl.add_mesh(edges, color=INK, line_width=1.0, render=False))
        parts.append((name, group, a))
    # the link: its surface built from CalculiX's own mesh when there is one,
    # so every vertex carries a computed stress, with per-vertex colors
    if FIELD.exists():
        lmesh = fe_surface()
        hmesh = half_surface(lmesh)
    else:
        lmesh, _ = to_mesh(link(), 0.04, 0.05)
        hmesh, _ = to_mesh(link().cut(box(0, L_LINK, -W_LINK, W_LINK, -T_LINK, T_LINK)),
                           0.04, 0.05)
    # the meshes are split at their sharp edges, so those are boundary edges now
    ledges, hedges = (m.extract_feature_edges(feature_angle=35, boundary_edges=True,
                                              non_manifold_edges=False,
                                              manifold_edges=False) for m in (lmesh, hmesh))
    for m in (lmesh, hmesh):
        m.point_data["rgb"] = np.tile((AMBER * 255).astype(np.uint8), (m.n_points, 1))
    # extra ambient light so the hole's bore, which faces away from the
    # lights, still shows its color
    la = pl.add_mesh(lmesh, scalars="rgb", rgb=True, smooth_shading=True, specular=0.25,
                     specular_power=20, ambient=0.35, diffuse=0.75, render=False)
    le = pl.add_mesh(ledges, color=INK, line_width=1.4, render=False)
    ha = pl.add_mesh(hmesh, scalars="rgb", rgb=True, smooth_shading=True, specular=0.25,
                     specular_power=20, ambient=0.35, diffuse=0.75, render=False)
    he = pl.add_mesh(hedges, color=INK, line_width=1.4, render=False)
    # force arrows on the link's ends (scaled in draw)
    arrows = [pl.add_mesh(pv.Arrow(start=(0, 0, 0), direction=(1, 0, 0), scale=1.0,
                                   tip_length=0.3, tip_radius=0.11, shaft_radius=0.045),
                          color="#1d4ed8", render=False) for _ in range(2)]
    # the eccentric's force arrow
    farrow = pl.add_mesh(pv.Arrow(start=(0, 0, 0), direction=(1, 0, 0), scale=1.0,
                                  tip_length=0.25, tip_radius=0.1, shaft_radius=0.04),
                         color="#b91c1c", render=False)
    scene = dict(pl=pl, parts=parts, link=(la, le, lmesh), half=(ha, he, hmesh),
                 arrows=arrows, farrow=farrow, fence=None, field=None)
    try:
        scene["field"] = Field()
        scene["lval"] = scene["field"](lmesh.points[:, :2]) / S_NOM
        scene["hval"] = scene["field"](hmesh.points[:, :2]) / S_NOM
        scene["fence"] = build_fence(pl, scene["field"])
    except FileNotFoundError:
        print("no CalculiX field yet: run --solve first; stress frames stay amber")
    return scene


FENCE_SCALE = 7.0                       # mm of height per multiple of nominal


def fe_surface():
    """The link's closed surface from the plane-stress mesh: each six-node
    triangle split into four on the top and bottom faces, and walls up the
    outer edges and the hole's bore."""
    import pyvista as pv
    z = np.load(FIELD)
    xy, t6 = z["nodes"], z["tris6"]
    sub = np.vstack([t6[:, [0, 3, 5]], t6[:, [3, 1, 4]], t6[:, [5, 4, 2]],
                     t6[:, [3, 4, 5]]])
    n = len(xy)
    h = T_LINK / 2
    pts = np.vstack([np.c_[xy, np.full(n, h)], np.c_[xy, np.full(n, -h)]])
    e = np.vstack([sub[:, [0, 1]], sub[:, [1, 2]], sub[:, [2, 0]]])
    _, inv, cnt = np.unique(np.sort(e, axis=1), axis=0, return_inverse=True,
                            return_counts=True)
    b = e[cnt[inv.ravel()] == 1]
    tri = np.vstack([sub, sub[:, [0, 2, 1]] + n,
                     np.c_[b[:, 1], b[:, 0], b[:, 0] + n],
                     np.c_[b[:, 1], b[:, 0] + n, b[:, 1] + n]])
    faces = np.hstack([np.full((len(tri), 1), 3), tri]).ravel()
    mesh = pv.PolyData(pts, faces).clean()
    return mesh.compute_normals(split_vertices=True, feature_angle=35,
                                auto_orient_normals=True)


def half_surface(full):
    """The half of the link at x <= 0, with the cut face at x = 0 capped by a
    fine strip so the cut shows the stress across the net section."""
    import pyvista as pv
    half = full.clip(normal=(1, 0, 0), origin=(0, 0, 0), invert=True)
    half = half.extract_surface(algorithm="dataset_surface").triangulate()
    caps = []
    for sgn in (1, -1):
        yy = np.linspace(D_HOLE / 2, W_LINK / 2, 161) * sgn
        zz = np.linspace(-T_LINK / 2, T_LINK / 2, 5)
        Y, Zg = np.meshgrid(yy, zz, indexing="ij")
        grid = pv.StructuredGrid(np.zeros_like(Y)[..., None], Y[..., None], Zg[..., None])
        caps.append(grid.extract_surface(algorithm="dataset_surface").triangulate())
    out = half
    for c in caps:
        out = out.merge(c)
    out = out.extract_surface(algorithm="dataset_surface").triangulate()
    return out.compute_normals(split_vertices=True, feature_angle=35)


def build_fence(pl, field):
    """The stress across the net section (x = 0), drawn as a surface standing
    up from the link's top face, height proportional to sxx / nominal, colored
    the same way, plus the nominal line at height 1."""
    import pyvista as pv
    acts = []
    for s in (1, -1):
        yy = np.linspace(D_HOLE / 2, W_LINK / 2, 140) * s
        v = field(np.c_[np.zeros_like(yy), yy]) / S_NOM
        top = T_LINK / 2
        pts = np.vstack([np.c_[np.zeros_like(yy), yy, np.full_like(yy, top)],
                         np.c_[np.zeros_like(yy), yy, top + FENCE_SCALE * v]])
        n = len(yy)
        faces = []
        for i in range(n - 1):
            faces += [4, i, i + 1, n + i + 1, n + i]
        surf = pv.PolyData(pts, faces=np.array(faces))
        surf.point_data["rgb"] = (cmap(np.r_[v, v] / COLOR_LIMIT) * 255).astype(np.uint8)
        acts.append(pl.add_mesh(surf, scalars="rgb", rgb=True, opacity=0.92,
                                render=False))
        curve = pv.lines_from_points(pts[n:])
        acts.append(pl.add_mesh(curve, color=TENSION, line_width=5, render=False))
        nominal = pv.Line((0, s * D_HOLE / 2, top + FENCE_SCALE),
                          (0, s * W_LINK / 2, top + FENCE_SCALE))
        acts.append(pl.add_mesh(nominal, color="#4b5563", line_width=4, render=False))
    for a in acts:
        a.visibility = False
    return acts


# -- timing -------------------------------------------------------------------
OMEGA_SHAKE = 2 * math.pi * 1.25        # the eccentric, slowed down for the eye
OMEGA_LOAD = 2 * math.pi * 0.5          # one push-pull cycle every 2 s
SHAKE_AMP = 9.0                         # mm, exaggerated


def segment(t):
    for seg in SEGMENTS:
        if seg[0] <= t < seg[1]:
            return seg
    return SEGMENTS[-1]


CAMERAS = {
    # (position, focus, view-up)
    "compactor": (np.array([-60.0, 0.0, 290.0]) + 1800 * unit(0.62, -1.0, 0.40),
                  np.array([-60.0, 0.0, 290.0])),
    "shake": (np.array([70.0, 0.0, 170.0]) + 1050 * unit(0.14, -1.0, 0.20),
              np.array([70.0, 0.0, 170.0])),
    "link": (LINK_AT + 330 * unit(0.15, -0.55, 1.0), LINK_AT),
    "stress": (LINK_AT + np.array([8.0, 0, 0]) + 105 * unit(0.10, -0.38, 1.0),
               LINK_AT + np.array([8.0, 0, 0])),
    "stress-close": (LINK_AT + np.array([3.0, 0, 0]) + 62 * unit(0.10, -0.38, 1.0),
                     LINK_AT + np.array([3.0, 0, 0])),
    "section": (LINK_AT + 95 * unit(0.80, -0.62, 0.55), LINK_AT + np.array([0, 0, 6.0])),
}


def lerp_cam(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def camera(t, kind, t0, t1):
    if kind == "compactor":
        # a slow orbit, a quarter of the way round toward the belt side
        base_pos, foc = CAMERAS["compactor"]
        ang = math.radians(-14 * phase(t, t0, t1))
        c, s = math.cos(ang), math.sin(ang)
        d = base_pos - foc
        pos = foc + np.array([c * d[0] - s * d[1], s * d[0] + c * d[1], d[2]])
        return pos, foc
    if kind == "shake":
        return lerp_cam(CAMERAS["compactor"], CAMERAS["shake"], phase(t, t0, t0 + 2.0))
    if kind == "link":
        return CAMERAS["link"]
    if kind == "stress":
        cam = lerp_cam(CAMERAS["link"], CAMERAS["stress"], phase(t, t0 + 1.5, t0 + 4.5))
        return lerp_cam(cam, CAMERAS["stress-close"], phase(t, t0 + 5.0, t0 + 7.0))
    if kind == "section":
        return lerp_cam(CAMERAS["stress-close"], CAMERAS["section"], phase(t, t0, t0 + 2.5))
    raise ValueError(kind)


def load_factor(t, t0):
    """F / F_max on the link: a sine, starting at zero."""
    return math.sin(OMEGA_LOAD * (t - t0))


def set_link_colors(scene, mesh, val, u, lf):
    """Blend from amber (u = 0) to the stress colors at load factor lf."""
    if val is None:
        return
    c = cmap(val * lf / COLOR_LIMIT)
    rgbv = (AMBER[None, :] * (1 - u) + c * u)
    mesh.point_data["rgb"] = (np.clip(rgbv, 0, 1) * 255).astype(np.uint8)


def render_3d(scene, t, kind, t0, t1, k=1.0):
    """One 3D frame (PIL image, no caption band)."""
    from PIL import Image
    pl = scene["pl"]
    show_machine = kind in ("compactor", "shake")
    theta = OMEGA_SHAKE * (t - 11.0) if kind == "shake" else 0.0
    # the weight's centre sits at (-sin, cos) of theta in (x, z) about the
    # shaft, and the plate follows the vertical part of its pull
    bounce = SHAKE_AMP * math.cos(theta) * phase(t, 11.0, 12.0) if kind == "shake" else 0.0
    ex, _, ez = EXC
    for name, group, acts in scene["parts"]:
        alpha = 1.0
        if group == "belt guard" and kind == "shake":
            alpha = 1 - phase(t, 11.0, 12.2)
        if group == "exciter housing" and kind == "shake":
            alpha = 1 - 0.75 * phase(t, 11.6, 12.8)
        for a in acts:
            a.visibility = show_machine and alpha > 0.02
            a.prop.opacity = alpha
            off = np.array([0, 0, bounce]) if group in LOWER else np.zeros(3)
            if group == "eccentric":
                # turn about the shaft axis (y) through the shaft centre
                c, s = math.cos(theta), math.sin(theta)
                m = np.eye(4)
                m[:3, :3] = [[c, 0, -s], [0, 1, 0], [s, 0, c]]
                p = np.array([ex, 0, ez])
                m[:3, 3] = p - m[:3, :3] @ p + off
                a.user_matrix = m
            else:
                a.position = off
    fa = scene["farrow"]
    fa.visibility = kind == "shake" and t > 12.4
    if fa.visibility:
        # the force on the shaft points at the eccentric weight's centre
        direction = np.array([-math.sin(theta), 0, math.cos(theta)])
        L = 165.0
        m = np.eye(4)
        xaxis = direction
        zaxis = np.array([0, 1.0, 0])
        yaxis = np.cross(zaxis, xaxis)
        m[:3, 0], m[:3, 1], m[:3, 2] = xaxis * L, yaxis * L, zaxis * L
        m[:3, 3] = np.array([ex, -192.0, ez + bounce])
        fa.user_matrix = m
    # the link
    la, le, lmesh = scene["link"]
    ha, he, hmesh = scene["half"]
    show_link = kind in ("link", "stress")
    show_half = kind == "section"
    for a in (la, le):
        a.visibility = show_link
        a.user_matrix = link_transform()
    for a in (ha, he):
        a.visibility = show_half
        a.user_matrix = link_transform()
    lf = load_factor(t, 17.5) if kind in ("link", "stress") else 1.0
    if kind == "link":
        set_link_colors(scene, lmesh, scene.get("lval"), 0.0, lf)
    elif kind == "stress":
        set_link_colors(scene, lmesh, scene.get("lval"), phase(t, t0, t0 + 1.5), lf)
    elif kind == "section":
        set_link_colors(scene, hmesh, scene.get("hval"), 1.0, 1.0)
    for i, (a, s) in enumerate(zip(scene["arrows"], (1, -1))):
        a.visibility = kind in ("link", "stress")
        if a.visibility:
            # tension: the arrows point away from the hole; compression: toward
            length = 46.0 * abs(lf) + 1e-3
            d = np.array([s * (1 if lf >= 0 else -1), 0, 0.0])
            start = np.array([s * (L_LINK / 2 + (4 if lf >= 0 else 4 + length)), 0, 0])
            m = np.eye(4)
            yaxis = np.array([0, 1.0, 0])
            zaxis = np.cross(d, yaxis)
            m[:3, 0], m[:3, 1], m[:3, 2] = d * length, yaxis * 14, zaxis * 14
            m[:3, 3] = LINK_AT + start
            a.user_matrix = m
    if scene["fence"]:
        for a in scene["fence"]:
            a.visibility = kind == "section" and t > t0 + 1.8
            a.prop.opacity = 0.92 * phase(t, t0 + 1.8, t0 + 2.8) if a.visibility else 0
            a.user_matrix = link_transform()
    pos, foc = camera(t, kind, t0, t1)
    pl.camera_position = [tuple(pos), tuple(foc), (0, 0, 1)]
    pl.reset_camera_clipping_range()
    pl.render()
    img = Image.fromarray(pl.screenshot(return_img=True))
    annotate(img, scene, t, kind, t0, t1, lf, k)
    return img


PART_LABELS = [
    ((-112.0, 25.0, 282.0), -170, -40, "engine"),
    ((40.0, 240.0, 150.0), 120, -110, "belt guard"),
    ((215.0, -150.0, 150.0), 120, -70, "exciter"),
    ((260.0, -210.0, 30.0), 110, 40, "base plate"),
    ((-25.0, -125.0, 30.0), -40, 85, "rubber mount"),
    ((-600.0, -172.0, 650.0), -90, -10, "handle"),
]


def annotate(img, scene, t, kind, t0, t1, lf, k):
    pl = scene["pl"]
    if kind == "compactor" and t < t1 - 0.6:
        for p, dx, dy, name in PART_LABELS:
            callout(img, pl, np.array(p), dx, dy, name, INK, k)
    if kind == "shake" and t > 12.4:
        ex, _, ez = EXC
        callout(img, pl, np.array([ex + 40, -160.0, ez + 75]), 90, -120,
                "eccentric weight", "#b91c1c", k)
        callout(img, pl, np.array([-112.0, -40.0, 282.0]), -60, -70,
                "engine side: stays put", INK, k)
    if kind in ("link", "stress"):
        word = "pull" if lf >= 0 else "push"
        for s in (1, -1):
            text_at(img, pl, LINK_AT + np.array([s * (L_LINK / 2 + 40), 0, 0]),
                    word, "#1d4ed8", k, anchor="mm", size=26, dy=-34)
        if kind == "link":
            callout(img, pl, LINK_AT + np.array([0, D_HOLE / 2, T_LINK / 2]), 40, -110,
                    "8 mm hole", INK, k)
            callout(img, pl, LINK_AT + np.array([-80, -W_LINK / 2, T_LINK / 2]), -20, 110,
                    "40 mm wide, 5 mm thick", INK, k, anchor="ma")
    if kind == "stress" and t > t0 + 1.5 and scene.get("lval") is not None:
        colorbar(img, k)
        if t > t0 + 4.0:
            callout(img, pl, LINK_AT + np.array([0, D_HOLE / 2, T_LINK / 2]), -70, -95,
                    "hole edge", INK, k, anchor="ms")
            callout(img, pl, LINK_AT + np.array([0, -D_HOLE / 2, T_LINK / 2]), 70, 95,
                    "hole edge", INK, k, anchor="ma")
    if kind == "section" and scene.get("hval") is not None:
        colorbar(img, k, x0=int(img.size[0] - 150 * k))
        if t > t0 + 2.8:
            top = T_LINK / 2
            peak = scene["field"](np.array([[0.0, D_HOLE / 2]]))[0] / S_NOM
            callout(img, pl, LINK_AT + np.array([0, D_HOLE / 2, top + FENCE_SCALE * peak]),
                    -60, -70, "peak at the hole edge", TENSION, k, anchor="ms")
            callout(img, pl, LINK_AT + np.array([0, -W_LINK / 2 + 3, top + FENCE_SCALE]),
                    -40, 90, "nominal F/A_net", "#4b5563", k, anchor="ma")


def frame(scene, t, k=1.0):
    """The full frame at time t: 3D view or photo card, caption band under it,
    crossfaded from the previous segment's last frame."""
    t0, t1, kind, text = segment(t)
    img = draw_segment(scene, t, kind, t0, t1, k)
    i = [s[0] for s in SEGMENTS].index(t0)
    if i > 0 and t < t0 + FADE:
        p0, p1, pkind, _ = SEGMENTS[i - 1]
        prev = draw_segment(scene, p1 - 1e-3, pkind, p0, p1, k)
        from PIL import Image
        img = Image.blend(prev, img, ease((t - t0) / FADE))
    return caption(img, text, k)


_PHOTO_CACHE = {}


def draw_segment(scene, t, kind, t0, t1, k):
    if kind.startswith("photo:"):
        key = (kind, k)
        if key not in _PHOTO_CACHE:
            _PHOTO_CACHE[key] = photo_card(kind.split(":")[1],
                                           (int(VIEW[0] * k), int(VIEW[1] * k)), k)
        return _PHOTO_CACHE[key].copy()
    return render_3d(scene, t, kind, t0, t1, k)


def render(preview=None):
    import imageio.v2 as imageio
    import imageio_ffmpeg
    if preview:
        scene = build_scene(VIEW)
        d = Path("/tmp/link-preview")
        d.mkdir(exist_ok=True)
        import time
        t_start = time.time()
        for t in preview:
            frame(scene, t).save(d / f"preview-{t:05.2f}.png")
        print(f"{(time.time() - t_start) / len(preview):.2f} s per frame")
        return
    OUT.mkdir(parents=True, exist_ok=True)
    # stills without the caption band: the caption belongs in the page text
    scene = build_scene((1600, 800))
    stills = {"compactor-model.png": 8.0, "compactor-eccentric.png": 15.2,
              "link-stress.png": 30.0, "link-net-section.png": 42.5}
    for name, t in stills.items():
        t0, t1, kind, _ = segment(t)
        render_3d(scene, t, kind, t0, t1, 1.25).save(OUT / name)
    scene["pl"].close()

    scene = build_scene(VIEW)
    mp4 = OUT / "link-animation.mp4"
    n = int(round(DURATION * FPS))
    writer = imageio.get_writer(mp4, fps=FPS, codec="libx264", quality=7,
                                pixelformat="yuv420p", macro_block_size=8)
    for i in range(n):
        writer.append_data(np.asarray(frame(scene, i / FPS)))
    writer.close()
    scene["pl"].close()

    gif = OUT / "link-animation.gif"
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    for width, fps, colors in ((1280, 10, 128), (1280, 8, 96), (960, 10, 112),
                               (800, 10, 96)):
        vf = (f"fps={fps},scale={width}:-1:flags=lanczos,split[a][b];"
              f"[a]palettegen=max_colors={colors}:stats_mode=diff[p];"
              "[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle")
        os.system(f'"{ff}" -y -loglevel error -i "{mp4}" -vf "{vf}" -loop 0 "{gif}"')
        if gif.stat().st_size <= 9e6:
            print(f"gif: {width} px wide, {fps} fps, {colors} colors")
            break
    for p in [mp4, gif] + [OUT / s for s in stills]:
        print(f"wrote {p.name}  {p.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    if "--step" in sys.argv:
        write_step()
    elif "--solve" in sys.argv:
        solve()
    elif "--preview" in sys.argv:
        render([float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")])
    else:
        render()
    # cadquery 2.8 can segfault tearing down Assembly objects at exit
    sys.stdout.flush()
    os._exit(0)
