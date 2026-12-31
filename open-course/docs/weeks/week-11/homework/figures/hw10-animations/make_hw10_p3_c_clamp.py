#!/usr/bin/env python3
"""Homework 10, the C-clamp frame problem (curved beam): a C-clamp in 3D, the
screw turning until the swivel pad closes on the workpiece, the pair of
clamping forces on the jaws, then section A-A at the back of the C, cut open,
with its dimensions and the givens.

    xvfb-run -a python make_hw10_p3_c_clamp.py                    # MP4 and poster
    xvfb-run -a python make_hw10_p3_c_clamp.py --preview 4,14,21,30,38

Needs cadquery, pyvista, matplotlib, pillow and imageio-ffmpeg; PyVista renders
off screen, which on a Linux runner needs a virtual display (xvfb-run). Units
are millimetres. Built with scripts/friday_preview/anim_kit.py and laid out
like make_hw9_p4_press_column.py in the Week 10 homework animations.

The file is named p3 at the request of the session that made it; on this
branch the problem is Problem 4 of canvas-weekly/Week 11/Homework/README.md.
The frame follows the problem's own sketch (figures/hw10-p4-cclamp.png): a U
open to the right, a semicircular back about the center of curvature with
r_i = 10 mm and r_o = 30 mm, a rectangular section b = 8 mm thick and
h = 20 mm deep, and the screw centerline 40 mm from the inner surface at
section A-A. The screw, swivel pad, handle and workpiece are illustrative.

Only the problem statement is shown: the clamp, the 2.0 kN pair of forces on
the jaws along the screw line, section A-A, r_i, r_o, b, h, the 40 mm, the
material and S_y = 530 MPa. No neutral axis, eccentricity, moment, stress,
stress color, factor of safety or ratio appears, and the cut is shown without
the internal force and moment (drawing those is part b).

What it shows, in order:

1. the clamp, labeled: frame, screw, handle, swivel pad, anvil and
   workpiece; the handle turns and the pad comes down onto the workpiece;
2. the screw, pad and workpiece fade, leaving the frame as in the problem
   sketch, and the workpiece's push appears as two 2.0 kN arrows along the
   screw centerline, pointing the jaws apart;
3. a closer look at the back of the C: section A-A marked across it, and the
   center of curvature;
4. the upper half lifts away and the cut face shows a rectangle, dimensioned:
   r_i, r_o, h, b and the 40 mm from the inner surface to the screw line;
5. the section with the givens on a card.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts" / "friday_preview"))
import anim_kit as ak  # noqa: E402

HERE = Path(__file__).resolve().parent
NAME = "hw10-p3-c-clamp"

# ------------------------------------------------------------- dimensions, mm
RI, RO = 10.0, 30.0                    # the back of the C, about C at the origin
B_T = 8.0                              # frame thickness, out of the plane (z)
X_SCREW = 30.0                         # screw centerline: 40 mm from the inner surface at A-A
R_BOSS, H_BOSS = 8.0, 24.0             # threaded boss on the top arm, anvil boss below
R_SCREW, R_ROOT, PITCH, L_SCREW = 4.0, 3.3, 1.5, 62.0
R_PAD, T_PAD = 6.5, 3.0
Y_ANVIL = -RI + 2.0                    # anvil face
PLATE = (3.0, 3.0)                     # two plates, clamped
Y_PAD_OPEN = 6.5                       # pad underside, open
Y_PAD_SHUT = Y_ANVIL + sum(PLATE)      # pad underside on the workpiece
LIFT = 34.0                            # the upper half lifts this far in the cut
FORCE = "#1d4ed8"                      # the problem sketch's force blue
RED = "#b91c1c"


# ------------------------------------------------------------ CadQuery parts
def frame_solid():
    import cadquery as cq
    ring = (cq.Workplane("XY").workplane(offset=-B_T / 2).circle(RO).circle(RI)
            .extrude(B_T).val())
    back = ring.cut(cq.Solid.makeBox(RO + 2, 2 * RO + 4, B_T + 2,
                                     cq.Vector(0, -RO - 2, -B_T / 2 - 1)))
    top = cq.Solid.makeBox(X_SCREW, RO - RI, B_T, cq.Vector(0, RI, -B_T / 2))
    bot = cq.Solid.makeBox(X_SCREW, RO - RI, B_T, cq.Vector(0, -RO, -B_T / 2))
    boss_t = cq.Solid.makeCylinder(R_BOSS, H_BOSS, cq.Vector(X_SCREW, RI, 0), cq.Vector(0, 1, 0))
    boss_b = cq.Solid.makeCylinder(R_BOSS, H_BOSS, cq.Vector(X_SCREW, -RI - H_BOSS, 0),
                                   cq.Vector(0, 1, 0))
    anvil = cq.Solid.makeCylinder(R_PAD, Y_ANVIL + RI, cq.Vector(X_SCREW, -RI, 0),
                                  cq.Vector(0, 1, 0))
    f = back.fuse(top).fuse(bot).fuse(boss_t).fuse(boss_b).fuse(anvil)
    f = f.cut(cq.Solid.makeCylinder(R_SCREW, H_BOSS + 4, cq.Vector(X_SCREW, RI - 2, 0),
                                    cq.Vector(0, 1, 0)))
    return f.clean()


def halves(f):
    import cadquery as cq
    upper = f.cut(cq.Solid.makeBox(300, 300, 60, cq.Vector(-150, -300, -30)))
    lower = f.cut(cq.Solid.makeBox(300, 300, 60, cq.Vector(-150, 0, -30)))
    return upper, lower


def screw_solid():
    """The threaded screw along +y from its lower end at the origin."""
    import cadquery as cq
    pts = [(0.0, 0.0), (R_ROOT, 0.0)]
    y = 1.0
    while y + PITCH < L_SCREW - 7:
        pts += [(R_SCREW, y + PITCH / 2), (R_ROOT, y + PITCH)]
        y += PITCH
    pts += [(R_ROOT, L_SCREW - 7), (R_ROOT + 0.6, L_SCREW - 6), (R_ROOT + 0.6, L_SCREW),
            (0.0, L_SCREW)]
    return cq.Workplane("XY").polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0)).val()


def handle_solid():
    """The sliding bar through the screw head, about the origin, along z."""
    import cadquery as cq
    bar = cq.Solid.makeCylinder(1.8, 56, cq.Vector(0, 0, -28), cq.Vector(0, 0, 1))
    for z in (-28, 28):
        bar = bar.fuse(cq.Solid.makeSphere(3.2, cq.Vector(0, 0, z)))
    return bar


def pad_solid():
    import cadquery as cq
    p = cq.Solid.makeCylinder(R_PAD, T_PAD, cq.Vector(0, 0, 0), cq.Vector(0, 1, 0))
    return p.fuse(cq.Solid.makeCylinder(2.6, 2.4, cq.Vector(0, T_PAD, 0), cq.Vector(0, 1, 0)))


def plates():
    import cadquery as cq
    out, y = [], Y_ANVIL
    for t in PLATE:
        out.append(cq.Solid.makeBox(82, t, 44, cq.Vector(14, y, -22)))
        y += t
    return out


# --------------------------------------------------------------------- scene
COLORS = dict(frame="#9aa3ad", upper="#9aa3ad", lower="#9aa3ad", screw="#d7dce2",
              handle="#d7dce2", pad="#4b5563", plate0="#e8a33d", plate1="#f3c97a")


def build_scene(size):
    import pyvista as pv
    pl = ak.plotter(size)
    f = frame_solid()
    up, lo = halves(f)
    solids = dict(frame=f, upper=up, lower=lo, screw=screw_solid(), handle=handle_solid(),
                  pad=pad_solid())
    for i, p in enumerate(plates()):
        solids[f"plate{i}"] = p
    scene = dict(pl=pl, acts={})
    for name, solid in solids.items():
        mesh, edges = ak.to_mesh(solid, 0.08, 0.1)
        acts = [pl.add_mesh(mesh, color=COLORS[name], smooth_shading=True, specular=0.3,
                            specular_power=25, render=False)]
        if edges.n_points:
            acts.append(pl.add_mesh(edges, color=ak.INK, line_width=1.0, render=False))
        scene["acts"][name] = acts
    # the cut face of the lower half, lighter so it reads as a section
    q = pv.PolyData(np.array([(-RO, 0.06, -B_T / 2), (-RI, 0.06, -B_T / 2),
                              (-RI, 0.06, B_T / 2), (-RO, 0.06, B_T / 2)]),
                    faces=np.array([4, 0, 1, 2, 3]))
    scene["face"] = [pl.add_mesh(q, color="#c3ccd6", ambient=0.25, diffuse=0.55, specular=0.0,
                                 render=False)]
    # the two clamping forces (rebuilt each frame as they grow)
    scene["arr"] = [ak.arrow_mesh((X_SCREW, Y_TAIL[0], 0), (0, 1, 0), 1.0),
                    ak.arrow_mesh((X_SCREW, Y_TAIL[1], 0), (0, -1, 0), 1.0)]
    scene["arr_a"] = [pl.add_mesh(a, color=FORCE, smooth_shading=True, render=False)
                      for a in scene["arr"]]
    return scene


# ------------------------------------------------------------------- timing
SEGMENTS = [
    (0.0, 9.0, "assembly", "A C-clamp tightened on a workpiece"),
    (9.0, 16.5, "force", "The workpiece pushes the jaws apart"),
    (16.5, 23.5, "section", "Section A-A at the back"),
    (23.5, 32.5, "cut", "Cut at A-A: a rectangle"),
    (32.5, 40.0, "givens", "The givens at section A-A"),
]
Y_TAIL = (1.2, 0.8)                    # the two arrows start at the middle of the gap
ARROW_L = RI - Y_TAIL[0]               # and end on the jaws: the boss underside, the anvil


def cam(focal, direction, dist, angle=30.0):
    v = ak.unit(*direction)
    return (tuple(np.array(focal, float) + dist * v), tuple(float(c) for c in focal),
            (0.0, 1.0, 0.0), angle)


CAM_ASM = cam((24.0, 14.0, 0.0), (0.42, 0.30, 0.86), 300)
CAM_FORCE = cam((12.0, 0.0, 0.0), (0.30, 0.20, 0.93), 168)
CAM_SEC = cam((-4.0, 2.0, 0.0), (-0.42, 0.34, 0.84), 190)
CAM_CUT = cam((1.0, -2.0, -17.0), (-0.22, 0.72, 0.66), 152)
CAM_GIV = cam((7.0, -2.0, -17.0), (-0.22, 0.72, 0.66), 162)


def camera(t, kind, t0, t1):
    if kind == "assembly":
        return CAM_ASM
    if kind == "force":
        return ak.lerp_cam(CAM_ASM, CAM_FORCE, ak.phase(t, t0, t0 + 2.0))
    if kind == "section":
        return ak.lerp_cam(CAM_FORCE, CAM_SEC, ak.phase(t, t0, t0 + 2.5))
    if kind == "cut":
        return ak.lerp_cam(CAM_SEC, CAM_CUT, ak.phase(t, t0 + 0.3, t0 + 3.0))
    if kind == "givens":
        return ak.lerp_cam(CAM_CUT, CAM_GIV, ak.phase(t, t0, t0 + 2.0))
    raise ValueError(kind)


def travel(t, kind):
    """Screw travel, 0 open to 1 on the workpiece."""
    return ak.phase(t, 2.0, 7.5) if kind == "assembly" else 1.0


def tf(rot_y=0.0, move=(0.0, 0.0, 0.0)):
    c, s = math.cos(rot_y), math.sin(rot_y)
    m = np.eye(4)
    m[:3, :3] = [[c, 0, s], [0, 1, 0], [-s, 0, c]]
    m[:3, 3] = move
    return m


def render_3d(scene, t, kind, t0, t1, k=1.0):
    pl = scene["pl"]
    s = travel(t, kind)
    y_pad = Y_PAD_OPEN + (Y_PAD_SHUT - Y_PAD_OPEN) * s
    y_screw = y_pad + T_PAD + 2.0
    turn = 2.5 * 2 * math.pi * s
    gone = (ak.phase(t, t0 + 0.3, t0 + 1.8) if kind == "force" else
            (0.0 if kind == "assembly" else 1.0))
    cut = kind in ("cut", "givens")
    lift = LIFT * ak.phase(t, t0 + 0.3, t0 + 2.6) if kind == "cut" else LIFT
    fade_up = ak.phase(t, t0 + 1.0, t0 + 2.6) if kind == "cut" else 1.0
    for name, acts in scene["acts"].items():
        for a in acts:
            if name == "frame":
                a.visibility = not cut
            elif name == "lower":
                a.visibility = cut
            elif name == "upper":
                a.visibility = kind == "cut" and fade_up < 0.98
                a.position = (0, lift, 0)
                a.prop.opacity = 1 - fade_up
            else:
                a.visibility = gone < 0.98
                a.prop.opacity = 1 - gone
                if name == "screw":
                    a.position = (X_SCREW, y_screw, 0)
                elif name == "pad":
                    a.position = (X_SCREW, y_pad, 0)
                elif name == "handle":
                    a.user_matrix = tf(turn, (X_SCREW, y_screw + L_SCREW - 3.0, 0))
    for a in scene["face"]:
        a.visibility = cut and lift > 2.0
    g = ak.phase(t, t0 + 1.8, t0 + 2.8) if kind == "force" else 0.0
    for i, (mesh, act) in enumerate(zip(scene["arr"], scene["arr_a"])):
        act.visibility = g > 0.02
        if g > 0.02:
            L = ARROW_L * g
            start = (X_SCREW, Y_TAIL[i], 0)
            mesh.copy_from(ak.arrow_mesh(start, (0, 1, 0) if i == 0 else (0, -1, 0), L,
                                         shaft=min(0.3, 0.95 / L), tip_len=min(0.6, 3.6 / L),
                                         tip_r=min(0.6, 2.5 / L)))
    ak.set_camera(pl, camera(t, kind, t0, t1))
    img = ak.snapshot(pl)
    annotate(img, scene, t, kind, t0, t1, k, y_pad, y_screw, g, lift)
    return img


# ------------------------------------------------------------- annotations
def rich(d, xy, parts, size, color=ak.INK, anchor="l", k=1.0):
    """Text whose parts are (text, subscript?) pairs, the subscripts drawn
    smaller and lower by hand, with a white halo. xy: the left, centre or
    right (anchor l, m, r) of the line, at its vertical middle."""
    big, small = ak.font(round(size * k)), ak.font(round(size * 0.66 * k))
    widths = [d.textlength(txt, font=small if sub else big) for txt, sub in parts]
    x = xy[0] - {"l": 0, "m": sum(widths) / 2, "r": sum(widths)}[anchor]
    base = xy[1] + 0.36 * size * k
    for (txt, sub), w in zip(parts, widths):
        d.text((x, base + (0.22 * size * k if sub else 0)), txt, fill=color,
               font=small if sub else big, anchor="ls", stroke_width=round(4 * k),
               stroke_fill="white")
        x += w


class Layer:
    """Draw on a copy, then blend it in at alpha."""

    def __init__(self, img, alpha):
        from PIL import ImageDraw
        self.img, self.alpha = img, alpha
        self.layer = img.copy() if alpha < 1 else img
        self.d = ImageDraw.Draw(self.layer)

    def done(self):
        from PIL import Image
        if self.alpha < 1:
            self.img.paste(Image.blend(self.img, self.layer, self.alpha))


def dashed(d, a, b, color, width, k, dash=12, gap=8):
    a, b = np.array(a, float), np.array(b, float)
    L = np.linalg.norm(b - a)
    if L < 1:
        return
    u = (b - a) / L
    s = 0.0
    while s < L:
        e = min(s + dash * k, L)
        d.line([tuple(a + s * u), tuple(a + e * u)], fill=color, width=width)
        s = e + gap * k


def dim(d, pl, p0, p1, k):
    """A plain dimension line between two 3D points with end ticks square to
    it on screen (no arrowheads: arrows in these clips are only forces)."""
    a, b = np.array(ak.project(pl, p0)), np.array(ak.project(pl, p1))
    u = (b - a) / max(np.linalg.norm(b - a), 1e-6)
    n = np.array([-u[1], u[0]]) * 9 * k
    w = max(2, round(2.5 * k))
    d.line([tuple(a), tuple(b)], fill=ak.INK, width=w)
    for p in (a, b):
        d.line([tuple(p - n), tuple(p + n)], fill=ak.INK, width=w)


def ext(d, pl, p0, p1, k):
    """A thin gray extension line."""
    d.line([ak.project(pl, p0), ak.project(pl, p1)], fill="#6b7280", width=max(1, round(1.5 * k)))


def screw_line(d, pl, k, y0, y1):
    dashed(d, ak.project(pl, (X_SCREW, y0, 0)), ak.project(pl, (X_SCREW, y1, 0)), "#6b7280",
           max(2, round(2.5 * k)), k, dash=14, gap=9)


def at(pl, p, k, dx=0.0, dy=0.0):
    x, y = ak.project(pl, p)
    return x + dx * k, y + dy * k


def section_dims(img, pl, k, alpha):
    """r_i, r_o, h, b and the 40 mm on the cut face of the lower half, all
    drawn on the far side of the face so they sit in clear space."""
    if alpha <= 0:
        return
    L = Layer(img, alpha)
    d = L.d
    z1, z2, z3, z4 = (-B_T / 2 - 7.0 - 9.0 * i for i in range(4))
    # extension lines, back from the face (and from C and the screw line)
    ext(d, pl, (-RO, 0, -B_T / 2), (-RO, 0, z3 - 2), k)
    ext(d, pl, (-RI, 0, -B_T / 2), (-RI, 0, z4 - 2), k)
    ext(d, pl, (0, 0, 0), (0, 0, z3 - 2), k)
    ext(d, pl, (X_SCREW, 0, 0), (X_SCREW, 0, z4 - 2), k)
    ext(d, pl, (-RO, 0, -B_T / 2), (-RO - 9, 0, -B_T / 2), k)
    ext(d, pl, (-RO, 0, B_T / 2), (-RO - 9, 0, B_T / 2), k)
    # dimension lines
    dim(d, pl, (-RO, 0, z1), (-RI, 0, z1), k)                 # h
    dim(d, pl, (-RI, 0, z4), (X_SCREW, 0, z4), k)             # 40 mm
    dim(d, pl, (-RI, 0, z2), (0, 0, z2), k)                   # r_i
    dim(d, pl, (-RO, 0, z3), (0, 0, z3), k)                   # r_o
    dim(d, pl, (-RO - 7, 0, -B_T / 2), (-RO - 7, 0, B_T / 2), k)   # b
    size = 26
    rich(d, at(pl, (-(RO + RI) / 2, 0, z1), k, 0, -20), [("h = 20 mm", False)], size,
         anchor="m", k=k)
    rich(d, at(pl, ((X_SCREW - RI) / 2, 0, z4), k, 0, -20), [("40 mm", False)], size,
         anchor="m", k=k)
    rich(d, at(pl, (0, 0, z2), k, 14, 0), [("r", False), ("i", True), (" = 10 mm", False)],
         size, anchor="l", k=k)
    rich(d, at(pl, (0, 0, z3), k, 14, 0), [("r", False), ("o", True), (" = 30 mm", False)],
         size, anchor="l", k=k)
    rich(d, at(pl, (-RO - 7, 0, 0), k, -16, 0), [("b = 8 mm", False)], size, anchor="r", k=k)
    L.done()


def centre_mark(img, pl, k, alpha, label=True):
    if alpha <= 0:
        return
    L = Layer(img, alpha)
    x, y = ak.project(pl, (0, 0, 0))
    r, w = 11 * k, max(2, round(2.5 * k))
    L.d.line([(x - r, y), (x + r, y)], fill=ak.INK, width=w)
    L.d.line([(x, y - r), (x, y + r)], fill=ak.INK, width=w)
    L.done()
    if label:
        ak.callout(img, pl, (0, 0, 0), -20, -205, "center of curvature", k=k, size=26, alpha=alpha)


def givens_card(img, k, alpha):
    if alpha <= 0:
        return
    L = Layer(img, alpha)
    x0, y0, x1, y1 = [v * k for v in (944, 22, 1258, 176)]
    L.d.rounded_rectangle([x0, y0, x1, y1], radius=12 * k, fill=(255, 255, 255),
                          outline=(216, 221, 232), width=max(1, round(2 * k)))
    rows = [[("AISI 1045 cold-drawn", False)],
            [("S", False), ("y", True), (" = 530 MPa", False)],
            [("F = 2.0 kN", False)]]
    for i, parts in enumerate(rows):
        rich(L.d, (x0 + 20 * k, y0 + (32 + 44 * i) * k), parts, 25, k=1.0 * k)
    L.done()


def annotate(img, scene, t, kind, t0, t1, k, y_pad, y_screw, g, lift):
    pl = scene["pl"]
    if kind == "assembly":
        a = ak.phase(t, t0 + 0.6, t0 + 1.4) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (RO * math.cos(2.5), RO * math.sin(2.5), B_T / 2), -110, -50,
                   "frame", k=k, alpha=a)
        ak.callout(img, pl, (X_SCREW + R_SCREW, 44.0, 0), 120, -10, "screw", k=k, alpha=a)
        ak.callout(img, pl, (X_SCREW, y_screw + L_SCREW - 3.0, 0), -130, -20, "handle", k=k,
                   alpha=a)
        ak.callout(img, pl, (X_SCREW + R_PAD, y_pad + 1.5, 0), 170, -50, "swivel pad", k=k,
                   alpha=a)
        ak.callout(img, pl, (X_SCREW - 3.0, -20.0, R_BOSS - 0.6), -150, 60, "anvil", k=k,
                   alpha=a)
        ak.callout(img, pl, (86.0, Y_ANVIL + 6.0, 22.0), 70, 70, "workpiece", k=k, alpha=a)
    if kind == "force":
        L = Layer(img, ak.phase(t, t0 + 1.8, t0 + 2.6))
        screw_line(L.d, pl, k, -44.0, Y_ANVIL - 0.5)
        screw_line(L.d, pl, k, RI + 0.5, 44.0)
        L.done()
        a = ak.phase(t, t0 + 2.4, t0 + 3.2)
        ak.callout(img, pl, (X_SCREW, 38.0, 0), 80, -10, "screw centerline", color="#4b5563",
                   k=k, size=26, alpha=a)
        for yy in (Y_TAIL[0] + ARROW_L * 0.55, Y_TAIL[1] - ARROW_L * 0.55):
            px, py = ak.project(pl, (X_SCREW + 2.5, yy, 0))
            ak.label(img, (px / k + 18, py / k), "2.0 kN", color=FORCE, k=k, anchor="lm",
                     size=28, alpha=a)
        ak.callout(img, pl, (RO * math.cos(2.5), RO * math.sin(2.5), B_T / 2), -110, -50,
                   "frame", k=k, alpha=a)
    if kind == "section":
        a = ak.phase(t, t0 + 2.4, t0 + 3.2)
        L = Layer(img, a)
        dashed(L.d, ak.project(pl, (-RO - 7, 0, B_T / 2)), ak.project(pl, (-RI + 3, 0, B_T / 2)),
               RED, max(3, round(4 * k)), k, dash=14, gap=9)
        L.done()
        px, py = ak.project(pl, (-RO - 7, 0, B_T / 2))
        ak.label(img, (px / k - 12, py / k), "section A-A", color=RED, k=k, anchor="rm", size=28,
                 alpha=a)
        centre_mark(img, pl, k, ak.phase(t, t0 + 3.4, t0 + 4.2))
        L = Layer(img, ak.phase(t, t0 + 3.4, t0 + 4.2))
        screw_line(L.d, pl, k, -40.0, 42.0)
        L.done()
    if kind in ("cut", "givens") and lift > 2.0:
        from PIL import ImageDraw
        corners = [ak.project(pl, (x, 0.06, z)) for x, z in
                   ((-RO, -B_T / 2), (-RI, -B_T / 2), (-RI, B_T / 2), (-RO, B_T / 2))]
        ImageDraw.Draw(img).line(corners + corners[:1], fill=ak.INK, width=max(2, round(2.5 * k)))
    if kind in ("cut", "givens"):
        a = ak.phase(t, t0 + 2.8, t0 + 3.6) if kind == "cut" else 1.0
        L = Layer(img, a)
        screw_line(L.d, pl, k, -38.0, 14.0)
        L.done()
        section_dims(img, pl, k, a)
        centre_mark(img, pl, k, a, label=False)
        px, py = ak.project(pl, (0, 0, 0))
        ak.label(img, (px / k + 18, py / k + 22), "center of curvature", k=k, anchor="lm", size=24,
                 alpha=a)
        px, py = ak.project(pl, (X_SCREW, 14.0, 0))
        ak.label(img, (px / k + 14, py / k), "screw centerline", color="#4b5563", k=k,
                 anchor="lm", size=24, alpha=a)
        if kind == "givens":
            givens_card(img, k, ak.phase(t, t0 + 0.6, t0 + 1.4))
            px, py = ak.project(pl, (-(RO + RI) / 2, 0, -B_T / 2))
            ak.label(img, (24, 30), "section A-A", color=RED, k=k, anchor="lm", size=28,
                     alpha=ak.phase(t, t0 + 0.6, t0 + 1.4))


# -------------------------------------------------------------------- render
def draw(scene):
    def f(t, kind, t0, t1, k):
        return render_3d(scene, t, kind, t0, t1, k)
    return f


def render(preview=None):
    if preview:
        scene = build_scene(ak.VIEW)
        dd = ak.preview_dir(NAME)
        f = draw(scene)
        for t in preview:
            t0, t1, kind, text = ak.segment(SEGMENTS, t)
            ak.caption(f(t, kind, t0, t1, 1.0), text).save(dd / f"{t:05.2f}.png")
        print("previews in", dd)
        return
    scene = build_scene(ak.VIEW)
    t = 15.5                                    # the frame and its two clamping forces
    t0, t1, kind, _ = ak.segment(SEGMENTS, t)
    render_3d(scene, t, kind, t0, t1, 1.0).save(HERE / f"{NAME}-poster.png")
    print("wrote", f"{NAME}-poster.png")
    ak.encode(ak.run_frames(SEGMENTS, draw(scene)), HERE / f"{NAME}.mp4")
    scene["pl"].close()


if __name__ == "__main__":
    if "--preview" in sys.argv:
        render([float(v) for v in sys.argv[sys.argv.index("--preview") + 1].split(",")])
    else:
        render()
    sys.stdout.flush()
    import os
    os._exit(0)
