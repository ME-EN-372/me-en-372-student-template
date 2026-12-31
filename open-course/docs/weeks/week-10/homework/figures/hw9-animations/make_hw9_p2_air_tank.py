#!/usr/bin/env python3
"""Homework 9 Problem 2 (sizing the wall of a shop air-compressor tank): a 3D
clip that sets up the problem without solving it.

    xvfb-run -a python make_hw9_p2_air_tank.py                  # the MP4 and poster
    xvfb-run -a python make_hw9_p2_air_tank.py --preview 4,11,18

Needs pyvista, matplotlib, pillow and imageio-ffmpeg; PyVista renders off
screen, which on a Linux runner needs a virtual display (xvfb-run). Built on
scripts/friday_preview/anim_kit.py and on the Lecture 27 receiver-tank clip
(canvas-weekly/friday-previews/week10/make_l27_air_tank.py), from surfaces of
revolution in PyVista. Units are millimetres.

The compressor is illustrative. The tank has the problem's 300 mm inside
diameter and hemispherical caps; the wall is drawn thick enough to see, not
to scale, so no thickness can be read off it. Arrow lengths carry no value,
and the two free bodies are shown at different zooms so their arrows cannot
be compared. Only the givens are printed (300 mm, 1.0 MPa, the stock sheet
sizes); no thickness, stress or ratio appears.

What it shows, in order:

1. the shop compressor: motor and pump on top of a horizontal tank, wheels
   at one end, a foot at the other, a handle;
2. the tank alone: the shell, the two hemispherical caps, the long seam (a
   weld bead along the axis) and the girth seam at each cap, labeled;
3. a quarter of the tank cut away: pressure arrows on the inside, the inside
   diameter and pressure labeled, the wall thickness marked "t = ?", and the
   stock sheet sizes on a card;
4. a length of the shell cut lengthwise: the top half lifts off, the pressure
   inside pushes it up, and a wall force in each of the two cut walls holds it;
5. one cap cut off at its rim (the girth seam): the pressure inside pushes it
   out, and the wall force all around the rim holds it;
6. the tank again with both seams lit, and the question of part d.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts" / "friday_preview"))
import anim_kit as ak  # noqa: E402

HERE = Path(__file__).resolve().parent
NAME = "hw9-p2-air-tank"

R = 150.0                    # inside radius, mm (d_i = 300 mm)
T = 7.0                      # wall as drawn: thick enough to see, not to scale
RO = R + T
HALF_L = 280.0               # half the length of the cylindrical shell
P_LEN = 40.0                 # pressure arrows
F_LEN = 80.0                 # wall-force arrows (no value; not to scale)
PRESS = "#2563eb"
STEEL = "#a7b0ba"
WELD = "#e8a317"
DARK = "#374151"
TOP = RO                     # top of the shell
GROUND = -RO - 70.0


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


def profile(r, x0=-1e9, x1=1e9, n_cap=28, n_shell=40):
    """x and radius along the tank for a surface of radius r: a cylinder of
    half-length HALF_L closed by hemispheres of radius r; clipped to [x0, x1]."""
    u = np.linspace(0, 1, n_cap)
    cx = HALF_L + r * np.sin(u * math.pi / 2)
    cr = r * np.cos(u * math.pi / 2)
    xs = np.r_[-cx[::-1], np.linspace(-HALF_L, HALF_L, n_shell)[1:-1], cx]
    rs = np.r_[cr[::-1], np.full(n_shell - 2, r), cr]
    keep = (xs >= x0) & (xs <= x1)
    return xs[keep], np.maximum(rs[keep], 0.5)


def ribbon(xo, ro, xi, ri, th):
    """The cut face of the wall at angle th, between the outer profile
    (xo, ro) and the inner one (xi, ri), which have the same number of points."""
    import pyvista as pv
    X = np.stack([xo, xi], axis=1)[:, :, None]
    Rr = np.stack([ro, ri], axis=1)[:, :, None]
    g = pv.StructuredGrid(X, Rr * math.cos(th), Rr * math.sin(th))
    return g.extract_surface(algorithm="dataset_surface").triangulate()


def wall(th0, th1, x0=-1e9, x1=1e9, nt=120):
    """A solid-looking piece of the tank wall between angles th0 and th1 and
    between x0 and x1: outer and inner surfaces and the two cut faces."""
    xo, ro = profile(RO, x0, x1)
    xi, ri = profile(R, x0, x1)
    m = revolve(xo, ro, th0, th1, nt).merge(revolve(xi, ri, th0, th1, nt))
    if abs((th1 - th0) - 2 * math.pi) > 1e-6:
        m = m.merge(ribbon(xo, ro, xi, ri, th0)).merge(ribbon(xo, ro, xi, ri, th1))
    return m.compute_normals(split_vertices=True, feature_angle=50, auto_orient_normals=False)


def tube_through(points, radius, closed=False):
    import pyvista as pv
    return pv.lines_from_points(np.asarray(points, float), close=closed).tube(
        radius=radius, n_sides=16)


def ring(x, r, n=120):
    th = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.c_[np.full(n, x), r * np.cos(th), r * np.sin(th)]


SEAM_TH = math.pi            # the long seam runs along the front (-y), mid-height
SEAM_Y = RO * math.cos(SEAM_TH)


def welds():
    pts = np.c_[np.linspace(-HALF_L, HALF_L, 40), np.full(40, SEAM_Y - 1.0), np.zeros(40)]
    return {"long": tube_through(pts, 5.0),
            "girth_l": tube_through(ring(-HALF_L, RO + 1.0), 5.0, closed=True),
            "girth_r": tube_through(ring(HALF_L, RO + 1.0), 5.0, closed=True)}


def compressor_parts():
    """The illustrative compressor that sits on the tank, by name."""
    import pyvista as pv
    z0 = TOP + 12
    p = {}
    p["saddles"] = (pv.Box(bounds=(-170, -130, -70, 70, TOP - 20, z0))
                    .merge(pv.Box(bounds=(130, 170, -70, 70, TOP - 20, z0))))
    p["plate"] = pv.Box(bounds=(-230, 230, -120, 120, z0, z0 + 10))
    zc = z0 + 10 + 68
    p["motor"] = (pv.Cylinder(center=(-90, 0, zc), direction=(1, 0, 0), radius=66,
                              height=170, resolution=60)
                  .merge(pv.Cylinder(center=(-190, 0, zc), direction=(1, 0, 0), radius=56,
                                     height=30, resolution=60))
                  .merge(pv.Box(bounds=(-150, -40, -40, 40, z0 + 10, zc - 40))))
    pump = pv.Box(bounds=(50, 180, -55, 55, z0 + 10, z0 + 90))
    for i in range(6):
        pump = pump.merge(pv.Cylinder(center=(115, 0, z0 + 100 + 12 * i), direction=(0, 0, 1),
                                      radius=58, height=5, resolution=40))
    pump = pump.merge(pv.Cylinder(center=(115, 0, z0 + 125), direction=(0, 0, 1), radius=38,
                                  height=80, resolution=40))
    pump = pump.merge(pv.Box(bounds=(70, 160, -45, 45, z0 + 165, z0 + 195)))
    p["pump"] = pump
    p["belt guard"] = pv.Box(bounds=(-110, 150, 62, 92, z0 + 20, z0 + 160))
    p["gauge"] = (pv.Cylinder(center=(200, -95, z0 + 40), direction=(0, 0, 1), radius=7,
                              height=60)
                  .merge(pv.Cylinder(center=(200, -95, z0 + 85), direction=(0, 1, 0),
                                     radius=32, height=18, resolution=50)))
    p["gauge face"] = pv.Disc(center=(200, -105, z0 + 85), normal=(0, -1, 0), inner=0,
                              outer=27, c_res=50)
    wx, wr = -HALF_L + 40, 72.0
    wz = GROUND + wr
    wheels = None
    for s in (1, -1):
        w = pv.Cylinder(center=(wx, s * (RO + 45), wz), direction=(0, 1, 0), radius=wr,
                        height=40, resolution=60)
        wheels = w if wheels is None else wheels.merge(w)
    p["wheels"] = wheels
    p["hubs"] = (pv.Cylinder(center=(wx, 0, wz), direction=(0, 1, 0), radius=12,
                             height=2 * RO + 140)
                 .merge(pv.Box(bounds=(wx - 20, wx + 20, -RO + 30, RO - 30, wz, -RO + 40))))
    p["foot"] = (pv.Box(bounds=(HALF_L - 70, HALF_L - 30, -130, 130, GROUND + 20, -RO + 50))
                 .merge(pv.Box(bounds=(HALF_L - 75, HALF_L - 25, -140, 140, GROUND,
                                       GROUND + 20))))
    hx = HALF_L + 40
    p["handle"] = tube_through([(170, -110, z0 + 10), (hx + 60, -110, z0 + 170),
                                (hx + 60, 110, z0 + 170), (170, 110, z0 + 10)], 11)
    return p


PART_COLORS = {"saddles": DARK, "plate": DARK, "motor": "#1f4e79", "pump": "#2b2b2b",
               "belt guard": "#c9302c", "gauge": "#4b5563", "gauge face": "#f8fafc",
               "wheels": "#1a1a1a", "hubs": "#6b7280", "foot": "#1a1a1a",
               "handle": "#6b7280"}


# ------------------------------------------------------------------ arrows
def glyphs(points, vectors, length, shaft=0.06, tip=0.34, tip_r=0.14):
    """Arrows of one length at points along vectors, as a single mesh."""
    import pyvista as pv
    pts = pv.PolyData(np.asarray(points, float))
    pts["v"] = np.asarray(vectors, float)
    arrow = pv.Arrow(start=(0, 0, 0), direction=(1, 0, 0), scale=1.0, tip_length=tip,
                     tip_radius=tip_r, shaft_radius=shaft, tip_resolution=20,
                     shaft_resolution=12)
    return pts.glyph(orient="v", scale=False, factor=length, geom=arrow)


CUT_TH0, CUT_TH1 = math.radians(95), math.radians(172)   # the quarter cut away in part 3


def pressure_inside():
    """Pressure arrows on the inside of the tank where the cutaway shows it:
    the back and bottom of the shell and the right cap."""
    pts, vec = [], []
    for x in np.linspace(-HALF_L + 40, HALF_L - 40, 6):
        for th in np.r_[np.linspace(math.radians(-150), math.radians(80), 8)]:
            n = np.array([0, math.cos(th), math.sin(th)])
            pts.append(np.array([x, 0, 0]) + (R - P_LEN - 3) * n)
            vec.append(n)
    return glyphs(pts, vec, P_LEN, shaft=0.07, tip=0.4, tip_r=0.17)


SEC = 200.0                  # half-length of shell in the lengthwise cut
LIFT = 130.0


def cut1_meshes():
    xs = np.linspace(-SEC, SEC, 30)
    out = {}
    for name, th0, th1 in (("top", 0.0, math.pi), ("bottom", math.pi, 2 * math.pi)):
        xo, ro = xs, np.full_like(xs, RO)
        xi, ri = xs, np.full_like(xs, R)
        m = revolve(xo, ro, th0, th1, 80).merge(revolve(xi, ri, th0, th1, 80))
        m = m.merge(ribbon(xo, ro, xi, ri, th0)).merge(ribbon(xo, ro, xi, ri, th1))
        # end rings so the half reads as a solid half-pipe
        out[name] = m.compute_normals(split_vertices=True, feature_angle=50,
                                      auto_orient_normals=False)
    pts, vec = [], []
    for x in np.linspace(-SEC + 30, SEC - 30, 6):
        for th in np.linspace(0.25, math.pi - 0.25, 7):
            n = np.array([0, math.cos(th), math.sin(th)])
            pts.append(np.array([x, 0, 0]) + (R - P_LEN - 3) * n)
            vec.append(n)
    out["p"] = glyphs(pts, vec, P_LEN, shaft=0.07, tip=0.4, tip_r=0.17)
    pts = [np.array((x, s * (R + T / 2), -2.0)) for x in np.linspace(-SEC + 20, SEC - 20, 7)
           for s in (1, -1)]
    out["f"] = glyphs(pts, [(0, 0, -1)] * len(pts), F_LEN)
    return out


SLIDE = 200.0


def cut2_meshes():
    """The right cap cut off at its rim (x = HALF_L), and the rest of the tank."""
    out = {"cap": wall(0, 2 * math.pi, x0=HALF_L - 1e-6),
           "rest": wall(0, 2 * math.pi, x1=HALF_L + 1e-6)}
    pts, vec = [], []
    c = np.array([HALF_L, 0, 0])
    for phi, nphi in ((0.0, 1), (math.radians(32), 8), (math.radians(62), 12)):
        for a in np.linspace(0, 2 * math.pi, nphi, endpoint=False):
            n = np.array([math.cos(phi), math.sin(phi) * math.cos(a), math.sin(phi) * math.sin(a)])
            pts.append(c + (R - P_LEN * 1.3 - 3) * n)
            vec.append(n)
    out["p"] = glyphs(pts, vec, P_LEN * 1.3, shaft=0.07, tip=0.4, tip_r=0.17)
    pts = [np.array([HALF_L - 2.0, (R + T / 2) * math.cos(a), (R + T / 2) * math.sin(a)])
           for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
    out["f"] = glyphs(pts, [(-1, 0, 0)] * len(pts), F_LEN)
    return out


# -------------------------------------------------------------------- scene
def build_scene(size):
    pl = ak.plotter(size)
    sc = dict(pl=pl, acts={})

    def add(key, mesh, **kw):
        kw.setdefault("smooth_shading", True)
        kw.setdefault("specular", 0.3)
        kw.setdefault("specular_power", 20)
        sc["acts"][key] = pl.add_mesh(mesh, render=False, **kw)

    add("tank:shell", wall(0, 2 * math.pi), color=STEEL)
    for name, m in welds().items():
        add("weld:" + name, m, color=WELD)
    for name, m in compressor_parts().items():
        add("comp:" + name, m, color=PART_COLORS[name])
    add("cut:shell", wall(CUT_TH1 - 2 * math.pi, CUT_TH0), color=STEEL)
    add("cut:p", pressure_inside(), color=PRESS, smooth_shading=False)
    import pyvista as pv
    add("cut:dim", tube_through([(0, -R, -R * 0.0 - 0.0), (0, R, 0)], 1.6), color=ak.INK,
        smooth_shading=False)
    for s in (1, -1):
        add(f"cut:tick{s}", pv.Cylinder(center=(0, s * (R - 1), 0), direction=(0, 0, 1),
                                        radius=1.6, height=24), color=ak.INK)
    c1 = cut1_meshes()
    add("c1:top", c1["top"], color=STEEL)
    add("c1:bottom", c1["bottom"], color=STEEL)
    add("c1:p", c1["p"], color=PRESS, smooth_shading=False)
    add("c1:f", c1["f"], color=ak.TENSION, smooth_shading=False)
    c2 = cut2_meshes()
    add("c2:rest", c2["rest"], color=STEEL)
    add("c2:cap", c2["cap"], color=STEEL)
    add("c2:p", c2["p"], color=PRESS, smooth_shading=False)
    add("c2:f", c2["f"], color=ak.TENSION, smooth_shading=False)
    return sc


SEGMENTS = [
    (0.0, 6.0, "comp", "A shop air compressor"),
    (6.0, 13.0, "tank", "The tank: shell, caps, welds"),
    (13.0, 21.0, "cut", "Pressure inside, wall thickness unknown"),
    (21.0, 29.0, "cut1", "Half the shell, cut lengthwise"),
    (29.0, 37.0, "cut2", "One cap, cut at its rim"),
    (37.0, 42.0, "seams", "Which seam carries more stress?"),
]

CAM_COMP = ((700.0, -1850.0, 900.0), (0.0, 0.0, 60.0), (0, 0, 1), 30.0)
CAM_TANK = ((420.0, -1500.0, 560.0), (0.0, 0.0, 0.0), (0, 0, 1), 30.0)
CAM_CUT = ((380.0, -1300.0, 560.0), (0.0, 0.0, -10.0), (0, 0, 1), 30.0)
CAM_CUT1 = ((1150.0, -680.0, 420.0), (0.0, 0.0, 60.0), (0, 0, 1), 30.0)
CAM_CUT2 = ((-150.0, -1050.0, 420.0), (440.0, 0.0, -10.0), (0, 0, 1), 30.0)


def camera(t, kind, t0, t1):
    if kind == "comp":
        return ak.lerp_cam(CAM_COMP, CAM_COMP, 0)
    if kind == "tank":
        return ak.lerp_cam(CAM_COMP, CAM_TANK, ak.phase(t, t0, t0 + 2.0))
    if kind == "cut":
        return ak.lerp_cam(CAM_TANK, CAM_CUT, ak.phase(t, t0, t0 + 2.0))
    if kind == "cut1":
        return ak.lerp_cam(CAM_CUT, CAM_CUT1, ak.phase(t, t0, t0 + 2.0))
    if kind == "cut2":
        return ak.lerp_cam(CAM_CUT1, CAM_CUT2, ak.phase(t, t0, t0 + 2.0))
    if kind == "seams":
        return ak.lerp_cam(CAM_CUT2, CAM_TANK, ak.phase(t, t0, t0 + 2.0))
    raise ValueError(kind)


def show(sc, prefix, on=True):
    for key, a in sc["acts"].items():
        if key.startswith(prefix):
            a.visibility = on


def fade_in(sc, key, t, ta, tb):
    sc["acts"][key].visibility = t > ta
    sc["acts"][key].prop.opacity = ak.phase(t, ta, tb)


def render_3d(sc, t, kind, t0, t1, k=1.0):
    pl = sc["pl"]
    for a in sc["acts"].values():
        a.visibility = False
        a.prop.opacity = 1.0
        a.position = (0, 0, 0)
    if kind == "comp":
        show(sc, "tank:")
        show(sc, "weld:")
        show(sc, "comp:")
    if kind == "tank":
        show(sc, "tank:")
        show(sc, "weld:")
        u = 1 - ak.phase(t, t0, t0 + 1.6)
        show(sc, "comp:", u > 0.02)
        for key, a in sc["acts"].items():
            if key.startswith("comp:"):
                a.prop.opacity = u
                a.position = (0, 0, 220 * (1 - u))
    if kind == "cut":
        u = ak.phase(t, t0 + 0.8, t0 + 2.0)
        show(sc, "tank:", u < 0.98)
        sc["acts"]["tank:shell"].prop.opacity = 1 - u
        show(sc, "cut:shell")
        fade_in(sc, "cut:p", t, t0 + 2.2, t0 + 3.0)
        for key in ("cut:dim", "cut:tick1", "cut:tick-1"):
            fade_in(sc, key, t, t0 + 3.2, t0 + 3.8)
    if kind == "cut1":
        show(sc, "c1:")
        lift = ak.phase(t, t0 + 1.5, t0 + 3.5)
        for key in ("c1:top", "c1:p", "c1:f"):
            sc["acts"][key].position = (0, 0, LIFT * lift)
        fade_in(sc, "c1:p", t, t0 + 3.0, t0 + 3.8)
        fade_in(sc, "c1:f", t, t0 + 4.4, t0 + 5.2)
    if kind == "cut2":
        show(sc, "c2:")
        sl = ak.phase(t, t0 + 1.0, t0 + 3.0)
        for key in ("c2:cap", "c2:p", "c2:f"):
            sc["acts"][key].position = (SLIDE * sl, 0, 0)
        sc["acts"]["c2:rest"].prop.opacity = 1 - 0.85 * ak.phase(t, t0 + 2.6, t0 + 3.4)
        sc["acts"]["c2:cap"].prop.opacity = 1 - 0.55 * ak.phase(t, t0 + 2.6, t0 + 3.4)
        fade_in(sc, "c2:p", t, t0 + 3.0, t0 + 3.8)
        fade_in(sc, "c2:f", t, t0 + 4.4, t0 + 5.2)
    if kind == "seams":
        show(sc, "tank:")
        show(sc, "weld:")
        sc["acts"]["tank:shell"].prop.opacity = 0.35 + 0.65 * (1 - ak.phase(t, t0, t0 + 1.0))
    ak.set_camera(pl, camera(t, kind, t0, t1))
    img = ak.snapshot(pl)
    annotate(img, sc, t, kind, t0, t1, k)
    return img


def card(img, lines, xy, k=1.0, alpha=1.0, size=24):
    """A small white card of plain text lines at pixel xy (top left)."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    d = ImageDraw.Draw(layer, "RGBA")
    f = ak.font(round(size * k))
    w = max(d.textlength(s, font=f) for s in lines) + 32 * k
    h = len(lines) * size * 1.35 * k + 22 * k
    x0, y0 = xy[0] * k, xy[1] * k
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=10 * k, fill=(255, 255, 255, 235),
                        outline=(216, 221, 232, 255), width=max(1, round(2 * k)))
    for i, s in enumerate(lines):
        d.text((x0 + 16 * k, y0 + 11 * k + i * size * 1.35 * k), s, fill=ak.INK, font=f)
    img.paste(Image.blend(img, layer, alpha))


def annotate(img, sc, t, kind, t0, t1, k):
    pl = sc["pl"]
    if kind == "comp":
        a = ak.phase(t, t0 + 0.8, t0 + 1.6) * (1 - ak.phase(t, t1 - 0.7, t1 - 0.2))
        z0 = TOP + 12
        ak.callout(img, pl, (-40, -RO * 0.8, -RO * 0.55), -10, 120, "tank", k=k, alpha=a)
        ak.callout(img, pl, (-130, -60, z0 + 120), -70, -80, "motor", k=k, alpha=a)
        ak.callout(img, pl, (115, -50, z0 + 150), 40, -100, "pump", k=k, alpha=a)
        ak.callout(img, pl, (200, -110, z0 + 80), 150, 50, "pressure gauge", k=k, alpha=a)
        ak.callout(img, pl, (-HALF_L + 40, -(RO + 65), GROUND + 72), -90, 40, "wheel", k=k,
                   alpha=a)
    if kind == "tank":
        a = ak.phase(t, t0 + 2.0, t0 + 2.8) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        b = ak.phase(t, t0 + 3.2, t0 + 4.0) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (-120, -RO * 0.6, RO * 0.8), -40, -80, "shell", k=k, alpha=a)
        cap = HALF_L + RO * 0.75
        ak.callout(img, pl, (cap, -RO * 0.5, RO * 0.4), 60, -90, "hemispherical cap", k=k,
                   alpha=a)
        ak.callout(img, pl, (60, SEAM_Y - 5, 0), 30, 110, "long seam", color="#9a6700", k=k,
                   alpha=b)
        ak.callout(img, pl, (-HALF_L, -RO * 0.5, -RO * 0.87), -60, 80, "girth seam",
                   color="#9a6700", k=k, alpha=b)
        ak.callout(img, pl, (HALF_L, -RO * 0.3, -RO * 0.95), 70, 70, "girth seam",
                   color="#9a6700", k=k, alpha=b)
    if kind == "cut":
        a = ak.phase(t, t0 + 2.4, t0 + 3.0)
        ak.callout(img, pl, (HALF_L - 40, R * 0.3, R * 0.55), 110, -60, "pressure 1.0 MPa",
                   color=PRESS, k=k, alpha=a)
        b = ak.phase(t, t0 + 3.4, t0 + 4.0)
        ak.callout(img, pl, (0, R * 0.25, 0), -140, -150, "inside diameter 300 mm", k=k,
                   alpha=b)
        c = ak.phase(t, t0 + 4.4, t0 + 5.0)
        ax, ay = math.cos(CUT_TH1), math.sin(CUT_TH1)
        ak.callout(img, pl, (-HALF_L * 0.55, (R + T / 2) * ax, (R + T / 2) * ay), -80, 90,
                   "t = ?", color=ak.TENSION, k=k, size=34, alpha=c)
        card(img, ["stock sheet, mm:", "1.2  1.6  2.0  2.5  3.0"], (930, 440), k=k,
             alpha=ak.phase(t, t0 + 5.2, t0 + 5.8))
    if kind == "cut1" and t > t0 + 3.2:
        a = ak.phase(t, t0 + 3.2, t0 + 3.8)
        ak.callout(img, pl, (SEC - 30, 0, LIFT + R - P_LEN - 8), 110, -70, "pressure",
                   color=PRESS, k=k, alpha=a)
        if t > t0 + 4.6:
            b = ak.phase(t, t0 + 4.6, t0 + 5.3)
            ak.callout(img, pl, (SEC - 20, -(R + T / 2), LIFT - F_LEN * 0.6), -110, 70,
                       "wall force", color=ak.TENSION, k=k, alpha=b)
            ak.callout(img, pl, (SEC - 20, (R + T / 2), LIFT - F_LEN * 0.9), 90, 50,
                       "wall force", color=ak.TENSION, k=k, alpha=b)
    if kind == "cut2" and t > t0 + 3.2:
        a = ak.phase(t, t0 + 3.2, t0 + 3.8)
        ak.callout(img, pl, (SLIDE + HALF_L + R * 0.6, 0, R * 0.45), 70, -90, "pressure",
                   color=PRESS, k=k, alpha=a)
        if t > t0 + 4.6:
            ak.callout(img, pl, (SLIDE + HALF_L - F_LEN * 0.6, -(R + T / 2) * 0.38,
                                 -(R + T / 2) * 0.92), -40, 90, "wall force around the rim",
                       color=ak.TENSION, k=k, alpha=ak.phase(t, t0 + 4.6, t0 + 5.3))
    if kind == "seams":
        a = ak.phase(t, t0 + 1.6, t0 + 2.3)
        ak.callout(img, pl, (60, SEAM_Y - 5, 0), 30, 110, "long seam", color="#9a6700", k=k,
                   alpha=a)
        ak.callout(img, pl, (HALF_L, -RO * 0.3, -RO * 0.95), 70, 70, "girth seam",
                   color="#9a6700", k=k, alpha=a)
        ak.callout(img, pl, (-HALF_L, -RO * 0.5, -RO * 0.87), -60, 80, "girth seam",
                   color="#9a6700", k=k, alpha=a)


# ------------------------------------------------------------------- render
def draw(sc):
    def f(t, kind, t0, t1, k):
        return render_3d(sc, t, kind, t0, t1, k)
    return f


POSTER_T = 12.5


def render(preview=None):
    sc = build_scene(ak.VIEW)
    f = draw(sc)
    if preview:
        d = ak.preview_dir(NAME)
        for t in preview:
            t0, t1, kind, text = ak.segment(SEGMENTS, t)
            ak.caption(f(t, kind, t0, t1, 1.0), text).save(d / f"{t:05.2f}.png")
        print("previews in", d)
        return
    t0, t1, kind, _ = ak.segment(SEGMENTS, POSTER_T)
    f(POSTER_T, kind, t0, t1, 1.0).save(HERE / f"{NAME}-poster.png")
    print("wrote", f"{NAME}-poster.png")
    ak.encode(ak.run_frames(SEGMENTS, f), HERE / f"{NAME}.mp4")
    sc["pl"].close()


if __name__ == "__main__":
    if "--preview" in sys.argv:
        render([float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")])
    else:
        render()
    sys.stdout.flush()
    import os
    os._exit(0)
