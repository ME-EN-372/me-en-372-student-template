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


# ------------------------------------------- Homework 9, Problem 1: ramp
def ramp():
    """A folding motorcycle loading ramp: two aluminum C-channel rails, 2.0 m
    long, 300 mm apart, from the ground to a pickup's tailgate."""
    ang = np.degrees(np.arctan2(700, 1875))

    def rail(yc):
        r = box(0, 2000, yc - 20, yc + 20, 0, 60).cut(box(-1, 2001, yc - 17, yc + 17, 4, 61))
        return r.rotate((0, 0, 0), (0, 1, 0), -ang)

    rails = rail(-150).union(rail(150))
    cross = None
    for s in (150, 700, 1300, 1850):
        c = box(s - 15, s + 15, -150, 150, 0, 8).rotate((0, 0, 0), (0, 1, 0), -ang)
        cross = c if cross is None else cross.union(c)
    bed = box(1875, 2600, -700, 700, 0, 700)
    ground = box(-200, 1875, -500, 500, -12, 0)
    parts = [(ground, "#e6e3dc", 1.0), (bed, "#5d6470", 1.0),
             (rails, "#c9ced6", 1.0), (cross, "#9aa3ad", 1.0)]
    save_cad(parts[2:], "hw9-p1-ramp")
    mid = np.array([1000 * np.cos(np.radians(ang)), 0, 1000 * np.sin(np.radians(ang)) + 60])

    def ann(ax):
        force(ax, mid + np.array([0, -150, 330]), (0, 0, -290), "wheel load")
        leader(ax, mid + np.array([300, -170, 40]), mid + np.array([500, -650, -400]), "rail")
        leader(ax, (2000, -700, 690), (1700, -900, 1000), "pickup, tailgate end", ha="right")
        return np.array([-200, -900, -20]), np.array([2600, 700, 1050])

    render(parts, "hw9-p1-ramp", elev=18, azim=-62, annotate=ann, size=(9, 4.6),
           max_edge=80)


# ------------------------------------ Homework 9, Problem 2: extinguisher
def extinguisher():
    """A stored-pressure fire extinguisher: a welded steel shell 150 mm
    inside diameter with a domed bottom and top, a neck and a valve."""
    ro = 76.0
    pts = [(0, -40)]
    for k in range(1, 16):
        a = np.pi / 2 * k / 15
        pts.append((ro * np.sin(a), -40 * np.cos(a)))
    pts.append((ro, 380))
    for k in range(1, 16):
        a = np.pi / 2 * k / 15
        pts.append((ro * np.cos(a), 380 + 45 * np.sin(a)))
    shell = cq.Workplane("XZ").polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0))
    seam = box(-2, 2, -ro - 2, -ro + 1, 0, 380)
    neck = cyl_z(22, 420, 450)
    valve = box(-20, 20, -18, 45, 450, 505).union(cyl_z(9, 505, 520, y=0))
    lever = box(-14, 14, -10, 130, 512, 520)
    handle = box(-14, 14, -10, 110, 470, 478)
    gauge = cyl_x(14, 20, 30, y=10, z=480)
    foot = tube_z(70, 74, -70, -20)
    parts = [(shell, "#c0392b", 1.0), (seam, "#7b241c", 1.0), (neck, DARK, 1.0),
             (valve, "#9aa3ad", 1.0), (lever, "#6b7280", 1.0),
             (handle, "#6b7280", 1.0), (gauge, "#f4f6f7", 1.0), (foot, "#2c3e50", 1.0)]
    save_cad(parts, "hw9-p2-extinguisher")

    def ann(ax):
        leader(ax, (0, -ro, 200), (-120, -300, 140), "long seam weld", ha="right")
        leader(ax, (ro * 0.7, -ro * 0.7, 300), (150, -300, 330), "shell, 150 mm inside")
        return np.array([-330, -320, -80]), np.array([360, 140, 540])

    render(parts, "hw9-p2-extinguisher", elev=12, azim=-70, annotate=ann,
           size=(6, 6.4))


# --------------------------------------- Homework 9, Problem 3: common rail
def common_rail():
    """A diesel common rail: a forged tube 10 mm bore and 26 mm outside,
    300 mm long, with four injector outlets, an inlet, a pressure sensor at
    one end and a relief valve at the other."""
    tube = quarter_cut(tube_x(5, 13, 0, 300), 20, 60, big=60)
    body = tube
    for x in (45, 115, 185, 255):
        body = body.union(cyl_z(8, 0, 24, x=x).cut(cyl_z(2, -1, 30, x=x)))
    inlet = rod((150, 0, 0), (150, 0, -24), 8).cut(rod((150, 0, 1), (150, 0, -30), 2))
    sensor = cyl_x(10, -22, 0).union(cyl_x(7, -45, -22))
    relief = cyl_x(11, 300, 318).union(cyl_x(8, 318, 335))
    tabs = box(80, 100, -32, 32, -14, -8).union(box(200, 220, -32, 32, -14, -8))
    parts = [(body, "#9aa3ad", 1.0), (inlet, "#9aa3ad", 1.0), (sensor, "#2c3e50", 1.0),
             (relief, "#b08d57", 1.0), (tabs, "#6b7280", 1.0)]
    save_cad(parts, "hw9-p3-rail")

    def ann(ax):
        leader(ax, (40, -4, 4), (60, -90, 95), "bore, 10 mm")
        leader(ax, (230, -13, 0), (200, -90, -60), "rail, 26 mm outside", ha="right")
        leader(ax, (185, 0, 24), (235, -60, 95), "injector outlet")
        return np.array([-80, -110, -70]), np.array([360, 40, 110])

    render(parts, "hw9-p3-rail", elev=24, azim=-62, annotate=ann, size=(12, 5.4),
           max_edge=6, tol=0.15)


# --------------------------------------- Homework 9, Problem 4: hitch ball
def hitch_ball():
    """A trailer hitch: a square receiver bar, a ball mount and a 50 mm ball.
    The ball's neck is 25 mm across, 45 mm below the ball's center."""
    shank = box(-260, 0, -25, 25, -25, 25).cut(box(-270, 10, -21, 21, -21, 21))
    mount = box(-20, 150, -32, 32, 5, 25).union(box(-20, 0, -32, 32, -25, 25))
    collar = cyl_z(32, 25, 37, x=110)
    neck = cyl_z(12.5, 37, 52, x=110)
    ball = cq.Workplane("XY").sphere(25.4).translate((110, 0, 82))
    stud = cyl_z(12.5, -10, 5, x=110)
    nut = cyl_z(21, -30, -10, x=110)
    pin = rod((-200, -40, 0), (-200, 40, 0), 7)
    parts = [(shank, "#3d4450", 1.0), (mount, "#2f3640", 1.0), (collar, STEEL, 1.0),
             (neck, STEEL, 1.0), (ball, "#d7dce2", 1.0), (stud, STEEL, 1.0),
             (nut, "#9aa3ad", 1.0), (pin, "#9aa3ad", 1.0)]
    save_cad(parts, "hw9-p4-hitch-ball")

    def ann(ax):
        ax.quiver(140, 0, 82, 150, 0, 0, color=FORCE, lw=2.2,
                  arrow_length_ratio=0.22, zorder=12)
        ax.text(215, 0, 104, "pull", color=FORCE, ha="center", va="bottom",
                fontweight="bold", zorder=13)
        leader(ax, (110, -12.5, 40), (40, -160, 0), "neck, 25 mm", ha="right")
        leader(ax, (60, -32, 15), (20, -160, -60), "ball mount", ha="right")
        return np.array([-270, -170, -70]), np.array([400, 40, 120])

    render(parts, "hw9-p4-hitch-ball", elev=16, azim=-80, annotate=ann,
           size=(11.5, 5.6), max_edge=8, tol=0.2)


ALL = [ladder, sign_arm, propane, bucket_cylinder, boom_cylinder, housing,
       ramp, extinguisher, common_rail, hitch_ball]

if __name__ == "__main__":
    names = set(sys.argv[1:])
    for f in ALL:
        if not names or f.__name__ in names:
            f()
