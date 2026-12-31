"""Build the Week 9 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure), as in Week 2. Labels use plain leader lines;
arrows are forces or moments. No sentences are drawn into the images: the
captions live in the pages.

Run:  python make_cad_figures.py
"""
import math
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
STEEL, DARK, HOUSING, BLUE = "#b8c0c8", "#4b5563", "#6b7280", "#5b7fa6"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})


# ------------------------------------------------------------ geometry
def cyl_x(r, x0, x1, y=0.0, z=0.0):
    return (cq.Workplane("YZ").center(y, z).circle(r).extrude(x1 - x0)
            .translate((x0, 0, 0)))


def cyl_y(r, y0, y1, x=0.0, z=0.0):
    return (cq.Workplane("XZ").center(x, z).circle(r).extrude(-(y1 - y0))
            .translate((0, y0, 0)))


def cyl_z(r, z0, z1, x=0.0, y=0.0):
    return (cq.Workplane("XY").center(x, y).circle(r).extrude(z1 - z0)
            .translate((0, 0, z0)))


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0).translate(
        ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))


def fillet_up(xs, rs, rf, n=8):
    """Arc points for a fillet where radius rs (left) steps up at x = xs."""
    return [(xs - rf + rf * math.sin(p), rs + rf - rf * math.cos(p))
            for p in np.linspace(0, math.pi / 2, n)]


def fillet_down(xs, rs, rf, n=8):
    """Arc points for a fillet where the radius steps down to rs at x = xs."""
    return [(xs + rf - rf * math.sin(p), rs + rf - rf * math.cos(p))
            for p in np.linspace(math.pi / 2, 0, n)]


def revolved(profile):
    """Solid of revolution about the x axis from (x, r) points, left to right."""
    raw = [(profile[0][0], 0.0)] + list(profile) + [(profile[-1][0], 0.0)]
    pts = [raw[0]]
    for p in raw[1:]:
        if math.dist(p, pts[-1]) > 1e-6:
            pts.append(p)
    return (cq.Workplane("XY").polyline(pts).close()
            .revolve(360, (0, 0, 0), (1, 0, 0)))


def groove(shaft, x0, width, r_root, r_out):
    ring = cyl_x(r_out + 2, x0, x0 + width).cut(cyl_x(r_root, x0 - 1, x0 + width + 1))
    return shaft.cut(ring)


def keyseat(shaft, x0, x1, r, width, depth):
    """End-milled keyseat on top (+z) of a shaft of radius r."""
    slot = box(x0 + width / 2, x1 - width / 2, -width / 2, width / 2, r - depth, r + 5)
    slot = slot.union(cyl_z(width / 2, r - depth, r + 5, x=x0 + width / 2))
    slot = slot.union(cyl_z(width / 2, r - depth, r + 5, x=x1 - width / 2))
    return shaft.cut(slot)


def gear_x(r_out, r_root, teeth, x0, x1, bore):
    pts = []
    for k in range(teeth):
        t0 = 2 * math.pi * k / teeth
        for frac, r in ((0.0, r_root), (0.17, r_out), (0.33, r_out), (0.5, r_root)):
            t = t0 + frac * 2 * math.pi / teeth
            pts.append((r * math.cos(t), r * math.sin(t)))
    body = (cq.Workplane("YZ").polyline(pts).close().extrude(x1 - x0)
            .translate((x0, 0, 0)))
    return body.cut(cyl_x(bore, x0 - 1, x1 + 1))


def pillow(x0, r_shaft, h=None):
    h = h or 2.3 * r_shaft
    housing = cyl_x(r_shaft + 18, x0 - 16, x0 + 16)
    web = box(x0 - 16, x0 + 16, -(r_shaft + 18), r_shaft + 18, -h, 0)
    base = box(x0 - 16, x0 + 16, -(r_shaft + 50), r_shaft + 50, -h - 16, -h)
    return housing.union(web).union(base).cut(cyl_x(r_shaft, x0 - 30, x0 + 30))


# ------------------------------------------------------------ rendering
def tri_mesh(wp, tol=0.5, max_edge=25.0):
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
           annotate=None, pad=0.02, zoom=0.95):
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
    edges = colors.copy()
    edges[edges[:, 3] < 1, 3] = 0.0   # no edge lines on see-through parts
    fig = plt.figure(figsize=size, dpi=200)
    ax = fig.add_subplot(111, projection="3d")
    ax.computed_zorder = False
    ax.set_proj_type("ortho")
    pc = Poly3DCollection(tris, facecolors=colors, edgecolors=edges,
                          linewidths=0.15, zorder=1)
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
    fig.subplots_adjust(0, 0, 1, 1)
    fig.savefig(HERE / f"{stem}.png", facecolor="white")   # whole canvas, then crop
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


def torque_arrow(ax, x, r, text, start=200, sweep=250, ha="left"):
    th = np.radians(np.linspace(start, start + sweep, 40))
    ys, zs = r * np.cos(th), r * np.sin(th)
    ax.plot([x] * len(th), ys, zs, color=FORCE, lw=2.0, zorder=12)
    ax.quiver(x, ys[-2], zs[-2], 0, ys[-1] - ys[-2], zs[-1] - zs[-2], color=FORCE,
              lw=2.0, arrow_length_ratio=6, zorder=12)
    ax.text(x, ys[len(th) // 2] * 1.25, zs[len(th) // 2] * 1.25, text,
            color=FORCE, ha=ha, va="center", fontweight="bold", zorder=13)


# ---------------------------------------------------------- L23 Example 1
def mixer_pinion():
    """Pinion shaft of a portable concrete mixer. The pinion overhangs at the
    left end (x from -40 to 10), the 25 mm seat steps up to 32 mm at x = 60
    through a fillet, bearings at x = 85 and x = 235, a belt pulley at the
    right end."""
    prof = ([(-50, 12.5), (57.5, 12.5)] + fillet_up(60, 12.5, 2.5) +
            [(60, 16), (250, 16)] + fillet_down(250, 12.5, 1.0, 4) +
            [(320, 12.5)])
    shaft = revolved(prof)
    pinion = gear_x(38, 31, 15, -40, 10, 12.5)
    pulley = cyl_x(70, 268, 300).union(cyl_x(24, 262, 306)).cut(
        cyl_x(12.5, 250, 320))
    vgroove = (cq.Workplane("XY").polyline([(277, 71), (291, 71), (286, 58), (282, 58)])
               .close().revolve(360, (0, 0, 0), (1, 0, 0)))
    pulley = pulley.cut(vgroove)
    parts = [(pillow(85, 16), HOUSING, 1.0), (pillow(235, 16), HOUSING, 1.0),
             (shaft, STEEL, 1.0), (pinion, DARK, 1.0), (pulley, BLUE, 1.0)]
    save_cad(parts, "l23-ex1-mixer-pinion-shaft")

    def ann(ax):
        force(ax, (-15, 0, 150), (0, 0, -100), "F", side="left")
        leader(ax, (60, 0, 16), (130, -60, 125), "fillet, 25 mm side")
        leader(ax, (85, -40, -55), (85, -110, -150), "bearing", ha="center", va="top")
        leader(ax, (235, -40, -55), (235, -110, -150), "bearing", ha="center", va="top")
        leader(ax, (285, 0, -70), (330, -60, -150), "drive pulley", va="top")
        return np.array([-100, -120, -170]), np.array([460, 110, 180])

    render(parts, "l23-ex1-mixer-pinion-shaft", elev=16, azim=-70, annotate=ann,
           size=(9, 4.6), zoom=0.8)


# ---------------------------------------------------------- L23 Example 2
def stabilizer_bar():
    """A car's front stabilizer bar: a 22 mm round bar, straight across the
    car (x from -400 to 400), bent through 90 degrees at each end into an arm
    200 mm long (along y), with an end link at each arm tip. Rubber bushings
    clamp the bar to the body at x = +/-320."""
    r = 11.0
    center = cyl_x(r, -400, 400)

    def bend(sign):
        # quarter torus from (sign*400, 0) to (sign*450, 50)
        wp = cq.Workplane("YZ", origin=(sign * 400, 0, 0)).circle(r)
        return wp.revolve(90 * sign, (50, 0, 0), (50, 1, 0))

    def arm(sign):
        return cyl_y(r, 50, 250, x=sign * 450)

    def eye(sign):
        return cyl_z(18, -9, 9, x=sign * 450, y=250).cut(cyl_z(6, -12, 12, x=sign * 450, y=250))

    def link(sign):
        return cyl_z(6, -190, -9, x=sign * 450, y=250)

    def bushing(sign):
        rubber = cyl_x(20, sign * 320 - 22, sign * 320 + 22).cut(cyl_x(r, -500, 500))
        clamp = box(sign * 320 - 18, sign * 320 + 18, -32, 32, 20, 28).union(
            box(sign * 320 - 18, sign * 320 + 18, 22, 40, -28, 28))
        return rubber, clamp

    bar = center.union(bend(1)).union(bend(-1)).union(arm(1)).union(arm(-1))
    bar = bar.union(eye(1)).union(eye(-1))
    rb1, cl1 = bushing(1)
    rb2, cl2 = bushing(-1)
    parts = [(bar, "#374151", 1.0), (link(1), STEEL, 1.0), (link(-1), STEEL, 1.0),
             (rb1, "#1f2937", 1.0), (rb2, "#1f2937", 1.0),
             (cl1, HOUSING, 1.0), (cl2, HOUSING, 1.0)]
    save_cad(parts, "l23-ex2-stabilizer-bar")

    def ann(ax):
        force(ax, (450, 250, -260), (0, 0, 150), "F", side="right")
        force(ax, (-450, 250, 160), (0, 0, -150), "F", side="left")
        leader(ax, (320, 0, 20), (150, -150, 200), "bushing", ha="right")
        leader(ax, (450, 160, 11), (600, 160, 120), "arm")
        leader(ax, (-450, 250, -120), (-560, 300, -200), "end link", ha="right")
        return np.array([-760, -170, -290]), np.array([780, 330, 230])

    render(parts, "l23-ex2-stabilizer-bar", elev=24, azim=-62, annotate=ann,
           size=(9, 5.0))


# ---------------------------------------------------------- L24 Example 1
def reducer_shaft():
    """Intermediate shaft of a two-stage spur-gear reducer. Bearing journals
    at x = 0 and x = 300; the 30 mm gear seat (x from 20 to 95) carries the
    large gear on an end-milled keyseat; the shoulder at x = 110 steps up to
    36 mm through a 3 mm fillet; the pinion is cut on the 36 mm section."""
    prof = ([(-20, 15), (107, 15)] + fillet_up(110, 15, 3) +
            [(110, 18), (215, 18), (215, 15), (320, 15)])
    shaft = revolved(prof)
    shaft = keyseat(shaft, 28, 100, 15, 8, 4)
    gear = gear_x(80, 73, 40, 35, 80, 15).union(cyl_x(30, 30, 85).cut(cyl_x(15, 20, 95)))
    gear = gear.cut(box(30, 85, -4, 4, 10, 19))
    pinion = gear_x(30, 24, 14, 160, 205, 17.9)
    parts = [(pillow(0, 15), HOUSING, 1.0), (pillow(300, 15), HOUSING, 1.0),
             (shaft, STEEL, 1.0), (gear, BLUE, 1.0), (pinion, DARK, 1.0)]
    save_cad(parts, "l24-ex1-reducer-shaft")

    def ann(ax):
        leader(ax, (94, 0, 14), (125, -70, 140), "keyseat end", va="bottom")
        leader(ax, (110, 10, 16), (170, -40, 120), "shoulder fillet")
        leader(ax, (60, -60, 60), (30, -120, 130), "gear", ha="right")
        leader(ax, (182, -20, -28), (240, -80, -100), "pinion")
        leader(ax, (0, -40, -45), (0, -110, -120), "bearing", ha="center", va="top")
        leader(ax, (300, -40, -45), (300, -110, -120), "bearing", ha="center", va="top")
        return np.array([-60, -130, -135]), np.array([420, 100, 160])

    render(parts, "l24-ex1-reducer-shaft", elev=18, azim=-64, annotate=ann,
           size=(9, 4.8))


# ---------------------------------------------------------- L24 Example 2
def elevator_head_shaft():
    """Head shaft of a grain bucket elevator: bearings at x = 0 and x = 500,
    a chain sprocket keyed at mid-span (x = 250), the drive coupling at the
    right end. The chain strands hang straight down from the sprocket."""
    shaft = cyl_x(21, -40, 600)
    shaft = keyseat(shaft, 222, 278, 21, 12, 5)
    sprocket = gear_x(125, 114, 24, 235, 265, 21).union(
        cyl_x(40, 225, 275).cut(cyl_x(21, 200, 300)))
    sprocket = sprocket.cut(box(225, 275, -6, 6, 16, 26))
    chain_a = box(240, 260, 114, 126, -420, 0)
    chain_b = box(240, 260, -126, -114, -420, 0)
    buckets = [box(228, 272, 126, 186, z - 40, z) for z in (-120, -300)]
    coupling = cyl_x(45, 545, 600).cut(cyl_x(21, 540, 610))
    parts = [(pillow(0, 21), HOUSING, 1.0), (pillow(500, 21), HOUSING, 1.0),
             (shaft, STEEL, 1.0), (sprocket, DARK, 1.0),
             (chain_a, "#2b2b2b", 1.0), (chain_b, "#2b2b2b", 1.0),
             (coupling, BLUE, 1.0)] + [(b_, "#a0782f", 1.0) for b_ in buckets]
    save_cad(parts, "l24-ex2-elevator-head-shaft")

    def ann(ax):
        leader(ax, (250, 0, 125), (330, -80, 230), "sprocket on keyseat")
        leader(ax, (0, -50, -60), (0, -120, -170), "bearing", ha="center", va="top")
        leader(ax, (500, -50, -60), (500, -120, -170), "bearing", ha="center", va="top")
        leader(ax, (580, 0, 45), (630, -40, 140), "drive coupling")
        leader(ax, (250, 160, -280), (400, 260, -330), "buckets")
        return np.array([-80, -140, -440]), np.array([700, 280, 260])

    render(parts, "l24-ex2-elevator-head-shaft", elev=14, azim=-66, annotate=ann,
           size=(9, 5.4))


# ---------------------------------------------------------- L25 Example 1
def crane_trolley_axle():
    """Wheel axle of an overhead-crane trolley: a flanged wheel keyed on a
    rotating axle that runs in bearings in the two side plates of the
    trolley frame. The rail is under the wheel."""
    prof = ([(-120, 20), (-35, 20)] + fillet_up(-32, 20, 3) + [(-32, 25), (32, 25)] +
            fillet_down(32, 20, 3) + [(120, 20)])
    axle = revolved(prof)
    wheel = (cq.Workplane("XY")
             .polyline([(-30, 25), (30, 25), (30, 100), (24, 100), (24, 112),
                        (-24, 112), (-24, 100), (-30, 100)]).close()
             .revolve(360, (0, 0, 0), (1, 0, 0)))
    flange = cyl_x(122, -30, -22).cut(cyl_x(100, -40, 0))
    wheel = wheel.union(flange)
    plate_l = box(-95, -80, -90, 150, -60, 140).cut(cyl_x(36, -100, -70))
    plate_r = box(80, 95, -90, 150, -60, 140).cut(cyl_x(36, 70, 100))
    brg_l = cyl_x(36, -100, -76).cut(cyl_x(20, -110, -60))
    brg_r = cyl_x(36, 76, 100).cut(cyl_x(20, 60, 110))
    rail = box(-24, 24, -260, 260, -170, -112).union(box(-60, 60, -260, 260, -190, -170))
    parts = [(rail, "#7c6f64", 1.0), (axle, STEEL, 1.0), (wheel, DARK, 1.0),
             (plate_l, HOUSING, 0.35), (plate_r, HOUSING, 0.35),
             (brg_l, "#374151", 1.0), (brg_r, "#374151", 1.0)]
    save_cad(parts, "l25-ex1-crane-trolley-axle")

    def ann(ax):
        leader(ax, (-32, -18, -10), (-200, -120, -150), "fillet at the wheel seat", ha="right")
        leader(ax, (0, -60, 90), (-60, -200, 220), "wheel", ha="right")
        leader(ax, (88, -90, 120), (240, -200, 280), "frame side plate")
        leader(ax, (60, -200, -180), (200, -300, -240), "rail")
        leader(ax, (110, 0, 20), (240, 40, 60), "axle")
        return np.array([-480, -320, -260]), np.array([460, 160, 250])

    render(parts, "l25-ex1-crane-trolley-axle", elev=12, azim=-38, annotate=ann,
           size=(8.5, 5.2), zoom=0.85)


# ---------------------------------------------------------- L25 Example 2
def tractor_lower_link():
    """Lower link of a tractor's three-point hitch: a forged bar 40 mm by 28 mm
    with a ball-socket eye at each end, 700 mm between eye centers."""
    bar = box(0, 700, -14, 14, -20, 20)
    def eye(x):
        ring = cyl_y(42, -16, 16, x=x).cut(cyl_y(24, -20, 20, x=x))
        return ring
    neck_r = box(620, 660, -14, 14, -26, 26).edges("|Y").fillet(8)
    neck_l = box(40, 80, -14, 14, -26, 26).edges("|Y").fillet(8)
    link = bar.union(neck_l).union(neck_r).union(eye(0)).union(eye(700))
    ball = cq.Workplane("XY").sphere(23).translate((700, 0, 0)).cut(cyl_y(11, -40, 40, x=700))
    parts = [(link, "#7f1d1d", 1.0), (ball, STEEL, 1.0)]
    save_cad(parts, "l25-ex2-tractor-lower-link")

    def ann(ax):
        leader(ax, (640, 0, 26), (660, 0, 110), "fillet at the neck", ha="center", va="bottom")
        leader(ax, (0, 0, 42), (0, 0, 110), "front eye, to the tractor", ha="center", va="bottom")
        leader(ax, (742, 0, 0), (742, 0, -110), "rear eye, to the implement", ha="center", va="top")
        return np.array([-200, -80, -190]), np.array([950, 60, 170])

    render(parts, "l25-ex2-tractor-lower-link", elev=22, azim=-80, annotate=ann,
           size=(10, 4.0), zoom=0.9)


# ---------------------------------------------------------- Homework 8, P1
def breaker_bar():
    """Breaker bar: square-drive socket at x = 0, solid 16 mm shank along x for
    150 mm, a well-rounded shoulder where the shank steps into the drive head,
    then the handle at 90 degrees along -y for 300 mm to the grip."""
    prof = ([(-30, 13), (-8, 13)] + fillet_down(-8, 8, 3) + [(150, 8)])
    shank = revolved(prof)
    socket = cyl_x(17, -62, -26).cut(box(-70, -40, -7, 7, -7, 7))
    corner = cq.Workplane("XY").sphere(11).translate((150, 0, 0))
    handle = cyl_y(11, -300, 0, x=150)
    grip = cyl_y(15, -300, -200, x=150)
    parts = [(socket, DARK, 1.0), (shank, STEEL, 1.0), (corner, STEEL, 1.0),
             (handle, STEEL, 1.0), (grip, "#b91c1c", 1.0)]
    save_cad(parts, "hw8-p1-breaker-bar")

    def ann(ax):
        force(ax, (150, -260, 130), (0, 0, -110), "F")
        leader(ax, (-8, 0, 10), (-70, -40, 100), "shoulder", ha="right")
        z = 40
        ax.plot([-8, 150], [0, 0], [z, z], color=INK, lw=0.9, zorder=10)
        ax.text(70, 0, z + 8, "150 mm", color=INK, ha="center", va="bottom", zorder=11)
        x = 195
        ax.plot([x, x], [-260, 0], [0, 0], color=INK, lw=0.9, zorder=10)
        ax.text(x + 8, -130, 0, "300 mm", color=INK, ha="left", va="center", zorder=11)
        leader(ax, (125, 0, 8), (230, 90, 70), "solid shank, 16 mm", ha="left", va="bottom")
        return np.array([-260, -320, -100]), np.array([420, 160, 170])

    render(parts, "hw8-p1-breaker-bar", elev=30, azim=-50, annotate=ann,
           size=(7.5, 5.2), zoom=0.75)


# ---------------------------------------------------------- Homework 8, P2
def pump_shaft():
    """Shaft of a belt-driven centrifugal pump. The V-belt pulley is centered
    at x = 0 on the 20 mm end; the shoulder at x = 25 steps up to 24 mm
    through a 2 mm fillet; bearings A and B at x = 60 and x = 210; a
    retaining-ring groove at x = 250 on the 24 mm diameter; the impeller is
    centered at x = 290, 40 mm outboard of the groove."""
    prof = ([(-30, 10), (23, 10)] + fillet_up(25, 10, 2) + [(25, 12), (305, 12)])
    shaft = revolved(prof)
    shaft = groove(shaft, 249.4, 1.2, 11.1, 12)
    pulley = cyl_x(60, -18, 18).union(cyl_x(20, -22, 22)).cut(cyl_x(10, -40, 30))
    for xc in (-8, 8):
        vg = (cq.Workplane("XY").polyline([(xc - 6, 61), (xc + 6, 61),
                                           (xc + 2.5, 46), (xc - 2.5, 46)])
              .close().revolve(360, (0, 0, 0), (1, 0, 0)))
        pulley = pulley.cut(vg)
    back = cyl_x(65, 279, 283)
    front = cyl_x(65, 297, 301).cut(cyl_x(26, 290, 310))
    hub = cyl_x(20, 276, 303)
    imp = back.union(front).union(hub)
    for k in range(6):
        t = 2 * math.pi * k / 6
        vane = box(283, 297, -2, 2, 22, 63).rotate((0, 0, 0), (1, 0, 0), math.degrees(t))
        imp = imp.union(vane)
    imp = imp.cut(cyl_x(12, 270, 310))
    nut = cyl_x(15, 303, 313)
    parts = [(pillow(60, 12), HOUSING, 1.0), (pillow(210, 12), HOUSING, 1.0),
             (shaft, STEEL, 1.0), (pulley, BLUE, 1.0), (imp, "#a0782f", 1.0),
             (nut, DARK, 1.0)]
    save_cad(parts, "hw8-p2-pump-shaft")

    def ann(ax):
        force(ax, (0, 0, -70), (0, 0, -100), "belt pull", side="left")
        force(ax, (290, 0, -75), (0, 0, -100), "impeller force")
        leader(ax, (25, 0, 12), (105, -30, 132), "shoulder", va="bottom")
        leader(ax, (250, 0, 12), (205, -20, 200), "retaining-ring groove", ha="right",
               va="bottom")
        z = 85
        for x0, x1, txt in ((0, 25, "25 mm"), (250, 290, "40 mm")):
            ax.plot([x0, x1], [0, 0], [z, z], color=INK, lw=0.9, zorder=10)
            for xx in (x0, x1):
                ax.plot([xx, xx], [0, 0], [z - 8, z + 8], color=INK, lw=0.9, zorder=10)
            ax.text((x0 + x1) / 2, 0, z + 10, txt, color=INK, ha="center",
                    va="bottom", zorder=11)
        leader(ax, (135, 0, -11), (135, -40, -80), "24 mm", ha="center", va="top")
        leader(ax, (60, -40, -45), (60, -110, -160), "bearing A", ha="center", va="top")
        leader(ax, (210, -40, -45), (210, -110, -160), "bearing B", ha="center", va="top")
        leader(ax, (-10, -40, 40), (-60, -90, 110), "pulley", ha="right")
        leader(ax, (303, -40, -20), (360, -80, -20), "impeller")
        return np.array([-140, -130, -200]), np.array([430, 110, 215])

    render(parts, "hw8-p2-pump-shaft", elev=16, azim=-64, annotate=ann,
           size=(9.5, 5.0), zoom=0.85)


# ---------------------------------------------------------- Homework 8, P3
def compressor_shaft():
    """Crankshaft of a single-cylinder air compressor at its drive end. The
    flywheel pulley is centered at x = 0 on the pulley seat of diameter d
    (drawn at 25 mm); the shoulder fillet at x = 40 steps up to the 30 mm
    bearing seat; the drive-side main bearing is centered at x = 75; the
    crank webs and pin lie inboard of it, and the second main bearing is at
    x = 215."""
    prof = ([(-34, 12.5), (37, 12.5)] + fillet_up(40, 12.5, 3)
            + [(40, 15), (104, 15)])
    shaft = revolved(prof)
    web1 = box(104, 118, -24, 24, -32, 62)
    pin = cyl_x(15, 118, 148, z=40)
    web2 = box(148, 162, -24, 24, -32, 62)
    stub = cyl_x(15, 162, 240)
    crank = web1.union(pin).union(web2).union(stub)
    rod = (box(124, 142, -12, 12, 40, 150)
           .union(cyl_x(24, 124, 142, z=40)).cut(cyl_x(15, 110, 160, z=40)))
    rim = cyl_x(85, -20, 20).cut(cyl_x(70, -30, 30))
    disc = cyl_x(70, -5, 5)
    hub = cyl_x(24, -25, 25)
    pulley = rim.union(disc).union(hub).cut(cyl_x(12.5, -40, 40))
    for xc in (-9, 9):
        vg = (cq.Workplane("XY").polyline([(xc - 6, 86), (xc + 6, 86),
                                           (xc + 2.5, 72), (xc - 2.5, 72)])
              .close().revolve(360, (0, 0, 0), (1, 0, 0)))
        pulley = pulley.cut(vg)
    nut = cyl_x(17, -38, -27)
    parts = [(pillow(75, 15, h=100), HOUSING, 1.0), (pillow(215, 15, h=100), HOUSING, 1.0),
             (shaft, STEEL, 1.0), (crank, STEEL, 1.0), (rod, DARK, 1.0),
             (pulley, BLUE, 1.0), (nut, DARK, 1.0)]
    save_cad(parts, "hw8-p3-compressor-shaft")

    def ann(ax):
        force(ax, (0, 0, -95), (0, 0, -100), "radial force", side="left")
        z = 112
        ax.plot([0, 40], [0, 0], [z, z], color=INK, lw=0.9, zorder=10)
        for xx in (0, 40):
            ax.plot([xx, xx], [0, 0], [z - 8, z + 8], color=INK, lw=0.9, zorder=10)
        ax.text(20, 0, z + 10, "40 mm", color=INK, ha="center", va="bottom", zorder=11)
        leader(ax, (40, -10, 13), (135, -40, 170), "shoulder fillet", va="bottom")
        leader(ax, (75, -33, -60), (150, -110, -175), "drive-side bearing", va="top")
        leader(ax, (-10, -60, 50), (-70, -110, 120), "flywheel pulley", ha="right")
        leader(ax, (165, -24, 10), (270, -80, 80), "crank and rod")
        return np.array([-200, -130, -215]), np.array([330, 110, 215])

    render(parts, "hw8-p3-compressor-shaft", elev=16, azim=-64, annotate=ann,
           size=(9.5, 5.2), zoom=0.85)


if __name__ == "__main__":
    import sys
    names = sys.argv[1:] or ["mixer_pinion", "stabilizer_bar", "reducer_shaft",
                             "elevator_head_shaft", "crane_trolley_axle",
                             "tractor_lower_link", "breaker_bar", "pump_shaft",
                             "compressor_shaft"]
    for nm in names:
        globals()[nm]()
