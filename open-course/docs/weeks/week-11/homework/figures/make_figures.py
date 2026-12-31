#!/usr/bin/env python3
"""Draw the figures for Homework 10 and its solution guide.

Run from any directory:  python make_figures.py
Writes PNG files next to this script. Every number drawn on a solution figure
is computed below from the statement's inputs, so regenerate after any change
to the problem numbers and the figures and the text cannot disagree.

Statement figures:  hw10-p1-sprocket-hub, hw10-p3-cclamp, hw10-p4-shook
Solution figures:   sol-p1-interference, sol-p2-bore-element,
                    sol-p2-design-window, sol-p3-fbd-stress, sol-p4-fbd-stress

Reorganized 2026-10-22 (issue 427): every problem moved down one number
when the Lamé pump-cylinder problem went to Homework 9, so its two figures
are drawn by the Week 10 generator now. Problem 5's figure,
hw10-p5-stem-bolt.png, is drawn by the Week 12 generator, which writes it
into this folder (its docstring says why). Problem 2 has no statement
figure; it continues Problem 1's fit.

Style (the course figure conventions): black ink for geometry, gray for
dimension lines, blue for applied loads and pressures, red for internal loads
and results. Every arrow is labeled in text, so color never carries meaning
alone. No titles or caption sentences are drawn into an image; the caption
lives under the image in the markdown.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent

INK = "#111827"      # geometry, primary text
DIM = "#6b7280"      # dimension and extension lines
LOAD = "#1d4ed8"     # applied loads and pressures (blue)
REACT = "#b91c1c"    # internal loads and results (red)
FILL = "#e5e7eb"     # member fill
FS = 11              # base font size

plt.rcParams.update({
    "font.size": FS,
    "font.family": "DejaVu Sans",
    "mathtext.default": "it",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})

# ----------------------------------------------------------------------
# Problem inputs (the statement's numbers) and the results drawn from them
# ----------------------------------------------------------------------

# Problems 1 and 2: sprocket hub on a solid shaft, same steel
E = 207_000.0                                   # MPa
P1_R, P1_RO = 5.0, 15.0                         # mm
P1_DD = 0.020                                   # diametral interference, mm
P1_DELTA = P1_DD / 2                            # radial, Shigley's delta
P1_P = E * P1_DELTA * (P1_RO**2 - P1_R**2) / (2 * P1_R * P1_RO**2)
P2_SY, P2_F, P2_L, P2_D = 530.0, 0.15, 15.0, 10.0
P2_T_RATED = 15.0                               # N m
P2_BAND = (0.010, 0.030)                        # drawing tolerance, mm


def vm(s1, s2, s3=0.0):
    return np.sqrt(((s1 - s2)**2 + (s2 - s3)**2 + (s3 - s1)**2) / 2)


P2_ST = P1_P * (P1_RO**2 + P1_R**2) / (P1_RO**2 - P1_R**2)
P2_VM = vm(P2_ST, -P1_P)
P2_TMAX = np.pi / 2 * P2_F * P1_P * P2_L * P2_D**2 / 1000     # N m

# Problem 3: C-clamp frame
P3_F, P3_B, P3_H, P3_RI, P3_RO, P3_ARM_INNER = 2000.0, 8.0, 20.0, 10.0, 30.0, 40.0
P3_RC = (P3_RI + P3_RO) / 2
P3_RN = P3_H / np.log(P3_RO / P3_RI)
P3_E = P3_RC - P3_RN
P3_A = P3_B * P3_H
P3_M = P3_F * (P3_ARM_INNER + P3_RC - P3_RI)                 # N mm

# Problem 4: swing S-hook
P4_F, P4_C, P4_RC = 900.0, 4.0, 12.0
P4_RI, P4_RO = P4_RC - P4_C, P4_RC + P4_C
P4_RN = (P4_RC + np.sqrt(P4_RC**2 - P4_C**2)) / 2
P4_E = P4_RC - P4_RN
P4_A = np.pi * P4_C**2
P4_M = P4_F * P4_RC


def curved_sigma(r, M, F, A, e, rn):
    """Curved-beam bending (opening moment positive) plus F/A."""
    return M * (rn - r) / (A * e * r) + F / A


# ----------------------------------------------------------------------
# Drawing helpers
# ----------------------------------------------------------------------

def clean(ax, xlim=None, ylim=None):
    ax.set_aspect("equal")
    ax.axis("off")
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)


def arrow(ax, tail, tip, color=LOAD, lw=2.0, ms=14, style="-|>", z=6):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle=style,
                                 mutation_scale=ms, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=z))


def leader(ax, xy, text_xy, text, ha="left", va="center", fs=FS - 1):
    ax.annotate(text, xy=xy, xytext=text_xy, color=INK, ha=ha, va=va,
                fontsize=fs, zorder=6,
                arrowprops=dict(arrowstyle="-|>", color=DIM, lw=1.0,
                                mutation_scale=11))


def dim_h(ax, x0, x1, y, text, text_dy=-0.08, ext_y=None, fs=FS - 1):
    if ext_y is not None:
        for x in (x0, x1):
            ax.plot([x, x], [ext_y, y], color=DIM, lw=0.8, zorder=2)
    arrow(ax, (x0, y), (x1, y), color=DIM, lw=1.0, ms=10, style="<|-|>", z=3)
    ax.text((x0 + x1) / 2, y + text_dy, text, color=INK, ha="center",
            va="top" if text_dy < 0 else "bottom", fontsize=fs, zorder=3)


def dim_v(ax, y0, y1, x, text, text_dx=0.06, ha="left", fs=FS - 1, ext_x=None):
    if ext_x is not None:
        for y in (y0, y1):
            ax.plot([ext_x, x], [y, y], color=DIM, lw=0.8, zorder=2)
    arrow(ax, (x, y0), (x, y1), color=DIM, lw=1.0, ms=10, style="<|-|>", z=3)
    ax.text(x + text_dx, (y0 + y1) / 2, text, color=INK, ha=ha,
            va="center", fontsize=fs, zorder=3)


def moment_arrow(ax, center, radius, start, end, color=REACT, label="",
                 label_xy=None, ha="left", cw=True):
    """Curved moment arrow from angle start to end (degrees)."""
    th = np.radians(np.linspace(start, end, 40))
    x = center[0] + radius * np.cos(th)
    y = center[1] + radius * np.sin(th)
    ax.plot(x[:-3], y[:-3], color=color, lw=1.8, zorder=6)
    arrow(ax, (x[-4], y[-4]), (x[-1], y[-1]), color=color, lw=1.8, ms=13)
    if label:
        ax.text(*label_xy, label, color=color, ha=ha, va="center",
                fontsize=FS - 1, zorder=7)


def rod_outline(path, c):
    """Outline of a round rod of radius c bent along a centerline path."""
    t = np.gradient(path, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    nrm = np.column_stack([-t[:, 1], t[:, 0]])
    return np.vstack([path + c * nrm, (path - c * nrm)[::-1]])


def plot_axes_style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)


# ----------------------------------------------------------------------
# Statement figures
# ----------------------------------------------------------------------

def hw10_p1_sprocket_hub():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.8, 3.5),
                                   gridspec_kw={"width_ratios": [1.35, 1]})
    # left: side section, hub block with the shaft through it
    # (1 unit = 20 mm: shaft 10 mm, hub 30 mm across and 15 mm long)
    ax1.add_patch(Rectangle((-0.375, -0.75), 0.75, 1.5, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    # sprocket teeth hinted as a thin plate on the hub
    ax1.add_patch(Rectangle((-0.12, 0.75), 0.24, 0.55, fc=FILL, ec=INK,
                            lw=1.2, zorder=3))
    ax1.add_patch(Rectangle((-0.12, -1.30), 0.24, 0.55, fc=FILL, ec=INK,
                            lw=1.2, zorder=3))
    ax1.add_patch(Rectangle((-2.0, -0.25), 3.6, 0.5, fc="white", ec=INK,
                            lw=1.4, zorder=4))
    ax1.plot([-2.1, 1.7], [0, 0], color=DIM, lw=0.8, ls=(0, (6, 3)), zorder=5)
    ax1.text(-2.05, 0.35, "gearmotor\noutput shaft", ha="left", va="bottom",
             color=INK, fontsize=FS - 1)
    leader(ax1, (0.375, 0.5), (0.85, 1.0), "sprocket hub")
    dim_h(ax1, -0.375, 0.375, -1.65, "$l$ = 15 mm", ext_y=-0.8)
    clean(ax1, (-2.2, 2.3), (-2.05, 1.8))

    # right: end view, shaft inside the hub (sprocket teeth not drawn)
    ax2.add_patch(Circle((0, 0), 1.5, fc=FILL, ec=INK, lw=1.4, zorder=3))
    ax2.add_patch(Circle((0, 0), 0.5, fc="white", ec=INK, lw=1.4, zorder=4))
    ax2.plot([-1.7, 1.7], [0, 0], color=DIM, lw=0.8, ls=(0, (6, 3)), zorder=2)
    dim_h(ax2, -0.5, 0.5, 0.85, "$d$ = 10 mm", text_dy=0.07, ext_y=0.1)
    dim_h(ax2, -1.5, 1.5, -1.85, "hub OD = 30 mm", text_dy=-0.09, ext_y=-1.0)
    ax2.text(0, 1.75, "diametral interference\n0.020 mm", ha="center",
             va="bottom", color=REACT, fontsize=FS - 1)
    clean(ax2, (-2.3, 2.3), (-2.5, 2.9))
    fig.savefig(OUT / "hw10-p1-sprocket-hub.png")
    plt.close(fig)


def c_outline(ri, ro, arm, a0=90, a1=270):
    """Outline of a C-frame (or its upper half when a1 = 180): an annular
    arc from a0 to a1 degrees with straight arms of length arm."""
    t_out = np.radians(np.linspace(a0, a1, 80))
    t_in = t_out[::-1]
    pts = [(arm, ro)] + list(zip(ro * np.cos(t_out), ro * np.sin(t_out)))
    if a1 >= 270:
        pts += [(arm, -ro), (arm, -ri)]
    pts += list(zip(ri * np.cos(t_in), ri * np.sin(t_in)))
    pts += [(arm, ri)]
    return np.array(pts)


def _cclamp_frame(ax, ri=0.4, ro=1.2, arm=1.9):
    ax.add_patch(Polygon(c_outline(ri, ro, arm), closed=True, fc=FILL,
                         ec=INK, lw=1.4, zorder=3))


def hw10_p3_cclamp():
    # Plot scale: ri = 0.4 units = 10 mm, so 1 unit = 25 mm. The screw
    # centerline is 40 mm (1.6 units) from the inner surface at x = -0.4.
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.2, 3.7),
                                   gridspec_kw={"width_ratios": [1.3, 1]})
    ri, ro = 0.4, 1.2
    xs = -ri + P3_ARM_INNER / 25.0
    _cclamp_frame(ax1, ri, ro)
    ax1.plot([xs, xs], [-1.55, 1.55], color=DIM, lw=0.8, ls=(0, (6, 3)),
             zorder=2)
    # the workpiece pushes the two jaws apart: forces on the frame
    arrow(ax1, (xs, 0.04), (xs, ri), color=LOAD, lw=2.2, ms=15)
    arrow(ax1, (xs, -0.04), (xs, -ri), color=LOAD, lw=2.2, ms=15)
    ax1.text(xs + 0.12, 0.2, "$F$ = 2.0 kN", color=LOAD, ha="left",
             va="center", fontsize=FS - 1, zorder=7)
    ax1.text(xs + 0.12, -0.2, "$F$ = 2.0 kN", color=LOAD, ha="left",
             va="center", fontsize=FS - 1, zorder=7)
    ax1.text(2.05, 1.35, "screw\ncenterline", ha="left", va="center",
             color=INK, fontsize=FS - 1)
    ax1.plot([xs + 0.02, 2.0], [1.45, 1.4], color=DIM, lw=0.8)
    ax1.plot([-1.32, -0.28], [0, 0], color=REACT, lw=1.2, ls=(0, (4, 2)),
             zorder=5)
    ax1.text(-1.42, 0, "section\nA-A", ha="right", va="center",
             color=REACT, fontsize=FS - 1)
    dim_h(ax1, -ri, xs, -1.75, "40 mm", ext_y=-1.3)
    clean(ax1, (-2.4, 3.0), (-2.15, 1.75))

    # right: section A-A with radii from the center of curvature, to
    # scale (1 unit = 20 mm): h = 20 mm is radial, b = 8 mm out of the plane
    ax2.add_patch(Rectangle((-1.5, -0.2), 1.0, 0.4, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    ax2.plot([0, 0], [-0.35, 0.35], color=INK, lw=1.0)
    ax2.plot([-0.12, 0.12], [0, 0], color=INK, lw=1.0)
    ax2.text(0.18, 0.0, "center of\ncurvature", ha="left", va="center",
             color=INK, fontsize=FS - 1)
    dim_h(ax2, -0.5, 0, 0.5, "$r_i$ = 10 mm", text_dy=0.06, ext_y=0.22)
    dim_h(ax2, -1.5, -0.5, -0.45, "$h$ = 20 mm", text_dy=-0.08,
          ext_y=-0.22)
    dim_h(ax2, -1.5, 0, 1.05, "$r_o$ = 30 mm", text_dy=0.06, ext_y=0.22)
    dim_v(ax2, -0.2, 0.2, -1.75, "$b$ = 8 mm", text_dx=-0.08, ha="right",
          ext_x=-1.52)
    ax2.text(-0.75, -0.95, "section A-A", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-3.0, 1.7), (-1.4, 1.5))
    fig.savefig(OUT / "hw10-p3-cclamp.png")
    plt.close(fig)


def hw10_p4_shook():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.8),
                                   gridspec_kw={"width_ratios": [1.15, 1]})
    rc = 0.7
    th_top = np.linspace(np.radians(150), np.radians(-90), 90)
    top = np.column_stack([rc * np.cos(th_top), rc + rc * np.sin(th_top)])
    th_bot = np.linspace(np.radians(90), np.radians(330), 90)
    bot = np.column_stack([rc * np.cos(th_bot), -rc + rc * np.sin(th_bot)])
    path = np.vstack([top, bot[1:]])
    c = rc * P4_C / P4_RC                      # rod radius at the same scale
    ax1.add_patch(Polygon(rod_outline(path, c), closed=True, fc=FILL,
                          ec=INK, lw=1.4, zorder=3))
    ax1.plot([0, 0], [-2.25, -rc], color=DIM, lw=0.8, ls=(0, (6, 3)),
             zorder=4)
    ax1.plot(0, -rc, "+", color=INK, ms=9, zorder=5)
    ax1.plot([0.10, 1.0], [-rc + 0.06, -0.12], color=DIM, lw=0.8, zorder=2)
    ax1.text(1.05, -0.08, "center of\ncurvature", ha="left",
             va="center", color=INK, fontsize=FS - 1)
    arrow(ax1, (0, -2 * rc - c - 0.03), (0, -2.6), color=LOAD, lw=2.2,
          ms=16)
    ax1.text(0.15, -2.25, "$F$ = 900 N", color=LOAD, ha="left",
             va="center", fontsize=FS - 1)
    th = np.radians(210)
    ax1.plot([0, rc * np.cos(th)], [-rc, -rc + rc * np.sin(th)], color=INK,
             lw=0.9, zorder=5)
    ax1.plot([rc * np.cos(th), -1.05], [-rc + rc * np.sin(th), -1.35],
             color=DIM, lw=0.8, zorder=2)
    ax1.text(-1.1, -1.38, "$r_c$ = 12 mm", ha="right", va="top", color=INK,
             fontsize=FS - 1)
    ax1.text(-0.85, 1.75, "to the swing\nframe", ha="center", va="bottom",
             color=INK, fontsize=FS - 1)
    clean(ax1, (-2.4, 2.6), (-2.9, 2.5))

    ax2.add_patch(Circle((0, 0), 0.5, fc=FILL, ec=INK, lw=1.4, zorder=3))
    ax2.plot([-0.62, 0.62], [0, 0], color=DIM, lw=0.8, ls=(0, (6, 3)))
    dim_h(ax2, -0.5, 0.5, 0.72, "$d$ = 8 mm", text_dy=0.07, ext_y=0.06)
    ax2.text(0, -0.72, "solid round rod", ha="center",
             va="top", color=INK, fontsize=FS - 1)
    ax2.text(0, -1.25, "$r_i$ = 8 mm", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    ax2.text(0, -1.65, "$r_o$ = 16 mm", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax2, (-1.5, 1.5), (-2.1, 1.3))
    fig.savefig(OUT / "hw10-p4-shook.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Solution figures
# ----------------------------------------------------------------------

def sol_p1_interference():
    """End view, interference exaggerated: the shaft before assembly
    (dashed, radius R + delta) overlaps the hub bore (radius R)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.6))
    R, dl, ro = 0.55, 0.12, 1.4
    for ax in (ax1, ax2):
        ax.add_patch(Circle((0, 0), ro, fc=FILL, ec=INK, lw=1.4, zorder=2))
    # before: bore radius R, shaft outline R + delta
    ax1.add_patch(Circle((0, 0), R, fc="white", ec=INK, lw=1.4, zorder=3))
    ax1.add_patch(Circle((0, 0), R + dl, fc="none", ec=REACT, lw=1.4,
                         ls=(0, (4, 2)), zorder=4))
    ax1.plot([0, R + dl], [0, 0], color=DIM, lw=0.8, zorder=4)
    ax1.text(0.05, 0.12, "$R$", color=INK, fontsize=FS - 1, zorder=5)
    leader(ax1, (R + dl / 2, 0.0), (1.75, 0.95),
           "$\\delta$ = 0.010 mm\n(radial, not to scale)")
    ax1.text(0, -1.65, "before assembly", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax1, (-1.8, 4.0), (-2.0, 1.6))
    # after: one interface radius, pressure p on both parts
    ax2.add_patch(Circle((0, 0), R, fc="white", ec=INK, lw=1.4, zorder=3))
    for k in range(8):
        th = 2 * np.pi * k / 8 + np.pi / 8
        c, s = np.cos(th), np.sin(th)
        arrow(ax2, ((R + 0.02) * c, (R + 0.02) * s),
              ((R + 0.32) * c, (R + 0.32) * s), color=LOAD, lw=1.2, ms=8)
        arrow(ax2, ((R - 0.02) * c, (R - 0.02) * s),
              ((R - 0.30) * c, (R - 0.30) * s), color=LOAD, lw=1.2, ms=8)
    ax2.text(0, 0, "shaft", ha="center", va="center", color=INK,
             fontsize=FS - 2)
    leader(ax2, (0.9 * np.cos(0.4), 0.9 * np.sin(0.4)), (1.75, 0.95),
           "$p$ on both parts")
    ax2.text(0, -1.65, "after assembly", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax2, (-1.8, 4.0), (-2.0, 1.6))
    fig.savefig(OUT / "sol-p1-interference.png")
    plt.close(fig)


def sol_p2_bore_element():
    fig, ax = plt.subplots(figsize=(4.6, 3.4))
    s = 0.5
    ax.add_patch(Rectangle((-s, -s), 2 * s, 2 * s, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    # tangential tension on the left and right faces
    arrow(ax, (s, 0), (s + 0.55, 0), color=REACT)
    arrow(ax, (-s, 0), (-s - 0.55, 0), color=REACT)
    ax.text(s + 0.62, 0.0, f"$\\sigma_t$ = {P2_ST:.0f} MPa", color=REACT,
            ha="left", va="center", fontsize=FS - 1)
    # radial compression on the top and bottom faces
    arrow(ax, (0, s + 0.55), (0, s), color=LOAD)
    arrow(ax, (0, -s - 0.55), (0, -s), color=LOAD)
    ax.text(0.1, s + 0.45, f"$\\sigma_r$ = −{P1_P:.0f} MPa",
            color=LOAD, ha="left", va="center", fontsize=FS - 1)
    clean(ax, (-1.4, 2.6), (-1.6, 1.3))
    fig.savefig(OUT / "sol-p2-bore-element.png")
    plt.close(fig)


def sol_p2_design_window():
    dd = np.linspace(0.0005, 0.035, 300)
    T = P2_TMAX * dd / P1_DD
    n = P2_SY / (P2_VM * dd / P1_DD)
    dmin = P1_DD * P2_T_RATED / P2_TMAX
    lo, hi = P2_BAND
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 5.4), sharex=True)
    for ax in (a1, a2):
        ax.axvspan(lo, hi, color=FILL, zorder=0)
    a1.plot(dd, T, color=INK, lw=2.0)
    a1.axhline(P2_T_RATED, color=LOAD, lw=1.2, ls=(0, (5, 3)))
    a1.text(0.0345, P2_T_RATED - 2, "rated torque 15 N·m", color=LOAD,
            ha="right", va="top", fontsize=FS - 1)
    for x in (dmin, lo):
        y = P2_TMAX * x / P1_DD
        a1.plot([x], [y], "o", color=REACT, ms=5, zorder=5)
    a1.annotate(f"{dmin:.4f} mm: slips below this", (dmin, P2_T_RATED),
                (0.0008, 52), color=REACT, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-|>", color=DIM, lw=0.9))
    a1.annotate(f"{P2_TMAX * lo / P1_DD:.1f} N·m, loosest fit",
                (lo, P2_TMAX * lo / P1_DD), (0.0205, 22), color=REACT,
                fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-|>", color=DIM, lw=0.9))
    a1.set_ylabel("torque the fit holds\n(N·m)")
    a1.set_ylim(0, 120)
    a1.text((lo + hi) / 2, 108, "drawing tolerance band", ha="center",
            color=DIM, fontsize=FS - 1)
    plot_axes_style(a1)
    a2.plot(dd, n, color=INK, lw=2.0)
    a2.axhline(1.0, color=REACT, lw=1.2, ls=(0, (5, 3)))
    a2.text(0.0015, 1.08, "$n$ = 1: bore yields", color=REACT,
            ha="left", va="bottom", fontsize=FS - 1)
    for x in (P1_DD, hi):
        y = P2_SY / (P2_VM * x / P1_DD)
        a2.plot([x], [y], "o", color=REACT, ms=5, zorder=5)
    a2.annotate(f"$n$ = {P2_SY / P2_VM:.2f}, nominal", (P1_DD, P2_SY / P2_VM),
                (0.021, 2.6), color=INK, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-|>", color=DIM, lw=0.9))
    a2.annotate(f"$n$ = {P2_SY / (P2_VM * hi / P1_DD):.2f}, tightest fit",
                (hi, P2_SY / (P2_VM * hi / P1_DD)), (0.0215, 0.35),
                color=REACT, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-|>", color=DIM, lw=0.9))
    a2.set_ylim(0, 4)
    a2.set_ylabel("von Mises factor of\nsafety at the hub bore")
    a2.set_xlabel("diametral interference (mm)")
    a2.set_xlim(0, 0.035)
    plot_axes_style(a2)
    fig.align_ylabels((a1, a2))
    fig.savefig(OUT / "sol-p2-design-window.png")
    plt.close(fig)


def sol_p3_fbd_stress():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.0),
                                   gridspec_kw={"width_ratios": [1.15, 1]})
    # left: free body of the upper half of the frame, cut at A-A
    s = 25.0                                   # mm per plot unit
    ri, ro = P3_RI / s, P3_RO / s
    rc = P3_RC / s
    xs = -ri + P3_ARM_INNER / s
    ax1.add_patch(Polygon(c_outline(ri, ro, 1.9, 90, 180), closed=True,
                          fc=FILL, ec=INK, lw=1.4, zorder=3))
    ax1.plot([-ro, -ri], [0, 0], color=REACT, lw=1.6, zorder=5)
    ax1.plot(0, 0, "+", color=INK, ms=8)
    ax1.text(0.08, -0.08, "center of\ncurvature", fontsize=FS - 2,
             color=INK, va="top")
    # applied load at the jaw, on the screw line
    arrow(ax1, (xs, ri - 0.55), (xs, ri), color=LOAD, lw=2.2, ms=15)
    ax1.text(xs + 0.1, ri - 0.35, "$F$ = 2.0 kN", color=LOAD, ha="left",
             va="center", fontsize=FS - 1)
    # internal loads at the cut, at the centroid r_c
    arrow(ax1, (-rc, 0), (-rc, -0.6), color=REACT, lw=2.2, ms=15)
    ax1.text(-rc - 0.15, -0.68, "2.0 kN\ntension", color=REACT,
             ha="right", va="center", fontsize=FS - 1)
    moment_arrow(ax1, (-rc, 0), 0.34, 340, 200)
    ax1.text(-ro - 0.12, 0.2, f"$M$ = {P3_M / 1000:.0f} N·m",
             color=REACT, ha="right", va="center", fontsize=FS - 1)
    dim_h(ax1, -rc, xs, -1.0, f"{P3_ARM_INNER + P3_RC - P3_RI:.0f} mm, "
          "centroid to screw line", ext_y=-0.68)
    ax1.plot([xs, xs], [ri - 0.6, -1.0], color=DIM, lw=0.8, zorder=2)
    clean(ax1, (-2.9, 2.3), (-1.5, 1.4))

    # right: stress across section A-A
    r = np.linspace(P3_RI, P3_RO, 200)
    sig = curved_sigma(r, P3_M, P3_F, P3_A, P3_E, P3_RN)
    I = P3_B * P3_H**3 / 12
    sig_straight = P3_M * (P3_RC - r) / I + P3_F / P3_A
    ax2.plot(r, sig, color=REACT, lw=2.0, label="curved beam")
    ax2.plot(r, sig_straight, color=DIM, lw=1.4, ls=(0, (5, 3)),
             label="straight beam, $Mc/I + F/A$")
    ax2.axhline(0, color=DIM, lw=0.8)
    ax2.legend(frameon=False, fontsize=FS - 1, loc="upper right")
    si, so = sig[0], sig[-1]
    ax2.plot([P3_RI], [si], "o", color=INK, ms=5)
    ax2.plot([P3_RO], [so], "o", color=INK, ms=5)
    ax2.annotate(f"{si:.0f} MPa", (P3_RI, si), (P3_RI + 0.6, si + 4),
                 fontsize=FS - 1, color=INK)
    ax2.annotate(f"−{abs(so):.0f} MPa", (P3_RO, so), (P3_RO - 0.6, so - 30),
                 fontsize=FS - 1, color=INK, ha="right")
    for x, lab, ha in ((P3_RN, "$r_n$ ", "right"), (P3_RC, " $r_c$", "left")):
        ax2.axvline(x, color=DIM, lw=0.7, ls=":")
        ax2.text(x, -183, lab, ha=ha, va="bottom", fontsize=FS - 1,
                 color=INK)
    ax2.set_xlim(9, 31)
    ax2.set_ylim(-190, 330)
    ax2.set_xticks([10, 20, 30])
    ax2.set_xlabel("radius $r$ (mm), inner fiber to outer fiber")
    ax2.set_ylabel("normal stress on section A-A (MPa)")
    plot_axes_style(ax2)
    fig.savefig(OUT / "sol-p3-fbd-stress.png")
    plt.close(fig)


def sol_p4_fbd_stress():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 4.0),
                                   gridspec_kw={"width_ratios": [1.0, 1.1]})
    rc = 1.0
    c = rc * P4_C / P4_RC                      # rod radius at the same scale
    th = np.radians(np.linspace(180, 330, 90))
    arc = np.column_stack([rc * np.cos(th), rc * np.sin(th)])
    ax1.add_patch(Polygon(rod_outline(arc, c), closed=True, fc=FILL,
                          ec=INK, lw=1.4, zorder=3))
    ax1.plot(0, 0, "+", color=INK, ms=9)
    ax1.plot([-rc - c - 0.1, -rc + c + 0.1], [0, 0], color=REACT, lw=1.6,
             zorder=5)
    ax1.plot([0, 0], [0, -rc], color=DIM, lw=0.8, ls=(0, (6, 3)), zorder=4)
    arrow(ax1, (0, -rc - c - 0.03), (0, -rc - c - 0.8), color=LOAD, lw=2.2,
          ms=15)
    ax1.text(0.1, -rc - c - 0.45, "$F$ = 900 N", color=LOAD, ha="left",
             fontsize=FS - 1, va="center")
    arrow(ax1, (-rc, 0.05), (-rc, 0.85), color=REACT, lw=2.2, ms=15)
    ax1.text(-rc - 0.1, 0.75, "900 N\ntension", color=REACT,
             ha="right", va="center", fontsize=FS - 1)
    moment_arrow(ax1, (-rc, 0), 0.36, 200, 340)
    ax1.text(-rc - 0.42, -0.4, f"$M$ = {P4_M / 1000:.1f} N·m",
             color=REACT, ha="right", va="center", fontsize=FS - 1)
    ax1.plot([-rc, 0], [0.0, 0.0], color=INK, lw=0.9, zorder=4)
    ax1.text(-0.45, 0.06, "$r_c$ = 12 mm", ha="center", va="bottom",
             fontsize=FS - 2, color=INK)
    clean(ax1, (-2.6, 1.6), (-2.4, 1.2))

    r = np.linspace(P4_RI, P4_RO, 200)
    sig = curved_sigma(r, P4_M, P4_F, P4_A, P4_E, P4_RN)
    I = np.pi * (2 * P4_C)**4 / 64
    sig_straight = P4_M * (P4_RC - r) / I + P4_F / P4_A
    ax2.plot(r, sig, color=REACT, lw=2.0, label="curved beam")
    ax2.plot(r, sig_straight, color=DIM, lw=1.4, ls=(0, (5, 3)),
             label="straight beam, $Mc/I + F/A$")
    ax2.axhline(0, color=DIM, lw=0.8)
    ax2.axhline(220, color=INK, lw=1.0, ls=(0, (2, 2)))
    ax2.text(15.9, 226, "$S_y$ = 220 MPa", ha="right", va="bottom",
             fontsize=FS - 1, color=INK)
    ax2.legend(frameon=False, fontsize=FS - 1, loc="upper right")
    si, so = sig[0], sig[-1]
    ax2.plot([P4_RI], [si], "o", color=INK, ms=5)
    ax2.plot([P4_RO], [so], "o", color=INK, ms=5)
    ax2.annotate(f"{si:.0f} MPa", (P4_RI, si), (P4_RI + 0.4, si + 5),
                 fontsize=FS - 1, color=INK)
    ax2.annotate(f"−{abs(so):.0f} MPa", (P4_RO, so), (P4_RO - 0.4, so - 35),
                 fontsize=FS - 1, color=INK, ha="right")
    ax2.set_xlim(7.5, 16.5)
    ax2.set_ylim(-230, 400)
    ax2.set_xticks([8, 12, 16])
    ax2.set_xlabel("radius $r$ (mm), inner fiber to outer fiber")
    ax2.set_ylabel("normal stress at the cut (MPa)")
    plot_axes_style(ax2)
    fig.savefig(OUT / "sol-p4-fbd-stress.png")
    plt.close(fig)


def report():
    """Print every number the figures and the guide rely on."""
    print(f"P1 p = {P1_P:.1f} MPa")
    print(f"P2 sigma_t = {P2_ST:.1f}, von Mises = {P2_VM:.1f}, "
          f"n = {P2_SY / P2_VM:.3f}, T_max = {P2_TMAX:.2f} N m, "
          f"dd_min = {P1_DD * P2_T_RATED / P2_TMAX:.5f} mm")
    si = curved_sigma(P3_RI, P3_M, P3_F, P3_A, P3_E, P3_RN)
    so = curved_sigma(P3_RO, P3_M, P3_F, P3_A, P3_E, P3_RN)
    print(f"P3 r_n = {P3_RN:.4f}, e = {P3_E:.4f}, M = {P3_M:.0f} N mm, "
          f"sigma_i = {si:.1f}, sigma_o = {so:.1f}")
    si = curved_sigma(P4_RI, P4_M, P4_F, P4_A, P4_E, P4_RN)
    so = curved_sigma(P4_RO, P4_M, P4_F, P4_A, P4_E, P4_RN)
    print(f"P4 r_n = {P4_RN:.4f}, e = {P4_E:.4f}, sigma_i = {si:.1f}, "
          f"sigma_o = {so:.1f}, n = {220 / si:.3f}")


if __name__ == "__main__":
    hw10_p1_sprocket_hub()
    hw10_p3_cclamp()
    hw10_p4_shook()
    sol_p1_interference()
    sol_p2_bore_element()
    sol_p2_design_window()
    sol_p3_fbd_stress()
    sol_p4_fbd_stress()
    report()
    print("wrote figures to", OUT)
