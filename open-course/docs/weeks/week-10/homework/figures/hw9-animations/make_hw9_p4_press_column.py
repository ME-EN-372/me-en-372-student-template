#!/usr/bin/env python3
"""Homework 9, Problem 4 (fluctuating tension at a shoulder, hydraulic-press
column): a four-column press in 3D, the ram coming down three times and the
columns stretching, then the lower end of one column with the givens and the
shoulder fillet as the section to check.

    xvfb-run -a python make_hw9_p4_press_column.py                    # MP4 and poster
    xvfb-run -a python make_hw9_p4_press_column.py --preview 3,12,26,36

Needs cadquery, pyvista, matplotlib, pillow and imageio-ffmpeg; PyVista renders
off screen, which on a Linux runner needs a virtual display (xvfb-run). Units
are millimetres. Built with scripts/friday_preview/anim_kit.py and laid out
like canvas-weekly/friday-previews/week10/make_l28_hydraulic_cylinder.py.

Only the problem statement is shown: the press, the 0 to 50 kN tension each
stroke, D = 32 mm, d = 25 mm, r = 2 mm, the thread and nut, AISI 1045 cold
drawn, K_t = 1.9 and q = 0.80. No computed stress, K_f, endurance limit,
factor of safety or Goodman line appears. The stress color in the last segment
is qualitative (a colorbar with no numbers), highest at the fillet. The column
stretch is exaggerated and labeled so.

What it shows, in order:

1. the press, labeled: crown, hydraulic cylinder, ram, workpiece, base,
   column (1 of 4) and nut;
2. the ram comes down three times; each time the columns stretch (the crown
   rises, exaggerated), tension arrows grow on one column, and an inset chart
   traces the force in one column going 0 to 50 kN and back;
3. the camera flies to the lower end of one column, cut open: the 32 mm body,
   the 25 mm neck, the 2 mm fillet, the thread and the nut under the base,
   with the material, K_t and q on a card;
4. a closer look at the shoulder: a qualitative stress color comes up,
   highest at the fillet, which is marked as the section to check.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts" / "friday_preview"))
import anim_kit as ak  # noqa: E402

HERE = Path(__file__).resolve().parent
NAME = "hw9-p4-press-column"

# ------------------------------------------------------------- dimensions, mm
D, d_NECK, R_FIL = 32.0, 25.0, 2.0
RB, RN = D / 2, d_NECK / 2
CX, CY = 150.0, 110.0                  # column centres at (+-CX, +-CY)
BASE_T = 70.0                          # base: z from -BASE_T to 0
ZS = 45.0                              # shoulder face, above the base top
Z_THREAD = 8.0                         # the thread runs from here down
NUT_T, NUT_AF = 25.0, 46.0             # nut thickness and width across flats
Z_BOT = -BASE_T - NUT_T - 8.0          # bottom end of the column
HC = 620.0                             # crown underside
CROWN_T = 80.0
CYL_R, CYL_H = 80.0, 200.0
PLATEN_T = 40.0
Z_REST, Z_CONTACT = 330.0, 150.0       # platen underside: up, and on the workpiece
ROD_R, ROD_L = 35.0, 500.0
STRETCH = 26.0                         # exaggerated crown lift at 50 kN, mm
FL = (-CX, -CY)                        # the column the arrows and close-up follow


# ------------------------------------------------------------ CadQuery parts
def press_parts():
    import cadquery as cq

    def box(x0, x1, y0, y1, z0, z1):
        return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, cq.Vector(x0, y0, z0))

    def cyl(r, z0, h, x=0.0, y=0.0):
        return cq.Solid.makeCylinder(r, h, cq.Vector(x, y, z0))

    def nut(x, y, z0):
        n = (cq.Workplane("XY", origin=(x, y, z0)).polygon(6, NUT_AF / math.cos(math.pi / 6))
             .extrude(NUT_T).val())
        return n.cut(cyl(RN, z0, NUT_T, x, y))

    centres = [(sx * CX, sy * CY) for sx in (-1, 1) for sy in (-1, 1)]
    base = box(-235, 235, -165, 165, -BASE_T, 0)
    for x, y in centres:
        base = base.cut(cyl(RN + 0.5, -BASE_T, BASE_T, x, y))
    crown = box(-235, 235, -165, 165, HC, HC + CROWN_T)
    for x, y in centres:
        crown = crown.cut(cyl(RN + 0.5, HC, CROWN_T, x, y))
    cylinder = cyl(CYL_R, HC + CROWN_T, CYL_H).fuse(cyl(CYL_R + 8, HC + CROWN_T + CYL_H - 20, 24))
    die = box(-80, 80, -60, 60, 0, 110)
    work = box(-55, 55, -45, 45, 110, Z_CONTACT)
    platen = box(-130, 130, -95, 95, 0, PLATEN_T)          # moved by z offset
    rod = cyl(ROD_R, PLATEN_T, ROD_L)
    parts = dict(base=base, crown=crown, cylinder=cylinder, die=die, work=work,
                 platen=platen, rod=rod)
    for i, (x, y) in enumerate(centres):
        parts[f"body{i}"] = cyl(RB, ZS, HC - ZS, x, y)
        parts[f"neck{i}"] = cyl(RN, Z_BOT, ZS - Z_BOT, x, y)
        parts[f"nut{i}"] = nut(x, y, -BASE_T - NUT_T)
        if i == 0:                             # the close-up's column above its cut piece
            parts["upper"] = cyl(RB, Z_DET_TOP, HC - Z_DET_TOP, x, y)
        parts[f"top{i}"] = cyl(RN, HC, CROWN_T + NUT_T + 10, x, y).fuse(
            nut(x, y, HC + CROWN_T))
    return parts, centres


# ---------------------------------------------------- the detailed lower end
Z_DET_TOP = 200.0


def profile():
    """(r, z) down the outside of the column's lower end, and each point's
    arclength from the middle of the fillet."""
    pts = []
    for z in np.linspace(Z_DET_TOP, ZS, 60):
        pts.append((RB, z))
    for r in np.linspace(RB, RN + R_FIL, 6)[1:]:
        pts.append((r, ZS))
    for a in np.linspace(math.pi / 2, math.pi, 24)[1:]:
        pts.append((RN + R_FIL + R_FIL * math.cos(a), ZS - R_FIL + R_FIL * math.sin(a)))
    for z in np.linspace(ZS - R_FIL, Z_THREAD, 40)[1:]:
        pts.append((RN, z))
    pitch, root = 3.0, RN - 1.2
    z = Z_THREAD
    while z - pitch > Z_BOT:
        pts += [(root, z - pitch / 2), (RN, z - pitch)]
        z -= pitch
    pts.append((RN, Z_BOT))
    return np.array(pts)


FIL_MID = (RN + R_FIL - R_FIL * math.cos(math.pi / 4), ZS - R_FIL + R_FIL * math.sin(math.pi / 4))


def stress_val(r, z):
    """A qualitative stress, 1 at the fillet: the nominal stress of each
    section (body lower than neck) plus a peak that dies away from the fillet
    and from the surface. Shape only; not a solution."""
    r, z = np.asarray(r, float), np.asarray(z, float)
    neck, body = 1 / 1.9, (RN / RB) ** 2 / 1.9
    nom = np.where(z < ZS - R_FIL, neck, np.where(z > ZS + 10, body,
                   neck + (body - neck) * np.clip((z - ZS + R_FIL) / (10 + R_FIL), 0, 1)))
    nom = np.where(z < -BASE_T, neck * np.clip((z - Z_BOT - 8) / (-BASE_T - Z_BOT - 8), 0, 1),
                   nom)
    dist = np.hypot(r - FIL_MID[0], z - FIL_MID[1])
    return np.clip(nom + (1 - neck) * np.exp(-(dist / 4.5) ** 2), 0, 1)


AZ_CUT = math.radians(-100.0)          # the half cut away faces this way, toward the camera
TH0, TH1 = AZ_CUT + math.pi / 2, AZ_CUT + 3 * math.pi / 2
AZ_CAM = AZ_CUT + math.radians(38.0)   # the close-up looks at the cut face a little obliquely


def detail_mesh():
    """The lower end with its front half cut away, and a 'val' array."""
    import pyvista as pv
    P = profile()
    x0, y0 = FL
    th = np.linspace(TH0, TH1, 160)
    R, T = np.meshgrid(P[:, 0], th, indexing="ij")
    Z = np.meshgrid(P[:, 1], th, indexing="ij")[0]
    g = pv.StructuredGrid(x0 + R * np.cos(T), y0 + R * np.sin(T), Z)
    g.point_data["val"] = stress_val(R.ravel(order="F"), Z.ravel(order="F"))
    g.point_data["face"] = np.zeros(g.n_points)
    pieces = [g.extract_surface(algorithm="dataset_surface").triangulate()]
    f = np.linspace(0, 1, 30)
    for tt in (TH0, TH1):
        Rr = np.outer(P[:, 0], f)
        Zz = np.repeat(P[:, 1][:, None], len(f), axis=1)
        g = pv.StructuredGrid(x0 + Rr * math.cos(tt), y0 + Rr * math.sin(tt), Zz)
        g.point_data["val"] = stress_val(Rr.ravel(order="F"), Zz.ravel(order="F"))
        g.point_data["face"] = np.ones(g.n_points)
        pieces.append(g.extract_surface(algorithm="dataset_surface").triangulate())
    out = pieces[0]
    for p in pieces[1:]:
        out = out.merge(p)
    return out.compute_normals(split_vertices=True, feature_angle=50)


def detail_nut():
    import cadquery as cq
    x, y = FL
    z0 = -BASE_T - NUT_T
    n = (cq.Workplane("XY", origin=(x, y, z0)).polygon(6, NUT_AF / math.cos(math.pi / 6))
         .extrude(NUT_T).val())
    n = n.cut(cq.Solid.makeCylinder(RN - 0.6, NUT_T, cq.Vector(x, y, z0)))
    # cut away the same front half as the column
    angs = [AZ_CUT + math.radians(a) for a in (-90, -45, 0, 45, 90)]
    wedge = (cq.Workplane("XY", origin=(x, y, z0 - 1))
             .polyline([(0, 0)] + [(90 * math.cos(a), 90 * math.sin(a)) for a in angs])
             .close().extrude(NUT_T + 2).val())
    return n.cut(wedge)


def colors(val, u, face=None):
    """Steel at u = 0 (the cut face lighter, so it reads as a section), the
    qualitative stress color at u = 1."""
    steel = np.array(ak.rgb("#9aa3ad"))
    if face is not None:
        steel = steel + (np.array(ak.rgb("#eef1f4")) - steel) * np.asarray(face)[:, None]
    c = ak.cmap(np.asarray(val) ** 2)          # coolwarm's upper half: gray to red
    return (np.clip(steel * (1 - u) + c * u, 0, 1) * 255).astype(np.uint8)


# --------------------------------------------------------------------- scene
COLORS = dict(base="#7c8792", crown="#7c8792", cylinder="#6b7280", die="#4b5563",
              work="#e8a33d", platen="#9aa3ad", rod="#d7dce2", body="#b8c0c8",
              neck="#b8c0c8", nut="#4b5563", top="#4b5563", upper="#b8c0c8")
MOVES_UP = ("crown", "cylinder", "top")      # ride the crown as the columns stretch
FADE_OUT = ("crown", "cylinder", "top", "die", "work", "platen", "rod")   # gone in the close-up


def build_scene(size):
    pl = ak.plotter(size)
    parts, centres = press_parts()
    scene = dict(pl=pl, acts={}, centres=centres)
    for name, solid in parts.items():
        mesh, edges = ak.to_mesh(solid, 0.4, 0.15)
        key = name.rstrip("0123456789")
        acts = [pl.add_mesh(mesh, color=COLORS[key], smooth_shading=True, specular=0.3,
                            specular_power=25, render=False)]
        if edges.n_points:
            acts.append(pl.add_mesh(edges, color=ak.INK, line_width=1.0, render=False))
        scene["acts"][name] = acts
    det = detail_mesh()
    det.point_data["rgb"] = colors(det["val"], 0, det["face"])
    scene["det"] = det
    scene["det_a"] = [pl.add_mesh(det, scalars="rgb", rgb=True, smooth_shading=True,
                                  ambient=0.3, diffuse=0.8, specular=0.2, render=False)]
    nm, ne = ak.to_mesh(detail_nut(), 0.2, 0.1)
    scene["det_a"] += [pl.add_mesh(nm, color=COLORS["nut"], smooth_shading=True, render=False),
                       pl.add_mesh(ne, color=ak.INK, line_width=1.0, render=False)]
    # ink outline of the cut face: the profile on both sides of the axis
    import pyvista as pv
    P = profile()
    for tt in (TH0, TH1):
        ln = pv.lines_from_points(np.c_[FL[0] + P[:, 0] * math.cos(tt),
                                        FL[1] + P[:, 0] * math.sin(tt), P[:, 1]])
        scene["det_a"].append(pl.add_mesh(ln, color=ak.INK, line_width=2, render=False))
    # tension arrows on the front-left column (rebuilt each frame)
    scene["arr_up"] = ak.arrow_mesh((0, 0, 0), (0, 0, 1), 1.0)
    scene["arr_dn"] = ak.arrow_mesh((0, 0, 0), (0, 0, -1), 1.0)
    scene["arr_up_a"] = pl.add_mesh(scene["arr_up"], color=ak.TENSION, render=False)
    scene["arr_dn_a"] = pl.add_mesh(scene["arr_dn"], color=ak.TENSION, render=False)
    scene["arr_cl"] = ak.arrow_mesh((FL[0], FL[1], Z_DET_TOP - 60), (0, 0, 1), 55.0,
                                    shaft=0.05, tip_r=0.12)
    scene["arr_cl_a"] = pl.add_mesh(scene["arr_cl"], color=ak.TENSION, render=False)
    return scene


# ------------------------------------------------------------------- timing
SEGMENTS = [
    (0.0, 5.0, "assembly", "A four-column hydraulic press"),
    (5.0, 22.0, "press", "Each stroke stretches all four columns"),
    (22.0, 30.5, "closeup", "The lower end of one column"),
    (30.5, 40.0, "stress", "Stress is highest at the fillet"),
]
T_CYC0, PERIOD = 5.4, 5.5


def cycle(t):
    """(platen underside z, force fraction 0 to 1) during the press segment."""
    if t < T_CYC0 or t >= T_CYC0 + 3 * PERIOD:
        return Z_REST, 0.0
    tau = (t - T_CYC0) % PERIOD
    if tau < 1.3:
        return Z_REST - (Z_REST - Z_CONTACT) * ak.ease(tau / 1.3), 0.0
    if tau < 2.6:
        return Z_CONTACT, ak.ease((tau - 1.3) / 1.3)
    if tau < 3.0:
        return Z_CONTACT, 1.0
    if tau < 4.0:
        return Z_CONTACT, 1 - ak.ease((tau - 3.0) / 1.0)
    if tau < 5.3:
        return Z_CONTACT + (Z_REST - Z_CONTACT) * ak.ease((tau - 4.0) / 1.3), 0.0
    return Z_REST, 0.0


CAM_ASM = ((-760.0, -2300.0, 820.0), (180.0, 0.0, 300.0), (0.0, 0.0, 1.0), 30.0)
CAM_PRESS = ((-1030.0, -2200.0, 760.0), (250.0, 0.0, 300.0), (0.0, 0.0, 1.0), 30.0)
_az = np.array([math.cos(AZ_CAM), math.sin(AZ_CAM), 0.0])
_right = np.array([-math.sin(AZ_CAM), math.cos(AZ_CAM), 0.0])   # screen right, close-up
_c = np.array([FL[0], FL[1], 45.0]) + 95 * _right
CAM_CLOSE = (tuple(_c + 560 * _az + np.array([0, 0, 120.0])), tuple(_c), (0.0, 0.0, 1.0), 30.0)
CAM_STRESS = (tuple(np.array([FL[0], FL[1], ZS]) + 170 * _az + np.array([0, 0, 45.0])),
              (FL[0], FL[1], ZS - 4.0), (0.0, 0.0, 1.0), 30.0)


def camera(t, kind, t0, t1):
    if kind == "assembly":
        return ak.lerp_cam(CAM_ASM, CAM_PRESS, ak.phase(t, t0, t1))
    if kind == "press":
        return CAM_PRESS
    if kind == "closeup":
        return ak.lerp_cam(CAM_PRESS, CAM_CLOSE, ak.phase(t, t0, t0 + 3.0))
    if kind == "stress":
        return ak.lerp_cam(CAM_CLOSE, CAM_STRESS, ak.phase(t, t0, t0 + 2.5))
    raise ValueError(kind)


def render_3d(scene, t, kind, t0, t1, k=1.0):
    pl = scene["pl"]
    zp, F = cycle(t) if kind == "press" else (Z_REST, 0.0)
    delta = STRETCH * F
    close = kind in ("closeup", "stress")
    s = (HC - ZS + delta) / (HC - ZS)
    fade = (ak.phase(t, t0, t0 + 2.0) if kind == "closeup" else 1.0) if close else 0.0
    for name, acts in scene["acts"].items():
        key = name.rstrip("0123456789")
        idx = name[len(key):]
        fl = idx == "0"                        # centres[0] is (-CX, -CY)
        for a in acts:
            a.visibility = True
            if key in MOVES_UP:
                a.position = (0, 0, delta)
            elif key in ("platen", "rod"):
                a.position = (0, 0, zp)
            elif key == "body":
                m = np.eye(4)
                m[2, 2], m[2, 3] = s, ZS * (1 - s)
                a.user_matrix = m
            if close and fl and key in ("body", "neck", "nut"):
                a.visibility = False
            if key == "upper":
                a.visibility = close
            if close and key in FADE_OUT:
                a.prop.opacity = 1 - fade
                a.visibility = fade < 0.98
            elif key == "base":
                a.prop.opacity = 1 - 0.7 * fade
            else:
                a.prop.opacity = 1.0
    for a in scene["det_a"]:
        a.visibility = close
    ka = ak.phase(t, t0 + 3.2, t0 + 3.8) if kind == "closeup" else 1.0
    scene["arr_cl_a"].visibility = close and ka > 0.02
    scene["arr_cl_a"].prop.opacity = ka
    u = ak.phase(t, t0 + 2.0, t0 + 4.5) if kind == "stress" else 0.0
    scene["det"].point_data["rgb"] = colors(scene["det"]["val"], u, scene["det"]["face"])
    # tension arrows beside the front-left column
    show = kind == "press" and F > 0.03
    scene["arr_up_a"].visibility = scene["arr_dn_a"].visibility = show
    if show:
        L = 130 * F
        x, y = FL
        tip = dict(shaft=0.05, tip_len=min(0.28, 34 / L), tip_r=min(0.1, 12 / L))
        z_top = HC + CROWN_T + NUT_T + 12 + delta     # just above the top nut
        z_bot = -BASE_T - NUT_T - 10                  # just below the bottom nut
        scene["arr_up"].copy_from(ak.arrow_mesh((x, y, z_top), (0, 0, 1), L, **tip))
        scene["arr_dn"].copy_from(ak.arrow_mesh((x, y, z_bot), (0, 0, -1), L, **tip))
    ak.set_camera(pl, camera(t, kind, t0, t1))
    img = ak.snapshot(pl)
    annotate(img, scene, t, kind, t0, t1, k, F, delta, u)
    return img


# ------------------------------------------------------------- annotations
def dim_line(img, pl, centre, radius, text, k, alpha=1.0, side=1):
    """A plain dimension line across a diameter, square to the view, with end
    ticks (not arrows: arrows in these clips are only forces)."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    pos = np.array(pl.camera.position)
    foc = np.array(pl.camera.focal_point)
    v = foc - pos
    perp = np.cross(v, (0, 0, 1))
    perp = perp / np.linalg.norm(perp)
    c = np.array(centre, float)
    a, b = ak.project(pl, c - radius * perp), ak.project(pl, c + radius * perp)
    layer = img.copy()
    dr = ImageDraw.Draw(layer)
    w = max(2, round(3 * k))
    dr.line([a, b], fill=ak.INK, width=w)
    for p in (a, b):
        dr.line([(p[0], p[1] - 9 * k), (p[0], p[1] + 9 * k)], fill=ak.INK, width=w)
    tx = max(a[0], b[0]) + 14 * k if side > 0 else min(a[0], b[0]) - 14 * k
    dr.text((tx, (a[1] + b[1]) / 2), text, fill=ak.INK, font=ak.font(round(26 * k)),
            anchor="lm" if side > 0 else "rm", stroke_width=round(4 * k), stroke_fill="white")
    img.paste(Image.blend(img, layer, alpha))


def givens_card(img, k, alpha):
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    dr = ImageDraw.Draw(layer, "RGBA")
    x0, y0, x1, y1 = [v * k for v in (960, 24, 1256, 136)]
    dr.rounded_rectangle([x0, y0, x1, y1], radius=12 * k, fill=(255, 255, 255, 240),
                         outline=(216, 221, 232, 255), width=max(1, round(2 * k)))
    dr.text((x0 + 18 * k, y0 + 34 * k), "AISI 1045 cold-drawn", fill=ak.INK,
            font=ak.font(round(24 * k)), anchor="lm")
    dr.text((x0 + 18 * k, y0 + 78 * k), "Kₜ = 1.9     q = 0.80", fill=ak.INK,
            font=ak.font(round(24 * k)), anchor="lm")
    img.paste(Image.blend(img, layer, alpha))


def stress_bar(img, k, alpha):
    """A colorbar with no numbers: low at the bottom, high at the top."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    bw, bh = int(28 * k), int(260 * k)
    x0, y0 = int(1170 * k), int(190 * k)
    dr = ImageDraw.Draw(layer, "RGBA")
    dr.rounded_rectangle([x0 - 60 * k, y0 - 56 * k, x0 + bw + 60 * k, y0 + bh + 50 * k],
                         radius=10 * k, fill=(255, 255, 255, 235))
    u = np.linspace(1, 0, bh)[:, None]
    bar = (ak.cmap(np.repeat(u, bw, axis=1)) * 255).astype(np.uint8)
    layer.paste(Image.fromarray(bar), (x0, y0))
    dr = ImageDraw.Draw(layer)
    dr.rectangle([x0, y0, x0 + bw, y0 + bh], outline=ak.INK, width=max(1, round(1.5 * k)))
    dr.text((x0 + bw / 2, y0 - 30 * k), "stress", fill=ak.INK, font=ak.font(round(23 * k)),
            anchor="ms")
    dr.text((x0 + bw / 2, y0 - 6 * k), "high", fill=ak.GRAY, font=ak.font(round(20 * k)),
            anchor="ms")
    dr.text((x0 + bw / 2, y0 + bh + 8 * k), "low", fill=ak.GRAY, font=ak.font(round(20 * k)),
            anchor="ma")
    img.paste(Image.blend(img, layer, alpha))


BOX = (880, 24, 1262, 290)


def force_chart(img, t, k):
    """Force in one column against time, drawn up to now: 0 and 50 kN only."""
    from PIL import ImageDraw
    ts = np.linspace(5.0, min(t, 22.0), max(2, int((min(t, 22.0) - 5.0) * 30)))
    fs = np.array([cycle(x)[1] for x in ts]) * 50
    _, F = cycle(t)
    ak.inset_chart(img, BOX, ts, fs, (5.0, 22.0), (0, 58), k=k, y_label="force in one column",
                   y_ticks=(0,), x_ends=("", "time"), point=(min(t, 22.0), 50 * F, ""))
    x0, y0, x1, y1 = [v * k for v in BOX]
    L, T, B = x0 + 70 * k, y0 + 66 * k, y1 - 62 * k
    y50 = B - (B - T) * 50 / 58
    dr = ImageDraw.Draw(img)
    dr.line([(L - 8 * k, y50), (L, y50)], fill=ak.INK, width=max(2, round(2.5 * k)))
    dr.text((L - 12 * k, y50), "50 kN", fill=ak.INK, font=ak.font(round(20 * k)), anchor="rm")


def annotate(img, scene, t, kind, t0, t1, k, F, delta, u):
    pl = scene["pl"]
    x, y = FL
    if kind == "assembly":
        a = ak.phase(t, t0 + 0.6, t0 + 1.4)
        ak.callout(img, pl, (0, -165, HC + CROWN_T - 10), 150, -60, "crown", k=k, alpha=a)
        ak.callout(img, pl, (CYL_R * 0.7, -CYL_R * 0.7, HC + CROWN_T + 150), 110, -10,
                   "hydraulic cylinder", k=k, alpha=a)
        ak.callout(img, pl, (130, -95, Z_REST + 20), 120, -20, "ram", k=k, alpha=a)
        ak.callout(img, pl, (55, -45, Z_CONTACT - 15), 150, 30, "workpiece", k=k, alpha=a)
        ak.callout(img, pl, (150, -165, -35), 120, 30, "base", k=k, alpha=a)
        ak.callout(img, pl, (x - RB, y, 380), -90, -40, "column (1 of 4)", k=k, alpha=a)
        ak.callout(img, pl, (x - 20, y - 12, -BASE_T - NUT_T / 2), -110, 0, "nut", k=k,
                   alpha=a)
    if kind == "press":
        force_chart(img, t, k)
        ak.label(img, (24, 556), "deflection exaggerated", color=ak.GRAY, k=k, anchor="lm",
                 size=22)
        if F > 0.15:
            ak.callout(img, pl, (x, y, -BASE_T - NUT_T - 10 - 70 * F), -90, 0, "tension",
                       color=ak.TENSION, k=k, alpha=min(1.0, (F - 0.15) * 4))
    if kind in ("closeup", "stress"):
        ka = ak.phase(t, t0 + 3.2, t0 + 3.8) if kind == "closeup" else 1.0
        if kind == "closeup":
            a = ak.phase(t, t0 + 3.0, t0 + 3.8)
            dim_line(img, pl, (x, y, ZS + 70), RB, "D = 32 mm", k, a)
            dim_line(img, pl, (x, y, 26.0), RN, "d = 25 mm", k, a)
            ak.callout(img, pl, (x + FIL_MID[0] * math.cos(TH1), y + FIL_MID[0] * math.sin(TH1),
                                 FIL_MID[1]), 150, -30, "fillet r = 2 mm", k=k, alpha=a)
            ak.callout(img, pl, (x + RN * math.cos(TH1), y + RN * math.sin(TH1), -30), 150, 0,
                       "thread", k=k, alpha=a)
            ak.callout(img, pl, (x + 26 * math.cos(TH0), y + 26 * math.sin(TH0),
                                 -BASE_T - NUT_T / 2), -130, 10, "nut", k=k, alpha=a)
            ak.callout(img, pl, (x + 130, -165, -BASE_T / 2), 120, 30, "base", k=k, alpha=a)
            givens_card(img, k, a)
            px, py = ak.project(pl, (x, y, Z_DET_TOP - 30))
            ak.label(img, (px / k + 34, py / k), "0 to 50 kN", color=ak.TENSION, k=k,
                     anchor="lm", size=26, alpha=ka)
        else:
            stress_bar(img, k, u)
            a = ak.phase(t, t0 + 5.0, t0 + 5.8)
            ak.callout(img, pl, (x + FIL_MID[0] * math.cos(TH1), y + FIL_MID[0] * math.sin(TH1),
                                 FIL_MID[1]), 90, 90, "fillet: the section to check", k=k,
                       alpha=a)
            ak.label(img, (24, 556), "stress color qualitative", color=ak.GRAY, k=k,
                     anchor="lm", size=22, alpha=u)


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
    t = 13.7                                    # ram down, columns at full tension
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
