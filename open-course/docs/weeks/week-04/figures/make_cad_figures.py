"""Build the Week 4 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure), with the same renderer as Week 2. Labels use
plain leader lines; arrows are forces. No sentences are drawn into the images:
captions live in the pages.

Run:  python make_cad_figures.py
(CadQuery needs libGL and libX11; on Ubuntu, sudo apt-get install -y libgl1
libx11-6.)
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
STEEL, DARK, MID, BLUE = "#b8c0c8", "#4b5563", "#6b7280", "#5b7fa6"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})


# ------------------------------------------------------------ primitives
def cyl_x(r, x0, x1, y=0.0, z=0.0):
    """Solid cylinder on a line parallel to x, from x0 to x1."""
    return (cq.Workplane("YZ").center(y, z).circle(r).extrude(x1 - x0)
            .translate((x0, 0, 0)))


def tube_x(ro, ri, x0, x1):
    return cyl_x(ro, x0, x1).cut(cyl_x(ri, x0 - 1, x1 + 1))


def cyl_y(r, y0, y1, x=0.0, z=0.0):
    """Solid cylinder parallel to y from y0 to y1, axis through (x, z)."""
    return (cq.Workplane("XZ").center(x, z).circle(r).extrude(-(y1 - y0))
            .translate((0, y0, 0)))


def cyl_z(r, z0, z1, x=0.0, y=0.0):
    return (cq.Workplane("XY").center(x, y).circle(r).extrude(z1 - z0)
            .translate((0, 0, z0)))


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0).translate(
        ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))


def toothed_disk_x(r_root, r_tip, n, x0, x1, bore=0.0):
    """A spur gear or sprocket blank with n plain trapezoid teeth, axis on x."""
    pts = []
    for k in range(n):
        a0 = 2 * math.pi * k / n
        da = 2 * math.pi / n
        for frac, r in ((0.0, r_root), (0.18, r_tip), (0.42, r_tip), (0.6, r_root)):
            a = a0 + frac * da
            pts.append((r * math.cos(a), r * math.sin(a)))
    body = cq.Workplane("YZ").polyline(pts).close().extrude(x1 - x0).translate((x0, 0, 0))
    if bore:
        body = body.cut(cyl_x(bore, x0 - 1, x1 + 1))
    return body


def ball_bearing_x(r_out, r_in, x0, x1):
    outer = tube_x(r_out, r_out - 0.28 * (r_out - r_in), x0, x1)
    inner = tube_x(r_in + 0.28 * (r_out - r_in), r_in, x0, x1)
    return outer.union(inner)


# ------------------------------------------------------------ rendering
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
           annotate=None, pad=0.02, max_edge=30.0, tol=0.6):
    tris, colors = [], []
    L = np.array(light) / np.linalg.norm(light)
    for wp, color, alpha in parts:
        t = tri_mesh(wp, tol=tol, max_edge=max_edge)
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        shade = 0.38 + 0.62 * np.clip(np.abs(n @ L), 0, 1)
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


def force(ax, tail, vec, text, side="right", at=0.55):
    ax.quiver(*tail, *vec, color=FORCE, lw=2.2, arrow_length_ratio=0.22,
              zorder=12)
    tip = np.array(tail) + at * np.array(vec)
    ax.text(*tip, ("  " + text) if side == "right" else (text + "  "),
            color=FORCE, ha="left" if side == "right" else "right",
            va="center", zorder=13, fontweight="bold")


def dim(ax, p0, p1, text, tick=(0, 0, 12), off=(0, 0, -16), ha="center", va="top"):
    p0, p1, tick = np.array(p0, float), np.array(p1, float), np.array(tick, float)
    ax.plot(*zip(p0, p1), color=INK, lw=0.9, zorder=10)
    for p in (p0, p1):
        ax.plot(*zip(p - tick, p + tick), color=INK, lw=0.9, zorder=10)
    mid = (p0 + p1) / 2 + np.array(off, float)
    ax.text(*mid, text, color=INK, ha=ha, va=va, zorder=11)


def torque(ax, x0, R, text, sense=1, th0=-50.0, th1=220.0, ha="left", below=False):
    """Curved arrow for a torque about the x axis; sense +1 follows the
    right-hand rule about +x."""
    th = np.radians(np.linspace(th0, th1, 80))
    if sense < 0:
        th = th[::-1]
    y, z = R * np.cos(th), R * np.sin(th)
    ax.plot(np.full_like(y, x0), y, z, color=FORCE, lw=2.0, zorder=12)
    d = np.array([0.0, y[-1] - y[-6], z[-1] - z[-6]])
    d *= 0.3 * R / np.linalg.norm(d)
    ax.quiver(x0, y[-1] - d[1], z[-1] - d[2], 0, d[1], d[2], color=FORCE,
              lw=2.0, arrow_length_ratio=0.9, zorder=13)
    ax.text(x0, 0, (-1.3 if below else 1.25) * R,
            ("  " + text) if ha == "left" else (text + "  "),
            color=FORCE, ha=ha, va="top" if below else "bottom",
            fontweight="bold", zorder=13)


# ======================================================= L8, Example 1
def gokart_axle():
    """Go-kart live rear axle: solid 25 mm, outboard flange bearing at x = 0,
    wheel centered 150 mm outboard (x = 150), sprocket inboard."""
    axle = cyl_x(12.5, -260, 205)
    bearing = (cyl_x(34, -14, 14).union(box(-6, 6, -62, 62, -62, 62))
               .cut(cyl_x(12.5, -20, 20)))
    frame = box(-30, 30, -70, 70, -115, -62)
    hub = cyl_x(42, 120, 200).cut(cyl_x(12.5, 110, 210))
    rim = cyl_x(95, 80, 220).cut(cyl_x(80, 70, 230)).union(
        cyl_x(95, 145, 155).cut(cyl_x(42, 140, 160)))
    tire = cyl_x(140, 72, 228).edges().fillet(38).cut(cyl_x(95, 60, 240))
    sprocket = toothed_disk_x(66, 74, 40, -232, -226, bore=12.5)
    parts = [
        (frame, DARK, 1.0),
        (bearing, MID, 1.0),
        (axle, STEEL, 1.0),
        (sprocket, BLUE, 1.0),
        (hub, MID, 1.0),
        (rim, "#9aa3ad", 1.0),
        (tire, "#2b2b2b", 1.0),
    ]
    save_cad(parts, "l8-ex1-gokart-axle")

    def ann(ax):
        force(ax, (150, 0, -330), (0, 0, 170), "F = 1.0 kN")
        dim(ax, (0, -150, -185), (150, -150, -185), "150 mm", tick=(0, 0, 10))
        leader(ax, (0, -40, 60), (-60, -120, 170), "bearing", ha="right")
        leader(ax, (-229, -40, 66), (-250, -110, 160), "sprocket", ha="right")
        leader(ax, (150, -20, 140), (230, -60, 205), "wheel", va="bottom")
        return np.array([-300, -200, -340]), np.array([300, 160, 230])

    render(parts, "l8-ex1-gokart-axle", elev=12, azim=-62, annotate=ann,
           size=(9, 4.8))


# ======================================================= L8, Example 2
def air_tank():
    """Air-compressor receiver: 300 mm mean diameter shell, 600 mm long
    between hemispherical heads, on two saddles; gauges G1 and G2 on the
    shell between the saddles, G2 turned 30 degrees from the tank's axis."""
    shell = cyl_x(150, -300, 300)
    heads = cq.Workplane().sphere(150).translate((-300, 0, 0)).union(
        cq.Workplane().sphere(150).translate((300, 0, 0)))
    tank = shell.union(heads)
    saddles = None
    for x0 in (-200, 200):
        s = box(x0 - 20, x0 + 20, -120, 120, -190, -60).cut(cyl_x(150, x0 - 30, x0 + 30))
        saddles = s if saddles is None else saddles.union(s)
    feet = box(-240, -160, -140, 140, -200, -190).union(box(160, 240, -140, 140, -200, -190))
    gauge1 = box(-90, -60, -152, -149, -15, 15)
    gauge2 = box(80, 105, -152, -149, -12.5, 12.5).rotate(
        (92.5, -150, 0), (92.5, -151, 0), 30)
    port = cyl_z(14, 140, 185, x=-150)
    parts = [
        (tank, "#8fa3b8", 1.0),
        (saddles.union(feet), DARK, 1.0),
        (port, MID, 1.0),
        (gauge1, "#b84f32", 1.0),
        (gauge2, "#b84f32", 1.0),
    ]
    save_cad(parts, "l8-ex2-air-tank")

    def ann(ax):
        leader(ax, (-75, -152, -15), (-75, -330, -265), "G1", ha="center", va="top")
        leader(ax, (92, -152, -14), (250, -330, -265), "G2, turned 30°", ha="center", va="top")
        ax.quiver(-20, -165, 60, 120, 0, 0, color=INK, lw=1.2, arrow_length_ratio=0.18, zorder=12)
        ax.text(110, -165, 60, "  x", color=INK, va="center", zorder=13)
        ax.quiver(-20, -165, 60, 0, 0, 90, color=INK, lw=1.2, arrow_length_ratio=0.2, zorder=12)
        ax.text(-20, -165, 160, "y", color=INK, ha="center", va="bottom", zorder=13)
        return np.array([-460, -340, -280]), np.array([460, 170, 200])

    render(parts, "l8-ex2-air-tank", elev=14, azim=-72, annotate=ann,
           size=(9, 4.4), max_edge=20.0, tol=0.25)


# ======================================================= L9 presentation
def mixer_shaft():
    """Stand-mixer gearbox output shaft: 10 mm, bearing 1 (x = -50) and
    bearing 2 (x = 0), spur gear (pitch radius 20 mm) 30 mm outboard of
    bearing 2."""
    shaft = cyl_x(5, -66, 40)
    brg_a = ball_bearing_x(13, 5, -54, -46)
    brg_b = ball_bearing_x(13, 5, -4, 4)
    housing = (box(-62, 8, -26, 26, -26, -16).union(box(-62, -56, -26, 26, -26, 22))
               .union(box(2, 8, -26, 26, -26, 22)))
    gear = toothed_disk_x(18.5, 21.5, 24, 26, 34, bore=5)
    parts = [
        (housing, DARK, 1.0),
        (brg_a, MID, 1.0),
        (brg_b, MID, 1.0),
        (shaft, STEEL, 1.0),
        (gear, BLUE, 1.0),
    ]
    save_cad(parts, "l9-ex1-mixer-shaft")

    def ann(ax):
        # the teeth mesh at the near side of the gear, so the tangential
        # force points down there, and the radial force (L9 deck) is sideways
        force(ax, (30, -20, 62), (0, 0, -60), r"$F_t = 300$ N", at=0.3)
        dim(ax, (0, -30, -34), (30, -30, -34), "30 mm", tick=(0, 0, 3))
        leader(ax, (-50, -10, 0), (-80, -40, -45), "bearing 1", ha="right")
        leader(ax, (0, 0, 13), (-6, -20, 40), "bearing 2", ha="right")
        leader(ax, (34, 0, -16), (70, 0, -40), "gear,\npitch radius 20 mm", va="top")
        return np.array([-150, -45, -60]), np.array([200, 45, 66])

    render(parts, "l9-ex1-mixer-shaft", elev=16, azim=-58, annotate=ann,
           size=(8.5, 4.6), max_edge=4.0, tol=0.15)


# ======================================================= L9, Example 1
def washer_shaft():
    """Front-loading washer drum shaft: solid 25 mm, drum-side bearing at
    x = 0, pulley-side bearing at x = 120, pulley (pitch radius 150 mm) at
    x = 150; the drum and wet laundry act at x = -180. Near half of the drum
    and of the bearing housing cut away to show the shaft."""
    near = box(-400, 200, -400, 0, -400, 400)
    drum = (tube_x(240, 235, -330, -52).union(cyl_x(240, -58, -52))
            .union(cyl_x(30, -70, -58)))
    for k in range(3):
        arm = box(-70, -58, -6, 6, 20, 220).rotate((0, 0, 0), (1, 0, 0), 120 * k + 90)
        drum = drum.union(arm)
    drum = drum.cut(near)
    shaft = cyl_x(12.5, -70, 166)
    housing = (tube_x(46, 30, -14, 134).union(tube_x(110, 30, -22, -14))).cut(near)
    brg_a = ball_bearing_x(30, 12.5, -8, 8)
    brg_b = ball_bearing_x(30, 12.5, 112, 128)
    pulley = cyl_x(156, 143, 157).cut(cyl_x(140, 140, 160)).union(
        cyl_x(24, 140, 160))
    for k in range(5):
        spoke = box(146, 154, -7, 7, 20, 142).rotate((0, 0, 0), (1, 0, 0), 72 * k)
        pulley = pulley.union(spoke)
    pulley = pulley.cut(cyl_x(12.5, 130, 170))
    belt = (tube_x(160, 156, 144, 156).cut(box(130, 170, -200, 200, -200, 0))
            .union(box(144, 156, -160, -156, -210, 0))
            .union(box(144, 156, 156, 160, -210, 0)))
    parts = [
        (drum, "#9aa7b4", 1.0),
        (housing, DARK, 1.0),
        (brg_a, MID, 1.0),
        (brg_b, MID, 1.0),
        (shaft, STEEL, 1.0),
        (pulley, BLUE, 1.0),
        (belt, "#2b2b2b", 1.0),
    ]
    save_cad(parts, "l9-ex1-washer-shaft")

    def ann(ax):
        force(ax, (-180, 0, 0), (0, 0, -150), "W", at=1.0)
        force(ax, (150, -158, -210), (0, 0, -80), r"$F_1$", side="left", at=1.0)
        force(ax, (150, 158, -210), (0, 0, -80), r"$F_2$", at=1.0)
        for x0, x1, t, o, h, v in ((-180, 0, "180 mm", (0, 0, -22), "center", "top"),
                                   (0, 120, "120 mm", (0, 0, 22), "center", "bottom"),
                                   (120, 150, "30 mm", (30, 0, -22), "left", "top")):
            dim(ax, (x0, 0, -460), (x1, 0, -460), t, tick=(0, 0, 14),
                off=o, ha=h, va=v)
        leader(ax, (-250, 60, 236), (-300, 20, 320), "drum and wet laundry", ha="center", va="bottom")
        leader(ax, (0, -20, 26), (40, -60, 200), "", va="bottom")
        leader(ax, (120, -20, 26), (40, -60, 200), "bearings", ha="center", va="bottom")
        leader(ax, (150, 0, 158), (210, 0, 265), "pulley, pitch\nradius 150 mm", va="bottom")
        return np.array([-420, -330, -520]), np.array([380, 330, 360])

    render(parts, "l9-ex1-washer-shaft", elev=12, azim=-76, annotate=ann,
           size=(9, 5.4), max_edge=14.0, tol=0.3)


# ======================================================= L9, Example 2
def pump_shaft():
    """End-suction centrifugal pump: 20 mm shaft in a bearing bracket
    (bearings at x = -120 and x = 0), impeller 60 mm outboard of bearing B."""
    shaft = cyl_x(10, -150, 72)
    bracket = (tube_x(42, 26, -135, 15).union(box(-135, 15, -60, 60, -70, -50))
               .union(box(-135, 15, -10, 10, -50, -30)))
    brg_a = ball_bearing_x(26, 10, -128, -112)
    brg_b = ball_bearing_x(26, 10, -8, 8)
    back = cyl_x(75, 50, 56).cut(cyl_x(10, 40, 60))
    hubp = cyl_x(18, 40, 66).cut(cyl_x(10, 30, 70))
    vanes = None
    for k in range(6):
        v = box(56, 70, -3, 3, 20, 72).rotate((0, 0, 0), (1, 0, 0), 60 * k + 15)
        vanes = v if vanes is None else vanes.union(v)
    front = cyl_x(75, 70, 74).cut(cyl_x(34, 60, 80))
    parts = [
        (bracket, DARK, 1.0),
        (brg_a, MID, 1.0),
        (brg_b, MID, 1.0),
        (shaft, STEEL, 1.0),
        (back.union(hubp).union(vanes), "#a0782f", 1.0),
        (front, "#c49a45", 1.0),
    ]
    save_cad(parts, "l9-ex2-pump-shaft")

    def ann(ax):
        force(ax, (60, 0, 175), (0, 0, -90), r"$F_r = 500$ N")
        force(ax, (95, 0, 0), (70, 0, 0), r"$F_a = 2.5$ kN", at=1.0)
        dim(ax, (0, -90, -95), (60, -90, -95), "60 mm", tick=(0, 0, 8))
        leader(ax, (-60, -36, 24), (-110, -110, 130), "bearing housing", ha="right", va="bottom")
        leader(ax, (62, -60, -40), (120, -120, -120), "impeller")
        return np.array([-220, -140, -150]), np.array([260, 90, 190])

    render(parts, "l9-ex2-pump-shaft", elev=14, azim=-60, annotate=ann,
           size=(9, 4.8), max_edge=12.0, tol=0.3)


# ======================================================= L10 presentation
def robot_wrist():
    """Robot wrist stub shaft: solid 30 mm, 120 mm from the housing face to
    the coupler flange at its end."""
    housing = box(-60, 0, -80, 80, -80, 80).cut(cyl_x(15, -70, 5))
    collar = cyl_x(26, -4, 0)
    shaft = cyl_x(15, -50, 120)
    flange = cyl_x(34, 120, 134).cut(cyl_x(6, 115, 140, y=20)).cut(
        cyl_x(6, 115, 140, y=-20))
    parts = [
        (housing, DARK, 1.0),
        (collar, MID, 1.0),
        (shaft, STEEL, 1.0),
        (flange, BLUE, 1.0),
    ]
    save_cad(parts, "l10-ex1-robot-wrist")

    def ann(ax):
        force(ax, (127, 0, 160), (0, 0, -110), "F = 4.0 kN")
        force(ax, (136, 0, 0), (80, 0, 0), r"$F_a = 8.0$ kN", at=1.0)
        dim(ax, (0, -60, -60), (120, -60, -60), "120 mm", tick=(0, 0, 8))
        leader(ax, (100, -10, -14), (150, -40, -125), "stub shaft, solid, 30 mm")
        leader(ax, (127, -20, -30), (190, -60, -70), "coupler, T = 150 N m")
        return np.array([-80, -120, -140]), np.array([380, 90, 170])

    render(parts, "l10-ex1-robot-wrist", elev=16, azim=-58, annotate=ann,
           size=(9, 4.6), max_edge=12.0, tol=0.3)


# ======================================================= L10, Example 1
def rotary_actuator():
    """Helical hydraulic rotary actuator: barrel 105 mm outside, 85 mm bore,
    from x = 0 to x = 240, foot flange at x = 0 bolted to the frame, output
    flange at x = 240. A quarter of the barrel is cut away to show the bore;
    point A is on the bore at x = 120, seen through the cut."""
    quarter = box(20, 228, -80, 0, 0, 80)
    barrel = tube_x(52.5, 42.5, 0, 240).cut(quarter)
    foot = box(-16, 0, -80, 80, -80, 80).cut(cyl_x(42.5, -30, 10))
    for y in (-60, 60):
        for z in (-60, 60):
            foot = foot.cut(cyl_x(7, -30, 10, y=y, z=z))
    cap = tube_x(52.5, 22, 240, 252)
    shaft = cyl_x(20, -10, 270)
    piston = tube_x(42.5, 20, 150, 200).cut(quarter)
    out = cyl_x(62, 270, 284)
    for k in range(6):
        a = math.radians(60 * k + 30)
        out = out.cut(cyl_x(6, 260, 290, y=46 * math.cos(a), z=46 * math.sin(a)))
    parts = [
        (foot, DARK, 1.0),
        (barrel, "#8fa3b8", 1.0),
        (piston, "#a0782f", 1.0),
        (shaft, STEEL, 1.0),
        (cap, MID, 1.0),
        (out, BLUE, 1.0),
    ]
    save_cad(parts, "l10-ex1-actuator")

    def ann(ax):
        ax.scatter([120], [25], [34.4], s=30, color="#b84f32", zorder=14)
        leader(ax, (120, 25, 34.4), (170, -30, 185), "A, on the bore", va="bottom")
        leader(ax, (70, 5, 33), (20, -50, 185), "oil, p = 21 MPa", ha="right", va="bottom")
        leader(ax, (200, -50, -35), (230, -120, -150), "barrel, 105 mm\noutside, 85 mm bore", va="top")
        leader(ax, (-8, -70, -70), (-40, -120, -160), "foot, bolted\nto the frame", ha="right", va="top")
        torque(ax, 284, 78, "T = 4.0 kN m", sense=1)
        return np.array([-260, -180, -230]), np.array([540, 100, 230])

    render(parts, "l10-ex1-actuator", elev=18, azim=-58, annotate=ann,
           size=(9, 4.8), max_edge=10.0, tol=0.25)


# ======================================================= L10, Example 2
def sprocket_stub():
    """Motorcycle countershaft: 25 mm shaft, 6205-size bearing in the case
    wall (center plane x = 0), 15-tooth sprocket (pitch radius 35 mm)
    centered 15 mm outboard; the chain leaves the top of the sprocket."""
    shaft = cyl_x(12.5, -60, 30)
    brg = ball_bearing_x(26, 12.5, -7.5, 7.5)
    wall = tube_x(42, 26, -15, 7.5)
    spr = toothed_disk_x(31, 39, 15, 11, 19, bore=12.5)
    nut = cq.Workplane("YZ").polygon(6, 34).extrude(8).translate((21, 0, 0)).cut(cyl_x(8, 15, 35))
    links = None
    for k in range(6):
        y0 = -4 - 16 * k
        lk = box(11, 19, y0 - 14, y0, 30, 40)
        links = lk if links is None else links.union(lk)
    parts = [
        (wall, DARK, 1.0),
        (brg, MID, 1.0),
        (shaft, STEEL, 1.0),
        (spr, BLUE, 1.0),
        (nut, MID, 1.0),
        (links, "#2b2b2b", 1.0),
    ]
    save_cad(parts, "l10-ex2-sprocket")

    def ann(ax):
        force(ax, (15, -104, 35), (0, -60, 0), "F = 6.0 kN", side="left", at=1.0)
        dim(ax, (0, 0, -56), (15, 0, -56), "15 mm", tick=(0, 0, 5), off=(0, 0, -8))
        leader(ax, (-8, -30, -30), (-40, -90, -80), "bearing housing", ha="right")
        leader(ax, (15, 30, 25), (40, 90, 80), "sprocket,\npitch radius 35 mm", va="bottom")
        return np.array([-70, -215, -100]), np.array([130, 170, 105])

    render(parts, "l10-ex2-sprocket", elev=20, azim=-60, annotate=ann,
           size=(9, 5.0), max_edge=6.0, tol=0.2)


# ======================================================= Homework 3, P1
def lug_wrench():
    """Four-way lug wrench: solid 18 mm bars. The stem leaves the socket on
    the lug nut at x = 30 and crosses the side arms (y = +/-200) at x = 230,
    so s = 200 mm; the far end of the stem carries a fourth socket."""
    stem = cyl_x(9, 26, 430)
    arms = cyl_y(9, -200, 200, x=230)
    sock0 = tube_x(16, 11, -20, 30)
    sock_far = tube_x(13, 8, 426, 460)
    sock_y1 = cyl_y(14, 196, 226, x=230).cut(cyl_y(9.5, 200, 230, x=230))
    sock_y2 = cyl_y(15, -226, -196, x=230).cut(cyl_y(10.5, -230, -200, x=230))
    nut = cq.Workplane("YZ").polygon(6, 24).extrude(26).translate((-24, 0, 0))
    hub = cyl_x(70, -60, -24).union(cyl_x(30, -80, -60))
    parts = [
        (hub, "#7a838c", 1.0),
        (nut, "#9aa3ad", 1.0),
        (sock0.union(sock_far), MID, 1.0),
        (sock_y1.union(sock_y2), MID, 1.0),
        (stem.union(arms), STEEL, 1.0),
    ]
    save_cad(parts, "hw3-p1-lug-wrench")

    def ann(ax):
        force(ax, (230, 212, 160), (0, 0, -140), "F")
        dim(ax, (30, 0, 50), (230, 0, 50), "s = 200 mm", tick=(0, 0, 10),
            off=(30, 0, 14), va="bottom")
        dim(ax, (230, 0, -45), (230, -200, -45), "a = 200 mm", tick=(0, 0, 10),
            off=(0, 0, -48))
        leader(ax, (0, 0, 16), (-30, 0, 140), "socket on the lug nut")
        leader(ax, (340, -9, -6), (370, -90, -90), "stem")
        return np.array([-90, -260, -130]), np.array([480, 260, 175])

    render(parts, "hw3-p1-lug-wrench", elev=24, azim=-50, annotate=ann,
           size=(9, 5.0), max_edge=12.0, tol=0.3)


# ======================================================= Homework 3, P2
def oil_hole_shaft():
    """Hollow gearbox shaft, 40 mm outside and 32 mm inside diameter, with a
    3 mm radial oil hole through the top of the wall."""
    tube = tube_x(20, 16, -70, 70)
    hole = cyl_z(1.5, 0, 30)
    shaft = tube.cut(hole)
    parts = [(shaft, STEEL, 1.0)]
    save_cad(parts, "hw3-p2-oil-hole")

    def ann(ax):
        force(ax, (100, 0, 0), (50, 0, 0), r"$F_a = 4.0$ kN", at=1.0)
        force(ax, (-100, 0, 0), (-50, 0, 0), r"$F_a$", side="left", at=1.0)
        torque(ax, 84, 30, "T = 300 N m", sense=1)
        torque(ax, -84, 30, "T", sense=-1, ha="right", below=True)
        leader(ax, (0, 0, 20), (-10, 0, 62), "oil hole, 3 mm", ha="right", va="bottom")
        return np.array([-240, -45, -60]), np.array([240, 45, 75])

    render(parts, "hw3-p2-oil-hole", elev=26, azim=-62, annotate=ann,
           size=(9, 4.2), max_edge=4.0, tol=0.08)


# ======================================================= Homework 3, P3
def sign_post():
    """Street sign on a round steel post (60 mm outside, 4 mm wall) with a
    side arm; the sign's center is 2.5 m above the base and 1.2 m from the
    post's axis."""
    post = tube_x(30, 26, 0, 2950).rotate((0, 0, 0), (0, 1, 0), -90)
    base = box(-150, 150, -150, 150, -20, 0)
    arm = tube_x(24, 20, 0, 1560).translate((0, 0, 2860))
    sign = box(900, 1500, -2, 2, 2200, 2800)
    straps = box(1000, 1030, -6, 6, 2800, 2860).union(box(1370, 1400, -6, 6, 2800, 2860))
    parts = [
        (base, DARK, 1.0),
        (post, STEEL, 1.0),
        (arm, STEEL, 1.0),
        (straps, MID, 1.0),
        (sign, "#2f7d4f", 1.0),
    ]
    save_cad(parts, "hw3-p3-sign-post")

    def ann(ax):
        ax.quiver(1200, -1000, 2500, 0, 960, 0, color=FORCE, lw=2.2,
                  arrow_length_ratio=0.15, zorder=12)
        ax.text(1200, -1000, 2500, "F = 450 N  ", color=FORCE, ha="right",
                va="center", fontweight="bold", zorder=13)
        dim(ax, (-250, 0, 0), (-250, 0, 2500), "h = 2.5 m", tick=(40, 0, 0),
            off=(-60, 0, 0), ha="right", va="center")
        dim(ax, (0, 0, 3050), (1200, 0, 3050), "e = 1.2 m", tick=(0, 0, 40),
            off=(0, 0, 60), va="bottom")
        leader(ax, (30, 0, 1400), (330, 0, 1400), "post")
        leader(ax, (400, 0, 2850), (420, 0, 2600), "arm", va="top")
        leader(ax, (150, 0, 0), (450, 0, 250), "base")
        return np.array([-700, -1050, -40]), np.array([1650, 200, 3350])

    render(parts, "hw3-p3-sign-post", elev=16, azim=-58, annotate=ann,
           size=(6.5, 7.5), max_edge=60.0, tol=1.0)


# ======================================================= Homework 3, P4


if __name__ == "__main__":
    import sys
    jobs = [gokart_axle, air_tank, mixer_shaft, washer_shaft, pump_shaft,
            robot_wrist, rotary_actuator, sprocket_stub, lug_wrench,
            oil_hole_shaft, sign_post]
    names = sys.argv[1:]
    for job in jobs:
        if not names or job.__name__ in names:
            job()
