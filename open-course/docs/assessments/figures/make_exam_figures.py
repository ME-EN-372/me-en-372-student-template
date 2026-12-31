#!/usr/bin/env python3
"""Draw the figures for the practice exams and their keys.

Run from anywhere:  python3 make_exam_figures.py
Writes PNG files beside this script. The numbers drawn here are the ones
stated in the practice exams; docs/assessments/checks/check_exams.py
recomputes every result. Labels are symbols and values only, never sentences.

Style: black for geometry, gray for dimensions, blue for applied loads, red
for reactions and results.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle, Arc

OUT = Path(__file__).resolve().parent
INK, DIM, LOAD, REACT, FILL = "#111827", "#6b7280", "#1d4ed8", "#b91c1c", "#e5e7eb"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans",
                     "mathtext.default": "regular", "savefig.dpi": 200,
                     "savefig.bbox": "tight", "savefig.facecolor": "white"})


def arrow(ax, tail, tip, color=LOAD, lw=2.0, ms=14, style="-|>"):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle=style, mutation_scale=ms,
                                 lw=lw, color=color, shrinkA=0, shrinkB=0, zorder=6))


def dim_h(ax, x0, x1, y, text, ext=None):
    if ext is not None:
        for x in (x0, x1):
            ax.plot([x, x], [ext, y], color=DIM, lw=0.8)
    arrow(ax, (x0, y), (x1, y), color=DIM, lw=1.0, ms=9, style="<|-|>")
    ax.text((x0 + x1) / 2, y - 0.03, text, ha="center", va="top", color=INK, fontsize=10)


def dim_v(ax, y0, y1, x, text, ext=None, side="right"):
    if ext is not None:
        for y in (y0, y1):
            ax.plot([ext, x], [y, y], color=DIM, lw=0.8)
    arrow(ax, (x, y0), (x, y1), color=DIM, lw=1.0, ms=9, style="<|-|>")
    off = 0.03 if side == "right" else -0.03
    ax.text(x + off, (y0 + y1) / 2, text, ha="left" if side == "right" else "right",
            va="center", color=INK, fontsize=10)


def hatch(ax, x0, x1, y, n=6):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.3)
    s = (x1 - x0) / n
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - 0.8 * s], [y, y - 0.8 * s], color=INK, lw=0.7)


def pin(ax, x, y, h):
    ax.add_patch(Polygon([(x, y), (x - 0.7 * h, y - h), (x + 0.7 * h, y - h)],
                         fc="white", ec=INK, lw=1.3, zorder=4))
    hatch(ax, x - 1.1 * h, x + 1.1 * h, y - h, n=5)


def roller(ax, x, y, h):
    ax.add_patch(Polygon([(x, y), (x - 0.6 * h, y - 0.75 * h), (x + 0.6 * h, y - 0.75 * h)],
                         fc="white", ec=INK, lw=1.3, zorder=4))
    r = 0.12 * h
    for dx in (-0.3 * h, 0.3 * h):
        ax.add_patch(Circle((x + dx, y - 0.75 * h - r), r, fc="white", ec=INK, lw=1.1, zorder=4))
    hatch(ax, x - h, x + h, y - 0.75 * h - 2 * r, n=5)


def wall(ax, x, y0, y1, n=7):
    ax.plot([x, x], [y0, y1], color=INK, lw=1.6)
    s = (y1 - y0) / n
    for i in range(n):
        y = y0 + s * (i + 1)
        ax.plot([x, x - 0.8 * s], [y, y - 0.8 * s], color=INK, lw=0.7)


def udl(ax, x0, x1, y, h, label, n=11):
    ax.plot([x0, x1], [y + h, y + h], color=LOAD, lw=1.4)
    for x in np.linspace(x0, x1, n):
        arrow(ax, (x, y + h), (x, y), lw=1.3, ms=9)
    ax.text((x0 + x1) / 2, y + h + 0.03, label, ha="center", va="bottom", color=LOAD)


def clean(ax):
    ax.set_aspect("equal")
    ax.axis("off")


def save(fig, name):
    fig.savefig(OUT / name)
    plt.close(fig)
    print("wrote", name)


# ------------------------------------------------------------ Exam 1, B1
def e1_b1():
    fig, ax = plt.subplots(figsize=(7.0, 2.4))
    L, xB, t = 2.0, 1.5, 0.05
    ax.add_patch(Rectangle((0, 0), L, t, fc=FILL, ec=INK, lw=1.3, zorder=3))
    pin(ax, 0, 0, 0.13)
    roller(ax, xB, 0, 0.13)
    udl(ax, 0, L, t, 0.22, r"$q = -0.9$ kN/m (downward)", n=17)
    for x, s in ((0, "A"), (xB, "B"), (L, "C")):
        ax.text(x, -0.30, s, ha="center", va="top", fontsize=12)
    dim_h(ax, 0, xB, -0.46, "1.5 m")
    dim_h(ax, xB, L, -0.46, "0.5 m")
    ax.set_xlim(-0.25, 2.25)
    ax.set_ylim(-0.62, 0.42)
    clean(ax)
    save(fig, "e1-b1-roof-rail.png")


# ------------------------------------------------------------ Exam 1, B2
def element(ax, cx, cy, s, labels, sx_sign=1, sy_sign=-1, tau_sign=-1, alen=0.5):
    h = s / 2
    ax.add_patch(Rectangle((cx - h, cy - h), s, s, fc=FILL, ec=INK, lw=1.3, zorder=3))
    g = 0.24 * s
    L = alen * s
    # normal stresses: tension points out of the face
    for d in (1, -1):
        if sx_sign > 0:
            arrow(ax, (cx + d * (h + g), cy), (cx + d * (h + g + L), cy), color=LOAD)
        else:
            arrow(ax, (cx + d * (h + g + L), cy), (cx + d * (h + g), cy), color=LOAD)
        if sy_sign > 0:
            arrow(ax, (cx, cy + d * (h + g)), (cx, cy + d * (h + g + L)), color=LOAD)
        else:
            arrow(ax, (cx, cy + d * (h + g + L)), (cx, cy + d * (h + g)), color=LOAD)
    ax.text(cx + h + g + L + 0.04 * s, cy, labels[0], va="center", ha="left", color=LOAD)
    ax.text(cx, cy + h + g + L + 0.04 * s, labels[1], va="bottom", ha="center", color=LOAD)
    # shear: on the +x face the arrow points in sign(tau) * y
    e = 0.08 * s
    sgn = 1 if tau_sign > 0 else -1
    arrow(ax, (cx + h + e, cy - sgn * 0.3 * s), (cx + h + e, cy + sgn * 0.3 * s), color=LOAD, lw=1.6)
    arrow(ax, (cx - h - e, cy + sgn * 0.3 * s), (cx - h - e, cy - sgn * 0.3 * s), color=LOAD, lw=1.6)
    arrow(ax, (cx - sgn * 0.3 * s, cy + h + e), (cx + sgn * 0.3 * s, cy + h + e), color=LOAD, lw=1.6)
    arrow(ax, (cx + sgn * 0.3 * s, cy - h - e), (cx - sgn * 0.3 * s, cy - h - e), color=LOAD, lw=1.6)
    ax.text(cx + h + e + 0.05 * s, cy - 0.32 * s, labels[2], va="top", ha="left", color=LOAD)


def e1_b2():
    fig, ax = plt.subplots(figsize=(5.2, 4.6))
    s = 1.0
    element(ax, 0, 0, s, [r"$\sigma_x = 70$ MPa", r"$\sigma_y = -10$ MPa", r"$\tau_{xy} = -30$ MPa"],
            sx_sign=1, sy_sign=-1, tau_sign=-1)
    # weld line at 30 degrees through the center
    th = np.radians(30)
    r = 0.62
    ax.plot([-r * np.cos(th), r * np.cos(th)], [-r * np.sin(th), r * np.sin(th)],
            color=REACT, lw=3.0, zorder=5)
    ax.text(-r * np.cos(th) - 0.03, -r * np.sin(th) - 0.03, "weld line", color=REACT,
            ha="right", va="top", fontsize=10)
    ax.plot([0, 0.45], [0, 0], color=DIM, lw=0.9, ls="--", zorder=5)
    ax.add_patch(Arc((0, 0), 0.6, 0.6, theta1=0, theta2=30, color=INK, lw=1.0, zorder=5))
    ax.text(0.33, 0.07, r"$30°$", fontsize=10, zorder=7)
    # axes
    arrow(ax, (-1.55, -1.25), (-1.05, -1.25), color=INK, lw=1.2, ms=10)
    arrow(ax, (-1.55, -1.25), (-1.55, -0.75), color=INK, lw=1.2, ms=10)
    ax.text(-1.0, -1.25, "x", va="center")
    ax.text(-1.55, -0.70, "y", ha="center", va="bottom")
    ax.set_xlim(-1.75, 1.95)
    ax.set_ylim(-1.45, 1.45)
    clean(ax)
    save(fig, "e1-b2-weld-element.png")


# ------------------------------------------------------------ Exam 1, B3
def e1_b3():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.2, 2.8), gridspec_kw={"width_ratios": [3, 1.3]})
    L, h = 0.75, 0.06
    wall(a1, 0, -0.12, 0.18)
    a1.add_patch(Rectangle((0, 0), L, h, fc=FILL, ec=INK, lw=1.3))
    arrow(a1, (L - 0.01, h + 0.22), (L - 0.01, h), color=LOAD)
    a1.text(L - 0.01, h + 0.23, "300 N", ha="center", va="bottom", color=LOAD)
    dim_h(a1, 0, L, -0.08, "750 mm")
    a1.text(0.03, h / 2, "base", va="center", fontsize=9)
    a1.set_xlim(-0.08, 0.86)
    a1.set_ylim(-0.17, 0.36)
    clean(a1)
    # cross section, mm
    b, hh, t = 40, 60, 3
    a2.add_patch(Rectangle((-b / 2, -hh / 2), b, hh, fc=FILL, ec=INK, lw=1.3))
    a2.add_patch(Rectangle((-b / 2 + t, -hh / 2 + t), b - 2 * t, hh - 2 * t, fc="white", ec=INK, lw=1.0))
    arrow(a2, (-b / 2, -hh / 2 - 7), (b / 2, -hh / 2 - 7), color=DIM, lw=1.0, ms=9, style="<|-|>")
    a2.text(0, -hh / 2 - 9, "40 mm", ha="center", va="top", fontsize=10)
    arrow(a2, (b / 2 + 6, -hh / 2), (b / 2 + 6, hh / 2), color=DIM, lw=1.0, ms=9, style="<|-|>")
    a2.text(b / 2 + 8, 0, "60 mm", ha="left", va="center", fontsize=10)
    a2.annotate("wall 3 mm", xy=(-b / 2 + 1.5, 0), xytext=(-b / 2 - 8, 0), ha="right", va="center",
                fontsize=10, arrowprops=dict(arrowstyle="-", color=DIM, lw=0.8))
    a2.set_xlim(-75, 45)
    a2.set_ylim(-48, 40)
    clean(a2)
    save(fig, "e1-b3-robot-arm.png")


# ------------------------------------------------------------ Exam 1, B4
def e1_b4():
    fig, ax = plt.subplots(figsize=(7.0, 2.4))
    L, t = 1.2, 0.035
    ax.add_patch(Rectangle((0, 0), L, t, fc=FILL, ec=INK, lw=1.3, zorder=3))
    pin(ax, 0, 0, 0.09)
    roller(ax, L, 0, 0.09)
    udl(ax, 0, L, t, 0.10, "", n=13)
    ax.text(0.25, t + 0.12, "rail weight 20 N/m", ha="center", va="bottom", color=LOAD, fontsize=10)
    ax.add_patch(Rectangle((L / 2 - 0.06, t + 0.10), 0.12, 0.06, fc="white", ec=LOAD, lw=1.2, zorder=5))
    arrow(ax, (L / 2, t + 0.32), (L / 2, t + 0.16))
    ax.text(L / 2, t + 0.33, "50 N", ha="center", va="bottom", color=LOAD)
    dim_h(ax, 0, L / 2, -0.20, "600 mm")
    dim_h(ax, L / 2, L, -0.20, "600 mm")
    ax.set_xlim(-0.15, 1.35)
    ax.set_ylim(-0.33, 0.45)
    clean(ax)
    save(fig, "e1-b4-camera-slider.png")


# ------------------------------------------------------------ Exam 1, B5
def torque_vec(ax, x0, x1, y, label, color=LOAD, dy=0.05):
    """A torque drawn as a double-headed vector (right-hand rule) from x0 to x1."""
    arrow(ax, (x0, y), (x1, y), color=color, lw=1.8, ms=13)
    x2 = x1 - 0.22 * (x1 - x0)
    arrow(ax, (x0, y), (x2, y), color=color, lw=1.8, ms=13)
    ax.text((x0 + x1) / 2, y + dy, label, ha="center", va="bottom", color=color)


def e1_b5():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.2, 2.4), gridspec_kw={"width_ratios": [3, 1.1]})
    L, d = 1.5, 0.06
    a1.add_patch(Rectangle((0, -d / 2), L, d, fc=FILL, ec=INK, lw=1.3))
    torque_vec(a1, 0.0, -0.35, 0.0, "250 N m")
    torque_vec(a1, L, L + 0.35, 0.0, "250 N m")
    dim_h(a1, 0, L, -0.12, "1.5 m", ext=-d / 2)
    a1.set_xlim(-0.45, 1.95)
    a1.set_ylim(-0.25, 0.2)
    clean(a1)
    a2.add_patch(Circle((0, 0), 15, fc=FILL, ec=INK, lw=1.3))
    a2.add_patch(Circle((0, 0), 12, fc="white", ec=INK, lw=1.0))
    a2.plot([-15, 15], [0, 0], color=DIM, lw=0.6, ls="--")
    a2.text(0, -18, r"$d_o$ = 30 mm, $d_i$ = 24 mm", ha="center", va="top", fontsize=10)
    a2.set_xlim(-24, 24)
    a2.set_ylim(-26, 18)
    clean(a2)
    save(fig, "e1-b5-hollow-shaft.png")


# ------------------------------------------------------------ Exam 1 key, B1
def e1_key_b1():
    q, L, xB = -0.9, 2.0, 1.5
    W = -q * L
    RB = W * (L / 2) / xB
    RA = W - RB
    x = np.linspace(0, L, 2001)
    V = RA + q * x + np.where(x >= xB, RB, 0.0)
    M = RA * x + q * x ** 2 / 2 + np.where(x >= xB, RB * (x - xB), 0.0)
    fig, (a0, a1, a2) = plt.subplots(3, 1, figsize=(6.8, 6.0), sharex=True,
                                     gridspec_kw={"height_ratios": [0.8, 1, 1]})
    a0.add_patch(Rectangle((0, 0), L, 0.05, fc=FILL, ec=INK, lw=1.2))
    for xx in np.linspace(0, L, 17):
        arrow(a0, (xx, 0.25), (xx, 0.05), lw=1.0, ms=7)
    arrow(a0, (0, -0.30), (0, -0.02), color=REACT)
    arrow(a0, (xB, -0.30), (xB, -0.02), color=REACT)
    a0.text(0.03, -0.25, r"$R_A$ = 0.60 kN", color=REACT, fontsize=10)
    a0.text(xB + 0.03, -0.25, r"$R_B$ = 1.20 kN", color=REACT, fontsize=10)
    a0.text(L / 2, 0.28, "0.9 kN/m", color=LOAD, ha="center", va="bottom", fontsize=10)
    a0.set_ylim(-0.38, 0.45)
    a0.axis("off")
    a1.fill_between(x, V, color="#93c5fd", alpha=0.6)
    a1.plot(x, V, color=INK, lw=1.4)
    a1.axhline(0, color=INK, lw=0.8)
    a1.set_ylabel("V (kN)")
    for xx, vv, s, va in ((0, RA, "0.60", "bottom"), (xB, RA + q * xB, "-0.75", "top"),
                          (xB, RA + q * xB + RB, "0.45", "bottom"), (2 / 3, 0, "0 at 0.667 m", "bottom")):
        a1.text(xx + 0.02, vv, s, fontsize=9, va=va)
    a2.fill_between(x, M * 1000, color="#fca5a5", alpha=0.6)
    a2.plot(x, M * 1000, color=INK, lw=1.4)
    a2.axhline(0, color=INK, lw=0.8)
    a2.set_ylabel("M (N m)")
    a2.set_xlabel("x (m)")
    a2.text(2 / 3, 205, "200 at 0.667 m", ha="center", va="bottom", fontsize=9)
    a2.text(xB, -125, "-112.5 at B", ha="center", va="top", fontsize=9)
    a2.set_ylim(-170, 260)
    for a in (a1, a2):
        a.grid(alpha=0.3)
    save(fig, "e1-key-b1-vm.png")


# ------------------------------------------------------------ Exam 2 helpers
WHITE = dict(fc="white", ec="none", pad=1.0)


def curl(ax, x, y, h, label, at, color=LOAD):
    """A bending moment drawn as a curved arrow beside a cut at x, its label centered at `at`."""
    ax.add_patch(FancyArrowPatch((x, y + h), (x, y - h), connectionstyle="arc3,rad=0.55",
                                 arrowstyle="-|>", mutation_scale=13, lw=1.8, color=color, zorder=6))
    ax.text(at[0], at[1], label, ha="center", va="bottom", color=color)


def dim_label_v(ax, y0, y1, x, text):
    """Vertical dimension with its label on a white patch beside the arrow."""
    arrow(ax, (x, y0), (x, y1), color=DIM, lw=1.0, ms=9, style="<|-|>")
    ax.text(x + 1.0, (y0 + y1) / 2, text, ha="left", va="center", color=INK, fontsize=10,
            bbox=WHITE, zorder=7)


def stepped_shaft(ax, d, D, r, xl, xr):
    """Side view of a shaft stepping from diameter d (left) to D (right) at x = 0, fillet radius r."""
    a, A = d / 2, D / 2
    phi = np.linspace(0, np.pi / 2, 20)
    for s in (1, -1):
        ax.plot([xl, -r], [s * a, s * a], color=INK, lw=1.5)
        ax.plot(-r + r * np.sin(phi), s * (a + r - r * np.cos(phi)), color=INK, lw=1.5)
        ax.plot([0, 0], [s * (a + r), s * A], color=INK, lw=1.5)
        ax.plot([0, xr], [s * A, s * A], color=INK, lw=1.5)
    ax.add_patch(Polygon([(xl, -a), (-r, -a), (0, -a - r), (0, -A), (xr, -A), (xr, A), (0, A),
                          (0, a + r), (-r, a), (xl, a)], fc=FILL, ec="none", zorder=1))
    ax.plot([xl, xl], [-a, a], color=INK, lw=1.0, ls=(0, (4, 3)))
    ax.plot([xr, xr], [-A, A], color=INK, lw=1.0, ls=(0, (4, 3)))
    ax.plot([xl - 4, xr + 4], [0, 0], color=DIM, lw=0.8, ls=(0, (8, 3, 2, 3)))


# ------------------------------------------------------------ Exam 2, B1
def e2_b1():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.6, 4.2), gridspec_kw={"width_ratios": [1.15, 1]})
    # front view: the viewer faces the panel, and the wind blows away from the viewer
    a1.add_patch(Rectangle((-0.04, 0), 0.08, 2.2, fc=FILL, ec=INK, lw=1.3, zorder=3))
    a1.add_patch(Rectangle((0.04, 2.13), 0.30, 0.05, fc=FILL, ec=INK, lw=1.1, zorder=3))
    a1.add_patch(Rectangle((0.30, 1.78), 0.60, 0.44, fc="white", ec=INK, lw=1.5, zorder=4))
    for xc in (0.45, 0.60, 0.75):  # the panel's cells
        a1.plot([xc, xc], [1.78, 2.22], color=INK, lw=0.5, zorder=5)
    a1.plot([0.30, 0.90], [2.0, 2.0], color=INK, lw=0.5, zorder=5)
    hatch(a1, -0.30, 0.30, 0.0, n=6)
    a1.add_patch(Circle((0.6, 2.0), 0.05, fc="white", ec=LOAD, lw=1.8, zorder=6))
    a1.plot([0.565, 0.635], [1.965, 2.035], color=LOAD, lw=1.6, zorder=7)
    a1.plot([0.565, 0.635], [2.035, 1.965], color=LOAD, lw=1.6, zorder=7)
    a1.text(0.95, 2.0, "1.5 kN,\ninto the page", ha="left", va="center", color=LOAD, fontsize=10)
    dim_v(a1, 0.0, 2.0, -0.42, "2.0 m", side="left")
    a1.plot([-0.46, 0.55], [2.0, 2.0], color=DIM, lw=0.7, ls=":")
    dim_h(a1, 0.0, 0.6, 2.52, "", ext=2.25)
    a1.text(0.3, 2.56, "0.6 m", ha="center", va="bottom", fontsize=10)
    a1.text(0.0, -0.22, "base, welded", ha="center", va="top", fontsize=10)
    a1.set_title("front view", fontsize=11)
    a1.set_xlim(-0.75, 1.55)
    a1.set_ylim(-0.4, 2.8)
    clean(a1)
    # top view: the front of the post, where the front view's viewer stands, is
    # at the bottom, so the wind (into the front view's page) points up the page
    a2.add_patch(Circle((0, 0), 0.06, fc=FILL, ec=INK, lw=1.3, zorder=4))
    a2.plot([0.06, 0.6], [0, 0], color=INK, lw=2.0, zorder=3)
    a2.plot([0.3, 0.9], [-0.03, -0.03], color=INK, lw=4.0, zorder=3)
    arrow(a2, (0.6, -0.60), (0.6, -0.065))
    a2.text(0.64, -0.36, "1.5 kN", ha="left", va="center", color=LOAD)
    dim_h(a2, 0.0, 0.6, 0.34, "", ext=0.08)
    a2.text(0.3, 0.38, "0.6 m", ha="center", va="bottom", fontsize=10)
    a2.text(-0.09, -0.08, "post, d = 60 mm", ha="right", va="top", fontsize=10)
    a2.text(0.94, -0.03, "panel", ha="left", va="center", fontsize=10)
    a2.text(0.3, -0.74, "front", ha="center", va="center", fontsize=10, color=DIM)
    a2.set_title("top view", fontsize=11)
    a2.set_xlim(-0.75, 1.2)
    a2.set_ylim(-0.82, 0.6)
    clean(a2)
    save(fig, "e2-b1-panel-post.png")


# ------------------------------------------------------------ Exam 2, B2
def e2_b2():
    fig, ax = plt.subplots(figsize=(7.0, 2.9))
    stepped_shaft(ax, 25, 35, 2.0, -70, 45)
    ax.text(-69, 14, "to the crank", ha="left", va="bottom", fontsize=10)
    ax.text(-1, -20.5, "fillet", ha="right", va="top", fontsize=10)
    ax.plot([-4, -4], [-17, 17], color=DIM, lw=0.9, ls=":")
    curl(ax, -10, 0, 9, "M = 120 N m", (-23, 14.0))
    torque_vec(ax, -40, -62, -25, "T = 80 N m", dy=1.5)
    dim_label_v(ax, -12.5, 12.5, -50, "d = 25 mm")
    ax.set_xlim(-75, 50)
    ax.set_ylim(-31, 34)
    clean(ax)
    save(fig, "e2-b2-mill-shaft.png")


# ------------------------------------------------------------ Exam 2, B3
def e2_b3():
    fig, ax = plt.subplots(figsize=(7.0, 3.0))
    stepped_shaft(ax, 28, 34, 1.4, -75, 45)
    ax.plot([-4, -4], [-15, 15], color=DIM, lw=0.9, ls=":")
    curl(ax, -10, 0, 10, "M = 120 N m", (-19, 15.5))
    torque_vec(ax, -42, -66, -26, "T = 60 N m, steady", dy=1.5)
    dim_label_v(ax, -14, 14, -55, "d = 28 mm")
    for y in (-17, 17):
        ax.plot([45, 56], [y, y], color=DIM, lw=0.8)
    dim_label_v(ax, -17, 17, 54, "D = 34 mm")
    ax.text(1.5, -19, "r = 1.4 mm", ha="left", va="top", fontsize=10)
    t = np.linspace(0.15 * np.pi, 1.85 * np.pi, 60)
    ax.plot(-72 + 4 * np.cos(t), 21 + 2.45 * np.sin(t), color=INK, lw=1.2)
    ax.add_patch(FancyArrowPatch((-72 + 4 * np.cos(t[-3]), 21 + 2.45 * np.sin(t[-3])),
                                 (-72 + 4 * np.cos(t[-1]), 21 + 2.45 * np.sin(t[-1])),
                                 arrowstyle="-|>", mutation_scale=10, color=INK, lw=1.2))
    ax.text(-66, 21, "rotates", ha="left", va="center", fontsize=10)
    ax.set_xlim(-80, 75)
    ax.set_ylim(-33, 34)
    clean(ax)
    save(fig, "e2-b3-pinion-shaft.png")


# ------------------------------------------------------------ Exam 2, B5
def e2_b5():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.add_patch(Rectangle((-80, -20), 160, 40, fc=FILL, ec=INK, lw=1.3, zorder=2))
    for y0 in (20, -50):
        ax.add_patch(Rectangle((-22.5, y0), 45, 30, fc="#cbd5e1", ec=INK, lw=1.3,
                               hatch="///", zorder=3))
    ax.plot([-88, 88], [0, 0], color=DIM, lw=0.8, ls=(0, (8, 3, 2, 3)))
    for y in (-50, 50):
        ax.plot([22.5, 36], [y, y], color=DIM, lw=0.8)
    dim_label_v(ax, -50, 50, 34, "100 mm")
    dim_label_v(ax, -20, 20, -66, "40 mm")
    dim_h(ax, -22.5, 22.5, 60, "", ext=50)
    ax.text(0, 63, "45 mm", ha="center", va="bottom", fontsize=10)
    ax.text(-26, 35, "hub", ha="right", va="center", fontsize=10)
    ax.text(70, 23, "shaft", ha="center", va="bottom", fontsize=10)
    ax.annotate("interface", xy=(-12, -20), xytext=(-60, -38), fontsize=10, ha="center",
                va="center", arrowprops=dict(arrowstyle="-", color=DIM, lw=0.8))
    ax.set_xlim(-95, 95)
    ax.set_ylim(-58, 74)
    clean(ax)
    save(fig, "e2-b5-shrink-fit.png")


# ------------------------------------------------------------ Exam 2, B6
def e2_b6():
    fig, (ax, a2) = plt.subplots(1, 2, figsize=(7.4, 4.4), gridspec_kw={"width_ratios": [3, 1]})
    ri, ro, top = 24, 40, 70
    th = np.linspace(np.pi, 2 * np.pi, 80)
    outline = ([(-ro, top), (-ro, 0)] + [(ro * np.cos(a), ro * np.sin(a)) for a in th]
               + [(ro, 14), (ri, 14)] + [(ri * np.cos(a), ri * np.sin(a)) for a in th[::-1]]
               + [(-ri, top)])
    ax.add_patch(Polygon(outline, closed=True, fc=FILL, ec=INK, lw=1.4, zorder=3))
    hatch(ax, -48, -16, top, n=6)
    ax.plot([0, 0], [16, -62], color=DIM, lw=0.8, ls=(0, (6, 3)))
    ax.plot([-3, 3], [0, 0], color=INK, lw=1.0)
    ax.plot([0, 0], [-3, 3], color=INK, lw=1.0)
    arrow(ax, (0, -3), (0, -24))
    ax.text(-2, -13, "400 N", ha="right", va="center", color=LOAD, fontsize=10)
    ax.plot([-52, -12], [0, 0], color=REACT, lw=1.2, ls=(0, (5, 3)))
    ax.text(-54, 0, "A", ha="right", va="center", color=REACT, fontsize=12)
    ax.text(-10, 0, "A", ha="left", va="center", color=REACT, fontsize=12)
    a = np.radians(-35)
    tip = (ri * np.cos(a), ri * np.sin(a))
    arrow(ax, (0, 0), tip, color=DIM, lw=1.0, ms=9)
    ax.text(3.0, 2.2, "24 mm", ha="left", va="bottom", fontsize=10)
    ax.set_xlim(-62, 85)
    ax.set_ylim(-48, 78)
    clean(ax)
    # section A-A seen from above: the 16 mm depth runs radially, so across
    # the page, with the outer fiber on the left and the inner fiber on the right
    a2.add_patch(Rectangle((0, 0), 16, 6, fc=FILL, ec=INK, lw=1.3))
    a2.text(8, -1.5, "16 mm", ha="center", va="top", fontsize=10)
    a2.text(17.2, 3, "6 mm", ha="left", va="center", fontsize=10)
    a2.text(0, 7.3, "outer", ha="center", va="bottom", fontsize=9, color=DIM)
    a2.text(16, 7.3, "inner", ha="center", va="bottom", fontsize=9, color=DIM)
    a2.set_title("section A-A", fontsize=11)
    a2.set_xlim(-4, 27)
    a2.set_ylim(-14, 20)
    clean(a2)
    save(fig, "e2-b6-bike-hook.png")

if __name__ == "__main__":
    e1_b1(); e1_b2(); e1_b3(); e1_b4(); e1_b5(); e1_key_b1()
    e2_b1(); e2_b2(); e2_b3(); e2_b5(); e2_b6()
