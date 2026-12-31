"""Build the Week 3 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure). Labels use plain leader lines; arrows are
forces. No sentences are drawn into the images: captions live in the pages.
Dimensions are in mm and match the givens on the pages.

Run:  python make_cad_figures.py            (all models)
      python make_cad_figures.py pallet     (one model, by function name)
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
STEEL, DARK, IRON = "#b8c0c8", "#4b5563", "#59616b"
WOOD, PALE_WOOD, ALU = "#b07a43", "#d9b27c", "#c9ced6"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})


def cyl_x(r, x0, x1, y=0.0, z=0.0):
    """Solid cylinder on a line parallel to x from x0 to x1."""
    return (cq.Workplane("YZ").circle(r).extrude(x1 - x0)
            .translate((x0, y, z)))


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


def tri_mesh(wp, tol=0.6, max_edge=30.0):
    """Tessellate, then split long triangles so the painter's sort works."""
    verts, tris = wp.val().tessellate(tol, 0.25)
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
           annotate=None, pad=0.02, max_edge=30.0, tol=0.6, cull=False):
    """cull=True drops triangles facing away from the camera, which keeps the
    far face of a thin sheet from showing through the near one."""
    tris, colors = [], []
    L = np.array(light) / np.linalg.norm(light)
    el, az = np.radians(elev), np.radians(azim)
    to_cam = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az),
                       np.sin(el)])
    for wp, color, alpha in parts:
        t = tri_mesh(wp, tol=tol, max_edge=max_edge)
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        if cull:
            keep = n @ to_cam > -1e-6
            t, n = t[keep], n[keep]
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
    print("wrote", stem, len(tris), "triangles")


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


def dim(ax, p0, p1, text, offset, va="top"):
    """A dimension line from p0 to p1 with end ticks, shifted by offset."""
    p0, p1, off = np.array(p0), np.array(p1), np.array(offset)
    a, b = p0 + off, p1 + off
    ax.plot(*zip(p0, a), color=INK, lw=0.6, zorder=10)
    ax.plot(*zip(p1, b), color=INK, lw=0.6, zorder=10)
    ax.plot(*zip(a, b), color=INK, lw=0.9, zorder=10)
    mid = (a + b) / 2
    ax.text(*mid, text, color=INK, ha="center", va=va, zorder=11)


# ------------------------------------------------- L5 Example 1, pump handle
def pump_handle():
    """Pitcher pump: barrel axis at x = -75, fulcrum pin at x = 0 on a lug at
    the barrel's rear rim, plunger-rod pin at x = -75 on the handle, hand at
    x = 600. The handle's solid boss runs from x = -95 to x = 40; from there
    to the grip it is a T: flange 32 x 8 on top, stem 8 thick hanging 24 below
    the flange (32 deep in all). Pin height z = 60."""
    zc = 60.0
    barrel = cyl_z(68, -260, 0, x=-75).cut(cyl_z(60, -250, 1, x=-75))
    base = cyl_z(84, -280, -255, x=-75)
    cap_ring = cyl_z(74, -8, 0, x=-75).cut(cyl_z(60, -9, 1, x=-75))
    spout = (cyl_x(16, -260, -140, z=-60).cut(cyl_x(11, -270, -130, z=-60)))
    lug = box(-10, 10, -21, 21, -6, zc + 14).cut(box(-11, 11, -13, 13, 20, zc + 20))
    pin_f = cyl_y(5, -24, 24, x=0, z=zc)
    boss = box(-95, 40, -13, 13, zc - 25, zc + 25)
    flange = box(40, 600, -16, 16, zc + 8, zc + 16)
    stem = box(40, 600, -4, 4, zc - 16, zc + 8)
    grip = cyl_x(17, 600, 690, z=zc)
    handle = boss.union(flange).union(stem).union(grip)
    handle = handle.cut(cyl_y(5.2, -20, 20, x=0, z=zc)).cut(
        cyl_y(5.2, -20, 20, x=-75, z=zc))
    rod_pin = cyl_y(5, -17, 17, x=-75, z=zc)
    rod = cyl_z(6, -120, zc - 4, x=-75)
    parts = [
        (base, DARK, 1.0), (barrel, IRON, 1.0), (cap_ring, DARK, 1.0),
        (spout, IRON, 1.0), (lug, DARK, 1.0), (rod, STEEL, 1.0),
        (handle, "#6b7480", 1.0), (pin_f, STEEL, 1.0), (rod_pin, STEEL, 1.0),
    ]
    save_cad(parts, "l5-ex1-pump-handle")

    def ann(ax):
        force(ax, (600, 0, zc + 150), (0, 0, -120), "150 N")
        leader(ax, (0, -24, zc), (120, -60, -170), "fulcrum", ha="left",
               va="top")
        leader(ax, (-75, -17, zc), (-170, -60, zc + 130), "rod pin",
               ha="right", va="bottom")
        leader(ax, (320, -16, zc + 12), (330, -60, zc + 120), "T-section",
               va="bottom")
        leader(ax, (40, -13, zc - 25), (230, -60, -30), "end of boss",
               va="top")
        return np.array([-260, -60, -290]), np.array([700, 60, zc + 170])

    render(parts, "l5-ex1-pump-handle", elev=12, azim=-62, annotate=ann,
           size=(9, 4.4))


# --------------------------------------------- L5 Example 2, hand-truck axle
def hand_truck_axle():
    """Wheel centers at x = +-240; the axle is 22 mm in diameter between steps
    at x = +-205 and 15 mm through the hubs. The frame's brackets bear on the
    axle at x = +-150, 90 mm inboard of the wheel centers."""
    axle = cyl_x(11, -205, 205).union(cyl_x(7.5, -290, -205)).union(
        cyl_x(7.5, 205, 290))
    parts = [(axle, STEEL, 1.0)]
    for s in (-1, 1):
        xc = s * 240
        tire = cyl_x(125, xc - 26, xc + 26).cut(cyl_x(86, xc - 30, xc + 30))
        rim = cyl_x(88, xc - 22, xc + 22).cut(cyl_x(80, xc - 30, xc + 30))
        disc = cyl_x(82, xc - 4, xc + 4).cut(cyl_x(8, xc - 10, xc + 10))
        hub = cyl_x(24, xc - 35, xc + 35).cut(cyl_x(7.6, xc - 40, xc + 40))
        bracket = box(s * 150 - 5, s * 150 + 5, -30, 30, -30, 230).cut(
            cyl_x(11.2, s * 150 - 10, s * 150 + 10))
        tube = cyl_z(16, 230, 420, x=s * 150)
        parts += [(tire, "#2b2b2b", 1.0), (rim, "#9aa3ad", 1.0),
                  (disc, "#9aa3ad", 1.0), (hub, DARK, 1.0),
                  (bracket, "#b03a2e", 1.0), (tube, "#b03a2e", 1.0)]
    cross = cyl_x(14, -150, 150, z=330)
    parts.append((cross, "#b03a2e", 1.0))
    save_cad(parts, "l5-ex2-hand-truck-axle")

    def ann(ax):
        leader(ax, (150, -30, 200), (230, -40, 470), "bracket",
               va="bottom")
        leader(ax, (205, -11, -5), (250, -40, -200), "step", va="top")
        leader(ax, (-240, -60, -110), (-320, -40, -200), "wheel",
               ha="right", va="top")
        return np.array([-330, -130, -210]), np.array([330, 130, 480])

    render(parts, "l5-ex2-hand-truck-axle", elev=16, azim=-108, annotate=ann,
           size=(9, 4.8))


# ------------------------------------------- L6 Example 1, pallet on a rack
def pallet():
    """Rack beams along x at y = 0 and y = 900. Three stringers (45 x 95)
    along y span between them; the top deck, two skids at y = 150 and
    y = 750 across all three stringers, and a crate on the skids."""
    parts = []
    for yb in (0, 900):
        beam = box(-120, 1320, yb - 25, yb + 25, -120, 0)
        parts.append((beam, "#d0661c", 1.0))
    for xu in (-160, 1360):
        for yb in (0, 900):
            post = box(xu - 40, xu + 40, yb - 40, yb + 40, -520, 40)
            parts.append((post, "#2f5d8a", 1.0))
    for xs in (22.5, 600, 1177.5):
        parts.append((box(xs - 22.5, xs + 22.5, -50, 950, 0, 95), WOOD, 1.0))
    for k in range(7):
        y0 = -50 + k * 150
        parts.append((box(0, 1200, y0, y0 + 100, 95, 115), PALE_WOOD, 1.0))
    for ys in (150, 750):
        parts.append((box(60, 1140, ys - 50, ys + 50, 115, 215), "#8a5a2b", 1.0))
    crate = box(60, 1140, 90, 810, 215, 760)
    parts.append((crate, "#c8a46e", 1.0))
    save_cad(parts, "l6-ex1-pallet")

    def ann(ax):
        leader(ax, (1200, 450, 50), (1380, 450, -260), "stringer", va="top")
        leader(ax, (1140, 750, 165), (1380, 780, 300), "skid", va="bottom")
        leader(ax, (1100, 900, -60), (1380, 1000, -420), "rack beam", va="top")
        return np.array([-220, -80, -540]), np.array([1500, 1000, 780])

    render(parts, "l6-ex1-pallet", elev=10, azim=-18, annotate=ann,
           size=(9, 5.0), max_edge=60.0, tol=1.0)


# -------------------------------------------- L6 Example 2, welded box boom
def boom():
    """A 700 mm length of box: flanges 200 x 12 top and bottom, webs 10 thick
    with their outer faces 10 mm in from the flange edges, 300 deep overall,
    and a fillet weld (8 mm legs) along each web-to-flange corner outside."""
    Lb = 700
    top = box(0, Lb, -100, 100, 138, 150)
    bot = box(0, Lb, -100, 100, -150, -138)
    webs = [box(0, Lb, 80, 90, -138, 138), box(0, Lb, -90, -80, -138, 138)]
    welds = []
    for sy in (1, -1):
        for sz in (1, -1):
            y0, z0 = sy * 90, sz * 138
            tri = (cq.Workplane("YZ")
                   .polyline([(y0, z0), (y0 + sy * 8, z0), (y0, z0 - sz * 8)])
                   .close().extrude(Lb))
            welds.append(tri)
    parts = [(top, "#e0a526", 1.0), (bot, "#e0a526", 1.0),
             (webs[0], "#d39a1f", 1.0), (webs[1], "#d39a1f", 1.0)]
    parts += [(w, "#7a5a12", 1.0) for w in welds]
    save_cad(parts, "l6-ex2-boom")

    def ann(ax):
        leader(ax, (0, -100, 144), (-60, -150, 260), "flange", ha="right",
               va="bottom")
        leader(ax, (0, -85, 0), (-60, -150, 0), "web", ha="right")
        leader(ax, (0, -93, -135), (-60, -150, -250), "fillet weld",
               ha="right", va="top")
        return np.array([-150, -160, -270]), np.array([Lb, 110, 270])

    render(parts, "l6-ex2-boom", elev=18, azim=-128, annotate=ann,
           size=(8, 5.0))


# ------------------------------------------------- L7 Example 1, tie bar
def tie_bar():
    """Flat bar 60 x 6, 300 long between two frame brackets, welded at each
    end; a 15 mm hole through the middle of its width at mid-length."""
    Lt = 300
    bar = box(0, Lt, -30, 30, 0, 6).cut(cyl_z(7.5, -1, 7, x=Lt / 2))
    parts = [(bar, STEEL, 1.0)]
    for x0, sgn in ((0, -1), (Lt, 1)):
        upright = box(x0 + (0 if sgn > 0 else -10), x0 + (10 if sgn > 0 else 0),
                      -50, 50, -60, 90)
        flangeb = box(x0 + (10 if sgn > 0 else -80), x0 + (80 if sgn > 0 else -10),
                      -50, 50, -60, -50)
        weld = box(x0 + (-12 if sgn > 0 else 0), x0 + (0 if sgn > 0 else 12),
                   -30, 30, 6, 12)
        parts += [(upright, DARK, 1.0), (flangeb, DARK, 1.0),
                  (weld, "#7a7f86", 1.0)]
    save_cad(parts, "l7-ex1-tie-bar")

    def ann(ax):
        leader(ax, (Lt / 2, -7.5, 6), (Lt / 2 - 60, -90, -45), "15 mm hole",
               ha="right", va="top")
        force(ax, (Lt + 95, 0, 3), (80, 0, 0), "18 kN")
        force(ax, (-95, 0, 3), (-80, 0, 0), "18 kN", side="left")
        return np.array([-330, -90, -120]), np.array([Lt + 330, 60, 100])

    render(parts, "l7-ex1-tie-bar", elev=38, azim=-62, annotate=ann,
           size=(9, 4.0))


# -------------------------------------------- L7 Example 2, skin with a crack
def skin_crack():
    """A curved skin panel 1.6 mm thick (radius 1000 mm, axis along x), with a
    24 mm crack along x and a 6 mm stop hole centered on each tip, and two
    rows of rivets along the panel's edges."""
    R, th, half = 1000.0, 1.6, 0.06          # radius, thickness, half-angle
    outer = cq.Workplane("YZ").circle(R).extrude(130).translate((-65, 0, -R))
    inner = cq.Workplane("YZ").circle(R - th).extrude(132).translate((-66, 0, -R))
    wedge = (cq.Workplane("YZ")
             .polyline([(0, 0), (R * 1.2 * np.sin(half), R * 1.2 * np.cos(half)),
                        (-R * 1.2 * np.sin(half), R * 1.2 * np.cos(half))])
             .close().extrude(130).translate((-65, 0, -R)))
    panel = outer.cut(inner).intersect(wedge)
    slot = box(-12, 12, -0.4, 0.4, -20, 20)
    holes = cyl_z(3, -20, 20, x=-12).union(cyl_z(3, -20, 20, x=12))
    panel = panel.cut(slot).cut(holes)
    parts = [(panel, "#a9b1bb", 1.0)]
    rivets = None
    for ang in (-0.05, 0.05):
        for xr in np.arange(-55, 56, 15):
            y, z = R * np.sin(ang), R * np.cos(ang) - R
            r = (cq.Workplane("XY").sphere(2.6)
                 .translate((xr, y, z)))
            rivets = r if rivets is None else rivets.union(r)
    parts.append((rivets, "#8d939b", 1.0))
    save_cad(parts, "l7-ex2-skin-crack")

    def ann(ax):
        # the crack drawn dark between the two stop holes, and leaders that
        # rise away from it, so neither reads as the crack running on
        ax.plot([-9, 9], [0, 0], [0.3, 0.3], color=INK, lw=1.6, zorder=9)
        leader(ax, (-4, 0, 0.3), (-4, 0, 40), "crack", ha="right",
               va="bottom")
        leader(ax, (12, -3, 0.3), (12, -3, 40), "stop hole", va="bottom")
        force(ax, (0, 66, -2), (0, 30, -2), "50 MPa")
        force(ax, (0, -66, -2), (0, -30, -2), "50 MPa", side="left")
        return np.array([-70, -110, -8]), np.array([70, 110, 45])

    render(parts, "l7-ex2-skin-crack", elev=50, azim=-72, annotate=ann,
           size=(8, 5.0), max_edge=10.0, tol=0.2, cull=True)


# -------------------------------------------- Homework 2 Problem 1, safety arm
def safety_arm():
    """Two uprights (50 mm square tube) at x = +-575; on each a sleeve
    (62 mm square, front face at y = -31) carries a safety arm, a 50 mm
    square tube with 3 mm walls, top face at z = 0, reaching to y = -555,
    with a stop 10 mm thick at its end. The bar (28 mm) rests on both arms
    against the stops, its center 500 mm in front of the sleeves (y = -531);
    plates sit on the bar's sleeves outside the uprights."""
    yb = -31 - 500                        # the bar's center
    parts = []
    for s in (-1, 1):
        xu = s * 575
        upright = box(xu - 25, xu + 25, -25, 25, -650, 300).cut(
            box(xu - 22, xu + 22, -22, 22, -660, 310))
        foot = box(xu - 30, xu + 30, -350, 350, -700, -650)
        sleeve = box(xu - 31, xu + 31, -31, 31, -110, 40).cut(
            box(xu - 25, xu + 25, -25, 25, -120, 50))
        pin = cyl_x(6, xu - 42, xu + 42, z=15)
        arm = box(xu - 25, xu + 25, -555, -31, -50, 0).cut(
            box(xu - 22, xu + 22, -560, -30, -47, -3))
        stop = box(xu - 25, xu + 25, -555, -545, 0, 40)
        parts += [(upright, "#2f5d8a", 1.0), (foot, "#2f5d8a", 1.0),
                  (sleeve, "#c0392b", 1.0), (pin, STEEL, 1.0),
                  (arm, "#c0392b", 1.0), (stop, "#c0392b", 1.0)]
        x0, x1 = sorted((s * 660, s * 1100))
        parts.append((cyl_x(25, x0, x1, y=yb, z=14), STEEL, 1.0))
        x = 680
        for r, t in ((225, 50), (225, 50), (225, 50), (160, 30)):
            a, b = (x, x + t) if s > 0 else (-x - t, -x)
            parts.append((cyl_x(r, a, b, y=yb, z=14).cut(
                cyl_x(26, a - 1, b + 1, y=yb, z=14)), "#30343a", 1.0))
            x += t
    bar = cyl_x(14, -660, 660, y=yb, z=14)
    parts.append((bar, STEEL, 1.0))
    save_cad(parts, "hw2-p1-safety-arm")

    def ann(ax):
        leader(ax, (575, -250, 0), (575, -170, 300), "safety arm",
               va="bottom")
        leader(ax, (575, -550, 40), (575, -720, 470), "stop", va="bottom")
        leader(ax, (575, -31, 40), (575, 60, 420), "sleeve", va="bottom")
        dim(ax, (550, -31, -50), (550, yb, -50), "500 mm", (0, 0, -250))
        return np.array([-1110, -780, -720]), np.array([1110, 360, 520])

    render(parts, "hw2-p1-safety-arm", elev=16, azim=-150, annotate=ann,
           size=(9, 5.0), max_edge=60.0, tol=1.0)


MODELS = [pump_handle, hand_truck_axle, pallet, boom, tie_bar, skin_crack,
          safety_arm]

if __name__ == "__main__":
    wanted = sys.argv[1:]
    for f in MODELS:
        if not wanted or f.__name__ in wanted:
            f()
