"""Build the Week 15 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure), with the renderer of the Week 2 figures.
Labels use plain leader lines; arrows are forces. No sentences are drawn into
the images: captions live in the pages. Dimensions are in mm and match the
worked examples of L39 and L40.

Run:  python make_cad_figures.py
(CadQuery needs libGL and libX11; on Ubuntu: sudo apt-get install -y libgl1 libx11-6.)
"""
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
STEEL, DARK, MID, BLUE = "#b8c0c8", "#4b5563", "#6b7280", "#5b7fa6"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})


# ------------------------------------------------------------ primitives
def wp(solid):
    return cq.Workplane("XY").add(solid)


def cyl(p0, p1, r):
    """Solid cylinder of radius r from point p0 to point p1."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    h = float(np.linalg.norm(d))
    return wp(cq.Solid.makeCylinder(r, h, cq.Vector(*p0), cq.Vector(*(d / h))))


def tube(p0, p1, ro, ri):
    return cyl(p0, p1, ro).cut(cyl(p0, p1, ri))


def sphere(c, r):
    return cq.Workplane("XY").sphere(r).translate(tuple(c))


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0).translate(
        ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))


def helix_spring(c, r_coil, r_wire, pitch, height):
    path = cq.Wire.makeHelix(pitch, height, r_coil)
    prof = cq.Workplane("XZ").center(r_coil, 0).circle(r_wire)
    return prof.sweep(cq.Workplane().add(path), isFrenet=True).translate(tuple(c))


# ------------------------------------------------------------ rendering
def tri_mesh(w, tol=0.4, max_edge=25.0):
    """Tessellate, then split long triangles so the painter's sort works."""
    verts, tris = w.val().tessellate(tol, 0.25)
    v = np.array([[p.x, p.y, p.z] for p in verts])
    t = v[np.array(tris)]
    for _ in range(7):
        e = np.max(np.linalg.norm(t - np.roll(t, 1, axis=1), axis=2), axis=1)
        big = e > max_edge
        if not big.any():
            break
        a, b, c = t[big, 0], t[big, 1], t[big, 2]
        ab, bc, ca = (a + b) / 2, (b + c) / 2, (c + a) / 2
        new = np.concatenate([np.stack(q, axis=1) for q in
                              ((a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca))])
        t = np.concatenate([t[~big], new])
    return t


def crop(path, margin=12):
    from PIL import Image
    im = Image.open(path).convert("RGB")
    a = np.asarray(im)
    ys, xs = np.where((a < 245).any(axis=2))
    im.crop((max(xs.min() - margin, 0), max(ys.min() - margin, 0),
             min(xs.max() + margin, a.shape[1]),
             min(ys.max() + margin, a.shape[0]))).save(path)


def save_cad(parts, stem):
    asm = cq.Compound.makeCompound([p.val() for p, _c, _a in parts])
    cq.exporters.export(cq.Workplane().add(asm), str(HERE / f"{stem}.step"))
    cq.exporters.export(cq.Workplane().add(asm), str(HERE / f"{stem}.stl"),
                        tolerance=0.3, angularTolerance=0.3)


def render(parts, stem, elev, azim, light=(0.35, -0.55, 0.85), size=(8, 5),
           annotate=None, max_edge=25.0):
    tris, colors = [], []
    L = np.array(light) / np.linalg.norm(light)
    for w, color, alpha in parts:
        t = tri_mesh(w, max_edge=max_edge)
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        shade = 0.38 + 0.62 * np.clip(n @ L, 0, 1)
        rgb = np.array(to_rgb(color))[None, :] * shade[:, None]
        tris.append(t)
        colors.append(np.hstack([rgb, np.full((len(t), 1), alpha)]))
    tris, colors = np.vstack(tris), np.vstack(colors)
    fig = plt.figure(figsize=size, dpi=200)
    ax = fig.add_subplot(111, projection="3d")
    ax.computed_zorder = False
    ax.set_proj_type("ortho")
    ax.add_collection3d(Poly3DCollection(tris, facecolors=colors,
                                         edgecolors=colors, linewidths=0.15,
                                         zorder=1))
    lo, hi = tris.reshape(-1, 3).min(0), tris.reshape(-1, 3).max(0)
    if annotate:
        extra = annotate(ax)
        if extra is not None:
            lo, hi = np.minimum(lo, extra[0]), np.maximum(hi, extra[1])
    ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.set_zlim(lo[2], hi[2])
    ax.set_box_aspect(hi - lo, zoom=0.95)
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    fig.subplots_adjust(0, 0, 1, 1)
    fig.savefig(HERE / f"{stem}.png", bbox_inches="tight", pad_inches=0.02,
                facecolor="white")
    plt.close(fig)
    crop(HERE / f"{stem}.png")
    print("wrote", stem)


def leader(ax, p_from, p_to, text, ha="left", va="center"):
    ax.plot(*zip(p_from, p_to), color=INK, lw=0.9, zorder=10)
    ax.text(*p_to, " " + text + " ", color=INK, ha=ha, va=va, zorder=11)


def force(ax, tail, vec, text, side="right"):
    ax.quiver(*tail, *vec, color=FORCE, lw=2.2, arrow_length_ratio=0.22, zorder=12)
    tip = np.array(tail) + 0.55 * np.array(vec)
    ax.text(*tip, ("  " + text) if side == "right" else (text + "  "),
            color=FORCE, ha="left" if side == "right" else "right",
            va="center", zorder=13, fontweight="bold")


# ------------------------------------------- L39 Example 1, hanger strap
def strap():
    """A 40 by 5 mm strap, 300 mm between its end bolts, with a 10 mm hole at
    mid-length, hanging a shelf frame from a ceiling joist."""
    bar = box(-20, 20, -2.5, 2.5, 0, 340)
    for z in (20, 320):
        bar = bar.cut(cyl((0, -5, z), (0, 5, z), 5.5))
    bar = bar.cut(cyl((0, -5, 170), (0, 5, 170), 5))
    joist = box(-60, 60, 2.5, 50, 300, 390)
    shelf = box(-160, 160, 2.5, 42, -20, 0).union(box(-160, 160, 2.5, 6, -20, 40))
    bolts = (cyl((0, -9, 320), (0, 56, 320), 5).union(cyl((0, -14, 320), (0, -9, 320), 8.5))
             .union(cyl((0, -9, 20), (0, 48, 20), 5)).union(cyl((0, -14, 20), (0, -9, 20), 8.5)))
    parts = [(joist, "#c8a97e", 1.0), (shelf, MID, 1.0), (bar, STEEL, 1.0), (bolts, DARK, 1.0)]
    save_cad(parts, "l39-ex1-hanger-strap")

    def ann(ax):
        leader(ax, (20, 0, 230), (90, 0, 245), "hanger strap")
        leader(ax, (4, -3, 170), (90, 0, 165), "10 mm hole")
        leader(ax, (-60, 0, 360), (-110, 0, 380), "joist", ha="right")
        leader(ax, (-120, 0, -10), (-170, 0, -45), "shelf frame", ha="right")
        force(ax, (0, -20, 470), (0, 0, 60), "F")
        force(ax, (0, -20, -80), (0, 0, -60), "F")
        return np.array([-260, -30, -160]), np.array([260, 60, 560])

    render(parts, "l39-ex1-hanger-strap", elev=12, azim=-80, annotate=ann, size=(6.4, 6.4), max_edge=12)


# -------------------------------------------- L39 Example 2, shelf bracket
def shelf_bracket():
    """L bracket 20 mm thick: back plate 12 by 72 mm on the wall, arm 12 mm deep
    along the top to 96 mm from the wall."""
    plate = box(0, 12, -10, 10, 0, 72)
    arm = box(12, 96, -10, 10, 60, 72)
    bracket = plate.union(arm)
    wall = box(-30, 0, -60, 60, -20, 110)
    parts = [(wall, "#d9d4c7", 1.0), (bracket, STEEL, 1.0)]
    save_cad(parts, "l39-ex2-shelf-bracket")

    def ann(ax):
        leader(ax, (6, -10, 20), (40, -10, 8), "back plate")
        leader(ax, (12.5, -10, 59.5), (40, -10, 34), "sharp inside corner")
        leader(ax, (75, -10, 61), (100, -10, 50), "arm")
        force(ax, (93, 0, 130), (0, 0, -55), "F")
        return np.array([-40, -70, -25]), np.array([150, 70, 140])

    render(parts, "l39-ex2-shelf-bracket", elev=10, azim=-78, annotate=ann, size=(6.4, 5.6), max_edge=8)


# ---------------------------------------------- L40 Example 1, closet rod
def hanger(x):
    hook = wp(cq.Solid.makeTorus(15, 1.6, cq.Vector(x, 0, 0), cq.Vector(1, 0, 0)))
    neck = cyl((x, 0, -15), (x, 0, -60), 1.6)
    left = cyl((x, 0, -60), (x, -200, -175), 1.6)
    right = cyl((x, 0, -60), (x, 200, -175), 1.6)
    bottom = cyl((x, -200, -175), (x, 200, -175), 1.6)
    return hook.union(neck).union(left).union(right).union(bottom)


def closet_rod():
    """25 mm tube with a 1.2 mm wall in two flanged sockets, 1200 mm apart."""
    walls = box(-30, 0, -260, 260, -260, 140).union(box(1200, 1230, -260, 260, -260, 140))
    sockets = None
    for x0, sgn in ((0, 1), (1200, -1)):
        s = cyl((x0, 0, 0), (x0 + sgn * 4, 0, 0), 34).union(tube((x0, 0, 0), (x0 + sgn * 22, 0, 0), 15.5, 12.6))
        sockets = s if sockets is None else sockets.union(s)
    rod = tube((2, 0, 0), (1198, 0, 0), 12.5, 11.3)
    hangers = None
    for x in (260, 360, 460, 560, 660, 760, 860, 960):
        h = hanger(x)
        hangers = h if hangers is None else hangers.union(h)
    parts = [(walls, "#e4ded2", 1.0), (sockets, MID, 1.0), (rod, STEEL, 1.0), (hangers, DARK, 1.0)]
    save_cad(parts, "l40-ex1-closet-rod")

    def ann(ax):
        leader(ax, (150, 0, 12), (150, 0, 120), "closet rod", ha="center", va="bottom")
        leader(ax, (1190, 0, 30), (1100, 0, 120), "socket", ha="center", va="bottom")
        leader(ax, (560, 200, -175), (620, 0, -250), "coat hanger")
        return np.array([-40, -270, -290]), np.array([1240, 270, 160])

    render(parts, "l40-ex1-closet-rod", elev=12, azim=-62, annotate=ann, size=(8, 4.6), max_edge=20)


# --------------------------------------------- L40 Example 2, skate wheel
def ring(y0, y1, ro, ri):
    return tube((0, y0, 0), (0, y1, 0), ro, ri)


def bearing_608(yc):
    """608: 22 mm outside, 8 mm bore, 7 mm wide; seven balls on a 7.5 mm pitch radius."""
    outer = ring(yc - 3.5, yc + 3.5, 11, 9.3)
    inner = ring(yc - 3.5, yc + 3.5, 5.7, 4)
    balls = None
    for k in range(7):
        a = 2 * np.pi * k / 7 + 0.2
        b = sphere((7.5 * np.cos(a), yc, 7.5 * np.sin(a)), 1.95)
        balls = b if balls is None else balls.union(b)
    shields = ring(yc + 3.0, yc + 3.4, 9.3, 5.7).union(ring(yc - 3.4, yc - 3.0, 9.3, 5.7))
    return outer.union(inner).union(shields), balls


def skate_wheel():
    """80 mm wheel, 24 mm wide, on two 608 bearings, cut in half on the axle plane."""
    tire = ring(-12, 12, 40, 24)
    hub = ring(-12, 12, 24, 11).union(ring(-1.5, 1.5, 24, 6))
    spacer = ring(-4.6, 4.6, 6, 4.1).cut(ring(-1.6, 1.6, 6.5, 5.9))
    axle = cyl((0, -22, 0), (0, 22, 0), 4).union(cyl((0, -26, 0), (0, -22, 0), 7)).union(cyl((0, 22, 0), (0, 26, 0), 7))
    b1, balls1 = bearing_608(-8.5)
    b2, balls2 = bearing_608(8.5)
    cut = box(0, 50, -40, 40, -50, 50)
    whole = [(tire, "#e0a94a", 1.0), (hub, "#5b7fa6", 1.0), (b1.union(b2), STEEL, 1.0),
             (balls1.union(balls2), DARK, 1.0), (spacer, MID, 1.0), (axle, "#9aa3ad", 1.0)]
    save_cad(whole, "l40-ex2-skate-wheel")
    parts = [(p.cut(cut), c, a) for p, c, a in whole]

    def ann(ax):
        leader(ax, (0, -8.5, 9), (0, -45, 62), "608 bearing", ha="right", va="bottom")
        leader(ax, (0, 8.5, 9), (0, 45, 62), "608 bearing", ha="left", va="bottom")
        leader(ax, (0, 0, 5.2), (0, 6, 52), "spacer", va="bottom")
        leader(ax, (0, 24, 0), (0, 58, 0), "axle")
        leader(ax, (0, 10, -18), (0, 58, -22), "hub")
        leader(ax, (0, 6, -36), (0, 58, -48), "tire")
        return np.array([-50, -75, -50]), np.array([10, 80, 75])

    render(parts, "l40-ex2-skate-wheel", elev=12, azim=-18, annotate=ann, size=(6.4, 5.4), max_edge=4)


if __name__ == "__main__":
    strap()
    shelf_bracket()
    closet_rod()
    skate_wheel()
