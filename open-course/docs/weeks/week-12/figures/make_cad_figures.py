"""Build the Week 12 CAD models and render them to PNG.

Each model is built in CadQuery, saved as STEP and STL beside its PNG, and
rendered with matplotlib from the tessellated solid (flat shading, one fixed
orthographic camera per figure). Labels use plain leader lines; arrows are
forces. No sentences are drawn into the images: captions live in the pages.

Run:  python make_cad_figures.py  (or name one model: python make_cad_figures.py brake_rotor)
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
           annotate=None, pad=0.02, adjust=(0, 0, 1, 1)):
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
    fig.subplots_adjust(*adjust)
    # The whole canvas is saved, so labels outside the axes are kept; crop()
    # then trims the white margin.
    fig.savefig(HERE / f"{stem}.png", facecolor="white")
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



def hex_prism(af, z0, z1, x=0.0, y=0.0):
    """Hex head or nut, across flats af, axis parallel to z from z0 to z1."""
    return (cq.Workplane("XY").polygon(6, af / np.cos(np.pi / 6))
            .extrude(z1 - z0).translate((x, y, z0)))


def cyl_z(r, z0, z1, x=0.0, y=0.0):
    return cq.Workplane("XY").circle(r).extrude(z1 - z0).translate((x, y, z0))


# ------------------------------------------- L33 Example 1, L34 Example 1
def cylinder_cap():
    """Blind end of a hydraulic cylinder: 80 mm bore, a 20 mm barrel flange
    and a 20 mm cap held by eight M12 bolts on a 135 mm circle. The axis is
    z; the cap is z = 0 to 20, the flange z = -20 to 0. A quadrant is cut
    away to show the bore and one bolt through both plates."""
    barrel = cyl_z(50, -130, -20).cut(cyl_z(40, -140, 0))
    flange = cyl_z(85, -20, 0).cut(cyl_z(40, -30, 10))
    cap = cyl_z(85, 0, 20).union(cyl_z(22, 20, 34, x=0, y=-40))
    bolts, nuts = None, None
    for k in range(8):
        a = np.radians(45 * k)
        x, y = 67.5 * np.cos(a), 67.5 * np.sin(a)
        flange = flange.cut(cyl_z(6.5, -30, 10, x, y))
        cap = cap.cut(cyl_z(6.5, -10, 30, x, y))
        b = cyl_z(6, -35, 20, x, y).union(hex_prism(18, 20, 27.5, x, y))
        n = hex_prism(18, -30.8, -20, x, y)
        bolts = b if bolts is None else bolts.union(b)
        nuts = n if nuts is None else nuts.union(n)
    cut = cq.Workplane("XY").box(200, 200, 400).translate((100, -100, 0))
    parts = [(barrel.cut(cut), "#8a939c", 1.0), (flange.cut(cut), "#6b7280", 1.0),
             (cap.cut(cut), "#5b7fa6", 1.0), (bolts.cut(cut), "#374151", 1.0),
             (nuts.cut(cut), "#374151", 1.0)]
    save_cad(parts, "l33-ex1-cylinder-cap")

    def ann(ax):
        leader(ax, (-60, -60, 10), (-170, -170, 80), "cap, 20 mm", ha="right")
        leader(ax, (-60, -60, -10), (-170, -170, -40), "barrel flange, 20 mm",
               ha="right")
        leader(ax, (60, 30, 28), (190, 60, 110), "eight M12 bolts")
        leader(ax, (30, -5, -70), (150, -110, -150), "80 mm bore")
        return np.array([-260, -220, -170]), np.array([260, 200, 130])

    render(parts, "l33-ex1-cylinder-cap", elev=22, azim=-55, annotate=ann,
           size=(9, 5.4), adjust=(0.2, 0, 0.8, 1))


# ------------------------------------------------------------ L33 Example 2
def pillow_block():
    """Cast-iron pillow block (20 mm foot) on a 15 mm aluminum plate, two M12
    bolts 50 mm long with nuts under the plate; the shaft runs along y."""
    plate = (cq.Workplane("XY").box(320, 170, 15).translate((0, 0, -7.5)))
    foot = cq.Workplane("XY").box(190, 56, 20).translate((0, 0, 10))
    ped = cq.Workplane("XY").box(96, 56, 40).translate((0, 0, 40))
    housing = (cq.Workplane("XZ").center(0, 78).circle(46).extrude(28, both=True))
    block = foot.union(ped).union(housing).cut(
        cq.Workplane("XZ").center(0, 78).circle(26).extrude(40, both=True))
    for x in (-70, 70):
        block = block.cut(cyl_z(6.5, -5, 30, x, 0))
        plate = plate.cut(cyl_z(6.5, -20, 5, x, 0))
    shaft = cq.Workplane("XZ").center(0, 78).circle(20).extrude(130, both=True)
    bolts = None
    for x in (-70, 70):
        b = (cyl_z(6, -30, 20, x, 0).union(hex_prism(18, 20, 27.5, x, 0))
             .union(hex_prism(18, -25.8, -15, x, 0)))
        bolts = b if bolts is None else bolts.union(b)
    parts = [(plate, "#c9ced6", 1.0), (block, "#5f6b76", 1.0),
             (shaft, "#b8c0c8", 1.0), (bolts, "#2f3540", 1.0)]
    save_cad(parts, "l33-ex2-pillow-block")

    def ann(ax):
        force(ax, (0, -150, 110), (0, 0, 90), "15 kN belt pull", side="left")
        leader(ax, (-95, -28, 10), (-190, -120, 60), "cast-iron foot, 20 mm",
               ha="right")
        leader(ax, (-150, -85, -8), (-210, -150, -70),
               "aluminum plate, 15 mm", ha="right")
        leader(ax, (70, 0, 27), (170, -80, 110), "M12 bolt and nut, each side")
        return np.array([-260, -200, -90]), np.array([260, 160, 220])

    render(parts, "l33-ex2-pillow-block", elev=18, azim=-62, annotate=ann,
           size=(9, 5.2), adjust=(0.18, 0, 0.82, 1))


# ------------------------------------------------------------ L34 Example 2
def brake_rotor():
    """A 160 mm bicycle disc rotor on a hub, six M5 bolts on a 44 mm circle,
    the caliper at +x. The axle axis is z."""
    hub = cyl_z(16, -60, -8).union(cyl_z(29, -8, 0))
    band = cyl_z(80, 0, 2).cut(cyl_z(62, -1, 3))
    spider = cyl_z(30, 0, 2).cut(cyl_z(15, -1, 3))
    for k in range(6):
        a = 60 * k + 30
        arm = (cq.Workplane("XY").box(38, 9, 2).translate((46, 0, 1))
               .rotate((0, 0, 0), (0, 0, 1), a))
        spider = spider.union(arm)
    rotor = band.union(spider)
    for k in range(6):
        a = np.radians(60 * k)
        band_hole = cyl_z(3, -1, 3, 71 * np.cos(a + np.pi / 6),
                          71 * np.sin(a + np.pi / 6))
        rotor = rotor.cut(band_hole)
    bolts = None
    for k in range(6):
        a = np.radians(60 * k)
        b = cyl_z(4.5, 2, 5.5, 22 * np.cos(a), 22 * np.sin(a))
        bolts = b if bolts is None else bolts.union(b)
    caliper = (cq.Workplane("XY").box(26, 52, 30).translate((71, 0, 1))
               .cut(cq.Workplane("XY").box(30, 60, 6).translate((60, 0, 1))))
    parts = [(hub, "#8a939c", 1.0), (rotor, "#c0c6ce", 1.0),
             (bolts, "#2f3540", 1.0), (caliper, "#4b5563", 1.0)]
    save_cad(parts, "l34-ex2-brake-rotor")

    def ann(ax):
        leader(ax, (-75, -25, 2), (-150, -110, 40), "rotor, 160 mm", ha="right")
        leader(ax, (-11, -19, 6), (-60, -150, -60), "six M5 bolts, 44 mm circle",
               ha="right")
        leader(ax, (80, 20, 16), (130, 110, 70), "caliper")
        leader(ax, (12, -10, -50), (90, -60, -95), "hub")
        return np.array([-180, -160, -100]), np.array([160, 150, 90])

    render(parts, "l34-ex2-brake-rotor", elev=34, azim=-62, annotate=ann,
           size=(9, 5.4), adjust=(0.18, 0, 0.82, 1))


# ----------------------------------------------------------- Homework 11, P2
def connecting_rod():
    """Connecting rod with its cap: big end bore 44 mm, two M8 cap bolts
    parallel to the rod axis (z), heads under the cap, nuts on the rod."""
    big = (cq.Workplane("XZ").circle(33).extrude(11, both=True)
           .union(cq.Workplane("XY").box(84, 22, 40)))
    big = big.cut(cq.Workplane("XZ").circle(22).extrude(20, both=True))
    rod_half = big.cut(cq.Workplane("XY").box(200, 60, 80).translate((0, 0, -40)))
    cap = big.cut(cq.Workplane("XY").box(200, 60, 80).translate((0, 0, 40)))
    shank = (cq.Workplane("XZ").polyline([(-13, 30), (13, 30), (8, 152), (-8, 152)])
             .close().extrude(9, both=True))
    small = (cq.Workplane("XZ").center(0, 165).circle(15).extrude(11, both=True)
             .cut(cq.Workplane("XZ").center(0, 165).circle(9).extrude(20, both=True)))
    rod = rod_half.union(shank).union(small)
    for x in (-32, 32):
        rod = rod.cut(cyl_z(4.5, -30, 30, x, 0))
        cap = cap.cut(cyl_z(4.5, -30, 30, x, 0))
    bolts = None
    for x in (-32, 32):
        b = (cyl_z(4, -20, 27, x, 0).union(hex_prism(13, -25.5, -20, x, 0))
             .union(hex_prism(13, 20, 26.5, x, 0)))
        bolts = b if bolts is None else bolts.union(b)
    parts = [(rod, "#7d8794", 1.0), (cap, "#5b7fa6", 1.0), (bolts, "#2f3540", 1.0)]
    save_cad(parts, "hw11-p2-conrod")

    def ann(ax):
        leader(ax, (0, -11, -28), (-90, -80, -80), "cap", ha="right")
        leader(ax, (32, 0, 27), (110, -60, 70), "two M8 cap bolts")
        leader(ax, (0, -9, 100), (-80, -80, 130), "rod", ha="right")
        force(ax, (0, -30, -40), (0, 0, -60), "pull on the cap")
        return np.array([-140, -60, -130]), np.array([150, 60, 190])

    render(parts, "hw11-p2-conrod", elev=12, azim=-70, annotate=ann,
           size=(8, 6), adjust=(0.2, 0, 0.8, 1))


if __name__ == "__main__":
    import sys
    todo = sys.argv[1:] or ["cylinder_cap", "pillow_block", "brake_rotor",
                            "connecting_rod"]
    for name in todo:
        globals()[name]()
