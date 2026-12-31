"""Week 1 diagrams: the jack-stand post's net section, and the stress
elements and Mohr's circles for the two L2 examples.

Mohr's circles follow Shigley Section 3-6: clockwise shear is plotted up.
Shear stresses on elements follow the notation page: tau_xy positive acts in
+y on the +x face. Labels are symbols and numbers only; captions live in the
pages. Deck build steps are written to docs/assets/figures/ with the lecture
number first.

Run:  python make_diagrams.py
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon, Rectangle, Wedge

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[2] / "assets" / "figures"
INK, RED, BLUE, VIOLET, GRAY = "#14203f", "#b84f32", "#166487", "#7252a6", "#8a8f99"
plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans",
                     "mathtext.fontset": "cm"})


def arrow(ax, p, q, color=INK, lw=2.4, ms=16):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0))


def save(fig, name, deck=None):
    fig.savefig(HERE / name, dpi=200, bbox_inches="tight", facecolor="white")
    if deck:
        fig.savefig(ASSETS / deck, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name, deck or "")


# --------------------------------------------- L1 Example 2: the net section
def net_section():
    D, t, dh = 38.0, 2.0, 13.0
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4.2),
                                 gridspec_kw={"width_ratios": [1, 1.25]})
    # side view of the post with its holes and the pin
    for ax in (a1, a2):
        ax.set_aspect("equal")
        ax.axis("off")
    a1.add_patch(Rectangle((-D / 2, 0), D, 200, fc="#dfe3e8", ec=INK, lw=1.6))
    for z in (40, 80, 120, 160):
        a1.add_patch(Circle((0, z), dh / 2, fc="white", ec=INK, lw=1.2))
    a1.add_patch(Rectangle((-45, 40 - 6), 90, 12, fc="#374151", ec=INK, lw=1.0))
    a1.plot([-34, 34], [120, 120], color=RED, lw=1.6, ls="--")
    a1.text(36, 120, "A", color=RED, va="center", fontsize=14)
    a1.text(-36, 120, "A", color=RED, va="center", ha="right", fontsize=14)
    a1.text(48, 40, "pin", va="center")
    arrow(a1, (0, 245), (0, 205), color="#1d4ed8")
    a1.text(4, 238, r"$F$", color="#1d4ed8")
    a1.set_xlim(-60, 75)
    a1.set_ylim(-10, 255)
    # section A-A: the tube wall with the two hole cuts removed
    R, r = D / 2, D / 2 - t
    a2.add_patch(Wedge((0, 0), R, 0, 360, width=t, fc="#9aa3ad", ec=INK, lw=1.4))
    for sgn in (1, -1):
        x0 = sgn * (r - 0.6)
        a2.add_patch(Rectangle((min(x0, x0 + sgn * (t + 1.2)), -dh / 2), t + 1.2, dh,
                               fc="white", ec=RED, lw=1.4, hatch="////"))
    a2.annotate("", xy=(-R, -R - 6), xytext=(R, -R - 6),
                arrowprops=dict(arrowstyle="<->", color=INK, lw=1.1))
    a2.text(0, -R - 10, "38 mm", ha="center", va="top")
    a2.annotate("", xy=(R + 6, -dh / 2), xytext=(R + 6, dh / 2),
                arrowprops=dict(arrowstyle="<->", color=RED, lw=1.1))
    a2.text(R + 9, 0, "13 mm hole", color=RED, va="center")
    a2.annotate(r"$t$", xy=(0, R - t / 2), xytext=(8, R + 8), fontsize=15,
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
    a2.text(0, 0, "A-A", ha="center", va="center", color=RED, fontsize=14)
    a2.set_xlim(-R - 8, R + 40)
    a2.set_ylim(-R - 18, R + 14)
    save(fig, "l1-ex2-net-section.png", deck="l1-ex2-net-section.png")


# ------------------------------------------------- shared element and circle
def element(ax, sx, sy, txy, labels, scale=0.9, h=1.0, rot=0.0, lab_sigma=True):
    """Square element of half-width h, rotated rot degrees counterclockwise,
    with normal stresses sx (on the x' faces) and sy, and shear txy
    (positive in +y' on the +x' face)."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    n = np.array([c, s]); m = np.array([-s, c])
    pts = [h * (i * n + j * m) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    ax.add_patch(Polygon(pts, closed=True, fc="#efeaf8", ec=INK, lw=2.0))
    gap, L = 0.18, 0.75
    for d, v in ((n, sx), (m, sy)):
        if abs(v) < 1e-9:
            continue
        for side in (1, -1):
            base = side * d * (h + gap)
            tip = base + side * d * L
            if v > 0:
                arrow(ax, base, tip, RED)
            else:
                arrow(ax, tip, base, RED)
    if abs(txy) > 1e-9:
        sg = 1 if txy > 0 else -1
        for d, e in ((n, m), (m, n)):
            for side in (1, -1):
                cen = side * d * (h + 0.1)
                u = side * sg * e * 0.55
                arrow(ax, cen - u, cen + u, BLUE)
    for text, xy, kw in labels:
        ax.text(*xy, text, **kw)


def mohr(ax, sx, sy, txy, marks, lim):
    C = (sx + sy) / 2
    R = math.hypot((sx - sy) / 2, txy)
    ax.axhline(0, color=INK, lw=1.2)
    ax.axvline(0, color=INK, lw=1.2)
    ax.add_patch(Circle((C, 0), R, fill=False, ec=VIOLET, lw=2.4))
    # x face at (sx, -txy) in clockwise-up axes; y face at (sy, +txy)
    ax.plot([sx, sy], [-txy, txy], color=GRAY, lw=1.2)
    ax.plot(sx, -txy, "o", color=RED, ms=8)
    ax.plot(sy, txy, "o", color=BLUE, ms=8)
    ax.plot(C, 0, "o", color=INK, ms=5)
    for text, xy, kw in marks:
        ax.text(*xy, text, **kw)
    ax.text(lim[1], -0.04 * (lim[3] - lim[2]), r"$\sigma$ (MPa)", ha="right", va="top")
    ax.text(0.02 * (lim[1] - lim[0]), lim[3], r"$\tau^{\,\mathrm{cw}}$", va="top")
    ax.text(0.02 * (lim[1] - lim[0]), lim[2], r"$\tau^{\,\mathrm{ccw}}$", va="bottom")
    ax.set_xlim(lim[0], lim[1]); ax.set_ylim(lim[2], lim[3])
    ax.set_aspect("equal"); ax.axis("off")
    return C, R


# ----------------------------------------------- L2 Example 1: bolt shank
def bolt_mohr():
    F, T, d = 30000.0, 35000.0, 12.0
    sx = F / (math.pi * d ** 2 / 4)
    txy = 16 * T / (math.pi * d ** 3)
    C, R = sx / 2, math.hypot(sx / 2, txy)
    phi = 0.5 * math.degrees(math.atan2(2 * txy, sx))
    s1, s2 = C + R, C - R
    # the element alone, for the presentation's stress-element slide
    fig = plt.figure(figsize=(4.4, 4.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6); ax.set_aspect("equal"); ax.axis("off")
    element(ax, sx, 0, txy, [
        (rf"$\sigma_x = {sx:.0f}$ MPa", (1.05, 0.55), dict(color=RED, fontsize=14)),
        (rf"$\tau_{{xy}} = {txy:.0f}$ MPa", (-0.2, 1.95), dict(color=BLUE, fontsize=14, ha="center")),
    ])
    arrow(ax, (-2.4, -2.3), (-1.6, -2.3), INK, lw=1.4, ms=10)
    arrow(ax, (-2.4, -2.3), (-2.4, -1.5), INK, lw=1.4, ms=10)
    ax.text(-1.5, -2.35, r"$x$ (axis)", va="center"); ax.text(-2.45, -1.35, r"$y$", ha="center")
    fig.savefig(ASSETS / "l2-ex1-bolt-element.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote l2-ex1-bolt-element.png")
    for step in (1, 2, 3):
        fig = plt.figure(figsize=(12, 4.4))
        ax1 = fig.add_axes([0.0, 0.05, 0.27, 0.9])
        ax2 = fig.add_axes([0.29, 0.0, 0.42, 1.0])
        ax3 = fig.add_axes([0.73, 0.05, 0.27, 0.9])
        for ax in (ax1, ax3):
            ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6)
            ax.set_aspect("equal"); ax.axis("off")
        element(ax1, sx, 0, txy, [
            (rf"$\sigma_x = {sx:.0f}$", (1.05, 0.55), dict(color=RED, fontsize=14)),
            (rf"$\tau_{{xy}} = {txy:.0f}$", (-0.2, 1.95), dict(color=BLUE, fontsize=14, ha="center")),
        ])
        arrow(ax1, (-2.4, -2.3), (-1.6, -2.3), INK, lw=1.4, ms=10)
        arrow(ax1, (-2.4, -2.3), (-2.4, -1.5), INK, lw=1.4, ms=10)
        ax1.text(-1.5, -2.35, r"$x$", va="center"); ax1.text(-2.45, -1.35, r"$y$", ha="center")
        ax2.axis("off")
        if step >= 2:
            mohr(ax2, sx, 0, txy, [
                (rf"$x\ ({sx:.0f},\ {txy:.0f}^{{\,\mathrm{{ccw}}}})$", (sx + 8, -txy - 12), dict(color=RED, fontsize=13, va="top")),
                (rf"$y\ (0,\ {txy:.0f}^{{\,\mathrm{{cw}}}})$", (8, txy + 10), dict(color=BLUE, fontsize=13)),
                (rf"$C = {C:.0f}$", (C, 12), dict(fontsize=13, ha="center")),
                (rf"$\sigma_1 = {s1:.0f}$", (s1 + 6, 10), dict(color=VIOLET, fontsize=13)),
                (rf"$\sigma_2 = {s2:.0f}$", (s2 - 6, 10), dict(color=VIOLET, fontsize=13, ha="right")),
                (rf"$R = {R:.0f}$", (C + 6, R + 6), dict(color=VIOLET, fontsize=13)),
            ], lim=(-110, 360, -190, 200))
            ax2.plot([s1, s2], [0, 0], "o", color=VIOLET, ms=7)
            ax2.add_patch(Arc((C, 0), 90, 90, theta1=-2 * phi, theta2=0, color=INK, lw=1.6))
            ax2.text(C + 52, -28, r"$2\phi_p$", fontsize=13)
        if step >= 3:
            element(ax3, s1, s2, 0.0, [
                (rf"$\sigma_1 = {s1:.0f}$", (1.3, 1.55), dict(color=RED, fontsize=14)),
                (rf"$\sigma_2 = {s2:.0f}$", (-2.5, 1.85), dict(color=RED, fontsize=14)),
                (rf"$\phi_p = {phi:.1f}^\circ$", (1.55, -0.75), dict(fontsize=14)),
            ], rot=phi)
            ax3.plot([0, 2.5], [0, 0], color=GRAY, ls="--", lw=1.2)
            ax3.add_patch(Arc((0, 0), 3.0, 3.0, theta1=0, theta2=phi, color=INK, lw=1.4))
        name = "l2-ex1-bolt-mohr.png" if step == 3 else None
        deck = f"l2-ex1-bolt-mohr-step{step}.png"
        if name:
            fig.savefig(HERE / name, dpi=200, bbox_inches="tight", facecolor="white")
        fig.savefig(ASSETS / deck, dpi=200, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        print("wrote", name or "", deck)


# ------------------------------------------- L2 Example 2: the layer plane
def layer_mohr():
    sx, phi = 5.0, 30.0
    p = math.radians(phi)
    sn = sx / 2 + sx / 2 * math.cos(2 * p)
    tn = -sx / 2 * math.sin(2 * p)          # Shigley sign: negative turns clockwise
    fig = plt.figure(figsize=(11, 4.2))
    ax1 = fig.add_axes([0.0, 0.05, 0.38, 0.9])
    ax2 = fig.add_axes([0.42, 0.0, 0.58, 1.0])
    ax1.set_xlim(-3.2, 3.2); ax1.set_ylim(-2.4, 2.4)
    ax1.set_aspect("equal"); ax1.axis("off")
    # a strip of the link, axis along x, with the layer plane tilted
    strip = Rectangle((-2.6, -0.9), 5.2, 1.8, fc="#fde7b0", ec=INK, lw=1.6)
    ax1.add_patch(strip)
    for k in range(-7, 8):
        x0 = 0.55 * k
        dx = 0.9 * math.tan(p)
        ln, = ax1.plot([x0 + dx, x0 - dx], [-0.9, 0.9], color="#d08a00", lw=1.0)
        ln.set_clip_path(strip)
    ax1.plot([math.tan(p) * 1.5, -math.tan(p) * 1.5], [-1.5, 1.5], color=VIOLET, lw=2.4)
    nvec = np.array([math.cos(p), math.sin(p)])
    arrow(ax1, (0.0, 0.0), tuple(1.2 * nvec), VIOLET, lw=2.0, ms=12)
    ax1.text(1.25 * nvec[0] + 0.05, 1.25 * nvec[1] + 0.05, r"$n$", color=VIOLET, fontsize=15)
    ax1.plot([0, 1.6], [0, 0], color=GRAY, ls="--", lw=1.2)
    ax1.add_patch(Arc((0, 0), 1.6, 1.6, theta1=0, theta2=phi, color=INK, lw=1.3))
    ax1.text(0.95, -0.42, r"$\phi = 30^\circ$", fontsize=13)
    arrow(ax1, (2.7, 0), (3.2, 0), RED)
    arrow(ax1, (-2.7, 0), (-3.2, 0), RED)
    ax1.text(2.75, 0.2, r"$\sigma_x$", color=RED, fontsize=14)
    mohr(ax2, sx, 0.0, 0.0, [
        (r"$x\ (5.0,\ 0)$", (sx + 0.1, -0.35), dict(color=RED, fontsize=13, va="top")),
        (r"$y\ (0,\ 0)$", (-0.1, -0.35), dict(color=BLUE, fontsize=13, va="top", ha="right")),
        (rf"$({sn:.2f},\ {abs(tn):.2f}^{{\,\mathrm{{cw}}}})$", (sn + 0.12, -tn + 0.12), dict(color=VIOLET, fontsize=13)),
    ], lim=(-1.6, 7.4, -3.2, 3.4))
    ax2.plot([sx / 2, sn], [0, -tn], color=VIOLET, lw=1.6)
    ax2.plot(sn, -tn, "o", color=VIOLET, ms=8)
    ax2.add_patch(Arc((sx / 2, 0), 1.4, 1.4, theta1=0, theta2=2 * phi, color=INK, lw=1.4))
    ax2.text(sx / 2 + 0.75, 0.25, r"$2\phi = 60^\circ$", fontsize=13)
    save(fig, "l2-ex2-layer-mohr.png", deck="l2-ex2-layer-mohr.png")


if __name__ == "__main__":
    net_section()
    bolt_mohr()
    layer_mohr()
