"""Build the Week 1 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure). Labels use plain leader lines; arrows are
forces. No sentences are drawn into the images: captions live in the pages.
The deck copies of the renders are written to docs/assets/figures/ with the
lecture number first (l1-..., l2-...).

Run:  python make_cad_figures.py
(CadQuery needs libGL and libX11; on Ubuntu, sudo apt-get install -y libgl1 libx11-6.)
"""
import shutil
from pathlib import Path

import cadquery as cq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[2] / "assets" / "figures"
INK = "#1f2933"
FORCE = "#1d4ed8"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})


def cyl(r, axis, a0, a1, c=(0.0, 0.0)):
    """Solid cylinder of radius r along axis 'x', 'y' or 'z' from a0 to a1;
    c is the position of its axis in the other two coordinates."""
    if axis == "x":
        return (cq.Workplane("YZ").center(*c).circle(r).extrude(a1 - a0)
                .translate((a0, 0, 0)))
    if axis == "y":
        return (cq.Workplane("XZ").center(*c).circle(r).extrude(-(a1 - a0))
                .translate((0, a0, 0)))
    return (cq.Workplane("XY").center(*c).circle(r).extrude(a1 - a0)
            .translate((0, 0, a0)))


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
           annotate=None, pad=0.02, max_edge=30.0, deck=None):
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
    if deck:
        shutil.copyfile(HERE / f"{stem}.png", ASSETS / deck)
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


def tilt(wp, deg):
    """Rotate about the y axis so that +x rises by deg degrees."""
    return wp.rotate((0, 0, 0), (0, 1, 0), -deg)


def tilt_pt(p, deg):
    a = np.radians(deg)
    x, y, z = p
    return (x * np.cos(a) - z * np.sin(a), y, x * np.sin(a) + z * np.cos(a))


# ------------------------------------------------------- L1 Example 1, winch
def winch():
    """Bow of a boat on a trailer, winched up bunks that slope 10 degrees.
    Units mm; x along the trailer toward the winch, z up (before tilting)."""
    deg = 10
    tongue = box(-1500, 900, -40, 40, -120, -40)
    cross = [box(x - 30, x + 30, -560, 560, -120, -60) for x in (-1300, -300)]
    bunks = [box(-1500, 200, y - 45, y + 45, -60, 0) for y in (-420, 420)]
    post = box(700, 760, -30, 30, -40, 700)
    brace = (cq.Workplane("XZ").polyline([(380, -40), (440, -40), (760, 520),
                                           (700, 560)]).close()
             .extrude(25, both=True))
    plates = [box(640, 700, y - 4, y + 4, 560, 700) for y in (-70, 70)]
    drum = cyl(28, "y", -66, 66, c=(610, 640))
    handle = box(600, 615, 70, 82, 640, 820).union(cyl(12, "y", 82, 150, c=(607, 815)))
    stop = box(700, 760, -90, 90, 420, 520)
    hull = (cq.Workplane("XY")
            .polyline([(-1500, -800), (-700, -800), (300, -120), (300, 120),
                       (-700, 800), (-1500, 800)]).close().extrude(620)
            .edges("|Z").fillet(60))
    eye = cq.Solid.makeTorus(28, 7, pnt=cq.Vector(318, 0, 300),
                             dir=cq.Vector(0, 1, 0))
    strap = (cq.Workplane("XY").box(1, 50, 2.5)
             .translate((0, 0, 0)))
    p0, p1 = np.array([346, 0, 300.0]), np.array([600, 0, 612.0])
    length = np.linalg.norm(p1 - p0)
    ang = np.degrees(np.arctan2(p1[2] - p0[2], p1[0] - p0[0]))
    strap = (cq.Workplane("XY").box(length, 50, 2.5)
             .translate((length / 2, 0, 0))
             .rotate((0, 0, 0), (0, 1, 0), -ang).translate(tuple(p0)))
    frame = tongue
    for c in cross:
        frame = frame.union(c)
    parts = [
        (tilt(frame, deg), "#4b5563", 1.0),
        (tilt(bunks[0], deg), "#8a6d4b", 1.0),
        (tilt(bunks[1], deg), "#8a6d4b", 1.0),
        (tilt(post.union(brace).union(stop), deg), "#4b5563", 1.0),
        (tilt(plates[0].union(plates[1]), deg), "#6b7280", 1.0),
        (tilt(drum, deg), "#9aa3ad", 1.0),
        (tilt(handle, deg), "#374151", 1.0),
        (tilt(hull.translate((0, 0, 0)), deg), "#d9dee5", 1.0),
        (tilt(cq.Workplane().add(eye), deg), "#9aa3ad", 1.0),
        (tilt(strap, deg), "#c2410c", 1.0),
    ]
    save_cad(parts, "l1-ex1-winch")

    def ann(ax):
        mid = tilt_pt((470, -120, 470), deg)
        u = (p1 - p0) / length
        u = np.array(tilt_pt(u, deg))
        force(ax, tilt_pt((330, -900, 420), deg), tuple(330 * u), "strap pull", side="left")
        leader(ax, tilt_pt((610, -70, 700), deg), tilt_pt((760, -900, 1000), deg), "winch")
        leader(ax, tilt_pt((318, -30, 300), deg), tilt_pt((980, -900, 260), deg), "bow eye")
        leader(ax, tilt_pt((-900, -465, -30), deg), tilt_pt((-700, -900, -330), deg),
               "bunks, sloping 10°")
        leader(ax, mid, tilt_pt((200, -900, 820), deg), "strap", ha="right")
        return np.array([-1600, -900, -500]), np.array([1300, 900, 1250])

    render(parts, "l1-ex1-winch", elev=8, azim=-82, annotate=ann, size=(9, 4.6),
           max_edge=60.0, deck="l1-ex1-winch.png")


# --------------------------------------------------- L1 Example 2, jack stand
def jackstand():
    """Pin-type jack stand. Units mm; z up. Post: tube 38.0 mm outside
    diameter with 13.0 mm cross holes every 40 mm; the pin sits in one hole
    and rests on the top of the base tube."""
    base_tube = cyl(24, "z", 60, 344).cut(cyl(20, "z", 50, 354))
    legs = None
    for k in range(3):
        leg = (cq.Workplane("XZ").polyline([(18, 310), (30, 310), (210, 0), (190, 0)])
               .close().extrude(12, both=True)
               .rotate((0, 0, 0), (0, 0, 1), 120 * k + 90))
        legs = leg if legs is None else legs.union(leg)
    feet = None
    for k in range(3):
        a = np.radians(120 * k + 90)
        f = box(-25, 25, -25, 25, 0, 6).translate((200 * np.cos(a), 200 * np.sin(a), 0))
        feet = f if feet is None else feet.union(f)
    post = cyl(19, "z", 170, 560).cut(cyl(17, "z", 160, 570))
    for z in range(390, 551, 40):
        post = post.cut(cyl(6.5, "x", -30, 30, c=(0, z)))
    for z in range(190, 351, 40):
        post = post.cut(cyl(6.5, "x", -30, 30, c=(0, z)))
    pin = cyl(6.0, "x", -60, 60, c=(0, 350)).union(cyl(14, "x", -70, -60, c=(0, 350)))
    saddle = (cq.Workplane("YZ").polyline([(-40, 560), (40, 560), (40, 600), (22, 600),
                                            (0, 582), (-22, 600), (-40, 600)])
              .close().extrude(30, both=True))
    parts = [
        (base_tube, "#b91c1c", 1.0),
        (legs, "#b91c1c", 1.0),
        (feet, "#991b1b", 1.0),
        (post, "#9aa3ad", 1.0),
        (pin, "#374151", 1.0),
        (saddle, "#6b7280", 1.0),
    ]
    save_cad(parts, "l1-ex2-jackstand")

    def ann(ax):
        force(ax, (0, 0, 760), (0, 0, -150), "F")
        leader(ax, (-62, 0, 350), (-200, 0, 330), "pin", ha="right")
        leader(ax, (0, -19, 430), (0, -230, 470), "empty hole above the pin", ha="right")
        leader(ax, (0, 19, 520), (0, 230, 560), "post, 38 mm tube")
        leader(ax, (0, 24, 200), (0, 230, 150), "base tube")
        return np.array([-300, -300, 0]), np.array([300, 300, 790])

    render(parts, "l1-ex2-jackstand", elev=12, azim=-35, annotate=ann, size=(7, 6),
           max_edge=20.0, deck="l1-ex2-jackstand.png")


# ------------------------------------------------------- L2 Example 1, bolt
def bolt():
    """M12 hex bolt with a plain 12 mm shank clamping two steel flanges,
    cut in half to show the shank. Units mm; x along the bolt axis."""
    head = (cq.Workplane("YZ").polygon(6, 20.8).extrude(7.5).translate((-7.5, 0, 0)))
    shank = cyl(6, "x", 0, 52)
    thread = cyl(5.6, "x", 52, 70)
    washer = cyl(12, "x", 0, 2.5).cut(cyl(6.5, "x", -1, 4))
    nut = (cq.Workplane("YZ").polygon(6, 20.8).extrude(10.8).translate((54.5, 0, 0))
           .cut(cyl(6, "x", 50, 70)))
    washer2 = cyl(12, "x", 52, 54.5).cut(cyl(6.5, "x", 50, 56))
    flange1 = box(2.5, 27.5, -40, 40, -40, 40).cut(cyl(6.5, "x", 0, 30))
    flange2 = box(27.5, 52, -40, 40, -40, 40).cut(cyl(6.5, "x", 25, 55))
    cut = box(-20, 80, 0, 60, -60, 60)
    parts = [
        (flange1.cut(cut), "#7c8794", 1.0),
        (flange2.cut(cut), "#94a0ac", 1.0),
        (washer.cut(cut), "#c0c7cf", 1.0),
        (washer2.cut(cut), "#c0c7cf", 1.0),
        (head, "#4b5563", 1.0),
        (shank, "#b8c0c8", 1.0),
        (thread, "#a3acb6", 1.0),
        (nut, "#4b5563", 1.0),
    ]
    save_cad(parts, "l2-ex1-bolt")

    def ann(ax):
        leader(ax, (26, 0, 6), (0, 20, 80), "plain shank, 12 mm", ha="center", va="bottom")
        leader(ax, (-7, 0, -9), (-25, 20, -70), "head, turned by the wrench", ha="center", va="top")
        leader(ax, (60, 0, -9), (85, 20, -70), "nut", ha="center", va="top")
        leader(ax, (40, 0, 40), (70, 20, 100), "flanges, clamped", ha="center", va="bottom")
        return np.array([-70, -45, -95]), np.array([120, 45, 110])

    render(parts, "l2-ex1-bolt", elev=16, azim=62, annotate=ann, size=(8, 5),
           max_edge=6.0, deck="l2-ex1-bolt.png")


# ---------------------------------------------- L2 Example 2, printed link
def printed_link():
    """3D-printed tension link: a 12 mm wide, 8 mm thick strap between two
    pin eyes, printed with its layers tilted 30 degrees from the cross
    section. Layers are drawn as alternating slabs 2 mm thick (real layers
    are about 0.2 mm). Units mm; x along the link."""
    eye_r, pin_r, c = 12.0, 5.0, 45.0
    outline = (cq.Workplane("XY").rect(2 * c, 12).extrude(8)
               .union(cyl(eye_r, "z", 0, 8, c=(-c, 0)))
               .union(cyl(eye_r, "z", 0, 8, c=(c, 0)))
               .cut(cyl(pin_r, "z", -1, 9, c=(-c, 0)))
               .cut(cyl(pin_r, "z", -1, 9, c=(c, 0))))
    phi = 30.0
    slabs_a, slabs_b = None, None
    for k in range(-40, 41):
        s = (box(-1.0, 1.0, -30, 30, -10, 20)
             .rotate((0, 0, 0), (0, 0, 1), phi)
             .translate((2.0 * k / np.cos(np.radians(phi)), 0, 0)))
        piece = outline.intersect(s)
        if not piece.solids().vals():
            continue
        if k % 2:
            slabs_a = piece if slabs_a is None else slabs_a.union(piece)
        else:
            slabs_b = piece if slabs_b is None else slabs_b.union(piece)
    parts = [(slabs_a, "#f59e0b", 1.0), (slabs_b, "#fbbf24", 1.0)]
    save_cad(parts, "l2-ex2-printed-link")

    def ann(ax):
        force(ax, (-c - 6, 0, 9), (-35, 0, 0), "F", side="left")
        force(ax, (c + 6, 0, 9), (35, 0, 0), "F")
        leader(ax, (5, 6, 8), (22, 30, 30), "layer interfaces", va="bottom")
        return np.array([-95, -30, -10]), np.array([95, 30, 40])

    render(parts, "l2-ex2-printed-link", elev=62, azim=-90, annotate=ann,
           size=(8, 3.6), max_edge=4.0, deck="l2-ex2-printed-link.png")


if __name__ == "__main__":
    winch()
    jackstand()
    bolt()
    printed_link()
