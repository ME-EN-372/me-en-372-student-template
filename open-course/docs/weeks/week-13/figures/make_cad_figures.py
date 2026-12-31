"""Build the Week 13 (L35) CAD model and render it to PNG.

One model, the final gear stage of a small office paper shredder: a steel
15-tooth pinion (module 1.25 mm, face width 10 mm) on an intermediate shaft,
meshing with a 60-tooth gear on the cutter shaft. The pinion shaft runs in two
ball bearings, A and B, 40 mm apart; the pinion sits against a shoulder and is
held by a retaining ring in a groove. The model is saved as STEP and STL
beside the PNGs and rendered twice: the gear pair (L35 Example 1) and the
pinion shaft alone (L35 Example 2).

Rendering is flat-shaded matplotlib from the tessellated solids, as in
docs/weeks/week-02/figures/make_cad_figures.py, whose helpers are copied here.
Labels are short names on leader lines; no sentences are drawn into images.

Run:  python make_cad_figures.py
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
INK = "#1f2933"
FORCE = "#1d4ed8"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})

# ------------------------------------------------------------ dimensions, mm
M_MOD = 1.25          # module
N_PIN, N_GEAR = 15, 60
FACE = 10.0           # face width
PHI = np.radians(20)  # pressure angle
X_A, X_B = 0.0, 40.0  # bearing centers
X_SHOULDER = 6.0      # pinion's left face sits against the shoulder
X_GROOVE = 17.0       # retaining-ring groove, just right of the pinion
D_SHAFT, D_COLLAR, D_GROOVE = 10.0, 12.0, 9.6
CENTER = M_MOD * (N_PIN + N_GEAR) / 2   # center distance, 46.875 mm


def cyl_x(r, x0, x1):
    """Solid cylinder on the x axis from x0 to x1."""
    return cq.Workplane("YZ").circle(r).extrude(x1 - x0).translate((x0, 0, 0))


def tri_mesh(wp, tol=0.15, max_edge=6.0):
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
                        tolerance=0.05, angularTolerance=0.2)


def render(parts, stem, elev, azim, light=(0.35, -0.55, 0.85), size=(9, 4.2),
           annotate=None, pad=0.02):
    tris, colors = [], []
    L = np.array(light) / np.linalg.norm(light)
    for wp, color, alpha in parts:
        t = tri_mesh(wp)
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
                          linewidths=0.1, zorder=1)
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


# ------------------------------------------------------------ gear geometry
def gear_outline(m, n_teeth, phi=PHI, pts=8):
    """Closed outline of a full-depth involute spur gear in the (y, z) plane:
    addendum m, dedendum 1.25 m, tooth thickness pi m / 2 at the pitch circle."""
    rp = m * n_teeth / 2
    rb = rp * np.cos(phi)
    ra = rp + m
    rf = rp - 1.25 * m
    inv = lambda a: np.tan(a) - a
    half = np.pi / (2 * n_teeth) + inv(phi)   # half-angle of the tooth at rb
    r_flank = np.linspace(max(rb, rf), ra, pts)
    theta = half - inv(np.arccos(np.clip(rb / r_flank, -1, 1)))
    if rf < rb:  # radial line from the root circle up to the base circle
        r_flank = np.concatenate([[rf], r_flank])
        theta = np.concatenate([[theta[0]], theta])
    out = []
    pitch = 2 * np.pi / n_teeth
    for k in range(n_teeth):
        c = k * pitch
        left = [(r, c - t) for r, t in zip(r_flank, theta)]
        tip = [(ra, a) for a in np.linspace(c - theta[-1], c + theta[-1], 3)[1:-1]]
        right = [(r, c + t) for r, t in zip(r_flank[::-1], theta[::-1])]
        root = [(rf, a) for a in np.linspace(c + theta[0], c + pitch - theta[0], 4)[1:-1]]
        out += left + tip + right + root
    return [(r * np.cos(a), r * np.sin(a)) for r, a in out]


def gear_solid(m, n_teeth, x0, x1, bore, yz=(0.0, 0.0), rot=0.0):
    pts = gear_outline(m, n_teeth)
    c, s = np.cos(rot), np.sin(rot)
    pts = [(yz[0] + c * y - s * z, yz[1] + s * y + c * z) for y, z in pts]
    body = cq.Workplane("YZ").polyline(pts).close().extrude(x1 - x0)
    body = body.translate((x0, 0, 0))
    hole = (cq.Workplane("YZ").center(*yz).circle(bore / 2).extrude(x1 - x0 + 2)
            .translate((x0 - 1, 0, 0)))
    return body.cut(hole)


def ring(r_in, r_out, x0, x1, yz=(0.0, 0.0)):
    return (cq.Workplane("YZ").center(*yz).circle(r_out).circle(r_in)
            .extrude(x1 - x0).translate((x0, 0, 0)))


def pinion_shaft():
    """Intermediate shaft: 10 mm, a 12 mm collar from x = 4 to the shoulder at
    x = 6 (fillet 1.2 mm), the retaining-ring groove at x = 17 (root 9.6 mm,
    width 1.1 mm), bearings 6000 size (10 x 26 x 8) at x = 0 and x = 40."""
    prof = [(-8, 0), (-8, D_SHAFT / 2), (4, D_SHAFT / 2), (4, D_COLLAR / 2),
            (X_SHOULDER, D_COLLAR / 2), (X_SHOULDER, D_SHAFT / 2),
            (X_GROOVE - 0.55, D_SHAFT / 2), (X_GROOVE - 0.55, D_GROOVE / 2),
            (X_GROOVE + 0.55, D_GROOVE / 2), (X_GROOVE + 0.55, D_SHAFT / 2),
            (48, D_SHAFT / 2), (48, 0)]
    shaft = cq.Workplane("XY").polyline(prof).close().revolve(360, (0, 0, 0), (1, 0, 0))
    return shaft


def shredder():
    shaft = pinion_shaft()
    pinion = gear_solid(M_MOD, N_PIN, X_SHOULDER, X_SHOULDER + FACE, D_SHAFT)
    retain = ring(D_GROOVE / 2, 7.4, X_GROOVE - 0.5, X_GROOVE + 0.5)
    gap = (cq.Workplane("YZ").polyline([(0, 0), (9, 3.0), (9, -3.0)]).close()
           .extrude(3).translate((X_GROOVE - 1.5, 0, 0)).rotate((0, 0, 0), (1, 0, 0), 90))
    retain = retain.cut(gap)
    brg_a = ring(D_SHAFT / 2, 13, X_A - 4, X_A + 4)
    brg_b = ring(D_SHAFT / 2, 13, X_B - 4, X_B + 4)
    gear_yz = (0.0, CENTER)
    gear = gear_solid(M_MOD, N_GEAR, X_SHOULDER, X_SHOULDER + FACE, 12.0,
                      yz=gear_yz, rot=np.pi / N_GEAR)
    hub = ring(6.0, 11.0, X_SHOULDER + FACE, X_SHOULDER + FACE + 6, yz=gear_yz)
    cutter = (cq.Workplane("YZ").center(*gear_yz).circle(6.0).extrude(60)
              .translate((-4, 0, 0)))
    return {"shaft": shaft, "pinion": pinion, "ring": retain, "brg_a": brg_a,
            "brg_b": brg_b, "gear": gear.union(hub), "cutter": cutter}


def main():
    p = shredder()
    steel, dark, blue, brg = "#b8c0c8", "#4b5563", "#5b7fa6", "#8a6d3b"
    all_parts = [(p["shaft"], steel, 1.0), (p["pinion"], blue, 1.0),
                 (p["ring"], dark, 1.0), (p["brg_a"], brg, 1.0),
                 (p["brg_b"], brg, 1.0), (p["gear"], "#9aa8bb", 1.0),
                 (p["cutter"], steel, 1.0)]
    save_cad(all_parts, "l35-shredder-final-stage")

    # Example 1: the gear pair, looking along the shafts' axes at an angle.
    pair = [(p["gear"], "#9aa8bb", 1.0), (p["cutter"], steel, 1.0),
            (p["pinion"], blue, 1.0), (p["shaft"], steel, 1.0)]

    def ann1(ax):
        leader(ax, (X_SHOULDER, -6, -6), (-20, -30, -40), "pinion, 15 teeth",
               ha="right")
        leader(ax, (X_SHOULDER, -30, CENTER + 20), (-20, -70, CENTER + 50),
               "gear, 60 teeth", ha="right")
        leader(ax, (X_SHOULDER + FACE, 0, CENTER - 11), (60, 40, CENTER - 30),
               "cutter shaft")
        return np.array([-60, -80, -60]), np.array([90, 80, 100])

    render(pair, "l35-ex1-shredder-gears", elev=12, azim=-35, annotate=ann1,
           size=(8, 5.5))

    # Example 2: the pinion shaft with its bearings, shoulder and groove.
    shaft_parts = [(p["shaft"], steel, 1.0), (p["pinion"], blue, 1.0),
                   (p["ring"], dark, 1.0), (p["brg_a"], brg, 0.95),
                   (p["brg_b"], brg, 0.95)]

    def ann2(ax):
        leader(ax, (X_A, -13, -6), (X_A - 6, -30, -32), "bearing A", ha="right")
        leader(ax, (X_B, -13, -6), (X_B + 4, -30, -32), "bearing B")
        leader(ax, (X_SHOULDER, 0, 6), (X_SHOULDER - 8, 0, 30), "shoulder fillet",
               ha="right")
        leader(ax, (X_GROOVE, 0, 7.4), (X_GROOVE + 6, 0, 30), "retaining ring")
        leader(ax, (X_SHOULDER + 5, 0, -12), (X_SHOULDER + 18, 0, -32), "pinion")
        return np.array([-30, -30, -40]), np.array([80, 30, 40])

    render(shaft_parts, "l35-ex2-pinion-shaft", elev=8, azim=-90, annotate=ann2,
           size=(9, 4.0))

    # The L35 presentation shows the same two renders from the shared folder.
    deck = HERE.parents[2] / "assets" / "figures"
    for stem, deck_stem in [("l35-ex1-shredder-gears", "l35-deck-shredder-gears"),
                            ("l35-ex2-pinion-shaft", "l35-deck-pinion-shaft")]:
        shutil.copyfile(HERE / f"{stem}.png", deck / f"{deck_stem}.png")


if __name__ == "__main__":
    main()
