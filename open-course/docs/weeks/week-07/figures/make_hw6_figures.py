#!/usr/bin/env python3
"""Generate the figures for Homework 6 and its key.

Run from this directory:  python3 make_hw6_figures.py
Outputs PNG files alongside this script. Regenerate after any edit to the
homework numbers so the figures and text never disagree.

Problem figures: hw6-p1-bolt, hw6-p2-pipe-bracket, hw6-p3-link,
hw6-p4-spindle. Key figures: key6-p1-bolt, key6-p2-bracket, key6-p3-link,
key6-p4-spindle.

Style: as Homework 4. Ink for geometry, gray for dimension lines and
hatching, blue for applied loads, red for results. Every arrow is labeled,
so color is never the only carrier of meaning. Mohr's circle follows the
Week 2 figures: shear that turns the element clockwise is plotted up. In the
envelope plot, sigma_A and sigma_B are the two in-plane principal stresses
and the third is zero. Every number on a key figure is computed below from
the problem's inputs and checked against the value the key quotes, so the
script stops if an input drifts.
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import patheffects
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle
from matplotlib.path import Path as MPath

OUT = Path(__file__).resolve().parent

INK = "#1f2933"      # geometry, primary text
DIM = "#6b7280"      # dimension, extension and hatch lines
LOAD = "#1d4ed8"     # applied loads (blue)
REACT = "#b91c1c"    # results (red)
FILL = "#e5e7eb"     # member fill
SHADE = "#cdd2d9"    # faces turned from the light
LIGHT = "#f3f4f6"    # wall face, lit faces
BORE = "#4b5563"     # inside of a tube
AREA = "#dbe4f3"     # diagram fill
ZERO = "#9ca3af"     # zero line
FAIL = "#f6d5d2"     # a bar below n = 1
FS = 11              # base font size

plt.rcParams.update({
    "font.size": FS,
    "font.family": "DejaVu Sans",
    "mathtext.default": "regular",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})
HALO = [patheffects.withStroke(linewidth=4.5, foreground="white")]


def num(v, fmt):
    """Format a value with a true minus sign."""
    return format(v, fmt).replace("-", "−")


def check(value, fmt, expected):
    """Format `value` and confirm it is the number the key quotes."""
    text = num(value, fmt)
    assert text == expected.replace("-", "−"), (text, expected)
    return text


# ----------------------------------------------------------------- helpers
def clean(ax, xlim=None, ylim=None):
    ax.set_aspect("equal")
    ax.axis("off")
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)


def plot_axes(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def arrow(ax, tail, tip, color=LOAD, lw=2.2, ms=16, z=8, halo=False):
    """Straight arrow from tail to tip."""
    a = FancyArrowPatch(tail, tip, arrowstyle="-|>", mutation_scale=ms, lw=lw,
                        color=color, shrinkA=0, shrinkB=0, zorder=z)
    if halo:
        a.set_path_effects(HALO)
    ax.add_patch(a)


def leader(ax, p, text_at, text, ha="left", va="center", color=INK, fs=FS,
           halo=False):
    """Label at text_at with a thin leader line to the point p."""
    ln, = ax.plot([p[0], text_at[0]], [p[1], text_at[1]], color=INK, lw=0.8,
                  zorder=9)
    if halo:
        ln.set_path_effects(HALO)
    pad = {"left": " " + text, "right": text + " "}.get(ha, text)
    ax.text(text_at[0], text_at[1], pad, color=color, ha=ha, va=va,
            fontsize=fs, zorder=10)


def dim_arrows(ax, p0, p1):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<|-|>", mutation_scale=10,
                                 lw=1.0, color=DIM, shrinkA=0, shrinkB=0,
                                 zorder=3))


def dim_v(ax, y0, y1, x, text, text_dx, ext_x=None, fs=FS - 1):
    """Vertical dimension line; ext_x is one x for both extension lines or a
    pair (bottom, top)."""
    if ext_x is not None:
        for y, xe in zip((y0, y1), np.broadcast_to(ext_x, (2,))):
            ax.plot([xe, x + np.sign(x - xe) * 4], [y, y], color=DIM, lw=0.8,
                    zorder=2)
    dim_arrows(ax, (x, y0), (x, y1))
    ax.text(x + text_dx, (y0 + y1) / 2, text, color=INK,
            ha="left" if text_dx >= 0 else "right", va="center", fontsize=fs,
            zorder=3)


def hatched(ax, verts, step, angle=45.0, z=2, fc="white", edges=None,
            lw=1.3):
    """Section face: the polygon filled with thin hatch lines `step` apart
    at `angle` degrees. `edges` lists the (i, j) vertex runs drawn as heavy
    outline (default: the whole outline)."""
    v = np.asarray(verts, float)
    poly = Polygon(v, closed=True, fc=fc, ec="none", zorder=z)
    ax.add_patch(poly)
    lo, hi = v.min(0), v.max(0)
    span = float(np.hypot(*(hi - lo)))
    u = np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle))])
    nrm = np.array([-u[1], u[0]])
    c = (lo + hi) / 2
    for s in np.arange(-span, span + step, step):
        p0, p1 = c + s * nrm - span * u, c + s * nrm + span * u
        ln, = ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=DIM, lw=0.6,
                      zorder=z + 0.1)
        ln.set_clip_path(poly)
    if edges is None:
        ax.add_patch(Polygon(v, closed=True, fc="none", ec=INK, lw=lw,
                             zorder=z + 0.2))
    else:
        for i, j in edges:
            ax.plot(v[i:j + 1, 0], v[i:j + 1, 1], color=INK, lw=lw,
                    zorder=z + 0.2, solid_capstyle="round")


def torque_arc(ax, c, a, b, t0, t1, color=LOAD, lw=1.9, halo=False, z=8):
    """Torque arrow around an axis seen from the side: an elliptical arc,
    semi-axes a (across) and b, from t0 to t1 degrees, with its head at
    t1. Angles from 180 to 360 run across the front of the shaft. The arc
    is one arrow path, so the head follows the arc's direction at its end
    (a separate short arrow there can come out reversed)."""
    t = np.radians(np.linspace(t0, t1, 90))
    path = MPath(np.column_stack([c[0] + a * np.cos(t), c[1] + b * np.sin(t)]))
    arc = FancyArrowPatch(path=path, arrowstyle="-|>", mutation_scale=15,
                          lw=lw, color=color, zorder=z)
    if halo:
        arc.set_path_effects(HALO)
    ax.add_patch(arc)


def stress_element(ax, cx, cy, s, sx=None, txy=None, color=INK, fs=FS - 1,
                   alen=0.55):
    """Square plane-stress element centered at (cx, cy), side s (the Week 2
    helper, cut down): tension sx on the x faces and positive shear txy
    (the +x face arrow toward +y). sx and txy are label strings."""
    h = s / 2
    ax.add_patch(Polygon([(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h),
                          (cx - h, cy + h)], closed=True, fc=FILL, ec=INK,
                         lw=1.4, zorder=4))
    a0, a1 = s * 0.18, s * 0.18 + alen * s

    def arr(tail, tip, label=None, dxy=(0, 0), ha="center", va="center"):
        ax.add_patch(FancyArrowPatch((cx + tail[0], cy + tail[1]),
                                     (cx + tip[0], cy + tip[1]),
                                     arrowstyle="-|>", mutation_scale=13,
                                     lw=1.8, color=color, shrinkA=0,
                                     shrinkB=0, zorder=6))
        if label:
            ax.text(cx + tip[0] + dxy[0], cy + tip[1] + dxy[1], label,
                    color=color, ha=ha, va=va, fontsize=fs, zorder=7)

    if sx is not None:
        arr((h + a0, 0), (h + a1, 0), sx, dxy=(s * 0.1, 0), ha="left")
        arr((-h - a0, 0), (-h - a1, 0))
    if txy is not None:
        g, e = h * 1.25, h * 0.75
        arr((g, -e), (g, e), txy, dxy=(s * 0.06, s * 0.18), ha="left")
        arr((-g, e), (-g, -e))
        arr((-e, g), (e, g))
        arr((e, -g), (-e, -g))


def axis_triad(ax, x, y, s=0.45, fs=FS - 2):
    """Small x-y triad in open space, away from the element."""
    for dx, dy, name, off in ((s, 0, "x", (0.06, -0.02)),
                              (0, s, "y", (-0.02, 0.06))):
        ax.add_patch(FancyArrowPatch((x, y), (x + dx, y + dy), arrowstyle="-|>",
                                     mutation_scale=10, lw=1.0, color=DIM,
                                     zorder=5))
        ax.text(x + dx + off[0], y + dy + off[1], name, color=DIM, fontsize=fs,
                ha="left" if dx else "center",
                va="center" if dx else "bottom")


# ------------------------------------------- oblique sketch (Problem 2)
K_OB, A_OB = 0.6, np.radians(35)     # receding axis: scale and angle


def P(x, y, z):
    """Oblique projection: x to the right, y up, z receding at 35 degrees
    and drawn at 0.6 of its length. The viewer is on the +x, +y, -z side."""
    return np.array([x + K_OB * z * np.cos(A_OB), y + K_OB * z * np.sin(A_OB)])


def hull(pts):
    """Convex hull of 2D points (monotone chain)."""
    pts = sorted(set(map(tuple, np.round(np.asarray(pts, float), 9))))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return np.array(lower[:-1] + upper[:-1])


def circle_x(x, r, yc, zc, n=120):
    """A circle of radius r in the plane x, centered at (yc, zc), projected."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.array([P(x, yc + r * np.cos(a), zc + r * np.sin(a)) for a in t])


def cylinder_x(ax, x0, x1, r, yc, zc, z, fc=FILL, end=SHADE, bore=None):
    """Cylinder along x from x0 to x1 (x1 the end nearer the viewer): its
    outline is the hull of the two end circles, and the near end shows
    whole. `bore` cuts a hole of that radius in the near end, for a tube."""
    near = circle_x(x1, r, yc, zc)
    ax.add_patch(Polygon(hull(np.vstack([near, circle_x(x0, r, yc, zc)])),
                         closed=True, fc=fc, ec=INK, lw=1.3, zorder=z))
    ax.add_patch(Polygon(near, closed=True, fc=end, ec=INK, lw=1.1,
                         zorder=z + 0.1))
    if bore:
        ax.add_patch(Polygon(circle_x(x1, bore, yc, zc), closed=True, fc=BORE,
                             ec=INK, lw=1.0, zorder=z + 0.2))


def box_z(ax, x0, x1, y0, y1, z0, z1, z):
    """Box seen from the +x, +y, -z side: its front (z0), top (y1) and
    right (x1) faces."""
    faces = ([P(x0, y0, z0), P(x1, y0, z0), P(x1, y1, z0), P(x0, y1, z0)],
             [P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)],
             [P(x1, y0, z0), P(x1, y0, z1), P(x1, y1, z1), P(x1, y1, z0)])
    for f, fc in zip(faces, (FILL, LIGHT, SHADE)):
        ax.add_patch(Polygon(f, closed=True, fc=fc, ec=INK, lw=1.2, zorder=z,
                             joinstyle="round"))


# ------------------------------------------------ envelopes (key, Problem 2)
def n_bcm(a, b, sut, suc):
    """Coulomb-Mohr factor of safety for in-plane principal stresses
    a >= b (MPa), the third zero."""
    if b >= 0:
        return sut / a
    if a <= 0:
        return -suc / b
    return 1.0 / (a / sut - b / suc)


def n_mm(a, b, sut, suc):
    """Modified-Mohr factor of safety, a >= b (MPa), the third zero."""
    if b >= 0:
        return sut / a
    if a <= 0:
        return -suc / b
    if b >= -a:
        return sut / a
    return 1.0 / ((suc - sut) * a / (suc * sut) - b / suc)


def ray_hit(point, polyline):
    """Scale factor t at which the ray from the origin through `point`
    first meets the polyline (a list of vertices)."""
    d = np.asarray(point, float)
    best = np.inf
    for p, q in zip(polyline[:-1], polyline[1:]):
        p, q = np.asarray(p, float), np.asarray(q, float)
        m = np.array([d, p - q]).T                 # t d = p + s (q - p)
        if abs(np.linalg.det(m)) < 1e-12:
            continue
        t, s = np.linalg.solve(m, p)
        if t > 0 and -1e-9 <= s <= 1 + 1e-9:
            best = min(best, t)
    return best


def tick(ax, x, y, text, along, size, ha, va, offset):
    """Small tick at (x, y) across an axis that runs along `along` ("x" or
    "y"), its value written at `offset`, in the empty quadrant beside an
    envelope's corner."""
    if along == "x":
        ax.plot([x, x], [y - size, y + size], color=DIM, lw=0.9)
    else:
        ax.plot([x - size, x + size], [y, y], color=DIM, lw=0.9)
    ax.text(x + offset[0], y + offset[1], text, ha=ha, va=va, color=INK,
            fontsize=FS - 1, zorder=6,
            bbox=dict(fc="white", ec="none", pad=0.6))


def note(ax, p, text_at, text, color=REACT, ha="left", va="center"):
    """A result written at text_at, with a thin leader to the point p."""
    ax.plot([p[0], text_at[0]], [p[1], text_at[1]], color=DIM, lw=0.8,
            zorder=4)
    ax.text(text_at[0], text_at[1], text, color=color, ha=ha, va=va, zorder=6,
            bbox=dict(fc="white", ec="none", pad=1.0))


# ----------------------------------------------------------------------
# Homework figures
# ----------------------------------------------------------------------

def hw6_p1_bolt():
    """M10 bolt, two 12 mm plates in section, washers, nut at the bottom.
    Bolts, nuts and washers are not sectioned, by drawing convention."""
    d, tp, hole, w = 10.0, 12.0, 5.6, 17.0      # mm: shank, plate, hole r, half-width
    fig, ax = plt.subplots(figsize=(5.6, 5.0))

    def edge(y, side):                          # broken edge of the plates
        return side * (w + 0.9 * np.sin(2 * np.pi * y / 12.0))
    for (y0, y1), ang in (((0.0, tp), 45.0), ((-tp, 0.0), 135.0)):
        ys = np.linspace(y0, y1, 25)
        for side in (-1, 1):
            verts = ([(side * hole, y0)] + [(edge(y, side), y) for y in ys]
                     + [(side * hole, y1)])
            hatched(ax, verts, 2.0, ang, edges=[(0, 1), (25, 26)])
            ax.plot([side * hole] * 2, [y0, y1], color=INK, lw=1.3, zorder=2.3)
            ax.plot([edge(y, side) for y in ys], ys, color=INK, lw=0.7,
                    zorder=2.3)
    r = d / 2
    ax.add_patch(Rectangle((-r, -22.4), d, 36.4, fc=FILL, ec=INK, lw=1.3,
                           zorder=4))
    for x in (-4.2, 4.2):                       # thread roots, seen in the hole
        ax.plot([x, x], [-8.0, -12.0], color=INK, lw=0.7, zorder=4.1)
        ax.plot([x, x], [-22.4, -25.6], color=INK, lw=0.7, zorder=4.1)
    ax.plot([-r, r], [-8.0, -8.0], color=INK, lw=0.9, zorder=4.1)
    ax.add_patch(Polygon([(-r, -22.4), (-r, -25.6), (-4.2, -26.4), (4.2, -26.4),
                          (r, -25.6), (r, -22.4)], closed=True, fc=FILL, ec=INK,
                         lw=1.3, zorder=4))
    for y0 in (12.0, -14.0):                    # washers
        ax.add_patch(Rectangle((-10, y0), 20, 2, fc=FILL, ec=INK, lw=1.2,
                               zorder=5))
    for y0, sgn in ((14.0, 1), (-14.0, -1)):    # head and nut, across corners
        hgt = 6.4 if sgn > 0 else 8.4
        y1 = y0 + sgn * hgt
        ax.add_patch(Polygon([(-9.24, y0), (9.24, y0), (9.24, y1 - sgn),
                              (8.24, y1), (-8.24, y1), (-9.24, y1 - sgn)],
                             closed=True, fc=FILL, ec=INK, lw=1.3, zorder=5))
        for x in (-4.62, 4.62):
            ax.plot([x, x], [y0, y1], color=INK, lw=0.8, zorder=5.1)
    arrow(ax, (0, 21.6), (0, 36.0))
    arrow(ax, (0, -27.6), (0, -42.0))
    for y in (31.5, -37.5):
        ax.text(1.6, y, "20 kN", color=LOAD, ha="left", va="center")
    torque_arc(ax, (0, 5.0), 12.5, 3.2, 150, 325, halo=True)
    ax.text(w + 2.6, 6.4, "30 N m", color=LOAD, ha="left", va="center")
    # to the plain shank in the lower plate, clear of the torque arrow
    leader(ax, (-2.5, -4.0), (-w - 4.0, -4.0), "shank, 10 mm", ha="right",
           halo=True)
    clean(ax, (-58, 40), (-45, 39))
    fig.savefig(OUT / "hw6-p1-bolt.png")
    plt.close(fig)


def hw6_p2_pipe_bracket():
    """Oblique sketch: the boss along x out of the wall (x = 0), the arm
    along z at the boss's end, the pipe along x through the clamp ring.
    The load's line of action is at x = 100 mm and z = 150 mm."""
    D, Lb, La, F = 30.0, 100.0, 150.0, "1.2 kN"
    rp, rr = 25.0, 31.0                         # pipe, clamp ring radii (mm)
    fig, ax = plt.subplots(figsize=(7.4, 6.0))
    wall = [P(0, -65, -50), P(0, 70, -50), P(0, 70, 70), P(0, -65, 70)]
    hatched(ax, wall, 7.0, 45.0, z=1, fc=LIGHT, lw=1.2)
    cylinder_x(ax, 0, Lb - 12, D / 2, 0, 0, z=3)                  # boss
    cylinder_x(ax, 30, Lb - 8, rp, 0, La, z=4)                    # pipe, far part
    cylinder_x(ax, Lb - 8, Lb + 8, rr, 0, La, z=5)                # clamp ring
    cylinder_x(ax, Lb + 8, 190, rp, 0, La, z=6, bore=21.0)        # pipe, near part
    box_z(ax, Lb - 12, Lb + 12, -17, 17, -17, La - rr + 1, z=7)   # arm
    tail, tip = P(Lb, 98, La), P(Lb, rr + 1.5, La)
    arrow(ax, tail, tip)
    ax.text(tail[0] + 3, tail[1] - 6, F, color=LOAD, ha="left", va="center")
    # 100 mm: wall to the load's line, under the boss
    yd = -108.0
    for x, ytop in ((0.0, -20.0), (Lb, -26.0)):
        ax.plot([x, x], [ytop, yd - 5], color=DIM, lw=0.8, zorder=2)
    dim_arrows(ax, (0, yd), (Lb, yd))
    ax.text(Lb / 2, yd - 3, "100 mm", ha="center", va="top", fontsize=FS - 1)
    # 150 mm: boss axis to the pipe axis, along the arm, below it
    yl = -52.0
    e0, e1 = P(Lb, -rr - 3, La), P(Lb, yl - 5, La)
    ax.plot([e0[0], e1[0]], [e0[1], e1[1]], color=DIM, lw=0.8, zorder=2)
    a0, a1 = P(Lb, yl, 0), P(Lb, yl, La)
    dim_arrows(ax, a0, a1)
    mid = (a0 + a1) / 2
    ax.text(mid[0] + 4, mid[1] - 5, "150 mm", ha="left", va="top",
            fontsize=FS - 1)
    top = P(66, D / 2, 0) + np.array([0.0, 0.9])     # on the boss's top line
    leader(ax, top, (top[0] + 8, top[1] + 30), "boss, 30 mm", ha="center",
           va="bottom")
    pt = P(170, rp, La)
    leader(ax, pt + np.array([0, 1.5]), (pt[0] + 24, pt[1] + 24), "pipe",
           va="bottom")
    clean(ax, (-35, 280), (-128, 150))
    fig.savefig(OUT / "hw6-p2-pipe-bracket.png")
    plt.close(fig)


def hw6_p3_link():
    H, h, r, L = 30.0, 20.0, 8.0, 120.0         # half-widths, fillet radius, half-length
    fig, ax = plt.subplots(figsize=(7.6, 2.9))
    t = np.linspace(np.pi, 1.5 * np.pi, 24)     # fillet: shoulder face to edge
    top = ([(-L, H), (0.0, H)]
           + [(r + r * np.cos(a), h + r + r * np.sin(a)) for a in t] + [(L, h)])
    outline = top + [(x, -y) for x, y in reversed(top)]
    ax.add_patch(Polygon(outline, closed=True, fc=FILL, ec=INK, lw=1.4,
                         zorder=3))
    for x0, sgn in ((-L, -1), (L, 1)):
        arrow(ax, (x0 + sgn * 2, 0), (x0 + sgn * 40, 0))
        ax.text(x0 + sgn * 44, 0, "F", color=LOAD, ha="left" if sgn > 0 else
                "right", va="center", fontsize=FS + 1, style="italic")
    xs = 70.0                                   # the narrow section
    ax.plot([xs, xs], [h + 6, -h - 8], color=DIM, lw=1.0, ls=(0, (8, 3, 2, 3)),
            zorder=4)
    ax.text(xs, -h - 10, r"$\sigma_{nom}$ = 40 MPa", ha="center", va="top")
    a = 1.25 * np.pi                            # middle of the upper fillet
    p = (r + r * np.cos(a), h + r + r * np.sin(a))
    leader(ax, p, (26.0, 48.0), "fillet, $K_t$ = 1.9", va="bottom")
    clean(ax, (-175, 175), (-50, 66))
    fig.savefig(OUT / "hw6-p3-link.png")
    plt.close(fig)


def hw6_p4_spindle():
    """Spindle vertical, y up: pulley center at y = 140, upper bearing at
    100, lower bearing at 0, blade 40 below the lower bearing (not
    dimensioned: the problem does not give it)."""
    yp, yu, yl, yb = 140.0, 100.0, 0.0, -40.0
    fig, ax = plt.subplots(figsize=(6.6, 5.6))
    ax.add_patch(Rectangle((-7, yb - 11), 14, yp + 12 - (yb - 11), fc=FILL,
                           ec=INK, lw=1.3, zorder=3))     # ends under the pulley and nut
    ax.add_patch(Polygon([(-45, yp + 12), (-45, yp + 6), (-37, yp), (-45, yp - 6),
                          (-45, yp - 12), (45, yp - 12), (45, yp - 6), (37, yp),
                          (45, yp + 6), (45, yp + 12)], closed=True, fc=FILL,
                         ec=INK, lw=1.3, zorder=4))
    for y in (yu, yl):                          # bearings in their housings
        for s in (-1, 1):
            ax.add_patch(Rectangle((s * 7 if s > 0 else -21, y - 7), 14, 14,
                                   fc="white", ec=INK, lw=1.2, zorder=4))
            ax.add_patch(plt.Circle((s * 14, y), 4.2, fc=FILL, ec=INK, lw=1.0,
                                    zorder=4.1))
            x0, x1 = (21, 31) if s > 0 else (-31, -21)
            hatched(ax, [(x0, y - 11), (x1, y - 11), (x1, y + 11), (x0, y + 11)],
                    3.0, 45.0 if s > 0 else 135.0, z=4)
    ax.add_patch(Rectangle((-120, yb - 3), 240, 6, fc=SHADE, ec=INK, lw=1.3,
                           zorder=4))
    ax.add_patch(Rectangle((-10, yb - 11), 20, 8, fc=FILL, ec=INK, lw=1.2,
                           zorder=4))
    arrow(ax, (47, yp), (100, yp))
    ax.text(73, yp + 4, "600 N", color=LOAD, ha="center", va="bottom")
    torque_arc(ax, (0, -23.0), 22.0, 5.0, 150, 325)
    ax.text(28, -21, "25 N m", color=LOAD, ha="left", va="center")
    xd = -72.0
    for y, xe in ((yp, -48.0), (yu, -34.0), (yl, -34.0)):
        ax.plot([xe, xd - 4], [y, y], color=DIM, lw=0.8, zorder=2)
    dim_arrows(ax, (xd, yu), (xd, yp))
    dim_arrows(ax, (xd, yl), (xd, yu))
    ax.text(xd - 4, (yu + yp) / 2, "40 mm", ha="right", va="center",
            fontsize=FS - 1)
    ax.text(xd - 4, (yl + yu) / 2, "100 mm", ha="right", va="center",
            fontsize=FS - 1)
    leader(ax, (-41, yp + 12), (-58, yp + 30), "pulley", ha="right")
    leader(ax, (31, yu + 6), (54, yu + 18), "upper bearing")
    leader(ax, (31, yl + 6), (54, yl + 18), "lower bearing")
    ax.text(123, yb, "blade", ha="left", va="center")
    clean(ax, (-128, 172), (-58, 180))
    fig.savefig(OUT / "hw6-p4-spindle.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Key figures
# ----------------------------------------------------------------------

def key6_p1_bolt():
    F, T, d, sy = 20000.0, 30000.0, 10.0, 640.0      # N, N mm, mm, MPa
    s = 4 * F / (np.pi * d**2)
    t = 16 * T / (np.pi * d**3)
    C, R = s / 2, float(np.hypot(s / 2, t))
    s1, s3 = C + R, C - R
    s_t, t_t = check(s, ".1f", "254.6"), check(t, ".1f", "152.8")
    c_t, r_t = check(C, ".1f", "127.3"), check(R, ".1f", "198.9")
    s1_t, s3_t = check(s1, ".1f", "326.2"), check(s3, ".1f", "-71.6")
    vm = np.sqrt(s**2 + 3 * t**2)
    assert np.isclose(vm, np.sqrt(s1**2 - s1 * s3 + s3**2))   # second way
    check(vm, ".1f", "367.3")
    check(sy / (s1 - s3), ".2f", "1.61")
    check(sy / vm, ".2f", "1.74")
    fig = plt.figure(figsize=(10.6, 4.4))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.55], wspace=0.05)
    ax1, axm = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])

    stress_element(ax1, 0, 0, 1.0, sx=f"σ = {s_t} MPa", txy=f"τ = {t_t} MPa")
    axis_triad(ax1, -1.45, -1.45)
    clean(ax1, (-1.7, 2.9), (-2.0, 1.9))

    th = np.linspace(0, 2 * np.pi, 300)
    axm.plot(C + R * np.cos(th), R * np.sin(th), color=INK, lw=1.6, zorder=3)
    x0, x1, y0, y1 = -135.0, 430.0, -250.0, 262.0
    axm.plot([x0, x1], [0, 0], color=DIM, lw=0.9, zorder=1)
    axm.plot([0, 0], [y0, y1], color=DIM, lw=0.9, zorder=1)
    axm.text(x1 + 8, 0, r"$\sigma$ (MPa)", ha="left", va="center")
    axm.text(-8, y1, r"$\tau$ (cw)", ha="right", va="top")
    X, Y = (s, -t), (0.0, t)                   # x face turns the element ccw
    axm.plot([X[0], Y[0]], [X[1], Y[1]], color=DIM, lw=1.0, zorder=2)
    for p in (X, Y, (C, 0.0)):
        axm.plot(*p, "o", color=INK, ms=5, zorder=5)
    for v in (s1, s3):
        axm.plot(v, 0, "o", color=REACT, ms=5.5, zorder=5)
    axm.text(X[0] + 9, X[1] - 12, f"X ({s_t}, {t_t} ccw)", ha="left",
             va="top", fontsize=FS - 1)
    axm.text(Y[0] - 9, Y[1] + 10, f"Y (0, {t_t} cw)", ha="right",
             va="bottom", fontsize=FS - 1)
    axm.text(14, -66, f"C = {c_t} MPa\nR = {r_t} MPa", ha="left", va="top",
             fontsize=FS - 1)
    axm.text(s1 + 7, -10, rf"$\sigma_1$ = {s1_t}", ha="left", va="top",
             color=REACT, fontsize=FS - 1)
    axm.text(s3 - 7, -10, rf"$\sigma_3$ = {s3_t}", ha="right", va="top",
             color=REACT, fontsize=FS - 1)
    axm.set_aspect("equal")
    axm.set_xlim(x0 - 40, x1 + 10)
    axm.set_ylim(y0 - 10, y1 + 10)
    axm.axis("off")
    fig.savefig(OUT / "key6-p1-bolt.png")
    plt.close(fig)
    return s, t, s1, s3


def key6_p2_bracket():
    sut, suc = 214.0, 752.0                    # class 30 gray iron, MPa
    F, Lb, La, d = 1200.0, 100.0, 150.0, 30.0  # N, mm, mm, mm
    M, T = F * Lb, F * La
    s = 32 * M / (np.pi * d**3)
    t = 16 * T / (np.pi * d**3)
    check(s, ".1f", "45.3"); check(t, ".1f", "34.0")
    C, R = s / 2, float(np.hypot(s / 2, t))
    check(C, ".1f", "22.6"); check(R, ".1f", "40.8")
    top = np.array([C + R, C - R])             # sigma_x = +s
    bot = np.array([-C + R, -C - R])           # sigma_x = -s
    check(top[0], ".1f", "63.4"); check(top[1], ".1f", "-18.2")
    check(bot[0], ".1f", "18.2"); check(bot[1], ".1f", "-63.4")
    bcm = [(sut, 0), (sut, sut), (0, sut), (-suc, 0), (-suc, -suc), (0, -suc),
           (sut, 0)]
    mm4 = [(sut, 0), (sut, -sut), (0, -suc)]
    mm2 = [(0, sut), (-sut, sut), (-suc, 0)]
    found = {}
    for name, pt, quoted, hits in (
            ("top", top, ("3.12", "3.37"),
             (("197.9", "-56.7"), ("214.0", "-61.3"))),
            ("bottom", bot, ("5.91", "6.89"),
             (("107.3", "-374.8"), ("125.2", "-437.2")))):
        nb, nm = n_bcm(*pt, sut, suc), n_mm(*pt, sut, suc)
        assert np.isclose(ray_hit(pt, bcm), nb)              # crossings agree
        assert np.isclose(ray_hit(pt, mm4), nm)
        for q, (xs, ys) in zip((pt * nb, pt * nm), hits):
            check(q[0], ".1f", xs); check(q[1], ".1f", ys)
        found[name] = (pt, nb, nm, check(nb, ".2f", quoted[0]),
                       check(nm, ".2f", quoted[1]))
    # the regions the key names: MM uses the tensile stress alone at the top
    assert top[1] >= -top[0] and bot[1] < -bot[0]

    fig, ax = plt.subplots(figsize=(8.4, 8.4))
    lo, hi = -860.0, 360.0
    ax.plot([lo, hi], [0, 0], color=DIM, lw=0.9, zorder=1)
    ax.plot([0, 0], [lo, hi], color=DIM, lw=0.9, zorder=1)
    ax.text(hi + 12, 0, r"$\sigma_A$ (MPa)", ha="left", va="center")
    ax.text(-12, hi, r"$\sigma_B$ (MPa)", ha="right", va="top")
    g = 13.0                                   # corner to its value
    tick(ax, sut, 0, num(sut, ".0f"), "x", 10, "left", "bottom", (g, g))
    tick(ax, -suc, 0, num(-suc, ".0f"), "x", 10, "right", "top", (-g, -g))
    tick(ax, 0, sut, num(sut, ".0f"), "y", 10, "right", "bottom", (-g, g))
    tick(ax, 0, -suc, num(-suc, ".0f"), "y", 10, "right", "top", (-g, -g))
    x, y = zip(*bcm)
    ax.plot(x, y, color=INK, lw=1.9, zorder=3)
    for piece in (mm4, mm2):
        x, y = zip(*piece)
        ax.plot(x, y, color=INK, lw=1.9, ls=(0, (6, 3)), zorder=3)
    ax.text(-150, sut + 22, "MM", ha="center", va="bottom")
    ax.text(-400, 62, "BCM", ha="center", va="center")
    for name, (pt, nb, nm, bt, mt) in found.items():
        ax.plot([0, pt[0] * nm], [0, pt[1] * nm], color=DIM, lw=1.0, zorder=2)
        ax.plot(*pt, "o", color=REACT, ms=6.5, zorder=5)
        ax.plot(*(pt * nb), "o", color=REACT, ms=5, zorder=5)
        ax.plot(*(pt * nm), "o", color=REACT, ms=5, zorder=5)
    pt, nb, nm, bt, mt = found["top"]
    note(ax, pt, (100, 52), "top of root", color=INK, ha="center", va="bottom")
    note(ax, pt * nb, (105, -105), f"n = {bt}", ha="center", va="center")
    note(ax, pt * nm, (234, -40), f"n = {mt}", ha="left", va="center")
    pt, nb, nm, bt, mt = found["bottom"]
    note(ax, pt, (-24, -88), "bottom of root", color=INK, ha="right")
    note(ax, pt * nb, (-24, -360), f"n = {bt}", ha="right")
    note(ax, pt * nm, (166, -458), f"n = {mt}", ha="left")
    ax.set_aspect("equal")
    ax.set_xlim(lo - 20, hi + 10)
    ax.set_ylim(lo - 10, hi + 20)
    ax.axis("off")
    fig.savefig(OUT / "key6-p2-bracket.png")
    plt.close(fig)
    return {k: (v[1], v[2]) for k, v in found.items()}


def key6_p3_link():
    s_nom, kt = 40.0, 1.9                      # MPa, -
    bars = [("steel", 370.0 / s_nom, "9.25"),
            ("gray iron", 214.0 / (kt * s_nom), "2.82"),
            ("acrylic", 70.0 / (kt * s_nom), "0.92")]
    check(kt * s_nom, ".0f", "76")
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    for i, (name, n, quoted) in enumerate(bars):
        text = check(n, ".2f", quoted)
        fails = n < 1
        ax.bar(i, n, width=0.56, color=FAIL if fails else AREA,
               edgecolor=REACT if fails else INK, lw=1.2, zorder=3)
        ax.text(i, max(n, 1.0) + 0.22, text, ha="center", va="bottom",
                color=REACT if fails else INK, zorder=4)   # clear of n = 1
    assert [b[1] < 1 for b in bars] == [False, False, True]
    ax.axhline(1.0, color=REACT, lw=1.3, ls=(0, (5, 3)), zorder=2)
    ax.text(2.58, 1.12, "n = 1", ha="right", va="bottom", color=REACT)
    plot_axes(ax)
    ax.set_xticks(range(3))
    ax.set_xticklabels([b[0] for b in bars])
    ax.tick_params(axis="x", length=0)
    ax.set_xlim(-0.6, 2.6)
    ax.set_ylim(0, 10.5)
    ax.set_yticks([0, 2, 4, 6, 8, 10])
    ax.set_ylabel("factor of safety")
    fig.savefig(OUT / "key6-p3-link.png")
    plt.close(fig)
    return [b[1] for b in bars]


def key6_p4_spindle():
    F, a, l, Tq = 600.0, 40.0, 100.0, 25.0     # N, mm, mm, N m
    xu, xl, xb = a, a + l, a + l + 40.0        # upper and lower bearings, blade
    Ru, Rl = F * (a + l) / l, F * a / l
    check(Ru, ".0f", "840"); check(Rl, ".0f", "240")
    assert np.isclose(Ru - Rl, F)              # forces balance
    M_max = F * a / 1000                       # N m, at the upper bearing
    m_t, t_t = check(M_max, ".0f", "24"), check(Tq, ".0f", "25")
    fig, (axm, axt) = plt.subplots(
        2, 1, figsize=(7.0, 4.9), sharex=True,
        gridspec_kw={"height_ratios": [1, 0.8], "hspace": 0.16})
    xm, m = [0, xu, xl, xb], [0, M_max, 0, 0]
    axm.fill_between(xm, m, color=AREA, lw=0)
    axm.plot(xm, m, color=INK, lw=1.8)
    axm.axhline(0, color=ZERO, lw=0.9)
    axm.plot([xu], [M_max], "o", color=REACT, ms=6, zorder=5)
    axm.set_ylabel("$M$ (N m)")
    axm.set_yticks([0, M_max])
    axm.set_yticklabels(["0", m_t])
    axm.set_ylim(-3, 31)
    xt, tq = [0, 0, xb, xb], [0, Tq, Tq, 0]
    axt.fill(xt, tq, color=AREA, lw=0)
    axt.plot(xt, tq, color=INK, lw=1.8)
    axt.axhline(0, color=ZERO, lw=0.9)
    axt.set_ylabel("$T$ (N m)")
    axt.set_yticks([0, Tq])
    axt.set_yticklabels(["0", t_t])
    axt.set_ylim(-3, 32)
    for ax in (axm, axt):
        ax.axvline(xu, color=REACT, lw=1.1, ls=(0, (5, 3)), zorder=1)
        plot_axes(ax)
    axm.text(xu + 3, 29.5, "critical section", color=REACT, ha="left",
             va="top")
    axt.set_xlim(-8, xb + 8)
    axt.set_xticks([0, xu, xl, xb])
    axt.set_xticklabels(["0\npulley", f"{xu:.0f}\nupper bearing",
                         f"{xl:.0f}\nlower bearing", "\nblade"])  # blade distance not given
    axt.set_xlabel("$x$ (mm)")
    fig.align_ylabels((axm, axt))
    fig.savefig(OUT / "key6-p4-spindle.png")
    plt.close(fig)
    return M_max, Tq


if __name__ == "__main__":
    hw6_p1_bolt()
    hw6_p2_pipe_bracket()
    hw6_p3_link()
    hw6_p4_spindle()
    print("bolt sigma, tau, sigma_1, sigma_3 =", key6_p1_bolt())
    print("bracket n (BCM, MM) =", key6_p2_bracket())
    print("link n (steel, iron, acrylic) =", key6_p3_link())
    print("spindle M at the upper bearing, T =", key6_p4_spindle())
    print("wrote figures to", OUT)
