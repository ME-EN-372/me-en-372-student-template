#!/usr/bin/env python3
"""Generate the dimensioned figures for Homework 5 and its key.

Run from this directory:  python3 make_hw5_figures.py
Outputs PNG files alongside this script. Regenerate after any edit to the
homework numbers so the figures and text never disagree.

Problem figures: hw5-p1-column, hw5-p2-fan-shaft, hw5-p3-closet-rod,
hw5-p4-joist. Key figures: key5-p1-column, key5-p2-fan-shaft,
key5-p3-closet-rod, key5-p4-joist.

Style: textbook schematic, as in Week 5. Ink for geometry, gray for dimension
lines, blue for applied loads, red for reactions and results. Every arrow is
labeled, so color is never the only carrier of meaning. Shear and moment
follow Shigley's sign convention (a sagging moment is positive). Every number
on a key figure is computed below from the problem's inputs and checked
against the value the key quotes.
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent

INK = "#1f2933"      # geometry, primary text
DIM = "#6b7280"      # dimension/extension lines
LOAD = "#1d4ed8"     # applied forces (blue)
REACT = "#b91c1c"    # reactions & results (red)
FILL = "#e5e7eb"     # member fill
AREA = "#dbe4f3"     # diagram fill
ZERO = "#9ca3af"     # zero line
ADDED = "#b7791f"    # the part a problem adds (amber)
ADDED_FILL = "#f3e3c3"
FS = 11              # base font size

plt.rcParams.update({
    "font.size": FS,
    "font.family": "DejaVu Sans",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})

# Problem inputs (Homework 5)
P1_F, P1_A, P1_B = 12.0, 0.8, 1.6          # kN; m above and below the bracket
P2_F, P2_L, P2_T = 2000.0, 400.0, 80.0     # N net belt pull; mm; N m
P3_Q, P3_L = 0.1, 1200.0                   # N/mm (magnitude); mm
P4_Q, P4_L = 1.5, 1600.0                   # N/mm (magnitude); mm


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
    """Arrow from tail to tip; the label sits at tail + (dx, dy)."""
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>",
                                 mutation_scale=16, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=6))
    if label:
        ax.text(tail[0] + dx, tail[1] + dy, label, color=color, ha=ha, va=va,
                fontsize=fs, zorder=7)


def leader(ax, p, q, text, ha="left", va="center", fs=FS):
    """Thin leader from the part at p to a label at q."""
    ax.plot(*zip(p, q), color=INK, lw=0.8, zorder=5)
    ax.text(q[0], q[1], text, color=INK, ha=ha, va=va, fontsize=fs, zorder=7)


def dim_arrows(ax, p0, p1):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<|-|>", mutation_scale=10,
                                 lw=1.0, color=DIM, shrinkA=0, shrinkB=0,
                                 zorder=3))


def dim_h(ax, x0, x1, y, text, text_dy, ext_y=None, fs=FS - 1):
    """Horizontal dimension line with extension lines and centered text.
    ext_y is one height for both extension lines or a pair (left, right)."""
    if ext_y is not None:
        for x, ye in zip((x0, x1), np.broadcast_to(ext_y, (2,))):
            ax.plot([x, x], [ye, y], color=DIM, lw=0.8, zorder=2)
    dim_arrows(ax, (x0, y), (x1, y))
    ax.text((x0 + x1) / 2, y + text_dy, text, color=INK, ha="center",
            va="top" if text_dy < 0 else "bottom", fontsize=fs, zorder=3)


def dim_v(ax, y0, y1, x, text, text_dx, fs=FS - 1, ext_x=None):
    """Vertical dimension line; ext_x is one x for both extension lines or a
    pair (bottom, top)."""
    if ext_x is not None:
        for y, xe in zip((y0, y1), np.broadcast_to(ext_x, (2,))):
            ax.plot([xe, x], [y, y], color=DIM, lw=0.8, zorder=2)
    dim_arrows(ax, (x, y0), (x, y1))
    ax.text(x + text_dx, (y0 + y1) / 2, text, color=INK,
            ha="left" if text_dx >= 0 else "right", va="center", fontsize=fs,
            zorder=3)


def ground_hatch(ax, x0, x1, y, below=True, n=8):
    """Hatched ground or ceiling line from x0 to x1 at height y."""
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4, zorder=4)
    s = (x1 - x0) / n
    d = -1 if below else 1
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - s * 0.8], [y, y + d * s * 0.8], color=INK, lw=0.8,
                zorder=4)


def wall_hatch(ax, x, y0, y1, n=8, side="left"):
    """Vertical wall line at x, hatched on its `side`."""
    ax.plot([x, x], [y0, y1], color=INK, lw=1.8, zorder=4)
    s = (y1 - y0) / n
    d = -1 if side == "left" else 1
    for i in range(n):
        y = y0 + s * i
        ax.plot([x, x + d * s * 0.8], [y, y + s * 0.8], color=INK, lw=0.8,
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
        ax.add_patch(Circle((x + dx, y - h * 0.75 - r), r, fc="white", ec=INK,
                            lw=1.2, zorder=4))
    ground_hatch(ax, x - h * 1.0, x + h * 1.0, y - h * 0.75 - 2 * r, n=5)


def udl(ax, x0, x1, y_top, y_beam, n, lw=1.4):
    """Downward uniform load: n arrows from a line at y_top to the beam."""
    for xx in np.linspace(x0, x1, n):
        ax.add_patch(FancyArrowPatch((xx, y_top), (xx, y_beam),
                                     arrowstyle="-|>", mutation_scale=11,
                                     lw=lw, color=LOAD, shrinkA=0, shrinkB=0,
                                     zorder=6))
    ax.plot([x0, x1], [y_top, y_top], color=LOAD, lw=lw, zorder=6)


def section(ax, w, h, w_text, h_text, cx=0.0, cy=0.0, gap=None, fs=FS - 1):
    """Rectangular cross-section w wide by h tall with its two dimensions."""
    g = 0.25 * max(w, h) if gap is None else gap
    ax.add_patch(Rectangle((cx - w / 2, cy - h / 2), w, h, fc=FILL, ec=INK,
                           lw=1.4, zorder=3))
    dim_h(ax, cx - w / 2, cx + w / 2, cy + h / 2 + g, w_text, 0.25 * g,
          ext_y=cy + h / 2 + 0.15 * g, fs=fs)
    dim_v(ax, cy - h / 2, cy + h / 2, cx + w / 2 + g, h_text, 0.25 * g,
          ext_x=cx + w / 2 + 0.15 * g, fs=fs)


def torque_x(ax, xc, a, b, ccw, color=LOAD, lw=1.8):
    """Torque about a horizontal shaft axis, drawn as a near-ellipse around
    the axis at x = xc (half-width a, half-height b). The part that passes
    behind the shaft is drawn under it. ccw sets the arrowhead's end."""
    t = np.radians(np.linspace(-50, 230, 90))
    xs, ys = xc + a * np.cos(t), b * np.sin(t)
    if not ccw:
        xs, ys = xs[::-1], ys[::-1]
    ax.plot(xs[:-3], ys[:-3], color=color, lw=lw, zorder=2)
    front = np.abs(np.degrees(t if ccw else t[::-1])) < 40
    ax.plot(xs[front], ys[front], color=color, lw=lw, zorder=5)
    ax.add_patch(FancyArrowPatch((xs[-5], ys[-5]), (xs[-1], ys[-1]),
                                 arrowstyle="-|>", mutation_scale=14, lw=lw,
                                 color=color, shrinkA=0, shrinkB=0, zorder=6))


def plot_axes(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def post_with_bracket(ax, w, y_c, h, lug):
    """A tube post of drawn width w from 0 to h, with a clamped hoist bracket
    at y_c reaching `lug` to the right; returns the hook point."""
    ax.add_patch(Rectangle((-w / 2, 0), w, h, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    c = 0.035
    ax.add_patch(Rectangle((-w / 2 - 0.035, y_c - c), w + 0.07, 2 * c,
                           fc=FILL, ec=INK, lw=1.4, zorder=4))
    ax.add_patch(Rectangle((w / 2 + 0.035, y_c - 0.02), lug - w / 2 - 0.035,
                           0.04, fc=FILL, ec=INK, lw=1.4, zorder=4))
    return (lug - 0.03, y_c - 0.02)


# ----------------------------------------------------------------------
# Homework figures
# ----------------------------------------------------------------------

def hw5_p1_column():
    H, w = P1_A + P1_B, 0.10               # m; drawn tube width
    fig, ax = plt.subplots(figsize=(5.0, 6.0))
    hook = post_with_bracket(ax, w, P1_B, H, 0.24)
    ground_hatch(ax, -0.3, 0.3, 0.0, below=True, n=7)
    ground_hatch(ax, -0.3, 0.3, H, below=False, n=7)
    ax.text(0, H + 0.14, "ceiling beam", color=INK, ha="center",
            va="bottom")
    ax.text(0, -0.14, "floor", color=INK, ha="center", va="top")
    force(ax, (hook[0], hook[1] - 0.5), hook, "12 kN", dx=0.06, dy=-0.27,
          ha="left", va="center")
    leader(ax, (w / 2, 2.0), (0.2, 2.06), " tube, 50 mm outside diameter,\n"
           " 4 mm wall")
    dim_v(ax, P1_B, H, -0.44, "0.8 m", 0.04, ext_x=(-0.13, -0.3))
    dim_v(ax, 0, P1_B, -0.44, "1.6 m", 0.04, ext_x=(-0.3, -0.13))
    dim_v(ax, 0, H, -0.68, "2.4 m", -0.04, ext_x=-0.3)
    clean(ax, (-0.95, 1.25), (-0.35, 2.68))
    fig.savefig(OUT / "hw5-p1-column.png")
    plt.close(fig)


def hw5_p2_fan_shaft():
    fig, ax = plt.subplots(figsize=(7.8, 4.9))
    r = 15                                  # mm, shaft radius
    ax.add_patch(Rectangle((-40, -r), 534, 2 * r, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    pin_support(ax, 0, -r, 60)
    roller_support(ax, P2_L, -r, 60)
    ax.text(-38, -50, "A", color=INK, ha="right", va="center",
            fontsize=FS + 1, fontweight="bold")
    ax.text(P2_L - 38, -50, "B", color=INK, ha="right", va="center",
            fontsize=FS + 1, fontweight="bold")
    # V-belt pulley at midspan: rim, grooves and hub
    ax.add_patch(Rectangle((182, -75), 36, 150, fc=FILL, ec=INK, lw=1.4,
                           zorder=4))
    for y in (-75, 75):
        s = np.sign(y)
        ax.add_patch(Polygon([(188, y), (212, y), (200, y - s * 14)],
                             closed=True, fc="white", ec=INK, lw=1.0,
                             zorder=4))
    ax.text(200, 84, "pulley", color=INK, ha="center", va="bottom")
    force(ax, (200, -190), (200, -75), "2.0 kN", dx=10, dy=-70, ha="left",
          va="center")
    # fan on the overhang beyond B: hub and two blades
    ax.add_patch(Polygon([(470, 22), (490, 22), (502, 140), (480, 140)],
                         closed=True, fc=FILL, ec=INK, lw=1.4, zorder=4))
    ax.add_patch(Polygon([(470, -22), (490, -22), (480, -140), (458, -140)],
                         closed=True, fc=FILL, ec=INK, lw=1.4, zorder=4))
    ax.add_patch(Rectangle((466, -24), 28, 48, fc=FILL, ec=INK, lw=1.4,
                           zorder=4))
    ax.text(491, 148, "fan", color=INK, ha="center", va="bottom")
    # 80 N m enters at the pulley and leaves at the fan
    torque_x(ax, 128, 13, 42, ccw=True)
    torque_x(ax, 550, 13, 42, ccw=False)
    ax.text(124, 50, "80 N m", color=LOAD, ha="center", va="bottom")
    ax.text(554, 50, "80 N m", color=LOAD, ha="center", va="bottom")
    leader(ax, (300, r), (300, 62), "shaft, 30 mm", ha="center", va="bottom")
    dim_h(ax, 0, 200, -250, "200 mm", -10, ext_y=(-100, -200))
    dim_h(ax, 200, 400, -250, "200 mm", -10, ext_y=(-200, -100))
    clean(ax, (-90, 615), (-300, 175))
    fig.savefig(OUT / "hw5-p2-fan-shaft.png")
    plt.close(fig)


def hw5_p3_closet_rod():
    fig, ax = plt.subplots(figsize=(8.8, 3.3))
    r = 12.5                                # mm, tube radius
    L = P3_L
    ax.add_patch(Rectangle((0, -r), L, 2 * r, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    # side walls with the end brackets the rod rests on
    wall_hatch(ax, -30, -150, 175, n=9, side="left")
    wall_hatch(ax, L + 30, -150, 175, n=9, side="right")
    for x0 in (-30, L - 20):
        ax.add_patch(Rectangle((x0, -45), 50, 45 - r, fc=FILL, ec=INK,
                               lw=1.4, zorder=4))
    # middle bracket, screwed to the back wall, holding the rod up
    ax.add_patch(Rectangle((L / 2 - 12, -140), 24, 140 - r, fc=ADDED_FILL,
                           ec=ADDED, lw=1.8, zorder=4))
    for y in (-115, -65):
        ax.add_patch(Circle((L / 2, y), 5, fc="white", ec=ADDED, lw=1.4,
                            zorder=5))
    leader(ax, (L / 2 + 12, -95), (L / 2 + 70, -120), " middle bracket")
    udl(ax, 0, L, 105, r + 2, 25)
    ax.text(L / 2, 113, "q = −0.1 N/mm", color=LOAD, ha="center",
            va="bottom")
    ax.plot([290, 290], [-r, -84], color=INK, lw=0.8, zorder=5)
    ax.text(290, -90, "tube, 25 mm outside diameter,\n1.5 mm wall",
            color=INK, ha="center", va="top", zorder=7)
    dim_h(ax, 0, L / 2, -205, "600 mm", -10, ext_y=(-55, -150))
    dim_h(ax, L / 2, L, -205, "600 mm", -10, ext_y=(-150, -55))
    clean(ax, (-80, L + 80), (-255, 165))
    fig.savefig(OUT / "hw5-p3-closet-rod.png")
    plt.close(fig)


def hw5_p4_joist():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 3.5),
                                   gridspec_kw={"width_ratios": [3.3, 1]})
    L, d = P4_L, 140.0                      # mm span; mm depth
    ax1.add_patch(Rectangle((0, -d / 2), L, d, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    wall_hatch(ax1, 0, -260, 260, n=9, side="left")
    ax1.text(-40, 275, "trunk", color=INK, ha="center", va="bottom")
    ax1.add_patch(Rectangle((L - 45, -300), 90, 300 - d / 2, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    ground_hatch(ax1, L - 110, L + 110, -300, n=6)
    ax1.text(L + 60, -190, "post", color=INK, ha="left", va="center")
    udl(ax1, 0, L, 195, d / 2 + 2, 17)
    ax1.text(L / 2, 203, "q = −1.5 N/mm", color=LOAD, ha="center",
             va="bottom")
    dim_h(ax1, 0, L, -390, "1.6 m", -15, ext_y=(-275, -325))
    clean(ax1, (-140, L + 230), (-450, 330))

    section(ax2, 38, 140, "38 mm", "140 mm", gap=28)
    clean(ax2, (-60, 110), (-120, 125))
    fig.savefig(OUT / "hw5-p4-joist.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Key figures
# ----------------------------------------------------------------------

def key5_p1_column():
    F, a, b = P1_F, P1_A, P1_B
    H = a + b
    R_t, R_b = F * b / H, F * a / H        # kN, ceiling and floor
    A = np.pi / 4 * (50**2 - 42**2)        # mm^2
    assert abs(R_t * 1e3 * a / A - R_b * 1e3 * b / A) < 1e-9   # same delta
    t_t = check(R_t, ".0f", "8")
    t_b = check(R_b, ".0f", "4")
    check(R_t * 1e3 / A, ".1f", "13.8")
    check(-R_b * 1e3 / A, ".1f", "-6.9")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 5.2),
                                   gridspec_kw={"width_ratios": [1, 1.7],
                                                "wspace": 0.45})
    w = 0.10
    hook = post_with_bracket(ax1, w, b, H, 0.24)
    force(ax1, (hook[0], hook[1] - 0.5), hook, f"{F:.0f} kN", dx=0.05,
          dy=-0.27, ha="left", va="center")
    force(ax1, (0, H + 0.36), (0, H), f"{t_t} kN", color=REACT, dx=0.07,
          dy=0.2, ha="left", va="center")
    force(ax1, (0, 0), (0, -0.36), f"{t_b} kN", color=REACT, dx=0.07,
          dy=0.16, ha="left", va="center")
    ax1.set_xlim(-0.35, 0.75)
    ax1.axis("off")

    ax2.fill_betweenx([b, H], 0, R_t, color=AREA, lw=0)
    ax2.fill_betweenx([0, b], -R_b, 0, color=AREA, lw=0)
    ax2.plot([0, R_t, R_t, -R_b, -R_b, 0], [H, H, b, b, 0, 0], color=INK,
             lw=1.8)
    ax2.axvline(0, color=ZERO, lw=0.9, zorder=0)
    ax2.text(R_t / 2, (b + H) / 2, f"+{t_t} kN\ntension", ha="center",
             va="center", color=REACT)
    ax2.text(0.6, b / 2, f"{num(-R_b, '.0f')} kN\ncompression", ha="left",
             va="center", color=REACT)
    ax2.set_xlabel("axial force (kN)")
    ax2.set_ylabel("height (m)")
    ax2.set_xlim(-6, 10)
    ax2.set_xticks([-4, 0, 4, 8])
    ax2.set_yticks([0, a, b, H])
    ax2.spines["left"].set_bounds(0, H)
    plot_axes(ax2)
    for ax in (ax1, ax2):
        ax.set_ylim(-0.45, H + 0.45)
    fig.savefig(OUT / "key5-p1-column.png")
    plt.close(fig)
    return R_t, R_b


def key5_p2_fan_shaft():
    F, l, T = P2_F, P2_L, P2_T
    x_fan = 480.0                           # mm, drawn position of the fan
    R = F / 2                               # N at each bearing
    M_max = R * (l / 2) / 1000              # N m at the pulley
    d = 30.0
    sig = 32 * M_max * 1e3 / (np.pi * d**3)
    tau = 16 * T * 1e3 / (np.pi * d**3)
    vm = np.sqrt(sig**2 + 3 * tau**2)
    sA = sig / 2 + np.hypot(sig / 2, tau)  # second way: principal stresses
    sB = sig / 2 - np.hypot(sig / 2, tau)
    assert abs(np.sqrt(sA**2 - sA * sB + sB**2) - vm) < 1e-9
    check(sA, ".1f", "78.4")
    check(sB, ".1f", "-2.9")
    m_text = check(M_max, ".0f", "200")
    check(sig, ".1f", "75.5")
    check(tau, ".1f", "15.1")
    check(vm, ".1f", "79.9")
    check(370 / vm, ".2f", "4.63")
    fig, (axm, axt) = plt.subplots(2, 1, figsize=(7.2, 4.9), sharex=True,
                                   gridspec_kw={"hspace": 0.14})
    xm, m = [0, l / 2, l, x_fan], [0, M_max, 0, 0]
    axm.fill_between(xm, m, color=AREA, lw=0)
    axm.plot(xm, m, color=INK, lw=1.8)
    axm.plot([l / 2], [M_max], "o", color=REACT, ms=6, zorder=5)
    axm.text(l / 2 - 12, M_max + 4, f"{m_text} N m", color=REACT, ha="right",
             va="bottom")
    axm.set_ylabel("$M$ (N m)")
    axm.set_ylim(-15, 255)
    axm.set_yticks([0, 100, 200])

    xt, t = [0, l / 2, l / 2, x_fan, x_fan], [0, 0, T, T, 0]
    axt.fill_between(xt, t, color=AREA, lw=0)
    axt.plot(xt, t, color=INK, lw=1.8)
    axt.text((l / 2 + x_fan) / 2, T + 4, f"{T:.0f} N m", color=REACT,
             ha="center", va="bottom")
    axt.set_ylabel("$T$ (N m)")
    axt.set_ylim(-8, 112)
    axt.set_yticks([0, 40, 80])
    x_crit = l / 2 + 7                      # just to the fan side
    for ax in (axm, axt):
        ax.axhline(0, color=ZERO, lw=0.9, zorder=0)
        ax.axvline(x_crit, color=REACT, lw=1.2, ls=(0, (5, 3)), zorder=1)
        plot_axes(ax)
    axm.text(x_crit + 8, 232, "critical section", color=REACT, ha="left",
             va="center")
    axt.set_xlim(-10, x_fan + 20)
    axt.set_xticks([0, l / 2, l, x_fan])
    axt.set_xticklabels(["0\nA", "200\npulley", "400\nB", "\nfan"])
    axt.set_xlabel("$x$ (mm)")
    fig.align_ylabels((axm, axt))
    fig.savefig(OUT / "key5-p2-fan-shaft.png")
    plt.close(fig)
    return M_max, sig, tau, vm


def key5_p3_closet_rod():
    q, L = P3_Q, P3_L
    R_mid = 5 / 8 * q * L                   # N, compatibility at midspan
    R_end = (q * L - R_mid) / 2
    x = np.linspace(0, L, 1201)
    M0 = (q * L / 2 * x - q * x**2 / 2) / 1000            # N m, ends only
    half = np.minimum(x, L - x)
    M1 = (R_end * half - q * half**2 / 2) / 1000           # N m, with middle
    x_pk = R_end / q
    pk = (R_end * x_pk - q * x_pk**2 / 2) / 1000
    mid = M1[600]
    check(R_mid, ".0f", "75")
    check(R_end, ".1f", "22.5")
    t0 = check(M0.max(), ".1f", "18.0")
    tp = check(pk, ".2f", "2.53")
    tm = check(mid, ".2f", "-4.50")
    check(x_pk, ".0f", "225")
    assert abs(M1.max() - pk) < 1e-3 and abs(M1.min() - mid) < 1e-12
    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    ax.axhline(0, color=ZERO, lw=0.9)
    ax.plot(x, M0, color=DIM, lw=1.6, ls=(0, (6, 3)))
    ax.fill_between(x, M1, color=AREA, lw=0)
    ax.plot(x, M1, color=INK, lw=2.0)
    ax.plot([L / 2], [M0.max()], "o", color=DIM, ms=6, zorder=5)
    ax.text(L / 2 - 12, M0.max() + 0.5, f"{t0} N m", color=DIM, ha="right",
            va="bottom")
    ax.text(840, 16.2, "end brackets only", color=INK, ha="left",
            va="bottom")
    for xp in (x_pk, L - x_pk):
        ax.plot([xp], [pk], "o", color=REACT, ms=6, zorder=5)
        ax.text(xp, pk + 0.7, f"+{tp} N m", color=REACT, ha="center",
                va="bottom")
    ax.plot([L / 2], [mid], "o", color=REACT, ms=6, zorder=5)
    ax.text(L / 2, mid - 0.7, f"{tm} N m", color=REACT, ha="center",
            va="top")
    ax.text(700, -3.4, "with middle bracket", color=INK, ha="left", va="top")
    ax.set_xlabel("$x$ (mm)")
    ax.set_ylabel("$M$ (N m)")
    ax.set_xlim(0, L)
    ax.set_ylim(-7.5, 21.5)
    ax.set_xticks([0, x_pk, L / 2, L - x_pk, L])
    ax.set_xticklabels(["0", "225", "600", "975", "1200"])
    ax.set_yticks([-5, 0, 5, 10, 15, 20])
    plot_axes(ax)
    fig.savefig(OUT / "key5-p3-closet-rod.png")
    plt.close(fig)
    return R_mid, R_end, M0.max(), pk, mid


def key5_p4_joist():
    q, L = P4_Q, P4_L
    R_post = 3 / 8 * q * L                  # N, compatibility at the post
    R_wall = q * L - R_post
    M_wall = R_post * L - q * L**2 / 2      # N mm
    x = np.linspace(0, L, 1601)
    V = R_wall - q * x
    M = (M_wall + R_wall * x - q * x**2 / 2) / 1000         # N m
    x0 = R_wall / q                         # V = 0
    M_pk = (M_wall + R_wall * x0 - q * x0**2 / 2) / 1000
    assert abs(M[-1]) < 1e-9                # the post carries no moment
    tw = check(R_wall, ".0f", "1500")
    tp = check(-R_post, ".0f", "-900")
    tm = check(M_wall / 1000, ".0f", "-480")
    tk = check(M_pk, ".0f", "270")
    check(x0, ".0f", "1000")
    check(L - x0, ".0f", "600")
    fig, (axv, axm) = plt.subplots(2, 1, figsize=(7.2, 5.0), sharex=True,
                                   gridspec_kw={"hspace": 0.14})
    axv.fill_between(x, V, color=AREA, lw=0)
    axv.plot(x, V, color=INK, lw=1.8)
    axv.plot([0, 0], [0, R_wall], color=INK, lw=1.8)
    axv.plot([L, L], [V[-1], 0], color=INK, lw=1.8)
    axv.text(25, R_wall, f"{tw} N", color=REACT, ha="left", va="bottom")
    axv.text(L - 25, V[-1], f"{tp} N", color=REACT, ha="right", va="top")
    axv.plot([x0], [0], "o", color=REACT, ms=6, zorder=5)
    axv.text(x0 + 25, 70, "$V$ = 0", color=REACT, ha="left", va="bottom")
    axv.set_ylabel("$V$ (N)")
    axv.set_ylim(-1250, 1900)
    axv.set_yticks([-900, 0, 1500])
    axv.set_yticklabels([tp, "0", tw])

    axm.fill_between(x, M, color=AREA, lw=0)
    axm.plot(x, M, color=INK, lw=1.8)
    axm.plot([0, 0], [M_wall / 1000, 0], color=INK, lw=1.8)
    axm.plot([0], [M_wall / 1000], "o", color=REACT, ms=6, zorder=5,
             clip_on=False)
    axm.text(25, M_wall / 1000, f"{tm} N m", color=REACT, ha="left",
             va="center")
    axm.plot([x0], [M_pk], "o", color=REACT, ms=6, zorder=5)
    axm.text(x0, M_pk + 25, f"+{tk} N m", color=REACT, ha="center",
             va="bottom")
    axm.set_ylabel("$M$ (N m)")
    axm.set_ylim(-560, 380)
    axm.set_yticks([-480, 0, 270])
    axm.set_yticklabels([tm, "0", tk])
    axv.axvline(x0, color=ZERO, lw=0.9, ls=(0, (3, 3)), zorder=0)
    axm.plot([x0, x0], [-560, M_pk], color=ZERO, lw=0.9, ls=(0, (3, 3)),
             zorder=0)
    for ax in (axv, axm):
        ax.axhline(0, color=ZERO, lw=0.9, zorder=0)
        plot_axes(ax)
    axm.set_xlim(-20, L + 20)
    axm.set_xticks(range(0, 1601, 200))
    axm.set_xticklabels(["0\ntrunk"] + [str(v) for v in range(200, 1600, 200)]
                        + ["1600\npost"])
    axm.set_xlabel("$x$ (mm)")
    fig.align_ylabels((axv, axm))
    fig.savefig(OUT / "key5-p4-joist.png")
    plt.close(fig)
    return R_post, R_wall, M_wall / 1000, M_pk


if __name__ == "__main__":
    hw5_p1_column()
    hw5_p2_fan_shaft()
    hw5_p3_closet_rod()
    hw5_p4_joist()
    print("post R_top, R_bottom (kN) =", key5_p1_column())
    print("fan shaft M (N m), sigma, tau, sigma' (MPa) =", key5_p2_fan_shaft())
    print("closet rod R_mid, R_end (N), M ends only, +peak, over middle "
          "(N m) =", key5_p3_closet_rod())
    print("joist R_post, R_trunk (N), M_trunk, M_span (N m) =",
          key5_p4_joist())
    print("wrote figures to", OUT)
