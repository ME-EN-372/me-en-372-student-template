#!/usr/bin/env python3
"""Homework 10, curved beam: the playground swing S-hook. A swing set with its
seat swinging, then one S-hook close up with the top chain link in its lower
bend and the load on the line through the center of curvature, then the rod's
round section where the lower bend is cut through that center, and the givens.

    xvfb-run -a python make_hw10_p4_swing_hook.py                    # MP4 and poster
    xvfb-run -a python make_hw10_p4_swing_hook.py --preview 5,17,27,38

Needs pyvista, matplotlib, pillow and imageio-ffmpeg; PyVista renders off
screen, which on a Linux runner needs a virtual display (xvfb-run). Units are
millimetres. Built with scripts/friday_preview/anim_kit.py and laid out like
canvas-weekly/Week 10/Homework/figures/hw9-animations/make_hw9_p4_press_column.py.
The hook matches the problem's own sketch (../hw10-p5-shook.png): two bends of
mean radius r_c = 12 mm, the upper one hung on the swing frame, the lower one
carrying the chain, the load on the vertical line through the lower bend's
center of curvature.

Only the problem statement is shown: the 8 mm round rod, r_c = 12 mm,
r_i = 8 mm, r_o = 16 mm, F = 900 N, AISI 1018 hot-rolled and S_y = 220 MPa.
No neutral-axis radius, eccentricity, moment, stress, stress color or factor
of safety appears, and the hook never moves, opens or bends: what it does in
service is part of the problem. Only the chain and the seat swing.

What it shows, in order:

1. a swing set, labeled: top beam, S-hook, chain, seat; the seat swings and
   comes to rest;
2. the camera flies to one S-hook: the eye bolt it hangs from, the top chain
   link in its lower bend, the load F = 900 N on the line through the center
   of curvature;
3. the upper part of the hook fades away above the horizontal line through
   the center of curvature (no part of the hook ever moves), showing the rod's round section with d, r_i, r_c and
   r_o dimensioned and the inner and outer fibers named;
4. the hook whole again with the load and a card of the givens.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts" / "friday_preview"))
import anim_kit as ak  # noqa: E402

HERE = Path(__file__).resolve().parent
NAME = "hw10-p4-swing-hook"

# ------------------------------------------------------------- dimensions, mm
D_ROD, RC = 8.0, 12.0                 # rod diameter and bend mean radius (the givens)
RHO = D_ROD / 2                       # rod radius, c in the problem
RI, RO = RC - RHO, RC + RHO           # 8 and 16
XH = (225.0, -225.0)                  # the two hooks along the top beam; [0] is the near one
ZC = 2170.0                           # center of curvature of the lower bend
UP_V = 2 * RC                         # the upper bend's center, above the lower one
Z_BEAM, R_BEAM, BEAM_HALF = ZC + 130.0, 45.0, 1200.0
EYE_R, EYE_W = 14.0, 5.0              # eye bolt: ring radius and wire radius
Z_EYE = ZC + UP_V + RI - EYE_W + EYE_R  # the eye's bottom wire rests in the upper bend
W_R, L_A, L_S = 2.5, 7.5, 14.0        # chain link: wire radius, end radius, straight length
PITCH = 2 * L_A + L_S - 2 * W_R       # inner length of a link, 24
N_LINKS = 70
Z_PIVOT = ZC - RI + W_R               # top link's top wire, resting in the lower bend
Z_SEAT = Z_PIVOT - (N_LINKS - 1) * PITCH - (2 * L_A + L_S) - 3.0   # seat top


# ---------------------------------------------------------------- geometry
def planar_tube(P, B, r, n_sides=16, closed=False):
    """A tube of radius r along points P (n x 3) lying in a plane of normal B."""
    import pyvista as pv
    P = np.asarray(P, float)
    T = (np.roll(P, -1, 0) - np.roll(P, 1, 0)) if closed else np.gradient(P, axis=0)
    T /= np.linalg.norm(T, axis=1)[:, None]
    B = np.asarray(B, float) / np.linalg.norm(B)
    N = np.cross(B, T)
    if closed:
        P, N = np.vstack([P, P[:1]]), np.vstack([N, N[:1]])
    phi = np.linspace(0, 2 * np.pi, n_sides + 1)
    X = P[:, None, :] + r * (np.cos(phi)[None, :, None] * N[:, None, :]
                             + np.sin(phi)[None, :, None] * B[None, None, :])
    g = pv.StructuredGrid(X[..., 0], X[..., 1], X[..., 2])
    return g.extract_surface(algorithm="dataset_surface").triangulate().clean()


def append(meshes):
    return meshes[0].append_polydata(*meshes[1:]) if len(meshes) > 1 else meshes[0]


def bend(center_v, a0, a1, n):
    """(u, v) points along a bend of mean radius RC, angles in degrees."""
    th = np.radians(np.linspace(a0, a1, n))
    return np.c_[RC * np.cos(th), center_v + RC * np.sin(th)]


# The S, as in the problem sketch: the upper bend from its tip (upper left)
# clockwise over the top to the joint, the lower bend from the joint
# counterclockwise round the left and the bottom to its tip (lower right).
UPPER_UV = np.vstack([bend(UP_V, 150.0, -90.0, 90), bend(0.0, 90.0, 180.0, 40)[1:]])
LOWER_UV = bend(0.0, 180.0, 331.0, 60)        # starts at the cut through the center


def hook_piece(xh, uv, cap_start, cap_end):
    """A length of the hook: (u, v) in the hook plane map to world (y, z), the
    plane is x = xh; flat end caps where asked."""
    import pyvista as pv
    P = np.c_[np.full(len(uv), xh), uv[:, 0], ZC + uv[:, 1]]
    parts = [planar_tube(P, (1, 0, 0), RHO, 28)]
    for flag, i, j in ((cap_start, 0, 1), (cap_end, -1, -2)):
        if flag:
            n = P[i] - P[j]
            parts.append(pv.Disc(center=P[i], inner=0.0, outer=RHO, normal=n / np.linalg.norm(n),
                                 r_res=1, c_res=40))
    return append(parts)


def stadium(n=14):
    """One chain link's centerline in its own plane: (across, down from the top)."""
    t1 = np.linspace(math.pi, 0, n)
    top = np.c_[L_A * np.cos(t1), -L_A + L_A * np.sin(t1)]
    right = np.c_[np.full(n, L_A), np.linspace(-L_A, -L_A - L_S, n)][1:-1]
    t2 = np.linspace(0, -math.pi, n)
    bot = np.c_[L_A * np.cos(t2), -L_A - L_S + L_A * np.sin(t2)]
    left = np.c_[np.full(n, -L_A), np.linspace(-L_A - L_S, -L_A, n)][1:-1]
    return np.vstack([top, right, bot, left])


def chain(xh, k0, k1):
    """Links k0 to k1 - 1 of the chain under the hook at x = xh: even links in
    the x-z plane, odd links in the y-z plane."""
    S = stadium()
    out = []
    for kk in range(k0, k1):
        zt = Z_PIVOT - kk * PITCH
        if kk % 2 == 0:
            P, B = np.c_[xh + S[:, 0], np.zeros(len(S)), zt + S[:, 1]], (0, 1, 0)
        else:
            P, B = np.c_[np.full(len(S), xh), S[:, 0], zt + S[:, 1]], (1, 0, 0)
        out.append(planar_tube(P, B, W_R, 10, closed=True))
    return append(out)


def eye_bolt(xh):
    import pyvista as pv
    ring = pv.ParametricTorus(ringradius=EYE_R, crosssectionradius=EYE_W, u_res=60, v_res=20,
                              w_res=2).rotate_x(90, inplace=False).translate((xh, 0, Z_EYE),
                                                                               inplace=False)
    z0, z1 = Z_EYE + EYE_R - 1.0, Z_BEAM + R_BEAM + 14.0
    shank = pv.Cylinder(center=(xh, 0, (z0 + z1) / 2), direction=(0, 0, 1), radius=EYE_W,
                        height=z1 - z0, resolution=24)
    nut = pv.Cylinder(center=(xh, 0, Z_BEAM + R_BEAM + 4.0), direction=(0, 0, 1), radius=10.0,
                      height=8.0, resolution=6)
    return append([ring.extract_surface(algorithm="dataset_surface"), shank.triangulate(),
                   nut.triangulate()])


def frame():
    import pyvista as pv
    beam = pv.Cylinder(center=(0, 0, Z_BEAM), direction=(1, 0, 0), radius=R_BEAM,
                       height=2 * BEAM_HALF + 80, resolution=48)
    legs = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            a = np.array([sx * (BEAM_HALF - 40), 0.0, Z_BEAM])
            b = np.array([sx * (BEAM_HALF + 120), sy * 980.0, 0.0])
            legs.append(pv.Cylinder(center=(a + b) / 2, direction=b - a, radius=32.0,
                                    height=float(np.linalg.norm(b - a)), resolution=32))
    return beam, append([m.triangulate() for m in legs])


def rot_x(phi):
    """The swing: a rotation phi (rad) about the x axis through the chains' pivot."""
    c, s = math.cos(phi), math.sin(phi)
    m = np.eye(4)
    m[1, 1], m[1, 2], m[2, 1], m[2, 2] = c, -s, s, c
    m[1, 3] = Z_PIVOT * s
    m[2, 3] = Z_PIVOT * (1 - c)
    return m


def rotated(p, phi):
    m = rot_x(phi)
    return tuple((m @ np.r_[p, 1.0])[:3])


# --------------------------------------------------------------------- scene
COLORS = dict(hook="#5b6472", cut="#eef1f4", chain="#9aa3ad", eye="#b8c0c8",
              frame="#8b95a1", seat="#374151", ground="#eef0f3")


def build_scene(size):
    import pyvista as pv
    pl = ak.plotter(size)
    sc = dict(pl=pl)

    def add(mesh, color, **kw):
        return pl.add_mesh(mesh, color=color, smooth_shading=True, specular=0.35,
                           specular_power=25, render=False, **kw)
    beam, legs = frame()
    sc["frame"] = [add(beam, COLORS["frame"]), add(legs, COLORS["frame"]),
                   pl.add_mesh(pv.Plane(center=(0, 0, -2), direction=(0, 0, 1), i_size=7000,
                                        j_size=6000), color=COLORS["ground"], lighting=False, render=False)]
    sc["eye"] = [add(eye_bolt(x), COLORS["eye"]) for x in XH]
    xh = XH[0]
    sc["upper"] = add(hook_piece(xh, UPPER_UV, True, True), COLORS["hook"])
    sc["lower"] = add(hook_piece(xh, LOWER_UV, False, True), COLORS["hook"])
    sc["cut"] = pl.add_mesh(pv.Disc(center=(xh, -RC, ZC + 0.02), inner=0.0, outer=RHO,
                                    normal=(0, 0, 1), r_res=1, c_res=60),
                            color=COLORS["cut"], ambient=0.35, render=False)
    th = np.linspace(0, 2 * np.pi, 80)
    ring = pv.lines_from_points(np.c_[xh + RHO * np.cos(th), -RC + RHO * np.sin(th),
                                      np.full_like(th, ZC + 0.05)])
    sc["cut_e"] = pl.add_mesh(ring, color=ak.INK, line_width=2, render=False)
    xf = XH[1]
    sc["far"] = [add(append([hook_piece(xf, UPPER_UV, True, True),
                             hook_piece(xf, LOWER_UV, False, True)]), COLORS["hook"]),
                 add(chain(xf, 0, N_LINKS), COLORS["chain"])]
    sc["link0"] = add(chain(xh, 0, 1), COLORS["chain"])
    sc["links"] = add(chain(xh, 1, N_LINKS), COLORS["chain"])
    seat = pv.Box(bounds=(-262, 262, -85, 85, Z_SEAT - 30, Z_SEAT))
    sc["seat"] = add(seat.triangulate(), COLORS["seat"])
    sc["arrow"] = ak.arrow_mesh((0, 0, 0), (0, 0, -1), 1.0)
    sc["arrow_a"] = pl.add_mesh(sc["arrow"], color=ak.TENSION, render=False)
    return sc


# ------------------------------------------------------------------- timing
SEGMENTS = [
    (0.0, 10.0, "swing", "A playground swing hangs from S-hooks"),
    (10.0, 20.0, "hook", "The chain loads the lower bend"),
    (20.0, 31.0, "section", "Cut through the center of curvature"),
    (31.0, 40.0, "givens", "The givens: load, rod and steel"),
]
SWING_AMP, SWING_T = math.radians(22.0), 2.8


def swing_angle(t):
    if t >= 12.0:
        return 0.0
    return SWING_AMP * (1 - ak.phase(t, 7.5, 12.0)) * math.sin(2 * math.pi * (t - 0.4) / SWING_T)


def cam(foc, az, el, D):
    az, el = math.radians(az), math.radians(el)
    d = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    f = np.array(foc, float)
    return (tuple(f + D * d), tuple(f), (0.0, 0.0, 1.0), 30.0)


def cam_lerp(A, B, u):
    """Orbit between two (focal point, azimuth, elevation, distance) views: the
    distance moves in log scale and the focal point keeps pace with it, so the
    target stays in frame through a long zoom."""
    fa, aza, ela, Da = A
    fb, azb, elb, Db = B
    D = math.exp(math.log(Da) * (1 - u) + math.log(Db) * u)
    w = u if abs(Da - Db) < 1e-9 else (Da - D) / (Da - Db)
    foc = np.array(fa, float) * (1 - w) + np.array(fb, float) * w
    return cam(foc, aza + (azb - aza) * u, ela + (elb - ela) * u, D)


def right_of(az):
    a = math.radians(az)
    return np.array([-math.sin(a), math.cos(a), 0.0])


V_W0 = ((0.0, 0.0, 1350.0), -30.0, 12.0, 6400.0)
V_W1 = ((80.0, 0.0, 1450.0), -33.0, 11.0, 5300.0)
V_HOOK = ((XH[0], 0.0, ZC - 9.0), -35.0, 8.0, 280.0)
V_SEC = ((XH[0], -8.0, ZC - 1.5), -12.0, 40.0, 64.0)
V_GIV = (tuple(np.array([XH[0], 0.0, ZC - 9.0]) + 105.0 * right_of(-35.0)), -35.0, 8.0, 280.0)


def camera(t, kind, t0, t1):
    if kind == "swing":
        return cam_lerp(V_W0, V_W1, ak.phase(t, t0, t1))
    if kind == "hook":
        return cam_lerp(V_W1, V_HOOK, ak.phase(t, t0, t0 + 3.8))
    if kind == "section":
        return cam_lerp(V_HOOK, V_SEC, ak.phase(t, t0, t0 + 3.0))
    if kind == "givens":
        return cam_lerp(V_SEC, V_GIV, ak.phase(t, t0, t0 + 3.0))
    raise ValueError(kind)


def state(t, kind, t0):
    """Opacities and offsets for one frame."""
    s = dict(far=1.0, links=1.0, link0=1.0, upper=1.0, lift=0.0, cut_e=0.0, arrow=0.0)
    if kind == "hook":
        s["far"] = 1 - ak.phase(t, t0, t0 + 2.0)
        s["links"] = 1 - ak.phase(t, t0 + 3.0, t0 + 4.0)
        s["arrow"] = ak.phase(t, t0 + 4.2, t0 + 5.4)
    elif kind == "section":
        s.update(far=0.0, links=0.0)
        s["link0"] = 1 - ak.phase(t, t0, t0 + 1.0)
        s["arrow"] = 1 - ak.phase(t, t0, t0 + 1.0)
        s["upper"] = 1 - ak.phase(t, t0 + 1.0, t0 + 3.0)
        s["cut_e"] = ak.phase(t, t0 + 2.5, t0 + 3.2)
    elif kind == "givens":
        s.update(far=0.0, links=0.0)
        s["upper"] = ak.phase(t, t0, t0 + 1.5)
        s["link0"] = ak.phase(t, t0 + 1.0, t0 + 2.0)
        s["arrow"] = ak.phase(t, t0 + 2.0, t0 + 2.8)
        s["cut_e"] = 1 - ak.phase(t, t0, t0 + 1.0)
    return s


ARROW_TOP, ARROW_LEN = Z_PIVOT - (2 * L_A + L_S) - W_R - 1.5, 38.0


def render_3d(sc, t, kind, t0, t1, k=1.0):
    pl = sc["pl"]
    s = state(t, kind, t0)
    m = rot_x(swing_angle(t))

    def show(actor, op):
        actor.visibility = op > 0.02
        actor.prop.opacity = min(1.0, op)
    for a in sc["far"]:
        show(a, s["far"])
        if a is sc["far"][1]:
            a.user_matrix = m
    show(sc["eye"][1], s["far"])
    for a in sc["frame"]:                   # the swing frame and ground leave the close-ups
        show(a, s["far"])
    show(sc["seat"], s["far"])
    sc["seat"].user_matrix = m
    show(sc["links"], s["links"])
    sc["links"].user_matrix = m
    show(sc["link0"], s["link0"])
    sc["link0"].user_matrix = m
    show(sc["upper"], s["upper"])
    show(sc["eye"][0], s["upper"])
    sc["upper"].position = (0, 0, s["lift"])
    sc["eye"][0].position = (0, 0, s["lift"])
    show(sc["cut_e"], s["cut_e"])
    show(sc["arrow_a"], s["arrow"])
    if s["arrow"] > 0.02:
        L = ARROW_LEN * (0.3 + 0.7 * s["arrow"])
        sc["arrow"].copy_from(ak.arrow_mesh((XH[0], 0, ARROW_TOP), (0, 0, -1), L,
                                            shaft=0.04, tip_len=0.3, tip_r=0.1))
    ak.set_camera(pl, camera(t, kind, t0, t1))
    img = ak.snapshot(pl)
    annotate(img, sc, t, kind, t0, k, s)
    return img


# ------------------------------------------------------------- annotations
def rich(img, xy, parts, k=1.0, size=26, color=ak.INK, anchor="l", alpha=1.0):
    """Text with hand-drawn subscripts at pixel xy (already scaled by k),
    vertically centred: parts is a list of (text, is_subscript)."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    d = ImageDraw.Draw(layer)
    fm, fs = ak.font(round(size * k)), ak.font(round(size * 0.64 * k))
    widths = [d.textlength(txt, font=fs if sub else fm) for txt, sub in parts]
    total = sum(widths)
    x0 = xy[0] - (total if anchor == "r" else total / 2 if anchor == "m" else 0)
    sw = round(4 * k)
    for pass_ in (0, 1):                    # all the halos first, then the ink
        x = x0
        for (txt, sub), w in zip(parts, widths):
            pos = (x, xy[1] + (0.32 * size * k if sub else 0))
            d.text(pos, txt, font=fs if sub else fm, anchor="lm",
                   fill="white" if pass_ == 0 else color,
                   stroke_width=sw if pass_ == 0 else 0, stroke_fill="white")
            x += w
    img.paste(Image.blend(img, layer, alpha) if alpha < 1 else layer)


def leader(img, pl, p, dx, dy, k, alpha=1.0, color=ak.INK):
    """A plain leader line from 3D point p, offset (dx, dy) px; returns the
    text position and anchor side."""
    from PIL import Image, ImageDraw
    x, y = ak.project(pl, p)
    layer = img.copy()
    ImageDraw.Draw(layer).line([(x, y), (x + dx * k, y + dy * k)], fill=color,
                               width=max(2, round(3 * k)))
    img.paste(Image.blend(img, layer, alpha) if alpha < 1 else layer)
    side = "r" if dx < 0 else "l"
    return (x + dx * k + (-8 if dx < 0 else 8) * k, y + dy * k), side


def callout_rich(img, pl, p, dx, dy, parts, k, alpha=1.0, color=ak.INK, size=26):
    if alpha <= 0:
        return
    pos, side = leader(img, pl, p, dx, dy, k, alpha, color)
    rich(img, pos, parts, k, size, color, side, alpha)


def cross(img, pl, p, k, alpha=1.0, r=11):
    """The '+' that marks a center of curvature, as in the problem sketch."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    x, y = ak.project(pl, p)
    layer = img.copy()
    d = ImageDraw.Draw(layer)
    w = max(2, round(3 * k))
    d.line([(x - r * k, y), (x + r * k, y)], fill=ak.INK, width=w)
    d.line([(x, y - r * k), (x, y + r * k)], fill=ak.INK, width=w)
    img.paste(Image.blend(img, layer, alpha))


def dashed(img, pl, p0, p1, k, alpha=1.0, color=ak.GRAY):
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    a, b = np.array(ak.project(pl, p0)), np.array(ak.project(pl, p1))
    n = max(1, int(np.linalg.norm(b - a) / (14 * k)))
    layer = img.copy()
    d = ImageDraw.Draw(layer)
    for i in range(n):
        q0 = a + (b - a) * i / n
        q1 = a + (b - a) * min(1.0, (i + 0.55) / n)
        d.line([tuple(q0), tuple(q1)], fill=color, width=max(2, round(2.5 * k)))
    img.paste(Image.blend(img, layer, alpha))


def section_dims(img, pl, k, alpha):
    """d, r_i, r_c and r_o as plain dimension lines with end ticks (no
    arrowheads: arrows are forces), stacked above the cut face."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    xh = XH[0]
    X = {u: ak.project(pl, (xh, u, ZC))[0] for u in (0.0, -RI, -RC, -RO)}
    yc = ak.project(pl, (xh, -RC, ZC))[1]
    y_cc = ak.project(pl, (xh, 0.0, ZC))[1]
    ytop = ak.project(pl, (xh - RHO, -RC, ZC))[1]
    rows = dict(d=ytop - 42 * k, ri=ytop - 96 * k, rc=ytop - 146 * k, ro=ytop - 196 * k)
    layer = img.copy()
    dr = ImageDraw.Draw(layer)
    w, wt = max(2, round(3 * k)), max(1, round(2 * k))
    ext = "#9ca3af"
    for xx, y0, y1 in ((X[-RO], yc, rows["ro"] - 10 * k), (X[-RI], yc, rows["ri"] - 10 * k),
                       (X[0.0], y_cc - 16 * k, rows["ro"] - 10 * k),
                       (X[-RC], ytop - 4 * k, rows["rc"] - 10 * k)):
        dr.line([(xx, y0), (xx, y1)], fill=ext, width=wt)
    for key, xa, xb in (("d", X[-RO], X[-RI]), ("ri", X[-RI], X[0.0]),
                        ("rc", X[-RC], X[0.0]), ("ro", X[-RO], X[0.0])):
        y = rows[key]
        dr.line([(xa, y), (xb, y)], fill=ak.INK, width=w)
        for xx in (xa, xb):
            dr.line([(xx, y - 9 * k), (xx, y + 9 * k)], fill=ak.INK, width=w)
    img.paste(Image.blend(img, layer, alpha))
    rich(img, (X[-RO] - 14 * k, rows["d"]), [("d = 8 mm", False)], k, 26, anchor="r", alpha=alpha)
    for key, sub, val in (("ri", "i", "8"), ("rc", "c", "12"), ("ro", "o", "16")):
        rich(img, (X[0.0] + 16 * k, rows[key]), [("r", False), (sub, True), (f" = {val} mm", False)],
             k, 26, anchor="l", alpha=alpha)


def givens_card(img, k, alpha):
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    dr = ImageDraw.Draw(layer, "RGBA")
    x0, y0, x1, y1 = [v * k for v in (906, 28, 1256, 282)]
    dr.rounded_rectangle([x0, y0, x1, y1], radius=12 * k, fill=(255, 255, 255, 240),
                         outline=(216, 221, 232, 255), width=max(1, round(2 * k)))
    img.paste(Image.blend(img, layer, alpha))
    lines = [[("round rod, d = 8 mm", False)],
             [("r", False), ("c", True), (" = 12 mm", False)],
             [("F = 900 N", False)],
             [("AISI 1018 hot-rolled", False)],
             [("S", False), ("y", True), (" = 220 MPa", False)]]
    for i, parts in enumerate(lines):
        rich(img, (x0 + 20 * k, y0 + (34 + 47 * i) * k), parts, k, 25, anchor="l", alpha=alpha)


def annotate(img, sc, t, kind, t0, k, s):
    pl = sc["pl"]
    xh = XH[0]
    C = (xh, 0.0, ZC)
    if kind == "swing":
        a = ak.phase(t, t0 + 0.6, t0 + 1.4) * (1 - ak.phase(t, t0 + 9.2, t0 + 9.8))
        phi = swing_angle(t)
        ak.callout(img, pl, (-500.0, 0.0, Z_BEAM + R_BEAM), -60, -60, "top beam", k=k, alpha=a)
        ak.callout(img, pl, (xh, 0.0, ZC + 14.0), 120, -60, "S-hook", k=k, alpha=a)
        ak.callout(img, pl, rotated((xh, 0.0, 1350.0), phi), 110, 0, "chain", k=k, alpha=a)
        ak.callout(img, pl, rotated((262.0, -85.0, Z_SEAT - 15.0), phi), 100, 50, "seat", k=k,
                   alpha=a)
    if kind == "hook":
        a = ak.phase(t, t0 + 4.0, t0 + 4.6)
        ak.callout(img, pl, (xh - EYE_R - EYE_W, 0.0, Z_EYE), -150, -10, "eye bolt", k=k, alpha=a)
        ak.callout(img, pl, (xh, -RO, ZC + 4.0), -150, 20, "S-hook", k=k, alpha=a)
        ak.callout(img, pl, (xh - L_A - W_R, 0.0, Z_PIVOT - 20.0), -150, 30, "chain link", k=k,
                   alpha=a)
    if kind in ("hook", "givens"):
        aF = ak.phase(t, t0 + 5.4, t0 + 6.0) if kind == "hook" else ak.phase(t, t0 + 2.8, t0 + 3.4)
        aC = ak.phase(t, t0 + 6.0, t0 + 6.6) if kind == "hook" else ak.phase(t, t0 + 3.0, t0 + 3.6)
        px, py = ak.project(pl, (xh, 0.0, ARROW_TOP - ARROW_LEN * 0.55))
        ak.label(img, (px / k + 26, py / k), "F = 900 N", color=ak.TENSION, k=k, anchor="lm",
                 size=28, alpha=aF)
        dashed(img, pl, (xh, 0.0, ZC + 10.0), (xh, 0.0, ARROW_TOP + 1.0), k, aC)
        cross(img, pl, C, k, aC)
        ak.callout(img, pl, C, 170, -40, "center of curvature", k=k, alpha=aC)
    if kind == "section":
        a = ak.phase(t, t0 + 3.5, t0 + 4.3)
        cross(img, pl, C, k, a, r=14)
        ak.callout(img, pl, C, 200, -30, "center of curvature", k=k, alpha=a)
        section_dims(img, pl, k, a)
        af = ak.phase(t, t0 + 4.8, t0 + 5.5)
        ak.callout(img, pl, (xh, -RI, ZC), 40, 110, "inner fiber", k=k, alpha=af)
        ak.callout(img, pl, (xh, -RO, ZC), -40, 110, "outer fiber", k=k, alpha=af)
    if kind == "givens":
        givens_card(img, k, ak.phase(t, t0 + 3.0, t0 + 3.8))


# -------------------------------------------------------------------- render
def draw(sc):
    def f(t, kind, t0, t1, k):
        return render_3d(sc, t, kind, t0, t1, k)
    return f


def render(preview=None):
    sc = build_scene(ak.VIEW)
    if preview:
        dd = ak.preview_dir(NAME)
        f = draw(sc)
        for t in preview:
            t0, t1, kind, text = ak.segment(SEGMENTS, t)
            ak.caption(f(t, kind, t0, t1, 1.0), text).save(dd / f"{t:05.2f}.png")
        print("previews in", dd)
        return
    t = 39.0                                    # the hook, its load and the givens
    t0, t1, kind, _ = ak.segment(SEGMENTS, t)
    render_3d(sc, t, kind, t0, t1, 1.0).save(HERE / f"{NAME}-poster.png")
    print("wrote", f"{NAME}-poster.png")
    ak.encode(ak.run_frames(SEGMENTS, draw(sc)), HERE / f"{NAME}.mp4")
    sc["pl"].close()


if __name__ == "__main__":
    if "--preview" in sys.argv:
        render([float(v) for v in sys.argv[sys.argv.index("--preview") + 1].split(",")])
    else:
        render()
    sys.stdout.flush()
    import os
    os._exit(0)
