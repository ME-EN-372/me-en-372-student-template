#!/usr/bin/env python3
"""Generate the isometric figures for Homework 3, Problems 3 to 5, from CAD.

Run from this directory:  python make_figures_cad.py        (the PNG figures)
                          python make_figures_cad.py --step (STEP files in cad/)
Needs cadquery (pip install cadquery). Outputs PNG files alongside this
script. Regenerate after any edit to the homework numbers so the figures and
text never disagree.

Each part is a real solid built with CadQuery, in millimetres, to the
dimensions in the problem. The picture is made in two layers that share one
isometric projection (viewer at +x, +y, +z; z up):

1. the tessellated faces, shaded and painted far to near, and
2. the visible edges from the CAD kernel's hidden-line removal, so parts
   that touch or pass through each other show the true intersection curve
   and nothing behind a part shows through it.

The loads, dimensions and labels are drawn on top with matplotlib, in the HW 1
figure conventions: black ink for geometry, gray for dimension lines, blue for
applied loads, every arrow text-labeled, no text touching a drawn line.
"""

from pathlib import Path

import cadquery as cq
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyArrowPatch
from OCP.BRepLib import BRepLib
from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape

OUT = Path(__file__).resolve().parent

INK = "#111827"      # geometry, primary text
DIM = "#6b7280"      # dimension/extension lines
LOAD = "#1d4ed8"     # applied forces/torques (blue)
PART = "#e5e7eb"     # the loaded part
FIXED = "#c9ced6"    # whatever holds it (wall, frame, seized part)
FS = 11              # base font size

plt.rcParams.update({
    "font.size": FS,
    "font.family": "DejaVu Sans",
    "mathtext.default": "regular",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})

K = np.sqrt(1.5)                                  # drawing scale
LIGHT = np.array([0.30, 0.62, 1.0])
LIGHT /= np.linalg.norm(LIGHT)


def set_view(toward_viewer):
    """Orthographic view along the given direction, z up on screen.

    (1, 1, 1) is the standard isometric. A pure isometric makes every box a
    Necker cube, so a figure whose parts overlap on screen (the spindle
    through the frame) uses an off-axis direction instead, where the
    overlap goes away."""
    global VIEW, RIGHT, UP
    VIEW = np.asarray(toward_viewer, float)
    VIEW /= np.linalg.norm(VIEW)
    RIGHT = np.cross(VIEW, [0, 0, 1.0])
    RIGHT /= np.linalg.norm(RIGHT)
    UP = np.cross(RIGHT, VIEW)


set_view((1, 1, 1))


def P(p):
    """Screen coordinates of 3D point(s) in mm; works on (..., 3) arrays."""
    p = np.asarray(p, float)
    return np.stack([p @ RIGHT, p @ UP], axis=-1) * K


# --------------------------------------------------------------- CAD layers

def shaded(ax, solid, color, z, tol=0.15, max_edge=12.0):
    """Paint a solid's faces, far to near, with simple diffuse shading."""
    verts, tris = solid.tessellate(tol, 0.2)
    v = np.array([(q.x, q.y, q.z) for q in verts])
    t = [v[list(tri)] for tri in tris]
    out = []
    while t:                                      # split long triangles so
        tri = t.pop()                             # depth sorting stays honest
        e = [np.linalg.norm(tri[i] - tri[(i + 1) % 3]) for i in range(3)]
        i = int(np.argmax(e))
        if e[i] <= max_edge:
            out.append(tri)
            continue
        a, b, c = tri[i], tri[(i + 1) % 3], tri[(i + 2) % 3]
        m = (a + b) / 2
        t += [np.array([a, m, c]), np.array([m, b, c])]
    t = np.array(out)
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    n[n @ VIEW < 0] *= -1                         # light the side we can see
    shade = 0.58 + 0.42 * np.clip(n @ LIGHT, 0, 1)
    rgb = np.outer(shade, to_rgb(color))
    return t, rgb, z


def draw(ax, parts):
    """parts: list of (solid, color). Shaded faces, then visible edges."""
    tris, cols = [], []
    for solid, color in parts:
        t, rgb, _ = shaded(ax, solid, color, 3)
        tris.append(t)
        cols.append(rgb)
    t, c = np.concatenate(tris), np.concatenate(cols)
    order = np.argsort(t.mean(axis=1) @ VIEW)
    ax.add_collection(PolyCollection(P(t[order]), facecolors=c[order],
                                     edgecolors=c[order], linewidths=0.3,
                                     zorder=3))

    hlr = HLRBRep_Algo()
    for solid, _ in parts:
        hlr.Add(solid.wrapped)
    hlr.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*VIEW),
                                           gp_Dir(*RIGHT))))
    hlr.Update()
    hlr.Hide()
    hs = HLRBRep_HLRToShape(hlr)
    lines = []
    for comp, in ((hs.VCompound(),), (hs.OutLineVCompound(),)):
        if comp.IsNull():
            continue
        BRepLib.BuildCurves3d_s(comp)
        for e in cq.Shape.cast(comp).Edges():
            pts = np.array([e.positionAt(s).toTuple()
                            for s in np.linspace(0, 1, 40)])
            lines.append(np.column_stack([pts[:, 0], -pts[:, 1]]) * K)
    ax.add_collection(LineCollection(lines, colors=INK, linewidths=1.5,
                                     capstyle="round", zorder=4))


# --------------------------------------------------------------- annotation

def arrow(ax, tail, tip, color=LOAD, lw=2.4, z=8, style="-|>", scale=18):
    ax.add_patch(FancyArrowPatch(P(tail), P(tip), arrowstyle=style,
                                 mutation_scale=scale, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=z))


def label(ax, p, text, dx=0, dy=0, color=INK, ha="center", va="center",
          fs=FS):
    q = P(p)
    ax.text(q[0] + dx, q[1] + dy, text, color=color, ha=ha, va=va,
            fontsize=fs, zorder=9, linespacing=1.25)


def leader(ax, p, dx, dy, text, ha="center", gap=9):
    """Label offset from a 3D point, joined to it by a thin gray line."""
    q = P(p)
    d = np.array([dx, dy], float)
    ax.plot(*zip(q, q + d - gap * d / np.linalg.norm(d)), color=DIM, lw=1.0,
            zorder=7)
    va = "bottom" if dy > 0 else "top"
    ax.text(q[0] + dx, q[1] + dy, text, color=INK, ha=ha, va=va, fontsize=FS,
            zorder=9, linespacing=1.25)


def dim(ax, p0, p1, off, text, dx=0, dy=0, gap=0.12):
    """Dimension from p0 to p1, its line shifted by the 3D vector off."""
    p0, p1, off = (np.asarray(v, float) for v in (p0, p1, off))
    for p in (p0, p1):
        ax.plot(*zip(P(p + gap * off), P(p + 1.12 * off)), color=DIM, lw=1.0,
                zorder=6)
    arrow(ax, p0 + off, p1 + off, color=DIM, lw=1.3, z=7, style="<|-|>",
          scale=12)
    label(ax, (p0 + p1) / 2 + off, text, dx=dx, dy=dy)


def torque(ax, c, r, t0, t1, text, dx=0, dy=0, lw=1.9):
    """Curved arrow about the x axis, from angle t0 to t1 (degrees), drawn
    around a shaft on that axis: the half facing away from the viewer goes
    under the shaded faces, so the shaft hides it."""
    t = np.radians(np.linspace(t0, t1, 80))
    p3 = np.column_stack([np.full_like(t, c[0]), c[1] + r * np.cos(t),
                          c[2] + r * np.sin(t)])
    front = (p3 - np.asarray(c, float)) @ VIEW > 0
    pts = P(p3)
    for i in range(len(t) - 4):
        ax.plot(pts[i:i + 2, 0], pts[i:i + 2, 1], color=LOAD, lw=lw,
                zorder=8 if front[i] else 2, solid_capstyle="round")
    ax.add_patch(FancyArrowPatch(pts[-5], pts[-1], arrowstyle="-|>",
                                 mutation_scale=16, lw=lw, color=LOAD,
                                 shrinkA=0, shrinkB=0,
                                 zorder=8 if front[-1] else 2))
    label(ax, c, text, dx=dx, dy=dy, color=LOAD)


def dashed(ax, p0, p1):
    """Construction line between two 3D points."""
    q = P([p0, p1])
    ax.plot(q[:, 0], q[:, 1], color=DIM, lw=1.0, ls=(0, (4, 3)), zorder=6)


def triad(ax, o, L=42):
    o = np.asarray(o, float)
    for v, name in (((L, 0, 0), "x"), ((0, L, 0), "y"), ((0, 0, L), "z")):
        arrow(ax, o, o + v, color=DIM, lw=1.2, z=2, scale=10)
        label(ax, o + 1.32 * np.asarray(v), name, color=DIM, fs=FS - 1)


def finish(fig, ax, name, pad=10):
    set_view((1, 1, 1))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.autoscale_view()
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    ax.set_xlim(x0 - pad, x1 + pad)
    ax.set_ylim(y0 - pad, y1 + pad)
    fig.savefig(OUT / name)
    plt.close(fig)


def cyl(p, axis, r, h):
    return cq.Solid.makeCylinder(r, h, cq.Vector(*p), cq.Vector(*axis))



# ------------------------------------------------------------------- models
# Each returns [(solid, color, name), ...]. The figures draw them, and
# write_step() writes each model as one STEP file of named parts for Onshape.

def model_p3():
    """Bottom bracket: the frame shell holds the bearings, the spindle runs
    through it, and the crank and pedal hang off the drive side."""
    a, crank, rs = 117, 170, 10
    shell = cyl((-68, 0, 0), (1, 0, 0), 23, 68)
    # One seat tube stands for the frame. A down tube or chainstay in this
    # view crosses either the drive-side end or the spindle's far end on
    # screen, and the picture reads as the tube passing in front of them.
    tubes = cyl((-50, 0, 0), (0, 0.2, 1), 16, 120)
    frame = shell.fuse(tubes).cut(cyl((-70, 0, 0), (1, 0, 0), 17, 72))
    # The bearing is a solid disc and the spindle stops at its two faces: a
    # bored ring with the spindle through it puts two cylindrical surfaces
    # exactly on top of each other, and the hidden-line pass then draws the
    # bore's far edge as an extra ellipse inside the bearing.
    bearing = cyl((-7, 0, 0), (1, 0, 0), 16.4, 10)  # 0.6 mm clearance, 3 mm proud
    arm = (cq.Workplane("YZ").workplane(offset=40)
           .center(-crank / 2, 0).slot2D(crank + 34, 30).extrude(15).val())
    axle = cyl((55, -crank, 0), (1, 0, 0), 6, 20)
    pedal = (cq.Workplane("XY").box(90, 62, 16)
             .edges("|Z").fillet(8).val().translate((a, -crank, 0)))
    spindle = (cyl((-100, 0, 0), (1, 0, 0), rs, 93)
               .fuse(cyl((3, 0, 0), (1, 0, 0), rs, 57)))
    rotating = spindle.fuse(arm).fuse(axle).fuse(pedal)
    return [(frame, FIXED, "bike frame, fixed"),
            (bearing, "#f8fafc", "drive-side bearing"),
            (rotating, PART, "spindle, crank and pedal")]


def model_p4():
    """L-shaped breaker bar in a horizontal plane, socket on a seized bolt."""
    a, b, r = 250, 200, 8
    block = cq.Workplane("XY").box(60, 110, 110).val().translate((-75, 0, 0))
    bolt = (cq.Workplane("YZ").workplane(offset=-45).polygon(6, 34)
            .extrude(14).val())
    fixed = block.fuse(bolt)
    socket = cyl((-38, 0, 0), (1, 0, 0), 20, 38)
    bar = (socket.fuse(cyl((0, 0, 0), (1, 0, 0), r, b))
           .fuse(cq.Solid.makeSphere(r * 1.6, cq.Vector(b, 0, 0)))
           .fuse(cyl((b, 0, 0), (0, -1, 0), r, a)))
    grip = cyl((b, -a + 90, 0), (0, -1, 0), r + 4, 90)
    return [(fixed, FIXED, "fixed part with the seized bolt"),
            (bar.fuse(grip), PART, "breaker bar")]


def model_p5():
    """Cantilever awning bar built into a wall."""
    L, b, h = 300, 25, 50
    wall = cq.Workplane("XY").box(40, 110, 170).val().translate((-20, 0, 25))
    bar = cq.Workplane("XY").box(L + 20, b, h).val().translate(
        ((L - 20) / 2, 0, 0))
    return [(wall, FIXED, "wall, fixed"), (bar.cut(wall), PART, "awning bar")]


MODELS = {"hw3-p3-spindle": model_p3, "hw3-p4-breaker": model_p4,
          "hw3-p5-bracket": model_p5}


def write_step(out_dir):
    """One STEP per model, its solids as separately named parts."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, build in MODELS.items():
        asm = cq.Assembly(name=name)
        for solid, _, part in build():
            asm.add(cq.Workplane().add(solid), name=part)
        asm.export(str(out_dir / f"{name}.step"))
        print("wrote", out_dir / f"{name}.step")


# ------------------------------------------------------------------ figures

def p3_spindle():
    fig, ax = plt.subplots(figsize=(8.6, 5.6))
    a, crank, rs = 117, 170, 10
    set_view((1.0, 0.95, 1.25))       # isometric, raised a little
    draw(ax, [m[:2] for m in model_p3()])

    arrow(ax, (a, -crank, 125), (a, -crank, 8))
    label(ax, (a, -crank, 125), "600 N pedal load\n(straight down)", dx=30,
          dy=20, color=LOAD)
    torque(ax, (-98, 0, 0), 24, 235, -30, "T = 102 N·m", dx=-78, dy=44)

    # 117 mm runs from the bearing face (x = 0) to the plane of the pedal
    # load (x = a); the dashed line carries that plane down to the arrow tip.
    dim(ax, (0, 0, 8), (a, 0, 8), (0, 105, 0), "117 mm", dx=-36, dy=-10,
        gap=0.2)
    dashed(ax, (a, 105, 8), (a, -crank, 8))
    dim(ax, (a, 0, 0), (a, -crank, 0), (95, 0, 0), "170 mm crank", dx=62,
        dy=-12, gap=0.55)
    leader(ax, (-50, 30, 116), -30, 44, "bike frame (fixed):\nits shell holds "
           "the bearings")
    leader(ax, (-3, 0, 17), 60, 88, "drive-side bearing\n(critical section)",
           ha="left")
    leader(ax, (-92, 0, -rs), -30, -62, "spindle: solid,\nd = 20 mm")
    triad(ax, (-130, 170, -70))
    finish(fig, ax, "hw3-p3-spindle.png")


def p4_breaker():
    fig, ax = plt.subplots(figsize=(8.6, 5.2))
    a, b, r = 250, 200, 8
    draw(ax, [m[:2] for m in model_p4()])

    arrow(ax, (b, -a, 125), (b, -a, r + 4))
    label(ax, (b, -a, 125), "F = 250 N\n(straight down)", dy=20, color=LOAD)

    dim(ax, (0, 0, 0), (b, 0, 0), (0, 0, -80), "b = 200 mm", dx=-52, dy=-10,
        gap=0.3)
    dim(ax, (b, 0, 0), (b, -a, 0), (80, 0, 0), "a = 250 mm", dx=54, dy=-14,
        gap=0.25)
    leader(ax, (-75, 0, 55), 10, 40, "fixed part with\nthe seized bolt")
    leader(ax, (-19, 0, 20), 60, 62, "socket", ha="left")
    leader(ax, (110, 0, r), 40, 48, "shank, d = 16 mm", ha="left")
    leader(ax, (b, -150, r), -40, 50, "handle arm")
    triad(ax, (-70, 230, -120))
    finish(fig, ax, "hw3-p4-breaker.png")


def p5_bracket():
    fig, ax = plt.subplots(figsize=(8.2, 5.4))
    L, b, h = 300, 25, 50
    draw(ax, [m[:2] for m in model_p5()])

    arrow(ax, (L - 5, 0, 170), (L - 5, 0, h / 2))
    label(ax, (L - 5, 0, 115), "F = 900 N\n(snow load,\nstraight down)",
          dx=12, color=LOAD, ha="left")

    # Measured from the wall face (x = 0) to the free end, along the bar's
    # back bottom edge and dropped below everything, so neither extension
    # line touches the wall slab's depth, which the problem never states.
    dim(ax, (0, b / 2, -h / 2), (L, b / 2, -h / 2), (0, 0, -105),
        "L = 300 mm", dx=-62, dy=-16)
    dim(ax, (L, -b / 2, -h / 2), (L, -b / 2, h / 2), (0, -45, 0),
        "h = 50 mm", dx=58, gap=0.0)
    dim(ax, (L, -b / 2, -h / 2), (L, b / 2, -h / 2), (0, 0, -40),
        "b = 25 mm", dx=62, dy=-22, gap=0.0)
    leader(ax, (-20, -30, 110), 30, 40, "wall (fixed)")
    leader(ax, (120, 0, h / 2), 70, 96, "awning bracket bar", ha="left")
    triad(ax, (20, 260, -100))
    finish(fig, ax, "hw3-p5-bracket.png")


if __name__ == "__main__":
    import os
    import sys
    if "--step" in sys.argv:
        write_step(OUT / "cad")
        # The files are complete here (each ends in END-ISO-10303-21), but
        # cadquery 2.8 segfaults while tearing down the Assembly objects at
        # interpreter exit on this machine, which turns a good run into exit
        # code 139. Skip the teardown.
        os._exit(0)
    else:
        p3_spindle()
        p4_breaker()
        p5_bracket()
        print("wrote 3 figures to", OUT)
