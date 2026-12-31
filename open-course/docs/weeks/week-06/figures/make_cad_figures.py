"""Build the Week 6 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure). The solid and render helpers are the Week 5
ones (week-05/figures/make_cad_figures.py), with two additions: an arrow gets
a filled head turned to face the camera, and a curved arrow draws a torque.
Labels use plain leader lines; dimension lines carry end ticks. No sentences
are drawn into the images: captions live in the pages.

Models (stems): l14-ex1-mixer, l14-ex2-lathe, l15-ex1-shaft, l15-ex2-chuck,
l16-ex2-cylinder.

Run:  python3 make_cad_figures.py               (all five)
      python3 make_cad_figures.py lathe chuck   (only the named models)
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
CHROME, BRIGHT, BOWL = "#d5dbe1", "#e4e7eb", "#cdd3d9"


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


def ring_x(ro, ri, x0, x1):
    """Tube on the x axis, outside radius ro, inside radius ri."""
    return cyl_x(ro, x0, x1).cut(cyl_x(ri, x0 - 1, x1 + 1))


def ring_z(ro, ri, z0, z1):
    """Tube on the z axis, outside radius ro, inside radius ri."""
    return cyl_z(ro, z0, z1).cut(cyl_z(ri, z0 - 1, z1 + 1))


def cone_x(r0, r1, x0, x1):
    """Solid cone on the x axis: radius r0 at x0, r1 at x1 (x1 > x0)."""
    return cq.Workplane("XY").add(cq.Solid.makeCone(
        r0, r1, x1 - x0, pnt=cq.Vector(x0, 0, 0), dir=cq.Vector(1, 0, 0)))


def sphere(r, p):
    return cq.Workplane("XY").sphere(r).translate(tuple(p))


def turn_z(wp, deg):
    return wp.rotate((0, 0, 0), (0, 0, 1), deg)


def ball_bearing_z(r_bore, r_out, width, zc, n_balls):
    """Deep-groove ball bearing on the z axis, centered at z = zc: inner
    ring, outer ring and a ring of balls, the first ball on +x."""
    t = 0.28 * (r_out - r_bore)                    # ring wall
    rp, rb = (r_bore + r_out) / 2, 0.27 * (r_out - r_bore)
    z0, z1 = zc - width / 2, zc + width / 2
    b = ring_z(r_bore + t, r_bore, z0, z1).union(ring_z(r_out, r_out - t, z0, z1))
    for k in range(n_balls):
        a = 2 * np.pi * k / n_balls
        b = b.union(sphere(rb, (rp * np.cos(a), rp * np.sin(a), zc)))
    return b


def ball_bearing_x(r_bore, r_out, width, xc, n_balls):
    """The same bearing on the x axis, centered at x = xc; its first ball
    sits on -z, in the plane y = 0."""
    return ball_bearing_z(r_bore, r_out, width, 0.0, n_balls).rotate(
        (0, 0, 0), (0, 1, 0), 90).translate((xc, 0, 0))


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


def eye_vec(elev, azim):
    """Unit vector from the scene toward the camera."""
    e, a = np.radians(elev), np.radians(azim)
    return np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])


def screen_right(azim):
    a = np.radians(azim)
    return np.array([-np.sin(a), np.cos(a), 0.0])


def screen_up(elev, azim):
    return np.cross(eye_vec(elev, azim), screen_right(azim))


def on_screen(elev, azim):
    """Function giving the 3D point, level with the origin in depth, that
    is drawn s to the right of and u above the origin."""
    r, u = screen_right(azim), screen_up(elev, azim)
    return lambda s_, u_: s_ * r + u_ * u


def render(parts, stem, elev, azim, light=(0.35, -0.55, 0.85), size=(9, 4.2),
           annotate=None, pad=0.02, tol=0.6, max_edge=30.0, zoom=0.95):
    """Each part is (workplane, color, alpha) or (workplane, color, alpha,
    max_edge); a thin-walled part needs a smaller max_edge than the rest.
    Faces that point away from the camera are dropped before the painter's
    sort, so the inside of a tube cannot be drawn over its outside. Nothing
    is clipped to the axes: the scene is drawn in a square in the middle of
    the canvas, `zoom` sets its scale, and anything that spills out of the
    square still lands on the canvas, which is then cropped to its content."""
    tris, colors = [], []
    L = np.array(light) / np.linalg.norm(light)
    eye = eye_vec(elev, azim)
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
    ax.set_box_aspect(hi - lo, zoom=zoom)
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    for a in list(ax.texts) + list(ax.lines) + list(ax.collections):
        a.set_clip_on(False)
    fig.subplots_adjust(0, 0, 1, 1)
    # mplot3d reports no usable extent for 3D text, so a "tight" save can cut
    # labels off: save the whole canvas and crop the white margin instead.
    fig.savefig(HERE / f"{stem}.png", facecolor="white")
    plt.close(fig)
    crop(HERE / f"{stem}.png", margin=int(12 + 200 * pad))
    print("wrote", stem, f"({len(tris)} triangles)")


def leader(ax, p_from, p_to, text, ha="left", va="center"):
    ax.plot(*zip(p_from, p_to), color=INK, lw=0.9, zorder=10)
    ax.text(*p_to, " " + text + " ", color=INK, ha=ha, va=va, zorder=11)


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


def head(ax, tip, d, size, eye, color=FORCE):
    """Filled arrowhead with its point at `tip`, pointing along d and turned
    to face the camera; `size` is its length as seen on the screen. Returns
    the middle of its base, where the arrow's line should stop."""
    tip = np.asarray(tip, float)
    d = np.asarray(d, float) / np.linalg.norm(d)
    dp = d - (d @ eye) * eye                       # d as seen on the screen
    base = tip - size * d / np.linalg.norm(dp)
    w = np.cross(d, eye)
    w *= 0.36 * size / np.linalg.norm(w)
    pc = Poly3DCollection([[tuple(tip), tuple(base + w), tuple(base - w)]],
                          facecolors=color, edgecolors=color, linewidths=0.6)
    pc.set_zorder(13)
    ax.add_collection3d(pc)
    return base


def force(ax, tail, vec, text, text_at, eye, size, ha="left", va="center"):
    """Force arrow from `tail` along `vec`, its label anchored at text_at."""
    tail = np.asarray(tail, float)
    base = head(ax, tail + np.asarray(vec, float), vec, size, eye)
    ax.plot(*zip(tail, base), color=FORCE, lw=2.2, zorder=12,
            solid_capstyle="butt")
    ax.text(*text_at, text, color=FORCE, ha=ha, va=va, zorder=13,
            fontweight="bold")


def torque(ax, c, u, v, r, a0, a1, eye, size, lw=2.0):
    """Curved torque arrow: the arc c + r (u cos t + v sin t) for t from a0
    to a1 degrees, with its head at a1."""
    c, u, v = (np.asarray(q, float) for q in (c, u, v))
    t = np.radians(np.linspace(a0, a1, 240))
    P = c + r * (np.outer(np.cos(t), u) + np.outer(np.sin(t), v))
    d = np.sign(a1 - a0) * (-np.sin(t[-1]) * u + np.cos(t[-1]) * v)
    base = head(ax, P[-1], d, size, eye)
    keep = np.linalg.norm(P - P[-1], axis=1) > 0.8 * np.linalg.norm(base - P[-1])
    P = P[keep]
    ax.plot(P[:, 0], P[:, 1], P[:, 2], color=FORCE, lw=lw, zorder=12)


# ------------------------------------------------- L14 Example 1: mixer
def mixer():
    """Vertical-shaft dough mixer. The solid shaft, 25 mm in diameter, runs
    in bearing B (z = 0) and bearing A (z = 150 mm) in one housing under the
    head, and hangs 600 mm below B to the center plane of a two-blade paddle
    (z = -600 mm) in an open bowl. A column at the back carries the head and
    the motor. The housing and the bowl are cut in half on the camera side
    to show the bearings and the paddle."""
    elev, azim = 22, -75
    eye, rt = eye_vec(elev, azim), screen_right(azim)
    zA, zB, zP = 150.0, 0.0, -600.0

    def S(s, z):
        """Point s to the right of the shaft axis, as seen, at height z."""
        return s * rt + np.array([0.0, 0.0, z])

    half = turn_z(box(0, 800, -800, 800, -800, 600), azim)   # camera side
    housing = (cyl_z(42, -30, 222).union(cyl_z(66, 222, 236))
               .cut(cyl_z(26, -22, 240)).cut(cyl_z(14, -40, 0)).cut(half))
    bearings = (ball_bearing_z(12.5, 26, 15, zA, 8)
                .union(ball_bearing_z(12.5, 26, 15, zB, 8)).cut(half))
    shaft = cyl_z(12.5, -635, 282)
    head_ = box(-72, 72, 0, 385, 236, 340).union(cyl_z(72, 236, 340))
    column = box(-62, 62, 235, 385, -720, 236)
    motor = cyl_z(64, 340, 502)
    for k in range(18):
        motor = motor.union(turn_z(box(58, 71, -2.5, 2.5, 350, 494), 20 * k + 5))
    motor = motor.union(turn_z(box(55, 96, -28, 28, 380, 448), -20))
    fan = cyl_z(71, 502, 530).union(cyl_z(28, 530, 538))
    base = box(-240, 240, -250, 400, -750, -720)
    bowl = (cq.Workplane("XZ").moveTo(0, -688).lineTo(177, -688)
            .threePointArc((208.8, -674.8), (222, -643)).lineTo(222, -335)
            .lineTo(216, -335).lineTo(216, -643)
            .threePointArc((204.6, -670.6), (177, -682)).lineTo(0, -682)
            .close().revolve(360, (0, 0, 0), (0, 1, 0)))
    bowl = (bowl.union(cq.Workplane("XY").add(cq.Solid.makeTorus(
        222, 6, cq.Vector(0, 0, -335), cq.Vector(0, 0, 1))))
            .union(ring_z(130, 112, -720, -687)).cut(half))   # rim and foot
    paddle = cyl_z(22, -648, -552)
    for ang in (65, 245):
        paddle = paddle.union(turn_z(box(18, 160, -4, 4, -635, -565), ang))
    parts = [
        (base, DARK, 1.0, 20.0),
        (column.union(head_), BLUE, 1.0, 40.0),
        (motor, DARK, 1.0),
        (fan, SLATE, 1.0),
        (housing, GRAY, 1.0, 12.0),
        (bearings, BRIGHT, 1.0, 6.0),
        (shaft, STEEL, 1.0, 20.0),
        (bowl, BOWL, 1.0, 15.0),
        (paddle, SLATE, 1.0, 14.0),
    ]
    save_cad(parts, "l14-ex1-mixer")

    def ann(ax):
        sd = -300.0                                # dimension line, as seen
        for z, s0 in ((zA, -48.0), (zB, -48.0), (zP, -80.0)):
            line(ax, S(s0, z), S(sd - 14, z))
        dim(ax, S(sd, zB), S(sd, zA), 9 * rt, "150 mm",
            S(sd - 16, (zA + zB) / 2), ha="right", va="center")
        dim(ax, S(sd, zP), S(sd, zB), 9 * rt, "600 mm",
            S(sd - 16, (zB + zP) / 2), ha="right", va="center")
        leader(ax, S(20, zA), S(240, zA + 20), "bearing A")
        leader(ax, S(20, zB), S(240, zB - 20), "bearing B")
        blade = 128 * np.array([np.cos(np.radians(65)), np.sin(np.radians(65)), 0])
        leader(ax, blade + (0, 0, -566), S(300, -440), "paddle")
        leader(ax, S(-219, -650), S(-320, -770), "bowl", ha="right", va="top")
        force(ax, S(24, zP), 400 * rt, "150 N", S(432, zP), eye, 30)
        torque(ax, (0, 0, -170), (1, 0, 0), (0, 1, 0), 64, 160, 400, eye, 26)
        ax.text(*S(-82, -170), "60 N m", color=FORCE, ha="right", va="center",
                zorder=13, fontweight="bold")
        pts = np.array([S(-470, -800), S(540, 550)])
        return pts.min(0), pts.max(0)

    render(parts, "l14-ex1-mixer", elev=elev, azim=azim, annotate=ann,
           size=(7.4, 8.6), tol=0.5, max_edge=40.0)


# ------------------------------------------------ L14 and L15: the lathe
def lathe_parts(xt, chuck):
    """Lathe set-up along x: bed, headstock with a center (or with a
    three-jaw chuck when `chuck`), tailstock center at x = 400 mm, and a
    carriage whose tool touches the front of the bar (the -y side) at
    x = xt. The bar, 25 mm in diameter, lies on the x axis and starts at
    x = 0 at the headstock center or at the jaw faces."""
    bed = box(-260, 660, -100, 100, -235, -175)
    feet = (box(-250, -150, -110, 110, -320, -235)
            .union(box(550, 650, -110, 110, -320, -235)))
    ways = box(-260, 660, -90, -62, -175, -160).union(
        box(-260, 660, 62, 90, -175, -160))
    headstock = box(-240, -95, -95, 95, -160, 105)
    parts = [(bed, GRAY, 1.0, 30.0), (feet, DARK, 1.0, 40.0),
             (ways, STEEL, 1.0, 30.0), (headstock, BLUE, 1.0, 30.0)]
    if chuck:
        body = cyl_x(45, -95, -82).union(cyl_x(85, -82, -32))
        jaws = None
        for k in range(3):
            j = box(-32, 0, -11, 11, 12.5, 40).union(box(-32, -15, -11, 11, 40, 70))
            j = j.rotate((0, 0, 0), (1, 0, 0), 120 * k)
            jaws = j if jaws is None else jaws.union(j)
        parts += [(body, SLATE, 1.0), (jaws, STEEL, 1.0)]
        bar = cyl_x(12.5, -30, 400)
    else:
        nose = cyl_x(45, -95, -70).union(cyl_x(72, -70, -55))
        center = cyl_x(9, -56, -30).union(cone_x(17.3, 0.6, -30, 0))
        parts += [(nose, SLATE, 1.0), (center, CHROME, 1.0)]
        bar = cyl_x(12.5, 0, 400)
    tail = (box(490, 615, -95, 95, -160, -145)
            .union(box(505, 600, -80, 80, -145, 45)))
    quill = cyl_x(24, 428, 505)
    t_center = cone_x(0.6, 14.4, 400, 425).union(cyl_x(9, 424, 430))
    wheel = (cq.Workplane("XY").add(cq.Solid.makeTorus(
        44, 5, cq.Vector(622, 0, 0), cq.Vector(1, 0, 0)))
             .union(cyl_x(13, 600, 630)))
    for k in range(3):
        wheel = wheel.union(box(619, 625, -4, 4, 10, 42).rotate(
            (0, 0, 0), (1, 0, 0), 120 * k + 30))
    saddle = box(xt - 80, xt + 80, -100, 100, -160, -132)
    cross = box(xt - 52, xt + 52, -104, -18, -132, -104)
    post = box(xt - 30, xt + 30, -100, -56, -104, 0).cut(   # slot for the tool
        box(xt - 10.5, xt + 10.5, -101, -55, -16, 1))
    screws = (cyl_z(6, 0, 10, x=xt - 20, y=-78)
              .union(cyl_z(6, 0, 10, x=xt + 20, y=-78)))
    tool = box(xt - 10, xt + 10, -132, -24, -16, 0).union(
        cq.Workplane("XY").polyline([(xt - 10, -24), (xt + 10, -24),
                                     (xt + 2, -14.5), (xt, -12.6),
                                     (xt - 2, -14.5)]).close()
        .extrude(16).translate((0, 0, -16)))
    parts += [
        (tail, BLUE, 1.0, 30.0),
        (quill, SLATE, 1.0),
        (t_center, CHROME, 1.0),
        (wheel, SLATE, 1.0),
        (saddle, SLATE, 1.0),
        (cross, GRAY, 1.0),
        (post, DARK, 1.0),
        (screws, SLATE, 1.0),
        (tool, PAINT, 1.0),
        (bar, CHROME, 1.0, 20.0),
    ]
    return parts


LATHE_VIEW = (18, -112)                            # elev, azim


def lathe_labels(ax, xt, chuck):
    """Dimensions, labels and the cutting force for both lathe figures; the
    second dimension runs from the tool to the tailstock center. Returns the
    3D box around every leader end and dimension line."""
    elev, azim = LATHE_VIEW
    eye, SU = eye_vec(elev, azim), on_screen(elev, azim)
    rt = screen_right(azim)
    z1, z2 = 125.0, 200.0                          # dimension lines
    line(ax, (0, 0, 74 if chuck else 22), (0, 0, z2 + 14))
    line(ax, (400, 0, 22), (400, 0, z2 + 14))
    line(ax, (xt, 0, 30), (xt, 0, z1 + 14))
    dim(ax, (0, 0, z2), (400, 0, z2), (0, 0, 9), "400 mm", (200, 0, z2 + 12))
    span = f"{400 - xt:.0f} mm"
    if 400 - xt < 150:                             # too short for its text
        dim(ax, (xt, 0, z1), (400, 0, z1), (0, 0, 9), span,
            np.add((xt, 0, z1), SU(-12, 0)), ha="right", va="center")
    else:
        dim(ax, (xt, 0, z1), (400, 0, z1), (0, 0, 9), span,
            ((xt + 400) / 2, 0, z1 + 12))
    ends = []
    if chuck:
        ends.append(SU(-95, 200))
        leader(ax, (-57, 0, 84), ends[-1], "chuck", ha="right", va="bottom")
        ends.append(SU(float(rt @ (xt, 0, 0)) + 125, -55))
        leader(ax, (xt + 10, -120, -6), ends[-1], "tool")
    else:
        ends.append(SU(-60, 200))
        leader(ax, (-14, 0, 8), ends[-1], "headstock center", ha="right",
               va="bottom")
        ends.append(SU(float(rt @ (xt, 0, 0)) - 128, -45))
        leader(ax, (xt - 4, -30, 0), ends[-1], "tool", ha="right")
    ends.append(SU(440, 210))
    leader(ax, (410, 0, 10), ends[-1], "tailstock center", va="bottom")
    tip = np.array((xt, 14 + 200, 0))
    if chuck:                                      # label above the tip
        f_at, f_ha, f_va = tip + SU(0, 10), "center", "bottom"
    else:                                          # label left of the tip
        f_at, f_ha, f_va = tip + SU(-12, 0), "right", "center"
    force(ax, (xt, 14, 0), tip - (xt, 14, 0), "300 N", f_at, eye, 24,
          ha=f_ha, va=f_va)
    pts = np.array(ends + [(0, 0, z2 + 40), (400, 0, z2 + 40), tip + SU(0, 40)])
    return pts.min(0), pts.max(0)


def lathe():
    """L14 Example 2: a bar between centers, the tool 100 mm from the
    tailstock center (x = 300 mm). The radial cutting force pushes the bar
    away from the tool, in +y."""
    parts = lathe_parts(300.0, chuck=False)
    save_cad(parts, "l14-ex2-lathe")
    render(parts, "l14-ex2-lathe", *LATHE_VIEW,
           annotate=lambda ax: lathe_labels(ax, 300.0, False),
           size=(10, 5.0), tol=0.5, max_edge=40.0)


def chuck():
    """L15 Example 2: the bar held in a three-jaw chuck and on the tailstock
    center, 400 mm from the jaw faces (x = 0) to the center; the tool at
    midspan (x = 200 mm)."""
    parts = lathe_parts(200.0, chuck=True)
    save_cad(parts, "l15-ex2-chuck")
    render(parts, "l15-ex2-chuck", *LATHE_VIEW,
           annotate=lambda ax: lathe_labels(ax, 200.0, True),
           size=(10, 5.0), tol=0.5, max_edge=40.0)


# ------------------------------------- L15 Example 1: shaft in a housing
def shaft_housing():
    """A solid shaft, 40 mm in diameter between its bearings, carried by two
    6206 ball bearings (30 x 62 x 16) 400 mm apart, at x = 0 and x = 400 mm,
    in one cast housing. Shaft shoulders (40 mm body to 30 mm seat) bear on
    the inboard faces of the inner rings and bolted covers on the outboard
    faces of the outer rings, so both bearings are located axially. The
    housing, covers and bearings are cut in half on the camera side (y < 0);
    the shaft is not cut."""
    elev, azim = 20, -66
    eye, SU = eye_vec(elev, azim), on_screen(elev, azim)
    w, rb, ro = 16.0, 15.0, 31.0                   # bearing width, bore radius, outside radius
    shaft = (cyl_x(20, w / 2, 400 - w / 2)          # 40 mm body
             .union(cyl_x(rb, -140, w / 2))         # left seat and drive end
             .union(cyl_x(rb, 400 - w / 2, 400 + w / 2)))
    half = box(-300, 700, -300, 0, -300, 300)
    housing = (cyl_x(54, 0, 400).union(cyl_x(62, -12, 24))
               .union(cyl_x(62, 376, 412)))
    for x0 in (-12.0, 352.0):                      # a foot under each boss
        housing = housing.union(box(x0, x0 + 60, -76, 76, -96, -80)).union(
            box(x0 + 4, x0 + 56, -20, 20, -80, -48))
    housing = (housing.cut(cyl_x(ro, -13, 24.5)).cut(cyl_x(ro, 375.5, 413))
               .cut(cyl_x(44, 24, 376)))
    for x0 in (-12.0, 352.0):
        for yb in (-56, 56):
            housing = housing.union(cyl_z(7, -80, -74, x=x0 + 30, y=yb))
    covers = (cyl_x(62, -24, -12).union(ring_x(ro, 25, -12.5, -w / 2))
              .cut(cyl_x(16, -30, 0))
              .union(cyl_x(62, 412, 424)).union(ring_x(ro, 25, 400 + w / 2, 412.5)))
    for k in range(4):
        a = np.radians(45 + 90 * k)
        yb, zb = 49 * np.cos(a), 49 * np.sin(a)
        covers = covers.union(cyl_x(5.5, -30, -24, y=yb, z=zb)).union(
            cyl_x(5.5, 424, 430, y=yb, z=zb))
    bearings = (ball_bearing_x(rb, ro, w, 0.0, 10)
                .union(ball_bearing_x(rb, ro, w, 400.0, 10)))
    parts = [
        (housing.cut(half), BLUE, 1.0, 20.0),
        (covers.cut(half), SLATE, 1.0, 12.0),
        (bearings.cut(half), BRIGHT, 1.0, 6.0),
        (shaft, STEEL, 1.0, 20.0),
    ]
    save_cad(parts, "l15-ex1-shaft")

    def ann(ax):
        zd = 175.0
        line(ax, (0, 0, 68), (0, 0, zd + 14))
        line(ax, (400, 0, 68), (400, 0, zd + 14))
        dim(ax, (0, 0, zd), (400, 0, zd), (0, 0, 9), "400 mm", (200, 0, zd + 12))
        leader(ax, (200, -8, 18.3), (200, 0, 100), "shaft, 40 mm",
               ha="center", va="bottom")
        bottom = np.array((200.0, 0.0, -150.0))
        for xb in (0.0, 400.0):
            line(ax, bottom, (xb, 0, -23), lw=0.9)
        ax.text(*(bottom + SU(0, -4)), "bearing, located axially", color=INK,
                ha="center", va="top", zorder=11)
        end_h = np.array((430.0, 0.0, -50.0)) + SU(90, -60)
        leader(ax, (392, 0, -66), end_h, "housing", va="top")
        pts = np.array([(-140, 0, zd + 40), (430, 0, zd + 40), bottom + SU(0, -40),
                        end_h + SU(110, 0)])
        return pts.min(0), pts.max(0)

    render(parts, "l15-ex1-shaft", elev=elev, azim=azim, annotate=ann,
           size=(10, 5.2), tol=0.4, max_edge=30.0)


# ----------------------------------------- L16 Example 2: hydraulic cylinder
def cylinder():
    """Double-acting hydraulic cylinder of an excavator arm. The barrel has
    an 80 mm bore and a 100 mm outside diameter and runs 600 mm from the cap
    (x = 0) to the gland (x = 600 mm); the piston rod is 45 mm in diameter.
    The barrel, cap, ports and gland are cut away in the quarter toward the
    camera (y < 0, z > 0); the piston and the rod are not cut."""
    elev, azim = 25, -80
    SU = on_screen(elev, azim)
    quarter = box(-40, 650, -90, 0, 0, 90)
    barrel = ring_x(50, 40, 0, 600).union(cyl_x(50, -30, 0))
    for xp in (40.0, 560.0):
        barrel = barrel.union(cyl_z(15, 38, 64, x=xp)).cut(cyl_z(6, 30, 70, x=xp))
    eye_c = (box(-100, -30, -22, 22, -30, 30).union(cyl_y(38, -22, 22, x=-100))
             .cut(cyl_y(20, -30, 30, x=-100)))
    bush = cyl_y(20, -24, 24, x=-100).cut(cyl_y(15, -30, 30, x=-100))
    piston = cyl_x(39.6, 230, 275)
    for x0 in (238.0, 260.0):
        piston = piston.cut(ring_x(40, 36.5, x0, x0 + 6))
    rod = cyl_x(22.5, 275, 885)
    gland = (cyl_x(39.6, 552, 600).union(cyl_x(56, 600, 630))
             .cut(cyl_x(22.8, 540, 640)))
    eye_r = (box(880, 930, -20, 20, -26, 26).union(cyl_y(36, -20, 20, x=930))
             .cut(cyl_y(20, -30, 30, x=930)))
    bush_r = cyl_y(20, -22, 22, x=930).cut(cyl_y(15, -30, 30, x=930))
    parts = [
        (barrel.cut(quarter).union(eye_c), PAINT, 1.0, 14.0),
        (bush, DARK, 1.0),
        (piston, SLATE, 1.0, 12.0),
        (rod, CHROME, 1.0, 20.0),
        (gland.cut(quarter), SLATE, 1.0, 10.0),
        (eye_r, PAINT, 1.0),
        (bush_r, DARK, 1.0),
    ]
    save_cad(parts, "l16-ex2-cylinder")

    def ann(ax):
        xd = -170.0
        line(ax, (-28, 0, 50), (xd - 12, 0, 50))
        line(ax, (-28, 0, -50), (xd - 12, 0, -50))
        dim(ax, (xd, 0, -50), (xd, 0, 50), (9, 0, 0), "100 mm",
            np.add((xd, 0, 0), SU(-10, 0)), ha="right", va="center")
        bore_end = np.add((150, 0, 40), SU(0, 95))
        leader(ax, (150, 0, 40), bore_end, "bore 80 mm", ha="center",
               va="bottom")
        ax.text(110, 0, -4, "p = 25 MPa", color=INK, ha="center", va="center",
                zorder=11)
        barrel_end = np.add((440, -50, -10), SU(40, -95))
        leader(ax, (440, -48, -14), barrel_end, "barrel", va="top")
        rod_end = np.add((770, -22, 0), SU(30, -85))
        leader(ax, (770, -21, -6), rod_end, "piston rod", va="top")
        pts = np.array([np.add((xd, 0, 0), SU(-120, 0)), bore_end + SU(0, 30),
                        barrel_end + SU(0, -25), rod_end + SU(110, -25),
                        (970, 0, 0)])
        return pts.min(0), pts.max(0)

    render(parts, "l16-ex2-cylinder", elev=elev, azim=azim, annotate=ann,
           size=(10, 4.0), tol=0.4, max_edge=30.0, zoom=1.45)


MODELS = {"mixer": mixer, "lathe": lathe, "shaft": shaft_housing,
          "chuck": chuck, "cylinder": cylinder}

if __name__ == "__main__":
    for name in (sys.argv[1:] or MODELS):
        MODELS[name]()
