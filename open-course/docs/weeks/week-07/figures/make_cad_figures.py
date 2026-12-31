"""Build the Week 7 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure). The solid and render helpers are the Week 5
ones (week-05/figures/make_cad_figures.py: back-face culling and longest-edge
triangle splitting); the camera-facing arrowheads and the curved torque
arrow are the Week 6 additions (week-06/figures/make_cad_figures.py).
Labels use plain leader lines; arrows are forces and torques; dimension
lines carry end ticks. No sentences are drawn into the images: captions
live in the pages.

Models (stems): l17-ex1-receiver, l17-ex2-torsion-bar, l18-ex1-coupling,
l18-ex2-press, l19-ex1-tie-bar, l19-ex2-winch.

Run:  python3 make_cad_figures.py                 (all six)
      python3 make_cad_figures.py press winch     (only the named models)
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
CHROME, BRIGHT, BRASS, DIAL = "#d5dbe1", "#e4e7eb", "#b08d57", "#f3f4f6"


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


def ring_x(ro, ri, x0, x1, y=0.0, z=0.0):
    """Tube parallel to x, outside radius ro, inside radius ri."""
    return cyl_x(ro, x0, x1, y, z).cut(cyl_x(ri, x0 - 1, x1 + 1, y, z))


def ring_z(ro, ri, z0, z1, x=0.0, y=0.0):
    """Tube parallel to z, outside radius ro, inside radius ri."""
    return cyl_z(ro, z0, z1, x, y).cut(cyl_z(ri, z0 - 1, z1 + 1, x, y))


def cone_x(r0, r1, x0, x1):
    """Solid cone on the x axis: radius r0 at x0, r1 at x1 (x1 > x0)."""
    return cq.Workplane("XY").add(cq.Solid.makeCone(
        r0, r1, x1 - x0, pnt=cq.Vector(x0, 0, 0), dir=cq.Vector(1, 0, 0)))


def sphere(r, p):
    return cq.Workplane("XY").sphere(r).translate(tuple(p))


def torus(R, r, c, n):
    """Torus of major radius R and minor radius r, centered at c, its axis
    along the vector n."""
    return cq.Workplane("XY").add(cq.Solid.makeTorus(R, r, cq.Vector(*c),
                                                     cq.Vector(*n)))


def hex_x(af, x0, x1, y=0.0, z=0.0):
    """Hexagonal prism (af across flats) parallel to x from x0 to x1."""
    return (cq.Workplane("YZ").polygon(6, af / np.cos(np.radians(30)))
            .extrude(x1 - x0).translate((x0, y, z)))


def hex_z(af, z0, z1, x=0.0, y=0.0):
    """Hexagonal prism (af across flats) parallel to z from z0 to z1."""
    return (cq.Workplane("XY").polygon(6, af / np.cos(np.radians(30)))
            .extrude(z1 - z0).translate((x, y, z0)))


def half_ellipsoid_x(a, r, x0, sign):
    """Solid half of an ellipsoid of revolution about the x axis: a flat face
    of radius r at x = x0 and a dome reaching a beyond it, on the +x side for
    sign = +1 or the -x side for sign = -1."""
    w = (cq.Workplane("XY").moveTo(0, 0).lineTo(a, 0)
         .ellipseArc(a, r, angle1=0, angle2=90, startAtCurrent=True)
         .close().revolve(360, (0, 0, 0), (1, 0, 0)))
    if sign < 0:
        w = w.mirror("YZ")
    return w.translate((x0, 0, 0))


def gear_x(n, m, x0, x1, y=0.0, z=0.0, phase=0.0, saw=False):
    """Spur gear (n teeth, module m) parallel to x from x0 to x1, its axis
    through (y, z): straight-sided teeth from the root circle to the tip
    circle. `phase` is the angle (degrees, from +y toward +z) at which the
    first tooth is centered. saw=True draws a ratchet's sawtooth instead."""
    rp = n * m / 2
    ra, rf = rp + m, rp - 1.25 * m
    p = 2 * np.pi / n
    pts = []
    for k in range(n):
        c = np.radians(phase) + k * p
        if saw:
            pts += [(rf * np.cos(c), rf * np.sin(c)),
                    (ra * np.cos(c + p), ra * np.sin(c + p))]
        else:
            for a, r in ((c - 0.31 * p, rf), (c - 0.16 * p, ra),
                         (c + 0.16 * p, ra), (c + 0.31 * p, rf)):
                pts.append((r * np.cos(a), r * np.sin(a)))
    return (cq.Workplane("YZ").polyline(pts).close().extrude(x1 - x0)
            .translate((x0, y, z)))


def ball_bearing_z(r_bore, r_out, width, zc, n_balls, x=0.0, y=0.0):
    """Deep-groove ball bearing on a vertical axis through (x, y), centered
    at z = zc: inner ring, outer ring and a ring of balls."""
    t = 0.28 * (r_out - r_bore)                    # ring wall
    rp, rb = (r_bore + r_out) / 2, 0.27 * (r_out - r_bore)
    z0, z1 = zc - width / 2, zc + width / 2
    b = ring_z(r_bore + t, r_bore, z0, z1).union(ring_z(r_out, r_out - t, z0, z1))
    for k in range(n_balls):
        a = 2 * np.pi * k / n_balls
        b = b.union(sphere(rb, (rp * np.cos(a), rp * np.sin(a), zc)))
    return b.translate((x, y, 0))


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


def shaded(parts, eye, L, tol, max_edge):
    """Front-facing triangles of the parts, with their flat-shaded colors."""
    tris, colors = [], []
    for part in parts:
        wp, color, alpha = part[:3]
        t = tri_mesh(wp, tol, part[3] if len(part) > 3 else max_edge)
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        front = n @ eye > -0.02
        t, n = t[front], n[front]
        shade = 0.38 + 0.62 * np.clip(n @ L, 0, 1)
        rgb = np.array(to_rgb(color))[None, :] * shade[:, None]
        tris.append(t)
        colors.append(np.hstack([rgb, np.full((len(t), 1), alpha)]))
    return np.vstack(tris), np.vstack(colors)


def screen_point(sx, sy, elev, azim, base=(0.0, 0.0, 0.0)):
    """The point that appears sx to the right of and sy above `base` on the
    screen (same depth), for placing a label in open space."""
    e, a = np.radians(elev), np.radians(azim)
    up = np.array([-np.sin(e) * np.cos(a), -np.sin(e) * np.sin(a), np.cos(e)])
    return np.asarray(base, float) + sx * screen_right(azim) + sy * up


def render(parts, stem, elev, azim, light=(0.35, -0.55, 0.85), size=(9, 4.2),
           annotate=None, pad=0.02, tol=0.6, max_edge=30.0, overlay=()):
    """Each part is (workplane, color, alpha) or (workplane, color, alpha,
    max_edge); a thin-walled part needs a smaller max_edge than the rest.
    Faces that point away from the camera are dropped before the painter's
    sort, so the inside of a tube cannot be drawn over its outside. Parts in
    `overlay` are drawn after all the others, unsorted against them: use it
    only for a thin part that nothing hides from this camera, such as the
    section color on the edge of a cut-away."""
    L = np.array(light) / np.linalg.norm(light)
    eye = eye_vec(elev, azim)
    tris, colors = shaded(parts, eye, L, tol, max_edge)
    fig = plt.figure(figsize=size, dpi=200)
    ax = fig.add_subplot(111, projection="3d")
    ax.computed_zorder = False
    ax.set_proj_type("ortho")
    pc = Poly3DCollection(tris, facecolors=colors, edgecolors=colors,
                          linewidths=0.35, zorder=1)
    ax.add_collection3d(pc)
    if overlay:
        t2, c2 = shaded(overlay, eye, L, tol, max_edge)
        ax.add_collection3d(Poly3DCollection(t2, facecolors=c2, edgecolors=c2,
                                             linewidths=0.35, zorder=2))
        tris = np.vstack([tris, t2])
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
    # The whole canvas is saved and then cropped to what was drawn: a tight
    # bounding box can miss text placed in 3D, and cut a label in two.
    fig.savefig(HERE / f"{stem}.png", facecolor="white")
    plt.close(fig)
    crop(HERE / f"{stem}.png")
    print("wrote", stem, f"({len(tris)} triangles)")


def leader(ax, p_from, p_to, text, ha="left", va="center"):
    ax.plot(*zip(p_from, p_to), color=INK, lw=0.9, zorder=10)
    ax.text(*p_to, " " + text + " ", color=INK, ha=ha, va=va, zorder=11)


def line(ax, p0, p1, lw=0.7, ls="-"):
    """Thin extension line, or a center line with ls="-."."""
    ax.plot(*zip(p0, p1), color=INK, lw=lw, ls=ls, zorder=10)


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


def torque_label(ax, p, text, ha="left", va="center"):
    ax.text(*p, text, color=FORCE, ha=ha, va=va, zorder=13, fontweight="bold")


# ------------------------------------------------ L17 Example 1: receiver
def receiver():
    """Horizontal shop air receiver. The shell is 400 mm in inside diameter
    with a 3 mm wall and runs 1000 mm between the head seams (x = 0 to
    1000 mm); the heads are 2:1 ellipsoidal, 100 mm deep inside. It stands on
    four legs, with a relief valve and a pressure gauge on top and a drain
    valve underneath. A quarter of the shell near the left end is cut away
    (x = 90 to 330 mm, the upper quadrant on the camera side) to show the
    wall."""
    elev, azim = 18, -60
    eye, rt = eye_vec(elev, azim), screen_right(azim)
    ri, t, L = 200.0, 3.0, 1000.0
    ro = ri + t
    x1, x2 = 90.0, 330.0
    shell = cyl_x(ro, 0, L).cut(cyl_x(ri, -1, L + 1))
    vessel = shell
    for x0, sign in ((L, 1), (0.0, -1)):
        inner = half_ellipsoid_x(ri / 2, ri, x0, sign).union(
            cyl_x(ri, x0 - 5, x0 + 5))
        vessel = vessel.union(half_ellipsoid_x(ri / 2 + t, ro, x0, sign).cut(inner))
    # the cut faces of the window, as thin slivers in a light section color
    sl = (box(x1 - 0.8, x1, -ro - 5, 0, 0, ro + 5)
          .union(box(x1, x2, 0, 0.8, 0, ro + 5))
          .union(box(x1, x2, -ro - 5, 0, -0.8, 0)))
    section = vessel.intersect(sl)
    vessel = vessel.cut(box(x1, x2, -ro - 5, 0, 0, ro + 5)).cut(sl)
    zf = -335.0                                    # floor
    legs = None
    for xl in (150.0, 850.0):
        for yl in (-125.0, 125.0):
            leg = (box(xl - 20, xl + 20, yl - 20, yl + 20, zf + 8, -120)
                   .cut(cyl_x(ro, -10, L + 10))
                   .union(box(xl - 34, xl + 34, yl - 34, yl + 34, zf, zf + 8)))
            legs = leg if legs is None else legs.union(leg)
    xv = 610.0                                     # relief valve
    valve = (hex_z(36, 196, 216, x=xv).union(cyl_z(14, 216, 292, x=xv))
             .union(cyl_z(17, 292, 306, x=xv)).union(cyl_z(3, 306, 318, x=xv))
             .union(torus(11, 2.4, (xv, 0, 330), (0, 1, 0))))
    xg, zg, rg = 830.0, 318.0, 52.0                # pressure gauge
    stem = hex_z(24, 196, 216, x=xg).union(cyl_z(7, 216, zg - rg + 8, x=xg))
    case = cyl_y(rg, -14, 16, x=xg, z=zg)
    bezel = cyl_y(rg, -19, -14, x=xg, z=zg).cut(cyl_y(rg - 6, -20, -13, x=xg, z=zg))
    face = cyl_y(rg - 6, -16, -14, x=xg, z=zg)
    needle = (box(-6, rg - 14, -17.6, -16.2, -1.6, 1.6)
              .rotate((0, 0, 0), (0, 1, 0), -35).translate((xg, 0, zg))
              .union(cyl_y(3.5, -18.5, -16, x=xg, z=zg)))
    gauge = []
    for wp, color in ((case, DARK), (bezel, CHROME), (face, DIAL), (needle, INK)):
        gauge.append((wp.rotate((xg, 0, 0), (xg, 0, 1), 30), color, 1.0, 4.0))
    xd = 500.0                                     # drain valve
    drain = (cyl_z(8, -228, -196, x=xd).union(cyl_z(15, -264, -228, x=xd))
             .union(cyl_z(7, -284, -264, x=xd)))
    lever = box(xd, xd + 62, -4, 4, -250, -243)
    parts = [(vessel, BLUE, 1.0, 40.0), (legs, DARK, 1.0), (valve, BRASS, 1.0),
             (stem, BRASS, 1.0)] + gauge + [(drain, BRASS, 1.0), (lever, DARK, 1.0)]
    cut_faces = [(section, BRIGHT, 1.0, 10.0)]
    save_cad(parts + cut_faces, "l17-ex1-receiver")

    def ann(ax):
        xd_ = L + 210.0                            # 400 mm, across the end
        for z in (ri, -ri):
            line(ax, (L + 24, 0, z), (xd_ + 16, 0, z))
        dim(ax, (xd_, 0, -ri), (xd_, 0, ri), 9 * rt, "400 mm",
            (xd_ + 14, 0, 0), ha="left", va="center")
        leader(ax, (210, 0, ro - 1.5), (150, 0, 345), "3 mm wall", ha="right",
               va="bottom")
        leader(ax, (xv, 0, 344), (xv - 10, 0, 425), "relief valve",
               ha="center", va="bottom")
        rim = (np.array([xg, 0, zg]) + 19 * np.array([0.5, -0.866, 0])
               + rg * 0.707 * np.array([0.866, 0.5, 1.0]))
        leader(ax, rim, (930, -40, 430), "pressure gauge", va="bottom")
        return np.array([-200, -300, -360]), np.array([1400, 300, 470])

    render(parts, "l17-ex1-receiver", elev=elev, azim=azim, annotate=ann,
           size=(9, 4.6), tol=0.5, max_edge=40.0, overlay=cut_faces)


# --------------------------------------------- L17 Example 2: torsion bar
def torsion_bar():
    """Rear of a pickup bed with the tailgate partly open. x runs across the
    truck, y forward, z up, and the hinge axis is the x axis. The tailgate,
    1476 mm wide, is built closed (inner face at y = 0) and turned 70 degrees
    open about the hinge. The torsion bar, 12 mm in diameter, lies on the
    hinge line; its left end is bent up and held in a bracket on the body,
    and its right end is bent along the tailgate and held by a strap on the
    tailgate's inner face."""
    elev, azim = 46, -70
    eye = eye_vec(elev, azim)
    th, r = 70.0, 6.0
    c, s = np.cos(np.radians(th)), np.sin(np.radians(th))
    U, W = np.array([0, -s, c]), np.array([0, -c, -s])   # along, out of gate

    def G(x, u, w):
        """Point x across, u along the open tailgate, w out of its face."""
        return np.array([x, 0.0, 0.0]) + u * U + w * W

    def turn(wp):
        return wp.rotate((0, 0, 0), (1, 0, 0), th)

    def S(sx, sy):
        return screen_point(sx, sy, elev, azim)

    body = (box(-760, 760, 20, 520, -70, 0)
            .union(box(-800, -760, -70, 560, -70, 470))
            .union(box(760, 800, -70, 560, -70, 470))
            .union(box(-760, 760, 520, 560, -70, 470)))
    gate = turn(box(-738, 738, -55, 0, 28, 528).cut(box(-690, 690, -8, 1, 80, 480)))
    xl, xr = -748.0, 725.0
    bar = (cyl_x(r, xl, xr).union(sphere(r, (xl, 0, 0)))
           .union(cyl_z(r, 0, 70, x=xl)).union(sphere(r, (xr, 0, 0)))
           .union(turn(cyl_z(r, 0, 130, x=xr, y=r))))
    strap = turn(box(xr - 20, xr + 20, 0, 20, 82, 106)
                 .cut(cyl_z(r + 0.4, 75, 115, x=xr, y=r)))
    bracket = (box(-760, -752, -40, 20, -20, 92)
               .union(box(-760, -738, -12, 12, 40, 60)
                      .cut(cyl_z(r + 0.4, 30, 70, x=xl)))
               .union(hex_x(13, -752, -746, y=-28, z=2))
               .union(hex_x(13, -752, -746, y=-28, z=78)))
    truck = "#c3cad2"
    parts = [(body, truck, 1.0, 60.0), (gate, truck, 1.0, 60.0),
             (bar, DARK, 1.0, 20.0), (strap, SLATE, 1.0), (bracket, SLATE, 1.0)]
    save_cad(parts, "l17-ex2-torsion-bar")

    def ann(ax):
        xt = -630.0
        torque(ax, (xt, 0, 0), (0, 1, 0), (0, 0, 1), 78, -10, 270, eye, 24)
        torque_label(ax, S(-790, 150), "60 N m", ha="right")
        leader(ax, (-757, -20, 75), S(-830, 360), "anchored to body",
               ha="right", va="bottom")
        leader(ax, (-380, -4, -5), S(-860, -120), "torsion bar, 12 mm",
               ha="right", va="top")
        leader(ax, G(xr, 94, -20), S(780, -330), "hooked to tailgate",
               va="top")
        leader(ax, G(-150, 330, 0), S(-60, -470), "tailgate", ha="center",
               va="top")
        pts = np.array([S(-1340, 430), S(1240, -560), (0, 560, 470),
                        (0, -560, -100)])
        return pts.min(0), pts.max(0)

    render(parts, "l17-ex2-torsion-bar", elev=elev, azim=azim, annotate=ann,
           size=(9, 6.0), tol=0.8, max_edge=60.0)


# ----------------------------------------------- L18 Example 1: coupling
def coupling():
    """Rigid flange coupling on the x axis. Half B (right) has its flange at
    x = 0 to 20 mm and its hub to x = 100 mm; half A is its mirror. Each hub
    is 60 mm in outside diameter, bored 40 mm with a keyway 12 mm wide and
    3.3 mm deep at the top of the bore. The flanges are 140 mm in diameter,
    joined by four M10 bolts on a 100 mm bolt circle. A 40 mm shaft with its
    key enters each hub; the key stands 28 mm out of the hub."""
    elev, azim = 22, -52
    eye, rt = eye_vec(elev, azim), screen_right(azim)

    def mirror_if(wp, sign):
        return wp if sign > 0 else wp.mirror("YZ")

    def half(sign):
        h = cyl_x(30, 20, 100).union(cyl_x(70, 0, 20)).union(cone_x(38, 30, 20, 28))
        h = h.cut(cyl_x(20, -1, 101)).cut(box(-1, 101, -6, 6, 0, 23.3))
        for k in range(4):
            a = np.radians(45 + 90 * k)
            h = h.cut(cyl_x(5.5, -1, 21, y=50 * np.cos(a), z=50 * np.sin(a)))
        return mirror_if(h, sign)

    def shaft(sign):
        return mirror_if(cyl_x(20, 1, 260).cut(box(0, 135, -6, 6, 15, 21)), sign)

    def key(sign):
        return mirror_if(box(18, 128, -6, 6, 15, 23.3), sign)

    bolts = None
    for k in range(4):
        a = np.radians(45 + 90 * k)
        y, z = 50 * np.cos(a), 50 * np.sin(a)
        b = (cyl_x(5, -27, 31, y=y, z=z).union(hex_x(16, -27, -20, y=y, z=z))
             .union(hex_x(16, 20, 28.5, y=y, z=z)))
        bolts = b if bolts is None else bolts.union(b)
    parts = [(half(1), GRAY, 1.0), (half(-1), GRAY, 1.0),
             (shaft(1), STEEL, 1.0), (shaft(-1), STEEL, 1.0),
             (key(1), "#9ca3af", 1.0), (key(-1), "#9ca3af", 1.0),
             (bolts, SLATE, 1.0)]
    save_cad(parts, "l18-ex1-coupling")

    def ann(ax):
        torque(ax, (-200, 0, 0), (0, 1, 0), (0, 0, 1), 34, 13, 293, eye, 16)
        torque_label(ax, (-200, 0, 46), "1500 N m", ha="center", va="bottom")
        leader(ax, (60, -15, 26), (40, -40, 118), "hub, 60 mm", ha="center",
               va="bottom")
        leader(ax, (100, 0, 22), (190, -20, 92), "keyway", va="bottom")
        leader(ax, (100, -14.1, -14.1), (180, -40, -95), "bore, 40 mm",
               va="top")
        leader(ax, (25, -35.4, -40), (-10, -60, -130), "flange bolts",
               ha="right", va="top")
        return np.array([-280, -90, -150]), np.array([300, 90, 140])

    render(parts, "l18-ex1-coupling", elev=elev, azim=azim, annotate=ann,
           size=(9, 4.4), tol=0.25, max_edge=12.0)


# -------------------------------------------- L18 Example 2: arbor press
def press():
    """Hand arbor press. The cast C-frame stands on a base plate: a foot, a
    column whose section at the throat is 80 mm deep (x = 110 to 190 mm) and
    40 mm thick (y = -20 to 20 mm), and a head that carries the ram. The
    ram, a 32 mm square rack, runs vertically on the axis x = 0, so the
    throat section's centroid is 150 mm from the ram's axis. A pinion in the
    head, turned by a long handle, drives the rack; the ram presses a ball
    bearing onto a shaft standing on the base plate."""
    elev, azim = 14, -112
    eye, rt = eye_vec(elev, azim), screen_right(azim)
    base = box(-150, 260, -110, 110, -25, 0)
    frame = (box(85, 235, -55, 55, 0, 40)          # foot
             .union(box(110, 190, -20, 20, 40, 400))  # column
             .union(box(-50, 190, -20, 20, 400, 500))  # head
             .union(box(-50, 80, -34, 34, 400, 500))   # head bosses
             .union(box(80, 110, -20, 20, 370, 400).cut(cyl_y(30, -30, 30, x=80, z=370)))
             .union(box(90, 110, -20, 20, 40, 60).cut(cyl_y(20, -30, 30, x=90, z=60)))
             .union(box(190, 210, -20, 20, 40, 60).cut(cyl_y(20, -30, 30, x=210, z=60)))
             .cut(box(-17, 17, -17, 17, 390, 510)))   # ram guide
    ram = box(-16, 16, -16, 16, 140, 610)
    for z in np.arange(420, 604, 9.0):
        ram = ram.cut(box(11, 17, -17, 17, z, z + 4.5))
    xp, zp = 34.0, 450.0                           # pinion axis
    pinion = gear_x(12, 3.0, -20, 20, phase=0).rotate(
        (0, 0, 0), (0, 0, 1), 90).translate((xp, 0, zp))
    pinion = pinion.union(cyl_y(9, -62, 20, x=xp, z=zp))
    hub = cyl_y(20, -64, -40, x=xp, z=zp)
    a = np.radians(50)                             # handle angle above horizontal
    lever = (cyl_x(9, 0, 380).rotate((0, 0, 0), (0, 1, 0), -50)
             .translate((xp, -52, zp)))
    knob_c = (xp + 380 * np.cos(a), -52, zp + 380 * np.sin(a))
    handle = hub.union(lever).union(sphere(20, knob_c))
    shaft = cyl_z(12.5, 25, 140).union(ring_z(40, 13, 0, 25))
    bearing = ball_bearing_z(12.5, 26, 14, 133, 9)
    parts = [(base, DARK, 1.0), (frame, BLUE, 1.0, 25.0), (ram, STEEL, 1.0),
             (pinion, STEEL, 1.0), (handle, SLATE, 1.0), (shaft, STEEL, 1.0),
             (bearing, BRIGHT, 1.0, 8.0)]
    save_cad(parts, "l18-ex2-press")

    def ann(ax):
        zd, yd = -72.0, -21.0
        line(ax, (0, yd, zd - 14), (0, yd, 600), ls="-.")     # ram's axis
        line(ax, (150, yd, zd - 14), (150, yd, 330), ls="-.")  # section centroid
        dim(ax, (0, yd, zd), (150, yd, zd), (0, 0, 8), "150 mm",
            (75, yd, zd - 10), va="top")
        force(ax, (0, 0, 800), (0, 0, -185), "10 kN", (-14, 0, 760), eye, 30,
              ha="right")
        leader(ax, (-16, -16, 330), (-120, -16, 330), "ram", ha="right")
        leader(ax, (124, -20, 185), (232, -20, 140), "throat", va="top")
        leader(ax, (190, 0, 445), (262, 0, 480), "C-frame", va="bottom")
        p = np.array([xp + 290 * np.cos(a), -52, zp + 290 * np.sin(a)])
        leader(ax, p, p + (75, 0, -25), "handle")
        return np.array([-260, -120, -140]), np.array([420, 120, 810])

    render(parts, "l18-ex2-press", elev=elev, azim=azim, annotate=ann,
           size=(7.0, 7.6), tol=0.5, max_edge=30.0)


# ---------------------------------------------- L19 Example 1: tie bar
def tie_bar():
    """Corner of a machine frame: two upright side plates, 200 mm tall,
    15 mm thick and 120 mm deep, joined by a flat tie bar 50 mm wide and
    15 mm thick that spans the 300 mm between them (x = -150 to 150 mm) and
    is welded to both. A 20 mm hole through the middle of the bar, through
    its 15 mm thickness, passes a hydraulic hose, 12 mm in outside diameter,
    clear of the hole's edge. The tension enters at the bar's welded ends."""
    elev, azim = 38, -58
    eye = eye_vec(elev, azim)
    zb0, zb1 = 92.5, 107.5                         # bar bottom and top
    plates = (box(-165, -150, -60, 60, 0, 200)
              .union(box(150, 165, -60, 60, 0, 200)))
    bar = box(-150, 150, -25, 25, zb0, zb1).cut(cyl_z(10, zb0 - 1, zb1 + 1))
    welds, seen = None, None                       # fillet welds, 6 mm legs
    for sx in (-1, 1):
        x0 = 150.0 * sx
        for z0, sz in ((zb1, 1), (zb0, -1)):        # top and bottom beads
            tri = [(x0, z0), (x0 - 6 * sx, z0), (x0, z0 + 6 * sz)]
            w = cq.Workplane("XZ").polyline(tri).close().extrude(25, both=True)
            if sx < 0 and sz > 0:
                seen = w if seen is None else seen.union(w)
            else:
                welds = w if welds is None else welds.union(w)
        for y0, sy in ((-25, -1), (25, 1)):         # beads on the bar's sides
            tri = [(x0, y0), (x0 - 6 * sx, y0), (x0, y0 + 6 * sy)]
            w = (cq.Workplane("XY").polyline(tri).close().extrude(zb1 - zb0)
                 .translate((0, 0, zb0)))
            if sx < 0 and sy < 0:
                seen = seen.union(w)
            else:
                welds = welds.union(w)
    q = np.sqrt(0.5)
    path = (cq.Workplane("YZ").moveTo(170, 225).lineTo(50, 225)
            .threePointArc((50 - 50 * q, 175 + 50 * q), (0, 175))
            .lineTo(0, 75)
            .threePointArc((-50 + 50 * q, 75 - 50 * q), (-50, 25))
            .lineTo(-190, 25))
    hose = cq.Workplane("XZ", origin=(0, 170, 225)).circle(6).circle(4).sweep(path)
    parts = [(plates, BLUE, 1.0, 6.0), (welds, STEEL, 1.0, 2.0),
             (hose, RUBBER, 1.0, 6.0)]
    # the two beads at the left end that face the camera are drawn last:
    # nothing hides them, and sorted with the plate they come out jagged
    front_welds = [(seen, STEEL, 1.0, 2.0)]
    save_cad(parts + [(bar,)] + front_welds, "l19-ex1-tie-bar")

    def faces(sel):
        return cq.Workplane().add(cq.Compound.makeCompound(bar.faces(sel).vals()))
    # the render draws the bore's wall dark, as a hole is shaded in a drawing
    parts += [(faces("not %CYLINDER"), STEEL, 1.0, 6.0),
              (faces("%CYLINDER"), DARK, 1.0, 2.0)]

    def ann(ax):
        for sx in (-1, 1):
            x0 = 165.0 * sx
            force(ax, (x0, 0, 100), (110 * sx, 0, 0), "12 kN",
                  (x0 + 122 * sx, 0, 100), eye, 16,
                  ha="right" if sx < 0 else "left")
        leader(ax, (-80, -25, 97), (-110, -150, -20), "tie bar, 50 × 15 mm",
               ha="right", va="top")
        # above the bar, between the left plate and the hose; the leader
        # ends on the hole's edge, on the side away from the hose's top run
        leader(ax, (-8.5, -5.3, zb1),
               screen_point(-40, 165, elev, azim, (0, 0, zb1)), "20 mm hole",
               ha="center", va="bottom")
        leader(ax, (0, 40, 225), (40, 110, 300), "hose", va="bottom")
        leader(ax, (165, -40, 40), (220, -80, -20), "side plate", va="top")
        return np.array([-380, -180, -40]), np.array([380, 180, 300])

    render(parts, "l19-ex1-tie-bar", elev=elev, azim=azim, annotate=ann,
           size=(10.4, 6.4), tol=0.2, max_edge=6.0, overlay=front_welds)


# ------------------------------------------------- L19 Example 2: winch
def winch():
    """Hand winch. Two side frames stand on a base plate, perpendicular to x
    with their mid-planes at x = -60 and +60 mm. The drum shaft (axis y = 0,
    z = 120 mm) carries a narrow strap drum on the left, the large gear
    (59 teeth, module 2.5) at the middle and a ratchet wheel on the right.
    The pinion shaft, 16 mm, runs 92.5 mm from the drum shaft in a bearing
    in each frame, 120 mm apart; its pinion (15 teeth) sits at midspan and
    meshes with the gear, and the crank is on its right end."""
    elev, azim = 26, -68
    zc, cd, m = 120.0, 92.5, 2.5                   # drum axis height, centers
    phi = np.radians(140)                          # direction gear to pinion
    yp, zp = cd * np.cos(phi), zc + cd * np.sin(phi)
    base = box(-120, 120, -140, 125, -12, 0)
    prof = [(-118, 0), (108, 0), (108, 36), (62, 178), (-2, 222), (-98, 222),
            (-118, 196)]
    frames, housings = None, None
    for xm in (-60.0, 60.0):
        f = (cq.Workplane("YZ").polyline(prof).close().extrude(8)
             .translate((xm - 4, 0, 0)))
        foot = box(xm - 4 + (-28 if xm < 0 else 0), xm + 4 + (28 if xm > 0 else 0),
                   -118, 108, 0, 8)
        f = f.union(foot).cut(cyl_x(22, xm - 10, xm + 10, y=yp, z=zp))
        f = f.cut(cyl_x(17, xm - 10, xm + 10, y=0, z=zc))
        frames = f if frames is None else frames.union(f)
        h = ring_x(22, 8.2, xm - 9, xm + 9, y=yp, z=zp).union(
            ring_x(17, 10.2, xm - 7, xm + 7, y=0, z=zc))
        housings = h if housings is None else housings.union(h)
    drum_shaft = cyl_x(10, -74, 74, y=0, z=zc)
    drum = (cyl_x(26, -50, -14, z=zc).union(cyl_x(64, -54, -50, z=zc))
            .union(cyl_x(64, -14, -10, z=zc)))
    strap = (cyl_x(44, -48, -16, z=zc)
             .union(box(-48, -16, -330, 0, zc - 44 - 2.5, zc - 44)))
    gear = gear_x(59, m, -7, 7, y=0, z=zc, phase=140 + 180 / 59)
    for k in range(6):
        a = np.radians(60 * k + 30)
        gear = gear.cut(cyl_x(12, -8, 8, y=44 * np.cos(a), z=zc + 44 * np.sin(a)))
    ratchet = gear_x(16, 6.0, 14, 26, y=0, z=zc, phase=0, saw=True)
    pinion = gear_x(15, m, -8, 8, y=yp, z=zp, phase=-40)
    pin_shaft = cyl_x(8, -76, 100, y=yp, z=zp)
    pawl_pin = cyl_x(5, 12, 56, y=62, z=196)
    pawl = (cq.Workplane("YZ").polyline([(62, 204), (66, 192), (34, 165), (28, 171)])
            .close().extrude(10).translate((15, 0, 0)))
    al = np.radians(35)                            # crank arm, from +z toward +y
    arm_end = np.array([yp + 130 * np.sin(al), zp + 130 * np.cos(al)])
    crank = (cyl_x(15, 82, 100, y=yp, z=zp)
             .union(box(86, 94, -11, 11, 0, 130).rotate((0, 0, 0), (1, 0, 0), -35)
                    .translate((0, yp, zp)))
             .union(cyl_x(13, 86, 94, y=arm_end[0], z=arm_end[1])))
    grip = cyl_x(11, 94, 172, y=arm_end[0], z=arm_end[1])
    parts = [(base, DARK, 1.0), (frames, BLUE, 1.0, 20.0),
             (housings, BRIGHT, 1.0), (drum_shaft, STEEL, 1.0),
             (drum, SLATE, 1.0), (strap, PAINT, 1.0, 15.0), (gear, STEEL, 1.0),
             (ratchet, SLATE, 1.0), (pinion, CHROME, 1.0),
             (pin_shaft, STEEL, 1.0), (pawl_pin, STEEL, 1.0), (pawl, DARK, 1.0),
             (crank, SLATE, 1.0), (grip, RUBBER, 1.0)]
    save_cad(parts, "l19-ex2-winch")

    def S(sx, sy):
        return screen_point(sx, sy, elev, azim)

    def ann(ax):
        zd = zp + 70
        for x in (-60.0, 60.0):
            line(ax, (x, yp, zp + 26), (x, yp, zd + 12))
        dim(ax, (-60, yp, zd), (60, yp, zd), (0, 0, 7), "120 mm",
            (0, yp, zd + 9))
        leader(ax, (150, arm_end[0], arm_end[1] + 11),
               (200, arm_end[0], arm_end[1] + 60), "crank", va="bottom")
        leader(ax, (-35, yp, zp + 8), S(-190, 222), "pinion shaft", ha="right")
        leader(ax, (-4, yp - 21, zp), S(-190, 168), "pinion", ha="right")
        leader(ax, (-52, -58, zc - 20), S(-190, 84), "drum", ha="right")
        leader(ax, (0, -40, zc - 62), S(10, -105), "gear", ha="center",
               va="top")
        pts = np.array([S(-300, 260), S(240, -125)])
        return pts.min(0), pts.max(0)

    render(parts, "l19-ex2-winch", elev=elev, azim=azim, annotate=ann,
           size=(8.6, 6.4), tol=0.3, max_edge=14.0)


MODELS = {"receiver": receiver, "torsion": torsion_bar, "coupling": coupling,
          "press": press, "tie": tie_bar, "winch": winch}

if __name__ == "__main__":
    for name in (sys.argv[1:] or MODELS):
        MODELS[name]()
