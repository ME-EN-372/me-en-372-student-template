"""Build the Week 11 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure). Labels use plain leader lines; arrows are
forces. No sentences are drawn into the images: captions live in the pages.
The helpers are the ones in Week 2's make_cad_figures.py.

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
           annotate=None, pad=0.02, max_edge=30.0):
    tris, colors = [], []
    L = np.array(light) / np.linalg.norm(light)
    for wp, color, alpha in parts:
        t = tri_mesh(wp, max_edge=max_edge)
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




def cyl_z(r, z0, z1, x=0.0, y=0.0):
    """Solid cylinder parallel to z from z0 to z1, axis through (x, y)."""
    return cq.Workplane("XY").circle(r).extrude(z1 - z0).translate((x, y, z0))


def ring_x(r_out, r_in, x0, x1):
    """Tube on the x axis from x0 to x1."""
    return cyl_x(r_out, x0, x1).cut(cyl_x(r_in, x0 - 1, x1 + 1))


def solid(shape):
    return cq.Workplane("XY").add(shape)


def dashed(ax, p0, p1, color=INK):
    ax.plot(*zip(p0, p1), color=color, lw=1.2, ls=(0, (5, 3)), zorder=10)


# ------------------------------------------------------------- L29 Example 1
def thrust_collar():
    """Solid 50 mm pump shaft carrying an impeller at its right end, with a
    collar 80 mm OD and 20 mm long shrunk on against a 50 x 90 x 20 ball
    bearing. The axial thrust pushes the shaft toward +x; the collar carries
    it into the bearing's inner ring."""
    shaft = cyl_x(25, -60, 300)
    collar = ring_x(40, 25, 100, 120)
    inner = ring_x(31, 25, 120, 140)
    outer = ring_x(45, 39, 120, 140)
    balls = None
    for k in range(11):
        a = 2 * np.pi * k / 11
        b = (cq.Workplane("XY").sphere(5.4)
             .translate((130, 35 * np.cos(a), 35 * np.sin(a))))
        balls = b if balls is None else balls.union(b)
    impeller = cyl_x(32, 250, 300).union(cyl_x(95, 270, 280))
    for k in range(6):
        vane = box(250, 270, -4, 4, 30, 92).rotate((0, 0, 0), (1, 0, 0), 60 * k)
        impeller = impeller.union(vane)
    impeller = impeller.cut(cyl_x(25, 240, 310))
    parts = [
        (shaft, "#b8c0c8", 1.0),
        (collar, "#5b7fa6", 1.0),
        (inner, "#6b7280", 1.0),
        (outer, "#6b7280", 1.0),
        (balls, "#374151", 1.0),
        (impeller, "#9a7b4f", 1.0),
    ]
    save_cad(parts, "l29-ex1-thrust-collar")

    def ann(ax):
        ax.quiver(-180, 0, 0, 110, 0, 0, color=FORCE, lw=2.2,
                  arrow_length_ratio=0.22, zorder=12)
        ax.text(-150, 0, 14, "8.0 kN", color=FORCE, ha="center",
                va="bottom", zorder=13, fontweight="bold")
        leader(ax, (110, 0, 40), (60, -40, 125), "collar", ha="right",
               va="bottom")
        leader(ax, (130, 0, 45), (175, -40, 125), "ball bearing", va="bottom")
        leader(ax, (20, 0, -25), (30, -40, -110), "shaft, 50 mm", va="top")
        leader(ax, (275, 0, -95), (290, -40, -140), "impeller", va="top")
        return np.array([-200, -100, -150]), np.array([320, 100, 140])

    render(parts, "l29-ex1-thrust-collar", elev=16, azim=-62, annotate=ann,
           size=(9, 4.4))


# ------------------------------------------------------------- L29 Example 2
def bushing():
    """Aluminum gearbox wall with a boss 60 mm OD and 30 mm bore, and a
    bronze bushing 30 mm OD, 24 mm bore and 20 mm long pressed into the
    boss. A quarter is cut away to show the bushing in section."""
    wall = box(0, 10, -55, 55, -45, 45)
    boss = cyl_x(30, 0, 30)
    housing = wall.union(boss).cut(cyl_x(15, -5, 35))
    bush = ring_x(15, 12, 10, 30)
    cutter = box(10, 40, 0, 35, 0, 35)
    housing = housing.cut(cutter)
    bush = bush.cut(cutter)
    parts = [
        (housing, "#a9b4c0", 1.0),
        (bush, "#b0793a", 1.0),
    ]
    save_cad(parts, "l29-ex2-bushing")

    def ann(ax):
        leader(ax, (30, 21, -21), (60, 60, -75), "aluminum housing",
               va="top")
        leader(ax, (20, 13.5, 0), (60, 60, 60), "bronze bushing",
               va="bottom")
        return np.array([-10, -60, -90]), np.array([90, 90, 75])

    render(parts, "l29-ex2-bushing", elev=24, azim=40, annotate=ann,
           size=(7, 4.6), max_edge=8.0)


# ------------------------------------------------------------- L30 Example 1
def hoist_hook():
    """Hook bent from 25 mm round bar. Center of curvature of the bowl at the
    origin, bowl centerline radius r_c = 37.5 mm (inner radius 25 mm). The
    shank and the eye sit on the vertical load line through the center of
    curvature; an S-bend carries the bar out to the back of the bowl."""
    rc, drop, z0 = 37.5, 60.0, 60.0
    phi = 2 * np.arctan(rc / drop)
    R = drop / (2 * np.sin(phi))
    c1 = np.array([R, z0])
    m1 = c1 + R * np.array([np.cos(np.pi + phi / 2), np.sin(np.pi + phi / 2)])
    J = c1 + R * np.array([np.cos(np.pi + phi), np.sin(np.pi + phi)])
    c2 = np.array([rc - R, 0.0])
    aJ = np.arctan2(J[1] - c2[1], J[0] - c2[0])
    m2 = c2 + R * np.array([np.cos(aJ / 2), np.sin(aJ / 2)])
    path = (cq.Workplane("XZ").moveTo(0, 130).lineTo(0, z0)
            .threePointArc(tuple(m1), tuple(J))
            .threePointArc(tuple(m2), (rc, 0))
            .threePointArc((0, -rc), (-rc, 0))
            .lineTo(-rc, 22))
    bar = (cq.Workplane("XY").workplane(offset=130).circle(12.5)
           .sweep(path, transition="round"))
    tip = cq.Workplane("XY").sphere(12.5).translate((-rc, 0, 22))
    eye = solid(cq.Solid.makeTorus(22, 10, cq.Vector(0, 0, 152),
                                   cq.Vector(0, 1, 0)))
    hook = bar.union(tip).union(eye)
    parts = [(hook, "#6b7280", 1.0)]
    save_cad(parts, "l30-ex1-hoist-hook")

    def ann(ax):
        dashed(ax, (20, -20, 0), (58, -20, 0), color="#b91c1c")
        ax.text(62, -20, 0, "A", color="#b91c1c", ha="left", va="center",
                fontweight="bold", zorder=11)
        ax.text(19, -20, 0, "A", color="#b91c1c", ha="right", va="center",
                fontweight="bold", zorder=11)
        ax.text(0, -20, 0, "+", color=INK, ha="center", va="center",
                fontsize=13, zorder=11)
        leader(ax, (0, -20, 0), (-90, -20, 55), "center of curvature",
               ha="right")
        force(ax, (0, -20, -52), (0, 0, -70), "5.0 kN")
        return np.array([-120, -40, -135]), np.array([90, 20, 185])

    render(parts, "l30-ex1-hoist-hook", elev=8, azim=-80, annotate=ann,
           size=(6, 6.4))


# ------------------------------------------------------------- L30 Example 2
def shelf_bracket():
    """Flat bar 40 mm wide and 6 mm thick, bent 90 degrees with an inner
    radius of 6 mm. The back face of the vertical leg is on the wall (x = 0);
    the center of curvature of the bend is at x = 12 mm, z = 0. The
    horizontal arm runs out to x = 170 mm. The shelf load is drawn 120 mm
    out from the wall."""
    c45 = np.cos(np.pi / 4)
    bracket = (cq.Workplane("XZ").moveTo(0, -150).lineTo(6, -150).lineTo(6, 0)
               .threePointArc((12 - 6 * c45, 6 * c45), (12, 6))
               .lineTo(170, 6).lineTo(170, 12).lineTo(12, 12)
               .threePointArc((12 - 12 * c45, 12 * c45), (0, 0)).close()
               .extrude(20, both=True))
    wall = box(-25, 0, -90, 90, -200, 70)
    screws = cyl_x(5, 6, 10).translate((0, 0, -45)).union(
        cyl_x(5, 6, 10).translate((0, 0, -115)))
    parts = [
        (wall, "#e5e7eb", 1.0),
        (bracket, "#4b5563", 1.0),
        (screws, "#9ca3af", 1.0),
    ]
    save_cad(parts, "l30-ex2-shelf-bracket")

    def ann(ax):
        force(ax, (120, 0, 95), (0, 0, -80), "200 N")
        leader(ax, (7.5, -20, 1.5), (60, -20, -70), "inner bend radius 6 mm",
               va="top")
        leader(ax, (-12, -60, -170), (-12, -110, -235), "wall", ha="center",
               va="top")
        return np.array([-30, -120, -250]), np.array([180, 90, 110])

    render(parts, "l30-ex2-shelf-bracket", elev=10, azim=-62, annotate=ann,
           size=(7.5, 5.6))


# ------------------------------------------------------------- L31 Example 1
def lead_screw():
    """3D printer Z axis: a NEMA 17 stepper (42 mm square) at the base, a
    coupler, a vertical TR8 x 8 lead screw from z = 60 to z = 360 mm turning
    in a ball bearing at the top, and a flanged brass nut carrying the X
    gantry at z = 200 mm. A 20 mm square frame rail stands beside it."""
    motor = box(-21, 21, -21, 21, 0, 40)
    mount = box(-75, 25, -25, 25, 40, 45).cut(cyl_z(12, 38, 48))
    coupler = cyl_z(10, 45, 70)
    screw = cyl_z(4, 60, 360)
    nut = cyl_z(11, 200, 203.5).union(cyl_z(5.1, 203.5, 218)).cut(
        cyl_z(4.2, 195, 225))
    carriage = box(-25, 60, -25, 25, 196, 200).cut(cyl_z(6, 190, 205))
    beam = box(45, 300, -10, 10, 180, 200)
    head = box(180, 225, -28, 28, 150, 215)
    rail = box(-75, -55, -10, 10, 0, 380)
    top = box(-75, 18, -18, 18, 350, 365).cut(cyl_z(4.5, 345, 370))
    bearing = cyl_z(11, 350, 365).cut(cyl_z(4, 345, 370))
    parts = [
        (rail, "#9ca3af", 1.0),
        (motor, "#2f3640", 1.0),
        (mount, "#6b7280", 1.0),
        (coupler, "#b8c0c8", 1.0),
        (screw, "#c4ccd4", 1.0),
        (top, "#6b7280", 1.0),
        (bearing, "#374151", 1.0),
        (carriage, "#5b7fa6", 1.0),
        (nut, "#c9a227", 1.0),
        (beam, "#9ca3af", 1.0),
        (head, "#5b7fa6", 1.0),
    ]
    save_cad(parts, "l31-ex1-lead-screw")

    def ann(ax):
        force(ax, (150, -30, 175), (0, 0, -90), "20 N")
        leader(ax, (0, -21, 20), (60, -60, -25), "stepper motor", va="top")
        leader(ax, (0, -4, 290), (60, -60, 300), "lead screw, TR8 × 8")
        leader(ax, (0, -11, 210), (-60, -60, 255), "brass nut", ha="right")
        leader(ax, (250, -10, 200), (270, -60, 260), "X gantry", va="bottom")
        return np.array([-130, -70, -40]), np.array([310, 40, 390])

    render(parts, "l31-ex1-lead-screw", elev=12, azim=-62, annotate=ann,
           size=(7, 6.6))


# ------------------------------------------------------------- L31 Example 2
def pump_cover():
    """Pump casing 270 mm across with a flange, and a round cover 280 mm
    across and 20 mm thick held by eight M16 bolts on a 230 mm bolt circle.
    One bolt is drawn lifted out above its hole."""
    rb = 115.0
    angles = [2 * np.pi * k / 8 + np.pi / 8 for k in range(8)]
    casing = (cyl_z(135, 0, 100).union(cyl_z(140, 100, 125))
              .union(cyl_x(40, 100, 230).translate((0, 0, 50)))
              .cut(cyl_x(30, 140, 240).translate((0, 0, 50))))
    cover = cyl_z(140, 125, 145).union(cyl_z(45, 145, 160))
    for a in angles:
        x, y = rb * np.cos(a), rb * np.sin(a)
        casing = casing.cut(cyl_z(8, 95, 126, x, y))
        cover = cover.cut(cyl_z(9, 120, 150, x, y))

    def bolt(x, y, z_under_head):
        head = (cq.Workplane("XY").polygon(6, 24 / np.cos(np.pi / 6))
                .extrude(10).translate((x, y, z_under_head)))
        return head.union(cyl_z(8, z_under_head - 45, z_under_head, x, y))

    bolts = None
    for k, a in enumerate(angles):
        x, y = rb * np.cos(a), rb * np.sin(a)
        b = bolt(x, y, 200.0 if k == 5 else 145.0)
        bolts = b if bolts is None else bolts.union(b)
    parts = [
        (casing, "#6b7280", 1.0),
        (cover, "#9ca3af", 1.0),
        (bolts, "#374151", 1.0),
    ]
    save_cad(parts, "l31-ex2-pump-cover")
    lx, ly = rb * np.cos(angles[5]), rb * np.sin(angles[5])

    def ann(ax):
        leader(ax, (lx, ly - 12, 205), (lx - 60, ly - 80, 280),
               "M16 × 2, class 8.8", ha="right", va="bottom")
        leader(ax, (-131, -48, 135), (-250, -110, 175), "cover", ha="right")
        leader(ax, (-80, -110, 40), (-170, -200, -20), "casing", ha="right")
        return np.array([-300, -220, -40]), np.array([240, 160, 320])

    render(parts, "l31-ex2-pump-cover", elev=26, azim=-58, annotate=ann,
           size=(8, 6))


if __name__ == "__main__":
    import sys
    todo = sys.argv[1:] or ["thrust_collar", "bushing", "hoist_hook",
                            "shelf_bracket", "lead_screw", "pump_cover"]
    for name in todo:
        globals()[name]()
