"""Build the Week 5 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure). Labels use plain leader lines; arrows are
forces; dimension lines carry end ticks. No sentences are drawn into the
images: captions live in the pages.

Models (stems): l11-ex1-roller, l11-ex2-jib, l12-ex1-pump, l12-ex2-gantry,
l13-ex1-barbell, l13-ex2-steering.

Run:  python make_cad_figures.py            (all six)
      python make_cad_figures.py jib pump   (only the named models)
(CadQuery needs libGL and libX11; on a headless machine without them, extract
the libgl1, libglvnd0, libglx0 and libx11-6 packages and put their lib folder
on LD_LIBRARY_PATH.)
"""
import sys
from pathlib import Path

import cadquery as cq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

HERE = Path(__file__).resolve().parent
INK = "#1f2933"
FORCE = "#1d4ed8"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})

STEEL, SLATE, GRAY, DARK, BLUE = "#b8c0c8", "#4b5563", "#6b7280", "#374151", "#5b7fa6"
RUBBER, PAINT = "#2f3237", "#c99a2e"


# ------------------------------------------------------------------ solids
def cyl_x(r, x0, x1, y=0.0, z=0.0):
    """Solid cylinder parallel to x from x0 to x1, axis through (y, z)."""
    return (cq.Workplane("YZ").center(y, z).circle(r).extrude(x1 - x0)
            .translate((x0, 0, 0)))


def cyl_y(r, y0, y1, x=0.0, z=0.0):
    """Solid cylinder parallel to y from y0 to y1, axis through (x, z)."""
    return (cq.Workplane("XZ").center(x, z).circle(r).extrude(-(y1 - y0))
            .translate((0, y0, 0)))


def cyl_z(r, z0, z1, x=0.0, y=0.0):
    """Solid cylinder parallel to z from z0 to z1, axis through (x, y)."""
    return (cq.Workplane("XY").center(x, y).circle(r).extrude(z1 - z0)
            .translate((0, 0, z0)))


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0).translate(
        ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))


def ring_sector_x(r0, r1, a0, a1, x0, x1):
    """Annular sector (true arcs) extruded along x from x0 to x1; the angles
    are in degrees in the y-z plane, measured from +y toward +z."""
    def pt(r, a):
        return (r * np.cos(np.radians(a)), r * np.sin(np.radians(a)))
    am = (a0 + a1) / 2
    return (cq.Workplane("YZ").moveTo(*pt(r1, a0)).threePointArc(pt(r1, am), pt(r1, a1))
            .lineTo(*pt(r0, a1)).threePointArc(pt(r0, am), pt(r0, a0)).close()
            .extrude(x1 - x0).translate((x0, 0, 0)))


def arc_band_x(p0, pm, p1, h, x0, x1):
    """Curved blade: the band of half-thickness h about the circular arc
    through the (y, z) points p0, pm, p1, extruded along x from x0 to x1."""
    (ax_, ay), (bx, by), (cx, cy) = p0, pm, p1
    d = 2 * (ax_ * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax_**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay)
          + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax_**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax_ - cx)
          + (cx**2 + cy**2) * (bx - ax_)) / d
    c = np.array([ux, uy])

    def off(q, dr):
        v = np.asarray(q) - c
        return tuple(np.asarray(q) + dr * v / np.linalg.norm(v))
    return (cq.Workplane("YZ").moveTo(*off(p0, h)).threePointArc(off(pm, h), off(p1, h))
            .lineTo(*off(p1, -h)).threePointArc(off(pm, -h), off(p0, -h)).close()
            .extrude(x1 - x0).translate((x0, 0, 0)))


# --------------------------------------------------------------- rendering
def tri_mesh(wp, tol=0.6, max_edge=30.0):
    """Tessellate, then split long triangles so the painter's sort works.
    Each pass halves the longest edge of every triangle still too long, so a
    long thin face becomes near-equilateral triangles, not slivers."""
    verts, tris = wp.val().tessellate(tol, 0.25)
    v = np.array([[p.x, p.y, p.z] for p in verts])
    t = v[np.array(tris)]
    for _ in range(60):
        e = np.linalg.norm(t - np.roll(t, -1, axis=1), axis=2)  # 01, 12, 20
        big = e.max(axis=1) > max_edge
        if not big.any():
            break
        tb, k = t[big], e[big].argmax(axis=1)
        idx = (np.arange(3)[None, :] + k[:, None]) % 3           # longest first
        tb = np.take_along_axis(tb, idx[:, :, None], axis=1)
        a, b, c = tb[:, 0], tb[:, 1], tb[:, 2]
        m = (a + b) / 2
        t = np.concatenate([t[~big], np.stack([a, m, c], axis=1),
                            np.stack([m, b, c], axis=1)])
    return t


def crop(path, margin=12):
    from PIL import Image
    im = Image.open(path).convert("RGB")
    a = np.asarray(im)
    mask = (a < 245).any(axis=2)
    ys, xs = np.where(mask)
    box_ = (max(xs.min() - margin, 0), max(ys.min() - margin, 0),
            min(xs.max() + margin, a.shape[1]), min(ys.max() + margin, a.shape[0]))
    im.crop(box_).save(path)


def save_cad(parts, stem):
    asm = cq.Compound.makeCompound([p[0].val() for p in parts])
    cq.exporters.export(cq.Workplane().add(asm), str(HERE / f"{stem}.step"))
    cq.exporters.export(cq.Workplane().add(asm), str(HERE / f"{stem}.stl"),
                        tolerance=0.5, angularTolerance=0.3)


def render(parts, stem, elev, azim, light=(0.35, -0.55, 0.85), size=(9, 4.2),
           annotate=None, pad=0.02, tol=0.6, max_edge=30.0):
    """Each part is (workplane, color, alpha) or (workplane, color, alpha,
    max_edge); a thin-walled part needs a smaller max_edge than the rest.
    Faces that point away from the camera are dropped before the painter's
    sort, so the inside of a tube cannot be drawn over its outside."""
    tris, colors = [], []
    L = np.array(light) / np.linalg.norm(light)
    e, a = np.radians(elev), np.radians(azim)
    eye = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    for part in parts:
        wp, color, alpha = part[:3]
        t = tri_mesh(wp, tol, part[3] if len(part) > 3 else max_edge)
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        front = n @ eye > -0.02
        t, n = t[front], n[front]
        shade = 0.38 + 0.62 * np.clip(n @ L, 0, 1)
        rgb = np.array(to_rgb(color))[None, :] * shade[:, None]
        rgba = np.hstack([rgb, np.full((len(t), 1), alpha)])
        tris.append(t)
        colors.append(rgba)
    tris = np.vstack(tris)
    colors = np.vstack(colors)
    fig = plt.figure(figsize=size, dpi=200)
    ax = fig.add_subplot(111, projection="3d")
    ax.computed_zorder = False
    ax.set_proj_type("ortho")
    pc = Poly3DCollection(tris, facecolors=colors, edgecolors=colors,
                          linewidths=0.35, zorder=1)
    ax.add_collection3d(pc)
    lo, hi = tris.reshape(-1, 3).min(0), tris.reshape(-1, 3).max(0)
    if annotate:
        extra = annotate(ax)
        if extra is not None:
            lo = np.minimum(lo, extra[0])
            hi = np.maximum(hi, extra[1])
    ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.set_zlim(lo[2], hi[2])
    ax.set_box_aspect(hi - lo, zoom=0.95)
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    fig.subplots_adjust(0, 0, 1, 1)
    fig.savefig(HERE / f"{stem}.png", bbox_inches="tight", pad_inches=pad,
                facecolor="white")
    plt.close(fig)
    crop(HERE / f"{stem}.png")
    print("wrote", stem, f"({len(tris)} triangles)")


def leader(ax, p_from, p_to, text, ha="left", va="center"):
    ax.plot(*zip(p_from, p_to), color=INK, lw=0.9, zorder=10)
    ax.text(*p_to, " " + text + " ", color=INK, ha=ha, va=va, zorder=11)


def force(ax, tail, vec, text, side="right"):
    ax.quiver(*tail, *vec, color=FORCE, lw=2.2, arrow_length_ratio=0.22,
              zorder=12)
    tip = np.array(tail) + 0.55 * np.array(vec)
    ax.text(*tip, ("  " + text) if side == "right" else (text + "  "),
            color=FORCE, ha="left" if side == "right" else "right",
            va="center", zorder=13, fontweight="bold")


def line(ax, p0, p1, lw=0.7):
    """Thin extension line."""
    ax.plot(*zip(p0, p1), color=INK, lw=lw, zorder=10)


def dim(ax, p0, p1, tick, text, text_at, ha="center", va="bottom"):
    """Dimension line from p0 to p1 with end ticks of half-length `tick`
    (a vector), and its text anchored at `text_at`."""
    p0, p1, tick = (np.asarray(v, float) for v in (p0, p1, tick))
    ax.plot(*zip(p0, p1), color=INK, lw=0.9, zorder=10)
    for p in (p0, p1):
        ax.plot(*zip(p - tick, p + tick), color=INK, lw=0.9, zorder=10)
    ax.text(*text_at, text, color=INK, ha=ha, va=va, zorder=11)


# ---------------------------------------------------- L11 Example 1: roller
def roller():
    """Nip rollers of a laminating machine. The lower roller is a solid steel
    shaft, 40 mm in diameter, on bearings A (x = 0) and B (x = 500 mm); its
    face fills the span between the housings. The upper roller, the same size
    with a rubber face, presses down on it along the whole face. Both rollers
    run in stub journals, 20 mm in diameter, through the end housings."""
    r_face, r_j, zu = 20, 10, 40          # mm; zu: upper roller axis height

    def housing(x0):
        hx = 18
        body = (cyl_x(24, x0 - hx, x0 + hx)
                .union(cyl_x(24, x0 - hx, x0 + hx, z=zu))
                .union(box(x0 - hx, x0 + hx, -24, 24, 0, zu)))
        web = box(x0 - hx, x0 + hx, -16, 16, -62, 0)
        base = box(x0 - hx - 6, x0 + hx + 6, -62, 62, -74, -62)
        h = body.union(web).union(base)
        h = h.cut(cyl_x(r_j, x0 - 30, x0 + 30)).cut(cyl_x(r_j, x0 - 30, x0 + 30, z=zu))
        for y in (-46, 46):
            h = h.union(cyl_z(6, -62, -55, x=x0, y=y))
        return h

    lower = cyl_x(r_face, 22, 478).union(cyl_x(r_j, -40, 540))
    upper_face = cyl_x(r_face, 22, 478, z=zu)
    upper_j = cyl_x(r_j, -40, 540, z=zu)
    parts = [
        (housing(0), SLATE, 1.0),
        (housing(500), SLATE, 1.0),
        (lower, STEEL, 1.0),
        (upper_face, RUBBER, 1.0),
        (upper_j, STEEL, 1.0),
    ]
    save_cad(parts, "l11-ex1-roller")

    def ann(ax):
        leader(ax, (0, -16, -45), (-25, -60, -165), "bearing A", ha="center",
               va="top")
        leader(ax, (500, -16, -45), (525, -60, -116), "bearing B", ha="center",
               va="top")
        leader(ax, (150, -10, zu + 18), (200, -40, 150), "upper roller",
               va="bottom")
        leader(ax, (260, -18, -6), (230, -60, -142), "lower roller, 40 mm",
               ha="center", va="top")
        return np.array([-80, -80, -200]), np.array([580, 80, 170])

    render(parts, "l11-ex1-roller", elev=16, azim=-72, annotate=ann,
           size=(9, 4.2))


# ------------------------------------------------- L11 Example 2: jib crane
def jib():
    """Pillar jib crane. A pillar tube, 220 mm outside diameter and 2600 mm
    tall, stands on a square base plate. The boom, a 160 x 80 x 5 rectangular
    tube, runs 3000 mm from the pillar face (x = 110 mm) to its tip
    (x = 3110 mm). An electric chain hoist hangs from a trolley at the tip."""
    H, Rp = 2600.0, 110.0
    tip = Rp + 3000.0
    zb0, zb1 = H - 160.0, H                      # boom bottom and top
    pillar = cyl_z(Rp, 0, H).cut(cyl_z(Rp - 10, 0, H + 1))
    cap = cyl_z(120, H, H + 20)
    base = box(-450, 450, -450, 450, -40, 0)
    for sx in (-380, 380):
        for sy in (-380, 380):
            base = base.union(cyl_z(16, 0, 30, x=sx, y=sy))
    gussets = None
    for k in range(4):
        g = (cq.Workplane("XZ").polyline([(Rp - 2, 0), (Rp + 230, 0), (Rp - 2, 320)])
             .close().extrude(8, both=True)
             .rotate((0, 0, 0), (0, 0, 1), 90 * k))
        gussets = g if gussets is None else gussets.union(g)
    boom = box(Rp - 15, tip, -40, 40, zb0, zb1).cut(
        box(Rp - 20, tip + 5, -35, 35, zb0 + 5, zb1 - 5))
    # saddle trolley: two side plates, two rollers on the boom top, cross bar
    xt0, xt1, xc = tip - 150, tip - 20, tip - 85
    trolley = (box(xt0, xt1, 45, 53, zb0 - 60, zb1 + 40)
               .union(box(xt0, xt1, -53, -45, zb0 - 60, zb1 + 40))
               .union(box(xt0, xt1, -53, 53, zb0 - 60, zb0 - 20))
               .union(cyl_y(16, -45, 45, x=xt0 + 25, z=zb1 + 16))
               .union(cyl_y(16, -45, 45, x=xt1 - 25, z=zb1 + 16))
               .union(cyl_z(8, zb0 - 95, zb0 - 60, x=xc)))
    zh1 = zb0 - 95                                 # hoist top
    zh0 = zh1 - 300                                # hoist bottom
    hoist = (box(xc - 125, xc + 125, -100, 100, zh0, zh1)
             .union(cyl_y(70, -165, -100, x=xc - 20, z=zh0 + 160))
             .union(cyl_y(60, 100, 140, x=xc - 20, z=zh0 + 160)))
    z_blk = zh0 - 330                              # hook block bottom
    chain = cyl_z(6, z_blk + 90, zh0, x=xc)
    block = box(xc - 40, xc + 40, -32, 32, z_blk, z_blk + 90)
    shank = cyl_z(10, z_blk - 50, z_blk, x=xc)
    Rh = 34
    bowl = (cq.Workplane("XY").center(Rh, 0).circle(10)
            .revolve(270, (-Rh, 0, 0), (-Rh, 1, 0))
            .translate((xc - Rh, 0, z_blk - 50 - Rh)))
    hook = block.union(shank).union(bowl)
    parts = [
        (base, GRAY, 1.0, 25.0),
        (pillar.union(gussets), PAINT, 1.0, 30.0),
        (cap, PAINT, 1.0),
        (boom, PAINT, 1.0, 18.0),
        (trolley, SLATE, 1.0, 12.0),
        (hoist, DARK, 1.0, 40.0),
        (chain, "#9ca3af", 1.0),
        (hook, SLATE, 1.0),
    ]
    save_cad(parts, "l11-ex2-jib")
    z_hook = z_blk - 50 - 2 * Rh - 10              # bottom of the hook bowl

    def ann(ax):
        zd = H + 260
        line(ax, (Rp, 0, H + 45), (Rp, 0, zd + 50))
        line(ax, (tip, 0, H + 60), (tip, 0, zd + 50))
        dim(ax, (Rp, 0, zd), (tip, 0, zd), (0, 0, 35), "3000 mm",
            ((Rp + tip) / 2, 0, zd + 45))
        leader(ax, (60, -92, 1300), (-420, -300, 1050), "pillar", ha="right")
        leader(ax, (900, -40, zb0), (960, -240, zb0 - 400),
               "boom, 160 × 80 × 5 tube", va="top")
        leader(ax, (xc + 125, -100, zh0 + 150), (xc + 330, -100, zh0 + 150),
               "hoist")
        force(ax, (xc, 0, z_hook - 5), (0, 0, -520), "1.5 kN")
        return np.array([-700, -500, -60]), np.array([3600, 500, H + 380])

    render(parts, "l11-ex2-jib", elev=14, azim=-62, annotate=ann,
           size=(9, 6.6), tol=1.5, max_edge=110.0)


# ------------------------------------------------ L12 Example 1: pump shaft
def pump():
    """Overhung centrifugal-pump shaft, solid, 30 mm in diameter. Bearing A
    at x = 0 and bearing B at x = 200 mm sit on one pedestal; the impeller's
    center plane is at x = 320 mm, 120 mm outboard of B; a jaw-coupling hub
    sits on the shaft end left of A."""
    shaft = cyl_x(15, -160, 340)

    def pillow(x0):
        housing = cyl_x(32, x0 - 18, x0 + 18)
        web = box(x0 - 18, x0 + 18, -22, 22, -70, 0)
        base = box(x0 - 24, x0 + 24, -62, 62, -82, -70)
        return housing.union(web).union(base).cut(cyl_x(15, x0 - 30, x0 + 30))

    pedestal = box(-70, 270, -85, 85, -104, -82)
    # semi-open impeller: back shroud, hub, six backward-curved vanes, nut
    xs0, xs1, xv1 = 307.5, 317.5, 332.5            # shroud faces, vane tips
    imp = cyl_x(80, xs0, xs1).union(cyl_x(26, 292, 336))
    for k in range(6):                             # vanes 4.4 mm thick
        pts = [((30 + 47 * t) * np.cos(np.radians(60 * k) + 0.95 * t),
                (30 + 47 * t) * np.sin(np.radians(60 * k) + 0.95 * t))
               for t in (0.0, 0.5, 1.0)]
        imp = imp.union(arc_band_x(*pts, 2.2, xs1 - 0.5, xv1))
    nut = cq.Workplane("YZ").polygon(6, 40).extrude(14).translate((336, 0, 0))
    hub = cyl_x(34, -150, -100)
    for k in range(3):
        hub = hub.union(ring_sector_x(16, 34, 120 * k - 25, 120 * k + 25, -166, -150))
    parts = [
        (pedestal, DARK, 1.0),
        (pillow(0), SLATE, 1.0),
        (pillow(200), SLATE, 1.0),
        (shaft, STEEL, 1.0),
        (hub, BLUE, 1.0),
        (imp, "#8b6f47", 1.0),
        (nut, STEEL, 1.0),
    ]
    save_cad(parts, "l12-ex1-pump")

    def ann(ax):
        zd = 125
        line(ax, (0, 0, 40), (0, 0, zd + 7))
        line(ax, (200, 0, 40), (200, 0, zd + 7))
        line(ax, (320, 0, 88), (320, 0, zd + 7))
        dim(ax, (0, 0, zd), (200, 0, zd), (0, 0, 7), "200 mm", (100, 0, zd + 12))
        dim(ax, (200, 0, zd), (320, 0, zd), (0, 0, 7), "120 mm", (272, 0, zd + 15))
        leader(ax, (0, -22, -40), (-40, -60, -150), "bearing A", ha="center",
               va="top")
        leader(ax, (200, -22, -40), (170, -60, -150), "bearing B", ha="center",
               va="top")
        leader(ax, (325, -40, -60), (390, -90, -140), "impeller", va="top")
        leader(ax, (-125, -24, 24), (-170, -60, 105), "coupling", ha="right",
               va="bottom")
        return np.array([-230, -110, -175]), np.array([430, 110, 160])

    render(parts, "l12-ex1-pump", elev=18, azim=-58, annotate=ann,
           size=(8.4, 4.6))


# ---------------------------------------------- L12 Example 2: CNC gantry
def gantry():
    """CNC router gantry. Two uprights on floor rails, 1200 mm apart center to
    center, carry a 120 x 120 x 6 aluminum square tube. A spindle carriage
    rides on two linear bearing blocks 100 mm apart (x = 550 and 650 mm) on a
    rail along the beam's front face."""
    zb0, zb1 = 420.0, 540.0                        # beam bottom and top
    beam = box(-30, 1230, -60, 60, zb0, zb1).cut(
        box(-35, 1235, -54, 54, zb0 + 6, zb1 - 6))
    parts = []
    for x0 in (0.0, 1200.0):
        rail = box(x0 - 40, x0 + 40, -380, 380, 0, 40)
        plate = (cq.Workplane("YZ").polyline([(-185, 75), (185, 75), (95, 580),
                                              (-95, 580)])
                 .close().extrude(20).translate((x0 - 10, 0, 0))
                 .cut(box(x0 - 15, x0 + 15, -60, 60, zb0, zb1)))
        blocks = box(x0 - 36, x0 + 36, -150, -70, 40, 75).union(
            box(x0 - 36, x0 + 36, 70, 150, 40, 75))
        parts += [(rail, DARK, 1.0), (blocks, SLATE, 1.0), (plate, GRAY, 1.0)]
    lin_rail = box(30, 1170, -78, -60, 465, 495)
    cars = box(515, 585, -100, -72, 455, 505).union(box(615, 685, -100, -72, 455, 505))
    carriage = box(500, 700, -115, -100, 370, 590)
    ys = -165.0                                    # spindle axis, y
    clamp = box(545, 655, -215, -115, 400, 460).cut(cyl_z(40, 390, 470, x=600, y=ys))
    spindle = (cyl_z(40, 260, 480, x=600, y=ys).union(cyl_z(36, 480, 496, x=600, y=ys))
               .union(cyl_z(15, 238, 260, x=600, y=ys)))
    tool = cyl_z(3, 205, 238, x=600, y=ys)
    parts += [
        (beam, "#c3cad2", 1.0, 15.0),
        (lin_rail, STEEL, 1.0),
        (cars, SLATE, 1.0),
        (carriage, BLUE, 1.0),
        (clamp, SLATE, 1.0),
        (spindle, "#e5e7eb", 1.0),
        (tool, DARK, 1.0),
    ]
    save_cad(parts, "l12-ex2-gantry")

    def ann(ax):
        zd = 660
        line(ax, (0, 0, 595), (0, 0, zd + 25))
        line(ax, (1200, 0, 595), (1200, 0, zd + 25))
        dim(ax, (0, 0, zd), (1200, 0, zd), (0, 0, 16), "1200 mm",
            (600, 0, zd + 22))
        leader(ax, (300, -60, zb0), (300, -60, 300), "gantry beam",
               ha="center", va="top")
        leader(ax, (695, -115, 375), (790, -115, 175), "spindle carriage",
               ha="center", va="top")
        leader(ax, (1210, 40, 330), (1330, 40, 330), "upright")
        return np.array([-160, -400, 0]), np.array([1560, 400, 720])

    render(parts, "l12-ex2-gantry", elev=18, azim=-76, annotate=ann,
           size=(9, 5.4), tol=0.8, max_edge=45.0)


# --------------------------------------------- L13 Example 1: barbell
def barbell():
    """Barbell on two J-hooks of a squat rack. x = 0 at the left plate stack's
    center; hooks A and B at x = 250 and 1470 mm (1220 mm apart); the right
    stack's center at x = 1720 mm, 250 mm outside hook B. The bar's shaft is
    28 mm in diameter; the sleeves are 50 mm."""
    xa, xb, xr = 250.0, 1470.0, 1720.0
    thick = (55, 45, 35, 25)                       # plates, inner to outer
    half = sum(thick) / 2
    bar = (cyl_x(14, half + 15, xr - half - 15)
           .union(cyl_x(32, half, half + 15)).union(cyl_x(32, xr - half - 15, xr - half))
           .union(cyl_x(25, -half - 30, half)).union(cyl_x(25, xr - half, xr + half + 30)))
    clips = cyl_x(34, -half - 15, -half).union(cyl_x(34, xr + half, xr + half + 15))

    def plate(x0, x1):
        p = cyl_x(225, x0, x1).cut(cyl_x(25, x0 - 1, x1 + 1))
        ring = cyl_x(195, x0 - 1, x0 + 4).cut(cyl_x(55, x0 - 2, x0 + 5))
        ring2 = cyl_x(195, x1 - 4, x1 + 1).cut(cyl_x(55, x1 - 5, x1 + 2))
        return p.cut(ring).cut(ring2)

    plates = []
    for xc, sgn in ((0.0, -1), (xr, 1)):
        x = xc + (-sgn) * half                     # inner face of the stack
        for k, t in enumerate(thick):
            x_next = x + sgn * t
            plates.append((plate(min(x, x_next), max(x, x_next)),
                           ("#30343a", "#454b53")[k % 2], 1.0))
            x = x_next

    def j_hook(x0):
        w = 30
        cradle = ring_sector_x(14, 26, 180, 360, x0 - w, x0 + w)
        lip = box(x0 - w, x0 + w, -26, -14, -1, 22)
        arm = box(x0 - w, x0 + w, 12, 34, -26, -4)
        back = box(x0 - w - 8, x0 + w + 8, 32, 45, -95, 45)
        return cradle.union(lip).union(arm).union(back)

    def post(x0):
        p = box(x0 - 37.5, x0 + 37.5, 45, 120, -430, 260).cut(
            box(x0 - 34.5, x0 + 34.5, 48, 117, -440, 270))
        for k in range(-7, 5):
            zc = 50.0 * k + 25
            if -95 < zc < 45:
                continue                           # behind the hook plate
            p = p.cut(cyl_y(8, 40, 50, x=x0, z=zc))
        return p

    parts = [(post(xa), BLUE, 1.0, 20.0), (post(xb), BLUE, 1.0, 20.0),
             (j_hook(xa), DARK, 1.0), (j_hook(xb), DARK, 1.0),
             (bar, STEEL, 1.0), (clips, SLATE, 1.0)] + plates
    save_cad(parts, "l13-ex1-barbell")

    def ann(ax):
        zd = 330
        line(ax, (xa, 0, 30), (xa, 0, zd + 22))
        line(ax, (xb, 0, 30), (xb, 0, zd + 22))
        line(ax, (xr, 0, 235), (xr, 0, zd + 22))
        dim(ax, (xa, 0, zd), (xb, 0, zd), (0, 0, 14), "1220 mm",
            ((xa + xb) / 2, 0, zd + 20))
        dim(ax, (xb, 0, zd), (xr, 0, zd), (0, 0, 14), "250 mm",
            ((xb + xr) / 2, 0, zd + 20))
        leader(ax, (xa + 20, -26, -20), (390, -26, -230), "hook A", va="top")
        leader(ax, (xb - 20, -26, -20), (1330, -26, -230), "hook B", ha="right",
               va="top")
        leader(ax, (-40, -100, 170), (-200, -200, 330), "plates", ha="right",
               va="bottom")
        return np.array([-320, -260, -460]), np.array([1980, 260, 400])

    render(parts, "l13-ex1-barbell", elev=16, azim=-66, annotate=ann,
           size=(9, 4.8), tol=0.8, max_edge=40.0)


# --------------------------------------------- L13 Example 2: steering
def steering():
    """Steering wheel on a hollow steering shaft, 22 mm outside and 16 mm
    inside diameter, 600 mm from the universal joint's center to the wheel's
    hub plane, inclined 25 degrees from horizontal. Built along a local x
    axis from the joint (x = 0) to the wheel (x = 600 mm), then turned."""
    lw = 600.0

    def turn(wp):
        return (wp.rotate((0, 0, 0), (0, 0, 1), 180)
                .rotate((0, 0, 0), (0, 1, 0), 25))

    c25, s25 = np.cos(np.radians(25)), np.sin(np.radians(25))

    def T(p):
        x, y, z = -p[0], -p[1], p[2]
        return np.array([x * c25 + z * s25, y, -x * s25 + z * c25])

    tube = cyl_x(11, 40, lw + 15).cut(cyl_x(8, 30, lw + 25))
    hub = cyl_x(32, lw - 20, lw + 10).cut(cyl_x(11, lw - 30, lw + 20))
    rim = cq.Workplane("XY").add(cq.Solid.makeTorus(
        183, 13, cq.Vector(lw - 5, 0, 0), cq.Vector(1, 0, 0)))
    spokes = None
    for ang in (0, 180, 270):                      # 3, 9 and 6 o'clock
        s = box(lw - 11, lw + 1, 26, 176, -17, 17).rotate((0, 0, 0), (1, 0, 0), ang)
        spokes = s if spokes is None else spokes.union(s)

    def yoke(sign):
        """Yoke with its ears at +-y, base and sleeve on the +x side for
        sign = +1 (or the -x side for sign = -1)."""
        y = (cyl_x(24, 13, 23).union(cyl_x(16, 23, 58)))
        for ys in (-1, 1):
            ear = box(0, 16, 17, 25, -12, 12).union(cyl_y(12, 17, 25))
            if ys < 0:
                ear = ear.mirror("XZ")
            y = y.union(ear)
        y = y.cut(cyl_y(5.2, -30, 30))
        if sign < 0:
            y = y.mirror("YZ")
        return y

    yoke_a = yoke(+1)
    cross = (cyl_y(5, -27, 27).union(cyl_z(5, -27, 27))
             .union(box(-7, 7, -7, 7, -7, 7)))
    yoke_b = yoke(-1).rotate((0, 0, 0), (1, 0, 0), 90)
    out = cyl_x(10, -125, -40)
    bend = -20
    cross = cross.rotate((0, 0, 0), (0, 1, 0), bend)
    yoke_b = yoke_b.rotate((0, 0, 0), (0, 1, 0), bend)
    out = out.rotate((0, 0, 0), (0, 1, 0), bend)
    parts = [
        (turn(tube), STEEL, 1.0),
        (turn(hub), SLATE, 1.0),
        (turn(spokes), SLATE, 1.0),
        (turn(rim), RUBBER, 1.0),
        (turn(yoke_a), GRAY, 1.0),
        (turn(cross), DARK, 1.0),
        (turn(yoke_b), GRAY, 1.0),
        (turn(out), STEEL, 1.0),
    ]
    save_cad(parts, "l13-ex2-steering")

    def ann(ax):
        zo = 78                                    # dimension offset, local z
        line(ax, T((0, 0, 32)), T((0, 0, zo + 14)))
        line(ax, T((lw, 0, 36)), T((lw, 0, zo + 14)))
        dim(ax, T((0, 0, zo)), T((lw, 0, zo)), T((0, 0, 9)) - T((0, 0, 0)),
            "600 mm", T((lw / 2, 0, zo + 18)), ha="left", va="bottom")
        leader(ax, T((lw - 5, 120, 140)), T((lw - 5, 260, 330)) + (0, 0, 0),
               "steering wheel", ha="right", va="bottom")
        leader(ax, T((260, 0, -11)), T((260, 0, -11)) + (40, -40, -215),
               "hollow shaft, 22 mm outside, 16 mm inside", ha="center",
               va="top")
        leader(ax, T((0, 0, 0)) + (30, -30, 10), T((0, 0, 0)) + (170, -60, 40),
               "universal joint", ha="left", va="center")
        return np.array([-800, -280, -260]), np.array([260, 280, 520])

    render(parts, "l13-ex2-steering", elev=20, azim=-120, annotate=ann,
           size=(8.4, 6.0), tol=0.5, max_edge=25.0)


MODELS = {"roller": roller, "jib": jib, "pump": pump, "gantry": gantry,
          "barbell": barbell, "steering": steering}

if __name__ == "__main__":
    for name in (sys.argv[1:] or MODELS):
        MODELS[name]()
