"""Build the two L32 CAD models (Week 12) and render them to PNG.

Example 1: the propeller shaft of a small outboard motor, 20 mm in diameter,
leaving the gearcase at its aft bearing (section S) with the propeller
overhung beyond it.
Example 2: the arbor of a 254 mm (10 in) table saw: the blade overhung on the
left of bearing A, the belt pulley overhung on the right of bearing B, and a
shoulder with a 1.6 mm fillet where the 24 mm body steps down to the 20 mm
seat of bearing B, 10 mm inboard of that bearing's center.

The script also draws, with matplotlib, two builds in the L32 presentation
for point A of its crank spindle: the four frames of the Mohr's circle
(docs/assets/figures/l32-deck-mohr-a-step1.png to step4.png) and the three
frames of the Coulomb-Mohr check for the gray cast iron companion
(l32-deck-coulomb-mohr-step1.png to step3.png).

Each model is saved as STEP and STL beside its PNG and rendered with
matplotlib from the tessellated solids, as in
docs/weeks/week-02/figures/make_cad_figures.py, whose helpers are copied here.
Labels are short names on leader lines; no sentences are drawn into images.

Run:  python make_l32_figures.py
      python make_l32_figures.py deck   (the presentation frames only)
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


def ring(r_in, r_out, x0, x1):
    return (cq.Workplane("YZ").circle(r_out).circle(r_in)
            .extrude(x1 - x0).translate((x0, 0, 0)))


def revolve_x(profile):
    """Solid of revolution about the x axis from an (x, r) outline."""
    return cq.Workplane("XY").polyline(profile).close().revolve(360, (0, 0, 0), (1, 0, 0))


# ---------------------------------------------------------------- Example 1
def outboard():
    """Gearcase (torpedo) from x = -150 to 0 with its leg above, the 20 mm
    propeller shaft running from inside the gearcase to the prop nut, and a
    three-blade propeller on a hub from x = 8 to x = 58."""
    torpedo = revolve_x([(-150, 0), (-150, 12), (-125, 30), (0, 30), (0, 0)])
    leg = (cq.Workplane("XY").polyline([(-120, -14), (-20, -14), (-10, 0),
                                         (-20, 14), (-120, 14), (-130, 0)])
           .close().extrude(160).translate((0, 0, 15)))
    skeg = (cq.Workplane("XZ").polyline([(-90, -25), (-30, -25), (-45, -75), (-80, -75)])
            .close().extrude(4, both=True))
    case = torpedo.union(leg).union(skeg)
    shaft = revolve_x([(-60, 0), (-60, 10), (66, 10), (66, 0)])
    hub = revolve_x([(8, 0), (8, 22), (50, 20), (58, 14), (58, 0)])
    hub = hub.cut(revolve_x([(0, 0), (0, 10.2), (70, 10.2), (70, 0)]))
    prop = hub
    for k in range(3):
        blade = (cq.Workplane("XZ").ellipse(17, 46).extrude(1.5, both=True)
                 .translate((33, 0, 62)).rotate((33, 0, 0), (33, 0, 1), 28)
                 .rotate((0, 0, 0), (1, 0, 0), 120 * k))
        prop = prop.union(blade)
    nut = revolve_x([(58, 0), (58, 9), (66, 7), (66, 0)])
    parts = [(case, "#6b7280", 1.0), (shaft, "#b8c0c8", 1.0),
             (prop, "#4b6f9b", 1.0), (nut, "#374151", 1.0)]
    save_cad(parts, "l32-ex1-outboard-shaft")

    def ann(ax):
        leader(ax, (0, 0, -30), (-60, -60, -120), "section S, at the aft bearing",
               ha="right")
        leader(ax, (4, 0, -10), (60, -60, -110), "propeller shaft, 20 mm")
        leader(ax, (33, 0, 108), (90, -40, 160), "propeller")
        leader(ax, (-60, 0, 120), (-150, 0, 200), "gearcase", ha="right")
        return np.array([-300, -120, -160]), np.array([230, 120, 210])

    render(parts, "l32-ex1-outboard-shaft", elev=10, azim=-70, annotate=ann,
           size=(8.5, 5.2))


# ---------------------------------------------------------------- Example 2
def arbor():
    """Table-saw arbor: 16 mm blade seat from x = -52 to -26 with a flange
    at -26 to -21, a 20 mm seat for bearing A (centered at x = -2) from -26
    to 10, the 24 mm body from 10 to 90, the shoulder fillet down to the 20 mm
    seat of bearing B (centered at x = 100) at x = 90, and the V-belt pulley
    centered at x = 125. L32 Example 2 checks the fillet at x = 90, 10 mm
    inboard of bearing B, where the belt pull bends the shaft most."""
    shaft = revolve_x([(-52, 0), (-52, 8), (-26, 8), (-26, 10), (10, 10),
                       (10, 12), (90, 12), (90, 10), (137, 10), (137, 0)])
    flange = ring(8.2, 22, -26, -21)
    blade = ring(8.2, 127, -31, -28.5)
    teeth = None
    for k in range(40):
        tooth = (cq.Workplane("YZ").polyline([(-3, 126), (3, 126), (3, 132)]).close()
                 .extrude(2.5).translate((-31, 0, 0)).rotate((0, 0, 0), (1, 0, 0), 9 * k))
        teeth = tooth if teeth is None else teeth.union(tooth)
    blade = blade.union(teeth)
    nut = ring(8.0, 14, -40, -32)
    brg_a = ring(10.0, 23.5, -10, 6)
    brg_b = ring(10.0, 23.5, 92, 108)
    pulley = ring(10.0, 32, 115, 135).cut(
        revolve_x([(119, 33), (131, 33), (127, 26), (123, 26)]))
    parts = [(shaft, "#b8c0c8", 1.0), (blade, "#8b95a3", 0.9),
             (flange, "#4b5563", 1.0), (nut, "#374151", 1.0),
             (brg_a, "#8a6d3b", 1.0), (brg_b, "#8a6d3b", 1.0),
             (pulley, "#5b7fa6", 1.0)]
    save_cad(parts, "l32-ex2-saw-arbor")

    def ann(ax):
        leader(ax, (-30, 0, 120), (-70, -60, 170), "blade, 254 mm", ha="right")
        leader(ax, (-2, 0, -24), (-30, -60, -110), "bearing A", ha="right")
        leader(ax, (100, 0, -24), (150, -60, -60), "bearing B")
        leader(ax, (90, 0, -11), (30, -60, -130), "shoulder fillet")
        leader(ax, (125, 0, 32), (170, -40, 70), "pulley")
        return np.array([-140, -140, -150]), np.array([250, 140, 180])

    render(parts, "l32-ex2-saw-arbor", elev=12, azim=-62, annotate=ann,
           size=(8.5, 5.4))




# ------------------------------------------------- presentation: Mohr's circle
def mohr_deck():
    """Mohr's circle for point A of the crank spindle in the L32 presentation
    (sigma_x = 97.8 MPa, tau_xy = 32.6 MPa, sigma_y = 0), drawn as a build of
    four frames with the same framing: the two faces, the circle, the
    principal stresses, then the labels. The in-plane principal stresses are
    labeled sigma_A and sigma_B: the course orders sigma_1 >= sigma_2 >=
    sigma_3 with the free surface's zero included, so at A they are sigma_1
    and sigma_3, and the earlier shared frames' sigma_1 and sigma_2 labels
    disagreed with that."""
    M, T, d = 150.0, 100.0, 0.025
    sx = 32 * M / (np.pi * d ** 3) / 1e6
    txy = 16 * T / (np.pi * d ** 3) / 1e6
    c = sx / 2
    r = np.hypot(sx / 2, txy)
    blue, red, violet, ink = "#166487", "#b0533a", "#7252a6", "#14203f"
    fs = 22
    for step in (1, 2, 3, 4):
        fig, ax = plt.subplots(figsize=(11.5, 8.5))
        ax.axhline(0, color=ink, lw=2)
        ax.axvline(0, color=ink, lw=2)
        ax.text(3, 72, r"$\tau^{cw}$", color=ink, fontsize=fs)
        ax.text(c + r + 18, -10, r"$\sigma$ (MPa)", color=ink, fontsize=fs)
        if step >= 2:
            th = np.linspace(0, 2 * np.pi, 400)
            ax.plot(c + r * np.cos(th), r * np.sin(th), color=blue, lw=4)
            ax.plot([sx, 0], [-txy, txy], color="#888888", lw=1.6)
            ax.plot([c], [0], "o", color=blue, ms=8)
        # Clockwise shear plotted up: the x face (ccw) below, the y face (cw) above.
        ax.plot([sx, 0], [-txy, txy], "o", color=red, ms=13)
        ax.text(sx - 30, -txy - 10, r"$x$ (97.8, 32.6 ccw)", color=red, fontsize=fs)
        ax.text(3, txy + 3, r"$y$ (0, 32.6 cw)", color=red, fontsize=fs)
        if step >= 3:
            ax.plot([c + r, c - r], [0, 0], "o", color=violet, ms=13)
        if step >= 4:
            ax.plot([c, c], [0, r], color="#888888", lw=1.6, ls="--")
            ax.text(c + r + 2, 3, rf"$\sigma_A = {c + r:.1f}$", color=violet, fontsize=fs)
            ax.text(c - r - 3, 3, rf"$\sigma_B = {c - r:.1f}$", color=violet, fontsize=fs,
                    ha="right")
            ax.text(c + 2, r + 2, rf"$\tau_{{\max}} = {r:.1f}$", color=blue, fontsize=fs)
        ax.set_xlim(-45, 140)
        ax.set_ylim(-70, 78)
        ax.set_aspect("equal")
        ax.axis("off")
        out = HERE.parents[2] / "assets" / "figures" / f"l32-deck-mohr-a-step{step}.png"
        # A fixed canvas (no tight bounding box) keeps the four frames aligned.
        fig.savefig(out, dpi=100, facecolor="white")
        plt.close(fig)
        print("wrote", out.name)


def coulomb_mohr_deck():
    """The gray cast iron companion on the L32 presentation's eighth slide:
    the same stresses at point A in ASTM 40 gray cast iron, S_ut = 293 and
    S_uc = 965 MPa as the slide gives them from Shigley Table A-24. Three
    frames on one canvas: point A on the axes of the two in-plane principal
    stresses, then the brittle Coulomb-Mohr envelope, then the line from the
    origin through A to the envelope, which it meets at n times the stresses
    at A (the slide gives n beside the frame). These replace the earlier shared frames, whose first one had a
    sentence drawn into it that answered the slide's question."""
    M, T, d = 150.0, 100.0, 0.025
    sx = 32 * M / (np.pi * d ** 3) / 1e6
    txy = 16 * T / (np.pi * d ** 3) / 1e6
    c = sx / 2
    r = np.hypot(sx / 2, txy)
    sA, sB = c + r, c - r
    Sut, Suc = 293.0, 965.0
    n = 1 / (sA / Sut - sB / Suc)
    violet, ink, red, grey = "#7252a6", "#14203f", "#b0533a", "#888888"
    fs = 22
    env = np.array([(Sut, Sut), (Sut, 0), (0, -Suc), (-Suc, -Suc), (-Suc, 0), (0, Sut), (Sut, Sut)])
    for step in (1, 2, 3):
        fig, ax = plt.subplots(figsize=(10.24, 8.74))
        ax.axhline(0, color=ink, lw=2)
        ax.axvline(0, color=ink, lw=2)
        ax.text(330, 25, r"$\sigma_A$ (MPa)", color=ink, fontsize=fs)
        ax.text(20, 345, r"$\sigma_B$ (MPa)", color=ink, fontsize=fs)
        if step >= 2:
            ax.plot(env[:, 0], env[:, 1], color=violet, lw=4)
            ax.text(Sut + 20, -20, f"{Sut:.0f}", color=ink, fontsize=fs, va="top")
            ax.text(25, -Suc + 10, f"{-Suc:.0f}".replace("-", "\u2212"), color=ink, fontsize=fs)
        if step >= 3:
            ax.plot([0, n * sA], [0, n * sB], color=grey, lw=2, ls="--")
            ax.plot([n * sA], [n * sB], "o", color=violet, ms=13, mfc="white", mew=3)
        ax.plot([sA], [sB], "o", color=red, ms=13)
        ax.text(sA - 10, sB + 35, "A", color=red, fontsize=fs, ha="right")
        ax.set_xlim(-1010, 470)
        ax.set_ylim(-1040, 400)
        ax.set_aspect("equal")
        ax.axis("off")
        out = HERE.parents[2] / "assets" / "figures" / f"l32-deck-coulomb-mohr-step{step}.png"
        # A fixed canvas (no tight bounding box) keeps the three frames aligned.
        fig.savefig(out, dpi=100, facecolor="white")
        plt.close(fig)
        print("wrote", out.name, f"(n = {n:.3f})")


if __name__ == "__main__":
    import sys
    if sys.argv[1:] != ["deck"]:
        outboard()
        arbor()
    mohr_deck()
    coulomb_mohr_deck()
