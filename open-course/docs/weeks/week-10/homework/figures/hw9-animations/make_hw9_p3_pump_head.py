#!/usr/bin/env python3
"""HW 9 Problem 3 clip: the high-pressure cylinder of a pressure-washer pump,
cut open and colored by the Lamé tangential stress, with the shapes of the
tangential and radial stress drawn across the wall.

    xvfb-run -a python make_hw9_p3_pump_head.py                  # the MP4 and poster
    xvfb-run -a python make_hw9_p3_pump_head.py --preview 4,15,26,38

Needs cadquery, pyvista, matplotlib, pillow and imageio-ffmpeg; PyVista renders
off screen, which on a Linux runner needs a virtual display (xvfb-run). Units
are millimetres. Built from the Lecture 28 Friday preview
(canvas-weekly/friday-previews/week10/make_l28_hydraulic_cylinder.py) and the
shared helpers in scripts/friday_preview/anim_kit.py.

The machine is illustrative, not a particular model. The cylinder section uses
the problem's radii (r_i = 10 mm, r_o = 20 mm) and the Lamé shapes from Shigley
Eq. (3-50), Section 3-14, p. 139, but the clip shows only shapes: no stress
value, no ratio to the pressure, no critical point and no thin-wall comparison
appear anywhere, because those are the graded answers. The color bar is drawn
here without ticks for the same reason.

What it shows, in order:

1. washer (0 to 9 s): an electric pressure washer on wheels, labeled motor,
   pump head, hose and wand;
2. pump (9 to 20 s): the pump head turns see-through, one plunger cylinder
   lifts out, labeled plunger, cylinder and high-pressure water; the plunger
   strokes and the water in the bore darkens as it is pressurized;
3. cut (20 to 30 s): a short length of that cylinder with a quarter cut away,
   r_i, r_o and the bore pressure labeled with the givens, colored by the
   tangential stress on a bar with no numbers (more tension at the top);
4. curves (30 to 41 s): the tangential stress (red) and the radial stress
   (blue) drawn across the wall on the cut face, from bore to outside.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts" / "friday_preview"))
import anim_kit as ak  # noqa: E402

HERE = Path(__file__).resolve().parent
NAME = "hw9-p3-pump-head"

# ------------------------------------------------------------ the machine
ZC = 260.0                         # motor and pump axis height
SLEEVE_R = 42.0                    # plunger cylinders sit on this radius
SLEEVE_X = (160.0, 230.0)
RI, RO = 10.0, 20.0                # the problem's cylinder
PLUNGER_L = 110.0
EXPLODE = np.array([40.0, 0.0, 190.0])
WATER = "#1d4ed8"


def sleeve_center(a_deg):
    a = math.radians(a_deg)
    return 0.0, SLEEVE_R * math.cos(a), ZC + SLEEVE_R * math.sin(a)


def machine_parts():
    import cadquery as cq
    V = cq.Vector

    def cyl(r, h, p, d):
        return cq.Solid.makeCylinder(r, h, V(*p), V(*d))

    def box(x0, x1, y0, y1, z0, z1):
        return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))

    chassis = box(-250, 180, -150, 150, 90, 150).fuse(box(120, 170, -60, 60, 0, 90))
    wheels = cyl(85, 40, (-200, 150, 85), (0, 1, 0)).fuse(cyl(85, 40, (-200, -190, 85),
                                                                (0, 1, 0)))
    hubs = cyl(35, 46, (-200, 147, 85), (0, 1, 0)).fuse(cyl(35, 46, (-200, -193, 85),
                                                              (0, 1, 0)))
    handle = (cyl(14, 620, (-240, 120, 140), (0, 0, 1))
              .fuse(cyl(14, 620, (-240, -120, 140), (0, 0, 1)))
              .fuse(cyl(16, 268, (-240, -134, 760), (0, 1, 0))))
    motor = cyl(95, 280, (-170, 0, ZC), (1, 0, 0)).fuse(cyl(88, 32, (-202, 0, ZC), (1, 0, 0)))
    for x in np.linspace(-140, 70, 8):
        motor = motor.fuse(cyl(101, 7, (x, 0, ZC), (1, 0, 0)))
    motor = motor.fuse(box(-120, 60, -40, 40, ZC - 140, ZC - 80))   # the mount
    crank = cyl(84, 40, (110, 0, ZC), (1, 0, 0))
    head = box(150, 240, -80, 80, ZC - 80, ZC + 80)
    for a in (90, 210, 330):
        _, y, z = sleeve_center(a)
        head = head.cut(cyl(RO + 0.6, 100, (140, y, z), (1, 0, 0)))
    head = head.fuse(cyl(13, 36, (240, 0, ZC - 45), (1, 0, 0)))          # outlet
    head = head.fuse(cyl(16, 30, (195, -80, ZC - 40), (0, -1, 0)))       # inlet
    sleeves, top_sleeve = None, None
    for a in (90, 210, 330):
        _, y, z = sleeve_center(a)
        s = cyl(RO, SLEEVE_X[1] - SLEEVE_X[0], (SLEEVE_X[0], y, z), (1, 0, 0)).cut(
            cyl(RI, 200, (SLEEVE_X[0] - 50, y, z), (1, 0, 0)))
        if a == 90:
            top_sleeve = s
        else:
            sleeves = s if sleeves is None else sleeves.fuse(s)
    _, y, z = sleeve_center(90)
    plunger = cyl(RI - 0.5, PLUNGER_L, (0, y, z), (1, 0, 0))
    gun = (box(-190, -60, -360, -300, 10, 50)
           .fuse(box(-170, -140, -348, -312, -2, 12))
           .fuse(cyl(9, 560, (-60, -330, 32), (1, 0, 0)))
           .fuse(cyl(14, 40, (500, -330, 32), (1, 0, 0))))
    return dict(chassis=chassis, wheels=wheels, hubs=hubs, handle=handle, motor=motor,
                crank=crank, head=head, sleeves=sleeves, top_sleeve=top_sleeve,
                plunger=plunger, wand=gun)


COLORS = dict(chassis="#f2c230", wheels="#1f2937", hubs="#9ca3af", handle="#374151",
              motor="#4b5563", crank="#b8bec6", head="#c9a227", sleeves="#9aa3ad",
              top_sleeve="#9aa3ad", plunger="#f1f1ec", wand="#1f2937", hose="#111827")


def hose_mesh():
    import pyvista as pv
    pts = np.array([(276, 0, ZC - 45), (330, 0, ZC - 50), (370, -40, 140), (360, -170, 30),
                    (240, -250, 14), (60, -230, 14), (-120, -250, 14), (-260, -290, 20),
                    (-240, -330, 30), (-195, -330, 30)], float)
    return pv.Spline(pts, 200).tube(radius=7, n_sides=16)


# ------------------------------------------------------- the stress section
SEC_Z = (-30.0, 30.0)
CUT0, CUT1 = 0.0, math.pi / 2
VMAX = 2.0
S = 9.0                            # mm of curve height per multiple of the pressure
FACE_X = 0.35                      # curves sit just in front of the cut face x = 0


def sigma_t(r):
    """Lamé tangential stress over the bore pressure, Shigley Eq. (3-50)."""
    return RI ** 2 / (RO ** 2 - RI ** 2) * (1 + RO ** 2 / r ** 2)


def sigma_r(r):
    return RI ** 2 / (RO ** 2 - RI ** 2) * (1 - RO ** 2 / r ** 2)


def annulus_section(th0, th1, nr=30, nt=120, nz=12):
    import pyvista as pv
    r = np.linspace(RI, RO, nr)
    th = np.linspace(th0, th1, nt)
    z = np.linspace(*SEC_Z, nz)
    pieces = []

    def grid(X, Y, Z, R):
        g = pv.StructuredGrid(X, Y, Z)
        g.point_data["val"] = sigma_t(R.ravel(order="F"))
        return g.extract_surface(algorithm="dataset_surface").triangulate()

    for rr in (RI, RO):
        T, Z = np.meshgrid(th, z, indexing="ij")
        R = np.full_like(T, rr)
        pieces.append(grid(R * np.cos(T), R * np.sin(T), Z, R))
    for zz in SEC_Z:
        R, T = np.meshgrid(r, th, indexing="ij")
        pieces.append(grid(R * np.cos(T), R * np.sin(T), np.full_like(R, zz), R))
    for tt in (th0, th1):
        R, Z = np.meshgrid(r, z, indexing="ij")
        pieces.append(grid(R * math.cos(tt), R * math.sin(tt), Z, R))
    out = pieces[0]
    for p in pieces[1:]:
        out = out.merge(p)
    return out.compute_normals(split_vertices=True, feature_angle=30)


def outline(th0, th1):
    import pyvista as pv
    lines = []
    th = np.linspace(th0, th1, 120)
    for zz in SEC_Z:
        for rr in (RI, RO):
            lines.append(pv.lines_from_points(np.c_[rr * np.cos(th), rr * np.sin(th),
                                                    np.full_like(th, zz)]))
    for tt in (th0, th1):
        for rr in (RI, RO):
            lines.append(pv.Line((rr * math.cos(tt), rr * math.sin(tt), SEC_Z[0]),
                                 (rr * math.cos(tt), rr * math.sin(tt), SEC_Z[1])))
        for zz in SEC_Z:
            lines.append(pv.Line((RI * math.cos(tt), RI * math.sin(tt), zz),
                                 (RO * math.cos(tt), RO * math.sin(tt), zz)))
    out = lines[0]
    for ln in lines[1:]:
        out = out.merge(ln)
    return out


def colors(val, u, light=0.0):
    """Steel gray at u = 0, the stress colors at u = 1; light pales them."""
    steel = np.array(ak.rgb("#9aa3ad"))
    c = ak.cmap(val / VMAX)
    c = steel * (1 - u) + c * u
    c = c * (1 - light) + light
    return (np.clip(c, 0, 1) * 255).astype(np.uint8)


def curve_pieces(fn):
    """A stress curve on the cut face (plane x = 0, r along y, stress along z)
    and the band between it and the zero line."""
    import pyvista as pv
    r = np.linspace(RI, RO, 80)
    v = S * fn(r)
    top = np.c_[np.full_like(r, FACE_X), r, v]
    base = np.c_[np.full_like(r, FACE_X * 0.5), r, np.zeros_like(r)]
    n = len(r)
    faces = []
    for i in range(n - 1):
        faces += [4, i, i + 1, n + i + 1, n + i]
    band = pv.PolyData(np.vstack([base, top]), faces=np.array(faces))
    return band, top


# --------------------------------------------------------------------- scene
def build_scene(size):
    import pyvista as pv
    pl = ak.plotter(size)
    parts = {}
    solids = machine_parts()
    for name, solid in solids.items():
        mesh, edges = ak.to_mesh(solid, 0.4, 0.15)
        acts = [pl.add_mesh(mesh, color=COLORS[name], smooth_shading=True, specular=0.3,
                            specular_power=25, render=False)]
        if edges.n_points:
            acts.append(pl.add_mesh(edges, color=ak.INK, line_width=1.0, render=False))
        parts[name] = acts
    parts["hose"] = [pl.add_mesh(hose_mesh(), color=COLORS["hose"], smooth_shading=True,
                                 specular=0.3, render=False)]
    _, y, z = sleeve_center(90)
    water = pv.Cylinder(center=(0.5, y, z), direction=(1, 0, 0), radius=RI - 0.4, height=1.0,
                        resolution=60, capping=True)
    parts["water"] = [pl.add_mesh(water, color=WATER, opacity=0.9, render=False)]
    scene = dict(pl=pl, parts=parts)

    sec = annulus_section(CUT1, 2 * math.pi)
    sec.point_data["rgb"] = colors(sec["val"], 0)
    scene["sec"] = sec
    scene["sec_a"] = pl.add_mesh(sec, scalars="rgb", rgb=True, smooth_shading=True,
                                 ambient=0.3, diffuse=0.8, specular=0.2, render=False)
    scene["sec_e"] = pl.add_mesh(outline(CUT1, 2 * math.pi), color=ak.INK, line_width=2,
                                 render=False)
    q = annulus_section(CUT0, CUT1, nt=40)
    q.point_data["rgb"] = colors(q["val"], 0)
    scene["q_a"] = pl.add_mesh(q, scalars="rgb", rgb=True, smooth_shading=True, ambient=0.3,
                               diffuse=0.8, render=False)
    scene["q_e"] = pl.add_mesh(outline(CUT0, CUT1), color=ak.INK, line_width=2, render=False)

    # the givens: radius lines on the top end face and pressure arrows on the bore
    zt = SEC_Z[1] + 0.2
    a_i, a_o = math.radians(215), math.radians(150)
    dims = (pv.Line((0, 0, zt), (RI * math.cos(a_i), RI * math.sin(a_i), zt))
            .merge(pv.Line((0, 0, zt), (RO * math.cos(a_o), RO * math.sin(a_o), zt))))
    scene["dims"] = pl.add_mesh(dims, color=ak.INK, line_width=4, render=False)
    scene["dims_pts"] = dict(ri=(0.5 * RI * math.cos(a_i), 0.5 * RI * math.sin(a_i), zt),
                             ro=(0.75 * RO * math.cos(a_o), 0.75 * RO * math.sin(a_o), zt))
    arrows = None
    for zz in (-12.0, 8.0):
        for a in np.radians(np.arange(0, 360, 45) + 22.5):
            d = (math.cos(a), math.sin(a), 0.0)
            m = ak.arrow_mesh((3.0 * d[0], 3.0 * d[1], zz), d, 6.8, shaft=0.05,
                              tip_len=0.3, tip_r=0.13)
            arrows = m if arrows is None else arrows.merge(m)
    scene["press"] = pl.add_mesh(arrows, color=WATER, render=False)

    # the curves on the cut face
    zero = pv.Line((FACE_X, RI, 0), (FACE_X, RO, 0))
    scene["zero"] = pl.add_mesh(zero, color=ak.INK, line_width=3, render=False)
    scene["curves"] = {}
    for key, fn, col in (("t", sigma_t, ak.TENSION), ("r", sigma_r, ak.COMPRESSION)):
        band, top = curve_pieces(fn)
        line = pv.lines_from_points(top)
        hline = line.copy()
        halo = pl.add_mesh(hline, color="white", line_width=13, render=False)
        ba = pl.add_mesh(band, color=col, opacity=0.35, render=False)
        la = pl.add_mesh(line, color=col, line_width=7, render=False)
        scene["curves"][key] = dict(top=top, line=line, hline=hline, halo=halo, band=band, ba=ba, la=la,
                                    fn=fn)
    return scene


def sweep_curve(scene, key, u):
    """Draw curve key from the bore out to a fraction u of the wall."""
    import pyvista as pv
    c = scene["curves"][key]
    n = max(2, int(round(u * len(c["top"]))))
    pts = c["top"][:n]
    line = pv.lines_from_points(pts)
    c["line"].copy_from(line)
    c["hline"].copy_from(line)
    band, _ = curve_pieces(c["fn"])
    keep = np.arange(n - 1)
    sub = band.extract_cells(keep).extract_surface(algorithm="dataset_surface") if n > 1 else band
    c["band"].copy_from(sub)


# ------------------------------------------------------------------- timing
SEGMENTS = [
    (0.0, 9.0, "washer", "An electric pressure washer"),
    (9.0, 20.0, "pump", "Plunger pressurizes water in the cylinder"),
    (20.0, 30.0, "cut", "Cut open, colored by tangential stress"),
    (30.0, 41.0, "curves", "Both stresses across the wall"),
]

CAM_W0 = ((1550.0, -1500.0, 950.0), (150.0, 40.0, 280.0), (0.0, 0.0, 1.0), 30.0)
CAM_W1 = ((1750.0, -1150.0, 900.0), (150.0, 40.0, 280.0), (0.0, 0.0, 1.0), 30.0)
CAM_PUMP = ((480.0, -330.0, 580.0), (225.0, 0.0, 445.0), (0.0, 0.0, 1.0), 30.0)
CAM_CUT = ((120.0, 115.0, 92.0), (0.0, 0.0, -2.0), (0.0, 0.0, 1.0), 30.0)
CAM_CURVE = ((150.0, 62.0, 70.0), (0.0, 12.0, 5.0), (0.0, 0.0, 1.0), 19.0)


def camera(t, kind, t0, t1):
    if kind == "washer":
        return ak.lerp_cam(CAM_W0, CAM_W1, ak.phase(t, t0, t1))
    if kind == "pump":
        return ak.lerp_cam(CAM_W1, CAM_PUMP, ak.phase(t, t0, t0 + 2.5))
    if kind == "cut":
        return CAM_CUT
    if kind == "curves":
        return ak.lerp_cam(CAM_CUT, CAM_CURVE, ak.phase(t, t0, t0 + 2.5))
    raise ValueError(kind)


T_LIFT = (12.5, 14.5)              # the top cylinder lifts out
T_STROKE = 15.5                    # the plunger starts stroking


def plunger_tip(t):
    if t < T_STROKE:
        return 182.0
    return 196.0 - 14.0 * math.cos(2 * math.pi * (t - T_STROKE) / 2.2)


def render_3d(scene, t, kind, t0, t1, k=1.0):
    pl = scene["pl"]
    mach = kind in ("washer", "pump")
    see = ak.phase(t, 11.5, 12.5) if kind == "pump" else 0.0
    lift = ak.phase(t, *T_LIFT) if kind == "pump" else 0.0
    sl_see = ak.phase(t, 15.0, 15.8) if kind == "pump" else 0.0
    E = EXPLODE * lift
    tip = plunger_tip(t)
    for name, acts in scene["parts"].items():
        for a in acts:
            a.visibility = mach
            if not mach:
                continue
            if name == "head":
                a.prop.opacity = 1 - 0.75 * see
            elif name in ("crank", "sleeves"):
                a.prop.opacity = 1 - 0.5 * see
            elif name == "top_sleeve":
                a.position = tuple(E)
                a.prop.opacity = 1 - 0.6 * sl_see
            elif name == "plunger":
                a.position = (tip - PLUNGER_L + E[0], E[1], E[2])
            elif name == "water":
                a.visibility = sl_see > 0.05
                L = SLEEVE_X[1] - 1.0 - tip
                m = np.eye(4)
                m[0, 0] = L
                m[0, 3] = tip + E[0]
                m[1, 3], m[2, 3] = E[1], E[2]
                a.user_matrix = m
                press = ak.phase(t, 15.8, 19.0)
                lo, hi = np.array(ak.rgb("#bfdbfe")), np.array(ak.rgb(WATER))
                a.prop.color = tuple(lo * (1 - press) + hi * press)
                a.prop.opacity = 0.9 * sl_see
    on = kind in ("cut", "curves")
    for key in ("sec_a", "sec_e"):
        scene[key].visibility = on
    q_out = ak.phase(t, t0 + 0.6, t0 + 3.0) if kind == "cut" else 1.0
    for key in ("q_a", "q_e"):
        scene[key].visibility = kind == "cut" and q_out < 0.98
        scene[key].position = tuple(np.array([1.0, 1.0, 0.0]) / math.sqrt(2) * 45 * q_out)
        scene[key].prop.opacity = 1 - q_out
    u = ak.phase(t, t0 + 3.5, t0 + 6.0) if kind == "cut" else 1.0
    light = 0.45 * ak.phase(t, t0 + 0.5, t0 + 2.0) if kind == "curves" else 0.0
    if on:
        scene["sec"].point_data["rgb"] = colors(scene["sec"]["val"], u, light)
    giv = ak.phase(t, t0 + 1.0, t0 + 2.0) if kind == "cut" else 0.0
    scene["dims"].visibility = kind == "cut" and giv > 0.02
    scene["press"].visibility = kind == "cut" and giv > 0.02
    scene["press"].prop.opacity = giv
    curves = kind == "curves"
    ut = ak.phase(t, t0 + 2.5, t0 + 4.5) if curves else 0.0
    ur = ak.phase(t, t0 + 5.0, t0 + 7.0) if curves else 0.0
    scene["zero"].visibility = curves and t > t0 + 2.0
    for key, uu in (("t", ut), ("r", ur)):
        c = scene["curves"][key]
        vis = curves and uu > 0.02
        for a in ("halo", "ba", "la"):
            c[a].visibility = vis
        if vis:
            sweep_curve(scene, key, uu)
    ak.set_camera(pl, camera(t, kind, t0, t1))
    img = ak.snapshot(pl)
    annotate(img, scene, t, kind, t0, t1, k, u, giv)
    return img


def qual_colorbar(img, k=1.0, alpha=1.0):
    """A tangential-stress color bar with words at the ends and no numbers."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    w, h = img.size
    bw, bh = int(30 * k), int(300 * k)
    x0 = int(w - 150 * k)
    y0 = int((h - bh) / 2)
    uu = np.linspace(1, 0, bh)[:, None] * 0.95
    bar = (ak.cmap(np.repeat(uu, bw, axis=1)) * 255).astype(np.uint8)
    d = ImageDraw.Draw(layer, "RGBA")
    d.rounded_rectangle([x0 - 110 * k, y0 - 90 * k, x0 + bw + 110 * k, y0 + bh + 60 * k],
                        radius=10 * k, fill=(255, 255, 255, 235))
    layer.paste(Image.fromarray(bar), (x0, y0))
    d = ImageDraw.Draw(layer)
    d.rectangle([x0, y0, x0 + bw, y0 + bh], outline=ak.INK, width=max(1, round(1.5 * k)))
    d.text((x0 + bw / 2, y0 - 50 * k), "tangential stress", fill=ak.INK,
           font=ak.font(round(23 * k)), anchor="ms")
    d.text((x0 + bw / 2, y0 - 14 * k), "more tension", fill=ak.TENSION,
           font=ak.font(round(21 * k)), anchor="ms")
    d.text((x0 + bw / 2, y0 + bh + 14 * k), "less", fill=ak.GRAY,
           font=ak.font(round(21 * k)), anchor="ma")
    img.paste(Image.blend(img, layer, alpha) if alpha < 1 else layer)


def annotate(img, scene, t, kind, t0, t1, k, u, giv):
    pl = scene["pl"]
    if kind == "washer":
        a = ak.phase(t, t0 + 1.0, t0 + 2.0) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (-30, -95, ZC + 30), -60, -110, "motor", k=k, alpha=a)
        ak.callout(img, pl, (195, -80, ZC + 40), 40, -120, "pump head", k=k, alpha=a)
        ak.callout(img, pl, (360, -170, 30), 120, -40, "hose", k=k, alpha=a)
        ak.callout(img, pl, (350, -330, 40), 60, 60, "wand", k=k, alpha=a)
    if kind == "pump":
        E = EXPLODE * ak.phase(t, *T_LIFT)
        a1 = ak.phase(t, 14.6, 15.2)
        a2 = ak.phase(t, 16.0, 16.6)
        _, y, z = sleeve_center(90)
        if t < 12.0:
            ak.callout(img, pl, (195, -80, ZC + 40), 40, -120, "pump head", k=k,
                       alpha=1 - ak.phase(t, 11.3, 11.9))
        ak.callout(img, pl, (SLEEVE_X[0] - 25 + E[0], y, z + 9 + E[2]), -60, -100,
                   "plunger", k=k, alpha=a1)
        ak.callout(img, pl, (215 + E[0], y - 20, z + E[2] - 8), 70, 60, "cylinder", k=k,
                   alpha=a1)
        ak.callout(img, pl, (222 + E[0], y, z + 8 + E[2]), 80, -70, "high-pressure water",
                   color=WATER, k=k, alpha=a2)
    if kind == "cut":
        qual_colorbar(img, k, alpha=ak.phase(t, t0 + 3.5, t0 + 4.5))
        p = scene["dims_pts"]
        ak.callout(img, pl, p["ri"], -150, 40, "rᵢ = 10 mm", k=k, alpha=giv)
        ak.callout(img, pl, p["ro"], 70, -60, "rₒ = 20 mm", k=k, alpha=giv)
        ak.callout(img, pl, (5.0, -5.0, -12.0), 130, 130, "p = 40 MPa", color=WATER,
                   k=k, alpha=giv)
    if kind == "curves":
        a = ak.phase(t, t0 + 2.0, t0 + 2.8)
        for rr, txt, dx in ((RI, "bore", -25), (RO, "outside", 30)):
            ak.callout(img, pl, (FACE_X, rr, -S * 1.15), dx, 40, txt, k=k, anchor="ma",
                       alpha=a)
        ak.callout(img, pl, (FACE_X, 16.0, S * sigma_t(16.0)), 110, -70, "tangential",
                   color=ak.TENSION, k=k, alpha=ak.phase(t, t0 + 4.3, t0 + 5.0))
        ak.callout(img, pl, (FACE_X, 13.0, S * sigma_r(13.0)), 200, 60, "radial",
                   color=ak.COMPRESSION, k=k, alpha=ak.phase(t, t0 + 6.8, t0 + 7.5))


# -------------------------------------------------------------------- render
def draw(scene):
    def f(t, kind, t0, t1, k):
        return render_3d(scene, t, kind, t0, t1, k)
    return f


def render(preview=None):
    if preview:
        scene = build_scene(ak.VIEW)
        d = ak.preview_dir(NAME)
        f = draw(scene)
        for t in preview:
            t0, t1, kind, text = ak.segment(SEGMENTS, t)
            ak.caption(f(t, kind, t0, t1, 1.0), text).save(d / f"{t:05.2f}.png")
        print("previews in", d)
        return
    scene = build_scene(ak.VIEW)
    t = 28.5
    t0, t1, kind, _ = ak.segment(SEGMENTS, t)
    render_3d(scene, t, kind, t0, t1, 1.0).save(HERE / f"{NAME}-poster.png")
    print("wrote", f"{NAME}-poster.png")
    ak.encode(ak.run_frames(SEGMENTS, draw(scene)), HERE / f"{NAME}.mp4")
    scene["pl"].close()


if __name__ == "__main__":
    if "--preview" in sys.argv:
        render([float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")])
    else:
        render()
    sys.stdout.flush()
    import os
    os._exit(0)
