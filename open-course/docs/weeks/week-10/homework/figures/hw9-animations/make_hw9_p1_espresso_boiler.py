#!/usr/bin/env python3
"""Homework 9, Problem 1 (thin-walled boiler, espresso machine): an animated,
annotated 3D clip of the brass boiler inside an espresso machine, the two
free-body cuts that give the hoop and longitudinal stresses, a wall element,
and the lengthwise split.

    xvfb-run -a python make_hw9_p1_espresso_boiler.py                  # MP4 and poster
    xvfb-run -a python make_hw9_p1_espresso_boiler.py --preview 3,9,20 # stills in /tmp

Needs cadquery, pyvista, matplotlib, pillow and imageio-ffmpeg; PyVista
renders off screen, which on a Linux runner needs a virtual display
(xvfb-run). Built like the Lecture 27 Friday preview
(canvas-weekly/friday-previews/week10/make_l27_air_tank.py) with the shared
helpers in scripts/friday_preview/anim_kit.py: the machine's case is a
CadQuery solid, and the boiler is built from surfaces of revolution in
PyVista because the split segment moves the shell's own vertices. Units are
millimetres.

The machine is illustrative. The boiler has the problem statement's
dimensions (100 mm inside diameter, 2 mm wall) with 2:1 elliptical heads, and
the labels quote only the statement's givens (100 mm, 2 mm, 1.5 MPa). Arrow
lengths are to scale with each other, a hoop-stress arrow twice a
longitudinal one, as in the lecture; no stress value and no radius-to-wall
ratio appears anywhere, because those are the graded answers.

What it shows, in order:

1. the espresso machine, its case see-through, labeled: boiler, group head,
   portafilter, steam wand;
2. the case fades away and the boiler is cut open a quarter turn, labeled:
   inside diameter, wall thickness, internal pressure (blue arrows);
3. a length of the boiler cut along its axis: the pressure lifts the top
   half, and the hoop stress in the two cut walls holds it;
4. the boiler cut across: the pressure pushes on the head, and the
   longitudinal stress around the cut ring holds it, with arrows half as long
   (a window opens in the front of the cut part to show the pressure inside);
5. a small square of the wall with both stresses on it;
6. the boiler splitting along its length.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts" / "friday_preview"))
import anim_kit as ak  # noqa: E402

HERE = Path(__file__).resolve().parent
NAME = "hw9-p1-espresso-boiler"

R, T = 50.0, 2.0                      # inside radius and wall, mm (d_i = 100 mm)
HALF_L = 70.0                         # half the cylindrical shell's length
HEAD = 25.0                           # depth of each 2:1 elliptical head
SIGMA_T_LEN = 30.0                    # arrow length for the hoop stress, mm
SIGMA_L_LEN = SIGMA_T_LEN / 2         # ... and for the longitudinal stress
P_LEN = 10.0                          # pressure arrows, short and blue
P_LEN_CA = 16.0                       # ... a little longer in the cut-open view
PRESS = "#2563eb"
BRASS = "#c8a24a"
BRASS_CUT = "#8a6a22"
CASE = "#c3c9cf"
DIM = "#374151"


# ----------------------------------------------------------------- surfaces
def revolve(xs, rs, th0=0.0, th1=2 * math.pi, nt=144):
    """A surface of revolution about the x axis: profile (xs, rs), angles
    th0 to th1 (theta = 0 is +y, theta = 90 degrees is +z, the top)."""
    import pyvista as pv
    th = np.linspace(th0, th1, nt)
    X, TH = np.meshgrid(np.asarray(xs, float), th, indexing="ij")
    Rr = np.repeat(np.asarray(rs, float)[:, None], nt, axis=1)
    grid = pv.StructuredGrid(X, Rr * np.cos(TH), Rr * np.sin(TH))
    surf = grid.extract_surface(algorithm="dataset_surface").triangulate()
    return surf.compute_normals(split_vertices=True, feature_angle=50, auto_orient_normals=False)


def cut_face(xs, r_in, r_out, th):
    """The flat face where the wall is cut at angle th: a strip between the
    inner and outer profiles."""
    import pyvista as pv
    xs = np.asarray(xs, float)
    X = np.stack([xs, xs], axis=1)[:, :, None]
    Rr = np.stack([r_in, r_out], axis=1)[:, :, None]
    grid = pv.StructuredGrid(X, Rr * math.cos(th), Rr * math.sin(th))
    return grid.extract_surface(algorithm="dataset_surface").triangulate()


def boiler_profile(r_shell, x0=-HALF_L - HEAD, x1=HALF_L + HEAD, n_head=24, n_shell=40):
    """x and radius along the boiler, heads included, for a shell of radius
    r_shell; clipped to [x0, x1]."""
    u = np.linspace(0, 1, n_head)
    head_x = HALF_L + HEAD * np.sin(u * math.pi / 2)
    head_r = r_shell * np.cos(u * math.pi / 2)
    xs = np.r_[-head_x[::-1], np.linspace(-HALF_L, HALF_L, n_shell)[1:-1], head_x]
    rs = np.r_[head_r[::-1], np.full(n_shell - 2, r_shell), head_r]
    keep = (xs >= x0) & (xs <= x1)
    return xs[keep], np.maximum(rs[keep], 0.3)


def wall(th0, th1, x0=-HALF_L - HEAD, x1=HALF_L + HEAD, nt=120, faces=True):
    """The boiler wall between angles th0 and th1, inner and outer surfaces,
    with the cut faces closed where the angle range is not a full turn."""
    xs, ro = boiler_profile(R + T, x0, x1)
    _, ri = boiler_profile(R, x0, x1)
    ri = np.minimum(ri, ro)
    m = revolve(xs, ro, th0, th1, nt).merge(revolve(xs, ri, th0, th1, nt))
    if faces:
        for th in (th0, th1):
            m = m.merge(cut_face(xs, ri, ro, th))
    return m


# ------------------------------------------------------------------ machine
ZT = 110.0                            # top of the case, relative to the boiler axis
ZB = -270.0                           # bottom of the case
FRONT = -120.0


def machine_parts():
    """The illustrative espresso machine around the boiler (boiler axis on
    x, centred at the origin), as PyVista meshes by name."""
    import cadquery as cq
    import pyvista as pv
    case = (cq.Workplane("XY").box(290, 260, ZT - ZB)
            .translate((0, 10, (ZT + ZB) / 2)).edges("|Z").fillet(18))
    case_mesh, _ = ak.to_mesh(case.val(), tol=0.6)
    parts = {"case": case_mesh}
    parts["base"] = pv.Box(bounds=(-155, 155, -215, 150, ZB - 25, ZB))
    parts["tray"] = pv.Box(bounds=(-120, 120, -210, FRONT, ZB, ZB + 14))
    parts["brew block"] = pv.Box(bounds=(-42, 42, -175, FRONT, -80, -35))
    parts["group"] = pv.Cylinder(center=(0, -150, -92), direction=(0, 0, 1), radius=30,
                                 height=26, resolution=60)
    parts["portafilter"] = (pv.Cylinder(center=(0, -150, -118), direction=(0, 0, 1),
                                        radius=33, height=26, resolution=60)
                            .merge(pv.Box(bounds=(-9, 9, -300, -180, -126, -110))))
    parts["wand"] = (pv.Cylinder(center=(112, -142, -40), direction=(0, 1, 0), radius=6,
                                 height=44)
                     .merge(pv.Cylinder(center=(112, -162, -115), direction=(0, 0, 1),
                                        radius=4.5, height=150)))
    parts["gauge"] = pv.Cylinder(center=(-85, FRONT - 6, 40), direction=(0, 1, 0), radius=30,
                                 height=12, resolution=60)
    parts["gauge face"] = pv.Disc(center=(-85, FRONT - 12.5, 40), normal=(0, -1, 0), inner=0,
                                  outer=26, c_res=60)
    return parts


MCOLORS = {"case": CASE, "base": "#374151", "tray": "#1f2937", "brew block": "#9ca3af",
           "group": "#9ca3af", "portafilter": "#4b5563", "wand": "#9ca3af",
           "gauge": "#4b5563", "gauge face": "#f8fafc"}


# ------------------------------------------------------------------ arrows
def glyphs(points, vectors, length, shaft=0.05, tip=0.32, tip_r=0.12):
    """Arrows of one length at points along vectors, as a single mesh."""
    import pyvista as pv
    pts = pv.PolyData(np.asarray(points, float))
    pts["v"] = np.asarray(vectors, float)
    arrow = pv.Arrow(start=(0, 0, 0), direction=(1, 0, 0), scale=1.0, tip_length=tip,
                     tip_radius=tip_r, shaft_radius=shaft, tip_resolution=20,
                     shaft_resolution=12)
    return pts.glyph(orient="v", scale=False, factor=length, geom=arrow)


GAP0, GAP1 = math.radians(95), math.radians(185)   # the quarter cut away in segment 2


def cutaway_meshes():
    """The boiler with its top-front quarter cut away, and pressure arrows
    on the inside of the wall that is left."""
    out = {"wall": wall(GAP1, GAP0 + 2 * math.pi)}
    pts, vec = [], []
    for x in np.linspace(-HALF_L + 30, HALF_L - 10, 4):
        for th in np.linspace(GAP1 + 0.35, GAP0 + 2 * math.pi - 0.35, 6):
            n = np.array([0, math.cos(th), math.sin(th)])
            pts.append(np.array([x, 0, 0]) + (R - P_LEN_CA - 1) * n)
            vec.append(n)
    out["p"] = glyphs(pts, vec, P_LEN_CA, shaft=0.07, tip=0.4, tip_r=0.17)
    return out


SEC = 60.0                             # half-length of the shell shown in cut 1
LIFT = 38.0                            # how far the top half lifts in cut 1


def cut1_meshes():
    """Cut 1: a length of shell, its top half (theta 0 to 180 degrees) and
    bottom half; pressure arrows on the inside of the top half; hoop-stress
    arrows on the top half's cut walls."""
    out = {"top": wall(0.0, math.pi, -SEC, SEC, nt=80),
           "bottom": wall(math.pi, 2 * math.pi, -SEC, SEC, nt=80)}
    pts, vec = [], []
    for x in np.linspace(-SEC + 10, SEC - 10, 5):
        for th in np.linspace(0.3, math.pi - 0.3, 6):
            n = np.array([0, math.cos(th), math.sin(th)])
            pts.append(np.array([x, 0, 0]) + (R - P_LEN - 1) * n)
            vec.append(n)
    out["p_top"] = glyphs(pts, vec, P_LEN, shaft=0.07, tip=0.4, tip_r=0.17)
    pts = [np.array((x, s * (R + T / 2), -0.5)) for x in np.linspace(-SEC + 8, SEC - 8, 6)
           for s in (1, -1)]
    out["hoop"] = glyphs(pts, [(0, 0, -1)] * len(pts), SIGMA_T_LEN, shaft=0.06, tip=0.3,
                         tip_r=0.13)
    return out


SLIDE = 60.0                           # how far the right part slides in cut 2


def cut2_meshes():
    """Cut 2: the boiler cut across at x = 0. The right part (its head
    included), pressure arrows on the inside of that head, and the
    longitudinal-stress arrows round the cut ring, pulling back in -x."""
    import pyvista as pv
    band = 10.0
    w0, w1 = math.radians(220), math.radians(140) + 2 * math.pi
    out = {"right": wall(0, 2 * math.pi, x0=0.0, faces=False),
           "right_win": wall(0, 2 * math.pi, x0=0.0, x1=band, faces=False)
           .merge(wall(w0, w1, x0=band)),
           "left": wall(0, 2 * math.pi, x1=0.0, faces=False)}
    ring = pv.Disc(center=(0, 0, 0), normal=(1, 0, 0), inner=R, outer=R + T, c_res=120)
    out["ring_r"] = ring.copy()
    out["ring_l"] = ring.copy()
    pts, vec = [], []
    pl = P_LEN * 1.4
    for u in (0.15, 0.45, 0.75):
        a = u * math.pi / 2
        x = HALF_L + HEAD * math.sin(a)
        r = R * math.cos(a)
        nx, nr = math.sin(a) / HEAD, math.cos(a) / R
        nrm = math.hypot(nx, nr)
        for th in np.linspace(0, 2 * math.pi, 9 if u < 0.7 else 5, endpoint=False):
            n = np.array([nx / nrm, nr / nrm * math.cos(th), nr / nrm * math.sin(th)])
            pts.append(np.array([x, r * math.cos(th), r * math.sin(th)]) - (pl + 1.5) * n)
            vec.append(n)
    pts.append(np.array([HALF_L + HEAD - pl - 2, 0, 0]))
    vec.append(np.array([1.0, 0, 0]))
    out["p_head"] = glyphs(pts, vec, pl, shaft=0.07, tip=0.4, tip_r=0.17)
    pts = [np.array([-0.5, (R + T / 2) * math.cos(th), (R + T / 2) * math.sin(th)])
           for th in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
    out["long"] = glyphs(pts, [(-1, 0, 0)] * len(pts), SIGMA_L_LEN, shaft=0.06, tip=0.3,
                         tip_r=0.13)
    return out


EL = (0.0, -(R + T), 12.0)             # the element: on the front of the shell
EL_HALF = 9.0


def element_meshes():
    """A small square of the wall at the front, and the four stress arrows
    on it: hoop (around, here up and down) and longitudinal (along x)."""
    import pyvista as pv
    x0, _, z0 = EL
    th0 = math.asin(z0 / (R + T))
    dth = EL_HALF / (R + T)
    tc = math.pi - th0
    xs = np.linspace(x0 - EL_HALF, x0 + EL_HALF, 8)
    patch = revolve(xs, np.full_like(xs, R + T + 0.3), tc - dth, tc + dth, nt=10)
    rr = R + T + 0.4

    def p(x, th):
        return [x, rr * math.cos(th), rr * math.sin(th)]
    edge = pv.lines_from_points(np.array([p(x0 - EL_HALF, tc - dth), p(x0 + EL_HALF, tc - dth),
                                          p(x0 + EL_HALF, tc + dth), p(x0 - EL_HALF, tc + dth),
                                          p(x0 - EL_HALF, tc - dth)]))
    centre = np.array([x0, (R + T + 1) * math.cos(tc), (R + T + 1) * math.sin(tc)])
    tangent = np.array([0, -math.sin(tc), math.cos(tc)])
    gap = EL_HALF + 1.5
    hoop = glyphs([centre + gap * tangent, centre - gap * tangent], [tangent, -tangent],
                  SIGMA_T_LEN * 0.8)
    longi = glyphs([centre + np.array([gap, 0, 0]), centre - np.array([gap, 0, 0])],
                   [(1, 0, 0), (-1, 0, 0)], SIGMA_L_LEN * 0.8)
    return {"patch": patch, "edge": edge, "hoop_el": hoop, "long_el": longi,
            "centre": centre, "tangent": tangent}


CRACK = 62.0                           # half-length of the split


def burst_shell(open_u):
    """The boiler with a lengthwise split along its top, opened by open_u in
    [0, 1]: the two lips move apart and bulge outward, most at mid-length."""
    import pyvista as pv
    xs, rs = boiler_profile(R + T, n_shell=90)
    tc = math.pi / 2
    d = 0.004
    surfs = []
    for rr_scale in (1.0, R / (R + T)):
        th = np.linspace(tc + d, tc + 2 * math.pi - d, 220)
        X, TH = np.meshgrid(xs, th, indexing="ij")
        Rr = np.repeat(rs[:, None] * rr_scale, len(th), axis=1)
        f = np.clip(1 - (X / CRACK) ** 2, 0, None) ** 0.8
        ang = TH - tc
        ang = np.where(ang > math.pi, ang - 2 * math.pi, ang)
        g = np.exp(-(ang / 0.9) ** 2)
        TH2 = TH + np.sign(ang) * 0.55 * open_u * f * g
        Rr2 = Rr * (1 + 0.16 * open_u * f * g)
        grid = pv.StructuredGrid(X, Rr2 * np.cos(TH2), Rr2 * np.sin(TH2))
        surfs.append(grid.extract_surface(algorithm="dataset_surface").triangulate())
    return surfs[0].merge(surfs[1]).compute_normals(split_vertices=True, feature_angle=60)


# -------------------------------------------------------------------- scene
def build_scene(size):
    import pyvista as pv
    pl = ak.plotter(size)
    sc = dict(pl=pl, acts={})

    def add(key, mesh, **kw):
        kw.setdefault("smooth_shading", True)
        kw.setdefault("specular", 0.3)
        kw.setdefault("specular_power", 20)
        sc["acts"][key] = pl.add_mesh(mesh, render=False, **kw)
        return sc["acts"][key]

    for name, mesh in machine_parts().items():
        add("m:" + name, mesh, color=MCOLORS[name],
            smooth_shading=name not in ("case", "base", "tray", "brew block"))
    add("boiler", wall(0, 2 * math.pi, faces=False), color=BRASS)
    ca = cutaway_meshes()
    add("ca:wall", ca["wall"], color=BRASS)
    add("ca:p", ca["p"], color=PRESS, smooth_shading=False)
    c1 = cut1_meshes()
    add("c1:top", c1["top"], color=BRASS)
    add("c1:bottom", c1["bottom"], color=BRASS)
    add("c1:p", c1["p_top"], color=PRESS, smooth_shading=False)
    add("c1:hoop", c1["hoop"], color=ak.TENSION, smooth_shading=False)
    c2 = cut2_meshes()
    add("c2:left", c2["left"], color=BRASS)
    add("c2:right", c2["right"], color=BRASS)
    add("c2:win", c2["right_win"], color=BRASS)
    add("c2:ringl", c2["ring_l"], color=BRASS_CUT, smooth_shading=False)
    add("c2:ringr", c2["ring_r"], color=BRASS_CUT, smooth_shading=False)
    add("c2:p", c2["p_head"], color=PRESS, smooth_shading=False)
    add("c2:long", c2["long"], color=ak.TENSION, smooth_shading=False)
    el = element_meshes()
    sc["el"] = el
    add("el:patch", el["patch"], color="#fff7ed")
    add("el:edge", el["edge"], color=ak.INK, line_width=3, smooth_shading=False)
    add("el:hoop", el["hoop_el"], color=ak.TENSION, smooth_shading=False)
    add("el:long", el["long_el"], color=ak.TENSION, smooth_shading=False)
    sc["burst"] = burst_shell(0.0)
    add("burst", sc["burst"], color=BRASS)
    del pv
    return sc


SEGMENTS = [
    (0.0, 6.0, "machine", "An espresso machine and its boiler"),
    (6.0, 14.0, "boiler", "The boiler: a closed cylinder"),
    (14.0, 22.0, "cut1", "Cut lengthwise: hoop stress holds it"),
    (22.0, 30.0, "cut2", "Cut across: longitudinal stress holds it"),
    (30.0, 36.0, "element", "A wall element carries both"),
    (36.0, 43.0, "burst", "The boiler splits along its length"),
]

CAM_MACHINE = ((620.0, -1250.0, 420.0), (0.0, -40.0, -95.0), (0, 0, 1), 30.0)
CAM_BOILER = ((190.0, -350.0, 175.0), (4.0, 0.0, -4.0), (0, 0, 1), 30.0)
CAM_CUT1 = ((360.0, -175.0, 120.0), (0.0, 0.0, 18.0), (0, 0, 1), 30.0)
CAM_CUT2 = ((95.0, -390.0, 110.0), (55.0, 0.0, 0.0), (0, 0, 1), 30.0)
CAM_EL = ((70.0, -270.0, 60.0), (8.0, -50.0, 10.0), (0, 0, 1), 30.0)
CAM_BURST = ((100.0, -300.0, 230.0), (0.0, 0.0, 18.0), (0, 0, 1), 30.0)


def camera(t, kind, t0, t1):
    if kind == "machine":
        return CAM_MACHINE
    if kind == "boiler":
        return ak.lerp_cam(CAM_MACHINE, CAM_BOILER, ak.phase(t, t0, t0 + 2.5))
    if kind == "cut1":
        return ak.lerp_cam(CAM_BOILER, CAM_CUT1, ak.phase(t, t0, t0 + 2.0))
    if kind == "cut2":
        return ak.lerp_cam(CAM_CUT1, CAM_CUT2, ak.phase(t, t0, t0 + 2.0))
    if kind == "element":
        return ak.lerp_cam(CAM_BOILER, CAM_EL, ak.phase(t, t0, t0 + 2.5))
    if kind == "burst":
        return ak.lerp_cam(CAM_EL, CAM_BURST, ak.phase(t, t0, t0 + 2.0))
    raise ValueError(kind)


def show(sc, prefix, on):
    for key, a in sc["acts"].items():
        if key.startswith(prefix):
            a.visibility = on


def render_3d(sc, t, kind, t0, t1, k=1.0):
    pl = sc["pl"]
    acts = sc["acts"]
    for a in acts.values():
        a.visibility = False
        a.prop.opacity = 1.0
    if kind == "machine":
        show(sc, "m:", True)
        acts["m:case"].prop.opacity = 0.28
        acts["boiler"].visibility = True
    if kind == "boiler":
        fade = 1 - ak.phase(t, t0, t0 + 1.8)
        if fade > 0.01:
            show(sc, "m:", True)
            for key, a in acts.items():
                if key.startswith("m:"):
                    a.prop.opacity = fade * (0.28 if key == "m:case" else 1.0)
        u = ak.phase(t, t0 + 2.2, t0 + 3.2)
        acts["boiler"].visibility = u < 0.99
        acts["boiler"].prop.opacity = 1 - u
        acts["ca:wall"].visibility = u > 0.01
        acts["ca:wall"].prop.opacity = u
        acts["ca:p"].visibility = t > t0 + 4.4
        acts["ca:p"].prop.opacity = ak.phase(t, t0 + 4.4, t0 + 5.2)
    if kind == "cut1":
        show(sc, "c1:", True)
        lift = ak.phase(t, t0 + 1.5, t0 + 3.5)
        for key in ("c1:top", "c1:p", "c1:hoop"):
            acts[key].position = (0, 0, LIFT * lift)
        acts["c1:p"].visibility = t > t0 + 3.0
        acts["c1:p"].prop.opacity = ak.phase(t, t0 + 3.0, t0 + 3.8)
        acts["c1:hoop"].visibility = t > t0 + 4.4
        acts["c1:hoop"].prop.opacity = ak.phase(t, t0 + 4.4, t0 + 5.2)
    if kind == "cut2":
        show(sc, "c2:", True)
        sl = ak.phase(t, t0 + 1.0, t0 + 3.0)
        for key in ("c2:right", "c2:win", "c2:ringr", "c2:p", "c2:long"):
            acts[key].position = (SLIDE * sl, 0, 0)
        see = t > t0 + 2.8                 # a window opens in the front of the right part
        acts["c2:right"].visibility = not see
        acts["c2:win"].visibility = see
        acts["c2:p"].visibility = t > t0 + 3.0
        acts["c2:p"].prop.opacity = ak.phase(t, t0 + 3.0, t0 + 3.8)
        acts["c2:long"].visibility = t > t0 + 4.4
        acts["c2:long"].prop.opacity = ak.phase(t, t0 + 4.4, t0 + 5.2)
    if kind == "element":
        acts["boiler"].visibility = True
        u = ak.phase(t, t0 + 2.0, t0 + 3.0)
        show(sc, "el:", u > 0.02)
        for key in ("el:patch", "el:edge"):
            acts[key].prop.opacity = u
        for key in ("el:hoop", "el:long"):
            acts[key].prop.opacity = ak.phase(t, t0 + 2.8, t0 + 3.6)
            acts[key].visibility = t > t0 + 2.8
    if kind == "burst":
        u = ak.phase(t, t0 + 2.0, t0 + 6.0)
        sc["burst"].copy_from(burst_shell(u))
        acts["burst"].visibility = True
    ak.set_camera(pl, camera(t, kind, t0, t1))
    img = ak.snapshot(pl)
    annotate(img, sc, t, kind, t0, t1, k)
    return img


def dimension(img, pl, p0, p1, k, alpha=1.0):
    """A thin gray dimension line with arrowheads between two 3D points."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    d = ImageDraw.Draw(layer)
    a, b = np.array(ak.project(pl, p0)), np.array(ak.project(pl, p1))
    d.line([tuple(a), tuple(b)], fill=DIM, width=max(2, round(2 * k)))
    u = (b - a) / np.linalg.norm(b - a)
    n = np.array([-u[1], u[0]])
    h, w = 14 * k, 6 * k
    for tip, s in ((a, 1), (b, -1)):
        base = tip + s * h * u
        d.polygon([tuple(tip), tuple(base + w * n), tuple(base - w * n)], fill=DIM)
    img.paste(Image.blend(img, layer, alpha))


def annotate(img, sc, t, kind, t0, t1, k):
    pl = sc["pl"]
    top = R + T
    if kind == "machine":
        a = ak.phase(t, t0 + 0.6, t0 + 1.4) * (1 - ak.phase(t, t1 - 0.7, t1 - 0.2))
        ak.callout(img, pl, (-60, -top * 0.6, top * 0.6), -150, -60, "boiler", k=k, alpha=a)
        ak.callout(img, pl, (-40, -170, -55), -170, 0, "group head", k=k, alpha=a)
        ak.callout(img, pl, (0, -260, -118), -120, 50, "portafilter", k=k, alpha=a)
        ak.callout(img, pl, (112, -162, -150), 120, 40, "steam wand", k=k, alpha=a)
    if kind == "boiler":
        a = ak.phase(t, t0 + 3.0, t0 + 3.6)
        xd = -HALF_L + 8
        dimension(img, pl, (xd, 0, -R), (xd, 0, R), k, alpha=a)
        ak.callout(img, pl, (xd, 0, -R * 0.55), -110, 110, "inside diameter 100 mm",
                   color=DIM, k=k, alpha=a)
        thw = GAP1
        ak.callout(img, pl, (HALF_L * 0.5, (R + T / 2) * math.cos(thw),
                             (R + T / 2) * math.sin(thw)), 120, 120, "wall 2 mm",
                   color=DIM, k=k, alpha=a)
        if t > t0 + 4.8:
            b = ak.phase(t, t0 + 4.8, t0 + 5.4)
            th = GAP0 + 2 * math.pi - 0.35
            p = (HALF_L - 10, (R - P_LEN_CA * 0.5) * math.cos(th),
                 (R - P_LEN_CA * 0.5) * math.sin(th))
            ak.callout(img, pl, p, 120, -110, "internal pressure 1.5 MPa", color=PRESS,
                       k=k, alpha=b)
    if kind == "cut1" and t > t0 + 3.2:
        a = ak.phase(t, t0 + 3.2, t0 + 3.8)
        ak.callout(img, pl, (SEC - 10, 0, LIFT + R - P_LEN - 3), 120, -80, "pressure",
                   color=PRESS, k=k, alpha=a)
        if t > t0 + 4.6:
            ak.callout(img, pl, (SEC - 8, -(R + T / 2), LIFT - SIGMA_T_LEN * 0.6), -120, 70,
                       "hoop stress", color=ak.TENSION, k=k,
                       alpha=ak.phase(t, t0 + 4.6, t0 + 5.3))
    if kind == "cut2" and t > t0 + 3.2:
        a = ak.phase(t, t0 + 3.2, t0 + 3.8)
        ak.callout(img, pl, (SLIDE + HALF_L + HEAD - 12, 0, R * 0.45), 70, -90, "pressure",
                   color=PRESS, k=k, alpha=a)
        if t > t0 + 4.6:
            ak.callout(img, pl, (SLIDE - SIGMA_L_LEN * 0.5, -(R + T / 2) * 0.38,
                                 -(R + T / 2) * 0.92), -60, 90, "longitudinal stress",
                       color=ak.TENSION, k=k, alpha=ak.phase(t, t0 + 4.6, t0 + 5.3))
    if kind == "element" and t > t0 + 3.4:
        a = ak.phase(t, t0 + 3.4, t0 + 4.0)
        el = sc["el"]
        c, tg = el["centre"], el["tangent"]
        tip_h = c + (EL_HALF + 1.5 + SIGMA_T_LEN * 0.8) * tg
        tip_l = c + np.array([EL_HALF + 1.5 + SIGMA_L_LEN * 0.8, 0, 0])
        ak.callout(img, pl, tip_h, 60, -20, "hoop stress", color=ak.TENSION, k=k, alpha=a)
        ak.callout(img, pl, tip_l, 70, 40, "longitudinal stress", color=ak.TENSION, k=k,
                   alpha=a)
    if kind == "burst" and t > t0 + 5.0:
        a = ak.phase(t, t0 + 5.0, t0 + 5.8)
        ak.callout(img, pl, (-CRACK * 0.5, 0, top * 1.12), -90, -70, "split along the length",
                   color=ak.TENSION, k=k, alpha=a)


# ------------------------------------------------------------------- render
def draw(sc):
    def f(t, kind, t0, t1, k):
        return render_3d(sc, t, kind, t0, t1, k)
    return f


def render(preview=None):
    if preview:
        sc = build_scene(ak.VIEW)
        d = ak.preview_dir(NAME)
        f = draw(sc)
        for t in preview:
            t0, t1, kind, text = ak.segment(SEGMENTS, t)
            ak.caption(f(t, kind, t0, t1, 1.0), text).save(d / f"{t:05.2f}.png")
        print("previews in", d)
        return
    sc = build_scene((1600, 720))
    t = 13.5                           # the cut-open boiler with its givens labeled
    t0, t1, kind, _ = ak.segment(SEGMENTS, t)
    render_3d(sc, t, kind, t0, t1, 1.25).save(HERE / f"{NAME}-poster.png")
    print("wrote", f"{NAME}-poster.png")
    sc["pl"].close()
    sc = build_scene(ak.VIEW)
    ak.encode(ak.run_frames(SEGMENTS, draw(sc)), HERE / f"{NAME}.mp4")
    sc["pl"].close()


if __name__ == "__main__":
    if "--preview" in sys.argv:
        render([float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")])
    else:
        render()
    sys.stdout.flush()
    import os
    os._exit(0)
