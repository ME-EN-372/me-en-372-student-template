#!/usr/bin/env python3
"""Homework 9 Problem 5 (finite life on the S-N line: go-kart axle): one
animated, annotated 3D clip of a rental go-kart's live rear axle.

    xvfb-run -a python make_hw9_p5_kart_axle.py                    # the MP4 and the poster
    xvfb-run -a python make_hw9_p5_kart_axle.py --preview 3,9,20   # stills in /tmp

Needs cadquery, pyvista, matplotlib, pillow and imageio-ffmpeg; PyVista
renders off screen, which on a Linux runner needs a virtual display
(xvfb-run). Built on scripts/friday_preview/anim_kit.py. Units are
millimetres. Writes hw9-p5-kart-axle.mp4 (1280 by 640, 20 fps) and
hw9-p5-kart-axle-poster.png (the 3D view without the caption band) here.

What it shows, in order:

1. "drive": an illustrative rental go-kart (frame, seat, steering wheel,
   four wheels, an engine with a chain down to the rear axle) driving on a
   track, its wheels turning; frame, seat, engine and chain labeled;
2. "labels": the camera comes down behind the rear axle and the body fades:
   live axle, bearings, sprocket and wheel hubs labeled;
3. "hub": the right rear wheel and hub wobble as they turn: a bent hub from
   a curb strike, the reason the stress went up;
4. "stress": the ground pushes up on the wheels and the bearings push down
   (force arrows that keep their direction), the axle is colored by bending
   stress, tension at the bottom and compression on top, fixed in space, while
   one marked point on the surface rides round and changes color; an inset
   draws that point's stress against time, a sine with the statement's 350 MPa
   amplitude marked and one revolution bracketed;
5. "sn": empty S-N axes (log-log, stress amplitude against cycles, ticks at
   ten cubed and ten to the sixth only), setting up the problem.

The colors are qualitative (no stress values on the axle). Between the
bearings the bending moment from the wheel loads is constant, so the color
there is uniform along the axle; it falls to zero toward the wheels. The
rotation is slowed for the eye (the statement's axle turns at about 600 rpm).
No graded answer appears: no S-N constants, no life, no running time, no
stress for a given life and no S-N line.

The kart is illustrative, sized like a rental kart and not analyzed.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts" / "friday_preview"))
import anim_kit as ak  # noqa: E402

HERE = Path(__file__).resolve().parent
NAME = "hw9-p5-kart-axle"
LOAD = "#1f2937"                       # force arrows, dark ink (not a stress color)

# ---------------------------------------------------------------- geometry
RW, RF = 140.0, 125.0                  # rear and front wheel radii
RA = 12.5                              # the axle, 25 mm diameter
AX_L = 560.0                           # axle half length
XW, WW = 490.0, 130.0                  # rear wheel centre and width
XB = 300.0                             # bearings
XS = 225.0                             # sprocket and chain plane
YF = 1050.0                            # front axle
X_RAIL = 255.0
Z_RAIL = 110.0
WOBBLE = math.radians(5.0)             # the bent hub's tilt, exaggerated


def rot4(axis, angle, about=(0, 0, 0)):
    """4x4 rotation about an axis through a point."""
    a = np.asarray(axis, float)
    a = a / np.linalg.norm(a)
    c, s = math.cos(angle), math.sin(angle)
    x, y, z = a
    R = np.array([[c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s],
                  [y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s],
                  [z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)]])
    m = np.eye(4)
    m[:3, :3] = R
    p = np.asarray(about, float)
    m[:3, 3] = p - R @ p
    return m


def kart_parts():
    import cadquery as cq

    def V(*p):
        return cq.Vector(*[float(c) for c in p])

    def cyl(p, axis, r, h):
        return cq.Solid.makeCylinder(r, h, V(*p), V(*axis))

    def tube(a, b, r):
        a, b = np.asarray(a, float), np.asarray(b, float)
        return cyl(tuple(a), tuple(b - a), r, float(np.linalg.norm(b - a)))

    def ring(p, axis, ro, ri, h):
        return cyl(p, axis, ro, h).cut(cyl(p, axis, ri, h))

    def box(x0, x1, y0, y1, z0, z1):
        return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))

    def tire(r_out, r_in, width):
        prof = cq.Workplane("XY").center(0, (r_out + r_in) / 2).rect(width, r_out - r_in)
        rc = (r_out + r_in) / 2
        s = prof.revolve(360, (0, -rc, 0), (1, -rc, 0))
        try:
            s = s.edges().fillet(min(18.0, (r_out - r_in) / 2.5))
        except Exception:
            pass
        return s.val()

    def wheel(xc, r, width, side):
        """Tire and rim centred at x = xc on the axis y = 0, z = 0 (moved later).
        side = +1 for a wheel on the right (outer face toward +x)."""
        t = tire(r, r - 52, width)
        rim = ring((xc - width / 2 + 4, 0, 0), (1, 0, 0), r - 52, r - 60, width - 8)
        face_x = xc + side * (width / 2 - 14) - 5
        plate = cyl((face_x, 0, 0), (1, 0, 0), r - 56, 10)
        for i in range(5):
            a = 2 * math.pi * i / 5
            plate = plate.cut(cyl((face_x - 1, 0, 0), (1, 0, 0), 15, 12)
                              .translate(V(0, 50 * math.cos(a), 50 * math.sin(a))))
        return t.translate(V(xc, 0, 0)), rim.fuse(plate)

    parts = {}
    # rear wheels on the axle's axis (y = 0, z = RW), so they turn about it
    for name, s in (("wheel_l", -1), ("wheel_r", 1)):
        t, r = wheel(s * XW, RW, WW, s)
        parts[name + "_tire"] = t.translate(V(0, 0, RW))
        parts[name + "_rim"] = r.translate(V(0, 0, RW))
    for name, s in (("front_l", -1), ("front_r", 1)):
        t, r = wheel(s * 470, RF, 110, s)
        parts[name + "_tire"] = t.translate(V(0, YF, RF))
        parts[name + "_rim"] = r.translate(V(0, YF, RF))
    # hubs: a body and a flange each side, bolted to the wheel
    for name, s in (("hub_l", -1), ("hub_r", 1)):
        body = ring((min(s * 385, s * 425), 0, RW), (1, 0, 0), 30, RA + 0.2, 40)
        flange = ring((s * 425 if s > 0 else -428, 0, RW), (1, 0, 0), 58, RA + 0.2, 3)
        h = body.fuse(flange)
        for i in range(4):
            a = 2 * math.pi * i / 4 + 0.4
            h = h.fuse(cyl((min(s * 385, s * 431), 46 * math.cos(a), RW + 46 * math.sin(a)),
                           (1, 0, 0), 5, 46))
        parts[name] = h
    # the axle
    parts["axle"] = cyl((-AX_L, 0, RW), (1, 0, 0), RA, 2 * AX_L)
    # bearings in carriers bolted to the frame
    brg = None
    for s in (-1, 1):
        b = ring((s * XB - 16, 0, RW), (1, 0, 0), 38, RA + 0.3, 32)
        plate = box(s * XB - 6, s * XB + 6, -55, 55, RW - 50, RW + 60).cut(
            cyl((s * XB - 10, 0, RW), (1, 0, 0), 36, 20))
        b = b.fuse(plate)
        brg = b if brg is None else brg.fuse(b)
    parts["bearings"] = brg
    # sprocket on the axle, teeth round its rim
    sp = ring((XS - 3, 0, RW), (1, 0, 0), 62, RA + 0.2, 6)
    for i in range(30):
        a = 2 * math.pi * i / 30
        sp = sp.fuse(box(XS - 3, XS + 3, -3.5, 3.5, 60, 69).rotate(V(0, 0, 0), V(1, 0, 0),
                                                                  math.degrees(a))
                     .translate(V(0, 0, RW)))
    sp = sp.fuse(ring((XS - 12, 0, RW), (1, 0, 0), 26, RA + 0.2, 24))
    parts["sprocket"] = sp
    # the frame: two rails, cross tubes, bumpers, front axle beam, column
    fr = []
    for s in (-1, 1):
        fr.append(tube((s * X_RAIL, -60, Z_RAIL), (s * X_RAIL, 900, Z_RAIL), 14))
        fr.append(tube((s * X_RAIL, 900, Z_RAIL), (s * 190, YF + 120, Z_RAIL), 14))
        fr.append(tube((s * X_RAIL, 0, Z_RAIL), (s * XB, 0, RW - 50), 10))
        fr.append(tube((s * X_RAIL, 600, Z_RAIL), (s * 520, 640, Z_RAIL + 10), 11))
        fr.append(tube((s * 520, 640, Z_RAIL + 10), (s * 520, 420, Z_RAIL + 10), 11))
        fr.append(tube((s * 520, 420, Z_RAIL + 10), (s * X_RAIL, 380, Z_RAIL), 11))
        fr.append(tube((s * 190, YF + 120, Z_RAIL), (s * 120, YF + 260, Z_RAIL + 40), 12))
        fr.append(tube((s * 400, YF, RF), (s * 470 - s * 55, YF, RF), 9))
    fr.append(tube((-120, YF + 260, Z_RAIL + 40), (120, YF + 260, Z_RAIL + 40), 12))
    fr.append(tube((-X_RAIL, 900, Z_RAIL), (X_RAIL, 900, Z_RAIL), 14))
    fr.append(tube((-X_RAIL, 380, Z_RAIL), (X_RAIL, 380, Z_RAIL), 12))
    fr.append(tube((-X_RAIL, -60, Z_RAIL), (X_RAIL, -60, Z_RAIL), 14))
    fr.append(tube((-400, YF, RF), (400, YF, RF), 14))
    fr.append(tube((0, YF - 40, Z_RAIL), (0, 660, 420), 11))
    frame = fr[0]
    for f in fr[1:]:
        frame = frame.fuse(f)
    parts["frame"] = frame
    parts["steering"] = (cq.Solid.makeTorus(140, 13, V(0, 640, 435), V(0, -0.5, 0.87))
                         .fuse(tube((0, 660, 420), (0, 630, 440), 30)))
    seat = (cq.Workplane("XY").box(330, 360, 60).edges("|Z").fillet(40).val()
            .translate(V(-110, 270, Z_RAIL + 50)))
    back = (cq.Workplane("XY").box(330, 60, 380).edges("|Y").fillet(40).val()
            .rotate(V(0, 0, 0), V(1, 0, 0), -18).translate(V(-110, 90, Z_RAIL + 230)))
    parts["seat"] = seat.fuse(back)
    eng = box(XS - 160, XS - 15, 170, 360, 150, 330)
    eng = eng.fuse(cyl((XS - 88, 270, 330), (0, 0, 1), 52, 70))
    for i in range(5):
        eng = eng.fuse(cyl((XS - 88, 270, 345 + 11 * i), (0, 0, 1), 64, 4))
    eng = eng.fuse(box(XS - 150, XS - 25, 150, 380, Z_RAIL + 12, 150))
    parts["engine"] = eng
    parts["clutch"] = ring((XS - 3, 260, 230), (1, 0, 0), 24, 6, 6).fuse(
        cyl((XS - 18, 260, 230), (1, 0, 0), 9, 22))
    return parts


def chain_loop():
    """The chain: the convex hull of the two sprockets in the plane x = XS."""
    import pyvista as pv
    pts = []
    for (yc, zc, r) in ((0.0, RW, 66.0), (260.0, 230.0, 27.0)):
        for a in np.linspace(0, 2 * math.pi, 180, endpoint=False):
            pts.append((yc + r * math.cos(a), zc + r * math.sin(a)))
    pts = sorted(set(pts))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]
    hull.append(hull[0])
    P = np.array([(XS, y, z) for y, z in hull])
    return pv.lines_from_points(P).tube(radius=4.0, n_sides=10)


# ------------------------------------------------------------------- stress
def moment_share(x):
    """Bending moment over its peak along the axle: constant between the
    bearings, falling to zero at the wheel centres."""
    ax = np.abs(x)
    return np.where(ax <= XB, 1.0, np.clip((XW - ax) / (XW - XB), 0, 1))


def axle_stress(points):
    """Qualitative bending stress (-1 to 1): the wheel loads push up at the
    ends and the bearings push down inboard, so the bottom is in tension."""
    return moment_share(points[:, 0]) * np.clip(-(points[:, 2] - RW) / RA, -1, 1)


STEEL = np.array(ak.rgb("#9aa3ad"))


def stress_rgb(val, u):
    c = ak.cmap(val)
    return (np.clip(STEEL * (1 - u) + c * u, 0, 1) * 255).astype(np.uint8)


# -------------------------------------------------------------------- scene
COLORS = dict(tire="#2b2f36", rim="#c9ced6", front_tire="#2b2f36", hub="#7c8792",
              bearings="#d1d5db", sprocket="#6b7280", frame="#dc2626", steering="#1f2937",
              seat="#1e3a8a", engine="#9ca3af", clutch="#6b7280", chain="#374151")
REAR_SPIN = ("wheel_l_tire", "wheel_l_rim", "wheel_r_tire", "wheel_r_rim", "hub_l", "hub_r",
             "sprocket")
FRONT_SPIN = ("front_l_tire", "front_l_rim", "front_r_tire", "front_r_rim")
BODY = ("frame", "steering", "seat", "engine", "clutch", "chain") + FRONT_SPIN


def color_of(name):
    if name.endswith("_tire"):
        return COLORS["tire"]
    if name.endswith("_rim"):
        return COLORS["rim"]
    if name.startswith("hub"):
        return COLORS["hub"]
    return COLORS[name]


def build_scene(size):
    import pyvista as pv
    pl = ak.plotter(size)
    acts = {}
    for name, solid in kart_parts().items():
        if name == "axle":
            continue
        tol = 0.6 if name in ("frame", "seat", "engine") else 0.4
        mesh, edges = ak.to_mesh(solid, tol, 0.15)
        a = [pl.add_mesh(mesh, color=color_of(name), smooth_shading=True, specular=0.3,
                         specular_power=20, render=False)]
        if edges.n_points and not name.endswith("_tire"):
            a.append(pl.add_mesh(edges, color=ak.INK, line_width=1.0, render=False))
        acts[name] = a
    acts["chain"] = [pl.add_mesh(chain_loop(), color=COLORS["chain"], smooth_shading=True,
                                 render=False)]
    # the axle: a fine structured cylinder so the stress colors are smooth
    th = np.linspace(0, 2 * math.pi, 97)
    x = np.linspace(-AX_L, AX_L, 241)
    X, T = np.meshgrid(x, th, indexing="ij")
    g = pv.StructuredGrid(X, RA * np.cos(T), RW + RA * np.sin(T))
    axle = g.extract_surface(algorithm="dataset_surface").triangulate().compute_normals(split_vertices=False)
    axle.point_data["rgb"] = stress_rgb(axle_stress(axle.points), 0)
    scene = dict(pl=pl, acts=acts, axle=axle)
    scene["axle_a"] = pl.add_mesh(axle, scalars="rgb", rgb=True, smooth_shading=True,
                                  ambient=0.3, diffuse=0.8, specular=0.25, render=False)
    for xe in (-AX_L, AX_L):
        pl.add_mesh(pv.Disc(center=(xe, 0, RW), inner=0, outer=RA, normal=(1, 0, 0), c_res=48),
                    color="#9aa3ad", render=False)
    # the ground and its moving dashes
    scene["ground"] = pl.add_mesh(pv.Plane(center=(0, 600, -0.5), direction=(0, 0, 1),
                                           i_size=4200, j_size=9000),
                                  color="#e5e7eb", ambient=0.4, render=False)
    dashes = None
    for i in range(-16, 22):
        for xd in (-900, 900):
            d = pv.Plane(center=(xd, 300 * i, 0.5), direction=(0, 0, 1), i_size=30, j_size=150)
            dashes = d if dashes is None else dashes.merge(d)
    scene["dashes"] = pl.add_mesh(dashes, color="#9ca3af", ambient=0.5, render=False)
    # the marked point, and the force arrows (rebuilt each frame)
    scene["dot_mesh"] = pv.Sphere(radius=6.5, theta_resolution=24, phi_resolution=24)
    scene["dot"] = pl.add_mesh(scene["dot_mesh"], color="#111827", render=False)
    scene["arrows"] = []
    return scene


# ------------------------------------------------------------------- timing
SEGMENTS = [
    (0.0, 7.0, "drive", "A rental go-kart on the track"),
    (7.0, 14.0, "labels", "The rear axle turns with the wheels"),
    (14.0, 21.0, "hub", "A curb strike bent this hub"),
    (21.0, 34.0, "stress", "Bending stress reverses every revolution"),
    (34.0, 40.0, "sn", "Now place it on S-N axes"),
]
T_STRESS = 21.0
REV_S = 3.0                            # s per revolution once slowed for the eye


def omega(t):
    """Wheel speed, rad/s: fast while driving, slowed for the eye after."""
    fast, slow = 2 * math.pi / 0.9, 2 * math.pi / REV_S
    return fast + (slow - fast) * ak.phase(t, 6.0, 9.0)


_TT = np.linspace(0, 45, 9001)
_TH = np.concatenate([[0], np.cumsum([omega(t) * (_TT[1] - _TT[0]) for t in _TT[:-1]])])


def theta(t):
    return float(np.interp(t, _TT, _TH))


def dot_phi(t):
    """The marked point's angle from the front of the axle, zero when the
    stress segment starts; the axle turns forward (top toward the front)."""
    return theta(t) - theta(T_STRESS)


def dot_pos(t):
    p = dot_phi(t)
    return np.array([0.0, (RA + 2.0) * math.cos(p), RW - (RA + 2.0) * math.sin(p)])


def dot_stress(t):
    return math.sin(dot_phi(t))        # bottom in tension


CAM_DRIVE0 = ((2350.0, -1250.0, 1350.0), (0.0, 480.0, 180.0), (0.0, 0.0, 1.0), 30.0)
CAM_DRIVE1 = ((2500.0, -400.0, 1250.0), (0.0, 480.0, 180.0), (0.0, 0.0, 1.0), 30.0)
CAM_AXLE = ((950.0, -1550.0, 620.0), (0.0, 60.0, 170.0), (0.0, 0.0, 1.0), 30.0)
CAM_HUB = ((1250.0, -900.0, 380.0), (330.0, 60.0, 150.0), (0.0, 0.0, 1.0), 30.0)
CAM_STRESS = ((40.0, -1200.0, 300.0), (40.0, 0.0, 175.0), (0.0, 0.0, 1.0), 29.0)


def camera(t, kind, t0, t1):
    if kind == "drive":
        return ak.lerp_cam(CAM_DRIVE0, CAM_DRIVE1, ak.phase(t, t0, t1))
    if kind == "labels":
        return ak.lerp_cam(CAM_DRIVE1, CAM_AXLE, ak.phase(t, t0, t0 + 3.0))
    if kind == "hub":
        return ak.lerp_cam(CAM_AXLE, CAM_HUB, ak.phase(t, t0, t0 + 2.5))
    return ak.lerp_cam(CAM_HUB, CAM_STRESS, ak.phase(t, t0, t0 + 2.5))


def body_opacity(t):
    return (1.0 - 0.85 * ak.phase(t, 8.0, 10.0)) * (1 - ak.phase(t, 20.5, 22.0))


def wobble_on(t):
    return ak.phase(t, 14.5, 16.0)


def arrow_list(t, kind):
    """(start, direction, length) of the force arrows: the ground pushes up
    under each rear wheel, the frame pushes down on each bearing. The bent
    hub's segment has no arrows."""
    if kind != "stress":
        return []
    u = ak.phase(t, T_STRESS + 0.5, T_STRESS + 1.5)
    if u < 0.05:
        return []
    L = 95 * u
    out = []
    for s in (-1, 1):
        out.append(((s * XW, 0, -L - 5), (0, 0, 1), L))
        out.append(((s * XB, 0, RW + 60 + 5 + L), (0, 0, -1), L))
    return out


# ------------------------------------------------------------------ render
def render_3d(scene, t, kind, t0, t1, k=1.0):
    pl = scene["pl"]
    th = theta(t)
    rear = rot4((1, 0, 0), -th, (0, 0, RW))          # forward roll: top moves to +y
    front = rot4((1, 0, 0), -th * RW / RF, (0, YF, RF))
    w = wobble_on(t)
    hub_b = rear @ rot4((0, 0, 1), WOBBLE * w, (XW - 40, 0, RW)) if w > 0 else rear
    body = body_opacity(t)
    for name, acts in scene["acts"].items():
        for a in acts:
            if name in ("wheel_r_tire", "wheel_r_rim", "hub_r"):
                a.user_matrix = hub_b
            elif name in REAR_SPIN:
                a.user_matrix = rear
            elif name in FRONT_SPIN:
                a.user_matrix = front
            if name in BODY:
                a.prop.opacity = body if name not in ("engine", "clutch", "chain") \
                    else (1.0 if t < 14.0 else max(body, 1 - ak.phase(t, 14.0, 15.5) * 0.85)
                          * (1 - ak.phase(t, 20.5, 22.0)))
                a.visibility = a.prop.opacity > 0.03
    # the ground goes once the camera comes down to the axle
    g = 1 - ak.phase(t, 7.5, 9.0)
    scene["ground"].prop.opacity = g
    scene["dashes"].prop.opacity = g
    scene["ground"].visibility = scene["dashes"].visibility = g > 0.02
    scene["dashes"].position = (0, -(th * RW) % 300, 0)
    # stress colors and the marked point
    u = ak.phase(t, T_STRESS + 1.0, T_STRESS + 2.5) if kind == "stress" else 0.0
    if kind == "stress" or scene.get("u_last", -1) != u:
        scene["axle"].point_data["rgb"] = stress_rgb(axle_stress(scene["axle"].points), u)
        scene["u_last"] = u
    on = kind == "stress" and t > T_STRESS + 2.0
    p = dot_pos(t)
    scene["dot"].position = tuple(p)
    scene["dot"].prop.color = tuple(ak.cmap(np.array([dot_stress(t)]))[0] * 0.85)
    scene["dot"].visibility = on
    # force arrows
    for a in scene["arrows"]:
        pl.remove_actor(a, render=False)
    scene["arrows"] = [pl.add_mesh(ak.arrow_mesh(s, d, L, shaft=0.045, tip_len=0.28,
                                                 tip_r=0.11),
                                   color=LOAD, render=False)
                       for s, d, L in arrow_list(t, kind)]
    ak.set_camera(pl, camera(t, kind, t0, t1))
    img = ak.snapshot(pl)
    annotate(img, scene, t, kind, t0, t1, k)
    return img


def annotate(img, scene, t, kind, t0, t1, k):
    pl = scene["pl"]
    if kind == "drive" and t > 1.0:
        a = ak.phase(t, 1.0, 1.8) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (X_RAIL, 880, Z_RAIL), 50, 90, "frame", k=k, alpha=a)
        ak.callout(img, pl, (-200, 95, 400), -70, -60, "seat", k=k, alpha=a)
        ak.callout(img, pl, (XS - 88, 300, 380), 60, -90, "engine", k=k, alpha=a)
        ak.callout(img, pl, (XS, 130, 200), 150, -10, "chain", k=k, alpha=a)
    if kind == "labels" and t > t0 + 3.0:
        a = ak.phase(t, t0 + 3.0, t0 + 3.8) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (60, 0, RW - RA), -20, 150, "live axle: turns with the wheels",
                   k=k, alpha=a)
        ak.callout(img, pl, (-XB, -40, RW + 55), -50, -90, "bearing", k=k, alpha=a)
        ak.callout(img, pl, (XB, -40, RW + 55), 120, -120, "bearing", k=k, alpha=a)
        ak.callout(img, pl, (XS, 0, RW + 66), -40, -120, "sprocket", k=k, alpha=a)
        ak.callout(img, pl, (-405, 0, RW - 30), -60, 120, "hub", k=k, alpha=a)
        ak.callout(img, pl, (405, 0, RW - 30), 40, 110, "hub", k=k, alpha=a)
    if kind == "hub" and t > t0 + 2.5:
        a = ak.phase(t, t0 + 2.5, t0 + 3.3) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (XW, 0, RW + RW), -40, -70, "bent hub: the wheel wobbles",
                   k=k, alpha=a)
    if kind == "stress":
        a = ak.phase(t, T_STRESS + 1.0, T_STRESS + 1.8)
        ak.callout(img, pl, (-XW, 0, -50), 40, 20, "ground on wheel", color=LOAD, k=k,
                   alpha=a, size=24)
        ak.callout(img, pl, (-XB, 0, RW + 130), 30, -30, "frame on bearing", color=LOAD,
                   k=k, alpha=a, size=24)
        b = ak.phase(t, T_STRESS + 2.0, T_STRESS + 2.8)
        ak.text_at(img, pl, (-120, 0, RW - RA), "tension", color=ak.TENSION, k=k, dy=34,
                   alpha=b, size=24)
        ak.text_at(img, pl, (-120, 0, RW + RA), "compression", color=ak.COMPRESSION, k=k,
                   dy=-34, alpha=b, size=24)
        if t > T_STRESS + 2.5:
            ak.callout(img, pl, dot_pos(t), 70, 90, "a point on the surface", k=k,
                       alpha=ak.phase(t, T_STRESS + 2.5, T_STRESS + 3.3), size=24)
            inset(img, t, k, alpha=ak.phase(t, T_STRESS + 3.0, T_STRESS + 3.8))


def inset(img, t, k, alpha=1.0):
    """The point's bending stress against time: a sine, its amplitude marked
    with the statement's value and one revolution bracketed."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    d = ImageDraw.Draw(layer, "RGBA")
    x0, y0, x1, y1 = [v * k for v in (800, 12, 1266, 258)]
    d.rounded_rectangle([x0, y0, x1, y1], radius=12 * k, fill=(255, 255, 255, 240),
                        outline=(216, 221, 232, 255), width=max(1, round(2 * k)))
    L, R = x0 + 40 * k, x1 - 30 * k
    T, B = y0 + 70 * k, y1 - 60 * k
    Z = (T + B) / 2
    A = (B - T) / 2 - 6 * k
    revs = 2.0

    def px(r):
        return L + (R - L) * r / revs

    def py(s):
        return Z - A * s
    w2 = max(2, round(2.5 * k))
    f = ak.font
    d.text((x0 + 20 * k, y0 + 24 * k), "bending stress at the point", fill=ak.INK,
           font=f(23 * k), anchor="lm")
    d.line([(L, T - 12 * k), (L, B + 8 * k)], fill=ak.INK, width=w2)
    d.line([(L, Z), (R + 8 * k, Z)], fill=ak.INK, width=w2)
    d.text((R + 4 * k, Z - 8 * k), "time", fill=ak.GRAY, font=f(19 * k), anchor="rs")
    # amplitude, dashed at the peak
    n = int((R - L) / (14 * k))
    for i in range(n):
        xs = L + i * (R - L) / n
        d.line([(xs, py(1)), (xs + 7 * k, py(1))], fill=ak.GRAY, width=max(1, round(2 * k)))
    d.text((R, py(1) - 6 * k), "350 MPa", fill=ak.GRAY, font=f(21 * k), anchor="rs")
    # one revolution, bracketed under the axis
    yb = B + 22 * k
    d.line([(px(0), yb), (px(1), yb)], fill=ak.INK, width=w2)
    for xx in (px(0), px(1)):
        d.line([(xx, yb - 8 * k), (xx, yb + 8 * k)], fill=ak.INK, width=w2)
    d.text(((px(0) + px(1)) / 2, yb + 8 * k), "one revolution", fill=ak.INK, font=f(21 * k),
           anchor="ma")
    # the trace so far
    rev = max(dot_phi(t), 0) / (2 * math.pi)
    shown = min(rev, revs)
    if shown > 0.005:
        r = np.linspace(0, shown, max(2, int(200 * shown)))
        d.line([(px(a), py(math.sin(2 * math.pi * a))) for a in r], fill=ak.INK,
               width=max(3, round(4 * k)), joint="curve")
    rp = rev if rev <= revs else rev % revs
    s = math.sin(2 * math.pi * rp)
    c = tuple(int(v * 255) for v in ak.cmap(np.array([s]))[0] * 0.85) + (255,)
    cx, cy, rr = px(rp), py(s), 9 * k
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=c, outline=(17, 24, 39, 255),
              width=max(1, round(2 * k)))
    img.paste(Image.blend(img, layer, alpha) if alpha < 1 else layer)


def sn_card(k=1.0):
    """Empty log-log S-N axes: stress amplitude against cycles, ticked at ten
    cubed and ten to the sixth only; no line and no values."""
    from PIL import Image, ImageDraw
    W, H = int(ak.VIEW[0] * k), int(ak.VIEW[1] * k)
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f = ak.font
    L, R, T, B = 260 * k, 1080 * k, 110 * k, 470 * k
    w = max(2, round(3 * k))
    d.line([(L, T - 20 * k), (L, B), (R + 20 * k, B)], fill=ak.INK, width=w)
    d.polygon([(L, T - 34 * k), (L - 9 * k, T - 14 * k), (L + 9 * k, T - 14 * k)], fill=ak.INK)
    d.polygon([(R + 34 * k, B), (R + 14 * k, B - 9 * k), (R + 14 * k, B + 9 * k)],
              fill=ak.INK)
    d.text((L + 18 * k, T - 30 * k), "stress amplitude (log scale)", fill=ak.INK,
           font=f(27 * k), anchor="lm")
    d.text(((L + R) / 2, B + 58 * k), "cycles (log scale)", fill=ak.INK, font=f(27 * k),
           anchor="ma")
    # log axis from ten squared to ten to the seventh: 10^3 and 10^6 ticks only
    def px(e):
        return L + (R - L) * (e - 2) / 5
    for e, txt in ((3, "10³"), (6, "10⁶")):
        d.line([(px(e), B), (px(e), B + 12 * k)], fill=ak.INK, width=w)
        d.text((px(e), B + 18 * k), txt, fill=ak.INK, font=f(28 * k), anchor="ma")
    return img


def draw(scene):
    cards = {}

    def f(t, kind, t0, t1, k):
        if kind == "sn":
            if k not in cards:
                cards[k] = sn_card(k)
            return cards[k].copy()
        return render_3d(scene, t, kind, t0, t1, k)
    return f


def render(preview=None):
    scene = build_scene(ak.VIEW)
    f = draw(scene)
    if preview:
        d = ak.preview_dir(NAME)
        for t in preview:
            t0, t1, kind, text = ak.segment(SEGMENTS, t)
            ak.caption(f(t, kind, t0, t1, 1.0), text).save(d / f"{t:05.2f}.png")
        print("previews in", d)
        return
    t = 31.1
    t0, t1, kind, _ = ak.segment(SEGMENTS, t)
    f(t, kind, t0, t1, 1.0).save(HERE / f"{NAME}-poster.png")
    print("wrote", f"{NAME}-poster.png")
    ak.encode(ak.run_frames(SEGMENTS, f), HERE / f"{NAME}.mp4")
    scene["pl"].close()


if __name__ == "__main__":
    if "--preview" in sys.argv:
        render([float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")])
    else:
        render()
    sys.stdout.flush()
    import os
    os._exit(0)
