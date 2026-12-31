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
    for step in (3,):      # the page figure; the presentation draws its own frames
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
                (rf"$\sigma_A = {s1:.0f}$", (s1 + 6, 10), dict(color=VIOLET, fontsize=13)),
                (rf"$\sigma_B = {s2:.0f}$", (s2 - 6, 10), dict(color=VIOLET, fontsize=13, ha="right")),
                (rf"$R = {R:.0f}$", (C + 6, R + 6), dict(color=VIOLET, fontsize=13)),
            ], lim=(-110, 360, -190, 200))
            ax2.plot([s1, s2], [0, 0], "o", color=VIOLET, ms=7)
            ax2.add_patch(Arc((C, 0), 90, 90, theta1=-2 * phi, theta2=0, color=INK, lw=1.6))
            ax2.text(C + 52, -28, r"$2\phi_p$", fontsize=13)
        if step >= 3:
            element(ax3, s1, s2, 0.0, [
                (rf"$\sigma_A = {s1:.0f}$", (1.3, 1.55), dict(color=RED, fontsize=14)),
                (rf"$\sigma_B = {s2:.0f}$", (-2.5, 1.85), dict(color=RED, fontsize=14)),
                (rf"$\phi_p = {phi:.1f}^\circ$", (1.55, -0.75), dict(fontsize=14)),
            ], rot=phi)
            ax3.plot([0, 2.5], [0, 0], color=GRAY, ls="--", lw=1.2)
            ax3.add_patch(Arc((0, 0), 3.0, 3.0, theta1=0, theta2=phi, color=INK, lw=1.4))
        name = "l2-ex1-bolt-mohr.png"
        fig.savefig(HERE / name, dpi=200, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        print("wrote", name)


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


# ======================================== L2 presentation: deck build frames
# Each slide's frames share one canvas size (no tight crop), so a later frame
# lines up exactly over an earlier one in the deck.
def deck_save(fig, name):
    fig.savefig(ASSETS / name, dpi=200, facecolor="white")
    plt.close(fig)
    print("wrote", name)


def deck_axial():
    """Slide 3: a bar pulled through its centroid, then with the load offset
    e = h/6, where the far side just reaches zero and the near side doubles:
    sigma = (F/A)(1 + 12 e y / h^2)."""
    h, Lb, e, L0 = 2.0, 6.0, 2.0 / 6, 1.0
    for step in (1, 2):
        fig = plt.figure(figsize=(6.4, 3.0))
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(-2.7, 10.1); ax.set_ylim(-3.0, 3.0)
        ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Rectangle((0, -h / 2), Lb, h, fc="#e8edf3", ec=INK, lw=1.6))
        ax.plot([-0.4, Lb + 0.2], [0, 0], color=GRAY, lw=1.0, ls="--")
        ax.plot([4.3, 4.3], [0.02, 1.55], color=GRAY, lw=0.9)
        ax.text(4.3, 1.62, "centroid", ha="center", va="bottom", color=INK, fontsize=12)
        ax.annotate("", xy=(-2.3, -h / 2), xytext=(-2.3, h / 2),
                    arrowprops=dict(arrowstyle="<->", color=INK, lw=1.0))
        ax.text(-2.45, 0, r"$h$", ha="right", va="center", fontsize=14)
        y_load = 0.0 if step == 1 else e
        arrow(ax, (0, y_load), (-1.7, y_load), RED, lw=2.6, ms=18)
        ax.text(-1.0, y_load + 0.22, r"$F$", color=RED, fontsize=15, ha="center")
        ys = np.linspace(-0.9, 0.9, 9)
        if step == 1:
            lens = np.full_like(ys, L0)
        else:
            lens = L0 * (1 + 12 * e * ys / h ** 2)
            ax.plot([0, Lb], [e, e], color=RED, lw=1.0, ls=":")
            ax.plot([0.7, 1.1], [e, e], color=INK, lw=0.8)
            ax.annotate("", xy=(0.9, -0.55), xytext=(0.9, 0),
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0,
                                        shrinkA=0, shrinkB=0, mutation_scale=9))
            ax.annotate("", xy=(0.9, e), xytext=(0.9, e + 0.55),
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0,
                                        shrinkA=0, shrinkB=0, mutation_scale=9))
            ax.text(1.1, -0.42, r"$e = h/6$", va="center", fontsize=13)
        for y, L in zip(ys, lens):
            if L > 0.12:
                arrow(ax, (Lb, y), (Lb + L, y), VIOLET, lw=1.6, ms=10)
        top = L0 * (1 + 12 * (e if step == 2 else 0) * (h / 2) / h ** 2)
        bot = L0 * (1 - 12 * (e if step == 2 else 0) * (h / 2) / h ** 2)
        ax.plot([Lb + bot, Lb + top], [-h / 2, h / 2], color=VIOLET, lw=1.4)
        ax.plot([Lb, Lb], [-h / 2, h / 2], color=VIOLET, lw=1.4)
        if step == 1:
            ax.text(Lb + L0 + 0.2, 0, r"$F/A$", color=VIOLET, va="center", fontsize=15)
        else:
            ax.text(Lb + top + 0.15, h / 2, r"$2F/A$", color=VIOLET, va="center", fontsize=15)
            ax.text(Lb + 0.2, -h / 2 - 0.3, r"$0$", color=VIOLET, va="center", fontsize=15)
        deck_save(fig, f"l2-deck-axial-load-step{step}.png")


def deck_torsion():
    """Slide 4: tau = T r / J grows linearly from zero on the axis to its
    largest at the surface, r = d/2."""
    for step in (1, 2, 3):
        fig = plt.figure(figsize=(6.4, 3.4))
        a1 = fig.add_axes([0.0, 0.0, 0.5, 1.0])
        a2 = fig.add_axes([0.56, 0.12, 0.4, 0.76])
        a1.set_xlim(-2.3, 2.3); a1.set_ylim(-2.45, 2.45)
        a1.set_aspect("equal"); a1.axis("off")
        a1.add_patch(Circle((0, 0), 1.6, fc="#e8edf3", ec=INK, lw=1.8))
        a1.plot(0, 0, "o", color=INK, ms=3)
        a1.add_patch(Arc((0, 0), 4.1, 4.1, theta1=200, theta2=330, color=RED, lw=2.0))
        th = math.radians(330)
        tip = np.array([2.05 * math.cos(th), 2.05 * math.sin(th)])
        tangent = np.array([-math.sin(th), math.cos(th)])     # counterclockwise
        arrow(a1, tuple(tip - 0.3 * tangent), tuple(tip), RED, lw=2.0, ms=14)
        a1.text(0, -2.38, r"$T$", color=RED, ha="center", fontsize=16)
        arrow(a2, (0, 0), (1.18, 0), INK, lw=1.2, ms=10)
        arrow(a2, (0, 0), (0, 1.28), INK, lw=1.2, ms=10)
        a2.text(1.2, 0.02, r"$r$", ha="left", va="bottom", fontsize=15)
        a2.text(0.04, 1.28, r"$\tau$", ha="left", va="top", fontsize=15)
        a2.text(0, -0.06, r"$0$", ha="center", va="top", fontsize=13)
        a2.plot([1.0, 1.0], [-0.02, 0.02], color=INK, lw=1.2)
        a2.text(1.0, -0.06, r"$d/2$", ha="center", va="top", fontsize=13)
        a2.set_xlim(-0.32, 1.32); a2.set_ylim(-0.25, 1.32); a2.axis("off")
        if step >= 2:
            for k in range(1, 6):
                r = 1.6 * k / 5
                arrow(a1, (r, 0), (r, 0.16 + 0.9 * k / 5), BLUE, lw=1.8, ms=10)
            a1.plot([0, 1.6], [0, 0], color=INK, lw=1.0)
            a1.plot([0, 1.6], [0.16, 1.06], color=BLUE, lw=1.0, ls="--")
            a1.text(0.8, -0.2, r"$r$", ha="center", va="top", fontsize=14)
        if step >= 3:
            a2.plot([0, 1.0], [0, 1.0], color=BLUE, lw=2.4)
            a2.plot(1.0, 1.0, "o", color=BLUE, ms=7)
            a2.plot([0, 1.0], [1.0, 1.0], color=GRAY, lw=0.9, ls=":")
            a2.text(-0.04, 1.0, r"$\tau_{\max}$", ha="right", va="center", fontsize=13, color=BLUE)
        deck_save(fig, f"l2-deck-torsion-shear-step{step}.png")


def deck_pure_shear():
    """Slide 14: pure shear of 87 MPa on Mohr's circle, the element turned
    45 degrees, and the 45 degree helix on the bar."""
    tau = 87.0
    for step in (1, 2, 3, 4):
        fig = plt.figure(figsize=(6.4, 3.1))
        a1 = fig.add_axes([0.0, 0.0, 0.5, 1.0])
        a2 = fig.add_axes([0.52, 0.0, 0.48, 1.0])
        a1.axhline(0, color=INK, lw=1.2); a1.axvline(0, color=INK, lw=1.2)
        a1.add_patch(Circle((0, 0), tau, fill=False, ec=VIOLET, lw=2.4))
        a1.plot(0, -tau, "o", color=RED, ms=8); a1.plot(0, tau, "o", color=BLUE, ms=8)
        a1.text(6, -tau - 6, r"$x\ (0,\ 87^{\,\mathrm{ccw}})$", color=RED, va="top", fontsize=12)
        a1.text(6, tau + 6, r"$y\ (0,\ 87^{\,\mathrm{cw}})$", color=BLUE, va="bottom", fontsize=12)
        a1.text(128, -6, r"$\sigma$", va="top", ha="right", fontsize=14)
        a1.text(4, 128, r"$\tau^{\,\mathrm{cw}}$", va="top", fontsize=13)
        a1.text(4, -128, r"$\tau^{\,\mathrm{ccw}}$", va="bottom", fontsize=13)
        a1.set_xlim(-130, 130); a1.set_ylim(-132, 132)
        a1.set_aspect("equal"); a1.axis("off")
        a2.set_xlim(-2.6, 2.6); a2.set_ylim(-2.5, 2.5)
        a2.set_aspect("equal"); a2.axis("off")
        if step >= 2:
            a1.plot([tau, -tau], [0, 0], "o", color=VIOLET, ms=7)
            a1.text(tau + 4, 8, r"$\sigma_A$", color=VIOLET, fontsize=14)
            a1.text(-tau - 4, 8, r"$\sigma_B$", color=VIOLET, fontsize=14, ha="right")
            a1.add_patch(Arc((0, 0), 70, 70, theta1=-90, theta2=0, color=INK, lw=1.6))
            a1.text(28, -40, r"$2\phi_p$", fontsize=13)
        if step == 1 or step == 2:
            element(a2, 0.0, 0.0, tau, [
                (r"$\tau_{xy} = 87$", (0.3, 1.55), dict(color=BLUE, fontsize=13)),
            ], h=0.7)
            a2.plot([-2.4, 2.4], [0, 0], color=GRAY, lw=1.0, ls="--", zorder=0)
        if step == 3:
            element(a2, tau, -tau, 0.0, [
                (r"$\sigma_A = +87$", (0.75, 1.75), dict(color=RED, fontsize=13)),
                (r"$\sigma_B = -87$", (-2.55, 1.75), dict(color=RED, fontsize=13)),
            ], h=0.6, rot=45.0)
            a2.plot([-2.4, 2.4], [0, 0], color=GRAY, lw=1.0, ls="--", zorder=0)
            a2.add_patch(Arc((0, 0), 2.2, 2.2, theta1=0, theta2=45, color=INK, lw=1.3))
            a2.text(1.2, 0.3, r"$45^\circ$", fontsize=13)
        if step == 4:
            a2.add_patch(Rectangle((-2.2, -0.75), 4.4, 1.5, fc="#e8edf3", ec=INK, lw=1.6))
            from matplotlib.patches import Ellipse
            a2.add_patch(Ellipse((-2.2, 0), 0.36, 1.5, fc="#d5dce5", ec=INK, lw=1.4))
            a2.add_patch(Ellipse((2.2, 0), 0.36, 1.5, fill=False, ec=INK, lw=1.4))
            for x0 in (-1.4, 0.0, 1.4):
                a2.plot([x0 - 0.55, x0 + 0.55], [0.55, -0.55], color=INK, lw=2.4)
            arrow(a2, (0.1, 0.1), (0.85, 0.85), VIOLET, lw=2.2, ms=13)
            arrow(a2, (-0.1, -0.1), (-0.85, -0.85), VIOLET, lw=2.2, ms=13)
            a2.text(0.9, 0.95, r"$\sigma_1$", color=VIOLET, fontsize=14)
            a2.plot([0.0, 1.05], [0.0, 0.0], color=GRAY, lw=1.0, ls="--")
            a2.add_patch(Arc((0, 0), 1.2, 1.2, theta1=0, theta2=45, color=INK, lw=1.2))
            a2.text(0.66, 0.08, r"$45^\circ$", fontsize=12)
            arrow(a2, (-2.45, -1.55), (-1.65, -1.55), INK, lw=1.4, ms=10)
            a2.text(-1.55, -1.55, r"$x$ (axis)", va="center", fontsize=12)
        deck_save(fig, f"l2-deck-pure-shear-step{step}.png")


BOLT_LIM = (-100, 400, -205, 205)


def bolt_state():
    F, T, d = 30000.0, 35000.0, 12.0
    sx = F / (math.pi * d ** 2 / 4)
    txy = 16 * T / (math.pi * d ** 3)
    C, R = sx / 2, math.hypot(sx / 2, txy)
    phi = 0.5 * math.degrees(math.atan2(2 * txy, sx))
    return sx, txy, C, R, phi


def mohr_axes(ax, lim):
    ax.axhline(0, color=INK, lw=1.2)
    ax.axvline(0, color=INK, lw=1.2)
    ax.text(lim[1], -0.03 * (lim[3] - lim[2]), r"$\sigma$ (MPa)", ha="right", va="top")
    ax.text(0.02 * (lim[1] - lim[0]), lim[3], r"$\tau^{\,\mathrm{cw}}$", va="top")
    ax.text(0.02 * (lim[1] - lim[0]), lim[2], r"$\tau^{\,\mathrm{ccw}}$", va="bottom")
    ax.set_xlim(lim[0], lim[1]); ax.set_ylim(lim[2], lim[3])
    ax.set_aspect("equal"); ax.axis("off")


def bolt_element(ax, sx, txy):
    ax.set_xlim(-2.6, 3.6); ax.set_ylim(-2.7, 2.7)
    ax.set_aspect("equal"); ax.axis("off")
    element(ax, sx, 0, txy, [
        (rf"$\sigma_x = {sx:.0f}$", (1.25, 0.3), dict(color=RED, fontsize=12, va="bottom")),
        (rf"$\tau_{{xy}} = {txy:.0f}$", (0.0, 1.85), dict(color=BLUE, fontsize=12, ha="center")),
    ])
    arrow(ax, (-2.4, -2.3), (-1.6, -2.3), INK, lw=1.4, ms=10)
    arrow(ax, (-2.4, -2.3), (-2.4, -1.5), INK, lw=1.4, ms=10)
    ax.text(-1.5, -2.35, r"$x$", va="center"); ax.text(-2.45, -1.35, r"$y$", ha="center")


def deck_bolt_circle():
    """Slide 10: Mohr's circle for the bolt shank built one step at a time."""
    sx, txy, C, R, phi = bolt_state()
    s1, s2 = C + R, C - R
    for step in (1, 2, 3, 4):
        fig = plt.figure(figsize=(7.2, 5.0))
        a1 = fig.add_axes([0.0, 0.28, 0.3, 0.44])
        a2 = fig.add_axes([0.3, 0.0, 0.7, 1.0])
        bolt_element(a1, sx, txy)
        mohr_axes(a2, BOLT_LIM)
        a2.plot(sx, -txy, "o", color=RED, ms=9)
        a2.text(sx + 8, -txy - 8, rf"$x\ ({sx:.0f},\ {txy:.0f}^{{\,\mathrm{{ccw}}}})$", color=RED, fontsize=13, va="top")
        if step >= 2:
            a2.plot(0, txy, "o", color=BLUE, ms=9)
            a2.text(8, txy + 10, rf"$y\ (0,\ {txy:.0f}^{{\,\mathrm{{cw}}}})$", color=BLUE, fontsize=13)
            a2.plot([sx, 0], [-txy, txy], color=GRAY, lw=1.3)
            a2.plot(C, 0, "o", color=INK, ms=6)
            a2.text(C + 6, 10, rf"$C = {C:.0f}$", fontsize=13)
        if step >= 3:
            a2.add_patch(Circle((C, 0), R, fill=False, ec=VIOLET, lw=2.4))
            a2.plot([C, C], [0, R], color=VIOLET, lw=1.0, ls=":")
            a2.text(C + 8, R * 0.55, rf"$R = {R:.0f}$", color=VIOLET, fontsize=13)
        if step >= 4:
            a2.plot([s1, s2], [0, 0], "o", color=VIOLET, ms=8)
            a2.text(s1 + 5, 10, rf"$\sigma_A = {s1:.0f}$", color=VIOLET, fontsize=13)
            a2.text(s2 - 5, 10, rf"$\sigma_B = {s2:.0f}$", color=VIOLET, fontsize=13, ha="right")
            a2.plot(C, R, "o", color=VIOLET, ms=7)
            a2.text(C, R + 9, rf"$\tau = R = {R:.0f}$", color=VIOLET, fontsize=13, ha="center")
        deck_save(fig, f"l2-deck-bolt-circle-step{step}.png")


def deck_bolt_angle():
    """Slide 11: 2 phi_p on the circle, phi_p on the part."""
    sx, txy, C, R, phi = bolt_state()
    s1, s2 = C + R, C - R
    for step in (1, 2):
        fig = plt.figure(figsize=(7.2, 5.0))
        a2 = fig.add_axes([0.0, 0.0, 0.62, 1.0])
        a1 = fig.add_axes([0.63, 0.52, 0.37, 0.46])
        a3 = fig.add_axes([0.63, 0.02, 0.37, 0.46])
        mohr_axes(a2, (-150, 400, -205, 205))
        a2.add_patch(Circle((C, 0), R, fill=False, ec=VIOLET, lw=2.4))
        a2.plot(sx, -txy, "o", color=RED, ms=9)
        a2.text(sx - 6, -txy - 14, r"$x$", color=RED, fontsize=14, va="top", ha="center")
        a2.plot(0, txy, "o", color=BLUE, ms=9)
        a2.text(8, txy + 10, r"$y$", color=BLUE, fontsize=14)
        a2.plot([sx, 0], [-txy, txy], color=GRAY, lw=1.3)
        a2.plot([C, s1], [0, 0], color=VIOLET, lw=1.3)
        a2.plot([s1, s2], [0, 0], "o", color=VIOLET, ms=8)
        a2.text(s1 + 5, 10, rf"$\sigma_A = {s1:.0f}$", color=VIOLET, fontsize=13)
        a2.text(s2 - 5, 10, rf"$\sigma_B = {s2:.0f}$", color=VIOLET, fontsize=13, ha="right")
        a2.add_patch(Arc((C, 0), 110, 110, theta1=-2 * phi, theta2=0, color=INK, lw=1.8))
        a2.text(C + 62, -34, rf"$2\phi_p = {2 * phi:.1f}^\circ$", fontsize=13)
        bolt_element(a1, sx, txy)
        a3.set_xlim(-2.6, 3.6); a3.set_ylim(-2.7, 2.7)
        a3.set_aspect("equal"); a3.axis("off")
        if step == 2:
            element(a3, s1, s2, 0.0, [
                (rf"$\sigma_A = {s1:.0f}$", (1.6, 1.0), dict(color=RED, fontsize=12)),
                (rf"$\sigma_B = {s2:.0f}$", (-2.55, 2.1), dict(color=RED, fontsize=12)),
                (rf"$\phi_p = {phi:.1f}^\circ$", (1.3, -0.75), dict(fontsize=12)),
            ], rot=phi)
            a3.plot([0, 2.5], [0, 0], color=GRAY, ls="--", lw=1.2)
            a3.add_patch(Arc((0, 0), 3.0, 3.0, theta1=0, theta2=phi, color=INK, lw=1.4))
        deck_save(fig, f"l2-deck-bolt-angle-step{step}.png")


def deck_slider_background(name, sx, sy, txy):
    """Background for the turn-the-element widget. Pixel layout must match the
    widget's script: viewBox 1000 x 460, element center (190, 235), sigma = 0
    at (650, 230), 2 px per MPa, screen y down, clockwise shear up."""
    fig = plt.figure(figsize=(10, 4.6))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1000); ax.set_ylim(460, 0); ax.axis("off")
    MX, MY, MS = 650, 230, 2.0
    ax.plot([15, 365], [235, 235], color="#b9b6d3", lw=1.6, ls=(0, (6, 5)))
    arrow(ax, (428, MY), (945, MY), INK, lw=1.4, ms=12)
    ax.plot([MX, MX], [12, 445], color=INK, lw=1.4)
    ax.text(848, 252, r"$\sigma$ (MPa)", va="top", fontsize=17)
    ax.text(MX - 8, 14, r"$\tau^{\,\mathrm{cw}}$", ha="right", va="top", fontsize=17)
    ax.text(MX - 8, 444, r"$\tau^{\,\mathrm{ccw}}$", ha="right", va="bottom", fontsize=17)
    C = (sx + sy) / 2
    R = math.hypot((sx - sy) / 2, txy)
    ax.add_patch(Circle((MX + MS * C, MY), MS * R, fill=False, ec="#b9a9d6", lw=2.0))
    xp = (MX + MS * sx, MY + MS * txy)
    yp = (MX + MS * sy, MY - MS * txy)
    ax.plot(*xp, "o", color=RED, ms=7)
    ax.plot(*yp, "o", color=BLUE, ms=7)
    ax.text(xp[0] - 14, xp[1] - 8, r"$x$", color=RED, fontsize=19, ha="right", va="bottom")
    ax.text(yp[0] + 12, yp[1] + 8, r"$y$", color=BLUE, fontsize=19, va="top")
    arrow(ax, (32, 429), (86, 429), INK, lw=1.4, ms=11)
    arrow(ax, (30, 431), (30, 375), INK, lw=1.4, ms=11)
    ax.text(96, 429, r"$x$", va="center", fontsize=18)
    ax.text(30, 365, r"$y$", ha="center", va="bottom", fontsize=18)
    fig.savefig(ASSETS / name, dpi=200, facecolor="white")
    plt.close(fig)
    print("wrote", name)


def deck_wheel():
    """Slide 6, the half shaft's answer: the front wheel on the road. Step 1
    is the road's normal force F_n; step 2 adds the friction force fF_n at the
    traction limit; step 3 adds the half shaft's torque T, which balances
    fN's moment about the axle. The three frames share one canvas, in
    pixels with y down. N and fN come from the slide's inputs: a 1500 kg
    car, 60 percent of its weight on the two front tires, f = 0.9."""
    m_car, front, g, f = 1500.0, 0.6, 9.81, 0.9
    N = front * m_car * g / 2                  # N, one front tire
    fN = f * N
    fill, gray, rust, teal = "#e8ecf3", "#8a8a8a", "#b0533a", "#156082"
    ink = "#0e2841"
    cx, cy, rw, y_road = 516.0, 368.0, 210.0, 578.5

    def zarrow(ax, p, q, color, lw, ms):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms,
                                     color=color, lw=lw, shrinkA=0, shrinkB=0,
                                     zorder=5))

    def frame(step):
        fig = plt.figure(figsize=(864 / 200, 768 / 200), dpi=200)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, 864)
        ax.set_ylim(768, 0)
        ax.axis("off")
        ax.plot([30, 830], [y_road, y_road], color=gray, lw=1.6, zorder=1)
        ax.add_patch(Circle((cx, cy), rw, fc=fill, ec=ink, lw=1.7, zorder=2))
        ax.add_patch(Circle((cx, cy), 21, fc="white", ec=ink, lw=1.6,
                            zorder=3))
        th = math.radians(-40)
        zarrow(ax, (cx + 24 * math.cos(th), cy - 24 * math.sin(th)),
              (cx + rw * math.cos(th), cy - rw * math.sin(th)), gray, lw=1.0,
              ms=11)
        ax.text(632, 425, r"$r_w$", ha="center", va="center", fontsize=15,
                color=ink)
        zarrow(ax, (820, 40), (695, 40), gray, lw=1.2, ms=11)
        ax.text(820, 95, "car moving left", ha="right", va="center",
                fontsize=12.5, color=gray)
        zarrow(ax, (cx, 760), (cx, y_road + 16), teal, lw=2.2, ms=16)
        ax.text(535, 708, rf"$F_n = {N / 1000:.2f}$ kN", ha="left",
                va="center", fontsize=15, color=teal)
        if step >= 2:
            zarrow(ax, (cx, y_road), (245, y_road), rust, lw=2.2, ms=16)
            ax.text(45, 643, rf"$fF_n = {fN / 1000:.2f}$ kN", ha="left",
                    va="center", fontsize=15, color=rust)
        if step >= 3:
            # counterclockwise, over the top: the drive torque on the wheel
            a = np.radians(np.linspace(20, 225, 80))
            xs, ys = cx + 85 * np.cos(a), cy - 85 * np.sin(a)
            ax.plot(xs[:-5], ys[:-5], color=VIOLET, lw=2.2, zorder=4)
            zarrow(ax, (xs[-6], ys[-6]), (xs[-1], ys[-1]), VIOLET, lw=2.2,
                  ms=16)
            ax.text(403, 255, r"$T$", ha="center", va="center", fontsize=17,
                    color=VIOLET)
        deck_save(fig, f"l2-deck-wheel-step{step}.png")

    for step in (1, 2, 3):
        frame(step)
    return round(N / 1000, 2), round(fN / 1000, 2)


if __name__ == "__main__":
    net_section()
    bolt_mohr()
    layer_mohr()
    deck_axial()
    deck_torsion()
    deck_pure_shear()
    deck_bolt_circle()
    deck_bolt_angle()
    deck_slider_background("l2-deck-slider-mixed.png", -60.0, 0.0, -40.0)
    print("wheel N and fN (kN):", deck_wheel())
