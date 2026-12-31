#!/usr/bin/env python3
"""Generate the dimensioned figures for Homework 4 and its key.

Run from this directory:  python3 make_hw4_figures.py
Outputs PNG files alongside this script. Regenerate after any edit to the
homework numbers so the figures and text never disagree.

Problem figures: hw4-p1-plank, hw4-p2-tank-stiffener, hw4-p3-plant-bracket,
hw4-p4-bookshelf. Key figures: key-p1-plank-vm, key-p2-stiffener,
key-p3-bracket-curve, key-p4-bookshelf.

Style: textbook schematic. Ink for geometry, gray for dimension lines, blue
for applied loads, red for reactions and results. Every arrow is labeled, so
color is never the only carrier of meaning. Deflection y is positive upward
(a sag is negative), except on the tank stiffener, where y is measured in the
direction the water pushes. Every number on a key figure is computed below
from the problem's inputs and checked against the value the key quotes.
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent

INK = "#1f2933"      # geometry, primary text
DIM = "#6b7280"      # dimension/extension lines
LOAD = "#1d4ed8"     # applied forces (blue)
REACT = "#b91c1c"    # reactions & results (red)
FILL = "#e5e7eb"     # member fill
AREA = "#dbe4f3"     # diagram fill
ZERO = "#9ca3af"     # zero line
FS = 11              # base font size
E_STEEL = 207000.0   # MPa

plt.rcParams.update({
    "font.size": FS,
    "font.family": "DejaVu Sans",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})


def num(v, fmt):
    """Format a value with a true minus sign."""
    return format(v, fmt).replace("-", "−")


def check(value, fmt, expected):
    """Format `value` and confirm it is the number the key quotes."""
    text = num(value, fmt)
    assert text == expected.replace("-", "−"), (text, expected)
    return text


# ----------------------------------------------------------------- helpers
def clean(ax, xlim=None, ylim=None):
    ax.set_aspect("equal")
    ax.axis("off")
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)


def force(ax, tip, tail, label, color=LOAD, lw=2.2, ha="center", va="bottom",
          dx=0.0, dy=0.0, fs=FS):
    """Arrow from tail to tip (tip = point of application)."""
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>",
                                 mutation_scale=16, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=6))
    if label:
        ax.text(tail[0] + dx, tail[1] + dy, label, color=color, ha=ha, va=va,
                fontsize=fs, zorder=7)


def dim_arrows(ax, p0, p1, outside):
    """Dimension arrowheads at p0 and p1; `outside` is the length of the
    arrows drawn from outside inward, for a span too short to hold them."""
    if not outside:
        ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<|-|>",
                                     mutation_scale=10, lw=1.0, color=DIM,
                                     shrinkA=0, shrinkB=0, zorder=3))
        return
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    u = (p1 - p0) / np.linalg.norm(p1 - p0)
    ax.plot(*zip(p0, p1), color=DIM, lw=1.0, zorder=3)
    for p, d in ((p0, -u), (p1, u)):
        ax.add_patch(FancyArrowPatch(p + outside * d, p, arrowstyle="-|>",
                                     mutation_scale=10, lw=1.0, color=DIM,
                                     shrinkA=0, shrinkB=0, zorder=3))


def dim_h(ax, x0, x1, y, text, text_dy, ext_y=None, fs=FS - 1, outside=0):
    """Horizontal dimension line with extension lines and centered text.
    ext_y is one height for both extension lines or a pair (left, right)."""
    if ext_y is not None:
        for x, ye in zip((x0, x1), np.broadcast_to(ext_y, (2,))):
            ax.plot([x, x], [ye, y], color=DIM, lw=0.8, zorder=2)
    dim_arrows(ax, (x0, y), (x1, y), outside)
    ax.text((x0 + x1) / 2, y + text_dy, text, color=INK, ha="center",
            va="top" if text_dy < 0 else "bottom", fontsize=fs, zorder=3)


def dim_v(ax, y0, y1, x, text, text_dx, fs=FS - 1, ext_x=None, outside=0):
    """Vertical dimension line; ext_x is one x for both extension lines or a
    pair (bottom, top)."""
    if ext_x is not None:
        for y, xe in zip((y0, y1), np.broadcast_to(ext_x, (2,))):
            ax.plot([xe, x], [y, y], color=DIM, lw=0.8, zorder=2)
    dim_arrows(ax, (x, y0), (x, y1), outside)
    ax.text(x + text_dx, (y0 + y1) / 2, text, color=INK,
            ha="left" if text_dx >= 0 else "right", va="center", fontsize=fs,
            zorder=3)


def ground_hatch(ax, x0, x1, y, below=True, n=8):
    """Hatched ground/wall line from x0 to x1 at height y."""
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4, zorder=4)
    s = (x1 - x0) / n
    d = -1 if below else 1
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - s * 0.8], [y, y + d * s * 0.8], color=INK, lw=0.8,
                zorder=4)


def wall_hatch(ax, x, y0, y1, n=8):
    """Vertical wall line at x with hatching on its left."""
    ax.plot([x, x], [y0, y1], color=INK, lw=1.8, zorder=4)
    s = (y1 - y0) / n
    for i in range(n):
        y = y0 + s * i
        ax.plot([x, x - s * 0.8], [y, y + s * 0.8], color=INK, lw=0.8,
                zorder=4)


def pin_support(ax, x, y, h):
    """Pin: triangle with apex at (x, y), hatched base."""
    ax.add_patch(Polygon([(x, y), (x - h * 0.7, y - h), (x + h * 0.7, y - h)],
                         closed=True, fc="white", ec=INK, lw=1.4, zorder=4))
    ground_hatch(ax, x - h * 1.1, x + h * 1.1, y - h, n=5)


def roller_support(ax, x, y, h):
    """Roller: triangle + rollers, hatched base."""
    ax.add_patch(Polygon([(x, y), (x - h * 0.6, y - h * 0.75),
                          (x + h * 0.6, y - h * 0.75)],
                         closed=True, fc="white", ec=INK, lw=1.4, zorder=4))
    r = h * 0.12
    for dx in (-h * 0.3, h * 0.3):
        ax.add_patch(plt.Circle((x + dx, y - h * 0.75 - r), r, fc="white",
                                ec=INK, lw=1.2, zorder=4))
    ground_hatch(ax, x - h * 1.0, x + h * 1.0, y - h * 0.75 - 2 * r, n=5)


def udl(ax, x0, x1, y_top, y_beam, n, lw=1.4):
    """Downward uniform load: n arrows from a line at y_top to the beam."""
    for xx in np.linspace(x0, x1, n):
        ax.add_patch(FancyArrowPatch((xx, y_top), (xx, y_beam), arrowstyle="-|>",
                                     mutation_scale=11, lw=lw, color=LOAD,
                                     shrinkA=0, shrinkB=0, zorder=6))
    ax.plot([x0, x1], [y_top, y_top], color=LOAD, lw=lw, zorder=6)


def section(ax, w, h, w_text, h_text, cx=0.0, cy=0.0, gap=None, fs=FS - 1,
            w_out=0, h_out=0):
    """Rectangular cross-section w wide by h tall with its two dimensions;
    w_out and h_out put a short dimension's arrows outside."""
    g = 0.25 * max(w, h) if gap is None else gap
    ax.add_patch(Rectangle((cx - w / 2, cy - h / 2), w, h, fc=FILL, ec=INK,
                           lw=1.4, zorder=3))
    dim_h(ax, cx - w / 2, cx + w / 2, cy + h / 2 + g, w_text, 0.25 * g,
          ext_y=cy + h / 2 + 0.15 * g, fs=fs, outside=w_out)
    dim_v(ax, cy - h / 2, cy + h / 2, cx + w / 2 + g, h_text, 0.25 * g,
          ext_x=cx + w / 2 + 0.15 * g, fs=fs, outside=h_out)


def plot_axes(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


# ----------------------------------------------------------------------
# Homework figures
# ----------------------------------------------------------------------

def hw4_p1_plank():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.8, 2.9),
                                   gridspec_kw={"width_ratios": [1.7, 1]})
    t = 0.07
    ax1.add_patch(Rectangle((0, -t), 2.0, t, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    pin_support(ax1, 0, -t, 0.22)
    roller_support(ax1, 2.0, -t, 0.22)
    force(ax1, (1.0, 0.02), (1.0, 0.68), "800 N", dx=0.08, dy=-0.06,
          ha="left", va="center")
    dim_h(ax1, 0, 2.0, -0.62, "2.0 m", -0.06, ext_y=-0.41)
    clean(ax1, (-0.35, 2.35), (-0.9, 0.85))

    section(ax2, 140, 38, "140 mm", "38 mm", gap=30)
    clean(ax2, (-95, 150), (-90, 110))
    fig.savefig(OUT / "hw4-p1-plank.png")
    plt.close(fig)


def hw4_p2_tank_stiffener():
    fig = plt.figure(figsize=(10.6, 4.4))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.15, 1.45, 0.75], wspace=0.08)
    ax1, ax2, ax3 = (fig.add_subplot(gs[i]) for i in range(3))

    # elevation: the stiffener as a vertical cantilever, fixed at its base
    H, b, qmax = 1.2, 0.07, 0.5            # m; drawn width; longest arrow
    ax1.add_patch(Rectangle((0, 0), b, H, fc=FILL, ec=INK, lw=1.4, zorder=3))
    ground_hatch(ax1, -0.75, 0.42, 0.0, n=12)
    for y in np.linspace(0.05, 0.93, 7):
        ln = qmax * (1 - y / H)
        ax1.add_patch(FancyArrowPatch((-0.01 - ln, y), (-0.01, y),
                                      arrowstyle="-|>", mutation_scale=11,
                                      lw=1.4, color=LOAD, shrinkA=0,
                                      shrinkB=0, zorder=6))
    ax1.plot([-0.01 - qmax, -0.01], [0, H], color=LOAD, lw=1.2, zorder=5)
    ax1.text(-0.04 - qmax * (1 - 0.05 / H), 0.05, "$q_0$", color=LOAD,
             ha="right", va="center", fontsize=FS + 1)
    ax1.plot([-0.75, 0], [H, H], color=DIM, lw=1.2, ls=(0, (6, 3)))
    ax1.text(-0.73, H + 0.04, "water surface", color=INK, ha="left",
             va="bottom", fontsize=FS - 1)
    ax1.add_patch(FancyArrowPatch((0.2, 0.0), (0.2, 0.36), arrowstyle="-|>",
                                  mutation_scale=11, lw=1.2, color=INK,
                                  zorder=5))
    ax1.text(0.2, 0.39, "$x$", ha="center", va="bottom", fontsize=FS + 1)
    ax1.plot([0.42, 0.6], [0, 0], color=DIM, lw=0.8)
    dim_v(ax1, 0, H, 0.55, "1200 mm", 0.04, ext_x=(0.55, b + 0.03))
    clean(ax1, (-0.85, 0.95), (-0.18, 1.42))

    # plan view: the wall from above, water inside, stiffeners outside
    L, tw = 1.6, 0.03                      # m; drawn wall thickness
    ax2.add_patch(Rectangle((0, 0), L, tw, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    xs = (0.3, 0.8, 1.3)
    for x in xs:
        ax2.add_patch(Rectangle((x - 0.012, -0.11), 0.024, 0.11, fc=FILL,
                                ec=INK, lw=1.2, zorder=3))
    ax2.text(0.55, 0.12, "water", color=INK, ha="center", va="bottom",
             fontsize=FS - 1)
    ax2.text(1.62, tw / 2, " tank wall", color=INK, ha="left", va="center",
             fontsize=FS - 1)
    ax2.plot([1.3, 1.42], [-0.11, -0.2], color=INK, lw=0.8)
    ax2.text(1.43, -0.21, "stiffener", color=INK, ha="left", va="top",
             fontsize=FS - 1)
    dim_h(ax2, xs[0], xs[1], -0.32, "500 mm", -0.04, ext_y=-0.13)
    clean(ax2, (-0.05, 2.0), (-0.75, 0.75))

    # one stiffener in section, on the outside face of the wall
    ground_hatch(ax3, -22, 34, 0, below=False, n=7)
    ax3.add_patch(Rectangle((0, -75), 12, 75, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    dim_h(ax3, 0, 12, -92, "12 mm", -6, ext_y=-79, outside=9)
    dim_v(ax3, -75, 0, 24, "75 mm", 5, ext_x=16)
    clean(ax3, (-26, 72), (-135, 40))
    fig.savefig(OUT / "hw4-p2-tank-stiffener.png")
    plt.close(fig)


def hw4_p3_plant_bracket():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.4),
                                   gridspec_kw={"width_ratios": [2.2, 1]})
    wall_hatch(ax1, 0, -150, 150, n=9)
    ax1.add_patch(Rectangle((0, -16), 400, 32, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    force(ax1, (400, 18), (400, 150), "180 N", dx=14, dy=-30, ha="left",
          va="center")
    # the planned second hook at midspan
    ax1.plot([200, 200], [-16, -40], color=INK, lw=1.6, zorder=4)
    ax1.add_patch(Arc((209, -40), 18, 18, theta1=180, theta2=40, color=INK,
                      lw=1.6, zorder=4))
    dim_h(ax1, 0, 200, -85, "200 mm", -9, ext_y=(-85, -52))
    dim_h(ax1, 0, 400, -140, "400 mm", -9, ext_y=(-140, -20))
    clean(ax1, (-50, 480), (-190, 175))

    section(ax2, 6, 32, "6 mm", "32 mm", gap=10, w_out=5)
    clean(ax2, (-12, 40), (-40, 36))
    fig.savefig(OUT / "hw4-p3-plant-bracket.png")
    plt.close(fig)


def hw4_p4_bookshelf():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.2, 3.2),
                                   gridspec_kw={"width_ratios": [2.1, 1]})
    t = 22
    ax1.add_patch(Rectangle((0, -t), 900, t, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    pin_support(ax1, 0, -t, 90)
    roller_support(ax1, 900, -t, 90)
    udl(ax1, 10, 890, 120, 3, 10)
    ax1.text(205, 128, "books, 22 kg", color=LOAD, ha="center", va="bottom")
    force(ax1, (450, 3), (450, 300), "speaker, 6 kg", lw=2.6, dy=8)
    dim_h(ax1, 0, 900, -215, "900 mm", -20, ext_y=-152)
    clean(ax1, (-130, 1030), (-290, 370))

    ax2.add_patch(Rectangle((-125, -11), 250, 22, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    dim_h(ax2, -125, 125, 45, "250 mm", 9, ext_y=15)
    dim_v(ax2, -11, 11, 150, "$h$", 10, ext_x=129, fs=FS + 1, outside=18)
    clean(ax2, (-140, 190), (-120, 120))
    fig.savefig(OUT / "hw4-p4-bookshelf.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Key figures
# ----------------------------------------------------------------------

def key_p1_plank_vm():
    F, l = 800.0, 2.0                      # N at midspan, m
    R = F / 2
    M_max = R * l / 2                      # N m
    r_text = check(R, ".0f", "400")
    m_text = check(M_max, ".0f", "400")
    fig, (axl, axv, axm) = plt.subplots(
        3, 1, figsize=(6.8, 6.2), sharex=True,
        gridspec_kw={"height_ratios": [0.85, 1, 1], "hspace": 0.12})
    axl.add_patch(Rectangle((0, -0.06), l, 0.12, fc=FILL, ec=INK, lw=1.2))
    for x, ha, dx in ((0, "left", 0.06), (l, "right", -0.06)):
        force(axl, (x, -0.1), (x, -0.8), f"{r_text} N", color=REACT, dx=dx,
              dy=0.25, ha=ha, va="center")
    force(axl, (l / 2, 0.1), (l / 2, 0.8), "800 N", dx=0.06, dy=-0.2,
          ha="left", va="center")
    axl.set_ylim(-0.95, 0.95)
    axl.axis("off")

    xv = [0, 0, l / 2, l / 2, l, l]
    v = [0, R, R, -R, -R, 0]
    axv.fill(xv, v, color=AREA, lw=0)
    axv.plot(xv, v, color=INK, lw=1.8)
    axv.axhline(0, color=ZERO, lw=0.9)
    axv.set_ylabel("$V$ (N)")
    axv.set_yticks([-R, 0, R])
    axv.set_yticklabels([num(-R, ".0f"), "0", r_text])
    axv.set_ylim(-560, 560)

    xm = [0, l / 2, l]
    m = [0, M_max, 0]
    axm.fill_between(xm, m, color=AREA, lw=0)
    axm.plot(xm, m, color=INK, lw=1.8)
    axm.axhline(0, color=ZERO, lw=0.9)
    axm.plot([l / 2], [M_max], "o", color=REACT, ms=6)
    axm.set_ylabel("$M$ (N m)")
    axm.set_yticks([0, M_max])
    axm.set_yticklabels(["0", m_text])
    axm.set_ylim(-40, 470)
    axm.set_xlabel("$x$ (m)")
    axm.set_xlim(-0.08, l + 0.08)
    axm.set_xticks([0, 1.0, 2.0])
    axm.set_xticklabels(["0", "1.0", "2.0"])
    for ax in (axv, axm):
        plot_axes(ax)
    fig.align_ylabels((axv, axm))
    fig.savefig(OUT / "key-p1-plank-vm.png")
    plt.close(fig)
    return R, M_max


def key_p2_stiffener():
    q0, H = 5.886, 1200.0                  # N/mm at the base, mm
    I = 12 * 75**3 / 12                    # mm^4, 12 mm by 75 mm stiffener
    EI = E_STEEL * I
    x = np.linspace(0, H, 301)
    q = q0 * (1 - x / H)
    M = q0 * (H - x)**3 / (6 * H) / 1000   # N m
    y = q0 / (24 * H * EI) * (H**4 * x - (H**5 - (H - x)**5) / 5)
    assert abs(q0 - 1000 * 9.81 * 1.2 * 0.5 / 1000) < 1e-9   # rho g H s
    m_text = check(M[0], ".0f", "1413")
    y_text = check(y[-1], ".2f", "4.66")
    fig, axs = plt.subplots(1, 3, figsize=(9.2, 4.2), sharey=True,
                            gridspec_kw={"wspace": 0.32})
    for ax, val, filled in zip(axs, (q, M, y), (True, True, False)):
        if filled:
            ax.fill_betweenx(x, 0, val, color=AREA, lw=0)
        ax.plot(val, x, color=INK, lw=1.8)
        ax.axvline(0, color=ZERO, lw=0.9)
        plot_axes(ax)
    axs[0].set_xlabel("$q$ (N/mm)")
    axs[0].set_xticks([0, q0])
    axs[0].set_xticklabels(["0", f"{q0:.3f}"])
    axs[0].set_xlim(-0.3, 7.2)
    axs[1].plot([M[0]], [0], "o", color=REACT, ms=6, clip_on=False)
    axs[1].text(1080, 18, f"{m_text} N m", color=REACT, ha="right",
                va="bottom")
    axs[1].set_xlabel("$M$ (N m)")
    axs[1].set_xticks([0, 500, 1000, 1500])
    axs[1].set_xlim(-70, 1650)
    axs[2].plot([y[-1]], [H], "o", color=REACT, ms=6, clip_on=False)
    axs[2].text(y[-1] - 0.5, H - 15, f"{y_text} mm", color=REACT, ha="right",
                va="top")
    axs[2].set_xlabel("$y$ (mm)")
    axs[2].set_xticks([0, 2, 4])
    axs[2].set_xlim(-0.2, 5.3)
    axs[0].set_ylabel("$x$ (mm)")
    axs[0].set_yticks([0, 400, 800, 1200])
    axs[0].set_ylim(0, H * 1.04)
    fig.savefig(OUT / "key-p2-stiffener.png")
    plt.close(fig)
    return M[0], y[-1]


def key_p3_bracket_curve():
    F, l = 180.0, 400.0                    # N at the tip, mm
    I = 6 * 32**3 / 12                     # mm^4
    EI = E_STEEL * I
    assert I == 16384

    def yc(x):
        return -F * x**2 * (3 * l - x) / (6 * EI)
    x = np.linspace(0, l, 201)
    tip, mid = yc(l), yc(l / 2)
    t_text = check(tip, ".3f", "-1.132")
    c_text = check(mid, ".3f", "-0.354")
    s_text = check(tip / 2, ".3f", "-0.566")
    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    ax.axhline(0, color=ZERO, lw=0.9)
    ax.plot([0, l], [0, tip], color=DIM, lw=1.6, ls=(0, (6, 3)))
    ax.plot(x, yc(x), color=INK, lw=2.0)
    ax.plot([l / 2], [mid], "o", color=REACT, ms=6, zorder=5)
    ax.plot([l / 2], [tip / 2], "o", color=DIM, ms=6, zorder=5)
    ax.plot([l], [tip], "o", color=INK, ms=6, zorder=5, clip_on=False)
    ax.text(l / 2 + 10, mid + 0.06, f"{c_text} mm", color=REACT, ha="left",
            va="bottom")
    ax.text(l / 2 - 10, tip / 2 - 0.06, f"{s_text} mm", color=DIM, ha="right",
            va="top")
    ax.text(l - 10, tip - 0.06, f"{t_text} mm", color=INK, ha="right",
            va="top")
    ax.set_xlabel("$x$ (mm)")
    ax.set_ylabel("$y$ (mm)")
    ax.set_xlim(0, l + 15)
    ax.set_ylim(-1.38, 0.12)
    ax.set_xticks([0, 100, 200, 300, 400])
    plot_axes(ax)
    fig.savefig(OUT / "key-p3-bracket-curve.png")
    plt.close(fig)
    return mid, tip


def key_p4_bookshelf():
    q = 22 * 9.81 / 900                    # N/mm, books over the span
    F, l, E, b = 6 * 9.81, 900.0, 9000.0, 250.0   # N, mm, MPa, mm

    def sag(h):
        return (5 * q * l**4 / 384 + F * l**3 / 48) / (E * b * h**3 / 12)
    h = np.linspace(15, 24, 200)
    lim = l / 360
    a_text = check(sag(18), ".2f", "2.69")
    b_text = check(sag(19), ".2f", "2.29")
    check(lim, ".1f", "2.5")
    fig, ax = plt.subplots(figsize=(7.0, 3.9))
    ax.plot(h, sag(h), color=INK, lw=2.0)
    ax.axhline(lim, color=REACT, lw=1.4, ls=(0, (6, 3)))
    ax.text(23.9, lim + 0.08, r"$l/360$ = 2.5 mm", color=REACT, ha="right",
            va="bottom")
    for hh, text, dx, dy, ha, va in ((18, a_text, 0.2, 0.06, "left", "bottom"),
                                     (19, b_text, -0.2, -0.1, "right", "top")):
        ax.plot([hh], [sag(hh)], "o", color=REACT, ms=6, zorder=5)
        ax.text(hh + dx, sag(hh) + dy, f"{text} mm", color=REACT, ha=ha,
                va=va)
    ax.set_xlabel("$h$ (mm)")
    ax.set_ylabel("midspan sag (mm)")
    ax.set_xlim(15, 24)
    ax.set_xticks(range(15, 25))
    ax.set_ylim(0, 4.8)
    plot_axes(ax)
    fig.savefig(OUT / "key-p4-bookshelf.png")
    plt.close(fig)
    return sag(18), sag(19)


if __name__ == "__main__":
    hw4_p1_plank()
    hw4_p2_tank_stiffener()
    hw4_p3_plant_bracket()
    hw4_p4_bookshelf()
    print("plank R, M_max =", key_p1_plank_vm())
    print("stiffener M_base (N m), y_top (mm) =", key_p2_stiffener())
    print("bracket y(200), y(400) =", key_p3_bracket_curve())
    print("shelf sag at h = 18, 19 =", key_p4_bookshelf())
    print("wrote figures to", OUT)
