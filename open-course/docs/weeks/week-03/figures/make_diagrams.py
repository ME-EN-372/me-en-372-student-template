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
from matplotlib.patches import (FancyArrowPatch, FancyBboxPatch, Polygon,
                                Rectangle)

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
    ax.text(x0 + t_web_top * sc + 4, 138, f"{t_web_top:.2f} MPa", va="center")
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


def fiu_node_frames():
    """L6 deck, the Florida International University footbridge: a schematic,
    not to scale, of the north end of the span after NTSB report HAR-19/02
    (Figure 33, p. 93). The deck was cast first and diagonal member 11 later,
    onto the hardened deck, so member 11 and vertical member 12 meet the deck
    at node 11/12 across a cold joint (step 1). Member 11 is in compression;
    at the node its force C splits into a vertical part, carried down into
    the pier, and a horizontal part along the deck that has to cross the cold
    joint as a shear force (step 2). Both frames share one canvas so the
    second covers the first. The angle of member 11 is schematic."""
    assets = HERE.parents[2] / "assets" / "figures"
    concrete, lead, pier_fc = "#e5e7eb", "#888888", "#cfd4da"
    th = np.radians(35.0)
    xr, t_deck, y_can, t_can = 10.0, 0.9, 5.0, 0.45
    w12, w11 = 0.75, 0.80
    bx2 = xr - w12                      # right end of member 11's base
    bx1 = bx2 - w11 / np.sin(th)        # left end of member 11's base
    run = (y_can - t_deck) / np.tan(th)
    ux, uy = -np.cos(th), np.sin(th)    # unit vector up member 11's axis
    base_mid = np.array([(bx1 + bx2) / 2, t_deck])

    def top_arrow(ax, tail, tip, color, lw=2.6, ms=18):
        ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", color=color,
                                     lw=lw, mutation_scale=ms, shrinkA=0,
                                     shrinkB=0, zorder=7))

    def zigzag(ax, x, y0, y1):
        ys = np.linspace(y0 - 0.1, y1 + 0.1, 7)
        xs = x + np.array([0, -0.12, 0.12, -0.12, 0.12, -0.12, 0])
        ax.plot(xs, ys, color=INK, lw=1.2, zorder=4)

    def canvas():
        fig, ax = plt.subplots(figsize=(6.4, 4.0), dpi=200)
        ax.set_xlim(-0.9, 12.9)
        ax.set_ylim(-2.45, 6.2)
        ax.set_aspect("equal")
        ax.axis("off")
        fig.subplots_adjust(0, 0, 1, 1)
        # deck, canopy and pier
        ax.add_patch(Rectangle((0, 0), xr, t_deck, fc=concrete, ec=INK,
                               lw=1.5, zorder=2))
        ax.add_patch(Rectangle((0, y_can), xr, t_can, fc=concrete, ec=INK,
                               lw=1.5, zorder=2))
        zigzag(ax, 0, 0, t_deck)
        zigzag(ax, 0, y_can, y_can + t_can)
        ax.add_patch(Rectangle((xr - 1.7, -2.1), 1.5, 1.95, fc=pier_fc,
                               ec=INK, lw=1.5, zorder=2))
        ax.add_patch(Rectangle((xr - 1.55, -0.15), 1.2, 0.15, fc="#4b5563",
                               ec=INK, lw=1.0, zorder=2))
        # vertical 12 and diagonal 11, both cast onto the deck
        ax.add_patch(Rectangle((bx2, t_deck), w12, y_can - t_deck,
                               fc=concrete, ec=INK, lw=1.5, zorder=2))
        ax.add_patch(Polygon([(bx1, t_deck), (bx2, t_deck),
                              (bx2 - run, y_can), (bx1 - run, y_can)],
                             closed=True, fc=concrete, ec=INK, lw=1.5, zorder=2))
        # the cold joint under the node
        ax.plot([bx1 - 0.1, xr], [t_deck, t_deck], color=TENS, lw=3.0,
                ls=(0, (3, 1.6)), zorder=5)
        # labels
        ax.text(2.6, t_deck / 2, "deck, cast first", ha="center",
                va="center", fontsize=13, color=INK, zorder=6)
        ax.text(7.2, y_can + t_can + 0.2, "canopy", ha="left", va="bottom",
                fontsize=13, color=INK)
        mid11 = base_mid + 3.6 * np.array([ux, uy])
        ax.plot([mid11[0] - 0.35, 3.05], [mid11[1] - 0.2, 2.15], color=lead,
                lw=1.0, zorder=6)
        ax.text(3.0, 2.05, "member 11,\ncast later", ha="right", va="top",
                fontsize=13, color=INK, linespacing=1.15)
        ax.plot([xr + 0.05, xr + 0.55], [3.4, 3.4], color=lead, lw=1.0)
        ax.text(xr + 0.62, 3.4, "member 12", ha="left", va="center",
                fontsize=13, color=INK)
        ax.plot([7.9, 6.3], [t_deck - 0.03, -0.75], color=lead, lw=1.0,
                zorder=6)
        ax.text(6.25, -0.8, "cold joint", ha="right", va="top", fontsize=13,
                color=TENS)
        ax.text(xr + 0.0, -1.2, "pier", ha="left", va="center", fontsize=13,
                color=INK)
        arrow(ax, (3.4, 6.0), (0.9, 6.0), lead, lw=1.4, ms=12)
        ax.text(3.55, 6.0, "toward midspan", ha="left", va="center",
                fontsize=12, color=lead)
        return fig, ax

    fig, ax = canvas()
    with plt.rc_context({"savefig.bbox": "standard"}):
        fig.savefig(assets / "l6-deck-fiu-node-step1.png")
    plt.close(fig)

    # step 2: the compression in member 11 and its two parts at the node
    fig, ax = canvas()
    p_tail = base_mid + 3.0 * np.array([ux, uy])
    p_tip = base_mid + 1.05 * np.array([ux, uy])
    top_arrow(ax, tuple(p_tail), tuple(p_tip), LOAD, lw=3.0, ms=20)
    ax.text(p_tail[0] + 0.15, p_tail[1] + 0.3, "$C$", ha="left",
            va="bottom", fontsize=16, color=LOAD)
    # horizontal part along the joint, and the deck holding it back
    y_up, y_dn = t_deck + 0.28, t_deck - 0.28
    top_arrow(ax, (bx1 - 0.2, y_up), (bx1 + 1.55, y_up), TENS)
    top_arrow(ax, (bx1 + 1.55, y_dn), (bx1 + 0.1, y_dn), TENS)
    ax.text(bx1 - 1.0, y_up - 0.1, r"$C\,\cos\,\theta$", ha="right",
            va="bottom", fontsize=15, color=TENS)
    # vertical part down into the pier
    xv = xr - 0.95
    top_arrow(ax, (xv, t_deck - 0.05), (xv, -1.35), LOAD)
    ax.text(xr - 1.8, -1.45, r"$C\,\sin\,\theta$", ha="right", va="center",
            fontsize=15, color=LOAD)
    # the angle of member 11 from the deck, marked where it meets the canopy
    cx, cy = bx2 - run, y_can
    arc = np.linspace(-th, 0.0, 40)
    ax.plot(cx + 1.25 * np.cos(arc), cy + 1.25 * np.sin(arc), color=INK,
            lw=1.2, zorder=6)
    ax.text(cx + 1.6 * np.cos(-th / 2), cy + 1.6 * np.sin(-th / 2),
            r"$\theta$", ha="center", va="center", fontsize=15, color=INK)
    with plt.rc_context({"savefig.bbox": "standard"}):
        fig.savefig(assets / "l6-deck-fiu-node-step2.png")
    plt.close(fig)
    return round(float(np.degrees(th)), 1)


# ------------------------------------------- deck frames redrawn by script
# The frames below replace as-taught deck frames whose callouts were
# sentences. Each set keeps its canvas, layout and order of reveal; the
# sentences now live on the slide. Coordinates are pixels on the canvas,
# y down, so the frames of one set line up exactly.
D_INK, D_FILL, D_RUST = "#0e2841", "#e3e9f1", "#b0533a"
D_GRAY, D_TEAL, D_PURPLE, D_DOT = "#8a8a8a", "#156082", "#7252a6", "#b3bdc9"


def px_canvas(w, h, dpi=200):
    """A figure of w x h pixels whose data coordinates are those pixels,
    y down."""
    fig = plt.figure(figsize=(w / dpi, h / dpi), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(h, 0)
    ax.axis("off")
    return fig, ax


def save_frame(fig, name):
    assets = HERE.parents[2] / "assets" / "figures"
    with plt.rc_context({"savefig.bbox": "standard"}):
        fig.savefig(assets / name, dpi=fig.dpi)
    plt.close(fig)


def px_arrow(ax, tail, tip, color, lw=1.0, ms=8, style="-|>", z=4):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle=style, color=color,
                                 lw=lw, mutation_scale=ms, shrinkA=0,
                                 shrinkB=0, zorder=z))


def centroid_frames():
    """L5 deck, slide 4: where the neutral axis of a T sits. Step 1 is the
    section with a strip dA at height y above the axis; step 2 adds the
    linear stress, pushes above the axis and pulls below; step 3 marks the
    centroid, mid-height and the two fiber distances. The axis is drawn
    through the centroid computed from the drawn rectangles."""
    rs = [(150.5, 251.5, 456.0, 91.0), (332.5, 342.5, 92.0, 365.0)]
    _A, yna, _I = section_props(rs)
    y_top, y_bot = 251.5, 707.5
    y_mid = (y_top + y_bot) / 2
    x0, k = 836.0, 143.0 / (y_bot - yna)      # profile base, px per px

    def frame(step):
        with plt.rc_context({"mathtext.fontset": "cm"}):
            fig, ax = px_canvas(1184, 800)
            rects(ax, rs, fc=D_FILL, ec=D_INK, lw=1.45, zorder=2)
            # the flange is one piece: hide the seam with the web
            ax.add_patch(Rectangle((334.5, 340.0), 88.0, 5.0, fc=D_FILL,
                                   lw=0, zorder=3))
            ax.add_patch(Rectangle((150.5, 284.0), 456.0, 21.0, fc=D_RUST,
                                   ec=D_INK, lw=0.6, zorder=3))
            ax.plot([74, 681], [yna, yna], color=D_GRAY, lw=1.1,
                    ls=(0, (6.7, 2.7)), zorder=4)
            if step == 1:
                # the strip and its height y belong to the first frame only
                ax.text(32, 99, r"strip of area $dA$", ha="left",
                        va="center", fontsize=12.5, color=D_RUST)
                ax.plot([163, 195], [128, 281], color=D_GRAY, lw=0.8,
                        zorder=4)
                px_arrow(ax, (112, yna - 3), (112, 297), D_INK, lw=0.8,
                         ms=9, style="<->")
                ax.text(96, 349, r"$y$", ha="right", va="center",
                        fontsize=14, color=D_INK)
            if step >= 2:
                ax.plot([688, x0], [yna, yna], color=D_DOT, lw=0.8,
                        ls=(0, (1, 2)), zorder=1)
                ax.plot([x0, x0], [y_top, y_bot], color=D_INK, lw=0.5)
                ax.plot([x0 - k * (yna - y_top), x0 + k * (y_bot - yna)],
                        [y_top, y_bot], color=D_INK, lw=0.6)
                for y in np.linspace(260.0, 699.0, 13):
                    if abs(y - yna) < 20:
                        continue
                    s = k * (y - yna)
                    px_arrow(ax, (x0, y), (x0 + s, y),
                             D_TEAL if s < 0 else D_RUST, lw=1.1, ms=8)
                ax.text(880, 256, "pushes", ha="left", va="center",
                        fontsize=12.5, color=D_TEAL)
                ax.text(991, 654, "pulls", ha="left", va="center",
                        fontsize=12.5, color=D_RUST)
            if step >= 3:
                ax.add_patch(plt.Circle((378.5, yna), 8.5, fc=D_INK, lw=0,
                                        zorder=6))
                ax.plot([75, 676], [y_mid, y_mid], color=D_PURPLE, lw=0.8,
                        ls=(0, (1, 1.5)), zorder=4)
                ax.plot([152, 371], [530, 404], color=D_GRAY, lw=0.8,
                        zorder=5)
                ax.text(32, 545, "centroid", ha="left", va="center",
                        fontsize=12.5, color=D_INK)
                ax.plot([84, 60], [630, 483], color=D_GRAY, lw=0.8, zorder=5)
                ax.text(32, 652, "mid-height", ha="left", va="center",
                        fontsize=12.5, color=D_PURPLE)
                px_arrow(ax, (644.5, y_top + 2), (644.5, yna - 2), D_INK,
                         lw=0.8, ms=9, style="<->")
                ax.text(652, (y_top + yna) / 2, r"$c_{\mathrm{top}}$",
                        ha="left", va="center", fontsize=14, color=D_INK)
                px_arrow(ax, (561, yna + 2), (561, y_bot - 2), D_INK, lw=0.8,
                         ms=9, style="<->")
                ax.text(568, (yna + y_bot) / 2, r"$c_{\mathrm{bottom}}$",
                        ha="left", va="center", fontsize=14, color=D_INK)
            save_frame(fig, f"l5-deck-centroid-step{step}.png")

    for step in (1, 2, 3):
        frame(step)
    # the axis sits above mid-height: top fiber nearer than bottom (px)
    return round(yna - y_top, 1), round(y_bot - yna, 1)


D_TAN = "#e8d9b8"


def plane_frames():
    """L5 deck, slide 3: plane sections stay plane. Step 1 is a straight
    piece with two neighboring sections, the neutral axis and a fiber at
    height y; step 2 bends it about the center of curvature O, keeping the
    length of the neutral axis; step 3 labels the two arc lengths."""
    x_l, x_r, y_t, y_b = 316.0, 816.0, 431.0, 684.0   # the straight piece
    y_na, y_f = 558.0, 488.0                          # axis and fiber
    xs1, xs2 = 449.0, 685.0                           # the two sections
    xm = (x_l + x_r) / 2
    O = np.array([566.0, 103.0])
    rho = y_na - O[1]                                 # px
    yy = y_na - y_f                                   # fiber height y, px
    half = (x_r - x_l) / 2 / rho                      # keeps the axis length
    th1, th2 = (xs1 - xm) / rho, (xs2 - xm) / rho     # section angles
    r_t, r_b = rho - (y_na - y_t), rho + (y_b - y_na)

    def pt(r, th):
        return O[0] + r * np.sin(th), O[1] + r * np.cos(th)

    def arc(r, a, b, n=80):
        th = np.linspace(a, b, n)
        return O[0] + r * np.sin(th), O[1] + r * np.cos(th)

    def base(step):
        fig, ax = px_canvas(1184, 832)
        return fig, ax

    with plt.rc_context({"mathtext.fontset": "cm"}):
        # step 1: the straight piece
        fig, ax = base(1)
        ax.add_patch(Rectangle((x_l, y_t), x_r - x_l, y_b - y_t, fc=D_TAN,
                               ec=D_INK, lw=1.5, zorder=2))
        for xs in (xs1, xs2):
            ax.plot([xs, xs], [y_t, y_b], color=D_INK, lw=2.0, zorder=4)
        ax.plot([xs1, xs2], [y_f, y_f], color=D_PURPLE, lw=2.9, zorder=5,
                solid_capstyle="butt")
        ax.plot([xs2, x_r - 4], [y_f, y_f], color=D_DOT, lw=0.8,
                ls=(0, (1, 2)), zorder=3)
        ax.plot([268, 870], [y_na, y_na], color=D_GRAY, lw=1.1,
                ls=(0, (6.7, 2.7)), zorder=4)
        px_arrow(ax, (795, y_f + 2), (795, y_na - 2), D_INK, lw=0.8, ms=9,
                 style="<->", z=6)
        ax.text(828, (y_f + y_na) / 2, r"$y$", ha="left", va="center",
                fontsize=14, color=D_INK)
        ax.text(78, 316, r"fiber at height $y$", ha="left", va="center",
                fontsize=14, color=D_PURPLE)
        ax.plot([270, 520], [342, y_f - 3], color=D_GRAY, lw=0.8, zorder=6)
        ax.text(910, 652, "neutral axis", ha="left", va="center",
                fontsize=14, color=D_INK)
        ax.plot([962, 862], [628, y_na + 2], color=D_GRAY, lw=0.8, zorder=6)
        ax.text(xm, 768, "two neighboring cross sections", ha="center",
                va="center", fontsize=14, color=D_INK)
        ax.plot([xm - 40, xs1 + 2], [745, y_b + 4], color=D_GRAY, lw=0.8,
                zorder=6)
        ax.plot([xm + 40, xs2 - 2], [745, y_b + 4], color=D_GRAY, lw=0.8,
                zorder=6)
        save_frame(fig, "l5-deck-plane-step1.png")

        def bent(step):
            fig, ax = base(step)
            xo, yo = arc(r_b, -half, half)
            xi, yi = arc(r_t, half, -half)
            ax.add_patch(Polygon(np.column_stack([np.r_[xo, xi],
                                                  np.r_[yo, yi]]),
                                 closed=True, fc=D_TAN, ec=D_INK, lw=1.5,
                                 zorder=2))
            for th in (th1, th2):
                (xa, ya), (xb, yb) = pt(r_t, th), pt(r_b, th)
                ax.plot([xa, xb], [ya, yb], color=D_INK, lw=2.0, zorder=4)
                ax.plot([O[0], xa], [O[1], ya], color=D_DOT, lw=0.9,
                        ls=(0, (4, 3)), zorder=3)
            xa, ya = arc(rho - yy, th1, th2)
            ax.plot(xa, ya, color=D_PURPLE, lw=2.9, zorder=5,
                    solid_capstyle="butt")
            xa, ya = arc(rho, -half - 0.06, half + 0.06)
            ax.plot(xa, ya, color=D_GRAY, lw=1.1, ls=(0, (6.7, 2.7)),
                    zorder=4)
            ax.add_patch(plt.Circle(tuple(O), 6.5, fc=D_INK, lw=0, zorder=6))
            ax.text(O[0] + 20, O[1] + 20, r"$O$", ha="left", va="center",
                    fontsize=15, color=D_INK)
            xa, ya = arc(95.0, th1, th2)
            ax.plot(xa, ya, color=D_INK, lw=1.0, zorder=5)
            ax.text(O[0], O[1] + 150, r"$d\theta$", ha="center",
                    va="center", fontsize=15, color=D_INK)
            # rho, from O to the axis just past the end of the piece
            xe, ye = pt(rho, half + 0.06)
            ax.plot([O[0], xe], [O[1], ye], color=D_DOT, lw=1.0, zorder=3)
            ax.text(735, 272, r"$\rho$", ha="center", va="center",
                    fontsize=15, color=D_INK)
            return fig, ax

        fig, ax = bent(2)
        save_frame(fig, "l5-deck-plane-step2.png")

        fig, ax = bent(3)
        xf, yf = pt(rho - yy, 0.5 * th1)
        ax.text(25, 200, r"$(\rho - y)\,d\theta$", ha="left", va="center",
                fontsize=15, color=D_PURPLE)
        ax.text(25, 250, "fiber", ha="left", va="center", fontsize=14,
                color=D_PURPLE)
        ax.plot([90, xf], [262, yf - 3], color=D_PURPLE, lw=0.8, zorder=6)
        xn, yn = pt(rho, 0.6 * th2)
        ax.text(935, 685, r"$\rho\,d\theta$", ha="left", va="center",
                fontsize=15, color=D_INK)
        ax.text(935, 735, "neutral axis", ha="left", va="center",
                fontsize=14, color=D_INK)
        ax.plot([925, xn], [700, yn + 2], color=D_GRAY, lw=0.8, zorder=6)
        save_frame(fig, "l5-deck-plane-step3.png")
    # the fiber's arc is shorter than the axis's by the factor (rho - y)/rho
    return round(float(rho), 1), round(float(yy), 1)


def profile_frames():
    """L5 deck, slide 5: the bending stress across the depth. Step 1 is a
    piece sagging under end moments M > 0; step 2 adds the linear stress,
    compression on top and tension below, largest at the distance c; step 3
    adds a hogging piece, M < 0, with the profile flipped."""
    xl, xr, half_d = 190.0, 495.0, 86.5     # piece ends and half depth, px
    xc = (xl + xr) / 2
    x0, smax = 778.0, 127.0                 # profile base, peak length, px

    def piece(ax, y_na, sag, sign):
        """A bent piece whose axis is at y_na at the ends and sags by sag
        (px, down positive) at mid-length; sign +1 sagging, -1 hogging."""
        xs = np.linspace(xl, xr, 80)
        bow = sag * (1 - ((xs - xc) / (xr - xc)) ** 2)
        top, bot = y_na - half_d + bow, y_na + half_d + bow
        ax.add_patch(Polygon(np.column_stack([np.r_[xs, xs[::-1]],
                                              np.r_[top, bot[::-1]]]),
                             closed=True, fc=D_TAN, ec=D_INK, lw=1.5,
                             zorder=2))
        ax.plot(xs, y_na + bow, color=D_GRAY, lw=1.1, ls=(0, (6.7, 2.7)),
                zorder=3)
        # end moments: clockwise at the left end of a sagging piece
        for side in (-1, 1):
            xa = xl - 30 if side < 0 else xr + 30
            t = np.linspace(-1, 1, 40)
            ys = y_na - half_d * 1.05 * t * sign     # up for sagging
            xs_ = xa + side * 25 * (1 - t ** 2)
            ax.plot(xs_[:-3], ys[:-3], color=D_RUST, lw=2.2, zorder=4)
            px_arrow(ax, (xs_[-4], ys[-4]), (xs_[-1], ys[-1]), D_RUST,
                     lw=2.2, ms=16)
            ax.text(xa + side * 22, y_na - half_d - 38, r"$M$",
                    ha="center", va="center", fontsize=16, color=D_RUST)

    def profile(ax, y_na, sign):
        """sign +1: compression on top (sagging); -1: tension on top."""
        y_t, y_b = y_na - half_d, y_na + half_d
        ax.plot([x0, x0], [y_t, y_b], color=D_INK, lw=1.2, zorder=3)
        ax.plot([x0 - sign * smax, x0 + sign * smax], [y_t, y_b],
                color=D_INK, lw=1.2, zorder=3)
        for y in np.linspace(y_t, y_b, 9):
            if abs(y - y_na) < 1:
                continue
            s = sign * smax * (y - y_na) / half_d
            px_arrow(ax, (x0, y), (x0 + s, y), D_RUST if s > 0 else D_TEAL,
                     lw=1.6, ms=10)
        ax.plot([735, 822], [y_na, y_na], color=D_GRAY, lw=1.1,
                ls=(0, (4, 3)), zorder=3)
        top_lab = ("compression", D_TEAL) if sign > 0 else ("tension", D_RUST)
        bot_lab = ("tension", D_RUST) if sign > 0 else ("compression", D_TEAL)
        ax.text(925, y_t, top_lab[0], ha="left", va="center", fontsize=14,
                color=top_lab[1])
        ax.text(925, y_na, "zero", ha="left", va="center", fontsize=14,
                color=D_GRAY)
        ax.text(925, y_b, bot_lab[0], ha="left", va="center", fontsize=14,
                color=bot_lab[1])

    y1, y2 = 285.0, 740.0      # the two axes at the ends of the pieces
    with plt.rc_context({"mathtext.fontset": "cm"}):
        for step in (1, 2, 3):
            fig, ax = px_canvas(1184, 992)
            ax.text(25, 92, r"sagging, $M > 0$", ha="left", va="center",
                    fontsize=17, color=D_INK)
            piece(ax, y1, 16.0, +1)
            if step >= 2:
                profile(ax, y1 + 16.0, +1)
                px_arrow(ax, (812, y1 + 16.0 - half_d + 2), (812, y1 + 14.0),
                         D_INK, lw=1.0, ms=10, style="<->", z=6)
                ax.text(824, y1 + 16.0 - half_d / 2, r"$c$", ha="left",
                        va="center", fontsize=16, color=D_INK)
            if step >= 3:
                ax.text(25, 555, r"hogging, $M < 0$", ha="left",
                        va="center", fontsize=17, color=D_INK)
                piece(ax, y2, -16.0, -1)
                profile(ax, y2 - 16.0, -1)
            save_frame(fig, f"l5-deck-profile-step{step}.png")
    return half_d, smax


def slab_frames():
    """L6 deck, slide 5: where VQ/(Ib) comes from. Step 1 is a slice dx
    long with M on its left face and M + dM on its right; step 2 draws the
    bending stresses on the two faces, larger on the right; step 3 keeps
    only the block above a cut at y1, whose end forces do not balance;
    step 4 adds the shear on the cut, b wide."""
    bx0, bx1, y_t, y_b = 148.0, 1052.0, 237.0, 554.0   # the beam
    sx0, sx1 = 398.0, 803.0                            # the slice
    y_na = (y_t + y_b) / 2
    y_cut = 351.0
    rows = [240.0, 279.0, 318.0, 357.0, 434.0, 473.0, 512.0, 551.0]
    k_l, k_r = 0.54, 0.54 * 1.55          # px of arrow per px of height
    faint, edge = "#f3f5f9", "#b9bfcc"

    def base(step):
        fig, ax = px_canvas(1184, 800)
        ax.add_patch(Rectangle((bx0, y_t), bx1 - bx0, y_b - y_t, fc=faint,
                               ec=edge, lw=1.0, zorder=1))
        for xs, lab in ((sx0, r"$x$"), (sx1, r"$x + dx$")):
            ax.plot([xs, xs], [572, 606], color=D_INK, lw=1.2)
            ax.text(xs, 636, lab, ha="center", va="center", fontsize=16,
                    color=D_INK)
        if step <= 2:
            ax.add_patch(Rectangle((sx0, y_t), sx1 - sx0, y_b - y_t,
                                   fc=D_FILL, ec=D_INK, lw=1.6, zorder=2))
        else:
            for xs in (sx0, sx1):
                ax.plot([xs, xs], [y_t, y_b], color=edge, lw=1.0, zorder=2)
            ax.add_patch(Rectangle((sx0, y_t), sx1 - sx0, y_cut - y_t,
                                   fc=D_FILL, ec=D_INK, lw=1.6, zorder=3))
        ax.plot([bx0, bx1], [y_na, y_na], color=D_GRAY, lw=1.0,
                ls=(0, (6.7, 2.7)), zorder=2)
        return fig, ax

    def face_arrows(ax, ys):
        for y in ys:
            h = y_na - y                  # up positive
            # compression above the axis pushes on a face, tension below
            # pulls it: every head sits on the face
            px_arrow(ax, (sx0 - k_l * h, y), (sx0, y), D_TEAL, lw=1.8,
                     ms=12, z=5)
            px_arrow(ax, (sx1 + k_r * h, y), (sx1, y), D_TEAL, lw=1.8,
                     ms=12, z=5)

    with plt.rc_context({"mathtext.fontset": "cm"}):
        # step 1: the slice and its two moments
        fig, ax = base(1)
        for side in (-1, 1):
            # a C-shaped arc from the bottom, around the face, to the top:
            # clockwise on the left face, counterclockwise on the right
            xc = sx0 + 50 if side < 0 else sx1 - 43
            t = np.linspace(-1, 1, 80)
            xs = xc + side * 103 * np.sqrt(np.clip(1 - t ** 2, 0, 1))
            ys = y_na - 116 * t
            ax.plot(xs[:-6], ys[:-6], color=D_PURPLE, lw=2.6, zorder=6)
            px_arrow(ax, (xs[-7], ys[-7]), (xs[-1], ys[-1]), D_PURPLE,
                     lw=2.6, ms=18, z=6)
        ax.text(sx0 - 145, y_na, r"$M$", ha="center", va="center",
                fontsize=19, color=D_PURPLE, zorder=7,
                bbox=dict(fc="white", ec="none", pad=1.5))
        ax.text(sx1 + 180, y_na, r"$M + dM$", ha="center", va="center",
                fontsize=19, color=D_PURPLE, zorder=7,
                bbox=dict(fc="white", ec="none", pad=1.5))
        save_frame(fig, "l6-deck-slab-step1.png")

        # step 2: the bending stresses on both faces
        fig, ax = base(2)
        face_arrows(ax, rows)
        save_frame(fig, "l6-deck-slab-step2.png")

        # steps 3 and 4: the block above the cut at y1
        for step in (3, 4):
            fig, ax = base(step)
            face_arrows(ax, [y for y in rows if y < y_cut])
            ax.plot([335, 870], [y_cut, y_cut], color=D_RUST, lw=2.4,
                    ls=(0, (5, 3)), zorder=4)
            px_arrow(ax, (92, y_t), (92, y_na), D_INK, lw=1.2, ms=12,
                     style="<->", z=6)
            ax.text(70, (y_t + y_na) / 2, r"$c$", ha="center", va="center",
                    fontsize=18, color=D_INK)
            px_arrow(ax, (215, y_cut), (215, y_na), D_INK, lw=1.2, ms=10,
                     style="<->", z=6)
            ax.text(198, (y_cut + y_na) / 2, r"$y_1$", ha="right",
                    va="center", fontsize=18, color=D_INK)
            if step == 4:
                for x in np.linspace(430, 760, 5):
                    px_arrow(ax, (x, y_cut + 2), (x + 45, y_cut + 2),
                             D_RUST, lw=2.2, ms=14, z=6)
                ax.plot([790, 860], [y_cut + 6, 452], color=D_GRAY, lw=0.9,
                        zorder=6)
                ax.text(868, 482, r"$\tau$ on the cut," + "\n" +
                        r"width $b$", ha="left", va="center", fontsize=16,
                        color=D_RUST, linespacing=1.2)
            save_frame(fig, f"l6-deck-slab-step{step}.png")
    return y_na, y_cut


def nominal_frames():
    """L7 deck, slide 3: Kt = sigma_max / sigma_0. Step 1 is a bar with a
    central hole pulled by F, with the cut through the hole; step 2 is the
    left piece and the stress on the cut, peaking at the edge of the hole;
    step 3 adds the nominal stress sigma_0 over the net section.

    The drawn stress follows the Kirsch shape, A + B[(a/y)^2/2 +
    3(a/y)^4/2], with A and B set so that the peak is Kt sigma_0 (Kt from
    Heywood's fit for this d/w, as on the L7 page) and the stress averages
    sigma_0 over the net section, as equilibrium requires."""
    bar_fc = "#dce3ec"
    x0, x1, y_t, y_b = 169.5, 1100.0, 237.5, 609.5
    xc, a = 634.5, 37.5                         # cut line, hole radius
    yc, hh = (y_t + y_b) / 2, (y_b - y_t) / 2
    dw = 2 * a / (y_b - y_t)
    kt = 2 + (1 - dw) ** 3                      # Heywood, net section
    s0 = 122.0                                  # sigma_0, px
    f = lambda y: 0.5 * (a / y) ** 2 + 1.5 * (a / y) ** 4
    fbar = (0.5 * a * (1 - a / hh) + 0.5 * a * (1 - (a / hh) ** 3)) / (hh - a)
    B = (kt - 1) / (2 - fbar)
    A = 1 - B * fbar
    sig = lambda y: s0 * (A + B * f(y))          # y from the hole center

    def force(ax, x_from, x_to, lab_x):
        px_arrow(ax, (x_from, yc), (x_to, yc), D_RUST, lw=3.2, ms=22)
        ax.text(lab_x, yc - 58, r"$F$", ha="center", va="center",
                fontsize=20, color=D_RUST)

    with plt.rc_context({"mathtext.fontset": "cm"}):
        # step 1: the whole bar, the hole and the cut
        fig, ax = px_canvas(1344, 736)
        ax.add_patch(Rectangle((x0, y_t), x1 - x0, y_b - y_t, fc=bar_fc,
                               ec=D_INK, lw=1.6, zorder=2))
        ax.add_patch(plt.Circle((xc, yc), a, fc="white", ec=D_INK, lw=1.8,
                                zorder=3))
        force(ax, x0, 30, 78)
        force(ax, x1, 1240, 1222)
        ax.plot([xc, xc], [185, 665], color=D_GRAY, lw=1.6, ls=(0, (5, 3)),
                zorder=4)
        ax.text(xc, 165, "cut", ha="center", va="center", fontsize=15,
                color=D_INK)
        save_frame(fig, "l7-deck-nominal-step1.png")

        for step in (2, 3):
            fig, ax = px_canvas(1344, 736)
            th = np.linspace(np.pi / 2, 3 * np.pi / 2, 60)
            notch = np.column_stack([xc + a * np.cos(th), yc - a * np.sin(th)])
            outline = np.vstack([[xc, y_t], [x0, y_t], [x0, y_b], [xc, y_b],
                                 [xc, yc + a], notch[::-1], [xc, yc - a]])
            ax.add_patch(Polygon(outline, closed=True, fc=bar_fc, ec=D_INK,
                                 lw=1.6, zorder=2))
            force(ax, x0, 30, 78)
            for sgn in (-1, 1):
                yy = np.linspace(a, hh, 120)
                ax.plot(xc + sig(yy), yc + sgn * yy, color=D_RUST, lw=1.2,
                        zorder=4)
                for y in np.linspace(a, hh, 7):
                    px_arrow(ax, (xc, yc + sgn * y), (xc + sig(y), yc + sgn * y),
                             D_RUST, lw=1.6, ms=10, z=5)
            if step == 3:
                for y0_, y1_ in ((y_t, yc - a), (yc + a, y_b)):
                    ax.plot([xc + s0, xc + s0], [y0_, y1_], color=D_TEAL,
                            lw=2.4, ls=(0, (4, 2.5)), zorder=6)
                ax.text(xc + s0 + 22, 642, r"$\sigma_0$", ha="center",
                        va="center", fontsize=20, color=D_TEAL)
                ax.text(xc + sig(a) + 12, yc - a - 14,
                        r"$\sigma_{\mathrm{max}}$", ha="left", va="center",
                        fontsize=20, color=D_RUST)
                ax.plot([330, xc - 2], [676, 545], color=D_GRAY, lw=1.0,
                        zorder=6)
                ax.text(325, 690, "net section", ha="right", va="center",
                        fontsize=16, color=D_INK)
            save_frame(fig, f"l7-deck-nominal-step{step}.png")
    # the drawn stress must average sigma_0 and peak at Kt sigma_0
    yy = np.linspace(a, hh, 20001)
    return (round(kt, 3), round(float(np.trapezoid(sig(yy), yy) / (hh - a) / s0), 4),
            round(float(sig(a) / s0), 3))


COMET_DP = 8.25     # psi, the Comet's cabin pressure difference at cruise


def flights_frames():
    """L7 deck, slide 10: the Comet's cabin, loaded on every flight. Step 1
    is the cabin pushed outward by the pressure difference and one flight's
    pressurization, one load cycle; step 2 repeats it flight after flight.
    The pressure difference is the deck's stated 8.25 psi (COMET_DP)."""
    fus_fc = "#dce3ec"
    y0, y_dp = 760.0, 474.0              # plot rows of 0 and COMET_DP
    xa0, xa1, ya_top = 307.0, 1126.0, 396.0

    def pulse(ax, xs):
        ax.plot([xs, xs + 14, xs + 60, xs + 74], [y0, y_dp, y_dp, y0],
                color=D_TEAL, lw=2.6, solid_joinstyle="miter", zorder=4)

    def canvas():
        fig, ax = px_canvas(1184, 864)
        # the cabin, a capsule with windows, pushed outward by the pressure
        ax.add_patch(FancyBboxPatch((372 + 58, 63), 1060 - 372 - 116, 116,
                                    boxstyle="round,pad=0,rounding_size=58",
                                    fc=fus_fc, ec=D_INK, lw=1.6, zorder=2,
                                    mutation_aspect=1))
        for x in np.linspace(487, 970, 9):
            ax.add_patch(Rectangle((x - 13, 93), 26, 26, fc="white",
                                   ec=D_INK, lw=1.2, zorder=3))
        for x in np.linspace(470, 985, 6):
            px_arrow(ax, (x, 60), (x, 14), D_RUST, lw=1.8, ms=12)
            px_arrow(ax, (x, 182), (x, 228), D_RUST, lw=1.8, ms=12)
        ax.text(1092, 36, r"$\Delta p$", ha="center", va="center",
                fontsize=19, color=D_RUST)
        # the plot of pressure difference against flights
        ax.plot([xa0, xa0], [y0, ya_top], color=D_INK, lw=1.0)
        ax.plot([xa0, xa1], [y0, y0], color=D_INK, lw=1.0)
        ax.plot([xa0 - 8, xa0], [y_dp, y_dp], color=D_INK, lw=1.0)
        ax.text(xa0 - 20, y_dp, f"{COMET_DP:.2f}", ha="right", va="center",
                fontsize=16, color=D_INK)
        ax.text(xa0 - 20, y0, "0", ha="right", va="center", fontsize=16,
                color=D_INK)
        ax.text(285, 308, "cabin pressure\ndifference,\n" +
                r"$\Delta p$ (psi)", ha="right", va="center", fontsize=14,
                color=D_INK, linespacing=1.3)
        ax.text(716, 790, "flights", ha="center", va="center", fontsize=16,
                color=D_INK)
        return fig, ax

    with plt.rc_context({"mathtext.fontset": "cm"}):
        fig, ax = canvas()
        pulse(ax, 324.0)
        ax.plot([392, 455], [y_dp + 6, 520], color=D_GRAY, lw=1.0, zorder=5)
        ax.text(462, 528, "one load cycle", ha="left", va="center",
                fontsize=16, color=D_INK)
        save_frame(fig, "l7-deck-flights-step1.png")

        fig, ax = canvas()
        for k in range(9):
            pulse(ax, 324.0 + 85.0 * k)
        ax.text(1102, 640, r"$\cdots$", ha="center", va="center",
                fontsize=22, color=D_TEAL)
        save_frame(fig, "l7-deck-flights-step2.png")
    return COMET_DP


def ruler_frames():
    """L5 deck, slide 7: a 30 x 3 mm ruler bent flat and on edge, about a
    horizontal axis in both. Step 1 is the two sections with their sizes;
    step 2 adds the section modulus of each, Z = b h^2 / 6."""
    b, t = 30.0, 3.0                           # mm, the slide's ruler
    k = 343.0 / b                              # px per mm
    z_flat, z_edge = b * t ** 2 / 6, t * b ** 2 / 6
    y_ax = 386.5                               # the bending axis, px
    fx0, ex0 = 137.0, 864.0                    # left edges of the sections
    with plt.rc_context({"mathtext.fontset": "cm"}):
        for step in (1, 2):
            fig, ax = px_canvas(1120, 704)
            # flat: 30 mm across, 3 mm deep
            ax.add_patch(Rectangle((fx0, y_ax - k * t / 2), k * b, k * t,
                                   fc=D_FILL, ec=D_INK, lw=1.8, zorder=2))
            ax.plot([103, 513], [y_ax, y_ax], color=D_GRAY, lw=1.1,
                    ls=(0, (6.7, 2.7)), zorder=3)
            ax.text(fx0 + k * b / 2, 248, "flat", ha="center", va="center",
                    fontsize=15, fontweight="bold", color=D_INK)
            px_arrow(ax, (fx0, 450), (fx0 + k * b, 450), D_INK, lw=0.9,
                     ms=11, style="<->")
            ax.text(fx0 + k * b / 2, 478, f"{b:.0f} mm", ha="center",
                    va="center", fontsize=14, color=D_INK)
            ax.text(45, 297, f"{t:.0f} mm", ha="left", va="center",
                    fontsize=14, color=D_INK)
            ax.plot([92, fx0 - 2], [322, y_ax - k * t / 2 - 2], color=D_GRAY,
                    lw=0.9)
            # on edge: 3 mm across, 30 mm deep
            ax.add_patch(Rectangle((ex0, y_ax - k * b / 2), k * t, k * b,
                                   fc=D_FILL, ec=D_INK, lw=1.8, zorder=2))
            ax.plot([830, 935], [y_ax, y_ax], color=D_GRAY, lw=1.1,
                    ls=(0, (6.7, 2.7)), zorder=3)
            ax.text(ex0 + k * t / 2, 168, "on edge", ha="center",
                    va="center", fontsize=15, fontweight="bold", color=D_INK)
            px_arrow(ax, (932, y_ax - k * b / 2), (932, y_ax + k * b / 2),
                     D_INK, lw=0.9, ms=11, style="<->")
            ax.text(948, y_ax, f"{b:.0f} mm", ha="left", va="center",
                    fontsize=14, color=D_INK)
            ax.text(675, 595, f"{t:.0f} mm", ha="left", va="center",
                    fontsize=14, color=D_INK)
            ax.plot([785, ex0 - 2], [578, y_ax + k * b / 2 + 1],
                    color=D_GRAY, lw=0.9)
            # one label for the two axes
            ax.text(672, 452, "bending axis", ha="center", va="center",
                    fontsize=13, color=D_GRAY)
            ax.plot([620, 517], [438, y_ax + 3], color=D_GRAY, lw=0.8)
            ax.plot([724, 827], [438, y_ax + 3], color=D_GRAY, lw=0.8)
            if step == 2:
                ax.text(fx0 + k * b / 2, 530,
                        rf"$Z = {z_flat:.0f}$ mm$^3$", ha="center",
                        va="center", fontsize=16, color=D_RUST)
                ax.text(ex0 - 22, 300, rf"$Z = {z_edge:.0f}$ mm$^3$",
                        ha="right", va="center", fontsize=16, color=D_TEAL)
            save_frame(fig, f"l5-deck-ruler-step{step}.png")
    return z_flat, z_edge


def strips_frames():
    """L5 deck, slide 8: three like strips under the same push F, simply
    supported with F at midspan, simply supported with F at a third of the
    span, and a cantilever with F at its tip. Step 1 is the strips; step 2
    adds the moment diagrams, sagging up and hogging down, all to one
    scale (Fl is drawn 100 px tall); step 3 marks where each breaks."""
    brown = "#8b6b43"
    x0, x1, t = 71.0, 595.0, 13.0              # strip ends and thickness
    span = x1 - x0
    ys = [109.0, 377.0, 645.0]                 # strip mid-lines
    bases = [220.0, 488.0, 754.0]              # moment-diagram base lines
    scale = 100.0                              # px for Fl
    lab_x = 645.0

    def pin_down(ax, x, y, h=24.0):
        ax.add_patch(Polygon([(x, y), (x - 0.7 * h, y + h), (x + 0.7 * h, y + h)],
                             closed=True, fc="white", ec=D_INK, lw=1.6,
                             zorder=3))
        ax.plot([x - h, x + h], [y + h, y + h], color=D_INK, lw=1.6, zorder=3)

    def roller_down(ax, x, y, h=24.0):
        ax.add_patch(Polygon([(x, y), (x - 0.7 * h, y + 0.72 * h),
                              (x + 0.7 * h, y + 0.72 * h)], closed=True,
                             fc="white", ec=D_INK, lw=1.6, zorder=3))
        for dx in (-0.35 * h, 0.0, 0.35 * h):
            ax.add_patch(plt.Circle((x + dx, y + 0.86 * h), 0.12 * h,
                                    fc="white", ec=D_INK, lw=1.2, zorder=3))
        ax.plot([x - h, x + h], [y + h, y + h], color=D_INK, lw=1.6, zorder=3)

    def force(ax, x, y, left=False):
        px_arrow(ax, (x, y - 72), (x, y - t / 2 - 2), D_RUST, lw=2.4, ms=16)
        ax.text(x - 18 if left else x + 14, y - 66, r"$F$",
                ha="right" if left else "left", va="center", fontsize=16,
                color=D_RUST)

    def crack(ax, x, y_face, down):
        """A chevron across the tension face: down=True for a bottom face."""
        sgn = 1 if down else -1
        ax.plot([x - 6, x + 6, x - 6], [y_face - sgn * 10, y_face + sgn * 4,
                                        y_face + sgn * 18],
                color=D_RUST, lw=2.4, zorder=6, solid_joinstyle="miter")

    # the three cases: load point, peak |M|/(F l), sign, label, peak text
    cases = [
        (x0 + span / 2, 1 / 4, +1, "load at midspan", r"peak $Fl/4$ (sagging)"),
        (x0 + span / 3, 2 / 9, +1, "load at a third of the span",
         r"peak $2Fl/9$ (sagging)"),
        (x1, 1.0, -1, "cantilever, load at the tip", r"peak $Fl$ (hogging)"),
    ]
    with plt.rc_context({"mathtext.fontset": "cm"}):
        for step in (1, 2, 3):
            fig, ax = px_canvas(1184, 880)
            for i, (xl, peak, sign, lab, ptxt) in enumerate(cases):
                y = ys[i]
                ax.add_patch(Rectangle((x0, y - t / 2), span, t, fc=brown,
                                       lw=0, zorder=2))
                if sign > 0:
                    pin_down(ax, x0, y + t / 2)
                    roller_down(ax, x1, y + t / 2)
                else:
                    ax.plot([x0 - 2, x0 - 2], [y - 50, y + 50], color=D_INK,
                            lw=3.2, zorder=3)
                    for yy in np.linspace(y - 44, y + 40, 5):
                        ax.plot([x0 - 6, x0 - 24], [yy, yy + 16],
                                color=D_GRAY, lw=1.0, zorder=3)
                force(ax, xl, y, left=sign < 0)
                ax.text(lab_x, y - 21, lab, ha="left", va="center",
                        fontsize=12.5, color=D_INK)
                if step >= 2:
                    base = bases[i]
                    xs = np.linspace(x0, x1, 200)
                    if sign > 0:   # simply supported: a triangle, peak at F
                        a_ = (xl - x0) / span
                        u = (xs - x0) / span
                        m = np.where(u <= a_, u * (1 - a_), a_ * (1 - u))
                        yline = base - scale * m
                    else:          # cantilever: Fl at the clamp, 0 at the tip
                        m = (x1 - xs) / span
                        yline = base + scale * m
                    ax.fill_between(xs, base, yline, color="#f0edf5", lw=0,
                                    zorder=1)
                    ax.plot([x0, x1], [base, base], color="#b9bfcc", lw=0.9,
                            zorder=2)
                    ax.plot(xs, yline, color=D_PURPLE, lw=2.0, zorder=3)
                    ax.text(lab_x, y + 36, ptxt, ha="left", va="center",
                            fontsize=12.5, color=D_PURPLE)
                if step >= 3:
                    if sign > 0:
                        crack(ax, xl + 28, y + t / 2, down=True)
                        face = "bottom face"
                    else:
                        crack(ax, x0 + 18, y - t / 2, down=False)
                        face = "top face"
                    ax.text(lab_x, y + 92, f"breaks here, {face}",
                            ha="left", va="center", fontsize=12.5,
                            color=D_RUST)
            save_frame(fig, f"l5-deck-strips-step{step}.png")
    # the peaks, as fractions of F l, and the cantilever's against midspan's
    return [round(c[1], 4) for c in cases], round(cases[2][1] / cases[0][1], 1)


def ellipse_frame():
    """L7 deck, the elliptical hole: a plate under a remote stress sigma with
    an elliptical hole of half-length a across the pull and half-height b
    along it, the peak at the tip, and the tip radius labeled r = b^2/a, the
    notch root radius r of the notation page. Replaces the as-taught frame,
    which labeled the tip radius rho. Same canvas and layout."""
    x0, x1, y_t, y_b = 78.0, 970.0, 131.0, 635.0      # the plate
    xc, yc, ea, eb = 524.0, 384.0, 213.0, 53.0         # ellipse center, half-axes
    with plt.rc_context({"mathtext.fontset": "cm"}):
        fig, ax = px_canvas(1088, 748)
        ax.add_patch(Rectangle((x0, y_t), x1 - x0, y_b - y_t, fc=D_FILL,
                               ec=D_INK, lw=2.2, zorder=2))
        for x in np.linspace(155.0, 893.0, 7):         # the remote stress
            px_arrow(ax, (x, y_t), (x, 44.0), D_RUST, lw=2.2, ms=16)
            px_arrow(ax, (x, y_b), (x, 722.0), D_RUST, lw=2.2, ms=16)
        ax.text(1000, 75, r"$\sigma$", ha="center", va="center", fontsize=22,
                color=D_RUST)
        th = np.linspace(0, 2 * np.pi, 241)
        ax.add_patch(Polygon(np.column_stack([xc + ea * np.cos(th),
                                              yc + eb * np.sin(th)]),
                             closed=True, fc="white", ec=D_INK, lw=2.6,
                             zorder=3))
        # b: center to the top of the ellipse
        px_arrow(ax, (xc, yc), (xc, yc - eb), D_INK, lw=1.4, ms=12,
                 style="<|-|>", z=5)
        ax.text(xc - 22, yc - eb / 2, r"$b$", ha="right", va="center",
                fontsize=22, color=D_INK)
        # a: center to the tip, dimensioned below the hole
        y_dim = 476.0
        for x in (xc, xc + ea):
            ax.plot([x, x], [446.0, 490.0], color=D_GRAY, lw=1.2, zorder=4)
        px_arrow(ax, (xc, y_dim), (xc + ea, y_dim), D_INK, lw=1.4, ms=12,
                 style="<|-|>", z=5)
        ax.text(xc + ea / 2, y_dim + 32, r"$a$", ha="center", va="center",
                fontsize=22, color=D_INK)
        # the peak at the tip, and the tip radius
        ax.add_patch(plt.Circle((xc + ea, yc), 11.0, fc=D_RUST, ec="none",
                                zorder=6))
        ax.text(xc + ea + 20, yc - 36, r"$\sigma_{\mathrm{max}}$", ha="left",
                va="center", fontsize=22, color=D_RUST)
        ax.plot([xc + ea + 6, 810.0], [yc + 10, 474.0], color=D_GRAY, lw=1.4,
                zorder=4)
        ax.text(850, 503, "tip radius", ha="center", va="center", fontsize=15,
                color=D_INK)
        ax.text(850, 554, r"$r = b^2/a$", ha="center", va="center",
                fontsize=19, color=D_INK)
        save_frame(fig, "l7-deck-ellipse.png")
    return ea, eb, round(eb ** 2 / ea, 2)


if __name__ == "__main__":
    print("pump section:", pump_section())
    print("axle M_step, s_step, s_mid:", axle_stress())
    print("stringer P, M:", stringer_vm())
    print("box I, tau_max, tau at web top:", box_section())
    print("tie bar peak at 15 mm:", tie_bar_peak())
    print("paperback angles, bottom and top page:", paperback_frames())
    print("FIU node, schematic angle of member 11 (deg):", fiu_node_frames())
    print("L5 centroid frames, c_top and c_bottom (px):", centroid_frames())
    print("L5 plane frames, rho and y (px):", plane_frames())
    print("L5 profile frames, half depth and peak (px):", profile_frames())
    print("L6 slab frames, axis and cut (px):", slab_frames())
    print("L7 nominal frames, Kt, mean/sigma_0, peak/sigma_0:", nominal_frames())
    print("L7 flights frames, pressure difference (psi):", flights_frames())
    print("L5 ruler frames, Z flat and on edge (mm^3):", ruler_frames())
    print("L5 strips frames, peaks / (F l), cantilever / midspan:", strips_frames())
    print("L7 ellipse frame, half-axes a, b and tip radius b^2/a (px):", ellipse_frame())
