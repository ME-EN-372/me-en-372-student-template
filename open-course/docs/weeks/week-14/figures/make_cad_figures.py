"""Build the Week 14 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure), with the renderer of the Week 2 figures.
Labels use plain leader lines; arrows are forces. No sentences are drawn into
the images: captions live in the pages. Dimensions are in mm and match the
worked examples of L36 to L38.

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


# ------------------------------------------------- L36 Example 1, pushrod
def pushrod():
    """Lifter at the bottom, a 250 mm pushrod (8 mm OD, 6 mm ID) between ball
    centers at z = 30 and z = 280, a rocker arm on a pivot stud, and the valve
    stem with its spring under the other end of the rocker."""
    lifter = cyl((0, 0, -40), (0, 0, 30), 10).cut(sphere((0, 0, 30), 5.5))
    roller = cyl((0, -7, -46), (0, 7, -46), 9)
    rod = tube((0, 0, 30), (0, 0, 280), 4.0, 3.0)
    balls = sphere((0, 0, 30), 5).union(sphere((0, 0, 280), 5))
    rocker = box(-12, 92, -8, 8, 284, 300)
    stud = cyl((40, 0, 240), (40, 0, 300), 5).union(cyl((40, -9, 292), (40, 9, 292), 6))
    stem = cyl((80, 0, 140), (80, 0, 284), 3.5)
    retainer = cyl((80, 0, 250), (80, 0, 256), 12)
    spring = helix_spring((80, 0, 160), 11, 1.8, 9, 90)
    head = box(55, 105, -25, 25, 130, 160)
    parts = [(lifter, DARK, 1.0), (roller, MID, 1.0), (rod, STEEL, 1.0),
             (balls, STEEL, 1.0), (rocker, BLUE, 1.0), (stud, MID, 1.0),
             (stem, STEEL, 1.0), (retainer, MID, 1.0), (spring, DARK, 1.0),
             (head, "#9aa3ad", 1.0)]
    save_cad(parts, "l36-ex1-pushrod")

    def ann(ax):
        leader(ax, (0, 0, 160), (-90, 0, 180), "pushrod", ha="right")
        leader(ax, (0, 0, 0), (-90, 0, 10), "lifter", ha="right")
        leader(ax, (30, 0, 300), (-20, 0, 350), "rocker arm", ha="right")
        leader(ax, (91, 0, 200), (160, 0, 205), "valve spring")
        force(ax, (0, 0, 360), (0, 0, -62), "P", side="left")
        return np.array([-170, -30, -60]), np.array([230, 30, 370])

    render(parts, "l36-ex1-pushrod", elev=8, azim=-90, annotate=ann,
           size=(6.4, 6.4), max_edge=12)


# ------------------------------------------- L36 Example 2, ejector pin
def ejector():
    """Ejector plate (z 0 to 15) holding the heads of two 3 mm pins that run
    160 mm up to the core plate (z 135 to 175) and touch a molded cup."""
    plate = box(-70, 70, -35, 35, 0, 15)
    retainer = box(-70, 70, -35, 35, 15, 27)
    core = box(-70, 70, -35, 35, 135, 175)
    pins, heads = [], []
    for x in (-25, 25):
        core = core.cut(cyl((x, 0, 130), (x, 0, 180), 1.6))
        pins.append(cyl((x, 0, 15), (x, 0, 175), 1.5))
        heads.append(cyl((x, 0, 10), (x, 0, 15), 3.5))
    cup = cyl((0, 0, 175), (0, 0, 215), 45).cut(cyl((0, 0, 177), (0, 0, 216), 42))
    parts = [(plate, DARK, 1.0), (retainer, MID, 1.0), (core, "#9aa3ad", 1.0),
             (cup, "#d9a441", 1.0)] + [(p, STEEL, 1.0) for p in pins] + \
            [(h, STEEL, 1.0) for h in heads]
    save_cad(parts, "l36-ex2-ejector-pin")

    def ann(ax):
        leader(ax, (25, 0, 80), (110, 0, 90), "ejector pin, 3 mm")
        leader(ax, (60, 0, 8), (110, 0, 0), "ejector plate")
        leader(ax, (60, 0, 155), (110, 0, 160), "core plate")
        leader(ax, (35, 0, 210), (110, 0, 240), "molded part")
        force(ax, (-120, 0, 20), (0, 0, 60), "push")
        return np.array([-140, -40, -10]), np.array([260, 40, 260])

    render(parts, "l36-ex2-ejector-pin", elev=10, azim=-90, annotate=ann,
           size=(6.6, 5.2), max_edge=12)


# ----------------------------------------------- L37 Example 1, tie rod
def tie_rod():
    """A 16 mm tie rod, 350 mm between ball centers at x = 0 and x = 350,
    with the rack end on the left and the knuckle's steering arm on the right."""
    rod = cyl((0, 0, 0), (350, 0, 0), 8)
    inner = sphere((0, 0, 0), 14).union(cyl((-90, 0, 0), (-8, 0, 0), 13))
    boot = cyl((-60, 0, 0), (-20, 0, 0), 18)
    outer = sphere((350, 0, 0), 14).union(cyl((350, 0, -40), (350, 0, 18), 9))
    arm = box(330, 420, -18, 18, -60, -40)
    knuckle = cyl((420, 0, -160), (420, 0, 80), 30)
    parts = [(rod, STEEL, 1.0), (inner, DARK, 1.0), (boot, "#2b2b2b", 1.0),
             (outer, DARK, 1.0), (arm, MID, 1.0), (knuckle, "#9aa3ad", 1.0)]
    save_cad(parts, "l37-ex1-tie-rod")

    def ann(ax):
        leader(ax, (175, 0, 8), (175, 0, 90), "tie rod, 16 mm", ha="center",
               va="bottom")
        leader(ax, (-70, 0, -14), (-70, 0, -110), "rack end", ha="center",
               va="top")
        leader(ax, (350, 0, -14), (300, 0, -120), "ball joint", ha="center",
               va="top")
        leader(ax, (420, 0, 70), (470, 0, 110), "knuckle")
        return np.array([-110, -40, -170]), np.array([560, 40, 130])

    render(parts, "l37-ex1-tie-rod", elev=12, azim=-80, annotate=ann,
           size=(8, 3.8), max_edge=20)


# ------------------------------------------ L37 Example 2, bench brace
def square_tube_between(p0, p1, b, t, tab_side=1, e=20.0):
    """A square tube b x b, wall t, whose bolt holes (at p0 and p1) sit e off
    the tube's centerline, plus a welded flat tab at each end."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    L = float(np.linalg.norm(d))
    u = d / L
    nrm = np.array([-u[2], 0.0, u[0]]) * tab_side       # in the x-z plane
    off = -e * nrm                                       # tube centerline offset
    outer = box(0, L - 30, -b / 2, b / 2, -b / 2, b / 2)
    inner = box(-1, L - 29, -b / 2 + t, b / 2 - t, -b / 2 + t, b / 2 - t)
    tubev = outer.cut(inner).translate((15, 0, 0))
    tab0 = box(-15, 45, -b / 2, b / 2, b / 2, b / 2 + 6)
    tab1 = box(L - 45, L + 15, -b / 2, b / 2, b / 2, b / 2 + 6)
    shape = tubev.union(tab0).union(tab1).translate((0, 0, -e))
    ang = np.degrees(np.arctan2(u[2], u[0]))
    shape = shape.rotate((0, 0, 0), (0, 1, 0), -ang).translate(tuple(p0))
    return shape


def bench_brace():
    """Fold-down bench: wall rail at x = 0, a 600 mm deep top at z = 900,
    and two braces from wall brackets at z = 550 to brackets under the top,
    500 mm between bolts."""
    wall = box(-40, 0, -500, 500, 300, 1000)
    top = box(0, 600, -450, 450, 900, 930)
    hinge = cyl((5, -440, 905), (5, 440, 905), 8)
    parts = [(wall, "#d6d3d1", 1.0), (top, "#c8a26b", 1.0), (hinge, MID, 1.0)]
    for y in (-330, 330):
        p0 = np.array([30.0, y, 900 - 400])
        p1 = np.array([30.0 + 300, y, 900 - 0.0])
        p0[2] = 900 - 400
        # 500 mm between bolts: 300 across, 400 up
        brace = square_tube_between(p0, p1, 25, 2, e=20)
        lo = box(0, 50, y - 20, y + 20, 470, 530)
        hi = box(300, 360, y - 20, y + 20, 870, 900)
        bolt0 = cyl((p0[0], y - 25, p0[2]), (p0[0], y + 25, p0[2]), 4)
        bolt1 = cyl((p1[0], y - 25, p1[2]), (p1[0], y + 25, p1[2]), 4)
        parts += [(brace, BLUE, 1.0), (lo, DARK, 1.0), (hi, DARK, 1.0),
                  (bolt0, STEEL, 1.0), (bolt1, STEEL, 1.0)]
    save_cad(parts, "l37-ex2-bench-brace")

    def ann(ax):
        leader(ax, (200, -330, 700), (560, -330, 640), "brace, 25 mm square tube")
        leader(ax, (30, -350, 500), (380, -350, 420), "lower bolt")
        leader(ax, (500, 200, 930), (700, 200, 1030), "bench top")
        return np.array([-60, -520, 280]), np.array([980, 520, 1080])

    render(parts, "l37-ex2-bench-brace", elev=12, azim=-60, annotate=ann,
           size=(8, 5.6), max_edge=8)


# ------------------------------------------- L38 Example 1, cylinder rod
def cylinder():
    """Square flange bolted to a frame at x = 0; barrel to x = 230; a 25 mm rod
    out to the rod-end pin at x = 500, pinned in a clevis on a guided slide."""
    frame = box(-30, 0, -90, 90, -90, 90)
    flange = box(0, 20, -55, 55, -55, 55)
    barrel = cyl((20, 0, 0), (230, 0, 0), 38)
    gland = cyl((230, 0, 0), (250, 0, 0), 30)
    rod = cyl((250, 0, 0), (480, 0, 0), 12.5)
    clevis = box(470, 500, -16, 16, -18, 18).cut(box(482, 510, -7, 7, -30, 30))
    pin = cyl((500 - 12, -24, 0), (500 - 12, 24, 0), 6)
    slide = box(495, 600, -60, 60, -40, 40)
    rails = cyl((420, -75, -50), (720, -75, -50), 10).union(
        cyl((420, 75, -50), (720, 75, -50), 10))
    bolts = None
    for yy in (-42, 42):
        for zz in (-42, 42):
            b = cyl((20, yy, zz), (28, yy, zz), 6)
            bolts = b if bolts is None else bolts.union(b)
    parts = [(frame, "#9aa3ad", 1.0), (flange, DARK, 1.0), (bolts, STEEL, 1.0),
             (barrel, BLUE, 1.0), (gland, DARK, 1.0), (rod, STEEL, 1.0),
             (clevis, MID, 1.0), (pin, STEEL, 1.0), (slide, "#c8a26b", 1.0),
             (rails, MID, 1.0)]
    save_cad(parts, "l38-ex1-cylinder")

    def ann(ax):
        leader(ax, (10, 0, 55), (40, 0, 140), "flange, bolted", ha="center",
               va="bottom")
        leader(ax, (360, 0, 12), (360, 0, 120), "rod", ha="center", va="bottom")
        leader(ax, (600, 0, 40), (640, 0, 130), "guided slide", va="bottom")
        leader(ax, (488, -24, 0), (430, -24, -130), "rod-end pin", ha="center",
               va="top")
        return np.array([-170, -95, -160]), np.array([880, 95, 170])

    render(parts, "l38-ex1-cylinder", elev=14, azim=-72, annotate=ann,
           size=(8.4, 3.8), max_edge=20)


# --------------------------------------- L38 Example 2, toggle-press link
def toggle():
    """Base and column, a ram in a guide, a lever, and two 30 x 12 mm links in
    clevis forks; the lower link's pins are 450 mm apart (z = 160 to 610)."""
    base = box(-150, 150, -100, 100, 0, 30)
    column = box(-150, -110, -40, 40, 30, 900)
    arm = box(-150, 60, -40, 40, 860, 900)
    guide = box(-40, 40, -40, 40, 100, 140).cut(cyl((0, 0, 95), (0, 0, 145), 21))
    ram = cyl((0, 0, 40), (0, 0, 175), 20)
    fork_lo = box(-20, 20, -16, 16, 160, 190).cut(box(-21, 21, -7, 7, 150, 200))
    link_lo = box(-15, 15, -6, 6, 160, 610)
    link_up = box(-15, 15, -6, 6, 610, 860)
    pins = None
    for z in (160, 610, 860):
        p = cyl((0, -26, z), (0, 26, z), 6)
        pins = p if pins is None else pins.union(p)
    fork_mid = box(-25, 25, -16, 16, 590, 630).cut(box(-26, 26, -7, 7, 580, 640))
    lever = box(0, 420, -10, 10, 600, 620).rotate((0, 0, 610), (0, 1, 610), -20)
    work = box(-50, 50, -50, 50, 30, 40)
    parts = [(base, "#9aa3ad", 1.0), (column, "#9aa3ad", 1.0), (arm, "#9aa3ad", 1.0),
             (guide, DARK, 1.0), (ram, STEEL, 1.0), (fork_lo, MID, 1.0),
             (link_lo, BLUE, 1.0), (link_up, BLUE, 1.0), (fork_mid, MID, 1.0),
             (pins, STEEL, 1.0), (lever, DARK, 1.0), (work, "#d9a441", 1.0)]
    save_cad(parts, "l38-ex2-toggle-link")

    def ann(ax):
        leader(ax, (15, 0, 380), (120, 0, 380), "lower link, 30 x 12 mm")
        leader(ax, (20, 0, 175), (120, 0, 230), "clevis fork")
        leader(ax, (0, 0, 60), (120, 0, 60), "ram")
        leader(ax, (280, 0, 708), (330, 0, 820), "lever")
        return np.array([-160, -110, -10]), np.array([520, 110, 920])

    render(parts, "l38-ex2-toggle-link", elev=10, azim=-75, annotate=ann,
           size=(6.4, 6.8), max_edge=20)


if __name__ == "__main__":
    pushrod()
    ejector()
    tie_rod()
    bench_brace()
    cylinder()
    toggle()
