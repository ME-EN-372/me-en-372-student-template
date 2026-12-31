#!/usr/bin/env python3
"""Generate the dimensioned figures for Homework 1 and its solution guide.

Run from this directory:  python3 make_figures.py
Outputs PNG files alongside this script. Regenerate after any edit to the
homework numbers so the figures and text never disagree.

Style: textbook schematic. Black ink for geometry, gray for dimension
lines, blue for applied loads, red for reactions/results. Every arrow is
text-labeled, so color is never the only carrier of meaning.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent

INK = "#111827"      # geometry, primary text
DIM = "#6b7280"      # dimension/extension lines
LOAD = "#1d4ed8"     # applied forces/torques (blue)
REACT = "#b91c1c"    # reactions & results (red)
FILL = "#e5e7eb"     # member fill
FS = 11              # base font size

plt.rcParams.update({
    "font.size": FS,
    "font.family": "DejaVu Sans",
    "mathtext.default": "regular",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})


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
    ax.text(tail[0] + dx, tail[1] + dy, label, color=color, ha=ha, va=va,
            fontsize=fs, zorder=7)


def dim_h(ax, x0, x1, y, text, text_dy=None, ext_y=None, fs=FS - 1):
    """Horizontal dimension line with extension lines and centered text."""
    if ext_y is not None:
        for x in (x0, x1):
            ax.plot([x, x], [ext_y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    if text_dy is None:
        text_dy = -0.02 * (ax.get_ylim()[1] - ax.get_ylim()[0] or 1)
    ax.text((x0 + x1) / 2, y + text_dy, text, color=INK, ha="center",
            va="top" if text_dy < 0 else "bottom", fontsize=fs, zorder=3)


def dim_v(ax, y0, y1, x, text, text_dx=0.06, fs=FS - 1, ext_x=None):
    if ext_x is not None:
        for y in (y0, y1):
            ax.plot([ext_x, x], [y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text(x + text_dx, (y0 + y1) / 2, text, color=INK, ha="left",
            va="center", fontsize=fs, zorder=3)


def ground_hatch(ax, x0, x1, y, below=True, n=8):
    """Hatched ground/wall line from x0 to x1 at height y."""
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4, zorder=4)
    s = (x1 - x0) / n
    d = -1 if below else 1
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - s * 0.8], [y, y + d * s * 0.8], color=INK, lw=0.8,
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
        ax.add_patch(Circle((x + dx, y - h * 0.75 - r), r, fc="white",
                            ec=INK, lw=1.2, zorder=4))
    ground_hatch(ax, x - h * 1.0, x + h * 1.0, y - h * 0.75 - 2 * r, n=5)


def stress_element(ax, cx, cy, s, sx=None, sy=None, txy=None, angle=0.0,
                   sx_out=True, sy_out=True, tau_pos=True, color=INK,
                   fs=FS - 1, alen=0.55, label_axes=False, sx_dxy=None):
    """Square plane-stress element centered at (cx, cy), side s, rotated
    `angle` deg. sx/sy/txy are label strings (None = omit). *_out: arrows
    point outward (tension). tau_pos: positive shear convention (+x face
    arrow toward +y)."""
    th = np.radians(angle)
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])

    def T(p):
        return (R @ np.array(p)) + np.array([cx, cy])

    h = s / 2
    corners = [T(p) for p in [(-h, -h), (h, -h), (h, h), (-h, h)]]
    ax.add_patch(Polygon(corners, closed=True, fc=FILL, ec=INK, lw=1.4,
                         zorder=4))
    a0, a1 = s * 0.18, s * 0.18 + alen * s  # arrow start/end offsets

    def arr(tail, tip, label=None, dxy=(0, 0), ha="center", va="center"):
        ax.add_patch(FancyArrowPatch(T(tail), T(tip), arrowstyle="-|>",
                                     mutation_scale=13, lw=1.8, color=color,
                                     shrinkA=0, shrinkB=0, zorder=6))
        if label:
            lx, ly = T(tip)
            ax.text(lx + dxy[0], ly + dxy[1], label, color=color, ha=ha,
                    va=va, fontsize=fs, zorder=7)

    # normal stresses on +/- x faces
    if sx is not None:
        sxd = sx_dxy if sx_dxy is not None else (s * 0.1, 0)
        if sx_out:
            arr((h + a0, 0), (h + a1, 0), sx, dxy=sxd, ha="left")
            arr((-h - a0, 0), (-h - a1, 0))
        else:
            arr((h + a1, 0), (h + a0, 0), sx, dxy=sxd, ha="left")
            arr((-h - a1, 0), (-h - a0, 0))
            # relabel at the tail side for inward arrows
    # normal stresses on +/- y faces
    if sy is not None:
        if sy_out:
            arr((0, h + a0), (0, h + a1), sy, dxy=(0, s * 0.12), va="bottom")
            arr((0, -h - a0), (0, -h - a1))
        else:
            arr((0, h + a1), (0, h + a0), sy, dxy=(s * 0.12, s * 0.62),
                ha="left", va="bottom")
            arr((0, -h - a1), (0, -h - a0))
    # shear on all four faces
    if txy is not None:
        g = h * 1.25
        e = h * 0.75
        # positive τ_xy: +x face arrow toward +y, +y face arrow toward +x
        if tau_pos:
            arr((g, -e), (g, e), txy, dxy=(s * 0.06, s * 0.18), ha="left")
            arr((-g, e), (-g, -e))
            arr((-e, g), (e, g))
            arr((e, -g), (-e, -g))
        else:
            arr((g, e), (g, -e), txy, dxy=(s * 0.06, -s * 0.18), ha="left")
            arr((-g, -e), (-g, e))
            arr((e, g), (-e, g))
            arr((-e, -g), (e, -g))
    if label_axes:
        ax.add_patch(FancyArrowPatch((cx, cy), (cx + s * 0.45, cy),
                                     arrowstyle="-|>", mutation_scale=10,
                                     lw=1.0, color=DIM, zorder=5))
        ax.text(cx + s * 0.5, cy + s * 0.03, "x", color=DIM, fontsize=fs - 1,
                ha="left")


# ----------------------------------------------------------------------
# Homework figures
# ----------------------------------------------------------------------

def hw1_p1_tie_rod():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.2, 3.6),
                                   gridspec_kw={"width_ratios": [1.1, 1]})
    # left: rod hanging from hoist boom, load P at the bottom
    w = 0.10
    ground_hatch(ax1, -0.55, 0.55, 1.75, below=False, n=6)
    ax1.text(0, 1.92, "hoist boom (fixed)", ha="center", color=INK,
             fontsize=FS - 1)
    ax1.add_patch(Rectangle((-w / 2, 0), w, 1.75, fc=FILL, ec=INK, lw=1.4))
    force(ax1, (0, -0.75), (0, -0.08), "", color=LOAD)
    ax1.text(0.1, -0.45, "P = 6.0 kN", color=LOAD, ha="left", va="center")
    ax1.text(0.14, 0.9, "tie rod\nAISI 1018 HR\n($S_y$ = 220 MPa)",
             color=INK, ha="left", va="center", fontsize=FS - 1)
    clean(ax1, (-0.8, 1.05), (-0.95, 2.05))

    # right: cross-section with diameter dimension
    ax2.add_patch(Circle((0, 0), 0.5, fc=FILL, ec=INK, lw=1.4))
    ax2.plot([-0.62, 0.62], [0, 0], color=DIM, lw=0.8, ls=(0, (6, 3)))
    dim_h(ax2, -0.5, 0.5, 0.75, "d = 10 mm", text_dy=0.06, ext_y=0.06)
    ax2.text(0, -0.78, "solid circular\ncross-section", ha="center",
             va="top", color=INK, fontsize=FS - 1)
    clean(ax2, (-1.0, 1.0), (-1.35, 1.1))
    fig.savefig(OUT / "hw1-p1-tie-rod.png")
    plt.close(fig)


def diving_board_geometry(ax, with_supports=True):
    """Board from x=0 to 3 m, top surface at y=0."""
    t = 0.10
    ax.add_patch(Rectangle((0, -t), 3.0, t, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    for x, name, dx in [(0, "A", -0.06), (1.2, "B", 0), (3.0, "C", -0.18)]:
        ax.text(x + dx, 0.10, name, ha="center", va="bottom", color=INK,
                fontweight="bold")
    if with_supports:
        pin_support(ax, 0, -t, 0.22)
        roller_support(ax, 1.2, -t, 0.22)
        # Both labels used to be centered on their support's x-coordinate,
        # which is exactly where that support's dimension extension line runs,
        # so the line struck through the word: the "i" of "pin" was
        # unreadable. Reported at 04:11 and again at 12:56 of the Week 2 HW1
        # review recording (docs/course-review/holden-hw1-review). They now
        # start to the right of the line, which is where the reviewer put the
        # mouse when he said where each one should go.
        ax.text(0.10, -0.62, "pin", ha="left", va="top", color=INK,
                fontsize=FS - 1)
        ax.text(1.30, -0.62, "roller (fulcrum)", ha="left", va="top",
                color=INK, fontsize=FS - 1)
    force(ax, (3.0, 0.02), (3.0, 0.62), "700 N", color=LOAD, dx=0.1,
          dy=-0.02, ha="left", va="bottom")
    dim_h(ax, 0, 1.2, -0.85, "1.2 m", text_dy=-0.06, ext_y=-0.12)
    dim_h(ax, 1.2, 3.0, -0.85, "1.8 m", text_dy=-0.06, ext_y=-0.12)


def hw1_p2_diving_board():
    fig, ax = plt.subplots(figsize=(7.2, 2.9))
    diving_board_geometry(ax, with_supports=True)
    clean(ax, (-0.55, 3.75), (-1.25, 0.95))
    fig.savefig(OUT / "hw1-p2-diving-board.png")
    plt.close(fig)


def hw1_p3_crank_spindle():
    """Layout rule (instructor feedback, PR 85): no floating parts, no text
    touching drawn lines, minimum line crossings. The pedal is the small
    circle AT the crank tip (its axle points at the viewer in this
    view-along-the-spindle-axis), and the torque arc sits fully off the
    left end of the shaft so it crosses nothing."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.8, 3.0),
                                   gridspec_kw={"width_ratios": [1.3, 1]})
    # left: view along the spindle axis, crank horizontal, pedal force down
    ax1.add_patch(Rectangle((0, -0.07), 1.7, 0.14, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    ax1.add_patch(Circle((0, 0), 0.15, fc=FILL, ec=INK, lw=1.4, zorder=5))
    ax1.plot([-0.07, 0.07], [0, 0], color=INK, lw=0.8, zorder=6)
    ax1.plot([0, 0], [-0.07, 0.07], color=INK, lw=0.8, zorder=6)
    ax1.add_patch(Circle((1.7, 0), 0.06, fc="white", ec=INK, lw=1.2,
                         zorder=5))
    ax1.text(-0.28, 0, "spindle axis\n(⊥ to page)", ha="right", va="center",
             color=INK, fontsize=FS - 1)
    ax1.text(0.85, -0.18, "crank arm", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    ax1.text(1.84, 0, "pedal", ha="left", va="center", color=INK,
             fontsize=FS - 1)
    force(ax1, (1.7, -0.82), (1.7, -0.12), "", color=LOAD)
    ax1.text(1.80, -0.52, "F = 600 N", color=LOAD, ha="left", va="center")
    dim_h(ax1, 0, 1.7, 0.48, "L = 170 mm", text_dy=0.06, ext_y=0.20)
    clean(ax1, (-1.2, 2.75), (-1.05, 0.85))

    # right: spindle side view with diameter dimension and torque arrow
    ax2.add_patch(Rectangle((-0.9, -0.25), 1.8, 0.5, fc=FILL, ec=INK,
                            lw=1.4))
    ax2.plot([-0.8, 1.02], [0, 0], color=DIM, lw=0.8, ls=(0, (6, 3)))
    dim_v(ax2, -0.25, 0.25, 1.2, "d = 20 mm", ext_x=0.92)
    # torque: curled arrow about the axis, fully off the left end face
    ax2.add_patch(Arc((-1.2, 0), 0.36, 0.80, angle=0, theta1=-60,
                      theta2=210, color=LOAD, lw=1.8, zorder=6))
    th1, th2 = np.radians(195), np.radians(210)
    p1 = (-1.2 + 0.18 * np.cos(th1), 0.40 * np.sin(th1))
    p2 = (-1.2 + 0.18 * np.cos(th2), 0.40 * np.sin(th2))
    ax2.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>",
                                  mutation_scale=13, lw=1.8, color=LOAD,
                                  zorder=6))
    ax2.text(-1.2, 0.55, "T = FL", color=LOAD, ha="center", va="bottom",
             fontsize=FS - 1)
    ax2.text(0, -0.62, "spindle: solid circular shaft,\npure torsion",
             ha="center", va="top", color=INK, fontsize=FS - 1)
    clean(ax2, (-1.75, 1.95), (-1.35, 1.0))
    fig.savefig(OUT / "hw1-p3-crank-spindle.png")
    plt.close(fig)


def axis_triad(ax, x, y, s=0.45, fs=FS - 2, xname="x", yname="y"):
    """Small x-y triad in open space, away from the element."""
    for dx, dy, name, off in ((s, 0, xname, (0.06, -0.02)),
                              (0, s, yname, (-0.02, 0.06))):
        ax.add_patch(FancyArrowPatch((x, y), (x + dx, y + dy), arrowstyle="-|>",
                                     mutation_scale=10, lw=1.0, color=DIM,
                                     zorder=5))
        ax.text(x + dx + off[0], y + dy + off[1], name, color=DIM, fontsize=fs,
                ha="left" if dx else "center",
                va="center" if dx else "bottom")


def mohr_circle(ax, sx, sy, txy, labels, fmt=".1f", unit="MPa"):
    """Mohr's circle in the course convention (Shigley Sec. 3-6, the L2
    presentation): shear that turns the element clockwise is plotted up.
    `txy` is signed in the Figure 3-10 convention (positive on the +x face
    toward +y, which turns the element counterclockwise), so the x-face point
    is plotted at (sx, -txy) and labeled "ccw" when txy > 0. `labels` gives
    each label's anchor: key -> (x, y, ha). The arc runs from the x-face
    radius to sigma_1, with its arrowhead at sigma_1."""
    C = (sx + sy) / 2
    R = float(np.hypot((sx - sy) / 2, txy))
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(C + R * np.cos(th), R * np.sin(th), color=INK, lw=1.6)
    ax.axhline(0, color=DIM, lw=0.9)
    ax.axvline(0, color=DIM, lw=0.9)
    xp, yp = (sx, -txy), (sy, txy)
    ax.plot([xp[0], yp[0]], [xp[1], yp[1]], color=DIM, lw=1.0)
    ax.plot(*xp, "o", color=INK, ms=5)
    ax.plot(*yp, "o", color=INK, ms=5)
    ax.plot([C], [0], "o", color=INK, ms=4)
    ax.plot([C + R], [0], "o", color=REACT, ms=5)
    ax.plot([C - R], [0], "o", color=REACT, ms=5)
    ax.plot([C], [R], "o", color=REACT, ms=5)

    def num(v):
        text = format(v, "g") if float(v).is_integer() else format(v, fmt)
        return text.replace("-", "−")

    def put(key, text, color=INK):
        x, y, ha = labels[key]
        ax.text(x, y, text, color=color, fontsize=FS - 1, ha=ha, va="center")

    xs = "ccw" if txy > 0 else "cw"
    ys = "cw" if txy > 0 else "ccw"
    put("X", f"X ({num(sx)}, {num(abs(txy))} {xs})")
    put("Y", f"Y ({num(sy)}, {num(abs(txy))} {ys})")
    put("CR", f"C = {num(C)} {unit}\nR = {num(R)} {unit}")
    put("s1", f"$σ_1$ = {num(C + R)}", REACT)
    put("s2", f"$σ_2$ = {num(C - R)}", REACT)
    put("tmax", f"$τ_{{max}}$ = {num(R)}", REACT)
    # angle on the circle from the x-face radius to sigma_1
    ang = float(np.degrees(np.arctan2(xp[1], xp[0] - C)))   # negative: below
    ra = 1.25 * R
    ax.plot([xp[0], C + ra * 1.03 * np.cos(np.radians(ang))],
            [xp[1], ra * 1.03 * np.sin(np.radians(ang))], color=DIM, lw=0.8,
            ls=(0, (4, 3)))
    ax.add_patch(Arc((C, 0), 2 * ra, 2 * ra, angle=0,
                     theta1=min(ang, 0), theta2=max(ang, 0),
                     color=REACT, lw=1.6))
    step = -4 if ang < 0 else 4
    ax.add_patch(FancyArrowPatch(
        (C + ra * np.cos(np.radians(step)), ra * np.sin(np.radians(step))),
        (C + ra, 0), arrowstyle="-|>", mutation_scale=12, lw=1.6,
        color=REACT, zorder=6))
    sense = "ccw" if ang < 0 else "cw"
    put("arc", f"$2θ_p$ = {abs(ang):.1f}° {sense}", REACT)
    sx_, sy_ = labels.get("sig", (C + 2.1 * R, 0.06 * R))
    ax.text(sx_, sy_, f"σ ({unit})", ha="right", va="bottom", color=INK)
    ax.text(-0.06 * R, 1.5 * R, f"τ ({unit}), cw up", ha="right", va="top",
            color=INK)
    ax.set_xlim(*labels.get("xlim", (C - 1.9 * R, C + 2.15 * R)))
    ax.set_ylim(-1.55 * R, 1.55 * R)
    ax.set_aspect("equal")
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    return C, R


# ----------------------------------------------------------------------
# Solution-guide figures
# ----------------------------------------------------------------------

def sol_p1_rod_fbd():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.6, 3.4),
                                   gridspec_kw={"width_ratios": [1, 1.2]})
    # left: FBD of the whole rod, equal and opposite axial forces
    ax1.plot([0, 0], [0, 1.6], color=INK, lw=3.0, solid_capstyle="butt")
    force(ax1, (0, 2.25), (0, 1.65), "boom: 6.0 kN", color=REACT, dx=0.1,
          dy=0.3, ha="left")
    force(ax1, (0, -0.65), (0, -0.05), "P = 6.0 kN", color=LOAD, dx=0.1,
          dy=-0.15, ha="left")
    ax1.text(0, -1.05, "whole rod", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax1, (-0.9, 1.5), (-1.3, 2.5))

    # right: lower stub below a cut, uniform normal stress on the cut face
    ax2.plot([0, 0], [0.55, -0.35], color=INK, lw=3.0, solid_capstyle="butt")
    ax2.plot([-0.55, 0.55], [0.55, 0.55], color=INK, lw=1.2)
    for x in np.linspace(-0.42, 0.42, 5):
        force(ax2, (x, 1.05), (x, 0.62), "", color=REACT, lw=1.4)
    ax2.text(0.62, 0.9, "σ = 76.4 MPa", color=REACT, ha="left",
             va="center", fontsize=FS - 1)
    force(ax2, (0, -1.05), (0, -0.4), "P", color=LOAD, dx=0.1, dy=-0.15,
          ha="left")
    ax2.text(0, -1.45, "piece below a cut", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax2, (-1.0, 2.2), (-2.0, 2.5))
    fig.savefig(OUT / "sol-p1-rod-fbd.png")
    plt.close(fig)


def sol_p2_fbd():
    fig, ax = plt.subplots(figsize=(7.2, 2.9))
    t = 0.10
    ax.add_patch(Rectangle((0, -t), 3.0, t, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    for x, name, dx in [(0, "A", -0.2), (1.2, "B", -0.2), (3.0, "C", -0.2)]:
        ax.text(x + dx, 0.12, name, ha="center", va="bottom", color=INK,
                fontweight="bold")
    # reactions (results, red): A_y down, B_y up; A_x drawn as a component
    # and labeled zero, because part (a) asks for both pin components
    force(ax, (0, -0.72), (0, -0.12), "$A_y$ = 1050 N", color=REACT,
          dx=0.12, dy=-0.28, ha="left")
    force(ax, (-0.04, -t / 2), (-0.62, -t / 2), "$A_x$ = 0", color=REACT,
          dx=0.0, dy=-0.14, ha="center", va="top")
    force(ax, (1.2, 0.72), (1.2, 0.05), "$B_y$ = 1750 N", color=REACT,
          dx=0.12, dy=0.35, ha="left")
    force(ax, (3.0, 0.02), (3.0, 0.72), "700 N", color=LOAD, dx=0.1,
          dy=-0.02, ha="left")
    dim_h(ax, 0, 1.2, -1.35, "1.2 m", text_dy=-0.06, ext_y=-0.85)
    dim_h(ax, 1.2, 3.0, -1.35, "1.8 m", text_dy=-0.06, ext_y=-0.15)
    clean(ax, (-0.9, 3.95), (-1.75, 1.05))
    fig.savefig(OUT / "sol-p2-fbd.png")
    plt.close(fig)


def sol_p3_elements():
    """Surface element (x along the spindle axis), its Mohr's circle, and the
    principal element. The torque sense is drawn so that tau_xy is positive
    (Figure 3-10 convention); the opposite torque mirrors every panel."""
    fig = plt.figure(figsize=(11.2, 3.9))
    gs = fig.add_gridspec(1, 3, width_ratios=[1, 1.6, 1.15])
    ax1 = fig.add_subplot(gs[0])
    axm = fig.add_subplot(gs[1])
    ax2 = fig.add_subplot(gs[2])

    stress_element(ax1, 0, 0, 1.0, txy="τ = 64.9 MPa", tau_pos=True,
                   color=INK)
    axis_triad(ax1, -1.45, -1.45)
    ax1.text(0.2, -1.75, "surface element", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    ax1.text(0.2, -2.05, "x along the spindle", ha="center", va="top",
             color=DIM, fontsize=FS - 2)
    clean(ax1, (-1.7, 2.4), (-2.6, 1.9))

    R = 64.9
    mohr_circle(axm, 0.0, 0.0, R, labels={
        "X": (-6, -1.2 * R, "right"), "Y": (6, 1.1 * R, "left"),
        "CR": (-2.0 * R, -0.7 * R, "left"),
        "s1": (R - 4, 12, "right"), "s2": (-R - 4, 12, "right"),
        "tmax": (-6, 1.1 * R, "right"), "arc": (1.3 * R, -0.9 * R, "left"),
        "xlim": (-2.05 * R, 2.3 * R)})

    stress_element(ax2, 0, 0, 1.0, sx="", sy="", sx_out=True, sy_out=False,
                   angle=45, color=REACT)
    ax2.text(0.75, 1.05, "$σ_1$ = +64.9 MPa", color=REACT, ha="left",
             va="bottom", fontsize=FS - 1)
    ax2.text(0.95, -1.05, "$σ_2$ = −64.9 MPa", color=REACT, ha="left",
             va="top", fontsize=FS - 1)
    ax2.plot([0.45, 1.55], [0, 0], color=DIM, lw=0.9, ls=(0, (5, 3)))
    ax2.add_patch(Arc((0, 0), 2.6, 2.6, angle=0, theta1=0, theta2=45,
                      color=DIM, lw=1.2))
    ax2.text(1.35, -0.12, "$θ_p$ = 45° ccw", color=INK, ha="left", va="top",
             fontsize=FS - 1)
    ax2.text(0, -1.75, "principal element", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax2, (-1.9, 2.9), (-2.6, 1.9))
    fig.savefig(OUT / "sol-p3-elements.png")
    plt.close(fig)


def sol_p4_element_and_mohr():
    fig = plt.figure(figsize=(11.6, 4.0))
    gs = fig.add_gridspec(1, 3, width_ratios=[1, 1.75, 1.1])
    ax1 = fig.add_subplot(gs[0])
    axm = fig.add_subplot(gs[1])
    ax2 = fig.add_subplot(gs[2])

    # given element: labels carry the sign as well as the arrows' sense
    stress_element(ax1, 0, 0, 1.0, sx="$σ_x$ = 80 MPa", sy="$σ_y$ = −40 MPa",
                   sx_out=True, sy_out=False, txy="$τ_{xy}$ = 30 MPa",
                   tau_pos=True, color=INK)
    axis_triad(ax1, -1.45, -1.45)
    ax1.text(0.2, -1.75, "given element", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax1, (-1.85, 2.7), (-2.6, 1.9))

    mohr_circle(axm, 80.0, -40.0, 30.0, labels={
        "X": (84, -44, "left"), "Y": (-44, 44, "right"),
        "CR": (-118, -78, "left"),
        "s1": (83, 10, "right"), "s2": (-51, -10, "right"),
        "tmax": (26, 80, "left"), "arc": (108, -20, "left"),
        "xlim": (-122, 180)})

    # principal element rotated 13.3 degrees counterclockwise
    stress_element(ax2, 0, 0, 1.0, sx="$σ_1$ = 87.1 MPa",
                   sy="$σ_2$ = −47.1 MPa", sx_out=True, sy_out=False,
                   angle=13.3, color=REACT, sx_dxy=(0.10, 0.30))
    ax2.add_patch(Arc((0, 0), 2.76, 2.76, angle=0, theta1=0, theta2=13.3,
                      color=DIM, lw=1.2))
    ax2.plot([0.58, 1.5], [0, 0], color=DIM, lw=0.9, ls=(0, (5, 3)))
    ax2.text(1.05, -0.42, "$θ_p$ = 13.3° ccw", color=INK, ha="left",
             va="top", fontsize=FS - 1)
    ax2.text(0, -1.75, "principal element", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-1.95, 2.75), (-2.6, 1.9))
    fig.savefig(OUT / "sol-p4-element-and-mohr.png")
    plt.close(fig)


def sol_p5_vm_diagrams():
    fig, (axl, axv, axm) = plt.subplots(
        3, 1, figsize=(6.8, 6.4), sharex=True,
        gridspec_kw={"height_ratios": [0.8, 1, 1], "hspace": 0.12})

    # loading diagram (FBD forces on the board)
    axl.add_patch(Rectangle((0, -0.06), 3.0, 0.12, fc=FILL, ec=INK, lw=1.2))
    force(axl, (0, -0.75), (0, -0.10), "1050 N", color=REACT, dx=0.1,
          dy=-0.35, ha="left", fs=FS - 1)
    force(axl, (1.2, 0.75), (1.2, 0.10), "1750 N", color=REACT, dx=0.1,
          dy=0.3, ha="left", fs=FS - 1)
    force(axl, (3.0, 0.08), (3.0, 0.75), "700 N", color=LOAD, dx=0.08,
          dy=-0.05, ha="left", fs=FS - 1)
    for x, name in [(0, "A"), (1.2, "B"), (3.0, "C")]:
        axl.text(x, 1.0, name, ha="center", va="bottom", color=INK,
                 fontweight="bold", fontsize=FS - 1)
    axl.set_ylim(-1.15, 1.5)
    axl.axis("off")

    x = [0, 1.2, 1.2, 3.0]
    v = [-1050, -1050, 700, 700]
    axv.plot(x, v, color=INK, lw=2.0)
    axv.plot([0, 0], [0, -1050], color=INK, lw=2.0)
    axv.plot([3.0, 3.0], [700, 0], color=INK, lw=2.0)
    axv.fill_between([0, 1.2], [-1050, -1050], color=LOAD, alpha=0.12, lw=0)
    axv.fill_between([1.2, 3.0], [700, 700], color=LOAD, alpha=0.12, lw=0)
    axv.axhline(0, color=DIM, lw=0.9)
    axv.text(0.6, -930, "V = −1050 N", ha="center", va="bottom", color=INK,
             fontsize=FS - 1)
    axv.text(2.1, 320, "V = +700 N", ha="center", va="bottom", color=INK,
             fontsize=FS - 1)
    axv.text(1.26, -200, "+1750 N step", ha="left", va="center", color=REACT,
             fontsize=FS - 2)
    axv.set_ylabel("V (N)")
    axv.set_ylim(-1350, 1050)
    axv.set_yticks([-1050, 0, 700])

    xm = [0, 1.2, 3.0]
    m = [0, -1260, 0]
    axm.plot(xm, m, color=INK, lw=2.0)
    axm.fill_between(xm, m, color=LOAD, alpha=0.12, lw=0)
    axm.axhline(0, color=DIM, lw=0.9)
    axm.plot([1.2], [-1260], "o", color=REACT, ms=5)
    axm.text(1.3, -1260, "$M_B$ = −1260 N·m", ha="left", va="center",
             color=REACT, fontsize=FS - 1)
    axm.text(0.05, -1000, "slope −1050 N", ha="left", va="center", color=INK,
             fontsize=FS - 2)
    axm.text(2.95, -1000, "slope +700 N", ha="right", va="center", color=INK,
             fontsize=FS - 2)
    axm.set_ylabel("M (N·m)")
    axm.set_xlabel("x (m)")
    axm.set_ylim(-1600, 330)
    axm.set_yticks([-1260, 0])
    axm.set_xticks([0, 1.2, 3.0])

    for ax in (axv, axm):
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.tick_params(labelsize=FS - 2)
    fig.align_ylabels((axv, axm))
    fig.savefig(OUT / "sol-p5-vm-diagrams.png")
    plt.close(fig)


def solution_figures():
    sol_p1_rod_fbd()
    sol_p2_fbd()
    sol_p3_elements()
    sol_p4_element_and_mohr()
    sol_p5_vm_diagrams()


if __name__ == "__main__":
    import sys
    # The problem-statement figures belong to the released statement; pass
    # --solutions to redraw only the solution-guide figures.
    if "--solutions" not in sys.argv:
        hw1_p1_tie_rod()
        hw1_p2_diving_board()
        hw1_p3_crank_spindle()
    solution_figures()
    print("wrote figures to", OUT)
