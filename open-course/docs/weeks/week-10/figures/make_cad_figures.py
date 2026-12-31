"""Build the Week 10 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure), with the renderer of the Week 2 figures.
Labels are short names on leader lines; arrows are loads. No sentences are
drawn into the images: captions live in the pages.

Run:  python make_cad_figures.py          (all figures)
      python make_cad_figures.py ladder   (one figure, by function name)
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
STEEL, DARK, PAINT = "#b8c0c8", "#4b5563", "#5b7fa6"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})


# ------------------------------------------------------------- helpers
def cyl_x(r, x0, x1, y=0.0, z=0.0):
    return (cq.Workplane("YZ").center(y, z).circle(r).extrude(x1 - x0)
            .translate((x0, 0, 0)))


def cyl_z(r, z0, z1, x=0.0, y=0.0):
    return (cq.Workplane("XY").center(x, y).circle(r).extrude(z1 - z0)
            .translate((0, 0, z0)))


def tube_x(ri, ro, x0, x1):
    return cyl_x(ro, x0, x1).cut(cyl_x(ri, x0 - 1, x1 + 1))


def tube_z(ri, ro, z0, z1, x=0.0, y=0.0):
    return cyl_z(ro, z0, z1, x, y).cut(cyl_z(ri, z0 - 1, z1 + 1, x, y))


def rod(p0, p1, r):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0
    s = cq.Solid.makeCylinder(r, float(np.linalg.norm(d)), cq.Vector(*p0),
                              cq.Vector(*(d / np.linalg.norm(d))))
    return cq.Workplane().add(s)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0).translate(
        ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))


def tri_mesh(wp, tol=0.6, max_edge=30.0):
    """Tessellate, then split long triangles so the painter's sort works."""
    verts, tris = wp.val().tessellate(tol, 0.25)
    v = np.array([[p.x, p.y, p.z] for p in verts])
    t = v[np.array(tris)]
    for _ in range(6):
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
    mask = (a < 245).any(axis=2)
    ys, xs = np.where(mask)
    box_ = (max(xs.min() - margin, 0), max(ys.min() - margin, 0),
            min(xs.max() + margin, a.shape[1]), min(ys.max() + margin, a.shape[0]))
    im.crop(box_).save(path)


def save_cad(parts, stem):
    asm = cq.Compound.makeCompound([p.val() for p, _c, _a in parts])
    cq.exporters.export(cq.Workplane().add(asm), str(HERE / f"{stem}.step"))
    cq.exporters.export(cq.Workplane().add(asm), str(HERE / f"{stem}.stl"),
                        tolerance=0.5, angularTolerance=0.3)


def render(parts, stem, elev, azim, light=(0.35, -0.55, 0.85), size=(9, 4.2),
           annotate=None, pad=0.02, tol=0.6, max_edge=30.0):
    tris, colors = [], []
    L = np.array(light) / np.linalg.norm(light)
    for wp, color, alpha in parts:
        t = tri_mesh(wp, tol, max_edge)
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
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
                          linewidths=0.15, zorder=1)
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
    print("wrote", stem)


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


def quarter_cut(wp, x0, x1, big=500):
    """Remove the quadrant y < 0, z > 0 between x0 and x1 (a cutaway)."""
    return wp.cut(box(x0, x1, -big, 0, 0, big))


# ------------------------------------------------- L26 Example 1: ladder
def ladder():
    """A section of an aluminum extension ladder: two C-channel rails 76 mm
    deep and 410 mm apart, with round rungs 32 mm across at 300 mm pitch."""
    def rail(xc, side):
        outer = box(xc - 12.5, xc + 12.5, -38, 38, 0, 1150)
        inner = box(xc - 10.5 + side * 2.5, xc + 12.5 + side * 2.5, -35, 35, -1, 1151)
        return outer.cut(inner)

    rails = rail(-217.5, -1).union(rail(217.5, 1))
    rungs = None
    for z in (125, 425, 725, 1025):
        r = cyl_x(16, -205, 205, z=z)
        rungs = r if rungs is None else rungs.union(r)
    parts = [(rails, "#c9ced6", 1.0), (rungs, "#9aa3ad", 1.0)]
    save_cad(parts, "l26-ex1-ladder")

    def ann(ax):
        force(ax, (0, 0, 640), (0, 0, -190), "climber's foot")
        leader(ax, (120, -10, 425), (330, -260, 300), "rung")
        leader(ax, (-217, -38, 900), (-420, -260, 980), "rail", ha="right")
        return np.array([-520, -300, -20]), np.array([560, 80, 1170])

    render(parts, "l26-ex1-ladder", elev=12, azim=-62, annotate=ann,
           size=(6.5, 6))


# ---------------------------------------------- L26 Example 2: sign arm
def sign_arm():
    """A street-sign arm: a 76 mm by 4 mm steel tube cantilevered 2.0 m from
    a 140 mm pole, clamped at its root, with a tie rod carrying the sign's
    weight. Wind on the sign bends the arm about the pole."""
    pole = tube_z(64, 70, 1600, 3300)
    arm = tube_x(34, 38, 60, 2100).translate((0, 0, 2900))
    clamp = box(55, 175, -55, 55, 2835, 2965).cut(cyl_z(70, 2800, 3000))
    clamp = clamp.cut(cyl_x(38, 50, 200, z=2900))
    tie = rod((0, 0, 3280), (1700, 0, 2935), 9)
    sign = box(900, 2050, -3, 3, 2050, 2830)
    hangers = box(1000, 1030, -6, 6, 2830, 2865).union(box(1920, 1950, -6, 6, 2830, 2865))
    parts = [(pole, DARK, 1.0), (arm, STEEL, 1.0), (clamp, "#6b7280", 1.0),
             (tie, "#6b7280", 1.0), (sign, "#2f7d4f", 1.0), (hangers, DARK, 1.0)]
    save_cad(parts, "l26-ex2-sign-arm")

    def ann(ax):
        force(ax, (2200, -700, 2300), (0, 450, 0), "gusting wind", side="right")
        leader(ax, (120, -40, 2890), (300, -420, 3260), "arm root, clamped")
        leader(ax, (900, 0, 3080), (1050, -300, 3420), "tie rod")
        leader(ax, (60, -70, 2000), (-250, -420, 1950), "pole", ha="right")
        return np.array([-500, -720, 1580]), np.array([2700, 120, 3480])

    render(parts, "l26-ex2-sign-arm", elev=16, azim=-70, annotate=ann,
           size=(9, 5.2), max_edge=60)


# --------------------------------------------- L27 Example 1: propane tank
def propane():
    """A barbecue propane cylinder: 300 mm inside diameter, 2.5 mm wall,
    two drawn halves joined by one girth weld, a foot ring and a collar."""
    ro, hc = 152.5, 190.0          # outer radius; half length of the straight part

    def shell():
        pts = [(0, -hc - 95)]
        for k in range(1, 21):     # 2:1 elliptical head, bottom
            a = np.pi / 2 * k / 20
            pts.append((ro * np.sin(a), -hc - 95 * np.cos(a)))
        pts += [(ro, hc)]
        for k in range(1, 21):     # top head
            a = np.pi / 2 * k / 20
            pts.append((ro * np.cos(a), hc + 95 * np.sin(a)))
        return (cq.Workplane("XZ").polyline(pts).close()
                .revolve(360, (0, 0, 0), (0, 1, 0)))

    body = shell()
    weld = tube_z(ro - 1, ro + 2.5, -6, 6)
    foot = tube_z(126, 131, -hc - 175, -hc - 60)
    collar = tube_z(98, 103, hc + 70, hc + 200)
    for ang in (0, 180):
        collar = collar.cut(box(-40, 40, 60, 140, hc + 150, hc + 185)
                            .rotate((0, 0, 0), (0, 0, 1), ang))
    valve = cyl_z(16, hc + 90, hc + 150).union(cyl_z(28, hc + 150, hc + 165))
    parts = [(body, "#e8e8e3", 1.0), (weld, "#9aa3ad", 1.0), (foot, "#d9d9d2", 1.0),
             (collar, "#d9d9d2", 1.0), (valve, "#b08d57", 1.0)]
    save_cad(parts, "l27-ex1-propane")

    def ann(ax):
        leader(ax, (0, -ro - 2, 0), (-150, -420, -120), "girth weld", ha="right")
        leader(ax, (0, -ro, 120), (150, -420, 190), "wall 2.5 mm, 300 mm inside")
        leader(ax, (0, -100, hc + 190), (120, -420, hc + 300), "collar")
        leader(ax, (0, -128, -hc - 150), (120, -420, -hc - 210), "foot ring")
        return np.array([-420, -440, -hc - 230]), np.array([480, 170, hc + 330])

    render(parts, "l27-ex1-propane", elev=10, azim=-75, annotate=ann,
           size=(6.5, 6.5))


# ---------------------------------- L27 Example 2 and L28 Example 1: cylinders
def hydraulic(stem, ri, ro, length, rod_r, ext, labels):
    """A double-acting hydraulic cylinder with a quarter of the barrel cut
    away to show the wall: barrel ri to ro, cap end with a clevis, rod end
    with a gland, the piston and the rod."""
    barrel = quarter_cut(tube_x(ri, ro, 0, length), 0.18 * length, 0.82 * length)
    cap = cyl_x(ro + 4, -0.35 * ro, 0)
    clevis = (box(-1.35 * ro, -0.3 * ro, -0.55 * ro, 0.55 * ro, -0.5 * ro, 0.5 * ro)
              .cut(box(-1.4 * ro, -0.55 * ro, -0.25 * ro, 0.25 * ro, -ro, ro))
              .cut(rod((-1.0 * ro, -ro, 0), (-1.0 * ro, ro, 0), 0.2 * ro)))
    gland = tube_x(rod_r, ro + 4, length, length + 0.45 * ro)
    piston = cyl_x(ri, 0.40 * length, 0.40 * length + 0.6 * ri)
    piston_rod = cyl_x(rod_r, 0.40 * length, length + ext)
    eye = (cyl_x(1.6 * rod_r, length + ext, length + ext + 2.2 * rod_r)
           .cut(rod((length + ext + 1.1 * rod_r, -2 * rod_r, 0),
                    (length + ext + 1.1 * rod_r, 2 * rod_r, 0), 0.6 * rod_r)))
    parts = [(barrel, PAINT, 1.0), (cap, "#47648a", 1.0), (clevis, "#47648a", 1.0),
             (gland, "#47648a", 1.0), (piston, DARK, 1.0),
             (piston_rod, "#d7dce2", 1.0), (eye, "#9aa3ad", 1.0)]
    save_cad(parts, stem)
    xs = 0.62 * length

    def ann(ax):
        leader(ax, (xs, 0.94 * ri, 0.34 * ri), (xs + 0.05 * length, -2.6 * ro, 2.3 * ro),
               labels[0])
        leader(ax, (0.30 * length, -ro, -0.2 * ro), (0.34 * length, -2.6 * ro, -2.6 * ro),
               labels[1])
        leader(ax, (0.40 * length + 0.3 * ri, -0.6 * ri, 0.3 * ri),
               (0.36 * length, -2.6 * ro, 3.0 * ro), "piston", ha="right")
        return (np.array([-0.30 * length, -2.8 * ro, -2.8 * ro]),
                np.array([length + ext + 2.4 * rod_r, 1.2 * ro, 3.4 * ro]))

    render(parts, stem, elev=22, azim=-60, annotate=ann, size=(13, 5.6),
           max_edge=0.6 * ri)


def bucket_cylinder():
    hydraulic("l27-ex2-bucket-cylinder", 25, 35, 420, 15, 140,
              ("bore, 50 mm", "barrel, 70 mm outside"))


def boom_cylinder():
    hydraulic("l28-ex1-boom-cylinder", 40, 60, 700, 28, 220,
              ("bore, 80 mm", "barrel, 120 mm outside"))


# ---------------------------------------- L28 Example 2: deep-sea housing
def housing():
    """An aluminum instrument housing for 2000 m of seawater: a tube 120 mm
    inside and 150 mm outside, 400 mm long, closed by two end caps, with a
    quarter of the tube cut away."""
    tube = quarter_cut(tube_x(60, 75, 0, 400), 60, 340)
    cap1 = cyl_x(75, -30, 0).union(cyl_x(60, 0, 18))
    cap2 = cyl_x(75, 400, 430).union(cyl_x(60, 382, 400))
    port = cyl_x(22, 430, 455).union(cyl_x(14, 455, 480))
    window = cyl_x(40, -42, -30)
    parts = [(tube, "#c7ccd3", 1.0), (cap1, "#8d96a1", 1.0), (cap2, "#8d96a1", 1.0),
             (port, DARK, 1.0), (window, "#7fb3d5", 1.0)]
    save_cad(parts, "l28-ex2-housing")

    def ann(ax):
        for x in (90, 200, 310):
            ax.quiver(x, -175, 0, 0, 90, 0, color=FORCE, lw=1.8,
                      arrow_length_ratio=0.3, zorder=12)
            ax.quiver(x, 0, 175, 0, 0, -90, color=FORCE, lw=1.8,
                      arrow_length_ratio=0.3, zorder=12)
        ax.text(200, -190, 0, "seawater pressure  ", color=FORCE, ha="right",
                va="center", fontweight="bold", zorder=13)
        leader(ax, (200, -45, 45), (250, -230, 210), "bore, 120 mm")
        leader(ax, (415, -60, -40), (470, -230, -170), "end cap")
        return np.array([-60, -260, -110]), np.array([500, 90, 230])

    render(parts, "l28-ex2-housing", elev=22, azim=-58, annotate=ann,
           size=(8.5, 4.6), max_edge=25)


# ---------------------------- Homework 9, Problem 1: post-hole digger
def post_hole_digger():
    """A tractor-mounted post-hole digger: a boom from the three-point hitch,
    a right-angle gearbox, a driveshaft from the power take-off, and a 230 mm
    auger joined to the gearbox's output shaft by a shear bolt."""
    tube = cyl_z(38, 0, 1180)
    helix = cq.Wire.makeHelix(pitch=230, height=920, radius=76.5)
    flight = (cq.Workplane("XZ").center(76.5, 0).rect(77, 6)
              .sweep(cq.Workplane().add(helix), isFrenet=True)
              .translate((0, 0, 80)))
    point = cq.Workplane("XY").circle(38).workplane(offset=-90).circle(4).loft().translate((0, 0, 0))
    collar = cyl_z(48, 1100, 1180)
    shaft = cyl_z(26, 1180, 1260)
    bolt = rod((-70, 0, 1140), (70, 0, 1140), 8)
    head = rod((-80, 0, 1140), (-62, 0, 1140), 13)
    nut = rod((58, 0, 1140), (74, 0, 1140), 13)
    gearbox = (box(-110, 110, -110, 110, 1260, 1450)
               .union(cyl_x(60, -190, -110, z=1355)))
    boom = box(-1500, 60, -45, 45, 1450, 1540)
    post = box(-1560, -1470, -60, 60, 900, 1700)
    drive = (rod((-1480, 0, 1300), (-1290, 0, 1308), 22)
             .union(rod((-410, 0, 1346), (-190, 0, 1355), 22)))
    guard = rod((-1300, 0, 1308), (-400, 0, 1346), 36)
    parts = [(tube, STEEL, 1.0), (flight, "#d98c2b", 1.0), (point, DARK, 1.0),
             (collar, "#9aa3ad", 1.0), (shaft, DARK, 1.0), (bolt, "#b08d57", 1.0),
             (head, "#b08d57", 1.0), (nut, "#b08d57", 1.0), (gearbox, "#c0392b", 1.0),
             (boom, "#c0392b", 1.0), (post, "#7b241c", 1.0), (drive, DARK, 1.0),
             (guard, "#e0b33a", 1.0)]
    save_cad(parts, "hw9-p1-post-hole-digger")

    def ann(ax):
        leader(ax, (66, -20, 1140), (420, -500, 900), "shear bolt")
        leader(ax, (80, -110, 1400), (420, -500, 1650), "gearbox")
        leader(ax, (60, -100, 500), (420, -500, 400), "auger")
        leader(ax, (-850, -30, 1330), (-900, -500, 1000), "driveshaft", ha="right")
        return np.array([-1600, -520, -100]), np.array([800, 150, 1750])

    render(parts, "hw9-p1-post-hole-digger", elev=14, azim=-62, annotate=ann,
           size=(10, 6.4), max_edge=60, tol=0.6)


# --------------------------------- Homework 9, Problem 2: water tank
def water_tank():
    """A welded steel water tank 12 m across inside: five plate rings 2.5 m
    tall on a concrete ring foundation, a conical roof with a vent, an
    overflow pipe and a ladder. The wall is drawn 10 mm thick; the problem
    asks for the real thicknesses."""
    ri, t, h = 6000.0, 10.0, 2500.0
    parts, shown = [], []
    for k in range(5):
        col = "#c9ced6" if k % 2 == 0 else "#b3bac4"
        parts.append((tube_z(ri, ri + t, k * h, (k + 1) * h), col, 1.0))
        shown.append((cyl_z(ri + t, k * h, (k + 1) * h), col, 1.0))
    for k in range(1, 5):
        seam = (tube_z(ri + t, ri + t + 15, k * h - 20, k * h + 20), "#7d8590", 1.0)
        parts.append(seam)
        shown.append(seam)
    roof = (cq.Workplane("XY").circle(ri + 120).workplane(offset=1200).circle(350)
            .loft().translate((0, 0, 5 * h)))
    vent = cyl_z(300, 5 * h + 1200, 5 * h + 1500).union(cyl_z(500, 5 * h + 1500, 5 * h + 1560))
    found = tube_z(ri - 400, ri + 400, -600, 0)
    over = (rod((ri + t, 2200, 12000), (ri + 400, 2200, 12000), 80)
            .union(rod((ri + 400, 2200, 12080), (ri + 400, 2200, 300), 80)))
    lad = []
    for dx in (-250, 250):
        lad.append(rod((dx, -(ri + 350), 0), (dx, -(ri + 350), 5 * h + 200), 30))
    rungs = None
    for z in np.arange(600, 5 * h, 1200):
        r_ = rod((-250, -(ri + 350), z), (250, -(ri + 350), z), 22)
        rungs = r_ if rungs is None else rungs.union(r_)
    rest = [(roof, "#8e969f", 1.0), (vent, DARK, 1.0), (found, "#d9d5cc", 1.0),
            (over, "#5b6670", 1.0), (lad[0], "#5b6670", 1.0), (lad[1], "#5b6670", 1.0),
            (rungs, "#5b6670", 1.0)]
    save_cad(parts + rest, "hw9-p2-water-tank")

    def ann(ax):
        leader(ax, (-4300, -4300, 1250), (-9000, -9000, 1000), "ring 1", ha="right")
        leader(ax, (-4300, -4300, 11250), (-9000, -9000, 11300), "ring 5", ha="right")
        leader(ax, (0, 0, 5 * h + 1500), (-3000, -9000, 15800), "vented roof", ha="right")
        leader(ax, (ri + 400, 2200, 7000), (9000, -2000, 9500), "overflow")
        return np.array([-9500, -9500, -700]), np.array([9800, 6500, 16200])

    render(shown + rest, "hw9-p2-water-tank", elev=10, azim=-58, annotate=ann,
           size=(8, 7.2), max_edge=700, tol=25)


# ------------------------------ Homework 9, Problem 3: tie-rod cylinder
def tie_rod_cylinder():
    """An industrial tie-rod hydraulic cylinder: a barrel with a 100 mm bore
    and 120 mm outside between two square end caps 160 mm across, four
    16 mm tie rods at the corners, a piston and a 56 mm piston rod."""
    barrel = quarter_cut(tube_x(50, 60, 0, 400), 60, 340, big=200)
    cap = box(-45, 0, -80, 80, -80, 80)
    head = box(400, 445, -80, 80, -80, 80).cut(cyl_x(28.5, 390, 455))
    rods, nuts = None, None
    for y in (-62, 62):
        for z in (-62, 62):
            r_ = cyl_x(8, -66, 466, y=y, z=z)
            rods = r_ if rods is None else rods.union(r_)
            for x0, x1 in ((-60, -45), (445, 460)):
                n_ = cyl_x(13, x0, x1, y=y, z=z)
                nuts = n_ if nuts is None else nuts.union(n_)
    piston = cyl_x(50, 150, 200)
    prod = cyl_x(28, 200, 640)
    ports = cyl_z(11, 80, 100, x=-22).union(cyl_z(11, 80, 100, x=422))
    parts = [(barrel, PAINT, 1.0), (cap, "#47648a", 1.0), (head, "#47648a", 1.0),
             (rods, "#9aa3ad", 1.0), (nuts, DARK, 1.0), (piston, DARK, 1.0),
             (prod, "#d7dce2", 1.0), (ports, "#9aa3ad", 1.0)]
    save_cad(parts, "hw9-p3-tie-rod-cylinder")

    def ann(ax):
        leader(ax, (250, -10, 47), (330, -230, 250), "bore, 100 mm")
        leader(ax, (120, -60, -10), (20, -230, -230), "barrel, 120 mm outside", ha="right")
        leader(ax, (330, -62, -70), (500, -230, -230), "tie rod, one of four")
        leader(ax, (-20, -80, 40), (-60, -230, 200), "end cap", ha="right")
        return np.array([-520, -240, -240]), np.array([700, 90, 260])

    render(parts, "hw9-p3-tie-rod-cylinder", elev=22, azim=-60, annotate=ann,
           size=(12, 5.6), max_edge=12, tol=0.3)


# -------------------------------- Homework 9, Problem 4: tie bars
def tie_bars():
    """The clamping unit of a die-casting machine: stationary, moving and rear
    platens joined by four tie bars 120 mm across, each with an undercut
    100 mm across where its thread ends, outside the stationary platen."""
    fixed = box(0, 250, -700, 700, -700, 700)
    moving = box(1100, 1350, -650, 650, -650, 650)
    rear = box(2300, 2500, -700, 700, -700, 700)
    die = box(250, 675, -330, 330, -330, 330)
    die2 = box(675, 1100, -330, 330, -330, 330)
    ram = cyl_x(160, 1350, 2300)
    bars, nuts, grooves = None, None, None
    for y in (-520, 520):
        for z in (-520, 520):
            b_ = cyl_x(60, -5, 2500, y=y, z=z)
            g_ = cyl_x(50, -25, -5, y=y, z=z)
            n_ = cyl_x(95, -125, -25, y=y, z=z).union(cyl_x(95, 2500, 2600, y=y, z=z))
            bars = b_ if bars is None else bars.union(b_)
            grooves = g_ if grooves is None else grooves.union(g_)
            nuts = n_ if nuts is None else nuts.union(n_)
    parts = [(fixed, "#2f6f8f", 1.0), (moving, "#2f6f8f", 1.0), (rear, "#2f6f8f", 1.0),
             (die, "#b08d57", 1.0), (die2, "#9c7a49", 1.0), (ram, "#9aa3ad", 1.0),
             (bars, "#d7dce2", 1.0), (grooves, DARK, 1.0), (nuts, DARK, 1.0)]
    save_cad(parts, "hw9-p4-tie-bars")
    shown = parts[:6] + [(bars.cut(fixed).cut(moving).cut(rear), "#d7dce2", 1.0)] + parts[7:]

    def ann(ax):
        leader(ax, (-15, -520, -570), (-700, -1400, -1400), "undercut, 100 mm", ha="right")
        leader(ax, (1800, -520, -580), (1900, -1400, -1400), "tie bar, one of four")
        leader(ax, (125, -700, 500), (-500, -1400, 1500), "stationary platen", ha="right")
        leader(ax, (1225, -650, 550), (1700, -1400, 1500), "moving platen")
        leader(ax, (680, -330, -250), (700, -1400, -1000), "die")
        return np.array([-1900, -1450, -1500]), np.array([2650, 800, 1600])

    render(shown, "hw9-p4-tie-bars", elev=16, azim=-58, annotate=ann,
           size=(12, 6.2), max_edge=120, tol=2.0)


ALL = [ladder, sign_arm, propane, bucket_cylinder, boom_cylinder, housing,
       post_hole_digger, water_tank, tie_rod_cylinder, tie_bars]

if __name__ == "__main__":
    names = set(sys.argv[1:])
    for f in ALL:
        if not names or f.__name__ in names:
            f()
