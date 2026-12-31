"""Redrawn figures for the L26 and L28 presentations (matplotlib only).

L26: the design-factor build (l26-deck-design-factor-step1.png and step2.png),
with the design factor labeled n-bar as on the L26 page and in the deck's
text. L28: redraws the wall-element build on slide 4 (l28-deck-element-step1.png to
step5.png) and the bore element on the von Mises slide
(l28-deck-bore-element.png) into docs/assets/figures/, at the size and in the
colors of the figures they replace. Every normal stress is drawn in its
positive direction, pulling away from the face (tension), and labeled with
its symbol or its signed value, the convention the equilibrium figure on
slide 5 and the course's sign convention use: the radial stress at the bore,
-30.0 MPa, points outward and carries its minus sign. Each build step is the
whole picture up to that step, because the presentation stacks the steps on
top of each other.

Run: python make_deck_figures.py
"""
from math import cos, radians, sin
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, Polygon  # noqa: E402

OUT = Path(__file__).resolve().parents[3] / "assets" / "figures"
INK, WALL, ELEMENT = "#0e2841", "#c9d3e0", "#f4e3a1"
PRESSURE, RADIAL, TANGENT, GRAY = "#b0533a", "#156082", "#7252a6", "#8a8a8a"
CALLOUT_FILL, CALLOUT_EDGE = "#fff4cc", "#c98f00"
plt.rcParams.update({"mathtext.fontset": "cm", "text.color": INK,
                     "font.family": "DejaVu Sans"})


def canvas(width_px, height_px, dpi):
    """A figure whose data coordinates are its pixels, y downward."""
    fig = plt.figure(figsize=(width_px / dpi, height_px / dpi), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width_px)
    ax.set_ylim(height_px, 0)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def arrow(ax, start, end, color, lw=2.6, head=22, z=5):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=head,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0,
                                 joinstyle="miter", capstyle="butt", zorder=z))


# ------------------------------------------------------------ L26 design factor
def n_bar(z, c_s, c_sigma):
    """Ratio of mean strength to mean stress that a target z needs, for normal
    strength and stress with coefficients of variation c_s and c_sigma."""
    a = 1 - z**2 * c_s**2
    return (1 + np.sqrt(1 - a * (1 - z**2 * c_sigma**2))) / a


def design_factor(step):
    fig = plt.figure(figsize=(1152 / 160, 784 / 160), dpi=160)
    ax = fig.add_axes([276 / 1152, 1 - 651 / 784, (1094 - 276) / 1152, (651 - 125) / 784])
    z = np.linspace(0, 4, 300)
    ax.plot(z, n_bar(z, 0.10, 0.10), color=TANGENT, lw=2.8, solid_capstyle="butt", clip_on=False)
    ax.set_xlim(0, 4)
    ax.set_ylim(1, 2)
    ax.set_xticks([0, 4])
    ax.set_yticks([1, 2])
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("#283f55")
    ax.tick_params(colors=INK, labelsize=16)
    ax.set_xlabel(r"$|z|$, standard deviations of margin", fontsize=17, color=INK, labelpad=6)
    fig.text(254 / 1152, 1 - 58 / 784, "design\nfactor, " + r"$\bar n$", fontsize=17, color=INK,
             ha="right", va="center", linespacing=1.3)
    if step == 1:
        ax.annotate(r"$C_S = C_\sigma = 0.10$", xy=(3.45, n_bar(3.45, 0.10, 0.10)), xytext=(0.83, 1.79),
                    fontsize=17, ha="center", va="center", color=INK,
                    bbox=dict(boxstyle="round,pad=0.35,rounding_size=0.5", fc=CALLOUT_FILL,
                              ec=CALLOUT_EDGE, lw=1.4),
                    arrowprops=dict(arrowstyle="-|>", color=CALLOUT_EDGE, lw=1.8, mutation_scale=18,
                                    shrinkA=0, shrinkB=2))
    if step == 2:
        for zz, label in ((2.00, "R = 0.977"), (3.09, "R = 0.999")):
            nn = n_bar(zz, 0.10, 0.10)
            ax.plot([zz], [nn], "o", color=PRESSURE, ms=10, zorder=5, clip_on=False)
            ax.text(zz - 0.12, nn + 0.05, f"${label}$: {nn:.2f}",
                    color=PRESSURE, fontsize=17, ha="right", va="bottom")
    fig.savefig(OUT / f"l26-deck-design-factor-step{step}.png", dpi=160, facecolor="white")
    plt.close(fig)


# ------------------------------------------------------------ the wall element
CX, CY = 508, 424          # center of the section, pixels
R_I, R_O = 242, 363        # bore and outside radii, pixels (r_o/r_i = 1.5)
E_IN, E_OUT = 270, 337     # element's inner and outer faces
TH0, TH1 = 3.75, 18.75     # element's side faces, degrees
TH_MID = 0.5 * (TH0 + TH1)


def pt(r, theta_deg):
    t = radians(theta_deg)
    return (CX + r * cos(t), CY - r * sin(t))


def tangent(theta_deg, sense):
    """Unit vector around the circumference, counterclockwise for sense=+1."""
    t = radians(theta_deg)
    return np.array([-sin(t), -cos(t)]) * sense


def element_figure(step):
    fig, ax = canvas(1344, 800, 160)
    ax.add_patch(Circle((CX, CY), R_O, fc=WALL, ec=INK, lw=1.7, zorder=1))
    ax.add_patch(Circle((CX, CY), R_I, fc="white", ec=INK, lw=1.7, zorder=2))
    for k in range(16):
        th = 22.5 * k
        arrow(ax, pt(164, th), pt(240, th), PRESSURE, lw=1.9, head=16, z=3)
    ax.text(CX, CY - 46, r"$p_i$", color=PRESSURE, fontsize=26, ha="center", va="center", zorder=6)
    ax.plot(*zip((CX, CY), pt(R_I, 191.2)), color=GRAY, lw=1.1, zorder=3)
    ax.plot(*zip((CX, CY), pt(R_O, 236.2)), color=GRAY, lw=1.1, zorder=3)
    ax.text(410, 492, r"$r_i$", fontsize=26, ha="center", va="center", zorder=6)
    ax.text(383, 718, r"$r_o$", fontsize=26, ha="center", va="center", zorder=6)
    if step >= 2:
        th = np.linspace(TH0, TH1, 30)
        outline = [pt(E_IN, t) for t in th] + [pt(E_OUT, t) for t in th[::-1]]
        ax.add_patch(Polygon(outline, closed=True, fc=ELEMENT, ec=INK, lw=1.7, zorder=4))
        ax.plot(*zip((CX, CY), pt(E_IN, TH_MID)), color=GRAY, lw=1.1, ls=(0, (3, 2.5)), zorder=3)
        ax.text(*pt(122, TH_MID + 12), r"$r$", fontsize=26, ha="center", va="center", zorder=6)
    if step >= 3:
        # Radial stress, positive outward: away from each face along the radius.
        arrow(ax, pt(E_IN - 2, TH_MID), pt(E_IN - 50, TH_MID), RADIAL)
        arrow(ax, pt(E_OUT + 2, TH_MID), pt(E_OUT + 60, TH_MID), RADIAL)
        ax.text(*pt(E_OUT + 104, TH_MID - 1.5), r"$\sigma_r$", color=RADIAL, fontsize=28,
                ha="center", va="center", zorder=6)
    if step >= 4:
        r_mid = 0.5 * (E_IN + E_OUT)
        top = np.array(pt(r_mid, TH1))
        bottom = np.array(pt(r_mid, TH0))
        arrow(ax, top + 2 * tangent(TH1, 1), top + 62 * tangent(TH1, 1), TANGENT)
        arrow(ax, bottom + 2 * tangent(TH0, -1), bottom + 62 * tangent(TH0, -1), TANGENT)
        ax.text(*(top + 100 * tangent(TH1, 1) + np.array([-26, 0])), r"$\sigma_t$", color=TANGENT,
                fontsize=28, ha="center", va="center", zorder=6)
    box = dict(boxstyle="round,pad=0.35,rounding_size=0.5", fc=CALLOUT_FILL, ec=CALLOUT_EDGE, lw=1.4)
    if step == 3:
        ax.text(1072, 157, "radial: along a radius", fontsize=15, ha="center", va="center",
                bbox=box, zorder=7)
        arrow(ax, (1040, 186), (936, 300), CALLOUT_EDGE, lw=1.8, head=18, z=7)
    if step == 4:
        ax.text(870, 85, "tangential: around\nthe circumference", fontsize=15, ha="left",
                va="center", linespacing=1.15, bbox=box, zorder=7)
        arrow(ax, (947, 136), (800, 236), CALLOUT_EDGE, lw=1.8, head=18, z=7)
    fig.savefig(OUT / f"l28-deck-element-step{step}.png", dpi=160, facecolor="white")
    plt.close(fig)


# ------------------------------------------------------------ the bore element
def bore_element():
    fig, ax = canvas(884, 669, 170)
    x0, y0, s = 288, 261, 196          # front face: left, top, side
    dx, dy = 90, -74                   # depth offset of the oblique view
    front = [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)]
    top = [(x0, y0), (x0 + dx, y0 + dy), (x0 + s + dx, y0 + dy), (x0 + s, y0)]
    side = [(x0 + s, y0), (x0 + s + dx, y0 + dy), (x0 + s + dx, y0 + s + dy), (x0 + s, y0 + s)]
    for poly, color in ((top, "#f8ecbe"), (side, "#e8d48a"), (front, ELEMENT)):
        ax.add_patch(Polygon(poly, closed=True, fc=color, ec=INK, lw=1.6, joinstyle="miter", zorder=2))
    # Longitudinal stress, out of the top face.
    arrow(ax, (x0 + s / 2 + dx / 2, y0 + dy / 2 - 8), (x0 + s / 2 + dx / 2, 104), GRAY, lw=2.6)
    ax.text(448, 104, r"$\sigma_l = 24.0$", fontsize=23, ha="left", va="center", zorder=6)
    # Tangential stress, out of the side face.
    arrow(ax, (x0 + s + dx / 2 + 8, y0 + s / 2 + dy / 2), (655, y0 + s / 2 + dy / 2), TANGENT, lw=2.6)
    ax.text(664, y0 + s / 2 + dy / 2 - 4, r"$\sigma_t = 78.0$", color=TANGENT, fontsize=23,
            ha="left", va="center", zorder=6)
    # Radial stress, out of the front face toward the viewer: the positive
    # direction, so the value carries its sign.
    c = np.array([x0 + s / 2, y0 + s / 2])
    out = np.array([-dx, -dy]) / np.hypot(dx, dy)
    arrow(ax, c, c + 172 * out, RADIAL, lw=2.6, z=6)
    ax.add_patch(Circle(c, 5, fc=RADIAL, ec="none", zorder=6))
    ax.text(20, 528, r"$\sigma_r = -30.0$", color=RADIAL, fontsize=23, ha="left", va="center", zorder=6)
    ax.text(385, 590, "stresses in MPa", color=GRAY, fontsize=15, ha="center", va="center", zorder=6)
    fig.savefig(OUT / "l28-deck-bore-element.png", dpi=170, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    for k in (1, 2):
        design_factor(k)
    for k in range(1, 6):
        element_figure(k)
    bore_element()
    print("wrote l26-deck-design-factor-step1.png and step2.png, l28-deck-element-step1.png "
          "to step5.png and l28-deck-bore-element.png")
