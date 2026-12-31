#!/usr/bin/env python3
"""Homework 10 Problem 5 (torque and preload: bike stem bolt): one animated,
annotated 3D clip of the stem that clamps a bicycle's handlebar.

    xvfb-run -a python make_hw10_p5_stem_bolt.py                    # the MP4 and the poster
    xvfb-run -a python make_hw10_p5_stem_bolt.py --preview 3,9,20   # stills in /tmp

Needs cadquery, pyvista, matplotlib, pillow and imageio-ffmpeg; PyVista
renders off screen, which on a Linux runner needs a virtual display
(xvfb-run). Built on scripts/friday_preview/anim_kit.py. Units are
millimetres. Writes hw10-p5-stem-bolt.mp4 (1280 by 640, 20 fps) and
hw10-p5-stem-bolt-poster.png (the 3D view without the caption band) here.

What it shows, in order:

1. "bike": the front of an illustrative bicycle (head tube, fork, front
   tire, handlebar, stem); handlebar, stem, fork steerer and faceplate
   labeled;
2. "plate": close on the faceplate: its four M5 x 0.8 bolts and the
   "6 N·m max" marking;
3. "torque": a torque wrench turns one bolt to 6 N·m, drawn as a torque
   arrow about the bolt's axis;
4. "fbd": that bolt pulled out as a free body, in tension at both ends with
   F_i = ? (no value), the clamp force on the bar drawn beside the faceplate,
   and the givens: class 8.8, A_t = 14.2 mm^2, S_p = 600 MPa, K = 0.2 dry;
5. "conditions": the two thread conditions side by side as givens, dry
   (K = 0.2) and with anti-seize (K = 0.15), both at the same 6 N·m, each
   with F_i = ?.

Only the givens appear: no preload, stress, percentage of proof or
comparison of the two preloads (those are the answers to parts a to c), and
no preload arrow is drawn in segment 5, so no arrow length hints at one.

The bicycle is illustrative, sized like a road or gravel bike's front end
(31.8 mm bar, 28.6 mm steerer), not analyzed.
"""

from __future__ import annotations

import io
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts" / "friday_preview"))
import anim_kit as ak  # noqa: E402

HERE = Path(__file__).resolve().parent
NAME = "hw10-p5-stem-bolt"
LOAD = "#1f2937"                       # torque arrows, dark ink

# ---------------------------------------------------------------- givens
T_GIVEN = 6.0                          # N·m, the stem's marking and the wrench setting
K_DRY, K_SEIZE = 0.2, 0.15
AT, SP = 14.2, 600.0                   # mm^2, MPa (course value for class 8.8)

# ---------------------------------------------------------------- geometry
BAR_X, BAR_Z, BAR_R = 100.0, 190.0, 15.9
EAR_FRONT = 111.0                      # the faceplate ears' front face, where the heads sit
BOLTS = [(-13.0, 213.0), (13.0, 213.0), (-13.0, 167.0), (13.0, 167.0)]
PICK = 0                               # the bolt the wrench turns
COL = dict(frame="#1d4ed8", fork="#374151", tire="#2b2f36", rim="#9aa3ad", steerer="#9ca3af",
           stem="#4b5563", plate="#1f2328", bar="#c7ccd3", grip="#111827", bolt="#c9ced6",
           cap="#6b7280", wrench="#6b7280", whead="#d1d5db", seize="#c2703d",
           headset="#374151", bit="#9ca3af")


def cyl(r, h, p, d=(0, 0, 1)):
    import cadquery as cq
    return cq.Solid.makeCylinder(r, h, cq.Vector(*p), cq.Vector(*d))


def box(x0, x1, y0, y1, z0, z1):
    import cadquery as cq
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, pnt=cq.Vector(x0, y0, z0))


def bike_parts():
    import cadquery as cq
    head_tube = cyl(25, 140, (0, 0, 0)).cut(cyl(20, 140, (0, 0, 0)))
    tt = cyl(16, 380, (-15, 0, 115), (-1, 0, -0.08))
    dt = cyl(19, 420, (-12, 0, 35), (-1, 0, -0.65))
    frame = head_tube.fuse(tt).fuse(dt)
    crown = box(-28, 32, -56, 56, -34, -4)
    legs = None
    for y in (-46.0, 46.0):
        leg = cyl(15, 420, (6, y, -24), (0.25, 0, -1))
        legs = leg if legs is None else legs.fuse(leg)
    fork = crown.fuse(legs).fuse(cyl(18, 6, (0, 0, -4)))
    steerer = cyl(14.3, 225, (0, 0, -20))
    headset = cyl(24, 6, (0, 0, 140)).cut(cyl(14.3, 6, (0, 0, 140)))
    clamp = cyl(21, 42, (0, 0, 168)).cut(cyl(14.3, 42, (0, 0, 168)))
    body = box(12, 80, -14, 14, 173, 204)
    bar_seat = box(70, BAR_X - 2, -22, 22, 159, 221)
    stem = clamp.fuse(body).fuse(bar_seat)
    bar_cut = cyl(BAR_R + 0.3, 60, (BAR_X, -30, BAR_Z), (0, 1, 0))
    stem = stem.cut(bar_cut)
    cap = cyl(19, 5, (0, 0, 210))
    shell = cyl(22, 44, (BAR_X, -22, BAR_Z), (0, 1, 0)).intersect(box(BAR_X + 1, 140, -30, 30,
                                                                       100, 300))
    ears = box(BAR_X + 1, EAR_FRONT, -22, 22, 159, 177).fuse(
        box(BAR_X + 1, EAR_FRONT, -22, 22, 203, 221))
    plate = shell.fuse(ears).cut(bar_cut)
    for y, z in BOLTS:
        hole = cyl(2.75, 60, (60, y, z), (1, 0, 0))
        plate = plate.cut(hole)
        stem = stem.cut(cyl(2.5, 30, (BAR_X - 16, y, z), (1, 0, 0)))
    bar = cyl(BAR_R, 110, (BAR_X, -55, BAR_Z), (0, 1, 0))
    for s in (-1, 1):
        y0 = 55 if s > 0 else -100
        bar = bar.fuse(cq.Solid.makeCone(BAR_R if s > 0 else 11.1, 11.1 if s > 0 else BAR_R, 45,
                                         cq.Vector(BAR_X, y0, BAR_Z), cq.Vector(0, 1, 0)))
        bar = bar.fuse(cyl(11.1, 270, (BAR_X, 100 if s > 0 else -370, BAR_Z), (0, 1, 0)))
    grips = cyl(16, 120, (BAR_X, 250, BAR_Z), (0, 1, 0)).fuse(
        cyl(16, 120, (BAR_X, -370, BAR_Z), (0, 1, 0)))
    return dict(frame=frame, fork=fork, steerer=steerer, headset=headset, stem=stem, cap=cap,
                plate=plate, bar=bar, grip=grips)


AXLE = (6 + 0.2425 * 420, 0.0, -24 - 0.9701 * 420)


def wheel_meshes():
    import pyvista as pv
    tire = pv.ParametricTorus(ringradius=330, crosssectionradius=26, u_res=160, v_res=30)
    rim = pv.ParametricTorus(ringradius=304, crosssectionradius=10, u_res=160, v_res=16)
    out = []
    for m in (tire, rim):
        m = m.rotate_x(90, inplace=False).translate(AXLE, inplace=False)
        out.append(m)
    return out


def bolt_meshes():
    """An M5 x 0.8 socket head cap screw along +x: head x = 0 to 5 (its top at
    x = 5), shank back to x = -23, threads on the last 14 mm. Returns (body,
    threads)."""
    import pyvista as pv
    head = pv.Cylinder(center=(2.5, 0, 0), direction=(1, 0, 0), radius=4.25, height=5,
                       resolution=40)
    sock = pv.Cylinder(center=(5.02, 0, 0), direction=(1, 0, 0), radius=2.2, height=0.06,
                       resolution=6)
    shank = pv.Cylinder(center=(-11.5, 0, 0), direction=(1, 0, 0), radius=2.3, height=23,
                        resolution=30)
    threads = None
    for x in np.arange(-22.6, -8.5, 0.8):
        r = pv.Cylinder(center=(x, 0, 0), direction=(1, 0, 0), radius=2.55, height=0.38,
                        resolution=30)
        threads = r if threads is None else threads.merge(r)
    return head.merge(shank).triangulate(), sock.triangulate(), threads.triangulate()


def wrench_solids():
    """A small torque wrench with a hex bit, the bit along +x from the bolt
    head's socket (x = 2 to 36), the handle pointing up (+z)."""
    bit = cyl(2.0, 34, (2, 0, 0), (1, 0, 0))
    head = cyl(9, 14, (34, 0, 0), (1, 0, 0))
    body = cyl(6, 200, (41, 0, 8), (0, 0, 1))
    grip = cyl(9.5, 70, (41, 0, 140), (0, 0, 1))
    return dict(bit=bit, whead=head, wrench=body, grip=grip)


def force_arrow(tip, direction, length, r_shaft=1.6, r_tip=3.8, tip_len=8.0):
    import pyvista as pv
    d = ak.unit(*direction)
    tip = np.array(tip, float)
    tip_len = min(tip_len, 0.6 * length)
    shaft_len = max(length - tip_len, 0.2)
    base = tip - d * length
    shaft = pv.Cylinder(center=base + d * shaft_len / 2, direction=d, radius=r_shaft,
                        height=shaft_len, resolution=20)
    cone = pv.Cone(center=tip - d * tip_len / 2, direction=d, height=tip_len, radius=r_tip,
                   resolution=24)
    return shaft.triangulate().merge(cone.triangulate())


def torque_arrow_x(center, radius, a0, a1, r_tube=1.2, r_tip=3.2, tip_len=7.0):
    """A curved torque arrow about the x axis through center, angle measured
    from +y toward +z, from a0 to a1 (radians), its head at a1."""
    import pyvista as pv
    c = np.array(center, float)
    sgn = 1.0 if a1 > a0 else -1.0
    a_end = a1 - sgn * tip_len / radius
    a = np.linspace(a0, a_end, 50)
    pts = np.c_[np.full_like(a, c[0]), c[1] + radius * np.cos(a), c[2] + radius * np.sin(a)]
    tube = pv.lines_from_points(pts).tube(radius=r_tube, n_sides=14)
    d = sgn * np.array([0.0, -math.sin(a_end), math.cos(a_end)])
    cone = pv.Cone(center=pts[-1] + d * tip_len / 2, direction=d, height=tip_len, radius=r_tip,
                   resolution=24)
    return tube.triangulate().merge(cone.triangulate())


# ------------------------------------------------------------------- scene
def build_scene(size):
    pl = ak.plotter(size)
    sc = dict(pl=pl, bike=[])
    for name, solid in bike_parts().items():
        mesh, edges = ak.to_mesh(solid, 0.25 if name in ("plate", "stem", "cap") else 0.6, 0.15)
        acts = [pl.add_mesh(mesh, color=COL[name], smooth_shading=True, specular=0.35,
                            specular_power=25, render=False)]
        if edges.n_points:
            acts.append(pl.add_mesh(edges, color=ak.INK, line_width=1.0, render=False))
        sc["bike"] += acts
        sc[name] = acts
    for m, c in zip(wheel_meshes(), (COL["tire"], COL["rim"])):
        sc["bike"].append(pl.add_mesh(m, color=c, smooth_shading=True, specular=0.2,
                                      render=False))
    body, sock, threads = bolt_meshes()
    sc["bolts"] = []
    for y, z in BOLTS + [(0.0, 0.0)]:                     # the last one: the second free body
        acts = dict(body=pl.add_mesh(body, color=COL["bolt"], smooth_shading=True, specular=0.5,
                                     render=False),
                    sock=pl.add_mesh(sock, color="#111827", render=False),
                    threads=pl.add_mesh(threads, color=COL["bolt"], smooth_shading=True,
                                        specular=0.5, render=False))
        sc["bolts"].append((y, z, acts))
    sc["wrench"] = []
    for name, solid in wrench_solids().items():
        mesh, edges = ak.to_mesh(solid, 0.2, 0.15)
        sc["wrench"].append(pl.add_mesh(mesh, color=COL[name], smooth_shading=True,
                                        specular=0.5, render=False))
        if edges.n_points:
            sc["wrench"].append(pl.add_mesh(edges, color=ak.INK, line_width=1.0, render=False))
    sc["meshes"] = {}
    for key, color in (("t_head", ak.TENSION), ("t_end", ak.TENSION), ("c_front", ak.COMPRESSION),
                       ("c_back", ak.COMPRESSION), ("tq", LOAD), ("tq2", LOAD)):
        m = force_arrow((0, 0, 0), (0, 0, 1), 10.0)
        sc["meshes"][key] = m
        sc[key] = pl.add_mesh(m, color=color, smooth_shading=True, specular=0.3, render=False)
    return sc


SEGMENTS = [
    (0.0, 7.0, "bike", "The stem clamps the handlebar"),
    (7.0, 14.0, "plate", "The faceplate gives a torque limit"),
    (14.0, 22.0, "torque", "A torque wrench tightens one bolt"),
    (22.0, 32.0, "fbd", "The stretched bolt clamps the bar"),
    (32.0, 41.0, "conditions", "Same torque, two thread conditions"),
]

CAM_BIKE = ((700.0, -700.0, 600.0), (40.0, 0.0, 80.0), (0, 0, 1), 30.0)
CAM_BIKE_2 = ((600.0, -600.0, 540.0), (50.0, 0.0, 110.0), (0, 0, 1), 30.0)
CAM_PLATE = ((330.0, -120.0, 245.0), (100.0, 6.0, 190.0), (0, 0, 1), 30.0)
CAM_TORQUE = ((400.0, -175.0, 300.0), (120.0, 0.0, 225.0), (0, 0, 1), 30.0)
CAM_FBD = ((208.0, -245.0, 276.0), (162.0, -13.0, 205.0), (0, 0, 1), 30.0)
FB_A = np.array([520.0, 0.0, 660.0])   # where the two free bodies sit in segment 5
FB_B = FB_A + np.array([0.0, 0.0, -30.0])
_MID = FB_A + np.array([0.0, 0.0, -15.0])
CAM_COND = (tuple(_MID + np.array([81.0, -128.0, 38.0])), tuple(_MID + np.array([-6.0, 0.0, 0.0])),
            (0, 0, 1), 30.0)
PULL = 62.0                            # how far the free-body bolt comes out, mm


def camera(t, kind, t0, t1):
    if kind == "bike":
        return ak.lerp_cam(CAM_BIKE, CAM_BIKE_2, ak.phase(t, t0, t1))
    if kind == "plate":
        return ak.lerp_cam(CAM_BIKE_2, CAM_PLATE, ak.phase(t, t0, t0 + 2.5))
    if kind == "torque":
        return ak.lerp_cam(CAM_PLATE, CAM_TORQUE, ak.phase(t, t0, t0 + 2.0))
    if kind == "fbd":
        return ak.lerp_cam(CAM_TORQUE, CAM_FBD, ak.phase(t, t0, t0 + 2.5))
    return CAM_COND


def wrench_state(t, kind, t0):
    """(approach distance along +x, turn in degrees, visibility)."""
    if kind == "torque":
        come = 90.0 * (1 - ak.phase(t, t0 + 1.0, t0 + 2.6))
        turn = -40.0 * ak.phase(t, t0 + 3.0, t0 + 6.0)
        return come, turn, 1.0
    if kind == "fbd":
        go = ak.phase(t, t0, t0 + 1.0)
        return 120.0 * go, -40.0, 1 - go
    return 0.0, 0.0, 0.0


def rot_x(deg):
    a = math.radians(deg)
    m = np.eye(4)
    m[1:3, 1:3] = [[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]
    return m


def render_3d(sc, t, kind, t0, t1, k=1.0):
    pl = sc["pl"]
    cond = kind == "conditions"
    for a in sc["bike"]:
        a.visibility = not cond
    come, turn, wvis = wrench_state(t, kind, t0)
    pull = PULL * ak.phase(t, t0 + 1.0, t0 + 3.0) if kind == "fbd" else 0.0
    yb, zb = BOLTS[PICK]
    for j, (y, z, acts) in enumerate(sc["bolts"]):
        if j < len(BOLTS):
            pos = np.array([EAR_FRONT, y, z])
            rot = np.eye(4)
            if j == PICK:
                if kind == "torque":
                    rot = rot_x(turn)
                elif kind in ("fbd",):
                    rot = rot_x(-40.0)
                    pos = pos + np.array([pull, 0, 0])
                elif cond:
                    pos = FB_A
            vis = (not cond) or j == PICK
        else:
            pos, rot, vis = FB_B, np.eye(4), cond
        m = rot.copy()
        m[:3, 3] = pos
        for key, a in acts.items():
            a.visibility = vis
            a.user_matrix = m
        if j == len(BOLTS):
            acts["threads"].prop.color = COL["seize"]
    m = rot_x(turn)
    m[:3, 3] = (EAR_FRONT + 3.0 + come, yb, zb)
    for a in sc["wrench"]:
        a.visibility = wvis > 0.02
        a.user_matrix = m
        a.prop.opacity = max(wvis, 0.0)
    # force arrows on the free body and the clamp on the bar
    fb = kind == "fbd" and t > t0 + 3.2
    fa = ak.phase(t, t0 + 3.2, t0 + 4.0) if kind == "fbd" else 0.0
    L = 30.0 * fa
    hx = EAR_FRONT + pull
    specs = {"t_head": ((hx + 5 + 3 + L, yb, zb), (1, 0, 0)),
             "t_end": ((hx - 23 - 3 - L, yb, zb), (-1, 0, 0))}
    ca = ak.phase(t, t0 + 5.0, t0 + 5.8) if kind == "fbd" else 0.0
    Lc = 30.0 * ca
    specs_c = {"c_front": ((BAR_X + BAR_R + 0.5, -27.0, BAR_Z), (-1, 0, 0)),
               "c_back": ((BAR_X - BAR_R - 0.5, -27.0, BAR_Z), (1, 0, 0))}
    for key, (tip, d) in specs.items():
        sc[key].visibility = bool(fb and L > 2)
        if sc[key].visibility:
            sc["meshes"][key].copy_from(force_arrow(tip, d, L))
    for key, (tip, d) in specs_c.items():
        sc[key].visibility = bool(kind == "fbd" and Lc > 2)
        if sc[key].visibility:
            sc["meshes"][key].copy_from(force_arrow(tip, d, Lc))
    tq = kind == "torque" and t > t0 + 2.8
    sc["tq"].visibility = tq
    if tq:
        sc["meshes"]["tq"].copy_from(torque_arrow_x((EAR_FRONT + 3.0 + 41.0, yb, zb), 20.0,
                                                    2.6, -1.0))
    sc["tq2"].visibility = cond
    if cond:
        arcs = [torque_arrow_x((FB_A[0] + 7.0, FB_A[1], FB_A[2]), 9.5, 2.6, -1.0, r_tube=0.9,
                               r_tip=2.4, tip_len=5.0),
                torque_arrow_x((FB_B[0] + 7.0, FB_B[1], FB_B[2]), 9.5, 2.6, -1.0, r_tube=0.9,
                               r_tip=2.4, tip_len=5.0)]
        sc["meshes"]["tq2"].copy_from(arcs[0].merge(arcs[1]))
    ak.set_camera(pl, camera(t, kind, t0, t1))
    img = ak.snapshot(pl)
    annotate(img, sc, t, kind, t0, t1, k, pull, turn)
    return img


# ------------------------------------------------------------- annotations
_MATH = {}


def math_img(tex, size, color=ak.INK):
    key = (tex, int(size), color)
    if key not in _MATH:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from PIL import Image
        matplotlib.rcParams["mathtext.fontset"] = "dejavusans"
        fig = plt.figure(figsize=(0.1, 0.1), dpi=100)
        fig.text(0, 0, tex, fontsize=size * 0.72, color=color)
        buf = io.BytesIO()
        fig.savefig(buf, dpi=100, transparent=True, bbox_inches="tight", pad_inches=0.03)
        plt.close(fig)
        buf.seek(0)
        _MATH[key] = Image.open(buf).convert("RGBA")
    return _MATH[key]


def paste_math(img, xy, tex, size, k=1.0, anchor="lm", alpha=1.0, color=ak.INK, scaled=True):
    if alpha <= 0:
        return
    m = math_img(tex, size * k, color)
    x, y = (xy[0] * k, xy[1] * k) if scaled else xy
    if anchor[0] == "m":
        x -= m.width / 2
    elif anchor[0] == "r":
        x -= m.width
    y -= m.height / 2 if anchor[1] == "m" else 0
    if alpha < 1:
        m = m.copy()
        m.putalpha(m.getchannel("A").point(lambda v: int(v * alpha)))
    img.paste(m, (int(x), int(y)), m)


def card(img, box_, k, alpha=1.0):
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    d = ImageDraw.Draw(layer, "RGBA")
    x0, y0, x1, y1 = [v * k for v in box_]
    d.rounded_rectangle([x0, y0, x1, y1], radius=12 * k, fill=(255, 255, 255, 242),
                        outline=(216, 221, 232, 255), width=max(1, round(2 * k)))
    img.paste(Image.blend(img, layer, alpha) if alpha < 1 else layer)


def marking(img, pl, k, alpha=1.0):
    """The "6 N·m max" printed on the faceplate, in white."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    x, y = ak.project(pl, (BAR_X + 22.2, 0.0, BAR_Z + 1.0))
    x0, y1 = ak.project(pl, (BAR_X + 22.2, -9.0, BAR_Z))
    x1, _ = ak.project(pl, (BAR_X + 22.2, 9.0, BAR_Z))
    size = int(abs(x1 - x0) * 0.36)
    if size < 13:
        return
    layer = img.copy()
    d = ImageDraw.Draw(layer)
    d.text((x, y), "6 N·m max", fill="#f3f4f6", font=ak.font(size, bold=True), anchor="mm")
    img.paste(Image.blend(img, layer, alpha) if alpha < 1 else layer)


def annotate(img, sc, t, kind, t0, t1, k, pull, turn):
    pl = sc["pl"]
    yb, zb = BOLTS[PICK]
    if kind == "bike":
        a = ak.phase(t, t0 + 0.6, t0 + 1.4) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (BAR_X, 300.0, BAR_Z + 16), 40, -60, "handlebar", k=k, alpha=a)
        ak.callout(img, pl, (45.0, -14.0, 195.0), -40, -100, "stem", k=k, alpha=a)
        ak.callout(img, pl, (0.0, -14.3, 157.0), -150, 40, "fork steerer", k=k, alpha=a)
        ak.callout(img, pl, (BAR_X + 12, -22.0, 170.0), 70, 80, "faceplate", k=k, alpha=a)
    if kind == "plate":
        marking(img, pl, k, ak.phase(t, t0 + 1.5, t0 + 2.3))
        a = ak.phase(t, t0 + 2.6, t0 + 3.2) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (EAR_FRONT + 5, -13.0, 167.0), 60, 90, "four bolts, M5 × 0.8",
                   k=k, alpha=a)
        ak.callout(img, pl, (BAR_X + 22, 9.0, BAR_Z - 6), 120, 40, "printed on the faceplate",
                   k=k, alpha=ak.phase(t, t0 + 3.6, t0 + 4.2) * (1 - ak.phase(t, t1 - 0.6,
                                                                              t1 - 0.1)))
    if kind == "torque":
        marking(img, pl, k)
        a = ak.phase(t, t0 + 2.6, t0 + 3.2)
        ang = math.radians(turn)
        ak.callout(img, pl, (EAR_FRONT + 3 + 41, yb - 70 * math.sin(ang) - 6.0,
                             zb + 70 * math.cos(ang)), -90, -40, "torque wrench",
                   k=k, alpha=a)
        if t > t0 + 3.0:
            paste_math(img, ak.project(pl, (EAR_FRONT + 44, yb + 26.0, zb + 20.0)),
                       r"$T = 6$ N$\cdot$m", 32, k, anchor="lm", scaled=False,
                       alpha=ak.phase(t, t0 + 3.0, t0 + 3.6))
    if kind == "fbd":
        marking(img, pl, k)
        a = ak.phase(t, t0 + 4.0, t0 + 4.6)
        p = ak.project(pl, (EAR_FRONT + pull + 8.0 + 15.0, yb, zb + 8.0))
        paste_math(img, (p[0], p[1] - 22 * k), r"$F_i = ?$", 34, k, anchor="mm", scaled=False,
                   alpha=a)
        ak.callout(img, pl, (EAR_FRONT + pull - 9.0, yb, zb - 3.0), 30, 70, "bolt in tension",
                   color=ak.TENSION, k=k, alpha=a)
        ak.callout(img, pl, (BAR_X + BAR_R + 15, -27.0, BAR_Z - 2.0), 40, 100,
                   "clamp on the bar", color=ak.COMPRESSION, k=k,
                   alpha=ak.phase(t, t0 + 5.8, t0 + 6.4))
        givens(img, k, ak.phase(t, t0 + 6.4, t0 + 7.2))
    if kind == "conditions":
        cond_labels(img, pl, t, t0, k)


def givens(img, k, alpha):
    if alpha <= 0:
        return
    from PIL import ImageDraw
    card(img, (900, 40, 1260, 330), k, alpha)
    rows = [r"M5$\times$0.8, class 8.8",
            r"$A_t = 14.2$ mm$^2$",
            r"$S_p = 600$ MPa",
            r"$T = 6$ N$\cdot$m,  $K = 0.2$ dry",
            r"$F_i = ?$"]
    ImageDraw.Draw(img)
    for j, tex in enumerate(rows):
        paste_math(img, (924, 82 + 52 * j), tex, 28, k, anchor="lm", alpha=alpha)


def cond_labels(img, pl, t, t0, k):
    a1 = ak.phase(t, t0 + 0.8, t0 + 1.6)
    a2 = ak.phase(t, t0 + 2.4, t0 + 3.2)
    for (p, name, ktex, color, a) in (
            (FB_A, "dry threads", r"$K = 0.2$", ak.INK, a1),
            (FB_B, "anti-seize on the threads", r"$K = 0.15$", "#9a4a1c", a2)):
        x, y = ak.project(pl, (p[0] - 16.0, p[1], p[2]))
        ak.callout(img, pl, (p[0] - 16.0, p[1] - 2.6, p[2] - 2.0), -60, 0, name, color=color,
                   k=k, alpha=a, size=27)
        xr, yr = ak.project(pl, (p[0] + 12.0, p[1], p[2]))
        paste_math(img, (xr + 20 * k, yr - 20 * k), r"$T = 6$ N$\cdot$m", 28, k, anchor="lm",
                   scaled=False, alpha=a)
        paste_math(img, (xr + 20 * k, yr + 18 * k), ktex + r",  $F_i = ?$", 28, k,
                   anchor="lm", scaled=False, alpha=a)


# ------------------------------------------------------------------- render
def render(preview=None):
    scene = build_scene(ak.VIEW)
    if preview:
        d = ak.preview_dir(NAME)
        for t in preview:
            t0, t1, kind, text = ak.segment(SEGMENTS, t)
            ak.caption(render_3d(scene, t, kind, t0, t1, 1.0), text).save(d / f"{t:05.2f}.png")
        print("previews in", d)
        return
    t = 13.0
    t0, t1, kind, _ = ak.segment(SEGMENTS, t)
    render_3d(scene, t, kind, t0, t1, 1.0).save(HERE / f"{NAME}-poster.png")
    print("wrote", f"{NAME}-poster.png")
    ak.encode(ak.run_frames(SEGMENTS, lambda t, kd, a, b, k: render_3d(scene, t, kd, a, b, k)),
              HERE / f"{NAME}.mp4")
    scene["pl"].close()


if __name__ == "__main__":
    if "--preview" in sys.argv:
        render([float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")])
    else:
        render()
    sys.stdout.flush()
    import os
    os._exit(0)
