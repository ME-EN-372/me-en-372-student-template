"""Section, stress and shear and moment diagrams for the Week 3 lectures
(matplotlib only).

Sign convention: Shigley Figure 3-3 (Section 3-2, page 96) for V and M, and
sigma_x = -M y / I with y up from the neutral axis, so a negative (hogging)
moment puts the top in tension. Tension is drawn to the right of a section.

Every number drawn here is computed below from the stated inputs, the same
inputs that checks/check_week03.py recomputes. No sentences are drawn into the
images: captions live in the pages.

Run:  python make_diagrams.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

HERE = Path(__file__).resolve().parent
INK, LOAD, REACT, FILL = "#1f2933", "#1d4ed8", "#b91c1c", "#dbe4f3"
TENS, COMP, SHADE = "#b91c1c", "#1d4ed8", "#f4d58d"
plt.rcParams.update({"font.size": 12, "font.family": "DejaVu Sans",
                     "savefig.dpi": 200, "savefig.bbox": "tight",
                     "savefig.facecolor": "white"})


# ------------------------------------------------------------------ helpers
def arrow(ax, tail, tip, color, lw=2.0, ms=14):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", color=color,
                                 lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0))


def pin(ax, x, y, h=0.09):
    ax.add_patch(Polygon([(x, y), (x - h * 0.7, y - h), (x + h * 0.7, y - h)],
                         closed=True, fc="white", ec=INK, lw=1.6))
    ax.plot([x - h, x + h], [y - h, y - h], color=INK, lw=1.6)


def roller(ax, x, y, h=0.09):
    ax.add_patch(Polygon([(x, y), (x - h * 0.7, y - h * 0.75),
                          (x + h * 0.7, y - h * 0.75)], closed=True, fc="white",
                         ec=INK, lw=1.6))
    for dx in (-0.35 * h, 0.35 * h):
        ax.add_patch(plt.Circle((x + dx, y - h * 0.88), h * 0.12, fc="white",
                                ec=INK, lw=1.3))
    ax.plot([x - h, x + h], [y - h, y - h], color=INK, lw=1.6)


def vm_axes(unit_x="mm", figsize=(8, 6.4)):
    fig, axs = plt.subplots(3, 1, figsize=figsize, sharex=True,
                            gridspec_kw={"height_ratios": [1.1, 1, 1]})
    for a in axs[1:]:
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
        a.axhline(0, color="#9ca3af", lw=0.8)
    axs[0].axis("off")
    axs[2].set_xlabel(f"$x$ ({unit_x})")
    return fig, axs


def label_y(ax, text):
    ax.set_ylabel(text, rotation=0, ha="right", va="center", labelpad=8)


def rects(ax, rs, fc="#e5e7eb", ec=INK, lw=1.4, **kw):
    """Draw rectangles given as (x0, y0, width, height)."""
    for x0, y0, w, h in rs:
        ax.add_patch(Rectangle((x0, y0), w, h, fc=fc, ec=ec, lw=lw, **kw))


def section_props(rs):
    """Area, centroid height and second moment about the centroid of a
    section made of rectangles (x0, y0, width, height)."""
    A = sum(w * h for _x, _y, w, h in rs)
    yb = sum(w * h * (y + h / 2) for _x, y, w, h in rs) / A
    I = sum(w * h ** 3 / 12 + w * h * (y + h / 2 - yb) ** 2 for _x, y, w, h in rs)
    return A, yb, I


def stress_profile(ax, x0, y_bot, y_top, s_bot, s_top, scale, unit="MPa",
                   fmt="{:.1f}", gap=1.5):
    """Linear stress across a depth, drawn as a filled profile whose base line
    is x = x0; tension (positive) to the right."""
    ax.plot([x0, x0], [y_bot, y_top], color=INK, lw=1.0)
    ax.add_patch(Polygon([(x0, y_bot), (x0 + s_bot * scale, y_bot),
                          (x0 + s_top * scale, y_top), (x0, y_top)],
                         closed=True, fc="none", ec=INK, lw=1.2))
    yz = y_bot + (y_top - y_bot) * s_bot / (s_bot - s_top)
    for (ya, sa) in ((y_bot, s_bot), (y_top, s_top)):
        poly = [(x0, ya), (x0 + sa * scale, ya), (x0, yz)]
        ax.add_patch(Polygon(poly, closed=True, lw=0,
                             fc=TENS if sa > 0 else COMP, alpha=0.25))
        # labels sit right of the base line: past the tip for tension, on
        # the empty side for compression, so they never cover the section
        xt = x0 + max(sa, 0) * scale + gap
        ax.text(xt, ya, fmt.format(abs(sa)) + " " + unit +
                (" T" if sa > 0 else " C"), ha="left", va="center",
                color=TENS if sa > 0 else COMP)


# ------------------------------------------------ L5 Example 1, T-section
def pump_section():
    M = -84000.0                                    # N mm, hogging
    up = [(-16, 24, 32, 8), (-4, 0, 8, 24)]          # flange on top
    down = [(-16, 0, 32, 8), (-4, 8, 8, 24)]         # turned over
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
    out = {}
    for ax, rs, name in ((axs[0], up, "up"), (axs[1], down, "down")):
        A, yb, I = section_props(rs)
        rects(ax, rs)
        ax.plot([-24, 22], [yb, yb], color=INK, lw=0.9, ls="--")
        ax.text(-25, yb, "NA", ha="right", va="center")
        s_top = -M * (32 - yb) / I
        s_bot = -M * (0 - yb) / I
        stress_profile(ax, 56, 0, 32, s_bot, s_top, scale=0.42)
        ax.plot([56, 56], [yb, yb], "o", color=INK, ms=3)
        ax.annotate("", xy=(20, yb), xytext=(20, 32 if name == "up" else 0),
                    arrowprops=dict(arrowstyle="<->", color="#6b7280", lw=1))
        c_flange = 32 - yb if name == "up" else yb
        ax.text(21.5, (yb + (32 if name == "up" else 0)) / 2,
                f"{c_flange:.2f}", va="center", ha="left", color="#374151",
                fontsize=11)
        ax.set_xlim(-34, 100)
        ax.set_ylim(-5, 37)
        ax.set_aspect("equal")
        ax.axis("off")
        out[name] = (A, yb, I, s_top, s_bot)
    fig.savefig(HERE / "l5-ex1-section.png")
    plt.close(fig)
    return out


# ------------------------------------------- L5 Example 2, hand-truck axle
def axle_stress():
    Lw, xb, xs = 480.0, 90.0, 35.0       # wheel spacing, bracket, step (mm)
    R = 1200.0                           # N at each wheel
    D, d = 22.0, 15.0
    x = np.linspace(0, Lw, 4801)
    M = R * np.minimum(np.minimum(x, Lw - x), xb)          # N mm
    dia = np.where((x < xs) | (x > Lw - xs), d, D)
    s = 32 * M / (np.pi * dia ** 3)
    fig, axs = plt.subplots(2, 1, figsize=(8, 5.2), sharex=True)
    for a in axs:
        for sp in ("top", "right"):
            a.spines[sp].set_visible(False)
        a.axhline(0, color="#9ca3af", lw=0.8)
        for xx in (xs, Lw - xs):
            a.axvline(xx, color="#9ca3af", lw=0.8, ls=":")
    axs[0].fill_between(x, M / 1000, color=FILL)
    axs[0].plot(x, M / 1000, color=INK, lw=1.6)
    label_y(axs[0], "$M$ (N m)")
    Mstep = R * xs / 1000
    axs[0].set_yticks([0, Mstep, R * xb / 1000])
    axs[0].set_yticklabels(["0", f"{Mstep:.0f}", f"{R*xb/1000:.0f}"])
    axs[1].fill_between(x, s, color="#f3d0d0")
    axs[1].plot(x, s, color=INK, lw=1.6)
    label_y(axs[1], r"$M/Z$ (MPa)")
    s_step = 32 * R * xs / (np.pi * d ** 3)
    s_mid = 32 * R * xb / (np.pi * D ** 3)
    axs[1].plot([xs, Lw - xs], [s_step, s_step], "o", color=REACT)
    axs[1].set_yticks([0, s_mid, s_step])
    axs[1].set_yticklabels(["0", f"{s_mid:.1f}", f"{s_step:.1f}"])
    axs[1].set_xticks([0, xs, xb, Lw / 2, Lw - xb, Lw - xs, Lw])
    axs[1].set_xticklabels(["0", "35", "90", "240", "390", "445", "480"])
    axs[1].set_xlabel("$x$ from the left wheel center (mm)")
    fig.savefig(HERE / "l5-ex2-axle-stress.png")
    plt.close(fig)
    return Mstep, s_step, s_mid


# ---------------------------------------------- L6 Example 1, pallet stringer
def stringer_vm():
    Ls, e, P = 900.0, 150.0, 1200 * 9.81 / 6      # mm, mm, N
    xs = np.array([0, e, e, Ls - e, Ls - e, Ls])
    V = np.array([P, P, 0, 0, -P, -P])
    Mmax = P * e / 1000                             # N m
    fig, axs = vm_axes("mm")
    ax = axs[0]
    ax.plot([0, Ls], [0, 0], color=INK, lw=4, solid_capstyle="butt")
    pin(ax, 0, -6, 28); roller(ax, Ls, -6, 28)
    for xx in (e, Ls - e):
        arrow(ax, (xx, 70), (xx, 3), LOAD)
        ax.text(xx + 8, 58, f"{P:.0f} N", color=LOAD)
    for xx in (0, Ls):
        arrow(ax, (xx, -105), (xx, -42), REACT)
        ax.text(xx + (10 if xx == 0 else -10), -95, f"{P:.0f} N", color=REACT,
                ha="left" if xx == 0 else "right")
    ax.set_ylim(-110, 85)
    ax.set_xlim(-40, Ls + 40)
    axs[1].fill_between(xs, V, color=FILL)
    axs[1].plot(xs, V, color=INK, lw=1.6)
    label_y(axs[1], "$V$ (N)")
    axs[1].set_yticks([-P, 0, P])
    axs[1].set_yticklabels([f"{-P:.0f}", "0", f"{P:.0f}"])
    xm, Mm = [0, e, Ls - e, Ls], [0, Mmax, Mmax, 0]
    axs[2].fill_between(xm, Mm, color=FILL)
    axs[2].plot(xm, Mm, color=INK, lw=1.6)
    label_y(axs[2], "$M$ (N m)")
    axs[2].set_yticks([0, Mmax]); axs[2].set_yticklabels(["0", f"{Mmax:.0f}"])
    axs[2].set_xticks([0, e, Ls - e, Ls])
    axs[2].set_xticklabels(["0", "150", "750", "900"])
    fig.savefig(HERE / "l6-ex1-stringer-vm.png")
    plt.close(fig)
    return P, Mmax


# ----------------------------------------------- L6 Example 2, box section
def box_section():
    V = 40000.0
    rs = [(-100, 138, 200, 12), (-100, -150, 200, 12),
          (80, -138, 10, 276), (-90, -138, 10, 276)]
    A, yb, I = section_props(rs)
    fig, ax = plt.subplots(figsize=(10, 5.6))
    rects(ax, rs[2:])
    rects(ax, rs[1:2])
    rects(ax, rs[:1], fc=SHADE)
    for sy in (1, -1):
        for sz in (1, -1):
            y0, z0 = sy * 90, sz * 138
            ax.add_patch(Polygon([(y0, z0), (y0 + sy * 8, z0),
                                  (y0, z0 - sz * 8)], closed=True,
                                 fc="#7a5a12", ec="#7a5a12"))
    ax.plot([-125, 125], [0, 0], color=INK, lw=0.9, ls="--")
    ax.text(-128, 0, "NA", ha="right", va="center")
    ax.plot([0], [144], "o", color=INK, ms=4)
    ax.annotate("", xy=(-40, 144), xytext=(-40, 0),
                arrowprops=dict(arrowstyle="<->", color="#6b7280", lw=1))
    ax.text(-44, 72, "144", ha="right", va="center", color="#374151")
    ax.text(0, 158, "$A'$", ha="center", va="bottom")
    # shear stress through the depth, drawn to the right of the section
    x0, sc = 190, 9.0
    y = np.linspace(-150, 150, 3001)
    Q = np.where(np.abs(y) >= 138, 200 * (150 ** 2 - y ** 2) / 2,
                 2400 * 144 + 20 * (138 ** 2 - y ** 2) / 2)
    b = np.where(np.abs(y) >= 138, 200.0, 20.0)
    tau = V * Q / (I * b)
    ax.plot([x0, x0], [-150, 150], color=INK, lw=1.0)
    ax.fill_betweenx(y, x0, x0 + tau * sc, color="#d9e6c3")
    ax.plot(x0 + tau * sc, y, color=INK, lw=1.4)
    tmax = tau.max()
    t_web_top = V * 2400 * 144 / (I * 20)
    ax.text(x0 + tmax * sc + 4, 0, f"{tmax:.2f} MPa", va="center")
    ax.text(x0 + t_web_top * sc + 4, 138, f"{t_web_top:.2f}", va="center")
    ax.text(x0, -168, r"$\tau$", ha="center", va="top")
    ax.set_xlim(-170, 330)
    ax.set_ylim(-185, 180)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(HERE / "l6-ex2-section.png")
    plt.close(fig)
    return I, tmax, t_web_top


# ---------------------------------------------------- L7 Example 1, tie bar
def tie_bar_peak():
    F, w, t = 18000.0, 60.0, 6.0
    d = np.linspace(0.0, 30.0, 601)
    s0 = F / ((w - d) * t)
    Kt = 2 + (1 - d / w) ** 3
    smax = Kt * s0
    fig, ax = plt.subplots(figsize=(8, 4.4))
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.plot(d, smax, color=TENS, lw=2, label=r"peak, $K_t \sigma_0$")
    ax.plot(d, s0, color=INK, lw=1.6, label=r"net-section nominal, $\sigma_0$")
    ax.axhline(3 * F / (w * t), color="#9ca3af", lw=0.9, ls=":")
    d15 = 15.0
    s15 = (2 + (1 - d15 / w) ** 3) * F / ((w - d15) * t)
    ax.plot([d15], [s15], "o", color=TENS)
    ax.annotate(f"{s15:.1f}", (d15, s15), xytext=(d15 - 1.0, s15 + 10),
                ha="right", color=TENS)
    ax.set_xlabel("hole diameter $d$ (mm)")
    ax.set_ylabel("stress (MPa)")
    ax.set_xlim(0, 30)
    ax.set_ylim(0, 220)
    ax.set_yticks([0, 50, 100, 150, 200])
    ax.legend(frameon=False, loc="lower right")
    fig.savefig(HERE / "l7-ex1-peak.png")
    plt.close(fig)
    return s15


def paperback_frames():
    """L6 deck, the paperback at your desk: a stack of pages held at the
    spine, flat with a straight pen line across the page edges (step 1),
    then bent (step 2). Each page keeps its length L on its own mid-surface
    radius, so a page farther from the center of curvature sweeps a smaller
    angle and ends short of the one below it: the pen line breaks into
    steps. Both frames share one canvas so the second covers the first."""
    assets = HERE.parents[2] / "assets" / "figures"
    n, h, L, x0, Rb = 9, 0.30, 6.4, 0.35, 5.5
    page_fc, pen, spine_fc, lead = "#faf6ec", "#b04a32", "#556b8a", "#888888"

    def canvas():
        fig, ax = plt.subplots(figsize=(6.0, 3.7), dpi=200)
        ax.set_xlim(-0.7, 10.2)
        ax.set_ylim(-3.75, 3.0)
        ax.set_aspect("equal")
        ax.axis("off")
        fig.subplots_adjust(0, 0, 1, 1)
        ax.add_patch(Rectangle((0, -0.05), x0, n * h + 0.1, fc=spine_fc,
                               ec="#14203f", lw=1.6, zorder=3))
        ax.plot([0.15, 0.05], [-0.1, -0.55], color=lead, lw=1.0)
        ax.text(0.05, -0.62, "spine", ha="center", va="top", fontsize=15,
                color="#14203f")
        return fig, ax

    # step 1: flat pages and a straight pen line
    fig, ax = canvas()
    for i in range(n):
        ax.add_patch(Rectangle((x0, i * h), L, h, fc=page_fc, ec="#1f2d3d",
                               lw=1.0, zorder=2))
    ax.plot([x0 + L, x0 + L], [0, n * h], color=pen, lw=3.2, zorder=4)
    ax.plot([x0 + L + 0.08, x0 + L + 0.75], [2.0, 2.25], color=lead, lw=1.0)
    ax.text(x0 + L + 0.8, 2.25, "pen line", ha="left", va="center",
            fontsize=15, color=pen)
    with plt.rc_context({"savefig.bbox": "standard"}):
        fig.savefig(assets / "l6-deck-book-step1.png")
    plt.close(fig)

    # step 2: the same pages bent about a center below the spine
    fig, ax = canvas()
    xc, yc = x0, -Rb
    ends = []
    for i in range(n):
        r_in, r_out = Rb + i * h, Rb + (i + 1) * h
        theta = L / (Rb + (i + 0.5) * h)
        phi = np.linspace(0.0, theta, 120)
        xs = np.concatenate([xc + r_in * np.sin(phi), xc + r_out * np.sin(phi[::-1])])
        ys = np.concatenate([yc + r_in * np.cos(phi), yc + r_out * np.cos(phi[::-1])])
        ax.add_patch(Polygon(np.column_stack([xs, ys]), closed=True, fc=page_fc,
                             ec="#1f2d3d", lw=1.0, zorder=2))
        e_in = (xc + r_in * np.sin(theta), yc + r_in * np.cos(theta))
        e_out = (xc + r_out * np.sin(theta), yc + r_out * np.cos(theta))
        ax.plot([e_in[0], e_out[0]], [e_in[1], e_out[1]], color=pen, lw=3.2,
                zorder=4, solid_capstyle="butt")
        ends.append(e_out)
    tip = ends[4]
    ax.plot([tip[0] + 0.08, tip[0] + 1.0], [tip[1] - 0.05, tip[1] - 0.8],
            color=lead, lw=1.0)
    ax.text(tip[0] + 1.05, tip[1] - 0.85, "pen line,\nin steps",
            ha="left", va="top", fontsize=15, color=pen, linespacing=1.15)
    with plt.rc_context({"savefig.bbox": "standard"}):
        fig.savefig(assets / "l6-deck-book-step2.png")
    plt.close(fig)
    # the outermost page sweeps the smallest angle (degrees, inner and outer)
    return (round(float(np.degrees(L / (Rb + 0.5 * h))), 1),
            round(float(np.degrees(L / (Rb + (n - 0.5) * h))), 1))


if __name__ == "__main__":
    print("pump section:", pump_section())
    print("axle M_step, s_step, s_mid:", axle_stress())
    print("stringer P, M:", stringer_vm())
    print("box I, tau_max, tau at web top:", box_section())
    print("tie bar peak at 15 mm:", tie_bar_peak())
    print("paperback angles, bottom and top page:", paperback_frames())
