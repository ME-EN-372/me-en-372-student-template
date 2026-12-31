"""Build-up diagrams for the L21 presentation (matplotlib only).

Draws the slides on the loading factor k_c, the temperature factor k_d, the
reliability factor k_e and a notch under a cycled load, one PNG per build
step, into docs/assets/figures/ as l21-deck-<name>-step<k>.png. Each step is
the whole picture up to that step, because the presentation stacks the steps
on top of each other. Colors and size match the other L21 build figures.

Run: python make_deck_figures.py
"""
from math import erf, sqrt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, Rectangle, Wedge  # noqa: E402

OUT = Path(__file__).resolve().parents[3] / "assets" / "figures"
INK, AXIS, LINE, ACCENT, GRAY, LIGHT = "#0e2841", "#283f55", "#156082", "#b0533a", "#8a8a8a", "#b9bfcc"
SIZE, DPI = (7.2, 4.8), 160
plt.rcParams.update({"font.size": 15, "text.color": INK, "axes.edgecolor": AXIS,
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
                     "mathtext.fontset": "dejavusans"})


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=DPI, facecolor="white")
    plt.close(fig)


# ------------------------------------------------------------- loading factor
def kc(step):
    """Three loadings of a round section, one row each: the section with the
    metal at 95 percent of the peak stress or more shaded, and the stress
    across a diameter."""
    fig = plt.figure(figsize=SIZE)
    rows = [("rotating bending", r"$k_c = 1$", "bending"),
            ("axial push-pull", r"$k_c = 0.85$,  $k_b = 1$", "axial"),
            ("torsion", r"$k_c = 0.59$, pure torsion only", "torsion")]
    for i, (name, value, kind) in enumerate(rows):
        if i >= step:
            break
        y0 = 0.575 - 0.29 * i
        # section
        ax = fig.add_axes([0.03, y0, 0.22, 0.27])
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.15, 1.15)
        ax.set_ylim(-1.15, 1.15)
        ax.add_patch(Circle((0, 0), 1.0, fc="#eef2f6", ec=AXIS, lw=1.4))
        if kind == "axial":
            ax.add_patch(Circle((0, 0), 1.0, fc=ACCENT, ec=AXIS, lw=1.4, alpha=0.85))
        else:
            ax.add_patch(Wedge((0, 0), 1.0, 0, 360, width=0.05, fc=ACCENT, ec="none"))
            ax.add_patch(Circle((0, 0), 1.0, fc="none", ec=AXIS, lw=1.4))
        # stress across the diameter
        ax2 = fig.add_axes([0.30, y0 + 0.02, 0.22, 0.23])
        yy = np.linspace(-1, 1, 201)
        if kind == "bending":
            s = yy
        elif kind == "axial":
            s = np.ones_like(yy)
        else:
            s = np.abs(yy)
        ax2.fill_betweenx(yy, 0, s, color=LINE, alpha=0.18, lw=0)
        ax2.plot(s, yy, color=LINE, lw=2.6)
        ax2.axvline(0, color=AXIS, lw=1.0)
        ax2.set_xlim(-1.15, 1.15)
        ax2.set_ylim(-1.1, 1.1)
        ax2.axis("off")
        fig.text(0.57, y0 + 0.17, name, fontsize=16, va="center")
        fig.text(0.57, y0 + 0.08, value, fontsize=16, va="center", color=ACCENT)
    fig.text(0.02, 0.985, "shaded: metal at\n95 percent of the\npeak stress or more",
             fontsize=12, color=GRAY, va="top", ha="left")
    fig.text(0.41, 0.985, "stress across\na diameter", fontsize=12, color=GRAY,
             va="top", ha="center")
    save(fig, f"l21-deck-kc-step{step}")


# --------------------------------------------------------- temperature factor
def kd(step):
    """A temperature scale in degrees Fahrenheit with Celsius beneath."""
    fig, ax = plt.subplots(figsize=SIZE)
    ax.set_xlim(-170, 1120)
    ax.set_ylim(-3.2, 3.2)
    ax.axis("off")
    # the thermometer: a bulb at the left and a tube along the scale
    # a round bulb on unequal axes: size it in inches, then convert
    fig.canvas.draw()
    bb = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    rx = 0.30 * 1290 / bb.width
    ry = 0.30 * 6.4 / bb.height
    ax.add_patch(Ellipse((-60, 0), 2 * rx, 2 * ry, fc=ACCENT, ec=AXIS, lw=1.4))
    ax.add_patch(Rectangle((-30, -0.32), 1080, 0.64, fc="white", ec=AXIS, lw=1.4))
    fill_to = 70 if step < 3 else 800
    ax.add_patch(Rectangle((-30, -0.18), fill_to + 30, 0.36, fc=ACCENT, ec="none"))
    for tf in (0, 200, 400, 600, 800, 1000):
        ax.plot([tf, tf], [-0.32, -0.62], color=AXIS, lw=1.2)
        ax.text(tf, -0.95, f"{tf}", ha="center", va="top", fontsize=13)
        ax.text(tf, -1.55, f"{(tf - 32) / 1.8:.0f}".replace("-", "\u2212"), ha="center", va="top",
                fontsize=12, color=GRAY)
    ax.text(1060, -0.95, "°F", ha="left", va="top", fontsize=13)
    ax.text(1060, -1.55, "°C", ha="left", va="top", fontsize=12, color=GRAY)
    # room temperature
    ax.plot([70, 70], [0.32, 1.0], color=LINE, lw=2.2)
    ax.text(70, 1.15, "room temperature,\n70 °F, 20 °C: $k_d = 1$", ha="left",
            va="bottom", fontsize=14, color=LINE)
    if step >= 2:
        ax.annotate("", xy=(70, -2.25), xytext=(1000, -2.25),
                    arrowprops=dict(arrowstyle="|-|", color=INK, lw=1.4,
                                    shrinkA=0, shrinkB=0, mutation_scale=8))
        ax.text(535, -2.45, r"hotter part: $k_d = S_T/S_{RT}$, from the fit for steels",
                ha="center", va="top", fontsize=13)
    if step >= 3:
        ax.plot([800, 800], [0.32, 1.0], color=ACCENT, lw=2.2)
        ax.text(800, 1.15, "$S_{ut}$ measured\nat 800 °F: $k_d = 1$", ha="center",
                va="bottom", fontsize=14, color=ACCENT)
    save(fig, f"l21-deck-kd-step{step}")


# --------------------------------------------------------- reliability factor
def ke(step):
    """Endurance limits of nominally identical parts, normal with a standard
    deviation of 8 percent of the mean."""
    sd, z99 = 0.08, 2.326
    x99 = 1 - z99 * sd
    x = np.linspace(0.50, 1.38, 700)
    pdf = np.exp(-0.5 * ((x - 1) / sd) ** 2) / (sd * sqrt(2 * np.pi))
    fig, ax = plt.subplots(figsize=SIZE)
    fig.subplots_adjust(left=0.06, right=0.97, bottom=0.17, top=0.86)
    ax.plot(x, pdf, color=LINE, lw=2.6)
    if step == 1:
        m = x <= 1
        ax.fill_between(x[m], 0, pdf[m], color=ACCENT, alpha=0.35, lw=0)
        ax.text(0.80, 3.9, "half the parts\nare weaker\nthan the mean", ha="center",
                fontsize=14, color=ACCENT)
        ax.text(1.0, pdf.max() * 1.03, "mean: 50 percent reliability, $k_e = 1$",
                ha="center", va="bottom", fontsize=14)
    else:
        m = x <= x99
        ax.fill_between(x[m], 0, pdf[m], color=ACCENT, alpha=0.6, lw=0)
        ax.axvline(x99, color=ACCENT, lw=1.6, ls="--")
        ax.text(0.515, 2.2, f"{x99:.3f} of the mean,\n{z99} standard\ndeviations below it:\n"
                "99 percent of\nthe parts are\nstronger", fontsize=13, color=ACCENT,
                va="bottom", ha="left")
        ax.text(1.0, pdf.max() * 1.03, "mean", ha="center", va="bottom", fontsize=14)
    ax.axvline(1.0, color=INK, lw=1.0, ls=":")
    ax.set_xlim(0.50, 1.38)
    ax.set_ylim(0, pdf.max() * 1.2)
    ax.set_yticks([])
    ax.set_xticks([0.76, 0.84, 0.92, 1.0, 1.08, 1.16, 1.24])
    ax.set_xlabel("endurance limit, as a fraction of its mean")
    ax.spines[["top", "right", "left"]].set_visible(False)
    save(fig, f"l21-deck-ke-step{step}")


# ------------------------------------------------- a notch under a cycled load
def notch(step):
    """A strip with a central hole under a reversing force, and the stress
    against time: nominal, then at the edge of the hole."""
    kt, sy = 3.0, 3.6
    fig = plt.figure(figsize=SIZE)
    ax = fig.add_axes([0.05, 0.62, 0.90, 0.36])
    ax.set_xlim(-6.2, 6.2)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Rectangle((-4.2, -0.8), 8.4, 1.6, fc="#dfe5ec", ec=AXIS, lw=1.4))
    ax.add_patch(Circle((0, 0), 0.32, fc="white", ec=AXIS, lw=1.4))
    for sgn in (-1, 1):
        ax.add_patch(FancyArrowPatch((sgn * 4.25, 0), (sgn * 5.75, 0),
                                     arrowstyle="<|-|>", mutation_scale=16,
                                     color=INK, lw=1.6))
        ax.text(sgn * 5.0, 0.28, "$F$", ha="center", va="bottom", fontsize=16)
    ax.text(0, -1.05, "the force reverses every cycle", ha="center", va="top",
            fontsize=12, color=GRAY)
    if step >= 3:
        for sgn in (-1, 1):
            ax.plot([0, 0], [sgn * 0.32, sgn * 0.62], color=ACCENT, lw=2.4)
        ax.text(0.75, 1.0, "crack starts\nat the edge", ha="left", va="bottom",
                fontsize=13, color=ACCENT)
    if step >= 2:
        ax.plot([0.0], [0.32], "o", color=ACCENT, ms=6)

    ax2 = fig.add_axes([0.10, 0.08, 0.64, 0.48])
    t = np.linspace(0, 3, 600)
    s = np.sin(2 * np.pi * t)
    ax2.axhline(sy, color=GRAY, lw=1.4, ls="--")
    ax2.axhline(-sy, color=GRAY, lw=1.4, ls="--")
    ax2.text(3.02, sy + 0.25, "$S_y$", va="center", ha="left", color=GRAY, fontsize=14)
    ax2.text(3.02, -sy, "$-S_y$", va="center", ha="left", color=GRAY, fontsize=14)
    ax2.axhline(0, color=AXIS, lw=0.8)
    ax2.plot(t, s, color=LINE, lw=2.4)
    ax2.text(3.02, 1.0, r"$\pm\sigma_a$, nominal", va="center", ha="left",
             color=LINE, fontsize=13)
    if step >= 2:
        ax2.plot(t, kt * s, color=ACCENT, lw=2.4)
        ax2.text(3.02, kt - 0.3, r"$\pm K_t\sigma_a$ at the edge", va="center", ha="left",
                 color=ACCENT, fontsize=13)
    if step >= 3:
        for k in range(3):
            ax2.plot([k + 0.25], [kt], "o", color=ACCENT, ms=7)
        ax2.text(0.75, 1.6, "the same\npeak every\ncycle", ha="center",
                 va="bottom", fontsize=13, color=ACCENT)
    ax2.set_xlim(0, 3)
    ax2.set_ylim(-4.3, 4.6)
    ax2.set_xticks([])
    ax2.set_yticks([])
    ax2.set_xlabel("time")
    ax2.set_ylabel("stress")
    ax2.spines[["top", "right"]].set_visible(False)
    save(fig, f"l21-deck-notch-step{step}")


if __name__ == "__main__":
    for k in (1, 2, 3):
        kc(k)
        kd(k)
        notch(k)
    for k in (1, 2):
        ke(k)
    # the normal tail below 0.814 of the mean is 1 percent
    tail = 0.5 * (1 + erf(-2.326 / sqrt(2)))
    assert abs(tail - 0.01) < 1e-4, tail
    print("wrote the L21 build figures")
