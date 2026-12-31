"""Build the Week 8 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure). Cut-away views slice the same solids. Labels use plain leader lines; arrows are
forces. No sentences are drawn into the images: captions live in the pages.

Run:  python make_cad_figures.py
(CadQuery needs libGL and libX11; on a headless machine without them, extract
the libgl1, libglvnd0, libglx0 and libx11-6 packages and put their lib folder
on LD_LIBRARY_PATH.)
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
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})


def cyl_x(r, x0, x1):
    """Solid cylinder on the x axis from x0 to x1."""
    return cq.Workplane("YZ").circle(r).extrude(x1 - x0).translate((x0, 0, 0))


def cyl_y(r, y0, y1, x=0.0, z=0.0):
    """Solid cylinder parallel to y from y0 to y1, axis through (x, z)."""
    return (cq.Workplane("XZ").center(x, z).circle(r).extrude(-(y1 - y0))
            .translate((0, y0, 0)))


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
           annotate=None, pad=0.02):
    tris, colors = [], []
    L = np.array(light) / np.linalg.norm(light)
    for wp, color, alpha in parts:
        t = tri_mesh(wp)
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


STEEL, DARK, BLUE_GREY, RUBBER = "#b8c0c8", "#4b5563", "#5b7fa6", "#2b2b2b"
GAUGE, GROUND = "#c2410c", "#d6d3cd"


def revolve_x(profile):
    """Solid of revolution about the x axis from a closed (x, r) profile.
    Each entry is a point (x, r) or ("arc", (xm, rm), (xe, re)) for a
    three-point arc from the previous point through (xm, rm) to (xe, re)."""
    wp = cq.Workplane("XZ").moveTo(*profile[0])
    for item in profile[1:]:
        if item[0] == "arc":
            wp = wp.threePointArc(item[1], item[2])
        else:
            wp = wp.lineTo(*item)
    return wp.close().revolve(360, (0, 0, 0), (1, 0, 0))


def fillet_arc(x_face, r_small, rho, side):
    """Concave fillet of radius rho where a shoulder face at x_face meets a
    shaft of radius r_small; side = +1 if the small shaft runs toward +x.
    Returns the two profile entries from the face to the small shaft."""
    c = (x_face + side * rho, r_small + rho)
    s = 0.5 ** 0.5
    return [(x_face, r_small + rho),
            ("arc", (c[0] - side * rho * s, c[1] - rho * s), (x_face + side * rho, r_small))]


def half(wp, keep_y_positive=True):
    """Keep one side of the plane y = 0 (a cut-away along the axis)."""
    big = 5000
    cutter = box(-big, big, 0, big, -big, big) if keep_y_positive else \
        box(-big, big, -big, 0, -big, big)
    return wp.intersect(cutter)


def hexagon_z(across_flats, z0, z1, x, y):
    return (cq.Workplane("XY").center(x, y).polygon(6, across_flats / 0.866)
            .extrude(z1 - z0).translate((0, 0, z0)))


def cyl_z(r, z0, z1, x=0.0, y=0.0):
    return cq.Workplane("XY").center(x, y).circle(r).extrude(z1 - z0).translate((0, 0, z0))


# ------------------------------------------------------- Lecture 20, Ex. 1
def bracket():
    """Bent bracket bolted to a generator housing, carrying the air cleaner."""
    housing = box(-170, 170, -120, 0, -150, 120)
    flange = box(-30, 30, 0, 8, -50, 40)
    arm = box(-30, 30, 0, 210, 32, 40)
    bracket_ = flange.union(arm)
    bolts = cyl_y(9, 8, 16, x=0, z=-30).union(cyl_y(9, 8, 16, x=0, z=12))
    gauge = box(-6, 6, 22, 36, 40, 41.2)
    can = cyl_x(62, -110, 110).translate((0, 150, 104))
    lid = cyl_x(66, -118, -110).translate((0, 150, 104))
    band = cyl_x(65, -12, 12).cut(cyl_x(62, -14, 14)).translate((0, 150, 104))
    saddle = box(-12, 12, 120, 180, 40, 52)
    parts = [(housing, "#8b929c", 1.0), (bracket_, STEEL, 1.0), (bolts, "#374151", 1.0),
             (gauge, GAUGE, 1.0), (can, BLUE_GREY, 1.0), (lid, "#3f5f86", 1.0),
             (band, "#374151", 1.0), (saddle, STEEL, 1.0)]
    save_cad(parts, "l20-ex1-bracket")

    def ann(ax):
        leader(ax, (0, 29, 41.5), (0, 10, 250), "strain gauge", ha="center", va="bottom")
        leader(ax, (30, 100, 34), (30, 130, -90), "bracket", ha="center", va="top")
        leader(ax, (0, 205, 150), (0, 280, 230), "air cleaner", ha="left")
        leader(ax, (170, -60, -100), (170, -140, -190), "generator housing", ha="center", va="top")
        return np.array([-180, -160, -210]), np.array([180, 300, 270])

    render(parts, "l20-ex1-bracket", elev=18, azim=22, annotate=ann, size=(8, 5))


# ------------------------------------------------------- Lecture 20, Ex. 2
GAUGE_HALF = 92.0      # half of the 184 mm track gauge
SEAT_IN = 77.0         # inboard face of each wheel seat
SEAT_OUT = 107.0       # outboard face of each wheel seat


def wagon_axle_solid():
    """Axle: 20 mm body between the wheels, 30 mm wheel seats with a 1 mm
    fillet on their inboard side, 20 mm journals at the outboard bearings."""
    prof = [(-180, 0), (-180, 10), (-SEAT_OUT, 10), (-SEAT_OUT, 15), (-SEAT_IN, 15)]
    prof += fillet_arc(-SEAT_IN, 10, 1.0, +1)
    prof += [(SEAT_IN - 1, 10)]
    right = fillet_arc(SEAT_IN, 10, 1.0, -1)
    prof += [("arc", right[1][1], right[0])]
    prof += [(SEAT_IN, 15), (SEAT_OUT, 15), (SEAT_OUT, 10), (180, 10), (180, 0)]
    return revolve_x(prof)


def wheel(x_out, x_in):
    side = 1 if x_in > x_out else -1
    lo, hi = min(x_out, x_in), max(x_out, x_in)
    tread = cyl_x(62.5, lo, hi)
    flange_x = (x_in - side * 6, x_in)
    flange = cyl_x(70, min(flange_x), max(flange_x))
    dish = cyl_x(50, lo + 8, hi - 8).cut(cyl_x(24, lo, hi))
    return tread.union(flange).cut(dish).cut(cyl_x(15, lo - 1, hi + 1))


def bearing_block(xc):
    body = box(xc - 15, xc + 15, -32, 32, -32, 28).union(box(xc - 15, xc + 15, -55, 55, 22, 32))
    return body.cut(cyl_x(10, xc - 20, xc + 20))


def wagon_axle():
    axle = wagon_axle_solid()
    wl = wheel(-SEAT_OUT, -SEAT_IN)
    wr = wheel(SEAT_OUT, SEAT_IN)
    rails = box(-GAUGE_HALF - 10, -GAUGE_HALF + 10, -220, 220, -62.5 - 32, -62.5).union(
        box(GAUGE_HALF - 10, GAUGE_HALF + 10, -220, 220, -62.5 - 32, -62.5))
    blocks = bearing_block(-152).union(bearing_block(152))
    parts = [(rails, DARK, 1.0), (axle, STEEL, 1.0), (wl, BLUE_GREY, 1.0),
             (wr, BLUE_GREY, 1.0), (blocks, "#6b7280", 1.0)]
    save_cad(parts, "l20-ex2-wagon-axle")

    def ann(ax):
        leader(ax, (0, -10, 0), (0, -120, -150), "axle, 20 mm body", ha="center", va="top")
        leader(ax, (152, -40, 30), (230, -80, 120), "bearing", ha="left")
        leader(ax, (-92, -40, 62), (-180, -80, 150), "wheel, 125 mm", ha="right")
        leader(ax, (92, -200, -80), (160, -240, -160), "rail", ha="left")
        return np.array([-260, -240, -180]), np.array([260, 220, 170])

    render(parts, "l20-ex2-wagon-axle", elev=16, azim=-62, annotate=ann, size=(8, 4.8))

    # Lecture 21, Example 2: the same axle and wheel cut along the axis near
    # the left wheel seat.
    window = box(-100, -62, -40, 40, 0, 40)
    axle_c = half(axle.intersect(window))
    wheel_c = half(wl.intersect(box(-100, -62, -80, 80, 0, 27)))
    cut_parts = [(axle_c, STEEL, 1.0), (wheel_c, BLUE_GREY, 1.0)]

    def ann2(ax):
        leader(ax, (-SEAT_IN + 0.3, -1, 10.3), (-68, -1, 20), "fillet, r = 1 mm", ha="left")
        leader(ax, (-92, -1, 7), (-104, -1, 7), "wheel seat, 30 mm", ha="right")
        leader(ax, (-66, -1, 5), (-66, -1, -5), "body, 20 mm", ha="center", va="top")
        leader(ax, (-86, -1, 21), (-96, -1, 33), "wheel hub", ha="center", va="bottom")
        return np.array([-128, -2, -10]), np.array([-52, 40, 38])

    render(cut_parts, "l21-ex2-wheel-seat", elev=0, azim=-90, annotate=ann2,
           size=(7, 4.6), light=(0.2, -0.9, 0.5))


# ------------------------------------------------------- Lecture 21, Ex. 1
def head_pulley():
    shaft = cyl_x(30, -560, 560)
    drum = cyl_x(250, -320, 320).cut(cyl_x(238, -330, 330))
    disks = cyl_x(238, -320, -305).union(cyl_x(238, 305, 320)).cut(cyl_x(30, -400, 400))
    hubs = cyl_x(70, -330, -295).union(cyl_x(70, 295, 330)).cut(cyl_x(30, -400, 400))

    def pillow(x0):
        housing = cyl_x(62, x0 - 32, x0 + 32)
        web = box(x0 - 32, x0 + 32, -62, 62, -150, 0)
        base = box(x0 - 32, x0 + 32, -150, 150, -180, -150)
        return housing.union(web).union(base).cut(cyl_x(30, x0 - 40, x0 + 40))

    belt_top = box(-290, 290, -260, 0, 250, 264)
    belt_bot = box(-290, 290, -260, 0, -264, -250)
    wrap = (cq.Workplane("YZ").circle(264).circle(250).extrude(580)
            .translate((-290, 0, 0)).intersect(box(-300, 300, 0, 300, -300, 300)))
    belt = belt_top.union(belt_bot).union(wrap)
    parts = [(pillow(-470), DARK, 1.0), (pillow(470), DARK, 1.0),
             (shaft, STEEL, 1.0), (drum, BLUE_GREY, 1.0), (disks, "#3f5f86", 1.0),
             (hubs, "#374151", 1.0), (belt, RUBBER, 1.0)]
    save_cad(parts, "l21-ex1-head-pulley")

    def ann(ax):
        leader(ax, (545, 0, 30), (780, -120, 170), "shaft, 60 mm", ha="right")
        leader(ax, (-470, 100, -160), (-600, 250, -330), "pillow block", ha="left")
        leader(ax, (0, 262, 100), (-60, 460, 400), "belt", ha="left")
        leader(ax, (322, 120, -150), (560, 0, -360), "end disk", ha="right")
        return np.array([-1000, -520, -400]), np.array([1100, 700, 430])

    render(parts, "l21-ex1-head-pulley", elev=16, azim=58, annotate=ann, size=(8, 5))


# ------------------------------------------------------- Lecture 22, Ex. 1
def leaf_spring():
    R0, t, w = 2600.0, 9.0, 60.0
    halves = [560, 450, 340, 230, 130]
    leaves = None
    for k, L in enumerate(halves):
        r_top, r_bot = R0 + t * k, R0 + t * (k + 1)
        th = np.arcsin(L / r_top)
        p = lambda r, a: (r * np.sin(a), R0 - r * np.cos(a))
        leaf = (cq.Workplane("XZ").moveTo(*p(r_top, -th))
                .threePointArc(p(r_top, 0), p(r_top, th))
                .lineTo(*p(r_bot, th))
                .threePointArc(p(r_bot, 0), p(r_bot, -th)).close()
                .extrude(w).translate((0, w / 2, 0)))
        leaves = leaf if leaves is None else leaves.union(leaf)
    th0 = np.arcsin(halves[0] / R0)
    ex, ez = R0 * np.sin(th0), R0 - R0 * np.cos(th0)
    eyes = None
    for s in (-1, 1):
        eye = cyl_y(22, -w / 2, w / 2, x=s * (ex + 14), z=ez + 12).cut(
            cyl_y(13, -w, w, x=s * (ex + 14), z=ez + 12))
        eyes = eye if eyes is None else eyes.union(eye)
    stack_bottom = -t * len(halves)
    seat = box(-70, 70, -45, 45, stack_bottom - 22, stack_bottom)
    axle = cyl_y(38, -130, 130, x=0, z=stack_bottom - 22 - 38)
    plate = box(-70, 70, -48, 48, 0, 14)
    ubolts = None
    for x in (-58, 58):
        for y in (-40, 40):
            rod = cyl_z(8, stack_bottom - 22 - 76 - 10, 30, x=x, y=y)
            ubolts = rod if ubolts is None else ubolts.union(rod)
        loop = box(x - 8, x + 8, -48, 48, stack_bottom - 22 - 76 - 18, stack_bottom - 22 - 76 - 2)
        ubolts = ubolts.union(loop)
    nuts = None
    for x in (-58, 58):
        for y in (-40, 40):
            n = hexagon_z(22, 14, 30, x, y)
            nuts = n if nuts is None else nuts.union(n)
    bolt = cyl_z(6, stack_bottom - 4, 26, 0, 0)
    parts = [(axle, DARK, 1.0), (seat, "#6b7280", 1.0), (leaves, BLUE_GREY, 1.0),
             (eyes, BLUE_GREY, 1.0), (plate, "#6b7280", 1.0), (ubolts, STEEL, 1.0),
             (nuts, "#374151", 1.0), (bolt, STEEL, 1.0)]
    save_cad(parts, "l22-ex1-leaf-spring")

    def ann(ax):
        leader(ax, (-300, -30, 18), (-300, -30, 150), "main leaf", ha="center", va="bottom")
        leader(ax, (-(ex + 14), 0, ez + 34), (-(ex + 14), 0, 150), "eye", ha="center", va="bottom")
        leader(ax, (58, -40, 20), (200, -40, 150), "U-bolt", ha="left")
        leader(ax, (0, -130, stack_bottom - 60), (160, -130, -190), "axle", ha="left")
        leader(ax, (230, -30, 5), (330, -30, -120), "leaves", ha="left")
        return np.array([-620, -140, -210]), np.array([620, 140, 200])

    render(parts, "l22-ex1-leaf-spring", elev=10, azim=-78, annotate=ann, size=(9, 3.6))


# ------------------------------------------------------- Lecture 22, Ex. 2
def pump_jack():
    ground = box(-2600, 3800, -900, 900, -60, 0).cut(cyl_z(260, -100, 10, 0, 0))
    skid = box(-600, 3400, -500, 500, 0, 150)
    post = box(1600, 1800, -300, 300, 150, 3600).union(box(1550, 1850, -320, 320, 3600, 3700))
    beam = box(-200, 4200, -120, 120, 3700, 3950)
    head = (cq.Workplane("XZ").moveTo(0, 2900)
            .threePointArc((-520, 3800), (0, 4700)).lineTo(250, 4700)
            .lineTo(250, 2900).close().extrude(240).translate((-250, 120, 0)))
    head = head.cut(box(-700, -40, -200, 200, 2800, 4800).cut(
        cq.Workplane("XZ").moveTo(0, 3000).threePointArc((-420, 3800), (0, 4600))
        .lineTo(300, 4600).lineTo(300, 3000).close().extrude(400).translate((-300, 200, 0))))
    bridle = cyl_z(9, 1500, 3800, -470, -60).union(cyl_z(9, 1500, 3800, -470, 60))
    carrier = box(-560, -380, -140, 140, 1440, 1500)
    rod = cyl_z(19, 300, 1500, -470, 0)
    gearbox = box(3300, 3900, -300, 300, 150, 900)
    crank = box(3550, 3650, 310, 380, 300, 1500)
    pitman = box(3580, 3640, 330, 380, 1450, 3720).union(box(3550, 4200, 120, 380, 3720, 3780))
    well_x = -470
    wellhead = cyl_z(90, 0, 160, well_x, 0).union(cyl_z(70, 160, 300, well_x, 0)).union(
        cyl_y(50, -260, 260, x=well_x, z=110))
    casing = half(cyl_z(160, -2200, 0, well_x, 0).cut(cyl_z(148, -2300, 10, well_x, 0)))
    tubing = half(cyl_z(37, -2200, 0, well_x, 0).cut(cyl_z(31, -2300, 10, well_x, 0)))
    string = cyl_z(11, -2200, 300, well_x, 0)
    couplings = cyl_z(23, -1300, -1200, well_x, 0).union(cyl_z(23, -400, -300, well_x, 0))
    ground = ground.translate((0, 0, 0)).cut(cyl_z(200, -100, 10, well_x, 0))
    parts = [(ground, GROUND, 1.0), (casing, DARK, 1.0), (tubing, "#6b7280", 1.0),
             (string, STEEL, 1.0), (couplings, STEEL, 1.0), (skid, "#6b7280", 1.0),
             (post, BLUE_GREY, 1.0), (beam, BLUE_GREY, 1.0), (head, "#3f5f86", 1.0),
             (bridle, RUBBER, 1.0), (carrier, "#374151", 1.0), (rod, STEEL, 1.0),
             (wellhead, "#374151", 1.0), (gearbox, DARK, 1.0), (crank, "#374151", 1.0),
             (pitman, "#374151", 1.0)]
    save_cad(parts, "l22-ex2-sucker-rod")

    def ann(ax):
        leader(ax, (2000, -120, 3950), (2300, -600, 4600), "walking beam", ha="left")
        leader(ax, (-520, 0, 3800), (-1300, -600, 4300), "horsehead", ha="right")
        leader(ax, (-470, -20, 900), (-1300, -600, 1300), "polished rod", ha="right")
        leader(ax, (-470, -30, -800), (-1300, -600, -900), "rod string in tubing", ha="right")
        leader(ax, (1700, -300, 2000), (2300, -700, 2300), "post", ha="left")
        return np.array([-2700, -900, -2300]), np.array([4300, 900, 4800])

    render(parts, "l22-ex2-sucker-rod", elev=12, azim=-70, annotate=ann, size=(8, 6.2))


# --------------------------------------------------------- Homework 7, P1
def feeder():
    base = cyl_z(210, 0, 90)
    feet = None
    for k in range(3):
        a = np.radians(30 + 120 * k)
        f = cyl_z(30, -20, 0, 170 * np.cos(a), 170 * np.sin(a))
        feet = f if feet is None else feet.union(f)
    springs, clamps = None, None
    for k in range(3):
        ang = 120 * k
        s = box(-15, 15, -2, 2, 0, 60).rotate((0, 0, 0), (0, 1, 0), 0)
        s = s.rotate((0, 0, 0), (1, 0, 0), 20).translate((0, 0, 0))
        s = s.translate((150, 0, 116)).rotate((0, 0, 0), (0, 0, 1), ang)
        lo = box(-25, 25, -14, 14, 90, 118).translate((150, 0, 0)).rotate((0, 0, 0), (0, 0, 1), ang)
        hi = box(-25, 25, -14, 14, 0, 26).translate((150, -60 * np.sin(np.radians(20)), 172)).rotate(
            (0, 0, 0), (0, 0, 1), ang)
        springs = s if springs is None else springs.union(s)
        clamps = lo.union(hi) if clamps is None else clamps.union(lo).union(hi)
    plate = cyl_z(200, 198, 214)
    bowl = cyl_z(230, 214, 360).cut(cyl_z(224, 222, 380))
    cone = cyl_z(110, 222, 262)
    helix = cq.Wire.makeHelix(pitch=48, height=120, radius=210)
    track = (cq.Workplane("XZ").center(210, 0).rect(28, 4)
             .sweep(cq.Workplane().add(helix), isFrenet=True).translate((0, 0, 228)))
    parts = [(feet, DARK, 1.0), (base, DARK, 1.0), (clamps, "#6b7280", 1.0),
             (springs, STEEL, 1.0), (plate, BLUE_GREY, 1.0),
             (half(bowl), BLUE_GREY, 1.0), (cone, BLUE_GREY, 1.0),
             (half(track), "#3f5f86", 1.0)]
    save_cad([(feet, 0, 0), (base, 0, 0), (clamps, 0, 0), (springs, 0, 0), (plate, 0, 0),
              (bowl, 0, 0), (cone, 0, 0), (track, 0, 0)], "hw7-p1-feeder")

    def ann(ax):
        leader(ax, (150, -10, 146), (330, -200, 120), "flat spring", ha="left")
        leader(ax, (-200, 100, 340), (-330, -250, 420), "bowl", ha="right")
        leader(ax, (-60, 200, 262), (-330, -250, 300), "track", ha="right")
        leader(ax, (-150, -120, 45), (-330, -250, 20), "base", ha="right")
        return np.array([-400, -260, -30]), np.array([400, 240, 440])

    render(parts, "hw7-p1-feeder", elev=16, azim=-80, annotate=ann, size=(8, 5.2))


# --------------------------------------------------------- Homework 7, P2
def screen():
    """Vibrating screen hung from an overhead frame by four rods."""
    tilt = 12.0
    c, s_ = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    lift = 900.0

    def place(wp):
        return wp.rotate((0, 0, 0), (0, 1, 0), tilt).translate((0, 0, lift))

    def placed_point(x, y, z):
        return (x * c + z * s_, y, -x * s_ + z * c + lift)

    sides = box(-800, 800, -412, -400, 0, 320).union(box(-800, 800, 400, 412, 0, 320))
    deck = box(-800, 800, -400, 400, 110, 118)
    for kx in range(-7, 8):
        deck = deck.cut(box(kx * 100 - 30, kx * 100 + 30, -360, 360, 100, 130))
    rear = box(-812, -800, -412, 412, 0, 320)
    cross = box(-60, 60, -400, 400, 320, 360)
    exciter = cyl_y(90, -330, 330, x=0, z=450).union(box(-70, 70, -250, 250, 360, 400))
    lugs = None
    for x in (-700, 700):
        for y in (-1, 1):
            lug = box(x - 40, x + 40, min(y * 412, y * 470), max(y * 412, y * 470), 240, 280)
            lugs = lug if lugs is None else lugs.union(lug)
    body = place(sides.union(rear).union(cross).union(lugs))
    deck = place(deck)
    exciter = place(exciter)
    top = 2000.0
    beams = box(-1000, 1000, -500, -400, top, top + 140).union(
        box(-1000, 1000, 400, 500, top, top + 140))
    for x in (-700, 700):
        for y in (-1, 1):
            hx, hy, _hz = placed_point(x, y * 441, 280)
            beams = beams.cut(cyl_z(12, top - 10, top + 150, hx, hy))
    posts = None
    for x in (-960, 960):
        for y in (-450, 450):
            post = box(x - 40, x + 40, y - 50, y + 50, 0, top)
            posts = post if posts is None else posts.union(post)
    rods, eyes, nuts = None, None, None
    for x in (-700, 700):
        for y in (-1, 1):
            px, py, pz = placed_point(x, y * 441, 280)
            rod = cyl_z(10, pz - 30, top + 140, px, py)
            eye = cyl_z(14, top + 140, top + 150, px, py).union(
                cyl_z(20, top + 150, top + 178, px, py))
            nut = hexagon_z(30, pz - 50, pz - 20, px, py)
            rods = rod if rods is None else rods.union(rod)
            eyes = eye if eyes is None else eyes.union(eye)
            nuts = nut if nuts is None else nuts.union(nut)
    parts = [(posts, DARK, 1.0), (beams, DARK, 1.0), (body, BLUE_GREY, 1.0),
             (deck, "#3f5f86", 1.0), (exciter, "#374151", 1.0),
             (rods, STEEL, 1.0), (eyes, STEEL, 1.0), (nuts, "#374151", 1.0)]
    save_cad(parts, "hw7-p2-screen")

    def ann(ax):
        px, py, pz = placed_point(700, -441, 280)
        leader(ax, (px, py, 1600), (1450, 500, 1500), "hanger rod", ha="left")
        leader(ax, (px, py, top + 170), (1450, 500, 2350), "head", ha="left")
        qx, qy, qz = placed_point(0, -330, 450)
        leader(ax, (qx, qy, qz), (-900, -800, 1900), "exciter", ha="right")
        rx, ry, rz = placed_point(-500, -406, 200)
        leader(ax, (rx, ry, rz), (-1300, -800, 700), "screen box", ha="right")
        leader(ax, (-960, -450, 400), (-1300, -800, 250), "frame", ha="right")
        return np.array([-1700, -800, 0]), np.array([2300, 700, 2300])

    render(parts, "hw7-p2-screen", elev=16, azim=-62, annotate=ann, size=(8, 6))


# --------------------------------------------------------- Homework 7, P3
def spindle():
    prof = [(-70, 0), (-70, 15)]
    prof += fillet_arc(0, 12.5, 2.5, +1)
    prof += [(118, 12.5), (118, 0)]
    shaft = revolve_x(prof)
    kingpin = cyl_z(26, -60, 60, -40, 0).cut(cyl_z(11, -70, 70, -40, 0))
    arm = box(-60, -20, 20, 150, 30, 50)
    knuckle = kingpin.union(arm)
    brg = cyl_x(26, 27.5, 42.5).union(cyl_x(26, 77.5, 92.5)).cut(cyl_x(12.5, 0, 120))
    hub = cyl_x(40, 18, 102).cut(cyl_x(26, 10, 110))
    rim = cyl_x(115, 0, 120).cut(cyl_x(108, -1, 121)).union(
        cyl_x(108, 54, 66).cut(cyl_x(40, 50, 70)))
    tire = revolve_x([(-12, 115), (-12, 150), ("arc", (60, 192), (132, 150)), (132, 115)])
    nut = cyl_x(20, 104, 116).cut(cyl_x(12.5, 100, 120))
    parts = [(half(knuckle), DARK, 1.0), (half(shaft), STEEL, 1.0),
             (half(brg), "#9ca3af", 1.0), (half(hub), BLUE_GREY, 1.0),
             (half(rim), "#3f5f86", 1.0), (half(tire), RUBBER, 1.0),
             (half(nut), "#374151", 1.0)]
    save_cad([(knuckle, 0, 0), (shaft, 0, 0), (brg, 0, 0), (hub, 0, 0), (rim, 0, 0),
              (tire, 0, 0), (nut, 0, 0)], "hw7-p3-spindle")

    def ann(ax):
        leader(ax, (2, 0, 13.5), (-30, 0, 90), "shoulder fillet", ha="right")
        leader(ax, (-40, 0, 55), (-80, 0, 140), "knuckle", ha="right")
        leader(ax, (35, -1, 22), (60, -1, -215), "bearings", ha="center", va="top")
        leader(ax, (85, -1, 22), (60, -1, -215), "", ha="center", va="top")
        leader(ax, (60, 0, 185), (160, 0, 215), "tire", ha="left")
        leader(ax, (100, 0, 6), (175, 0, 40), "spindle", ha="left")
        return np.array([-110, -1, -240]), np.array([200, 200, 230])

    render(parts, "hw7-p3-spindle", elev=6, azim=-90, annotate=ann, size=(7, 6),
           light=(0.25, -0.9, 0.45))


if __name__ == "__main__":
    import sys
    names = sys.argv[1:] or ["bracket", "wagon_axle", "head_pulley", "leaf_spring",
                             "pump_jack", "feeder", "screen", "spindle"]
    for n in names:
        globals()[n]()
