"""Build the Week 2 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure). Labels use plain leader lines; arrows are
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


# ---------------------------------------------------------------- Example 1
def countershaft():
    """Countershaft on two pillow-block bearings, A at x = 0, B at x = 400 mm,
    with V-belt pulleys at x = 100 mm (pitch diameter 180) and x = 300 mm
    (pitch diameter 130). Both belts run straight down to motors below."""
    shaft = cyl_x(15, -45, 445)

    def pulley(x0, r_out):
        body = cyl_x(r_out, x0 - 20, x0 + 20).union(cyl_x(32, x0 - 30, x0 + 30))
        groove = (cq.Workplane("XZ")
                  .polyline([(x0 - 9, r_out + 1), (x0 + 9, r_out + 1),
                             (x0 + 3, r_out - 16), (x0 - 3, r_out - 16)])
                  .close().revolve(360, (0, 0, 0), (1, 0, 0)))
        return body.cut(groove)

    def belt(x0, r_pitch, z_bottom=-190):
        a = box(x0 - 8, x0 + 8, r_pitch - 5, r_pitch + 5, z_bottom, 0)
        b = box(x0 - 8, x0 + 8, -r_pitch - 5, -r_pitch + 5, z_bottom, 0)
        wrap = (cq.Workplane("XZ")
                .polyline([(x0 - 8, r_pitch - 5), (x0 + 8, r_pitch - 5),
                           (x0 + 8, r_pitch + 5), (x0 - 8, r_pitch + 5)])
                .close().revolve(180, (0, 0, 0), (1, 0, 0)))
        wrap = wrap.rotate((0, 0, 0), (1, 0, 0), -90)
        return a.union(b).union(wrap)

    def pillow(x0):
        housing = cyl_x(34, x0 - 18, x0 + 18)
        web = box(x0 - 18, x0 + 18, -34, 34, -62, 0)
        base = box(x0 - 18, x0 + 18, -80, 80, -80, -62)
        return housing.union(web).union(base).cut(cyl_x(15, x0 - 30, x0 + 30))

    parts = [
        (pillow(0), "#4b5563", 1.0),
        (pillow(400), "#4b5563", 1.0),
        (shaft, "#b8c0c8", 1.0),
        (pulley(100, 82), "#5b7fa6", 1.0),
        (pulley(300, 62), "#5b7fa6", 1.0),
        (belt(100, 72), "#2b2b2b", 1.0),
        (belt(300, 52), "#2b2b2b", 1.0),
    ]
    save_cad(parts, "l3-ex1-countershaft")

    def ann(ax):
        leader(ax, (0, -60, -70), (0, -90, -165), "bearing A", ha="center",
               va="top")
        leader(ax, (400, -60, -70), (400, -90, -165), "bearing B", ha="center",
               va="top")
        leader(ax, (100, -30, 78), (150, -60, 150), "pulley 1", va="bottom")
        leader(ax, (300, -30, 58), (330, -60, 150), "pulley 2", va="bottom")
        return np.array([-110, -100, -200]), np.array([500, 100, 175])

    render(parts, "l3-ex1-countershaft", elev=14, azim=-78, annotate=ann,
           size=(9, 4.6))


# ---------------------------------------------------------------- Example 2
def forklift():
    """Two forklift tines on a carriage. Each blade is 1000 mm long from the
    heel (x = 0) to the tip, 100 mm wide and 45 mm thick, tapering over the
    last 200 mm. A crate 800 mm deep sits against the heels."""
    def tine(yc):
        prof = (cq.Workplane("XZ")
                .polyline([(-45, 520), (0, 520), (0, 45), (800, 45),
                           (1000, 12), (1000, 0), (-45, 0)]).close()
                .extrude(-50, both=True).translate((0, yc, 0)))
        prof = prof.edges("|Y").edges(
            cq.selectors.NearestToPointSelector((0, yc, 45))).fillet(28)
        hook = box(-85, -45, yc - 50, yc + 50, 470, 520)
        return prof.union(hook)

    carriage = box(-110, -85, -420, 420, 300, 560)
    crate = box(0, 800, -420, 420, 45, 560)
    parts = [
        (carriage, "#4b5563", 1.0),
        (tine(-250), "#6b7280", 1.0),
        (tine(250), "#6b7280", 1.0),
    ]
    save_cad(parts + [(crate, "", 1.0)], "l3-ex2-forklift")

    def ann(ax):
        xs, ys, zs = (0, 800), (-420, 420), (45, 560)
        for y in ys:
            for z in zs:
                ax.plot(xs, (y, y), (z, z), color="#a0782f", lw=1.3, zorder=9)
        for x in xs:
            for z in zs:
                ax.plot((x, x), ys, (z, z), color="#a0782f", lw=1.3, zorder=9)
            for y in ys:
                ax.plot((x, x), (y, y), zs, color="#a0782f", lw=1.3, zorder=9)
        leader(ax, (0, -300, 30), (150, -560, -150), "heel")
        leader(ax, (1000, -250, 6), (1080, -420, -110), "tip")
        leader(ax, (400, -420, 560), (480, -560, 700), "crate, 800 mm deep, on both tines")
        return np.array([-200, -600, -160]), np.array([1150, 450, 740])

    render(parts, "l3-ex2-forklift", elev=20, azim=-58, annotate=ann,
           size=(9, 5.2))


# ---------------------------------------------------------- Homework 1, P2
def crank():
    """Bottom bracket: a solid 20 mm spindle, a crank on each end (170 mm from
    the spindle axis to the pedal axle), and the chainring on the right."""
    spindle = cyl_y(10, -78, 78)

    def arm(y0, y1, sign):
        bar = box(0, sign * 170, y0, y1, -14, 14) if sign > 0 else \
            box(-170, 0, y0, y1, -14, 14)
        return bar.union(cyl_y(22, y0, y1)).union(
            cyl_y(14, y0, y1, x=sign * 170))

    left = arm(-92, -78, +1)
    right = arm(78, 92, -1)
    chainring = cyl_y(95, 62, 66).cut(cyl_y(70, 60, 70))
    for k in range(5):
        chainring = chainring.union(
            box(-6, 6, 62, 66, 18, 72).rotate((0, 0, 0), (0, 1, 0), 72 * k))
    pedal_l = box(140, 200, -190, -100, -9, 9).union(cyl_y(5, -100, -92, x=170))
    pedal_r = box(-200, -140, 100, 190, -9, 9).union(cyl_y(5, 92, 100, x=-170))
    parts = [
        (spindle, "#b8c0c8", 1.0),
        (left, "#6b7280", 1.0),
        (right, "#6b7280", 1.0),
        (chainring, "#4b5563", 1.0),
        (pedal_l, "#374151", 1.0),
        (pedal_r, "#374151", 1.0),
    ]
    save_cad(parts, "hw1-p2-crank")

    def ann(ax):
        force(ax, (170, -145, 200), (0, 0, -180), "600 N")
        y, zd = -118, -60
        ax.plot([0, 170], [y, y], [zd, zd], color=INK, lw=0.9, zorder=10)
        for xx in (0, 170):
            ax.plot([xx, xx], [y, y], [zd - 14, zd + 14], color=INK, lw=0.9,
                    zorder=10)
        ax.text(85, y, zd - 18, "170 mm", color=INK, ha="center", va="top",
                zorder=11)
        leader(ax, (0, 10, 8), (-60, -150, -150), "spindle, solid, 20 mm",
               ha="right")
        leader(ax, (-30, 64, 92), (-120, 64, 175), "chainring", ha="right")
        return np.array([-260, -220, -170]), np.array([260, 220, 220])

    render(parts, "hw1-p2-crank", elev=18, azim=-68, annotate=ann,
           size=(8, 5))


if __name__ == "__main__":
    countershaft()
    forklift()
    crank()
