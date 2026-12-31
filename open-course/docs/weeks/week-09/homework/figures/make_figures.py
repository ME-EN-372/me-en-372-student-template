#!/usr/bin/env python3
"""Generate the figures for Homework 8 and its solution guide.

Run from any directory:  python make_figures.py
Writes the PNG files next to this script, and only here. Every number drawn
is computed from the constants below, which are the numbers the statement
and the guide use; change a constant, re-run, and re-read the guide.

Style (the HW 1 figure conventions and the solution-guide template): black
ink for geometry, gray for dimension lines, blue for applied loads, red for
results; every arrow text-labeled; no titles baked into the image.
"""

from math import pi, sqrt, log10
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Rectangle

OUT = Path(__file__).resolve().parent

INK = "#111827"      # geometry, primary text
DIM = "#6b7280"      # dimension and extension lines, secondary lines
LOAD = "#1d4ed8"     # applied forces and torques (blue)
REACT = "#b91c1c"    # results (red)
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
# The set's numbers (MPa, N, m unless noted)
# ----------------------------------------------------------------------
SUT, SY = 630.0, 530.0
KA = 3.04 * SUT ** -0.217                      # machined, Table 6-2


def se_for(d_mm):
    """Fully corrected endurance limit, machined 1045 CD, bending, 50 %."""
    return round(KA * (d_mm / 7.62) ** -0.107 * 0.5 * SUT)


def sig32(m, d):
    return 32 * m / (pi * d ** 3) / 1e6


def tau16(t, d):
    return 16 * t / (pi * d ** 3) / 1e6


# Problem 1, bottom-bracket spindle
P1_D, P1_M, P1_T = 0.020, 70.2, 102.0
P1_SE = se_for(20)
P1_SA = sig32(P1_M, P1_D)
P1_TM = tau16(P1_T, P1_D)
P1_SMP = sqrt(3) * P1_TM

# Problem 2, breaker bar
P2_D, P2_F, P2_ARM_T, P2_ARM_M = 0.016, 250.0, 0.250, 0.200
P2_KF, P2_KFS = 1.7, 1.5
P2_SE = se_for(16)
P2_SE99 = 0.814 * P2_SE
_s = sig32(P2_F * P2_ARM_M, P2_D) / 2
_t = tau16(P2_F * P2_ARM_T, P2_D) / 2
P2_SAP = sqrt((P2_KF * _s) ** 2 + 3 * (P2_KFS * _t) ** 2)   # = sigma'_m

# Problem 3, e-bike mid-drive spindle
P3_D, P3_T = 0.020, 60.0
P3_SE = se_for(20)
P3_TAU = tau16(P3_T, P3_D)
P3_SHOULDER = (1.50 * sig32(50.0, P3_D), sqrt(3) * 1.29 * P3_TAU)
P3_GROOVE = (5.0 * sig32(15.0, P3_D), sqrt(3) * 3.0 * P3_TAU)

# Problem 4, cart axle
P4_D, P4_MMIN, P4_MMAX = 0.015, 20.0, 60.0
P4_SE = se_for(15)
P4_SMIN, P4_SMAX = sig32(P4_MMIN, P4_D), sig32(P4_MMAX, P4_D)

# Problem 5, Miner's rule
P5_SE, P5_F = 220.0, 0.862
P5_A = (P5_F * SUT) ** 2 / P5_SE
P5_B = -log10(P5_F * SUT / P5_SE) / 3
P5_BLOCKS = [("jump landings", 400.0), ("rhythm-section hits", 300.0),
             ("chain pull", 180.0)]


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


def arrow(ax, tail, tip, color=LOAD, lw=2.0, ms=14, style="-|>"):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle=style,
                                 mutation_scale=ms, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=6))


def dim_h(ax, x0, x1, y, text, fs=FS - 1, below=True):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    off = -0.06 if below else 0.06
    ax.text((x0 + x1) / 2, y + off, text, color=INK, ha="center",
            va="top" if below else "bottom", fontsize=fs)


def dim_v(ax, y0, y1, x, text, fs=FS - 1, left=False):
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text(x + (-0.07 if left else 0.07), (y0 + y1) / 2, text, color=INK,
            ha="right" if left else "left", va="center", fontsize=fs)


def hatch(ax, x0, x1, y, n=8, below=True):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4, zorder=4)
    s = (x1 - x0) / n
    sgn = -1 if below else 1
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - 0.8 * s], [y, y + sgn * 0.8 * s], color=INK, lw=0.8,
                zorder=4)


def moment_arc(ax, cx, cy, w, h, color=LOAD):
    """Curved moment arrow drawn below a shaft, clear of the geometry."""
    ax.add_patch(Arc((cx, cy), w, h, theta1=200, theta2=340, color=color,
                     lw=1.8, zorder=6))
    t1, t2 = np.radians(328), np.radians(340)
    arrow(ax, (cx + w / 2 * np.cos(t1), cy + h / 2 * np.sin(t1)),
          (cx + w / 2 * np.cos(t2), cy + h / 2 * np.sin(t2)), color=color,
          lw=1.8, ms=12)


def torque_arc(ax, cx, cy, w, h, color=LOAD):
    ax.add_patch(Arc((cx, cy), w, h, theta1=-60, theta2=210, color=color,
                     lw=1.8, zorder=6))
    t1, t2 = np.radians(196), np.radians(210)
    arrow(ax, (cx + w / 2 * np.cos(t1), cy + h / 2 * np.sin(t1)),
          (cx + w / 2 * np.cos(t2), cy + h / 2 * np.sin(t2)), color=color,
          lw=1.8, ms=12)


def goodman_axes(ax, se, xmax=700, ymax=560, extra_se=None):
    """Modified Goodman line (Se to Sut) and the Langer yield line."""
    ax.plot([0, SUT], [se, 0], color=INK, lw=2.0,
            label=f"modified Goodman, $S_e$ = {se:.0f} MPa")
    if extra_se is not None:
        ax.plot([0, SUT], [extra_se, 0], color=INK, lw=1.4, ls=(0, (6, 3)),
                label=f"modified Goodman, $S_e$ = {extra_se:.0f} MPa "
                      "(99 % reliability)")
    ax.plot([0, SY], [SY, 0], color=DIM, lw=1.3, ls=(0, (2, 2)),
            label="Langer line (first-cycle yield)")
    ax.legend(loc="upper right", fontsize=FS - 2, frameon=False)
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel("midrange von Mises stress $\\sigma'_m$ (MPa)")
    ax.set_ylabel("alternating von Mises stress $\\sigma'_a$ (MPa)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)


def load_line(ax, sm, sa, se, color=REACT):
    """Line from the origin through (sm, sa) out to the Goodman line."""
    n = 1 / (sa / se + sm / SUT)
    ax.plot([0, n * sm], [0, n * sa], color=color, lw=1.1, ls=(0, (5, 3)))
    ax.plot([sm], [sa], "o", color=color, ms=7, zorder=6)
    return n


# ----------------------------------------------------------------------
# Statement figures
# ----------------------------------------------------------------------

def hw8_p2_breaker_bar():
    """Plan view of the L-shaped breaker bar, and its repeated load."""
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.9),
                                  gridspec_kw={"width_ratios": [1.25, 1]})
    # shank along x from the socket (x = 0) to the corner (x = 3.2)
    xs, xc, r = 0.0, 3.2, 0.13
    ax.add_patch(Rectangle((xs - 0.55, -0.26), 0.55, 0.52, fc="white",
                           ec=INK, lw=1.4, zorder=3))
    ax.text(xs - 0.275, -0.36, "socket", ha="center", va="top", color=INK,
            fontsize=FS - 1)
    ax.add_patch(Rectangle((xs, -r), xc - xs, 2 * r, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    # handle along y from the corner
    ax.add_patch(Rectangle((xc - r, -r), 2 * r, 3.2, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    ax.add_patch(Rectangle((xc - 0.2, 2.45), 0.4, 0.75, fc="white", ec=INK,
                           lw=1.2, zorder=4))
    ax.text(xc + 0.28, 2.82, "grip", ha="left", va="center", color=INK,
            fontsize=FS - 1)
    # force into the page at the end of the handle
    ax.add_patch(Circle((xc, 3.05), 0.11, fc="white", ec=LOAD, lw=1.8,
                        zorder=7))
    ax.plot([xc - 0.075, xc + 0.075], [3.05 - 0.075, 3.05 + 0.075],
            color=LOAD, lw=1.6, zorder=8)
    ax.plot([xc - 0.075, xc + 0.075], [3.05 + 0.075, 3.05 - 0.075],
            color=LOAD, lw=1.6, zorder=8)
    ax.text(xc - 0.3, 3.45, "F (into the page)", color=LOAD,
            ha="right", va="bottom", fontsize=FS - 1)
    # critical section at the socket end
    ax.plot([0.12, 0.12], [0.2, 0.55], color=REACT, lw=1.2)
    ax.plot([0.12, 0.12], [-0.2, -0.55], color=REACT, lw=1.2)
    ax.text(0.12, -0.85, "critical section",
            color=REACT, ha="left", va="top", fontsize=FS - 1)
    # dimensions
    dim_h(ax, xs, xc, 0.95, "b = 200 mm", below=False)
    dim_v(ax, 0.0, 3.05, xc + 1.05, "a = 250 mm")
    ax.plot([xc + 0.2, xc + 1.1], [3.05, 3.05], color=DIM, lw=0.8)
    ax.plot([xc + 0.2, xc + 1.1], [0.0, 0.0], color=DIM, lw=0.8)
    ax.text(1.8, 0.22, "d = 16 mm", ha="center",
            va="bottom", color=INK, fontsize=FS - 1)
    ax.text(xc - 0.3, 1.5, "handle", ha="right", va="center", color=INK,
            fontsize=FS - 1)
    clean(ax, (-0.8, 5.2), (-1.6, 4.25))

    # repeated load history
    t = np.linspace(0, 3, 400)
    frac = np.clip(np.sin(np.pi * (t % 1) / 0.6), 0, None) * ((t % 1) < 0.6)
    ax2.plot(t, P2_F * frac, color=LOAD, lw=1.8)
    for y, lab in [(P2_F, "250 N"), (0, "0")]:
        ax2.plot([0, 3.05], [y, y], color=DIM, lw=0.9, ls=(0, (5, 3)))
    ax2.set_xlim(0, 3.1)
    ax2.set_ylim(-15, 300)
    ax2.set_yticks([0, 125, 250])
    ax2.set_xticks([])
    ax2.set_xlabel("time (one pull per lug nut)")
    ax2.set_ylabel("handle force F (N)")
    for s in ("top", "right"):
        ax2.spines[s].set_visible(False)
    ax2.tick_params(labelsize=FS - 2)
    fig.tight_layout()
    fig.savefig(OUT / "hw8-p2-breaker-bar.png")
    plt.close(fig)


def hw8_p3_spindle():
    """E-bike spindle: a shoulder fillet and a retaining-ring groove."""
    fig, ax = plt.subplots(figsize=(8.6, 3.8))
    R, r = 0.60, 0.50          # drawn radii for D = 24 mm and d = 20 mm
    x0, xsh, xend = 0.0, 2.4, 5.6
    xg = 4.3                   # groove position
    ax.add_patch(Rectangle((x0, -R), xsh - x0, 2 * R, fc=FILL, ec=INK,
                           lw=1.4, zorder=3))
    ax.add_patch(Rectangle((xsh, -r), xend - xsh, 2 * r, fc=FILL, ec=INK,
                           lw=1.4, zorder=3))
    # groove notches top and bottom
    for sgn in (1, -1):
        ax.add_patch(Rectangle((xg - 0.05, sgn * r - (0.07 if sgn > 0 else 0)),
                               0.10, 0.07, fc="white", ec=INK, lw=1.0,
                               zorder=4))
    ax.plot([-0.2, xend + 0.2], [0, 0], color=DIM, lw=0.8, ls=(0, (6, 3)),
            zorder=4)
    # labels for the two features
    dim_v(ax, -R, R, x0 - 0.1, "D = 24 mm", left=True)
    ax.annotate("r = 2 mm", xy=(xsh + 0.02, r + 0.02),
                xytext=(1.6, 1.35), color=INK,
                fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-", color=DIM, lw=0.9))
    ax.annotate("retaining-ring groove", xy=(xg, r + 0.02),
                xytext=(xg - 0.3, 1.35), color=INK, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-", color=DIM, lw=0.9))
    dim_v(ax, -r, r, xend + 0.35, "d = 20 mm")
    # bending moments below each feature
    moment_arc(ax, xsh, -1.05, 0.7, 0.45)
    ax.text(xsh, -1.35, "M = 50 N·m", color=LOAD, ha="center", va="top",
            fontsize=FS - 1)
    moment_arc(ax, xg, -1.05, 0.7, 0.45)
    ax.text(xg, -1.35, "M = 15 N·m", color=LOAD, ha="center", va="top",
            fontsize=FS - 1)
    # steady torque through both features
    torque_arc(ax, -2.0, 0, 0.36, 1.3)
    ax.text(-2.0, 0.8, "T = 60 N·m\n(steady)",
            color=LOAD, ha="center", va="bottom", fontsize=FS - 1)
    clean(ax, (-2.6, 6.9), (-1.9, 2.1))
    fig.savefig(OUT / "hw8-p3-spindle.png")
    plt.close(fig)


def _wheel(ax, x, h, w=0.34):
    ax.add_patch(Rectangle((x - w / 2, -h), w, 2 * h, fc="white", ec=INK,
                           lw=1.4, zorder=5))
    ax.text(x, h + 0.08, "wheel", ha="center", va="bottom", color=INK,
            fontsize=FS - 1)


def _bearing_marks(ax, x, y, w=0.30):
    for dx in (-w / 4, w / 4):
        ax.add_patch(Circle((x + dx, y), 0.045, fc="white", ec=INK, lw=1.0,
                            zorder=7))


def hw8_p4_cart_axles():
    """Two ways to carry a cart wheel: stationary axle or live axle."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.0, 3.9))
    for ax, live in ((a1, False), (a2, True)):
        r = 0.16
        ax.add_patch(Rectangle((0.0, -r), 3.0, 2 * r, fc=FILL, ec=INK,
                               lw=1.4, zorder=3))
        ax.plot([-0.1, 3.1], [0, 0], color=DIM, lw=0.8, ls=(0, (6, 3)),
                zorder=4)
        _wheel(ax, 2.55, 1.1)
        if not live:
            # frame clamp at the left end
            ax.add_patch(Rectangle((-0.35, -0.55), 0.35, 1.1, fc="white",
                                   ec=INK, lw=1.4, zorder=4))
            hatch(ax, -0.35, 0.0, -0.55, n=4)
            ax.text(-0.18, 0.62, "frame\nclamp", ha="center", va="bottom",
                    color=INK, fontsize=FS - 1)
            _bearing_marks(ax, 2.55, r + 0.05)
            _bearing_marks(ax, 2.55, -r - 0.05)
            ax.text(1.4, -2.25, "Design A: stationary axle", color=INK,
                    ha="center", va="top", fontsize=FS - 1)
        else:
            # pillow-block bearings on the frame
            for xb in (0.35, 1.45):
                ax.add_patch(Rectangle((xb - 0.2, -0.55), 0.4, 0.39,
                                       fc="white", ec=INK, lw=1.2, zorder=4))
                _bearing_marks(ax, xb, -r - 0.05, w=0.3)
                hatch(ax, xb - 0.3, xb + 0.3, -0.55, n=4)
            ax.text(0.9, 0.3, "frame bearings", ha="center", va="bottom",
                    color=INK, fontsize=FS - 1)
            ax.text(2.3, -1.0, "keyed", ha="right", va="center", color=INK,
                    fontsize=FS - 1)
            ax.text(1.4, -2.25, "Design B: live axle", color=INK,
                    ha="center", va="top", fontsize=FS - 1)
        # critical section and wheel load
        xc = 1.95
        ax.plot([xc, xc], [r + 0.08, r + 0.35], color=REACT, lw=1.2)
        ax.plot([xc, xc], [-r - 0.08, -r - 0.35], color=REACT, lw=1.2)
        ax.text(xc, r + 0.4, "A", color=REACT, ha="center", va="bottom",
                fontsize=FS - 1)
        arrow(ax, (2.55, -1.95), (2.55, -1.2), color=LOAD)
        ax.text(2.72, -1.85, "ground\nreaction", color=LOAD, ha="left",
                va="bottom", fontsize=FS - 1)
        clean(ax, (-0.7, 3.6), (-3.0, 1.6))
    fig.tight_layout()
    fig.savefig(OUT / "hw8-p4-cart-axles.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Solution-guide figures
# ----------------------------------------------------------------------

def sol_p1_spindle():
    """Stress at one surface point over two revolutions, and Goodman."""
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.0),
                                  gridspec_kw={"width_ratios": [1.15, 1]})
    th = np.linspace(0, 720, 500)
    ax.plot(th, P1_SA * np.sin(np.radians(th)), color=LOAD, lw=2.0)
    ax.plot(th, np.full_like(th, P1_TM), color=REACT, lw=2.0)
    ax.axhline(0, color=DIM, lw=0.8)
    ax.text(95, P1_SA + 8, f"$\\sigma$ = $\\pm${P1_SA:.1f} MPa",
            color=LOAD, fontsize=FS - 1, va="bottom")
    ax.text(195, P1_TM - 6, f"$\\tau$ = {P1_TM:.1f} MPa", color=REACT,
            fontsize=FS - 1, va="top")
    ax.set_xlim(0, 720)
    ax.set_ylim(-110, 135)
    ax.set_xticks([0, 180, 360, 540, 720])
    ax.set_xlabel("spindle rotation (degrees)")
    ax.set_ylabel("stress at a surface point (MPa)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)

    goodman_axes(ax2, P1_SE)
    n = load_line(ax2, P1_SMP, P1_SA, P1_SE)
    ax2.annotate(f"n = {n:.2f}",
                 xy=(P1_SMP + 6, P1_SA - 4), xytext=(230, 30), color=REACT,
                 fontsize=FS - 1,
                 arrowprops=dict(arrowstyle="-", color=REACT, lw=0.9))
    ax2.set_xticks([0, 200, 400, SY, SUT])
    ax2.set_yticks([0, P1_SE, 400, SY])
    fig.tight_layout()
    fig.savefig(OUT / "sol-p1-spindle.png")
    plt.close(fig)


def sol_p2_goodman():
    fig, ax = plt.subplots(figsize=(6.6, 4.4))
    goodman_axes(ax, P2_SE, extra_se=P2_SE99)
    n = load_line(ax, P2_SAP, P2_SAP, P2_SE)
    ax.annotate(f"n = {n:.2f} (median $S_e$)",
                xy=(P2_SAP - 4, P2_SAP + 5), xytext=(20, 262), color=REACT,
                fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-", color=REACT, lw=0.9))
    ax.set_xticks([0, 200, 400, SY, SUT])
    ax.set_yticks([0, round(P2_SE99), P2_SE, 400, SY])
    fig.savefig(OUT / "sol-p2-goodman.png")
    plt.close(fig)


def sol_p3_goodman():
    fig, ax = plt.subplots(figsize=(6.8, 4.4))
    goodman_axes(ax, P3_SE, ymax=420)
    ns = load_line(ax, P3_SHOULDER[1], P3_SHOULDER[0], P3_SE)
    ng = load_line(ax, P3_GROOVE[1], P3_GROOVE[0], P3_SE)
    ax.annotate(f"shoulder, n = {ns:.2f}", xy=P3_SHOULDER[::-1],
                xytext=(100, 20), color=REACT, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-", color=REACT, lw=0.9))
    ax.annotate(f"groove, n = {ng:.2f}", xy=P3_GROOVE[::-1],
                xytext=(470, 200), color=REACT, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-", color=REACT, lw=0.9))
    ax.set_xticks([0, 200, 400, SY, SUT])
    ax.set_yticks([0, round(P3_SHOULDER[0]), P3_SE, 400])
    fig.savefig(OUT / "sol-p3-goodman.png")
    plt.close(fig)


def sol_p4_axles():
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.0),
                                  gridspec_kw={"width_ratios": [1.15, 1]})
    t = np.linspace(0, 4, 2000)
    bump = 0.5 * (1 - np.cos(2 * np.pi * t / 2.0))          # 20 to 60 N·m
    moment = P4_MMIN + (P4_MMAX - P4_MMIN) * bump
    sig_a = sig32(1.0, P4_D) * moment                         # design A
    sig_b = sig_a * np.cos(2 * np.pi * t * 3.0)               # design B
    ax.plot(t, sig_b, color=DIM, lw=1.0)
    ax.plot(t, sig_a, color=LOAD, lw=2.2)
    ax.axhline(0, color=DIM, lw=0.8)
    ax.text(0.05, P4_SMAX + 10, f"A, stationary: {P4_SMIN:.0f} to "
            f"{P4_SMAX:.0f} MPa", color=LOAD, fontsize=FS - 1, va="bottom")
    ax.text(0.05, -P4_SMAX - 12, f"B, live: $\\pm${P4_SMAX:.0f} MPa", color=INK, fontsize=FS - 1,
            va="top")
    ax.set_ylim(-250, 250)
    ax.set_xticks([])
    ax.set_xlabel("time (two bumps shown)")
    ax.set_ylabel("bending stress at section A (MPa)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)

    goodman_axes(ax2, P4_SE)
    sa_a = (P4_SMAX - P4_SMIN) / 2
    sm_a = (P4_SMAX + P4_SMIN) / 2
    na = load_line(ax2, sm_a, sa_a, P4_SE)
    nb = P4_SE / P4_SMAX
    ax2.plot([0], [P4_SMAX], "o", color=INK, ms=7, zorder=6, clip_on=False)
    ax2.annotate(f"A: n = {na:.2f}", xy=(sm_a + 4, sa_a - 3),
                 xytext=(250, 20), color=REACT, fontsize=FS - 1,
                 arrowprops=dict(arrowstyle="-", color=REACT, lw=0.9))
    ax2.annotate(f"B: n = {nb:.2f}", xy=(4, P4_SMAX), xytext=(60, 300),
                 color=INK, fontsize=FS - 1,
                 arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
    ax2.set_xlabel("midrange stress $\\sigma_m$ (MPa)")
    ax2.set_ylabel("alternating stress $\\sigma_a$ (MPa)")
    ax2.set_xticks([0, 200, 400, SY, SUT])
    ax2.set_yticks([0, P4_SE, 400, SY])
    fig.tight_layout()
    fig.savefig(OUT / "sol-p4-axles.png")
    plt.close(fig)


def sol_p5_sn():
    fig, ax = plt.subplots(figsize=(6.8, 4.4))
    n = np.logspace(3, 6, 60)
    ax.plot(n, P5_A * n ** P5_B, color=INK, lw=2.0)
    ax.plot([1e6, 3e7], [P5_SE, P5_SE], color=INK, lw=2.0)
    fs = P5_F * SUT
    ax.plot([1e3, 1e6], [fs, P5_SE], "o", color=INK, ms=5)
    ax.text(1.3e3, fs + 12, f"$fS_{{ut}}$ = {fs:.0f} MPa",
            color=INK, fontsize=FS - 1, va="bottom")
    ax.text(1.4e6, P5_SE + 8, f"$S_e$ = {P5_SE:.0f} MPa", color=INK,
            fontsize=FS - 1, va="bottom")
    for name, s in P5_BLOCKS:
        if s > P5_SE:
            life = (s / P5_A) ** (1 / P5_B)
            ax.plot([2e2, life], [s, s], color=REACT, lw=1.1, ls=(0, (5, 3)))
            ax.plot([life, life], [s, 120], color=REACT, lw=1.1,
                    ls=(0, (5, 3)))
            ax.plot([life], [s], "o", color=REACT, ms=6, zorder=6)
            ex = int(np.floor(np.log10(life)))
            ax.text(life * 1.15, s + 6,
                    f"{name}: N = {life / 10 ** ex:.2f}$\\times 10^{ex}$",
                    color=REACT, fontsize=FS - 1, va="bottom")
        else:
            ax.plot([2e2, 3e7], [s, s], color=LOAD, lw=1.1, ls=(0, (5, 3)))
            ax.text(2.4e2, s - 6, f"{name}: below $S_e$", color=LOAD, fontsize=FS - 1,
                    va="top")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(2e2, 3e7)
    ax.set_ylim(120, 800)
    ticks = [180, 220, 300, 400, round(fs)]
    ax.set_yticks(ticks)
    ax.yaxis.set_major_formatter(plt.FixedFormatter([str(t) for t in ticks]))
    ax.yaxis.set_minor_formatter(plt.NullFormatter())
    ax.set_xlabel("cycles to failure N")
    ax.set_ylabel("fully reversed stress amplitude (MPa)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)
    fig.savefig(OUT / "sol-p5-sn.png")
    plt.close(fig)


if __name__ == "__main__":
    hw8_p2_breaker_bar()
    hw8_p3_spindle()
    hw8_p4_cart_axles()
    sol_p1_spindle()
    sol_p2_goodman()
    sol_p3_goodman()
    sol_p4_axles()
    sol_p5_sn()
    print("wrote figures to", OUT)
