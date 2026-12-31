"""The scene shared by the HW 10 sprocket clips (make_hw10_p1_sprocket_fit.py
and make_hw10_p2_hub_press_torque.py): a small right-angle gearmotor standing
with its output shaft up, a chain sprocket pressed onto that shaft with no
key, a short length of roller chain, a bench arbor press, and the flat rings
of a top view for drawing the interference.

The machine is illustrative, not a particular model. The fit uses the
problems' givens: a solid steel shaft d = 10 mm (R = 5 mm) and a hub modeled
as a cylinder 30 mm across (r_o = 15 mm) and l = 15 mm long. Units are
millimetres. Nothing here computes a pressure, a stress, a force or a torque:
those are the graded answers.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "scripts" / "friday_preview"))
import anim_kit as ak  # noqa: E402

R, RO = 5.0, 15.0                  # shaft radius, hub outside radius
Z_PLATE, T_PLATE = 8.0, 2.8        # the toothed plate sits at the bottom of the hub
L_HUB = 15.0
Z_TOP = Z_PLATE + L_HUB            # hub top; the shaft ends flush with it
PITCH, TEETH = 6.35, 20            # a #25 roller chain
RP = PITCH / (2 * math.sin(math.pi / TEETH))
R_TIP = RP + 1.5
Z_CHAIN = Z_PLATE + T_PLATE / 2
Z_RING = Z_TOP + 1.0               # the top-view rings float just above the hub

PRESS = "#6d28d9"                  # forces and pressure
OVERLAP = "#f59e0b"
COLORS = dict(base="#4b5563", gearbox="#7c8792", motor="#3f6e9a", endcap="#2f4f6f",
              shaft="#c3c9d0", sprocket="#b9a27a", chain="#374151", press="#3b4f6b",
              ram="#d1d5db")


def machine_parts():
    import cadquery as cq
    V = cq.Vector

    def cyl(r, h, p, d=(0, 0, 1)):
        return cq.Solid.makeCylinder(r, h, V(*p), V(*d))

    def box(x0, x1, y0, y1, z0, z1):
        return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))

    base = box(-34, 34, -34, 34, -50, -44)
    gearbox = box(-24, 24, -24, 24, -44, -4).fuse(cyl(11, 4, (0, 0, -4)))
    motor = cyl(19, 72, (-24, 0, -24), (-1, 0, 0))
    for x in np.linspace(-34, -86, 6):
        motor = motor.fuse(cyl(20.5, 2.5, (x, 0, -24), (-1, 0, 0)))
    motor = motor.fuse(box(-74, -50, -9, 9, -6, -1))         # the terminal box
    endcap = cyl(17, 8, (-96, 0, -24), (-1, 0, 0))
    shaft = cyl(R, Z_TOP, (0, 0, 0))
    plate = cyl(R_TIP, T_PLATE, (0, 0, Z_PLATE))
    for i in range(TEETH):
        a = 2 * math.pi * (i + 0.5) / TEETH
        plate = plate.cut(cyl(1.75, T_PLATE + 2, (RP * math.cos(a), RP * math.sin(a),
                                                   Z_PLATE - 1)))
        plate = plate.cut(cyl(2.6, T_PLATE + 2, ((RP + 2.4) * math.cos(a),
                                                  (RP + 2.4) * math.sin(a), Z_PLATE - 1)))
    hub = cyl(RO, L_HUB, (0, 0, Z_PLATE))
    sprocket = plate.fuse(hub).cut(cyl(R, 40, (0, 0, 0)))
    quarter = box(0, 40, -40, 0, 0, 40)
    sprocket_cut = sprocket.cut(quarter)
    return dict(base=base, gearbox=gearbox, motor=motor, endcap=endcap, shaft=shaft,
                sprocket=sprocket, sprocket_cut=sprocket_cut)


N_RUN = 9


def chain_points():
    """Roller centres: one straight run toward +y, the wrap round the -y half
    of the sprocket, and the other straight run back toward +y."""
    pts = [(RP, PITCH * j) for j in range(N_RUN, 0, -1)]
    for i in range(TEETH // 2 + 1):
        a = -math.pi * i / (TEETH // 2)
        pts.append((RP * math.cos(a), RP * math.sin(a)))
    pts += [(-RP, PITCH * j) for j in range(1, N_RUN + 1)]
    return np.array(pts)


def chain_mesh():
    import pyvista as pv
    pts = chain_points()
    out = None
    for x, y in pts:
        m = pv.Cylinder(center=(x, y, Z_CHAIN), direction=(0, 0, 1), radius=1.65, height=3.0,
                        resolution=20)
        m = m.merge(pv.Cylinder(center=(x, y, Z_CHAIN), direction=(0, 0, 1), radius=1.0,
                                height=6.4, resolution=12))
        out = m if out is None else out.merge(m)
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        for zz in (Z_CHAIN - 2.0, Z_CHAIN + 2.0):
            b = pv.Box(bounds=(-(PITCH + 3.4) / 2, (PITCH + 3.4) / 2, -2.5, 2.5, -0.35, 0.35))
            b = b.rotate_z(ang, inplace=False).translate(((x0 + x1) / 2, (y0 + y1) / 2, zz),
                                                        inplace=False)
            out = out.merge(b)
    return out


def press_parts():
    import pyvista as pv
    frame = (pv.Box(bounds=(-16, 16, 42, 70, -60, 112))
             .merge(pv.Box(bounds=(-22, 22, -16, 70, 78, 112)))
             .merge(pv.Box(bounds=(-70, 70, -52, 82, -66, -50))))
    handle = (pv.Cylinder(center=(70, 30, 98), direction=(1, 0, 0), radius=3.0, height=96,
                          resolution=20)
              .merge(pv.Sphere(radius=6.0, center=(118, 30, 98))))
    ram = pv.Cylinder(center=(0, 0, 0.5), direction=(0, 0, 1), radius=8.5, height=1.0,
                      resolution=48)
    return dict(frame=frame.merge(handle), ram=ram)


def to_actor(pl, mesh, color, **kw):
    return pl.add_mesh(mesh, color=color, smooth_shading=True, specular=0.3,
                       specular_power=25, render=False, **kw)


def add_machine(pl):
    parts = {}
    for name, solid in machine_parts().items():
        mesh, edges = ak.to_mesh(solid, 0.08, 0.15)
        col = COLORS["sprocket" if name.startswith("sprocket") else name]
        acts = [to_actor(pl, mesh, col)]
        if edges.n_points:
            acts.append(pl.add_mesh(edges, color=ak.INK, line_width=1.0, render=False))
        parts[name] = acts
    parts["chain"] = [to_actor(pl, chain_mesh(), COLORS["chain"])]
    return parts


def press_arrows(n_side=2, r=11.0, length=16.0, z_gap=1.0, angles=(-60.0, -120.0)):
    out = None
    for a in np.radians(angles[:n_side]):
        start = (r * math.cos(a), r * math.sin(a), Z_TOP + z_gap + length)
        m = ak.arrow_mesh(start, (0, 0, -1), length, shaft=0.06, tip_len=0.3, tip_r=0.14)
        out = m if out is None else out.merge(m)
    return out


# ---------------------------------------------------------- top-view rings
def ring(c, r0, r1, z, res=200):
    import pyvista as pv
    return pv.Disc(center=(c[0], c[1], z), inner=max(r0, 0.0), outer=r1, normal=(0, 0, 1),
                   r_res=1, c_res=res)


def circle(c, r, z, res=240):
    import pyvista as pv
    th = np.linspace(0, 2 * math.pi, res)
    return pv.lines_from_points(np.c_[c[0] + r * np.cos(th), c[1] + r * np.sin(th),
                                      np.full_like(th, z)])


def fit_rings(pl, c, rb, rs, overlap=True):
    """A top view of the fit at centre c: hub ring from the bore rb out to RO,
    the shaft disc out to rs, and (if rs > rb) the overlap between them."""
    acts = [pl.add_mesh(ring(c, rb, RO, Z_RING), color=COLORS["sprocket"], ambient=0.4,
                        render=False),
            pl.add_mesh(circle(c, RO, Z_RING + 0.9), color=ak.INK, line_width=3, render=False),
            pl.add_mesh(ring(c, 0.0, rs, Z_RING + 0.3), color=COLORS["shaft"], ambient=0.4,
                        render=False)]
    if overlap and rs > rb:
        acts += [pl.add_mesh(ring(c, rb, rs, Z_RING + 0.6), color=OVERLAP, opacity=0.95,
                             render=False),
                 pl.add_mesh(circle(c, rb, Z_RING + 0.9), color=ak.INK, line_width=3,
                             render=False)]
    acts.append(pl.add_mesh(circle(c, rs, Z_RING + 0.9), color=ak.INK, line_width=3,
                            render=False))
    return acts


def pressure_arrows(c, n=10, length=3.4, inner=2.4):
    out = None
    for a in np.radians(np.arange(0, 360, 360 / n) + 18):
        d = np.array([math.cos(a), math.sin(a), 0.0])
        for start, direction, ln in ((R + 0.25, d, length), (R - 0.25, -d, inner)):
            p0 = np.array([c[0], c[1], Z_RING + 1.2]) + start * d
            m = ak.arrow_mesh(p0, direction, ln, shaft=0.06, tip_len=0.32, tip_r=0.14)
            out = m if out is None else out.merge(m)
    return out


# ------------------------------------------------------- the hub cut open
def hub_piece(th0, th1, valfn, nr=24, nt=90, nz=8):
    """The closed surface of the hub between angles th0 and th1, with a 'val'
    point array from valfn(r)."""
    import pyvista as pv
    r = np.linspace(R, RO, nr)
    th = np.linspace(th0, th1, nt)
    z = np.linspace(Z_PLATE, Z_TOP, nz)
    pieces = []

    def grid(Rr, T, Z):
        g = pv.StructuredGrid(Rr * np.cos(T), Rr * np.sin(T), Z)
        g.point_data["val"] = valfn(Rr.ravel(order="F"))
        return g.extract_surface(algorithm="dataset_surface").triangulate()

    for rr in (R, RO):
        T, Z = np.meshgrid(th, z, indexing="ij")
        pieces.append(grid(np.full_like(T, rr), T, Z))
    for zz in (Z_PLATE, Z_TOP):
        Rr, T = np.meshgrid(r, th, indexing="ij")
        pieces.append(grid(Rr, T, np.full_like(Rr, zz)))
    for tt in (th0, th1):
        Rr, Z = np.meshgrid(r, z, indexing="ij")
        pieces.append(grid(Rr, np.full_like(Rr, tt), Z))
    out = pieces[0]
    for p in pieces[1:]:
        out = out.merge(p)
    return out.compute_normals(split_vertices=True, feature_angle=30)


def hub_outline(th0, th1):
    import pyvista as pv
    th = np.linspace(th0, th1, 120)
    lines = []
    for zz in (Z_PLATE, Z_TOP):
        for rr in (R, RO):
            lines.append(pv.lines_from_points(np.c_[rr * np.cos(th), rr * np.sin(th),
                                                    np.full_like(th, zz)]))
    for tt in (th0, th1):
        c, s = math.cos(tt), math.sin(tt)
        for rr in (R, RO):
            lines.append(pv.Line((rr * c, rr * s, Z_PLATE), (rr * c, rr * s, Z_TOP)))
        for zz in (Z_PLATE, Z_TOP):
            lines.append(pv.Line((R * c, R * s, zz), (RO * c, RO * s, zz)))
    out = lines[0]
    for ln in lines[1:]:
        out = out.merge(ln)
    return out


def dim_line(p0, p1, tick=(1.2, 0.0, 0.0)):
    """A plain dimension line with end ticks (no arrowheads: arrows are forces)."""
    import pyvista as pv
    p0, p1, t = np.array(p0), np.array(p1), np.array(tick)
    return (pv.Line(tuple(p0), tuple(p1)).merge(pv.Line(tuple(p0 - t), tuple(p0 + t)))
            .merge(pv.Line(tuple(p1 - t), tuple(p1 + t))))


# ------------------------------------------------------------ 2D overlays
def card(img, xy, lines, k=1.0, size=24, alpha=1.0, colors=None, right=False):
    """Lines of text on a white card; xy is its top-left corner (top-right if
    right)."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    d = ImageDraw.Draw(layer, "RGBA")
    f = ak.font(round(size * k))
    pad, lh = 14 * k, size * 1.4 * k
    w = max(d.textlength(t, font=f) for t in lines) + 2 * pad
    h = lh * (len(lines) - 1) + size * 1.1 * k + 2 * pad
    x0 = xy[0] * k - (w if right else 0)
    y0 = xy[1] * k
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=10 * k, fill=(255, 255, 255, 238),
                        outline=(216, 221, 232, 255), width=max(1, round(2 * k)))
    for i, t in enumerate(lines):
        d.text((x0 + pad, y0 + pad + i * lh), t, font=f, anchor="la",
               fill=(colors[i] if colors else ak.INK))
    img.paste(Image.blend(img, layer, alpha) if alpha < 1 else layer)


def qual_colorbar(img, k=1.0, alpha=1.0):
    """A tangential-stress color bar with words at the ends and no numbers
    (the HW 9 Problem 3 bar)."""
    from PIL import Image, ImageDraw
    if alpha <= 0:
        return
    layer = img.copy()
    w, h = img.size
    bw, bh = int(30 * k), int(280 * k)
    x0 = int(w - 150 * k)
    y0 = int((h - bh) / 2)
    uu = np.linspace(1, 0, bh)[:, None] * 0.95
    bar = (ak.cmap(np.repeat(uu, bw, axis=1)) * 255).astype(np.uint8)
    d = ImageDraw.Draw(layer, "RGBA")
    d.rounded_rectangle([x0 - 110 * k, y0 - 90 * k, x0 + bw + 110 * k, y0 + bh + 92 * k],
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
    d.text((x0 + bw / 2, y0 + bh + 48 * k), "qualitative, no scale", fill=ak.GRAY,
           font=ak.font(round(19 * k)), anchor="ma")
    img.paste(Image.blend(img, layer, alpha) if alpha < 1 else layer)
