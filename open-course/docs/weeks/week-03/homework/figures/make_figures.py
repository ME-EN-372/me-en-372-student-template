#!/usr/bin/env python3
"""Generate the dimensioned figures for Homework 2 and its solution guide.

Run from this directory:  python3 make_figures.py
Outputs PNG files alongside this script. Regenerate after any edit to the
homework numbers so the figures and text never disagree.

Style (per the HW 1 figure conventions): black ink for geometry, gray for
dimension lines, blue for applied loads, red for reactions/results. Every
arrow is text-labeled, no text touches drawn lines, no floating parts, and
no sentence is drawn into the pixels: a label is a value or a name, and the
explanation lives in the markdown under the image.

Mohr's circle convention (course convention since 2026-09-05, Shigley
section 3-6): a shear stress that turns the element clockwise is positive and
plots ABOVE the sigma axis; angles on the circle are clockwise positive, the
same sense as on the element.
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


# ----------------------------------------------------------------------
# Helpers (shared style with Week 2)
# ----------------------------------------------------------------------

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


def dim_h(ax, x0, x1, y, text, text_dy=None, ext_y=None, fs=FS - 1,
          text_x=None, ha="center"):
    """Horizontal dimension line with extension lines and text."""
    if ext_y is not None:
        for x in (x0, x1):
            ax.plot([x, x], [ext_y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    if text_dy is None:
        text_dy = -0.02 * (ax.get_ylim()[1] - ax.get_ylim()[0] or 1)
    tx = (x0 + x1) / 2 if text_x is None else text_x
    ax.text(tx, y + text_dy, text, color=INK, ha=ha,
            va="top" if text_dy < 0 else "bottom", fontsize=fs, zorder=3)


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


def torque_arc(ax, cx, cy, r, color=LOAD, t1=110, t2=250, cw=True):
    """Curved torque arrow around (cx, cy) with radius r, from t1 to t2 deg."""
    ax.add_patch(Arc((cx, cy), 2 * r, 2 * r, angle=0, theta1=t1, theta2=t2,
                     color=color, lw=1.8, zorder=6))
    a, b = (t2, t2 - 10) if cw else (t1, t1 + 10)
    tip = (cx + r * np.cos(np.radians(a)), cy + r * np.sin(np.radians(a)))
    tail = (cx + r * np.cos(np.radians(b)), cy + r * np.sin(np.radians(b)))
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", mutation_scale=12,
                                 lw=1.8, color=color, zorder=6))


def axis_triad(ax, x, y, s=0.45, fs=FS - 2):
    """Small x-y triad in open space, away from the element."""
    for dx, dy, name, off in ((s, 0, "x", (0.06, -0.02)), (0, s, "y", (-0.02, 0.06))):
        ax.add_patch(FancyArrowPatch((x, y), (x + dx, y + dy), arrowstyle="-|>",
                                     mutation_scale=10, lw=1.0, color=DIM,
                                     zorder=5))
        ax.text(x + dx + off[0], y + dy + off[1], name, color=DIM, fontsize=fs,
                ha="left" if name == "x" else "center",
                va="center" if name == "x" else "bottom")


def stress_element(ax, cx, cy, s, sx=None, sy=None, txy=None, angle=0.0,
                   sx_out=True, sy_out=True, tau_cw=True, color=INK,
                   fs=FS - 1, alen=0.55, sx_dxy=None, sy_dxy=None, t_dxy=None,
                   gap=0.18):
    """Square plane-stress element centered at (cx, cy), side s, rotated
    `angle` deg counterclockwise. sx/sy/txy are label strings (None = omit).
    *_out: arrows point outward (tension). tau_cw: the shear on the +x face
    turns the element clockwise (plotted above the axis, Shigley's cw).
    gap: distance from a face to the start of its normal-stress arrow, as a
    fraction of s; raise it when shear and normal arrows share an element."""
    th = np.radians(angle)
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])

    def T(p):
        return (R @ np.array(p)) + np.array([cx, cy])

    h = s / 2
    corners = [T(p) for p in [(-h, -h), (h, -h), (h, h), (-h, h)]]
    ax.add_patch(Polygon(corners, closed=True, fc=FILL, ec=INK, lw=1.4,
                         zorder=4))
    a0, a1 = s * gap, s * gap + alen * s  # arrow start/end offsets

    def arr(tail, tip, label=None, dxy=(0, 0), ha="center", va="center"):
        ax.add_patch(FancyArrowPatch(T(tail), T(tip), arrowstyle="-|>",
                                     mutation_scale=13, lw=1.8, color=color,
                                     shrinkA=0, shrinkB=0, zorder=6))
        if label:
            lx, ly = T(tip)
            ax.text(lx + dxy[0], ly + dxy[1], label, color=color, ha=ha,
                    va=va, fontsize=fs, zorder=7)

    if sx is not None:
        sxd = sx_dxy if sx_dxy is not None else (s * 0.1, 0)
        if sx_out:
            arr((h + a0, 0), (h + a1, 0), sx, dxy=sxd, ha="left")
            arr((-h - a0, 0), (-h - a1, 0))
        else:
            arr((h + a1, 0), (h + a0, 0), sx, dxy=sxd, ha="left")
            arr((-h - a1, 0), (-h - a0, 0))
    if sy is not None:
        if sy_out:
            syd = sy_dxy if sy_dxy is not None else (0, s * 0.12)
            arr((0, h + a0), (0, h + a1), sy, dxy=syd, va="bottom")
            arr((0, -h - a0), (0, -h - a1))
        else:
            syd = sy_dxy if sy_dxy is not None else (s * 0.12, s * 0.62)
            arr((0, h + a1), (0, h + a0), sy, dxy=syd, ha="left", va="bottom")
            arr((0, -h - a1), (0, -h - a0))
    if txy is not None:
        g = h * 1.25
        e = h * 0.75
        td = t_dxy if t_dxy is not None else (s * 0.06, -s * 0.18)
        if tau_cw:
            # +x face arrow toward -y: turns the element clockwise
            arr((g, e), (g, -e), txy, dxy=td, ha="left")
            arr((-g, -e), (-g, e))
            arr((e, g), (-e, g))
            arr((-e, -g), (e, -g))
        else:
            arr((g, -e), (g, e), txy, dxy=td, ha="left")
            arr((-g, e), (-g, -e))
            arr((-e, g), (e, g))
            arr((e, -g), (-e, -g))


def mohr_circle(ax, sx, sy, tcw, unit="MPa", labels=None, fmt=".3g"):
    """Mohr's circle in the course convention: clockwise shear plotted up.
    x-face point (sx, +tcw), y-face point (sy, -tcw). `labels` gives the
    text anchor for each label: dict key -> (x, y, ha)."""
    C = (sx + sy) / 2
    R = float(np.hypot((sx - sy) / 2, tcw))
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(C + R * np.cos(th), R * np.sin(th), color=INK, lw=1.6)
    ax.axhline(0, color=DIM, lw=0.9)
    ax.axvline(0, color=DIM, lw=0.9)
    ax.plot([sx, sy], [tcw, -tcw], color=DIM, lw=1.0)
    ax.plot([sx], [tcw], "o", color=INK, ms=5)
    ax.plot([sy], [-tcw], "o", color=INK, ms=5)
    ax.plot([C], [0], "o", color=INK, ms=4)
    ax.plot([C + R], [0], "o", color=REACT, ms=5)
    ax.plot([C - R], [0], "o", color=REACT, ms=5)
    ax.plot([C], [R], "o", color=REACT, ms=5)
    L = labels or {}

    def num(v):
        text = format(v, "g") if float(v).is_integer() else format(v, fmt)
        return text.replace("-", "−")

    def put(key, text, default, color=INK):
        x, y, ha = L.get(key, default)
        ax.text(x, y, text, color=color, fontsize=FS - 1, ha=ha, va="center")

    put("X", f"X ({num(sx)}, {num(tcw)} cw)", (sx + 0.06 * R, tcw + 0.35 * R, "left"))
    put("Y", f"Y ({num(sy)}, {num(tcw)} ccw)", (sy - 0.06 * R, -tcw - 0.35 * R, "right"))
    put("C", f"C = {num(C)} {unit}", (C - 1.55 * R, -1.1 * R, "left"))
    put("R", f"R = {num(R)} {unit}", (C - 1.55 * R, -1.3 * R, "left"))
    put("s1", f"$σ_1$ = {num(C + R)}", (C + R + 0.08 * R, -0.3 * R, "left"), REACT)
    put("s2", f"$σ_2$ = {num(C - R)}", (C - R - 0.08 * R, -0.3 * R, "right"), REACT)
    put("tmax", f"$τ_1$ = {num(R)}", (C + 0.1 * R, R + 0.32 * R, "left"), REACT)
    # angle on the circle from the x-face radius, clockwise, to sigma_1
    ang = float(np.degrees(np.arctan2(tcw, sx - C)))
    ra = 1.28 * R
    ax.plot([sx, C + ra * 1.02 * np.cos(np.radians(ang))],
            [tcw, ra * 1.02 * np.sin(np.radians(ang))], color=DIM, lw=0.8,
            ls=(0, (4, 3)))
    ax.add_patch(Arc((C, 0), 2 * ra, 2 * ra, angle=0, theta1=0, theta2=ang,
                     color=REACT, lw=1.6))
    tha, thb = np.radians(4), np.radians(0)
    ax.add_patch(FancyArrowPatch(
        (C + ra * np.cos(tha), ra * np.sin(tha)),
        (C + ra * np.cos(thb), ra * np.sin(thb)),
        arrowstyle="-|>", mutation_scale=12, lw=1.6, color=REACT, zorder=6))
    put("arc", f"$2φ_p$ = {ang:.1f}° cw", (C + ra + 0.1 * R, 0.8 * R, "left"), REACT)
    ax.text(C + 2.3 * R, 0.1 * R, f"σ ({unit})", ha="right", va="bottom", color=INK)
    ax.text(-0.08 * R, 1.55 * R, f"τ ({unit}), cw up", ha="right", va="top", color=INK)
    ax.set_xlim(C - 1.95 * R, C + 2.35 * R)
    ax.set_ylim(-1.8 * R, 1.6 * R)
    ax.set_aspect("equal")
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    return C, R


# ----------------------------------------------------------------------
# Homework figures
# ----------------------------------------------------------------------

def hw2_p1_spindle_sections():
    """Two cross-sections to the same scale: solid 20 mm, tube 25 x 21 mm."""
    fig, ax = plt.subplots(figsize=(7.6, 3.2))
    k = 0.1  # drawing units per mm
    cy = 0.0
    # (i) solid section
    cx1 = 0.0
    ax.add_patch(Circle((cx1, cy), 10 * k, fc=FILL, ec=INK, lw=1.6, zorder=3))
    ax.plot([cx1 - 10 * k, cx1 + 10 * k + 0.35], [cy, cy], color=DIM, lw=0.9,
            zorder=4)
    ax.text(cx1 + 10 * k + 0.45, cy, "d = 20 mm", ha="left", va="center",
            color=INK, fontsize=FS - 1)
    ax.text(cx1, cy + 10 * k + 0.25, "(i) solid bar", ha="center", va="bottom",
            color=INK, fontsize=FS)
    torque_arc(ax, cx1, cy, 1.45, t1=125, t2=235, cw=True)
    ax.text(cx1 - 0.9, cy - 1.75, "T = 136 N·m", ha="center", va="top", color=LOAD,
            fontsize=FS - 1)
    # (ii) tube section
    cx2 = 6.4
    ax.add_patch(Circle((cx2, cy), 12.5 * k, fc=FILL, ec=INK, lw=1.6, zorder=3))
    ax.add_patch(Circle((cx2, cy), 10.5 * k, fc="white", ec=INK, lw=1.6, zorder=4))
    ax.plot([cx2 - 12.5 * k, cx2 + 12.5 * k + 0.35], [cy, cy], color=DIM, lw=0.9,
            zorder=5)
    ax.text(cx2 + 12.5 * k + 0.45, cy, "$d_o$ = 25 mm", ha="left", va="center",
            color=INK, fontsize=FS - 1)
    # inner diameter: vertical, with an extension line down to its label
    ax.plot([cx2, cx2], [cy - 10.5 * k, cy + 10.5 * k], color=DIM, lw=0.9, zorder=5)
    ax.plot([cx2, cx2], [cy - 12.5 * k, cy - 12.5 * k - 0.3], color=DIM, lw=0.8,
            zorder=2)
    ax.text(cx2, cy - 12.5 * k - 0.4, "$d_i$ = 21 mm", ha="center", va="top",
            color=INK, fontsize=FS - 1)
    ax.text(cx2, cy + 12.5 * k + 0.25, "(ii) tube", ha="center", va="bottom",
            color=INK, fontsize=FS)
    ax.text(cx2, cy + 12.5 * k + 0.62, "2 mm wall", ha="center", va="bottom",
            color=DIM, fontsize=FS - 1)
    torque_arc(ax, cx2, cy, 1.7, t1=125, t2=235, cw=True)
    ax.text(cx2 - 2.1, cy - 1.85, "T = 136 N·m", ha="center", va="top", color=LOAD,
            fontsize=FS - 1)
    clean(ax, (-2.4, 9.6), (-2.7, 2.4))
    fig.savefig(OUT / "hw2-p1-spindle-sections.png")
    plt.close(fig)


def hw2_p2_element():
    fig, ax = plt.subplots(figsize=(5.0, 3.6))
    stress_element(ax, 0, 0, 1.0, sx="$σ_x$ = 40 MPa", sy="$σ_y$ = −20 MPa",
                   sx_out=True, sy_out=False, txy="$τ_{xy}$ = 16 MPa",
                   tau_cw=True, color=INK, sy_dxy=(0.12, 0.62), t_dxy=(0.08, -0.30))
    ax.text(0.71, -0.90, "(cw, x face)", color=INK, ha="left", va="center",
            fontsize=FS - 2)
    axis_triad(ax, -1.45, -1.45)
    clean(ax, (-1.7, 3.0), (-1.8, 1.9))
    fig.savefig(OUT / "hw2-p2-element.png")
    plt.close(fig)


def hw2_p3_vise():
    """Bench vise in section: handle, screw under the jaws, movable jaw,
    workpiece between the jaw faces, fixed jaw body holding the nut."""
    fig, ax = plt.subplots(figsize=(8.0, 3.9))
    ys = -0.30  # screw axis
    # fixed jaw body (right), nut cavity around the screw
    ax.add_patch(Rectangle((3.9, -0.75), 1.3, 2.0, fc=FILL, ec=INK, lw=1.4, zorder=3))
    ax.add_patch(Rectangle((4.35, ys - 0.30), 0.6, 0.60, fc="white", ec=INK, lw=1.2,
                           zorder=4))
    ax.text(5.32, ys, "nut", ha="left", va="center", color=INK, fontsize=FS - 1)
    ax.text(4.55, -0.90, "fixed jaw", ha="center", va="top", color=INK,
            fontsize=FS - 1)
    # movable jaw (left), its slide wraps the screw
    ax.add_patch(Rectangle((1.6, -0.75), 0.8, 2.0, fc=FILL, ec=INK, lw=1.4, zorder=3))
    ax.text(2.0, -0.90, "movable jaw", ha="center", va="top", color=INK,
            fontsize=FS - 1)
    # workpiece clamped between the jaw faces, above the screw
    ax.add_patch(Rectangle((2.4, 0.45), 1.5, 0.55, fc="white", ec=INK, lw=1.2,
                           hatch="//", zorder=3))
    ax.text(3.15, 0.30, "workpiece", ha="center", va="top", color=INK,
            fontsize=FS - 2)
    # screw from the handle boss into the nut
    ax.add_patch(Rectangle((0.55, ys - 0.16), 4.4, 0.32, fc="white", ec=INK, lw=1.4,
                           zorder=5))
    for x in np.arange(4.4, 4.95, 0.1):
        ax.plot([x, x], [ys - 0.16, ys + 0.16], color=INK, lw=0.6, zorder=6)
    ax.text(0.95, ys + 0.26, "screw", ha="center", va="bottom", color=INK,
            fontsize=FS - 1)
    ax.text(0.95, ys + 0.52, "d = 16 mm", ha="center", va="bottom", color=INK,
            fontsize=FS - 1)
    # handle boss and bar
    ax.add_patch(Rectangle((0.25, ys - 0.30), 0.3, 0.6, fc=FILL, ec=INK, lw=1.4,
                           zorder=6))
    ax.plot([0.4, 0.4], [ys - 1.0, ys + 1.0], color=INK, lw=3.0, zorder=6)
    ax.text(0.4, ys + 1.08, "handle", ha="center", va="bottom", color=INK,
            fontsize=FS - 1)
    # handle torque: arc to the left of the boss
    torque_arc(ax, 0.4, ys, 0.55, t1=120, t2=240, cw=True)
    ax.text(-0.25, ys, "T = 24 N·m", ha="right", va="center", color=LOAD,
            fontsize=FS - 1)
    # clamping force on the workpiece, drawn above the jaws
    force(ax, (2.4, 1.45), (1.75, 1.45), "", color=LOAD, lw=1.8)
    force(ax, (3.9, 1.45), (4.55, 1.45), "", color=LOAD, lw=1.8)
    ax.text(3.15, 1.62, "P = 8.0 kN", ha="center", va="bottom", color=LOAD,
            fontsize=FS - 1)
    ax.text(3.15, 1.37, "clamping force", ha="center", va="top", color=LOAD,
            fontsize=FS - 2)
    clean(ax, (-1.6, 5.9), (-1.6, 1.95))
    fig.savefig(OUT / "hw2-p3-vise.png")
    plt.close(fig)


def shaft_geometry(ax, with_supports=True):
    """Shaft on bearings A (x=0) and B (x=3.0), gear at G (x=1.5), pulley at
    C (x=4.0). Drawing units: 1 = 100 mm."""
    t = 0.14
    ax.add_patch(Rectangle((-0.25, -t / 2), 4.55, t, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    ax.add_patch(Rectangle((1.5 - 0.12, -0.55), 0.24, 1.10, fc="white", ec=INK,
                           lw=1.4, zorder=4))
    ax.text(1.32, 0.45, "gear, G", ha="right", va="center", color=INK,
            fontsize=FS - 1)
    ax.add_patch(Rectangle((4.0 - 0.14, -0.70), 0.28, 1.40, fc="white", ec=INK,
                           lw=1.4, zorder=4))
    ax.text(3.80, 0.60, "pulley, C", ha="right", va="center", color=INK,
            fontsize=FS - 1)
    if with_supports:
        pin_support(ax, 0.0, -t / 2, 0.30)
        roller_support(ax, 3.0, -t / 2, 0.30)
        ax.text(0.0, -0.62, "bearing A", ha="center", va="top", color=INK,
                fontsize=FS - 1)
        ax.text(3.0, -0.72, "bearing B", ha="center", va="top", color=INK,
                fontsize=FS - 1)


def hw2_p4_shaft():
    fig, ax = plt.subplots(figsize=(8.0, 3.6))
    shaft_geometry(ax)
    force(ax, (1.5, 0.56), (1.5, 1.35), "", color=LOAD)
    ax.text(1.62, 1.10, "3.0 kN", color=LOAD, ha="left", va="center")
    force(ax, (4.0, 0.71), (4.0, 1.50), "", color=LOAD)
    ax.text(4.12, 1.25, "1.8 kN, belt", color=LOAD, ha="left", va="center")
    ydim = -1.30
    dim_h(ax, 0.0, 1.5, ydim, "150 mm", text_dy=-0.07, ext_y=-1.05)
    dim_h(ax, 1.5, 3.0, ydim, "150 mm", text_dy=-0.07, ext_y=-1.05)
    dim_h(ax, 3.0, 4.0, ydim, "100 mm", text_dy=-0.07, ext_y=-1.05)
    # cross-section inset
    cx, cy = 5.6, 0.35
    ax.add_patch(Circle((cx, cy), 0.42, fc=FILL, ec=INK, lw=1.4, zorder=3))
    ax.plot([cx - 0.42, cx + 0.42], [cy, cy], color=DIM, lw=0.9, zorder=4)
    ax.text(cx, cy - 0.55, "d = 25 mm", ha="center", va="top", color=INK,
            fontsize=FS - 1)
    ax.text(cx, cy + 0.52, "section", ha="center", va="bottom", color=DIM,
            fontsize=FS - 2)
    clean(ax, (-0.8, 6.4), (-1.9, 1.85))
    fig.savefig(OUT / "hw2-p4-shaft.png")
    plt.close(fig)


def hanger_panel(ax, as_built, title):
    """One walkway hanger, roof at top, fourth-floor box beam mid-height,
    second-floor box beam at the bottom."""
    ground_hatch(ax, -1.3, 1.3, 4.6, below=False, n=8)
    ax.text(1.45, 4.62, "roof", ha="left", va="center", color=INK, fontsize=FS - 1)
    bw, bh = 1.6, 0.36
    y4, y2 = 2.4, 0.3
    for y, name in ((y4, "4th-floor box beam"), (y2, "2nd-floor box beam")):
        ax.add_patch(Rectangle((-bw / 2, y - bh / 2), bw, bh, fc=FILL, ec=INK,
                               lw=1.4, zorder=3))
        ax.text(bw / 2 + 0.12, y + 0.02, name, ha="left", va="center", color=INK,
                fontsize=FS - 1)
    rw = 0.09
    xw = -0.74  # where each walkway load is drawn

    def nut(x, ytop):
        ax.add_patch(Rectangle((x - 0.16, ytop - 0.14), 0.32, 0.14, fc="white",
                               ec=INK, lw=1.2, zorder=5))

    if not as_built:
        ax.add_patch(Rectangle((-rw / 2, y2 - bh / 2 - 0.25), rw,
                               4.6 - (y2 - bh / 2 - 0.25), fc="white", ec=INK,
                               lw=1.2, zorder=4))
        for y in (y4, y2):
            nut(0.0, y - bh / 2)
            ax.text(-0.24, y - bh / 2 - 0.30, "nut", ha="right", va="center",
                    color=INK, fontsize=FS - 2)
        ax.text(0.14, 3.55, "one rod,\ncontinuous", ha="left", va="center",
                color=INK, fontsize=FS - 1)
    else:
        ax.add_patch(Rectangle((-rw / 2, y4 - bh / 2 - 0.25), rw,
                               4.6 - (y4 - bh / 2 - 0.25), fc="white", ec=INK,
                               lw=1.2, zorder=4))
        nut(0.0, y4 - bh / 2)
        ax.text(-0.24, y4 - bh / 2 - 0.30, "nut", ha="right", va="center",
                color=INK, fontsize=FS - 2)
        xo = 0.45
        ax.add_patch(Rectangle((xo - rw / 2, y2 - bh / 2 - 0.25), rw,
                               (y4 + bh / 2 + 0.25) - (y2 - bh / 2 - 0.25),
                               fc="white", ec=INK, lw=1.2, zorder=4))
        nut(xo, y2 - bh / 2)
        ax.add_patch(Rectangle((xo - 0.16, y4 + bh / 2), 0.32, 0.14, fc="white",
                               ec=INK, lw=1.2, zorder=5))
        ax.text(xo + 0.24, y2 - bh / 2 - 0.30, "nut", ha="left", va="center",
                color=INK, fontsize=FS - 2)
        ax.text(0.14, 3.75, "upper rod", ha="left", va="center", color=INK,
                fontsize=FS - 1)
        ax.text(xo + 0.14, 1.35, "lower rod", ha="left", va="center", color=INK,
                fontsize=FS - 1)
        yd = y4 + bh / 2 + 0.62
        for x in (0.0, xo):
            ax.plot([x, x], [y4 + bh / 2 + 0.20, yd], color=DIM, lw=0.8, zorder=2)
        ax.add_patch(FancyArrowPatch((0.0, yd), (xo, yd), arrowstyle="<|-|>",
                                     mutation_scale=9, lw=1.0, color=DIM,
                                     shrinkA=0, shrinkB=0, zorder=3))
        ax.text(xo + 0.16, yd, "100 mm offset", ha="left", va="center", color=INK,
                fontsize=FS - 2)
    for y in (y4, y2):
        force(ax, (xw, y - bh / 2 - 0.75), (xw, y - bh / 2 - 0.02), "",
              color=LOAD, lw=1.8)
        ax.text(xw - 0.12, y - bh / 2 - 0.42, "W", ha="right", va="center",
                color=LOAD, fontsize=FS)
    ax.text(0, -0.75, title, ha="center", va="top", color=INK, fontsize=FS)
    clean(ax, (-1.6, 3.3), (-1.15, 5.1))


def hw2_p5_hyatt():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 5.0))
    hanger_panel(a1, False, "as designed")
    hanger_panel(a2, True, "as built")
    fig.savefig(OUT / "hw2-p5-hyatt.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Solution figures
# ----------------------------------------------------------------------

def sol_p1_shear_distribution():
    """Shear stress against radius for the solid bar and the tube, both at
    T = 136 N m. Stress is linear in r, so the solid bar's inner core
    (r < 5 mm) is lightly stressed and close to the axis."""
    T = 136e3  # N mm
    J_s = np.pi * 20 ** 4 / 32
    J_t = np.pi * (25 ** 4 - 21 ** 4) / 32
    k_s, k_t = T / J_s, T / J_t  # MPa per mm of radius
    fig, ax = plt.subplots(figsize=(7.4, 3.8))
    # solid bar, core shaded
    r = np.linspace(0, 10, 50)
    ax.plot(r, k_s * r, color=INK, lw=2.0)
    rc = np.linspace(0, 5, 30)
    ax.fill_between(rc, k_s * rc, color=REACT, alpha=0.18, lw=0)
    ax.fill_between(np.linspace(5, 10, 30), k_s * np.linspace(5, 10, 30),
                    color=INK, alpha=0.08, lw=0)
    ax.annotate("core: 1/16 of T", xy=(3.4, 12),
                xytext=(0.6, 62), color=REACT, ha="left", va="bottom",
                fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-|>", color=REACT, lw=1.0))
    ax.text(9.7, k_s * 10 + 3, "solid bar\n86.6 MPa", color=INK, ha="right",
            va="bottom", fontsize=FS - 1)
    # tube: stress only in the wall, on the same line through the origin
    rt = np.linspace(10.5, 12.5, 20)
    ax.plot([0, 10.5], [0, k_t * 10.5], color=LOAD, lw=1.0, ls=(0, (4, 3)))
    ax.plot(rt, k_t * rt, color=LOAD, lw=2.4)
    ax.fill_between(rt, k_t * rt, color=LOAD, alpha=0.18, lw=0)
    ax.text(12.6, k_t * 12.5 + 3, "tube wall\n88.3 MPa", color=LOAD, ha="left",
            va="bottom", fontsize=FS - 1)
    ax.set_xlabel("radius r (mm)")
    ax.set_ylabel("τ (MPa)")
    ax.set_xlim(0, 15.5)
    ax.set_ylim(0, 112)
    ax.set_xticks([0, 5, 10, 10.5, 12.5])
    ax.set_xticklabels(["0", "5", "10", "", "12.5"])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)
    fig.savefig(OUT / "sol-p1-shear-distribution.png")
    plt.close(fig)


def sol_p2_mohr():
    fig = plt.figure(figsize=(14.5, 4.0))
    gs = fig.add_gridspec(1, 4, width_ratios=[1, 1.75, 1, 1.4])
    ax1 = fig.add_subplot(gs[0])
    axm = fig.add_subplot(gs[1])
    ax2 = fig.add_subplot(gs[2])
    ax3 = fig.add_subplot(gs[3])

    stress_element(ax1, 0, 0, 1.0, sx="40 MPa", sy="−20 MPa", sx_out=True,
                   sy_out=False, txy="16 MPa cw", tau_cw=True, color=INK,
                   sy_dxy=(0.12, 0.62), t_dxy=(0.08, -0.30))
    axis_triad(ax1, -1.45, -1.45)
    ax1.text(0.2, -1.75, "given element", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax1, (-1.7, 2.3), (-2.6, 1.9))

    mohr_circle(axm, 40, -20, 16, labels={
        "X": (44, 30, "left"), "Y": (-24, -30, "right"),
        "C": (-52, -40, "left"), "R": (-52, -48, "left"),
        "s1": (46, -10, "left"), "s2": (-27, -10, "right"),
        "tmax": (13, 44, "left"), "arc": (58, 17, "left")})

    # principal element: 14.0 degrees clockwise = -14 in the helper's ccw angle
    stress_element(ax2, 0, 0, 1.0, sx="$σ_1$ = 44", sy="$σ_2$ = −24",
                   sx_out=True, sy_out=False, angle=-14.0, color=REACT,
                   sx_dxy=(0.02, -0.32), sy_dxy=(0.15, 0.55))
    ax2.plot([0.58, 1.25], [0, 0], color=DIM, lw=0.9, ls=(0, (5, 3)))
    ax2.add_patch(Arc((0, 0), 2.76, 2.76, angle=0, theta1=-14.0, theta2=0,
                      color=DIM, lw=1.2))
    ax2.text(0.95, -0.95, "$φ_p$ = 14.0° cw", color=INK, ha="left", va="top",
             fontsize=FS - 1)
    ax2.text(0, -1.75, "principal element", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax2, (-1.7, 2.3), (-2.6, 1.9))

    # maximum-shear element: the face whose normal is 31.0 degrees
    # counterclockwise from x maps to the top of the circle (2 x 31.0 = 62.0
    # degrees counterclockwise from X at 28.1 degrees above the axis), so it
    # carries the 34 MPa clockwise shear. The same square seen from its face
    # at 59.0 degrees clockwise carries counterclockwise shear there, which is
    # why the element is drawn at +31 with tau_cw=True and not at -59 with
    # tau_cw=True. The values are listed beside it rather than on the arrows.
    stress_element(ax3, 0, 0, 1.0, sx="", sy="", sx_out=True, sy_out=True,
                   txy="", tau_cw=True, angle=31.0, color=REACT, gap=0.34,
                   alen=0.45)
    ax3.plot([0.72, 1.55], [0, 0], color=DIM, lw=0.9, ls=(0, (5, 3)))
    ax3.add_patch(Arc((0, 0), 2.9, 2.9, angle=0, theta1=0, theta2=31.0,
                      color=DIM, lw=1.2))
    ax3.text(1.75, 1.15, "σ = 10 MPa,", color=REACT, ha="left",
             va="center", fontsize=FS - 1)
    ax3.text(1.75, 0.70, "every face", color=REACT, ha="left",
             va="center", fontsize=FS - 1)
    ax3.text(1.75, 0.20, "τ = 34 MPa", color=REACT, ha="left", va="center",
             fontsize=FS - 1)
    ax3.text(1.75, -0.35, "31.0° ccw", color=INK, ha="left", va="center",
             fontsize=FS - 1)
    ax3.text(0.9, -1.75, "maximum-shear element", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    ax3.text(0.9, -2.3, "45° ccw from principal", ha="center", va="top",
             color=DIM, fontsize=FS - 2)
    clean(ax3, (-1.9, 3.8), (-2.9, 1.9))
    fig.savefig(OUT / "sol-p2-mohr.png")
    plt.close(fig)


def sol_p3_element_mohr():
    fig = plt.figure(figsize=(9.4, 3.9))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.8])
    ax1 = fig.add_subplot(gs[0])
    axm = fig.add_subplot(gs[1])
    stress_element(ax1, 0, 0, 1.0, sx="$σ_x$ = 39.8 MPa", sy=None, sx_out=True,
                   txy="τ = 29.8 MPa", tau_cw=True, color=INK, t_dxy=(0.08, -0.30))
    ax1.text(0.0, 0.95, "$σ_y$ = 0", ha="center", va="bottom", color=INK,
             fontsize=FS - 1)
    axis_triad(ax1, -1.45, -1.45)
    ax1.text(0.2, -1.75, "surface element", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    ax1.text(0.2, -2.05, "x along the screw", ha="center", va="top", color=DIM,
             fontsize=FS - 2)
    clean(ax1, (-1.7, 2.6), (-2.6, 1.9))
    mohr_circle(axm, 39.79, 0.0, 29.84, fmt=".1f", labels={
        "X": (44, 42, "left"), "Y": (-4, -36, "right"),
        "C": (-36, -46, "left"), "R": (-36, -54, "left"),
        "s1": (60, -10, "left"), "s2": (-19, -10, "right"),
        "tmax": (-4, 44, "right"), "arc": (70, 30, "left")})
    fig.savefig(OUT / "sol-p3-element-mohr.png")
    plt.close(fig)


def sol_p4_vm_diagrams():
    fig, (axl, axv, axm) = plt.subplots(
        3, 1, figsize=(7.2, 7.0), sharex=True,
        gridspec_kw={"height_ratios": [0.9, 1, 1], "hspace": 0.12})

    t = 0.14
    axl.add_patch(Rectangle((-0.25, -t / 2), 4.55, t, fc=FILL, ec=INK, lw=1.2))
    force(axl, (1.5, 0.08), (1.5, 0.75), "3.0 kN", color=LOAD, dx=0.08, dy=0.05,
          ha="left", fs=FS - 1)
    force(axl, (4.0, 0.08), (4.0, 0.75), "1.8 kN", color=LOAD, dx=0.08, dy=0.05,
          ha="left", fs=FS - 1)
    force(axl, (0.0, -0.08), (0.0, -0.75), "$R_A$ = 0.9 kN", color=REACT, dx=0.08,
          dy=-0.05, ha="left", va="top", fs=FS - 1)
    force(axl, (3.0, -0.08), (3.0, -0.75), "$R_B$ = 3.9 kN", color=REACT, dx=0.08,
          dy=-0.05, ha="left", va="top", fs=FS - 1)
    for x, name in ((0.0, "A"), (1.5, "G"), (3.0, "B"), (4.0, "C")):
        axl.text(x - 0.12, 0.16, name, ha="right", va="bottom", color=INK,
                 fontweight="bold", fontsize=FS - 1)
    axl.set_ylim(-1.15, 1.25)
    axl.axis("off")

    xs = [0, 0, 1.5, 1.5, 3.0, 3.0, 4.0, 4.0]
    vs = [0, 0.9, 0.9, -2.1, -2.1, 1.8, 1.8, 0]
    axv.plot(xs, vs, color=INK, lw=2.0)
    axv.fill_between([0, 1.5], [0.9, 0.9], color=LOAD, alpha=0.12, lw=0)
    axv.fill_between([1.5, 3.0], [-2.1, -2.1], color=LOAD, alpha=0.12, lw=0)
    axv.fill_between([3.0, 4.0], [1.8, 1.8], color=LOAD, alpha=0.12, lw=0)
    axv.axhline(0, color=DIM, lw=0.9)
    axv.text(0.75, 1.05, "+0.9 kN", ha="center", va="bottom", color=INK,
             fontsize=FS - 1)
    axv.text(2.25, -2.3, "−2.1 kN", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    axv.text(3.5, 1.95, "+1.8 kN", ha="center", va="bottom", color=INK,
             fontsize=FS - 1)
    axv.text(4.08, 0.45, "closes at C", ha="left", va="center", color=REACT,
             fontsize=FS - 2)
    axv.set_ylabel("V (kN)")
    axv.set_ylim(-3.1, 2.9)
    axv.set_yticks([-2.1, 0, 0.9, 1.8])

    xm = [0, 1.5, 3.0, 4.0]
    ms = [0, 135, -180, 0]
    axm.plot(xm, ms, color=INK, lw=2.0)
    axm.fill_between(xm, ms, color=LOAD, alpha=0.12, lw=0)
    axm.axhline(0, color=DIM, lw=0.9)
    axm.plot([1.5], [135], "o", color=INK, ms=4)
    axm.text(1.5, 155, "+135 N·m, gear", ha="center", va="bottom", color=INK,
             fontsize=FS - 1)
    axm.plot([3.0], [-180], "o", color=REACT, ms=5)
    axm.text(2.9, -215, "−180 N·m at B", ha="right", va="top", color=REACT,
             fontsize=FS - 1)
    axm.text(2.9, -262, "largest", ha="right", va="top", color=REACT,
             fontsize=FS - 2)
    axm.plot([2.143], [0], "o", color=REACT, ms=4)
    axm.text(2.2, 40, "M=0 at 214 mm", ha="left", va="bottom", color=REACT,
             fontsize=FS - 2)
    axm.set_ylabel("M (N·m)")
    axm.set_xlabel("x (mm)")
    axm.set_ylim(-360, 300)
    axm.set_yticks([-180, 0, 135])
    axm.set_xticks([0, 1.5, 3.0, 4.0])
    axm.set_xticklabels(["0", "150", "300", "400"])

    for ax in (axv, axm):
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.tick_params(labelsize=FS - 2)
    fig.align_ylabels((axv, axm))
    fig.savefig(OUT / "sol-p4-vm-diagrams.png")
    plt.close(fig)


def sol_p5_fbd():
    """Free bodies for Problem 5, every rod force drawn as tension pulling
    away from the body (a nut bearing on the beam is the rod pulling on it).
    Panels: the fourth-floor box beam as designed, as built, and the upper
    rod cut above the fourth floor (the same in both designs)."""
    fig, (a1, a2, a3) = plt.subplots(
        1, 3, figsize=(12.6, 4.2), gridspec_kw={"width_ratios": [1, 1, 0.9]})
    bw, bh = 2.9, 0.4
    for ax, as_built in ((a1, False), (a2, True)):
        ax.add_patch(Rectangle((-bw / 2, -bh / 2), bw, bh, fc=FILL, ec=INK, lw=1.4,
                               zorder=3))
        ax.text(0, 0.0, "4th-floor box beam", ha="center", va="center", color=INK,
                fontsize=FS - 2)
        # this walkway's load, hung from the beam
        force(ax, (-1.0, -bh / 2 - 1.05), (-1.0, -bh / 2 - 0.05), "", color=LOAD,
              lw=1.8)
        ax.text(-1.12, -0.72, "W = 90 kN", ha="right", va="center", color=LOAD,
                fontsize=FS - 1)
        ax.text(-1.12, -0.98, "this walkway", ha="right", va="center", color=LOAD,
                fontsize=FS - 2)
        # upper rod, through its nut, pulls the beam up
        force(ax, (0.0, bh / 2 + 1.05), (0.0, bh / 2 + 0.05), "", color=REACT,
              lw=2.0)
        up = "W = 90 kN" if not as_built else "2W = 180 kN"
        ax.text(0.12, 0.95, up, ha="left", va="center",
                color=REACT, fontsize=FS - 1)
        ax.text(0.12, 0.70, "upper rod, via nut", ha="left", va="center",
                color=REACT, fontsize=FS - 2)
        if not as_built:
            ax.plot([0.0, 0.0], [-1.3, -bh / 2], color=DIM, lw=1.0, ls=(0, (4, 3)))
            ax.text(0.12, -0.72, "rod continues down", ha="left", va="center",
                    color=DIM, fontsize=FS - 2)
            ax.text(0.12, -0.95, "(no force here)", ha="left", va="center",
                    color=DIM, fontsize=FS - 2)
            ax.text(0, -1.6, "as designed", ha="center", va="top", color=INK,
                    fontsize=FS)
        else:
            # the lower rod hangs from this beam and pulls it down
            force(ax, (0.7, -bh / 2 - 1.05), (0.7, -bh / 2 - 0.05), "",
                  color=LOAD, lw=1.8)
            ax.text(0.82, -0.72, "W = 90 kN", ha="left", va="center",
                    color=LOAD, fontsize=FS - 1)
            ax.text(0.82, -0.98, "lower rod", ha="left", va="center",
                    color=LOAD, fontsize=FS - 2)
            ax.text(0, -1.6, "as built", ha="center", va="top", color=INK,
                    fontsize=FS)
        clean(ax, (-2.9, 3.5), (-2.1, 1.7))

    # upper rod cut above the fourth floor: everything below hangs from it
    ax = a3
    ax.add_patch(Rectangle((-0.05, -0.2), 0.1, 1.2, fc="white", ec=INK, lw=1.2,
                           zorder=4))
    ax.plot([-0.25, 0.25], [1.0, 1.0], color=INK, lw=1.0, ls=(0, (3, 2)))
    force(ax, (0.0, 1.9), (0.0, 1.02), "", color=REACT, lw=2.0)
    ax.text(0.14, 1.55, "2W = 180 kN", ha="left", va="center", color=REACT,
            fontsize=FS - 1)
    ax.add_patch(Rectangle((-0.9, -0.55), 1.8, 0.35, fc=FILL, ec=INK, lw=1.2,
                           zorder=3))
    ax.text(0, -0.375, "both walkways", ha="center", va="center", color=INK,
            fontsize=FS - 2)
    for x, lab in ((-0.55, "W"), (0.55, "W")):
        force(ax, (x, -1.35), (x, -0.57), "", color=LOAD, lw=1.8)
        ax.text(x + 0.1, -1.05, lab, ha="left", va="center", color=LOAD,
                fontsize=FS)
    ax.text(0, -1.6, "upper rod, cut", ha="center", va="top", color=INK,
            fontsize=FS)
    ax.text(0, -1.9, "both designs", ha="center", va="top", color=DIM,
            fontsize=FS - 2)
    clean(ax, (-1.6, 2.4), (-2.1, 2.1))
    fig.savefig(OUT / "sol-p5-fbd.png")
    plt.close(fig)


if __name__ == "__main__":
    hw2_p1_spindle_sections()
    hw2_p2_element()
    hw2_p3_vise()
    hw2_p4_shaft()
    hw2_p5_hyatt()
    sol_p1_shear_distribution()
    sol_p2_mohr()
    sol_p3_element_mohr()
    sol_p4_vm_diagrams()
    sol_p5_fbd()
    print("wrote figures to", OUT)
