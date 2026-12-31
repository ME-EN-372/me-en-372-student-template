#!/usr/bin/env python3
"""Generate the dimensioned figures for Homework 4 and its solution guide.

Run from this directory:  python3 make_figures.py
Outputs PNG files alongside this script. Regenerate after any edit to the
homework numbers so the figures and text never disagree.

Style (per the HW 1 figure conventions): black ink for geometry, gray for
dimension lines, blue for applied loads, red for reactions/results. Every
arrow is text-labeled, no text touches drawn lines, no floating parts.
Mohr's-circle figures use the shear axis positive DOWNWARD (Beer & Johnston
convention, matching the HW 1 solution figures).
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Rectangle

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


def into_page(ax, x, y, r, label, color=LOAD, dx=0.16, dy=0.0, ha="left",
              fs=FS):
    """Circle-with-X symbol: force acting into the page at (x, y)."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.8, zorder=6))
    k = r * 0.62
    ax.plot([x - k, x + k], [y - k, y + k], color=color, lw=1.6, zorder=6)
    ax.plot([x - k, x + k], [y + k, y - k], color=color, lw=1.6, zorder=6)
    ax.text(x + dx, y + dy, label, color=color, ha=ha, va="center",
            fontsize=fs, zorder=7)


def dim_h(ax, x0, x1, y, text, text_dy=None, ext_y=None, fs=FS - 1):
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


def dim_v(ax, y0, y1, x, text, text_dx=0.10, fs=FS - 1, ext_x=None,
          ha="left"):
    if ext_x is not None:
        for y in (y0, y1):
            ax.plot([ext_x, x], [y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text(x + (text_dx if ha == "left" else -text_dx), (y0 + y1) / 2,
            text, color=INK, ha=ha, va="center", fontsize=fs, zorder=3)


def ground_hatch(ax, x0, x1, y, below=True, n=8):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4, zorder=4)
    s = (x1 - x0) / n
    d = -1 if below else 1
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - s * 0.8], [y, y + d * s * 0.8], color=INK, lw=0.8,
                zorder=4)


# ----------------------------------------------------------------------
# Homework figures
# ----------------------------------------------------------------------

def hw4_p1_post():
    fig, ax = plt.subplots(figsize=(4.8, 4.4))
    ground_hatch(ax, -0.85, 0.85, 0.0, below=True, n=7)
    w = 0.14
    ax.add_patch(Rectangle((-w / 2, 0), w, 2.6, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    # sign panel at the top
    ax.add_patch(Rectangle((-0.52, 2.28), 1.04, 0.62, fc="white", ec=INK,
                           lw=1.4, zorder=4))
    ax.text(0, 2.59, "TRAILHEAD", ha="center", va="center", color=INK,
            fontsize=FS - 3, zorder=5)
    # wind force at 3.0 m height (drawn at the sign)
    force(ax, (-0.56, 2.59), (-1.30, 2.59), "", color=LOAD)
    ax.text(-0.95, 2.76, "F = 200 N\n(wind)", color=LOAD, ha="center",
            va="bottom", fontsize=FS - 1)
    # weight along the axis, beside the post
    force(ax, (0.30, 1.10), (0.30, 1.72), "", color=LOAD, lw=1.8)
    ax.text(0.42, 1.42, "W = 350 N\n(axial)", color=LOAD, ha="left",
            va="center", fontsize=FS - 1)
    dim_v(ax, 0, 2.59, -1.55, "3.0 m", ha="right", text_dx=0.10,
          ext_x=None)
    ax.plot([-1.55, -0.90], [0, 0], color=DIM, lw=0.8, zorder=2)
    ax.plot([-1.55, -1.36], [2.59, 2.59], color=DIM, lw=0.8, zorder=2)
    ax.text(0.30, 0.35, "base section:\nsolid, d = 40 mm", ha="left",
            va="center", color=INK, fontsize=FS - 1)
    clean(ax, (-2.35, 1.95), (-0.55, 3.35))
    fig.savefig(OUT / "hw4-p1-post.png")
    plt.close(fig)


def hw4_p2_spindle():
    fig, ax = plt.subplots(figsize=(7.0, 3.0))
    # spindle: horizontal shaft; drive-side bearing; pedal load outboard
    ax.add_patch(Rectangle((-1.9, -0.14), 3.4, 0.28, fc=FILL, ec=INK,
                           lw=1.4, zorder=3))
    # bearing block (drive-side) around the shaft at x = 0
    for ysgn in (1, -1):
        ax.add_patch(Rectangle((-0.16, 0.14 if ysgn > 0 else -0.44),
                               0.32, 0.30, fc="white", ec=INK, lw=1.2,
                               zorder=4))
    ax.text(0, 0.58, "drive-side bearing\n(critical section)", ha="center",
            va="bottom", color=INK, fontsize=FS - 1)
    # pedal load applied 117 mm outboard (through the crank, not drawn)
    force(ax, (1.5, -0.90), (1.5, -0.16), "", color=LOAD)
    ax.text(1.62, -0.55, "600 N pedal load\n(through the crank)",
            color=LOAD, ha="left", va="center", fontsize=FS - 1)
    dim_h(ax, 0, 1.5, -1.15, "117 mm", text_dy=-0.06, ext_y=-0.50)
    ax.plot([0, 0], [-0.50, -1.15], color=DIM, lw=0.8, zorder=2)
    # torque arc off the left shaft end
    ax.add_patch(Arc((-2.15, 0), 0.30, 0.68, angle=0, theta1=-60,
                     theta2=210, color=LOAD, lw=1.8, zorder=6))
    th1, th2 = np.radians(195), np.radians(210)
    p1 = (-2.15 + 0.15 * np.cos(th1), 0.34 * np.sin(th1))
    p2 = (-2.15 + 0.15 * np.cos(th2), 0.34 * np.sin(th2))
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>",
                                 mutation_scale=13, lw=1.8, color=LOAD,
                                 zorder=6))
    ax.text(-2.15, 0.48, "T = 102 N·m", color=LOAD, ha="center",
            va="bottom", fontsize=FS - 1)
    ax.text(-0.95, -0.30, "spindle: solid,\nd = 20 mm", ha="center",
            va="top", color=INK, fontsize=FS - 1)
    clean(ax, (-2.75, 3.15), (-1.55, 1.15))
    fig.savefig(OUT / "hw4-p2-spindle.png")
    plt.close(fig)


def hw4_p4_breaker():
    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    # TOP VIEW: shank along x from socket (0,0) to joint (1.4,0);
    # handle along y from joint to (1.4, 1.75)
    ax.add_patch(Rectangle((0, -0.09), 1.4, 0.18, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    ax.add_patch(Rectangle((1.31, 0), 0.18, 1.75, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    # socket at the origin
    ax.add_patch(Rectangle((-0.30, -0.19), 0.30, 0.38, fc="white", ec=INK,
                           lw=1.4, zorder=4))
    ax.text(-0.44, 0, "socket on\nseized bolt", ha="right", va="center",
            color=INK, fontsize=FS - 1)
    ax.text(0.66, -0.34, "shank, d = 16 mm", ha="center", va="top",
            color=INK, fontsize=FS - 1)
    ax.text(1.20, 0.95, "handle\narm", ha="right", va="center", color=INK,
            fontsize=FS - 1)
    into_page(ax, 1.40, 1.98, 0.11, "F = 250 N\n(down, into the page)",
              dx=0.24, ha="left", dy=0.05)
    dim_h(ax, 0, 1.4, -0.74, "b = 200 mm", text_dy=-0.07, ext_y=-0.14)
    dim_v(ax, 0, 1.75, 1.98, "a = 250 mm", ext_x=1.53)
    ax.text(0.7, -1.20, "top view: the bar lies in a horizontal plane",
            ha="center", va="top", color=INK, fontsize=FS - 1)
    clean(ax, (-1.75, 3.75), (-1.65, 2.45))
    fig.savefig(OUT / "hw4-p4-breaker.png")
    plt.close(fig)


def hw4_p5_handlebar():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.8, 3.4),
                                   gridspec_kw={"width_ratios": [1.9, 1]})
    # TOP VIEW: clamp at origin; bar out along +x 200 mm; grip offset
    # 100 mm rearward (-y)
    ax1.add_patch(Rectangle((-0.16, -0.20), 0.32, 0.40, fc="white", ec=INK,
                            lw=1.4, zorder=4))
    ax1.text(-0.28, 0.30, "stem clamp\n(critical section)", ha="right",
             va="bottom", color=INK, fontsize=FS - 1)
    ax1.add_patch(Rectangle((0.16, -0.08), 1.24, 0.16, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    ax1.add_patch(Rectangle((1.32, -0.78), 0.16, 0.78, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    ax1.text(0.78, -0.20, "bar", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    into_page(ax1, 1.40, -0.95, 0.10, "F = 300 N\n(down, into the page)",
              dx=0.20, ha="left")
    dim_h(ax1, 0, 1.40, 0.72, "200 mm (bending arm)", text_dy=0.06,
          ext_y=0.24)
    dim_v(ax1, -0.86, 0, -0.55, "100 mm\n(torsion arm)", ha="right",
          text_dx=0.12)
    ax1.plot([-0.55, -0.20], [0, 0], color=DIM, lw=0.8, zorder=2)
    ax1.plot([-0.55, 1.28], [-0.86, -0.86], color=DIM, lw=0.8, zorder=2)
    ax1.text(0.7, -1.45, "top view", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax1, (-1.85, 3.3), (-1.85, 1.15))

    # tube cross-section
    ax2.add_patch(Circle((0, 0), 0.55, fc=FILL, ec=INK, lw=1.4))
    ax2.add_patch(Circle((0, 0), 0.45, fc="white", ec=INK, lw=1.4))
    ax2.plot([0, 0.55 * np.cos(np.radians(40))],
             [0, 0.55 * np.sin(np.radians(40))], color=DIM, lw=0.9)
    ax2.text(0.30, 0.62, "OD = 22 mm", color=INK, ha="left", va="bottom",
             fontsize=FS - 1)
    ax2.plot([0, -0.45 * np.cos(np.radians(40))],
             [0, -0.45 * np.sin(np.radians(40))], color=DIM, lw=0.9)
    ax2.text(-0.36, -0.66, "ID = 18 mm", color=INK, ha="right", va="top",
             fontsize=FS - 1)
    ax2.text(0, -1.30, "tube cross-section", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-1.9, 1.9), (-1.75, 1.25))
    fig.savefig(OUT / "hw4-p5-handlebar.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Solution-guide figures
# ----------------------------------------------------------------------

def sol_p3_three_circle():
    fig, ax = plt.subplots(figsize=(6.8, 3.9))
    # three-circle Mohr diagram, τ plotted upward (semicircles only)
    circles = [
        (42.5, 42.5, INK, 1.9),    # (0, 85) outer
        (60.0, 25.0, INK, 1.4),    # (35, 85) in-plane
        (17.5, 17.5, INK, 1.4),    # (0, 35)
    ]
    th = np.linspace(0, np.pi, 120)
    for c, r, col, lw in circles:
        ax.plot(c + r * np.cos(th), r * np.sin(th), color=col, lw=lw)
    ax.axhline(0, color=DIM, lw=1.0)
    ax.axvline(0, color=DIM, lw=1.0)
    for v, lab in [(0, "σ₃ = 0"), (35, "σ₂ = 35"), (85, "σ₁ = 85")]:
        ax.plot([v], [0], "o", color=REACT, ms=5, zorder=6)
        ax.text(v, -9, lab, color=REACT, ha="center", va="top",
                fontsize=FS - 1)
    # absolute max shear at the top of the outer circle
    ax.plot([42.5], [42.5], "o", color=REACT, ms=5, zorder=6)
    ax.text(42.5, 49, "$τ_{max,abs}$ = (σ₁ − σ₃)/2 = 42.5 MPa", color=REACT,
            ha="center", va="bottom", fontsize=FS - 1)
    # in-plane radius marker on the (35,85) circle, label led outside
    ax.plot([60], [25], "o", color=INK, ms=4, zorder=6)
    ax.plot([61.5, 92], [26.5, 34], color=DIM, lw=0.8, zorder=2)
    ax.text(93.5, 34, "in-plane circle:\nR = 25 MPa", color=INK, ha="left",
            va="center", fontsize=FS - 1)
    ax.text(103, -3, "σ (MPa)", ha="left", va="center", color=INK)
    ax.text(-5, 52, "τ (MPa)", ha="right", va="center", color=INK)
    ax.set_xlim(-22, 128)
    ax.set_ylim(-20, 62)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUT / "sol-p3-three-circle.png")
    plt.close(fig)


def sol_p5_mohr():
    fig, ax = plt.subplots(figsize=(6.6, 4.6))
    # Mohr's circle, τ positive DOWNWARD (Beer & Johnston, as in HW 1)
    C, R = 52.0, 58.139
    th = np.linspace(0, 2 * np.pi, 240)
    ax.plot(C + R * np.cos(th), R * np.sin(th), color=INK, lw=1.6)
    ax.axhline(0, color=DIM, lw=0.9)
    ax.axvline(0, color=DIM, lw=0.9)
    # X (104, 26) and Y (0, -26) diameter
    ax.plot([104, 0], [26, -26], color=DIM, lw=1.0)
    ax.plot([104], [26], "o", color=INK, ms=5)
    ax.plot([0], [-26], "o", color=INK, ms=5)
    ax.plot([C], [0], "o", color=INK, ms=4)
    ax.text(108, 42, "X (104, 26)", color=INK, fontsize=FS - 1, ha="left")
    ax.text(-8, -42, "Y (0, −26)", color=INK, fontsize=FS - 1, ha="right")
    ax.text(55, -10, "C", color=INK, fontsize=FS - 1, ha="left")
    ax.text(-52, -78, "C = 52 MPa\nR = 58.1 MPa", color=INK,
            fontsize=FS - 1, ha="left", va="top")
    ax.plot([C + R], [0], "o", color=REACT, ms=5)
    ax.plot([C - R], [0], "o", color=REACT, ms=5)
    ax.text(114, -16, "σ₁ = 110.1", color=REACT, fontsize=FS - 1,
            ha="left")
    ax.text(-14, 14, "σ₂ = −6.1", color=REACT, fontsize=FS - 1,
            ha="right")
    ax.plot([C], [R], "o", color=REACT, ms=5)
    ax.text(60, 72, "$τ_{max}$ = 58.1 (in-plane = absolute:\nprincipals "
            "straddle zero)", color=REACT, fontsize=FS - 1, ha="left",
            va="bottom")
    ax.text(150, 16, "σ (MPa)", ha="right", va="center", color=INK)
    ax.text(-10, 78, "τ (MPa)\n(+ down)", ha="right", va="bottom",
            color=INK)
    ax.set_xlim(-72, 155)
    ax.set_ylim(92, -92)  # inverted: positive τ plots downward
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("handlebar clamp section: τ plotted down-positive",
                 fontsize=FS - 2, color=DIM)
    fig.savefig(OUT / "sol-p5-mohr.png")
    plt.close(fig)


if __name__ == "__main__":
    hw4_p1_post()
    hw4_p2_spindle()
    hw4_p4_breaker()
    hw4_p5_handlebar()
    sol_p3_three_circle()
    sol_p5_mohr()
    print("wrote figures to", OUT)
