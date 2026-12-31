#!/usr/bin/env python3
"""Rendered CAD figures for the Homework 6 statement, Problems 1 to 5.

Run from anywhere:
    python make_figures_cad.py                 # all five figures
    python make_figures_cad.py p3 p5           # some of them
    python make_figures_cad.py --preview p2    # 8 samples, written to /tmp
    python make_figures_cad.py --step          # STEP files in cad/

Each part is a CadQuery solid to the problem's dimensions, rendered in
Blender Cycles by `scripts/cad_render/` (materials, studio light, contact
shadows), with the loads as 3D arrows in the scene and the dimensions and
labels drawn over the render from the camera's exact projection. Requested
by the instructor on PR 392 (2026-10-12): "actual rendered CAD parts in all
cases, not these cringey diagrams". Needs cadquery, matplotlib, pillow and
Blender 4.5 (see scripts/cad_render/cad_render.py).

Every drawn number comes from the constants below, which are the problem's
numbers; change a number in README.md and here together.
"""

import sys
from pathlib import Path

import cadquery as cq
import numpy as np

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "scripts" / "cad_render"))
import cad_render as R  # noqa: E402
from cad_render import cone, cyl, force_arrow, torque_arrow  # noqa: E402

PREVIEW = "--preview" in sys.argv
WORK = Path("/tmp/hw6-cad-render")
OUT = WORK if PREVIEW else Path(__file__).resolve().parent


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0,
                            cq.Vector(x0, y0, z0))


def fillet_edges(solid, r, test):
    edges = [e for e in solid.Edges() if test(e)]
    return solid.fillet(r, edges) if edges else solid


def at(e, axis, value, tol=0.6):
    """True when the edge's centre lies on the plane axis = value."""
    return abs(getattr(e.Center(), axis) - value) < tol


def is_line(e):
    return e.geomType() == "LINE"


def is_circle(e):
    return e.geomType() == "CIRCLE"


def wire(*edges):
    return cq.Wire.assembleEdges(list(edges))


def line(a, b):
    return cq.Edge.makeLine(cq.Vector(*a), cq.Vector(*b))


def arc(a, m, b):
    return cq.Edge.makeThreePointArc(cq.Vector(*a), cq.Vector(*m),
                                     cq.Vector(*b))


def hexagon(p, axis, across_flats, h):
    """Hex prism along +x, +y or +z from point p."""
    r = across_flats / np.sqrt(3)
    pts = [(r * np.cos(a), r * np.sin(a)) for a in np.radians(
        np.arange(0, 360, 60))]
    s = cq.Workplane("XY").polyline(pts).close().extrude(h).val()
    if axis == "x":
        s = s.rotate(cq.Vector(0, 0, 0), cq.Vector(0, 1, 0), 90)
    elif axis == "y":
        s = s.rotate(cq.Vector(0, 0, 0), cq.Vector(1, 0, 0), -90)
    return s.translate(cq.Vector(*p))


def union(*solids):
    out = solids[0]
    for s in solids[1:]:
        out = out.fuse(s)
    return out.clean()


def render(name, parts, view, res, fit, **kw):
    """Render parts [(solid, material), ...]; returns the projection."""
    kw.setdefault("samples", 8 if PREVIEW else 48)
    WORK.mkdir(parents=True, exist_ok=True)
    return R.render(parts, WORK / f"{name}.png", view, resolution=res,
                    fit=fit, **kw)


def overlay(name, proj):
    return R.Overlay(WORK / f"{name}.png", proj)


# ======================================================== Problem 1
# Receiver hitch: crossbar, receiver tube, and the two side brackets that
# bolt to the frame rails. The rosette sits on the right bracket's inner
# flat face. Vehicle axes: x rearward, y to the left, z up.

ROSETTE = np.array([-110.0, -414.0, 32.0])   # centre, on the inner face
BOLTS1 = ((-270.0, 62.0), (-205.0, 62.0), (-140.0, 70.0))


def model_p1():
    cb = 50.0                                     # crossbar, 50 square
    crossbar = box(-cb / 2, cb / 2, -414, 414, -cb / 2, cb / 2).cut(
        box(-cb / 2 + 4, cb / 2 - 4, -420, 420, -cb / 2 + 4, cb / 2 - 4))
    rec, wall = 50.8, 6.35
    bore = (-rec / 2 + wall, rec / 2 - wall)
    receiver = union(
        box(cb / 2, 230, -rec / 2, rec / 2, -rec / 2, rec / 2),
        box(208, 230, -rec / 2 - 5, rec / 2 + 5, -rec / 2 - 5, rec / 2 + 5))
    receiver = receiver.cut(box(cb / 2 + 5, 232, *bore, *bore)).cut(
        cyl((178, -60, 0), (0, 1, 0), 8.0, 120))
    chain = box(140, 190, -42, 42, -rec / 2 - 16, -rec / 2).cut(
        cyl((165, -60, -rec / 2 - 8), (0, 1, 0), 6.0, 120))
    hitch = union(crossbar, receiver, chain)

    outline = [(40, -45), (40, 45), (-60, 100), (-300, 100), (-300, 20),
               (-60, -45)]
    brackets, bolts, rails = {}, [], []
    for side, key in ((-1, "right"), (1, "left")):
        y0, y1 = sorted((side * 414.0, side * 420.0))
        plate = (cq.Workplane("XZ").polyline(outline).close()
                 .extrude(-(y1 - y0)).val().translate(cq.Vector(0, y0, 0)))
        for bx, bz in BOLTS1:
            plate = plate.cut(cyl((bx, y0 - 5, bz), (0, 1, 0), 7.0, 20))
        brackets[key] = plate
        ry0, ry1 = sorted((side * 420.0, side * 480.0))
        rails.append(box(-560, 60, ry0, ry1, -10, 140))
        for bx, bz in BOLTS1:
            if side < 0:     # heads on the inner face, toward +y
                bolts.append(hexagon((bx, -414.0, bz), "y", 17.0, 9.0))
            else:
                bolts.append(hexagon((bx, 405.0, bz), "y", 17.0, 9.0))

    # Rectangular rosette on the right bracket's inner face (normal +y):
    # polyimide backing 18 x 18 mm, three foil grids at 0, 45 and 90 deg.
    c = ROSETTE
    backing = box(c[0] - 9, c[0] + 9, c[1], c[1] + 0.25, c[2] - 9, c[2] + 9)
    strips = []
    for ang, (ox, oz) in ((0, (-3.6, -4.6)), (45, (3.2, 3.2)),
                          (90, (-4.6, 3.6))):
        t = np.radians(ang)
        u = np.array([np.cos(t), 0, np.sin(t)])
        v = np.array([-np.sin(t), 0, np.cos(t)])
        g0 = c + np.array([ox, 0.25, oz])
        for k in range(-3, 4):
            strips.append(cyl(g0 + v * 0.5 * k - u * 2.4, u, 0.16, 4.8))
        for s in (-1, 1):
            tab = g0 + u * 3.4 + v * 0.9 * s
            strips.append(cyl(tab, (0, 1, 0), 0.6, 0.12))
    return dict(hitch=hitch, bracket_r=brackets["right"],
                bracket_l=brackets["left"], rails=union(*rails),
                bolts=union(*bolts), backing=backing, foil=union(*strips))


def p1_bracket():
    m = model_p1()
    parts = [(m["hitch"], "paint_black"), (m["bracket_l"], "paint_black"),
             (m["bracket_r"], "steel"), (m["bolts"], "dark_steel"),
             (m["rails"], "fixed"), (m["backing"], "polyimide"),
             (m["foil"], "foil")]
    view = (0.62, 0.80, 0.55)
    fit = R.bbox_points([m["bracket_r"]]) + [
        (230, 32, 32), (230, -32, -45), (140, -40, -45), (-60, -150, 30)]
    proj = render("p1", parts, view, (1800, 1150), fit, ground_z=-150,
                  margin=0.05)

    # Close-up of the rosette, looking square at the bracket face. Seen
    # from the vehicle's centreline, the drawing's x (toward the front of
    # the vehicle) runs to the right and y (up) runs up.
    c = ROSETTE
    zfit = [tuple(c + d) for d in ((-34, 0, -26), (34, 0, -26),
                                   (-34, 0, 26), (34, 0, 26))]
    proj_z = render("p1-zoom", parts[:5] + parts[5:], (0.0, 1.0, 0.12),
                    (600, 460), zfit, margin=0.0, tol=0.01, ground_z=None)

    ov = overlay("p1", proj)
    ring = [c + 16 * np.array([np.cos(t), 0, np.sin(t)])
            for t in np.linspace(0, 2 * np.pi, 60)]
    q = ov.p(np.array(ring))
    ov.ax.plot(q[:, 0], q[:, 1], color=R.DIM, lw=1.3, zorder=8)
    # Label positions are in pixels, chosen against the projected points.
    ov.leader(c + [0, 0, -16], 0, 0, "strain-gauge rosette", at=(330, 520),
              ha="center")
    ov.leader((-200, -417, 40), 0, 0, "bracket (1018 steel)",
              at=(1180, 360), ha="left")
    ov.leader((0, -200, 25), 0, 0, "crossbar", at=(1150, 480), ha="left")
    ov.leader((150, 0, 25.4), 0, 0, "receiver tube", at=(1130, 1000),
              ha="left")
    ov.leader((-420, -420, 20), 0, 0, "frame rail", at=(1600, 200),
              ha="left")
    zo = ov.inset(WORK / "p1-zoom.png", proj_z, (30, 30, 420))
    o = c + np.array([17, 0.5, -15])
    for d, name, off in (((-18, 0, 0), "x", (16, 0)),
                         ((0, 0, 18), "y", (0, 16))):
        zo.arrow2d(zo.p(o), zo.p(o + np.array(d, float)), color=R.INK,
                   lw=2.2, style="-|>", scale=18, z=12)
        zo.text(o + np.array(d, float), name, dx=off[0], dy=off[1], fs=14,
                weight="bold")
    zo.text(c + [0, 0, -22], "rosette detail", dy=-4, color=R.DIM)
    ov.save(OUT / "hw6-p1-hitch-bracket.png")


# ======================================================== Problem 2
# Ratchet, 3/8-inch-drive extension bar, socket on a bolt in a fixed plate.
# Bar axis along +x, ratchet at x < 0, handle up (+z).

D2, HANDLE = 12.0, 200.0
X_SOCK = 160.0                       # the socket's drive end


def model_p2():
    head = cyl((-23, 0, 0), (1, 0, 0), 19.0, 17.0)
    head = fillet_edges(head, 2.5, is_circle)
    lever = (cq.Workplane("YZ").workplane(offset=-26).center(0, 6)
             .slot2D(17, 7, angle=90).extrude(3.5).val())
    neck = box(-19, -9, -8, 8, 0, 30)
    handle = box(-19, -9, -7.5, 7.5, 15, 170)
    handle = fillet_edges(handle, 2.0, lambda e: is_line(e) and
                          at(e, "z", 92.5, 1))
    drive = box(-6, 0.5, -4.75, 4.75, -4.75, 4.75)
    ratchet = union(head, lever, neck, handle, drive)
    grip = cyl((-14, 0, 150), (0, 0, 1), 12.5, 100.0)
    grip = fillet_edges(grip, 5.0, lambda e: is_circle(e) and
                        at(e, "z", 250, 1))

    female = cyl((0, 0, 0), (1, 0, 0), 8.5, 22.0)
    taper = cone((22, 0, 0), (1, 0, 0), 8.5, D2 / 2, 6.0)
    bar = cyl((27.9, 0, 0), (1, 0, 0), D2 / 2, X_SOCK - 27.8)
    ext = union(female, taper, bar)
    ext = fillet_edges(ext, 1.2, lambda e: is_circle(e) and at(e, "x", 0))

    sock = union(cyl((X_SOCK, 0, 0), (1, 0, 0), 11.0, 16.0),
                 cone((X_SOCK + 16, 0, 0), (1, 0, 0), 11.0, 12.5, 4.0),
                 cyl((X_SOCK + 20, 0, 0), (1, 0, 0), 12.5, 14.0))
    sock = fillet_edges(sock, 1.0, lambda e: is_circle(e) and (
        at(e, "x", X_SOCK) or at(e, "x", X_SOCK + 34)))
    xp = X_SOCK + 37                                     # plate face
    plate = box(xp, xp + 18, -55, 55, -120, 45)
    plate = fillet_edges(plate, 4.0, lambda e: is_line(e) and
                         at(e, "x", xp + 9, 1))
    bolts = union(*[union(cyl((xp - 4, 0, bz), (1, 0, 0), 13.0, 4.0),
                          hexagon((xp - 15, 0, bz), "x", 17.0, 11.0))
                    for bz in (0.0, -75.0)])
    return dict(ratchet=ratchet, grip=grip, ext=ext, socket=sock,
                plate=plate, bolts=bolts)


def p2_extension():
    m = model_p2()
    t_app = torque_arrow((52, 0, 0), (1, 0, 0), 23.0, -125, 150,
                         r=2.8, head_r=7.0, ref=(0, 0, 1))
    t_rea = torque_arrow((130, 0, 0), (1, 0, 0), 23.0, 150, -125,
                         r=2.8, head_r=7.0, ref=(0, 0, 1))
    parts = [(m["ratchet"], "chrome"), (m["grip"], "rubber"),
             (m["ext"], "steel"), (m["socket"], "chrome"),
             (m["plate"], "fixed"), (m["bolts"], "dark_steel"),
             (t_app, "load"), (t_rea, "reaction")]
    view = (0.30, -1.0, 0.36)
    fit = R.bbox_points([m["ratchet"], m["grip"], m["ext"], m["socket"],
                         m["plate"]])
    proj = render("p2", parts, view, (1800, 1300), fit, ground_z=-121,
                  margin=0.04)
    ov = overlay("p2", proj)
    ov.text((52, 0, 23), "T = 40 N·m", dx=-40, dy=60, color=R.LOAD)
    ov.text((130, 0, 23), "T, reacted by bolt", dx=50, dy=60,
            color=R.DIM)
    ov.leader((92, -5, -3), 0, -120, "d = 12 mm")
    ov.leader((30, -7, -5), -60, -170, "extension bar (1018)")
    ov.leader((X_SOCK + 8, -10, -5), 30, -140, "socket on bolt", ha="left")
    ov.leader((X_SOCK + 55, -55, -60), 60, 0, "fixed plate", ha="left")
    ov.leader((-14, -12.5, 215), 70, 0, "hand grip", ha="left")
    ov.leader((-20, -12, -12), -90, -60, "ratchet", ha="right")
    # 200 mm from the drive axis to the middle of the grip.
    ov.dim((-28, 0, 0), (-28, 0, HANDLE), (-55, 0, 0), "200 mm",
           dx=-82, gap=0.05)
    ov.save(OUT / "hw6-p2-extension-bar.png")


# ======================================================== Problem 3
# Cruiser handlebar in a quill stem. Bike axes: x forward, y to the rider's
# left, z up. The load is on the right grip (y < 0).

OD3, ID3, ARM_B, ARM_T = 22.0, 18.0, 200.0, 100.0
CLAMP_HALF = 20.0                       # the clamp is 40 mm wide
RB = 40.0                               # sweep-back bend radius
Y_GRIP = CLAMP_HALF + ARM_B             # 220: the grip run's axis
X_END = -165.0                          # bar ends


def model_p3():
    yb = Y_GRIP - RB
    c45 = np.cos(np.pi / 4)
    path = wire(
        line((X_END, Y_GRIP, 0), (-RB, Y_GRIP, 0)),
        arc((-RB, Y_GRIP, 0), (-RB + RB * c45, yb + RB * c45, 0), (0, yb, 0)),
        line((0, yb, 0), (0, -yb, 0)),
        arc((0, -yb, 0), (-RB + RB * c45, -yb - RB * c45, 0),
            (-RB, -Y_GRIP, 0)),
        line((-RB, -Y_GRIP, 0), (X_END, -Y_GRIP, 0)))
    bar = (cq.Workplane("YZ", origin=(X_END, Y_GRIP, 0))
           .circle(OD3 / 2).circle(ID3 / 2).sweep(cq.Workplane().add(path))
           .val())
    grips = []
    for s in (-1, 1):
        g = union(cyl((-45, s * Y_GRIP, 0), (-1, 0, 0), 16.0, 124.0),
                  cyl((-45, s * Y_GRIP, 0), (-1, 0, 0), 19.5, 5.0))
        grips.append(fillet_edges(g, 5.0, lambda e: is_circle(e) and
                                  at(e, "x", -169, 1)))

    clamp = cyl((0, -CLAMP_HALF, 0), (0, 1, 0), 18.0, 2 * CLAMP_HALF)
    clamp = fillet_edges(clamp, 1.5, is_circle)
    neck = cyl((0, 0, 0), (-60, 0, -40), 12.0, 72.0)
    quill = cyl((-60, 0, -150), (0, 0, 1), 11.1, 112)
    collar = cyl((-60, 0, -58), (0, 0, 1), 16.0, 26)
    collar = fillet_edges(collar, 2.0, is_circle)
    stem = union(clamp, neck, quill, collar,
                 hexagon((-60, 0, -32), "z", 10.0, 6.0))

    head_tube = cyl((-60, 0, -280), (0, 0, 1), 23.0, 120)
    headset = union(cyl((-60, 0, -160), (0, 0, 1), 21.0, 12),
                    hexagon((-60, 0, -148), "z", 36.0, 8.0))
    top_tube = cyl((-60, 0, -190), (-1, 0, -0.05), 16.0, 260)
    down_tube = cyl((-60, 0, -255), (-1, 0, -0.75), 18.0, 200)
    frame = union(head_tube, top_tube, down_tube)
    return dict(bar=bar, grips=union(*grips), stem=stem, headset=headset,
                frame=frame)


def p3_handlebar():
    m = model_p3()
    xg, yg, zg = -ARM_T, -Y_GRIP, 16.0
    load = force_arrow((xg, yg, 200), (xg, yg, zg + 1), r=2.8, head_r=8.0,
                       head_len=26)
    parts = [(m["bar"], "steel"), (m["grips"], "rubber"),
             (m["stem"], "aluminum"), (m["headset"], "dark_steel"),
             (m["frame"], "paint_gray"), (load, "load")]
    view = (-0.72, -0.60, 0.95)
    fit = R.bbox_points([m["bar"], m["grips"], load]) + [
        (75, -300, 0), (-200, -300, 0), (0, 0, -70)]
    proj = render("p3", parts, view, (1800, 1250), fit, ground_z=-320,
                  margin=0.02)

    # Cross-section inset: a short length of the tube, cut square.
    tube = cyl((0, 0, 0), (1, 0, 0), OD3 / 2, 30).cut(
        cyl((-1, 0, 0), (1, 0, 0), ID3 / 2, 32))
    proj_s = render("p3-section", [(tube, "section")], (1.0, -0.42, 0.30),
                    (420, 340), R.bbox_points([tube]), margin=0.10,
                    tol=0.01, ground_z=None)

    ov = overlay("p3", proj)
    ov.text((xg, yg, 200), "F = 300 N", dx=-100, color=R.LOAD)
    # 200 mm: clamp face to the grip run's axis, in the bar's plane.
    ov.dim((18, -CLAMP_HALF, 0), (18, -Y_GRIP, 0), (95, 0, 0), "200 mm",
           dx=60, dy=40, gap=0.03)
    ov.dashed((2, -Y_GRIP, 0), (21, -Y_GRIP, 0))
    # 100 mm: the clamp's axis to the grip point, outboard of the grip.
    ov.dim((0, -Y_GRIP - 20, 0), (xg, -Y_GRIP - 20, 0), (0, -42, 0),
           "100 mm", dx=80, gap=0.1)
    ov.dashed((0, -Y_GRIP + 10, 0), (0, -Y_GRIP - 22, 0))
    ov.leader((0, -CLAMP_HALF - 1, -9), -40, -170, "critical section")
    ov.leader((8, 8, 17), 70, 90, "stem clamp", ha="left")
    ov.leader((xg, -Y_GRIP, -16), -20, -100, "grip point")
    so = ov.inset(WORK / "p3-section.png", proj_s, (30, 30, 420))
    so.leader((30, 0, OD3 / 2), 0, 0, "OD = 22 mm", at=(470, 90),
              ha="left")
    so.leader((30, ID3 / 2 * 0.5, -ID3 / 2 * 0.87), 0, 0, "ID = 18 mm",
              at=(470, 300), ha="left")
    so.text((240, 395), "tube section", color=R.DIM)
    ov.save(OUT / "hw6-p3-handlebar.png")


# ======================================================== Problem 4
# Bench vise with a gray-cast-iron body. x toward the user, z up.

R4 = 14.0                                  # fillet, jaw column to beam
CRIT4 = np.array([-55.0 + R4 * (1 - np.cos(np.pi / 4)), 50.0,
                  72.0 + R4 * (1 - np.sin(np.pi / 4))])


def model_p4():
    bench = box(-280, 230, -260, 260, -45, 0)
    base = cyl((-40, 0, 0), (0, 0, 1), 78.0, 16.0)
    base = fillet_edges(base, 3.0, lambda e: is_circle(e) and
                        at(e, "z", 16))
    lower = box(-115, 45, -50, 50, 16, 72)
    upright = box(-115, -55, -50, 50, 72, 168)
    body = lower.fuse(upright).clean()
    body = fillet_edges(body, R4, lambda e: is_line(e) and
                        at(e, "x", -55) and at(e, "z", 72))
    head = box(-115, -55, -62, 62, 124, 168)
    anvil = box(-178, -115, -42, 42, 132, 158)
    body = union(body, head, anvil)
    body = fillet_edges(body, 2.5, lambda e: is_line(e) and
                        at(e, "z", 168))
    jaw_f = box(-55, -46, -60, 60, 128, 168)
    slide = box(-50, 112, -30, 30, 84, 116)
    mjaw = box(25, 75, -58, 58, 84, 168)
    mjaw = fillet_edges(mjaw, 2.5, lambda e: is_line(e) and
                        at(e, "z", 168))
    movable = union(slide, mjaw)
    jaw_m = box(16, 25, -60, 60, 128, 168)
    for x0 in (-46.0, 16.0):                         # serrations
        for z in np.arange(131, 167, 5.0):
            g = box(x0 - 0.7, x0 + 0.7, -61, 61, z, z + 1.4)
            if x0 < 0:
                jaw_f = jaw_f.cut(g)
            else:
                jaw_m = jaw_m.cut(g)
    screw = cyl((75, 0, 100), (1, 0, 0), 11.0, 60)
    hub = cyl((130, 0, 100), (1, 0, 0), 16.0, 22)
    hub = fillet_edges(hub, 2.0, is_circle)
    tbar = cyl((141, -105, 100), (0, 1, 0), 6.5, 210)
    balls = union(cq.Solid.makeSphere(10, cq.Vector(141, -105, 100)),
                  cq.Solid.makeSphere(10, cq.Vector(141, 105, 100)))
    handle = union(screw, hub, tbar, balls)
    work = box(-46, 16, -32, 32, 112, 200)
    return dict(bench=bench, base=base, body=body, movable=movable,
                jaws=union(jaw_f, jaw_m), handle=handle, work=work)


def p4_vise():
    m = model_p4()
    mark = cq.Solid.makeSphere(4.0, cq.Vector(*CRIT4))
    parts = [(m["bench"], "wood"), (m["base"], "cast_iron"),
             (m["body"], "cast_iron"), (m["movable"], "cast_iron"),
             (m["jaws"], "dark_steel"), (m["handle"], "chrome"),
             (m["work"], "aluminum"), (mark, "mark")]
    view = (0.80, 0.95, 0.62)
    fit = R.bbox_points([m["body"], m["movable"], m["handle"], m["work"],
                         m["base"]])
    proj = render("p4", parts, view, (1700, 1250), fit, ground_z=-45,
                  margin=0.06)
    ov = overlay("p4", proj)
    ov.leader(CRIT4, 110, -190, "critical point", ha="left")
    ov.leader((-85, 50, 100), 190, -30, "body (gray cast iron)",
              ha="left")
    ov.leader((-15, 20, 200), 30, 80, "workpiece", ha="left")
    ov.leader((50, 58, 150), -170, 120, "movable jaw", ha="right")
    ov.leader((141, 105, 100), 70, -40, "screw handle", ha="left")
    ov.leader((-160, 42, 150), -60, 50, "anvil", ha="right")
    ov.save(OUT / "hw6-p4-bench-vise.png")


# ======================================================== Problem 5
# Foot-pedal crank: shaft along +x out of the boss face at x = 0, elbow,
# pedal arm toward the operator (-y), force straight down on the pad.

D5, LS, LA = 20.0, 150.0, 200.0
RE = 30.0                              # elbow bend radius
Z_PAD = D5 / 2 + 12                    # top of the pedal pad


def model_p5():
    collar = cyl((-60, 0, 0), (1, 0, 0), 15.0, 60.0)
    c45 = np.cos(np.pi / 4)
    path = wire(line((0, 0, 0), (LS - RE, 0, 0)),
                arc((LS - RE, 0, 0), (LS - RE + RE * c45, -RE + RE * c45, 0),
                    (LS, -RE, 0)),
                line((LS, -RE, 0), (LS, -LA - 20, 0)))
    bar = (cq.Workplane("YZ").circle(D5 / 2)
           .sweep(cq.Workplane().add(path)).val())
    crank = collar.fuse(bar)
    crank = fillet_edges(crank, 1.0, lambda e: is_circle(e) and
                         at(e, "x", 0, 0.1) and
                         abs(e.radius() - D5 / 2) < 0.1)
    pad = box(LS - 38, LS + 38, -LA - 48, -LA + 48, D5 / 2, Z_PAD)
    pad = fillet_edges(pad, 6.0, lambda e: is_line(e) and
                       at(e, "z", D5 / 2 + 6, 1))
    for k in range(-3, 4):
        pad = pad.cut(box(LS - 30, LS + 30, -LA + 12 * k - 2.5,
                          -LA + 12 * k + 2.5, Z_PAD - 3, Z_PAD + 1))
    pedal = crank.fuse(pad)

    hub = cyl((-55, 0, 0), (1, 0, 0), 32.0, 55.0)
    hub = fillet_edges(hub, 2.0, lambda e: is_circle(e) and
                       at(e, "x", 0, 0.1) and e.radius() > 30)
    hub = hub.cut(box(-56, 1, -4, 4, 12, 19.5))          # keyway
    key = box(-55, 0.8, -4, 4, 12.5, 19)
    frame = box(-110, -70, -95, 95, -120, 80)
    frame = fillet_edges(frame, 4.0, lambda e: is_line(e) and
                         at(e, "x", -90, 1))
    bearing = cyl((-70, 0, 0), (1, 0, 0), 38.0, 15.0)
    return dict(pedal=pedal, boss=hub, key=key, frame=frame,
                bearing=bearing)


def p5_crank():
    m = model_p5()
    load = force_arrow((LS, -LA, Z_PAD + 115), (LS, -LA, Z_PAD + 1),
                       r=2.8, head_r=8.0, head_len=26)
    # The crank's material is the question in parts (c) and (d), so it is
    # drawn as plain metal; the boss is painted, not cast-iron gray.
    parts = [(m["pedal"], "steel"), (m["boss"], "paint_gray"),
             (m["key"], "dark_steel"), (m["frame"], "fixed"),
             (m["bearing"], "dark_steel"), (load, "load")]
    view = (0.95, -0.62, 0.62)
    fit = R.bbox_points([m["pedal"], load]) + [
        (LS + 90, -LA, 0), (LS + 90, 0, 0), (0, 90, 0), (LS, 90, 0),
        (-60, 0, 40), (-60, 0, -40)]
    proj = render("p5", parts, view, (1800, 1250), fit, ground_z=-120,
                  margin=0.04)
    ov = overlay("p5", proj)
    ov.text((LS, -LA, Z_PAD + 115), "F = 400 N", dy=32, color=R.LOAD)
    ov.dim((0, 36, 0), (LS, 36, 0), (0, 44, 0), "150 mm", dx=40, dy=50,
           gap=0.1)
    ov.dashed((LS, 2, 0), (LS, 40, 0))
    ov.dim((LS + 40, 0, 0), (LS + 40, -LA, 0), (44, 0, 0), "200 mm",
           dx=20, dy=-51, gap=0.1)
    ov.dashed((LS, 0, 0), (LS + 44, 0, 0))
    # Label positions are in pixels, chosen against the projected points.
    ov.leader((100, 0, -D5 / 2), 0, 0, "d = 20 mm", at=(1185, 822),
              ha="right")
    ov.leader((1.0, 0, D5 / 2), 0, 0, "fillet, $K_t$ = 2.0", at=(1300, 430),
              ha="left")
    ov.leader((-30, 0, 32), 0, 0, "boss, keyed to linkage", at=(900, 170),
              ha="center")
    ov.save(OUT / "hw6-p5-pedal-crank.png")


# ================================================================ main

FIGS = {"p1": p1_bracket, "p2": p2_extension, "p3": p3_handlebar,
        "p4": p4_vise, "p5": p5_crank}
MODELS = {"p1": model_p1, "p2": model_p2, "p3": model_p3, "p4": model_p4,
          "p5": model_p5}


def write_step(out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    for key, build in MODELS.items():
        asm = cq.Assembly(name=f"hw6-{key}")
        for part, solid in build().items():
            asm.add(cq.Workplane().add(solid), name=part)
        asm.export(str(out_dir / f"hw6-{key}.step"))
        print("wrote", out_dir / f"hw6-{key}.step")


if __name__ == "__main__":
    import os
    keys = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--step" in sys.argv:
        write_step(Path(__file__).resolve().parent / "cad")
        os._exit(0)          # cadquery 2.8 can segfault tearing down Assemblies
    for k in keys or list(FIGS):
        FIGS[k]()
        print("done", k, flush=True)
