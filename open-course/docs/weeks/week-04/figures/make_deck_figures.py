#!/usr/bin/env python3
"""Build steps for the Week 4 presentations (L8, L9 and L10).

Run from this directory:  python make_deck_figures.py
Writes PNG files to docs/assets/figures/, where the presentations look for
them: copies of the page figures the presentations show (the renders come
from make_cad_figures.py and the diagrams from make_diagrams.py, so run those
first), and the build steps drawn here. Every value drawn is computed here
from the givens on the pages. Labels only: no sentences are drawn into the
images.
"""

import math
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, Arc

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[2] / "assets" / "figures"

NAVY = "#14203f"
RED = "#b84f32"
BLUE = "#166487"
VIOLET = "#7252a6"
GREEN = "#1f7a4d"
GRAY = "#8a8a8a"
LIGHT = "#d6dde8"
FAINT = "#c4c9d4"

plt.rcParams.update({
    "font.size": 13,
    "font.family": "DejaVu Sans",
    "mathtext.default": "regular",
})

# Page figures the presentations show, copied under the same names.
COPIES = [
    "l8-ex1-gokart-axle.png", "l8-section-map.png", "l8-ex2-air-tank.png",
    "l9-ex1-mixer-shaft.png", "l9-ex2-pump-shaft.png", "l9-ex2-pump-mohr.png",
    "l10-ex1-robot-wrist.png", "l10-ex1-actuator.png", "l10-ex2-sprocket.png",
    "l10-ex2-sprocket-mohr.png",
]


def save(fig, name):
    fig.savefig(ASSETS / name, dpi=160, bbox_inches="tight",
                facecolor="white")
    plt.close(fig)
    print("wrote", name)


def arrow(ax, x0, y0, x1, y1, color, lw=2.4, ms=18):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>",
                                 mutation_scale=ms, color=color, lw=lw,
                                 shrinkA=0, shrinkB=0))


def curl(ax, x, y, r, t0, t1, color, lw=2.4):
    """A curved moment or torque arrow: an arc from angle t0 to t1 (degrees)
    with the head at t1."""
    ax.add_patch(Arc((x, y), 2 * r, 2 * r, theta1=min(t0, t1),
                     theta2=max(t0, t1), color=color, lw=lw))
    t = math.radians(t1)
    s = 1 if t1 > t0 else -1
    hx, hy = x + r * math.cos(t), y + r * math.sin(t)
    dx, dy = -s * math.sin(t), s * math.cos(t)
    arrow(ax, hx - 0.01 * dx, hy - 0.01 * dy, hx + 0.3 * dx * r / 6,
          hy + 0.3 * dy * r / 6, color, lw=lw)


def dim(ax, x0, x1, y, text):
    ax.annotate("", (x0, y), (x1, y),
                arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.2))
    ax.text((x0 + x1) / 2, y - 3, text, ha="center", va="top", color=NAVY)


# ------------------------------------------------------------------ L8
def l8_axle_loads():
    """Go-kart axle at the outboard bearing: the ground force on the tire,
    then the bending moment and the torque at the section beside the
    bearing. F = 1.0 kN at a = 150 mm, T = 100 N m (L8, Example 1)."""
    F, a, T = 1.0, 150.0, 100.0
    M = F * a  # N m, with F in kN and a in mm
    for step in (1, 2, 3):
        fig, ax = plt.subplots(figsize=(8.4, 4.0))
        r = 12.5
        # bearing block, axle, tire, sprocket (side view, mm)
        ax.add_patch(Rectangle((-14, -32), 28, 64, fc="#eef1f6", ec=NAVY,
                               lw=1.6, hatch="///"))
        ax.add_patch(Rectangle((-95, -r), 290, 2 * r, fc=LIGHT, ec=NAVY,
                               lw=1.8, zorder=3))
        ax.add_patch(Rectangle((125, -75), 50, 150, fc="#3b4252", ec=NAVY,
                               lw=1.6, zorder=4))
        ax.add_patch(Rectangle((-75, -48), 8, 96, fc="#b9bfcc", ec=NAVY,
                               lw=1.4, zorder=4))
        ax.text(0, 38, "bearing", ha="center", va="bottom", color=NAVY)
        ax.text(150, 80, "tire", ha="center", va="bottom", color=NAVY)
        ax.text(-71, 54, "sprocket", ha="center", va="bottom", color=NAVY)
        arrow(ax, 150, -135, 150, -78, RED, lw=3)
        ax.text(158, -118, rf"$F = {F:.1f}$ kN", color=RED, va="center")
        dim(ax, 0, 150, -95, rf"$a = {a:.0f}$ mm")
        ax.plot([0, 0], [-30, -100], color=GRAY, lw=0.8, ls=":")
        if step >= 2:
            ax.plot([22, 22], [-40, 40], color=VIOLET, lw=1.4, ls="--",
                    zorder=5)
            curl(ax, 22, 0, 30, 200, 340, BLUE)
            ax.text(22, -58, rf"$M = Fa = {M:.0f}$ N·m", color=BLUE,
                    ha="center", va="top",
                    bbox=dict(fc="white", ec="none", pad=1))
        if step >= 3:
            ax.add_patch(Arc((-40, 0), 22, 60, theta1=110, theta2=430,
                             color=VIOLET, lw=2.4, zorder=6))
            arrow(ax, -47, -28, -38, -30, VIOLET, lw=2.4)
            ax.text(-52, -60, rf"$T = {T:.0f}$ N·m", color=VIOLET,
                    ha="right", va="top")
        ax.set_xlim(-140, 260)
        ax.set_ylim(-145, 100)
        ax.set_aspect("equal")
        ax.axis("off")
        save(fig, f"l8-deck-axle-loads-step{step}.png")


def element(ax, sx_label, txy_label, show_s, show_t, cx=0.0, cy=0.0,
            h=1.0):
    """A plane stress element: x faces carry sigma_x, all four faces carry
    tau_xy positive (+y on the +x face)."""
    ax.add_patch(Rectangle((cx - h / 2, cy - h / 2), h, h, fc="#f1f4f9",
                           ec=NAVY, lw=2.2))
    if show_s:
        arrow(ax, cx + 0.62 * h, cy, cx + 1.25 * h, cy, RED, lw=2.6)
        arrow(ax, cx - 0.62 * h, cy, cx - 1.25 * h, cy, RED, lw=2.6)
        ax.text(cx + 0.85 * h, cy + 0.14 * h, sx_label, color=RED,
                fontsize=15, va="bottom")
    if show_t:
        g = 0.12 * h
        arrow(ax, cx + h / 2 + g, cy - 0.35 * h, cx + h / 2 + g,
              cy + 0.35 * h, BLUE)
        arrow(ax, cx - h / 2 - g, cy + 0.35 * h, cx - h / 2 - g,
              cy - 0.35 * h, BLUE)
        arrow(ax, cx - 0.35 * h, cy + h / 2 + g, cx + 0.35 * h,
              cy + h / 2 + g, BLUE)
        arrow(ax, cx + 0.35 * h, cy - h / 2 - g, cx - 0.35 * h,
              cy - h / 2 - g, BLUE)
        ax.text(cx, cy + h / 2 + 0.3 * h, txy_label, color=BLUE,
                fontsize=15, ha="center", va="bottom")
        ax.text(cx, cy - h / 2 - 0.3 * h, r"$\sigma_y = 0$", color=NAVY,
                fontsize=15, ha="center", va="top")


def l8_axle_element():
    """The element at A, the bottom fiber of the axle at the bearing:
    sigma_x = 32M/(pi d^3), tau_xy = 16T/(pi d^3), d = 25 mm."""
    d, M, T = 25.0, 150e3, 100e3
    sx = 32 * M / (math.pi * d ** 3)
    t = 16 * T / (math.pi * d ** 3)
    for step in (1, 2, 3):
        fig, ax = plt.subplots(figsize=(6.2, 5.6))
        # small axle icon, seen from below, with the element at A
        ax.add_patch(Rectangle((-1.6, 1.55), 1.5, 0.32, fc=LIGHT, ec=NAVY,
                               lw=1.4))
        ax.add_patch(Rectangle((-0.92, 1.64), 0.14, 0.14, fc="white",
                               ec=NAVY, lw=1.2))
        ax.text(-0.85, 1.95, "A", ha="center", va="bottom", color=NAVY,
                fontsize=13)
        ax.text(-0.85, 1.48, "axle, seen from below", ha="center",
                va="top", color=GRAY, fontsize=11)
        element(ax, rf"$\sigma_x = {sx:.1f}$ MPa",
                rf"$\tau_{{xy}} = {t:.1f}$ MPa", step >= 2, step >= 3,
                cy=-0.2)
        arrow(ax, -1.75, -1.55, -1.35, -1.55, NAVY, lw=1.4, ms=12)
        arrow(ax, -1.75, -1.55, -1.75, -1.15, NAVY, lw=1.4, ms=12)
        ax.text(-1.3, -1.55, "$x$", va="center", color=NAVY)
        ax.text(-1.75, -1.08, "$y$", ha="center", va="bottom", color=NAVY)
        ax.set_xlim(-1.9, 2.1)
        ax.set_ylim(-1.7, 2.2)
        ax.set_aspect("equal")
        ax.axis("off")
        save(fig, f"l8-deck-axle-element-step{step}.png")


# ------------------------------------------------------------------ L9
def l9_mixer_cut():
    """The mixer shaft's overhang cut free beside bearing 2: F_t = 300 N
    at 30 mm, pitch radius 20 mm (L9, Example 1)."""
    Ft, a, rp = 300.0, 30.0, 20.0
    M, T = Ft * a / 1000, Ft * rp / 1000
    for step in (1, 2, 3):
        fig, ax = plt.subplots(figsize=(7.4, 4.6))
        ax.add_patch(Rectangle((0, -5), a + 4, 10, fc=LIGHT, ec=NAVY,
                               lw=1.8))
        ax.add_patch(Rectangle((a - 2.5, -26), 5, 52, fc="#e8e0c4", ec=NAVY,
                               lw=1.6))
        ax.plot([0, 0], [-12, 12], color=NAVY, lw=2.2)
        ax.text(a + 5, 24, "gear", color=NAVY, va="center")
        arrow(ax, a, -27, a, -50, RED, lw=3)
        ax.text(a + 2.5, -44, rf"$F_t = {Ft:.0f}$ N", color=RED,
                va="center")
        dim(ax, 0, a, -58, f"{a:.0f} mm")
        ax.text(0, 14, "cut beside\nbearing 2", ha="center", va="bottom",
                color=GRAY, fontsize=11)
        if step >= 2:
            arrow(ax, -2, -32, -2, -6, GREEN, lw=2.6)
            ax.text(-4, -30, rf"$V = {Ft:.0f}$ N", color=GREEN, ha="right",
                    va="center")
            curl(ax, 0, 0, 11, 100, 250, BLUE)
            ax.text(-13, 9, rf"$M = {M:.1f}$ N·m", color=BLUE, ha="right",
                    va="bottom")
        if step >= 3:
            ax.add_patch(Arc((12, 0), 5, 18, theta1=110, theta2=430,
                             color=VIOLET, lw=2.4))
            arrow(ax, 10.5, -8.5, 12.5, -9, VIOLET, lw=2.4, ms=14)
            ax.text(17, -12, rf"$T = {T:.1f}$ N·m", color=VIOLET,
                    ha="center", va="top")
        ax.set_xlim(-32, 52)
        ax.set_ylim(-66, 34)
        ax.set_aspect("equal")
        ax.axis("off")
        save(fig, f"l9-deck-mixer-cut-step{step}.png")


def mohr_axes(ax, lo, hi, top):
    ax.annotate("", (hi, 0), (lo, 0),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2))
    ax.plot([0, 0], [-top, top], color=NAVY, lw=1.0)
    ax.text(hi, 0.06 * top, r"$\sigma$ (MPa)", ha="right", va="bottom",
            color=NAVY, fontsize=11)


def l9_slips():
    """Three slips: adding stresses from different points, dropping the
    axial term (pump shaft top fiber), and leaving out the third circle."""
    d, T, M, Fa = 20.0, 25.0e3, 30.0e3, 2.5e3
    A = math.pi * d ** 2 / 4
    sb = 32 * M / (math.pi * d ** 3)
    t = 16 * T / (math.pi * d ** 3)
    with_ax = (Fa / A + sb) / 2 + math.hypot((Fa / A + sb) / 2, t)
    without = sb / 2 + math.hypot(sb / 2, t)
    for step in (1, 2, 3):
        fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.9),
                                gridspec_kw=dict(width_ratios=[1, 1, 1.3]))
        on = [True, step >= 2, step >= 3]
        ink = [NAVY if o else FAINT for o in on]
        # 1: the two points
        ax = axs[0]
        ax.add_patch(Circle((0, 0), 1, fc="#e3e8f0" if on[0] else "white",
                            ec=ink[0], lw=1.8))
        ax.plot([-1.3, 1.3], [0, 0], color=GRAY, lw=0.8, ls="--")
        ax.plot(0, 1, "o", color=RED, ms=9)
        ax.plot(1, 0, "o", color=GREEN, ms=9)
        ax.text(-0.15, 1.18, "largest\nbending", color=RED, ha="right",
                va="bottom", fontsize=11)
        ax.text(1.12, -0.18, "largest\ntransverse\nshear", color=GREEN,
                va="top", fontsize=11)
        ax.set_xlim(-1.8, 2.2)
        ax.set_ylim(-1.9, 1.9)
        ax.set_aspect("equal")
        ax.axis("off")
        fig.text(0.2, 0.02, "1  two different points", color=ink[0],
                 fontsize=12, ha="center")
        # 2: with and without the axial term
        ax = axs[1]
        if on[1]:
            ax.bar([0, 1], [with_ax, without], color=[NAVY, "#b9bfcc"],
                   width=0.6)
            ax.text(0, with_ax + 1, f"{with_ax:.1f}", ha="center",
                    va="bottom", color=NAVY)
            ax.text(1, without + 1, f"{without:.1f}", ha="center",
                    va="bottom", color=NAVY)
            ax.set_xticks([0, 1], [r"with $F_a/A$", r"without"])
            ax.set_ylabel(r"$\sigma_1$ (MPa)")
            ax.set_ylim(0, 62)
            for s in ("top", "right"):
                ax.spines[s].set_visible(False)
        else:
            ax.axis("off")
        fig.text(0.5, 0.02, "2  the missing axial term", color=ink[1],
                 fontsize=12, ha="center")
        # 3: the third circle
        ax = axs[2]
        if on[2]:
            mohr_axes(ax, -15, 140, 70)
            for lo, hi, c, w in ((30, 120, "#b9bfcc", 1.6),
                                 (0, 30, "#b9bfcc", 1.6),
                                 (0, 120, VIOLET, 2.4)):
                ax.add_patch(Circle(((lo + hi) / 2, 0), (hi - lo) / 2,
                                    fill=False, ec=c, lw=w))
            for v in (0, 30, 120):
                ax.plot(v, 0, "o", color=NAVY, ms=5)
                ax.text(v + 2, -5, f"{v}", color=NAVY, va="top",
                        fontsize=11)
            ax.plot(60, 60, "o", color=VIOLET, ms=6)
            ax.text(62, 62, r"$\tau_{\max} = 60$", color=VIOLET,
                    va="bottom", fontsize=11)
            ax.set_xlim(-20, 142)
            ax.set_ylim(-70, 75)
            ax.set_aspect("equal")
        ax.axis("off")
        fig.text(0.8, 0.02, "3  the circle left out", color=ink[2],
                 fontsize=12, ha="center")
        fig.subplots_adjust(wspace=0.35, bottom=0.2)
        save(fig, f"l9-deck-slips-step{step}.png")


# ------------------------------------------------------------------ L10
def l10_wrist_moment():
    """The robot wrist's stub, idealized as fixed at the housing face:
    F = 4.0 kN at l = 120 mm, F_a = 8.0 kN, T = 150 N m; M = -F(l - x)."""
    F, l, Fa, T = 4.0, 120.0, 8.0, 150.0
    for step in (1, 2, 3):
        fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.6, 5.6),
                                     gridspec_kw=dict(height_ratios=[1, 1]))
        ax.plot([0, 0], [-30, 30], color=NAVY, lw=3)
        for y in range(-28, 30, 8):
            ax.plot([-6, 0], [y - 4, y + 2], color=GRAY, lw=1)
        ax.add_patch(Rectangle((0, -15), l, 30, fc=LIGHT, ec=NAVY, lw=1.8))
        arrow(ax, l, 52, l, 16, RED, lw=3)
        ax.text(l + 3, 44, rf"$F = {F:.1f}$ kN", color=RED, va="center")
        arrow(ax, l + 2, 0, l + 36, 0, RED, lw=3)
        ax.text(l + 38, 0, rf"$F_a = {Fa:.1f}$ kN", color=RED, va="center")
        ax.add_patch(Arc((l + 10, 0), 9, 40, theta1=110, theta2=430,
                         color=BLUE, lw=2.4))
        arrow(ax, l + 7, -19, l + 11, -20, BLUE, lw=2.4, ms=14)
        ax.text(l + 12, -24, rf"$T = {T:.0f}$ N·m", color=BLUE, va="top")
        ax.text(-8, 34, "housing face", color=GRAY, fontsize=11,
                ha="left", va="bottom")
        ax.set_xlim(-12, 190)
        ax.set_ylim(-45, 60)
        ax.set_aspect("equal")
        ax.axis("off")
        # moment diagram
        bx.axhline(0, color=NAVY, lw=1)
        bx.set_xlim(-12, 190)
        bx.set_ylim(-560, 80)
        bx.set_yticks([0, -480])
        bx.set_xticks([0, 120])
        bx.set_xlabel("$x$ (mm), from the housing face", color=NAVY)
        bx.set_ylabel("$M$ (N·m)", color=NAVY)
        for s in ("top", "right", "bottom"):
            bx.spines[s].set_visible(False)
        if step >= 2:
            bx.plot([0, l], [-F * l, 0], color=RED, lw=2.6)
        if step >= 3:
            bx.plot(0, -F * l, "o", color=RED, ms=7)
            bx.text(6, -F * l, rf"$M = -Fl = {-F * l:.0f}$ N·m".replace(
                "-480", "−480"), color=RED, va="center")
        save(fig, f"l10-deck-wrist-moment-step{step}.png")


def l10_trap_frames():
    """L10, the free-surface trap: in-plane principal stresses of 80 and
    30 MPa, both tension. Step 1 is the in-plane circle alone, whose top is
    at 25 MPa; step 2 adds the free surface's zero, the small circle on 0
    and 30 and the largest circle on 0 and 80, whose top is tau_max = 40 MPa.
    Labels only. Both frames share one fixed canvas, so the second covers
    the first."""
    sa, sb, s0 = 80.0, 30.0, 0.0
    c_in, r_in = (sa + sb) / 2, (sa - sb) / 2
    c_big, r_big = (sa + s0) / 2, (sa - s0) / 2
    c_small, r_small = (sb + s0) / 2, (sb - s0) / 2
    th = [2 * math.pi * k / 400 for k in range(401)]

    def frame(step):
        fig, ax = plt.subplots(figsize=(7.2, 6.55), dpi=160)
        ax.set_xlim(-14, 100)
        ax.set_ylim(-48, 52)
        ax.set_aspect("equal")
        ax.axis("off")
        fig.subplots_adjust(0, 0, 1, 1)
        mohr_axes(ax, -10, 96, 46)
        ax.text(1.5, 46, r"$\tau^{\mathrm{cw}}$", ha="left", va="top",
                color=NAVY, fontsize=11)
        ax.text(1.5, -46, r"$\tau^{\mathrm{ccw}}$", ha="left", va="bottom",
                color=NAVY, fontsize=11)
        ax.plot([c_in + r_in * math.cos(t) for t in th],
                [r_in * math.sin(t) for t in th], color=BLUE, lw=1.8)
        for v in (sb, sa):
            ax.plot(v, 0, "o", color=BLUE, ms=5, zorder=5)
        ax.text(sb + 1.5, 1.5, "30", ha="left", va="bottom", color=BLUE,
                fontsize=12)
        ax.text(sa + 1.5, 1.5, "80", ha="left", va="bottom", color=BLUE,
                fontsize=12)
        ax.plot(c_in, r_in, "o", color=BLUE, ms=5, zorder=5)
        ax.text(c_in, r_in + 1.5, "25", ha="center", va="bottom", color=BLUE,
                fontsize=12)
        if step == 2:
            ax.plot([c_small + r_small * math.cos(t) for t in th],
                    [r_small * math.sin(t) for t in th], color=GRAY, lw=1.3,
                    ls=(0, (5, 3)))
            ax.plot([c_big + r_big * math.cos(t) for t in th],
                    [r_big * math.sin(t) for t in th], color=VIOLET, lw=1.8)
            ax.plot(s0, 0, "o", color=NAVY, ms=6, zorder=6)
            ax.text(-1.5, -1.5, "0", ha="right", va="top", color=NAVY,
                    fontsize=12)
            ax.plot(c_big, r_big, "o", color=VIOLET, ms=5, zorder=5)
            ax.text(c_big + 1.5, r_big + 1.2, r"$\tau_{\max} = 40$",
                    ha="left", va="bottom", color=VIOLET, fontsize=12)
        fig.savefig(ASSETS / f"l10-deck-trap-step{step}.png", dpi=160,
                    facecolor="white")
        plt.close(fig)
        print(f"wrote l10-deck-trap-step{step}.png")

    frame(1)
    frame(2)
    return r_in, r_big


# ------------------------------------------------- Mohr's circle build steps
def mtxt(v, d=1):
    """A number for a label, with a true minus sign."""
    return f"{v:.{d}f}".replace("-", "−")


def mohr_frames(sx, txy, frames, figsize, ylim, x0, axis, fs=15,
                xlab="right", ylab="left"):
    """Build steps of Mohr's circle for a plane stress element with
    sigma_y = 0: sigma_x and tau_xy on the x face, tau_xy positive (+y on
    the +x face), so the x face plots below the axis and the y face above
    it (Shigley: a shear that turns the element clockwise plots up).

    frames: (file name, set of layers) pairs, one per step. Layers:
      x, y        the two face points with their coordinates
      C           the diameter from x to y and the center C
      circle      the circle
      pr          the in-plane principal stresses, labeled sigma_A, sigma_B
      prnum       the same points, labeled with their values only
      R           the top of the circle, labeled R
      phi         the angle 2 phi_p from x to sigma_A
      zero        the free surface's principal stress, 0, at the origin
      three       the ranked sigma_1 >= sigma_2 >= sigma_3 and the circle
                  on each pair
      tmax        the top of the largest circle, labeled tau_max
    xlab and ylab put the x and y labels right or left of their points.
    Every frame of a set has the same canvas, so each later step covers the
    earlier one. Labels only: no sentences."""
    C = sx / 2
    R = math.hypot(sx / 2, txy)
    sA, sB = C + R, C - R
    two_phi = math.degrees(math.atan2(txy, sx / 2))
    W, H = figsize
    xlim = (x0, x0 + (ylim[1] - ylim[0]) * W / H)
    u = (ylim[1] - ylim[0]) / 100
    lo, hi, top = axis
    th = [2 * math.pi * k / 400 for k in range(401)]

    def ring(c, r, **kw):
        ax.plot([c + r * math.cos(t) for t in th],
                [r * math.sin(t) for t in th], **kw)

    for fname, on in frames:
        fig, ax = plt.subplots(figsize=figsize, dpi=160)
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_aspect("equal")
        ax.axis("off")
        fig.subplots_adjust(0, 0, 1, 1)
        ax.annotate("", (hi, 0), (lo, 0),
                    arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2))
        ax.plot([0, 0], [-top, top], color=NAVY, lw=1.0)
        ax.text(hi, -2.2 * u, r"$\sigma$ (MPa)", ha="right", va="top",
                color=NAVY, fontsize=13)
        ax.text(1.4 * u, top, r"$\tau^{\mathrm{cw}}$", ha="left", va="top",
                color=NAVY, fontsize=13)
        ax.text(1.4 * u, -top, r"$\tau^{\mathrm{ccw}}$", ha="left",
                va="bottom", color=NAVY, fontsize=13)
        if "circle" in on:
            ring(C, R, color=VIOLET, lw=2.2, zorder=3)
        if "three" in on:
            ring(sA / 2, sA / 2, color=GRAY, lw=1.3, ls=(0, (5, 3)),
                 zorder=2)
            ring(sB / 2, -sB / 2, color=GRAY, lw=1.3, ls=(0, (3, 2)),
                 zorder=2)
        if "C" in on:
            ax.plot([0, sx], [txy, -txy], color=GRAY, lw=1.1, zorder=2)
            ax.plot(C, 0, "o", color=NAVY, ms=4, zorder=5)
            ax.text(C + 1.2 * u, 1.6 * u, "$C$", ha="left", va="bottom",
                    color=NAVY, fontsize=fs)
        if "phi" in on:
            r = 0.3 * R
            ax.add_patch(Arc((C, 0), 2 * r, 2 * r, theta1=-two_phi,
                             theta2=0, color=NAVY, lw=1.4, zorder=4))
            t = math.radians(-two_phi / 2)
            ax.text(C + (r + 1.5 * u) * math.cos(t),
                    (r + 1.5 * u) * math.sin(t), r"$2\phi_p$", ha="left",
                    va="center", color=NAVY, fontsize=fs)
        if "x" in on:
            ax.plot(sx, -txy, "o", color=RED, ms=8, zorder=6)
            k = 1.5 if xlab == "right" else -4.0
            ax.text(sx + k * u, -txy - 2.0 * u,
                    rf"$x$ ({mtxt(sx)}, {mtxt(txy)}$^{{\mathrm{{ccw}}}}$)",
                    ha="left" if k > 0 else "right", va="top", color=RED,
                    fontsize=fs)
        if "y" in on:
            ax.plot(0, txy, "o", color=BLUE, ms=8, zorder=6)
            k = -1.5 if ylab == "left" else 7.0
            ax.text(k * u, txy + 2.0 * u,
                    rf"$y$ (0, {mtxt(txy)}$^{{\mathrm{{cw}}}}$)",
                    ha="right" if k < 0 else "left", va="bottom",
                    color=BLUE, fontsize=fs)
        if on & {"pr", "prnum", "three"}:
            for v in (sA, sB):
                ax.plot(v, 0, "o", color=VIOLET, ms=6, zorder=6)
            if "three" in on:
                left = rf"$\sigma_3$ = {mtxt(sB)}"
                right = rf"$\sigma_1$ = {mtxt(sA)}"
            elif "pr" in on:
                left = rf"$\sigma_B$ = {mtxt(sB)}"
                right = rf"$\sigma_A$ = {mtxt(sA)}"
            else:
                left, right = mtxt(sB), mtxt(sA)
            ax.text(sB - 1.2 * u, 1.6 * u, left, ha="right", va="bottom",
                    color=VIOLET, fontsize=fs)
            ax.text(sA + 1.2 * u, 1.6 * u, right, ha="left", va="bottom",
                    color=VIOLET, fontsize=fs)
        if on & {"zero", "three"}:
            ax.plot(0, 0, "o", color=NAVY, ms=7, zorder=7)
            ax.text(1.2 * u, -1.8 * u,
                    r"$\sigma_2$ = 0" if "three" in on else "0",
                    ha="left", va="top", color=NAVY, fontsize=fs)
        if "R" in on:
            ax.plot(C, R, "o", color=VIOLET, ms=6, zorder=6)
            ax.text(C + 1.2 * u, R + 1.2 * u, rf"$R$ = {mtxt(R)}",
                    ha="left", va="bottom", color=VIOLET, fontsize=fs)
        if "tmax" in on:
            ax.plot([C, C], [0, R], color=VIOLET, lw=1.0, ls=":", zorder=3)
            ax.plot(C, R, "o", color=VIOLET, ms=6, zorder=6)
            ax.text(C + 1.2 * u, R + 1.2 * u,
                    rf"$\tau_{{\max}}$ = {mtxt(R)}", ha="left", va="bottom",
                    color=VIOLET, fontsize=fs)
        fig.savefig(ASSETS / fname, dpi=160, facecolor="white")
        plt.close(fig)
        print("wrote", fname)
    return C, R, sA, sB, two_phi


def l8_mohr_frames():
    """L8, Mohr's circle for point A of the go-kart axle: d = 25 mm,
    M = 150 N m, T = 100 N m, so sigma_x = 32M/(pi d^3) = 97.8 MPa and
    tau_xy = 16T/(pi d^3) = 32.6 MPa. Five steps: x; y, the diameter and C;
    the circle; sigma_A and sigma_B; R and 2 phi_p."""
    d, M, T = 25.0, 150e3, 100e3
    sx = 32 * M / (math.pi * d ** 3)
    txy = 16 * T / (math.pi * d ** 3)
    steps = [{"x"}, {"x", "y", "C"}, {"x", "y", "C", "circle"},
             {"x", "y", "C", "circle", "pr"},
             {"x", "y", "C", "circle", "pr", "R", "phi"}]
    return mohr_frames(
        sx, txy,
        [(f"l8-deck-mohr-step{i + 1}.png", s) for i, s in enumerate(steps)],
        figsize=(7.6, 5.0), ylim=(-70, 70), x0=-52, axis=(-30, 158, 66))


def l10_mohr_a_frames():
    """L10, Mohr's circle for point A of the robot wrist's stub: d = 30 mm,
    M = Fl = 4.0 kN x 120 mm, F_a = 8.0 kN, T = 150 N m, so
    sigma_x = 32M/(pi d^3) + 4F_a/(pi d^2) = 192.4 MPa and
    tau_xy = 16T/(pi d^3) = 28.3 MPa. Slide 7: x and y; the circle and its
    two crossings; the free surface's zero. Slide 8 starts from that frame
    (the zero frame), then ranks the three and draws a circle on each pair,
    then marks tau_max."""
    d, F, l, Fa, T = 30.0, 4.0e3, 120.0, 8.0e3, 150e3
    sx = 32 * F * l / (math.pi * d ** 3) + 4 * Fa / (math.pi * d ** 2)
    txy = 16 * T / (math.pi * d ** 3)
    base = {"x", "y", "C", "circle"}
    frames = [("l10-deck-mohr-a-step1.png", {"x", "y"}),
              ("l10-deck-mohr-a-step2.png", base | {"prnum"}),
              ("l10-deck-mohr-a-step3.png", base | {"prnum", "zero"}),
              ("l10-deck-mohr-a-zero-step1.png", base | {"prnum", "zero"}),
              ("l10-deck-mohr-a-step4.png", base | {"three"}),
              ("l10-deck-mohr-a-step5.png", base | {"three", "tmax"})]
    return mohr_frames(sx, txy, frames, figsize=(7.6, 925 / 160),
                       ylim=(-118, 118), x0=-62, axis=(-40, 240, 112),
                       fs=13, xlab="left", ylab="right")


def l9_mohr_frames():
    """L9, Mohr's circle for point A of the mixer shaft: d = 10 mm,
    M = 300 N x 30 mm, T = 300 N x 20 mm, so sigma_x = 32M/(pi d^3) =
    91.7 MPa and tau_xy = 16T/(pi d^3) = 30.6 MPa. Four steps: x; y, the
    diameter and C; the circle; the two crossings and R."""
    d, Ft, a, rp = 10.0, 300.0, 30.0, 20.0
    sx = 32 * Ft * a / (math.pi * d ** 3)
    txy = 16 * Ft * rp / (math.pi * d ** 3)
    steps = [{"x"}, {"x", "y", "C"}, {"x", "y", "C", "circle"},
             {"x", "y", "C", "circle", "prnum", "R"}]
    return mohr_frames(
        sx, txy,
        [(f"l9-deck-mohr-step{i + 1}.png", s) for i, s in enumerate(steps)],
        figsize=(7.6, 5.0), ylim=(-70, 70), x0=-52, axis=(-30, 158, 66))


def l8_wall_three_frames():
    """L8, the air tank's wall at gauge G1: p = 1.2 MPa, r = 150 mm,
    t = 1.8 mm, so the hoop stress pr/t = 100 MPa and the axial stress
    pr/(2t) = 50 MPa, with no shear, and the free surface's zero. Four
    steps: the three principal stresses ranked; the in-plane circle on 100
    and 50; the circle on 50 and 0; the circle on 100 and 0, whose top is
    tau_max. Labels only, one fixed canvas."""
    p, r, t = 1.2, 150.0, 1.8
    s1, s2, s3 = p * r / t, p * r / (2 * t), 0.0
    figsize, ylim, x0 = (7.6, 4.4), (-62, 62), -30
    xlim = (x0, x0 + (ylim[1] - ylim[0]) * figsize[0] / figsize[1])
    u = (ylim[1] - ylim[0]) / 100
    th = [2 * math.pi * k / 400 for k in range(401)]

    def ring(ax, lo, hi, **kw):
        c, rr = (lo + hi) / 2, (hi - lo) / 2
        ax.plot([c + rr * math.cos(q) for q in th],
                [rr * math.sin(q) for q in th], **kw)
        return c, rr

    for step in (1, 2, 3, 4):
        fig, ax = plt.subplots(figsize=figsize, dpi=160)
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_aspect("equal")
        ax.axis("off")
        fig.subplots_adjust(0, 0, 1, 1)
        ax.annotate("", (140, 0), (-15, 0),
                    arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2))
        ax.plot([0, 0], [-58, 58], color=NAVY, lw=1.0)
        ax.text(140, 1.6 * u, r"$\sigma$ (MPa)", ha="right", va="bottom",
                color=NAVY, fontsize=13)
        ax.text(1.4 * u, 58, r"$\tau^{\mathrm{cw}}$", ha="left", va="top",
                color=NAVY, fontsize=13)
        ax.text(1.4 * u, -58, r"$\tau^{\mathrm{ccw}}$", ha="left",
                va="bottom", color=NAVY, fontsize=13)
        if step >= 2:
            c, rr = ring(ax, s2, s1, color=VIOLET, lw=2.2, zorder=3)
            ax.plot(c, rr, "o", color=VIOLET, ms=6, zorder=6)
            ax.text(c + 1.2 * u, rr + 1.2 * u, f"{rr:.0f}", ha="left",
                    va="bottom", color=VIOLET, fontsize=15)
        if step >= 3:
            ring(ax, s3, s2, color=GRAY, lw=1.8, zorder=3)
        if step >= 4:
            c, rr = ring(ax, s3, s1, color=RED, lw=2.4, zorder=4)
            ax.plot(c, rr, "o", color=RED, ms=7, zorder=6)
            ax.text(c + 1.2 * u, rr + 1.2 * u,
                    rf"$\tau_{{\max}}$ = {rr:.0f}", ha="left", va="bottom",
                    color=RED, fontsize=15)
        for v in (s1, s2, s3):
            ax.plot(v, 0, "o", color=NAVY, ms=7, zorder=7)
        ax.text(s3 - 1.5 * u, -2 * u, r"$\sigma_3$ = 0", ha="right",
                va="top", color=NAVY, fontsize=15)
        ax.text(s1 + 1.5 * u, -2 * u, rf"$\sigma_1$ = {s1:.0f}", ha="left",
                va="top", color=NAVY, fontsize=15)
        ax.plot([s2, s2], [-2 * u, -24 * u], color=GRAY, lw=0.9, zorder=2)
        ax.text(s2, -25 * u, rf"$\sigma_2$ = {s2:.0f}", ha="center",
                va="top", color=NAVY, fontsize=15,
                bbox=dict(fc="white", ec="none", pad=1))
        name = f"l8-deck-wall-three-step{step}.png"
        fig.savefig(ASSETS / name, dpi=160, facecolor="white")
        plt.close(fig)
        print("wrote", name)
    return s1, s2, s3


def l10_stub_stresses():
    """The robot wrist's stub at the housing face: d = 30 mm, F = 4.0 kN at
    l = 120 mm, F_a = 8.0 kN, T = 150 N m. Returns sigma_x at A (axial plus
    bending), sigma_x at B (axial only), the torsional shear and the
    largest transverse shear 4V/(3A), in MPa."""
    d, F, l, Fa, T = 30.0, 4.0e3, 120.0, 8.0e3, 150e3
    A = math.pi * d ** 2 / 4
    sxa = 32 * F * l / (math.pi * d ** 3) + Fa / A
    sxb = Fa / A
    tt = 16 * T / (math.pi * d ** 3)
    tv = 4 * F / (3 * A)
    return sxa, sxb, tt, tv


def element_frame(name, sx_label, txy_label, show_s, show_t,
                  figsize=(5.8, 4.3)):
    """One frame of a plane stress element on a fixed canvas (928 x 688
    by default), with the x-y triad at the lower left."""
    fig, ax = plt.subplots(figsize=figsize, dpi=160)
    ax.set_xlim(-2.0, 2.6)
    ax.set_ylim(-1.75, -1.75 + 4.6 * figsize[1] / figsize[0])
    ax.set_aspect("equal")
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    element(ax, sx_label, txy_label, show_s, show_t)
    arrow(ax, -1.85, -1.55, -1.45, -1.55, NAVY, lw=1.4, ms=12)
    arrow(ax, -1.85, -1.55, -1.85, -1.15, NAVY, lw=1.4, ms=12)
    ax.text(-1.4, -1.55, "$x$", va="center", color=NAVY)
    ax.text(-1.85, -1.08, "$y$", ha="center", va="bottom", color=NAVY)
    fig.savefig(ASSETS / name, dpi=160, facecolor="white")
    plt.close(fig)
    print("wrote", name)


def l10_element_frames():
    """L10, the stress elements at A (three steps: empty, sigma_x, then
    the shear and sigma_y = 0) and at B (two steps: the axial stress, then
    the two shears)."""
    sxa, sxb, tt, tv = l10_stub_stresses()
    for step in (1, 2, 3):
        element_frame(f"l10-deck-element-a-step{step}.png",
                      rf"$\sigma_x = {sxa:.1f}$ MPa",
                      rf"$\tau_{{xy}} = {tt:.1f}$ MPa", step >= 2, step >= 3)
    for step in (1, 2):
        element_frame(f"l10-deck-element-b-step{step}.png",
                      rf"$\sigma_x = {sxb:.1f}$ MPa",
                      rf"$\tau_{{xy}} = {tt:.1f} + {tv:.1f}$ MPa", True,
                      step >= 2)
    return sxa, sxb, tt, tv


def cube_frame(name, top_fc, extra):
    """One frame of point A's element drawn as a cube on a fixed 960 x 736
    canvas, isometric, x out of the page to the lower left, y to the lower
    right and z up, so the top face is the shaft's surface. Always drawn:
    sigma_x on the x face, tau_xy on the x face (toward +y) and tau_yx on
    the y face (toward +x). extra(ax, P, top_arrow) draws the step's own
    layers; P projects (X, Y, Z) onto the page."""
    c30, s30 = math.cos(math.radians(30)), math.sin(math.radians(30))

    def P(X, Y, Z):
        return (-X * c30 + Y * c30, Z - X * s30 - Y * s30)

    faces = {
        "x": [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)],
        "y": [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)],
        "z": [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)],
    }
    fills = {"x": "#e1e8f1", "y": "#edf1f7", "z": top_fc}

    def top_arrow(ax, p0, p1, color, lw=2.4, ms=18):
        ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>",
                                     mutation_scale=ms, color=color, lw=lw,
                                     shrinkA=0, shrinkB=0, zorder=5))

    fig, ax = plt.subplots(figsize=(6.0, 4.6), dpi=160)
    ax.set_xlim(-2.1, 2.1)
    ax.set_ylim(-1.62, -1.62 + 4.2 * 4.6 / 6.0)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    for k, pts in faces.items():
        ax.add_patch(plt.Polygon([P(*q) for q in pts], closed=True,
                                 fc=fills[k], ec=NAVY, lw=1.8, zorder=2))
    # sigma_x on the x face, pointing +x (out, to the lower left)
    a0, a1 = P(1.0, 0.5, 0.5), P(1.75, 0.5, 0.5)
    top_arrow(ax, a0, a1, RED)
    ax.text(a1[0] - 0.05, a1[1] - 0.02, r"$\sigma_x$", color=RED,
            fontsize=17, ha="right", va="top")
    # tau_xy on the x face, toward +y
    b0, b1 = P(1, 0.15, 0.72), P(1, 0.75, 0.72)
    top_arrow(ax, b0, b1, BLUE, lw=2.2, ms=15)
    t = P(1, 0.0, 0.95)
    ax.text(t[0] - 0.08, t[1], r"$\tau_{xy}$", color=BLUE, fontsize=17,
            ha="right", va="center")
    # tau_yx on the y face, toward +x
    c0, c1 = P(0.15, 1, 0.72), P(0.75, 1, 0.72)
    top_arrow(ax, c0, c1, BLUE, lw=2.2, ms=15)
    t = P(0.0, 1, 0.95)
    ax.text(t[0] + 0.08, t[1], r"$\tau_{yx}$", color=BLUE, fontsize=17,
            ha="left", va="center")
    extra(ax, P, top_arrow)
    # triad
    o = (-1.55, -1.15)
    for (X, Y, Z), lab in (((1, 0, 0), "x"), ((0, 1, 0), "y"),
                           ((0, 0, 1), "z")):
        d = P(X, Y, Z)
        e = (o[0] + 0.38 * d[0], o[1] + 0.38 * d[1])
        top_arrow(ax, o, e, NAVY, lw=1.3, ms=11)
        ax.text(o[0] + 0.52 * d[0], o[1] + 0.52 * d[1], f"${lab}$",
                color=NAVY, fontsize=14, ha="center", va="center")
    fig.savefig(ASSETS / name, dpi=160, facecolor="white")
    plt.close(fig)
    print("wrote", name)


def l10_cube_a_frames():
    """L10 slide 6, point A's element as a cube. Step 1: the top face is
    the shaft's surface. Step 2: that face marked free, with
    sigma_z = tau_zx = tau_zy = 0."""
    def surface(ax, P, top_arrow):
        ax.text(*P(0.5, 0.5, 1), "surface", color=NAVY, fontsize=14,
                ha="center", va="center", zorder=5)

    def free(ax, P, top_arrow):
        top = P(0.5, 0.5, 1)
        ax.text(*top, "free surface", color=RED, fontsize=14,
                ha="center", va="center", zorder=5)
        ax.plot([top[0] + 0.48, 1.05], [top[1] + 0.06, 1.22], color=GRAY,
                lw=0.9, zorder=4)
        ax.text(1.2, 1.25,
                r"$\sigma_z = \tau_{zx} = \tau_{zy} = 0$", color=RED,
                fontsize=15, ha="center", va="bottom")

    cube_frame("l10-deck-cube-a-step1.png", "#f1f4f9", surface)
    cube_frame("l10-deck-cube-a-step2.png", "#fdeee8", free)


def l10_cube_general_frames():
    """L10 slide 15. Step 1: point A's element, sigma_x and the shear pair,
    with a bare z face. Step 2: a general element, with sigma_y, sigma_z,
    tau_yz (on the y face, toward +z) and tau_zx (on the z face, toward
    +x) added."""
    def bare(ax, P, top_arrow):
        pass

    def general(ax, P, top_arrow):
        a0, a1 = P(0.5, 0.5, 1.0), P(0.5, 0.5, 1.75)
        top_arrow(ax, a0, a1, RED)
        ax.text(a1[0] + 0.08, a1[1] - 0.05, r"$\sigma_z$", color=RED,
                fontsize=17, ha="left", va="center")
        b0, b1 = P(0.5, 1.0, 0.5), P(0.5, 1.75, 0.5)
        top_arrow(ax, b0, b1, RED)
        ax.text(b1[0] + 0.05, b1[1] - 0.02, r"$\sigma_y$", color=RED,
                fontsize=17, ha="left", va="top")
        c0, c1 = P(0.15, 0.8, 1), P(0.7, 0.8, 1)
        top_arrow(ax, c0, c1, VIOLET, lw=2.2, ms=15)
        m = ((c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2)
        ax.plot([m[0] + 0.05, 0.95], [m[1] + 0.03, 1.02], color=GRAY,
                lw=0.9, zorder=4)
        ax.text(0.98, 1.04, r"$\tau_{zx}$", color=VIOLET, fontsize=17,
                ha="left", va="bottom")
        d0, d1 = P(0.8, 1, 0.1), P(0.8, 1, 0.5)
        top_arrow(ax, d0, d1, GREEN, lw=2.2, ms=15)
        ax.text(d0[0] + 0.07, (d0[1] + d1[1]) / 2, r"$\tau_{yz}$",
                color=GREEN, fontsize=17, ha="left", va="center")

    cube_frame("l10-deck-cube-general-step1.png", "#f1f4f9", bare)
    cube_frame("l10-deck-cube-general-step2.png", "#f1f4f9", general)


def l9_element_frames():
    """L9, the stress element at point A of the mixer shaft, on the
    896 x 672 canvas: empty; sigma_x = 32M/(pi d^3) = 91.7 MPa; then
    tau_xy = 16T/(pi d^3) = 30.6 MPa and sigma_y = 0. d = 10 mm,
    M = 300 N x 30 mm, T = 300 N x 20 mm."""
    d, Ft, a, rp = 10.0, 300.0, 30.0, 20.0
    sx = 32 * Ft * a / (math.pi * d ** 3)
    txy = 16 * Ft * rp / (math.pi * d ** 3)
    for step in (1, 2, 3):
        element_frame(f"l9-deck-element-step{step}.png",
                      rf"$\sigma_x = {sx:.1f}$ MPa",
                      rf"$\tau_{{xy}} = {txy:.1f}$ MPa", step >= 2,
                      step >= 3, figsize=(5.6, 4.2))
    return sx, txy


def l10_section_frames():
    """L10, the stub's round section at the housing face, seen from the
    free end, on a fixed 1216 x 752 canvas in pixel units. Step 1: the
    section and its neutral axis. Step 2: sigma_x through the height,
    F_a/A + 32M/(pi d^3) at the top and F_a/A - 32M/(pi d^3) at the bottom.
    Step 3: the torsional shear round the surface and the transverse shear
    from V, parabolic, 4V/(3A) on the neutral axis. Step 4: points A and B.
    Labels only."""
    sxa, sxb, tt, tv = l10_stub_stresses()
    sb = sxa - sxb                      # the bending term alone
    s_top, s_bot = sxb + sb, sxb - sb
    cx, cy, R = 617.0, 295.0, 140.0
    xs, xv = 210.0, 950.0               # the two plots' axes
    ks, kv = 0.582, 12.0                # pixels per MPa in each plot
    ytop, ybot = cy + R, cy - R
    for step in (1, 2, 3, 4):
        fig = plt.figure(figsize=(7.6, 4.7), dpi=160)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, 1216)
        ax.set_ylim(0, 752)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.add_patch(Circle((cx, cy), R, fc="#dce3ee", ec=NAVY, lw=2.4,
                            zorder=3))
        ax.plot([cx - R - 25, cx + R + 25], [cy, cy], color=GRAY, lw=1.4,
                ls=(0, (5, 3)), zorder=4)
        ax.text(cx - R - 30, cy, "neutral axis", ha="right", va="center",
                color=GRAY, fontsize=13)
        if step >= 2:
            ax.plot([xs, xs], [ybot - 18, ytop + 18], color=NAVY, lw=1.6)
            ax.add_patch(plt.Polygon(
                [(xs, ytop), (xs + ks * s_top, ytop),
                 (xs + ks * s_bot, ybot), (xs, ybot)], closed=True,
                fc="#efdcd6", ec="none", zorder=1))
            ax.plot([xs + ks * s_top, xs + ks * s_bot], [ytop, ybot],
                    color=RED, lw=2.6, zorder=2)
            ax.text(xs + ks * s_top + 8, ytop + 12, mtxt(s_top), ha="center",
                    va="bottom", color=RED, fontsize=15)
            ax.text(xs + ks * s_bot - 8, ybot - 12, mtxt(s_bot), ha="center",
                    va="top", color=RED, fontsize=15)
            ax.text(xs - 85, cy, "$\\sigma_x$\n(MPa)", ha="center",
                    va="center", color=RED, fontsize=15, linespacing=1.3)
        if step >= 3:
            for deg in (25, 65, 115, 155, 205, 245, 295, 335):
                t0, t1 = math.radians(deg - 10), math.radians(deg + 10)
                r = 1.3 * R
                ax.add_patch(FancyArrowPatch(
                    (cx + r * math.cos(t0), cy + r * math.sin(t0)),
                    (cx + r * math.cos(t1), cy + r * math.sin(t1)),
                    arrowstyle="-|>", mutation_scale=14, color=BLUE, lw=2.0,
                    shrinkA=0, shrinkB=0, zorder=5))
            ax.text(cx, ybot - 70, rf"$\tau$ from $T$ = {tt:.1f} MPa",
                    ha="center", va="top", color=BLUE, fontsize=15)
            ys = [ybot + (ytop - ybot) * k / 100 for k in range(101)]
            xsv = [xv + kv * tv * (1 - ((y - cy) / R) ** 2) for y in ys]
            ax.add_patch(plt.Polygon(list(zip(xsv, ys)), closed=True,
                                     fc="#d3e3ea", ec="none", zorder=1))
            ax.plot(xsv, ys, color=BLUE, lw=2.2, zorder=2)
            ax.plot([xv, xv], [ybot - 18, ytop + 18], color=NAVY, lw=1.6)
            ax.text(xv + 20, ytop + 12, "0", ha="center", va="bottom",
                    color=BLUE, fontsize=15)
            ax.text(xv + kv * tv + 14, cy, f"{tv:.1f}", ha="left",
                    va="center", color=BLUE, fontsize=15)
            ax.text(xv + 55, ybot - 22, r"$\tau$ from $V$ (MPa)",
                    ha="center", va="top", color=BLUE, fontsize=15)
        if step >= 4:
            ax.plot(cx, ytop, "o", color=RED, ms=11, zorder=7)
            ax.text(cx, ytop + 30, "A", ha="center", va="bottom", color=RED,
                    fontsize=20, fontweight="bold")
            ax.plot(cx + R, cy, "o", color=BLUE, ms=11, zorder=7)
            ax.text(cx + R + 22, cy, "B", ha="left", va="center", color=BLUE,
                    fontsize=20, fontweight="bold")
        name = f"l10-deck-section-step{step}.png"
        fig.savefig(ASSETS / name, dpi=160, facecolor="white")
        plt.close(fig)
        print("wrote", name)
    return s_top, s_bot, tt, tv


def l9_rank_frames():
    """L9, ranking with the free surface's zero at point A of the mixer
    shaft (d = 10 mm, M = 300 N x 30 mm, T = 300 N x 20 mm): step 1, the
    in-plane circle from sigma_B to sigma_A; step 2, the zero added and the
    two circles it makes; step 3, ranked, with the largest circle and
    tau_max = (sigma_1 - sigma_3)/2. Labels only, one fixed canvas."""
    d, Ft, a, rp = 10.0, 300.0, 30.0, 20.0
    sx = 32 * Ft * a / (math.pi * d ** 3)
    txy = 16 * Ft * rp / (math.pi * d ** 3)
    C, R = sx / 2, math.hypot(sx / 2, txy)
    sA, sB = C + R, C - R
    figsize, ylim, x0 = (7.6, 4.6), (-66, 66), -50
    xlim = (x0, x0 + (ylim[1] - ylim[0]) * figsize[0] / figsize[1])
    u = (ylim[1] - ylim[0]) / 100
    th = [2 * math.pi * k / 400 for k in range(401)]

    def ring(ax, lo, hi, **kw):
        c, rr = (lo + hi) / 2, (hi - lo) / 2
        ax.plot([c + rr * math.cos(q) for q in th],
                [rr * math.sin(q) for q in th], **kw)

    for step in (1, 2, 3):
        fig, ax = plt.subplots(figsize=figsize, dpi=160)
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_aspect("equal")
        ax.axis("off")
        fig.subplots_adjust(0, 0, 1, 1)
        ax.annotate("", (150, 0), (-35, 0),
                    arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2))
        ax.plot([0, 0], [-62, 62], color=NAVY, lw=1.0)
        ax.text(150, -2.2 * u, r"$\sigma$ (MPa)", ha="right", va="top",
                color=NAVY, fontsize=13)
        ax.text(1.4 * u, 62, r"$\tau^{\mathrm{cw}}$", ha="left", va="top",
                color=NAVY, fontsize=13)
        ax.text(1.4 * u, -62, r"$\tau^{\mathrm{ccw}}$", ha="left",
                va="bottom", color=NAVY, fontsize=13)
        if step == 1:
            ring(ax, sB, sA, color=VIOLET, lw=2.2, zorder=3)
        else:
            ring(ax, 0, sA, color=FAINT, lw=1.6, zorder=2)
            ring(ax, sB, 0, color=FAINT, lw=1.6, zorder=2)
            ring(ax, sB, sA, color=VIOLET if step == 3 else FAINT,
                 lw=2.4 if step == 3 else 1.6, zorder=3)
            ax.plot(0, 0, "o", color=GREEN, ms=8, zorder=7)
        for v in (sA, sB):
            ax.plot(v, 0, "o", color=NAVY, ms=6, zorder=6)
        if step < 3:
            left, right, mid = mtxt(sB), mtxt(sA), "0"
        else:
            left = rf"$\sigma_3$ = {mtxt(sB)}"
            right = rf"$\sigma_1$ = {mtxt(sA)}"
            mid = r"$\sigma_2$ = 0"
        ax.text(sB - 1.3 * u, 1.6 * u, left, ha="right", va="bottom",
                color=VIOLET, fontsize=15)
        ax.text(sA + 1.3 * u, 1.6 * u, right, ha="left", va="bottom",
                color=VIOLET, fontsize=15)
        if step >= 2:
            ax.text(2.5 * u, -1.8 * u, mid, ha="left", va="top",
                    color=GREEN, fontsize=15)
        if step == 3:
            ax.plot(C, R, "o", color=VIOLET, ms=6, zorder=6)
            ax.text(C + 1.2 * u, R + 1.2 * u, rf"$\tau_{{\max}}$ = {mtxt(R)}",
                    ha="left", va="bottom", color=VIOLET, fontsize=15)
        name = f"l9-deck-rank-step{step}.png"
        fig.savefig(ASSETS / name, dpi=160, facecolor="white")
        plt.close(fig)
        print("wrote", name)
    return sA, sB, R


def l9_section_frames():
    """L9, the mixer shaft's round section at bearing 2, on a fixed
    1216 x 768 canvas in pixel units. The slide stacks steps 2 to 5 (there
    is no step 1). Step 2: the section, its neutral axis and the bending
    stress, linear through the height, tension on top. Step 3: the
    torsional shear along the vertical diameter, linear from zero at the
    axis. Step 4: the transverse shear from V, parabolic, zero at the top
    and bottom. Step 5: the critical point on top. The shapes are drawn to
    show how each stress varies; no values are drawn. Labels only."""
    cx, cy, R = 275.0, 389.0, 155.0
    xs, xv = 646.0, 1002.0             # the two plots' axes
    smax, vmax = 118.0, 93.0           # plot widths at the extremes (px)
    ytop, ybot = cy + R, cy - R
    for step in (2, 3, 4, 5):
        fig = plt.figure(figsize=(7.6, 4.8), dpi=160)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, 1216)
        ax.set_ylim(0, 768)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.add_patch(Circle((cx, cy), R, fc="#e3e9f1", ec=NAVY, lw=2.6,
                            zorder=3))
        ax.plot([cx - R - 30, cx + R + 30], [cy, cy], color=GRAY, lw=1.4,
                ls=(0, (5, 3)), zorder=4)
        for y in (ytop, ybot):
            ax.plot([cx, xs], [y, y], color="#c8c8c8", lw=1.0,
                    ls=(0, (1, 2)), zorder=1)
        # bending stress: linear, tension on top
        ax.plot([xs, xs], [ybot, ytop], color=NAVY, lw=2.0, zorder=2)
        ax.plot([xs + smax, xs - smax], [ytop, ybot], color=RED, lw=1.6,
                zorder=2)
        for k in range(-4, 5):
            if k == 0:
                continue
            y = cy + R * k / 4
            arrow(ax, xs, y, xs + smax * k / 4, y, RED, lw=2.2, ms=14)
        ax.text(xs, ytop + 55, r"bending $\sigma$", ha="center",
                va="bottom", color=RED, fontsize=17)
        ax.text(xs + smax + 14, ytop, "tension", ha="left", va="center",
                color=RED, fontsize=15)
        ax.text(xs - smax, ybot - 16, "compression", ha="center", va="top",
                color=RED, fontsize=15)
        if step >= 3:
            for k in (-3, -2, -1, 1, 2, 3):
                y = cy + R * 0.865 * k / 3
                half = 0.746 * abs(y - cy) / 2
                d = 1 if k > 0 else -1
                ax.add_patch(FancyArrowPatch(
                    (cx - d * half, y), (cx + d * half, y),
                    arrowstyle="-|>", mutation_scale=15, color=BLUE, lw=2.6,
                    shrinkA=0, shrinkB=0, zorder=5))
            ax.text(cx, ybot - 30, r"torsion $\tau$", ha="center", va="top",
                    color=BLUE, fontsize=17)
        if step >= 4:
            ys = [ybot + (ytop - ybot) * k / 100 for k in range(101)]
            ax.plot([xv + vmax * (1 - ((y - cy) / R) ** 2) for y in ys], ys,
                    color=GREEN, lw=1.8, zorder=2)
            ax.plot([xv, xv], [ybot, ytop], color=NAVY, lw=2.0, zorder=2)
            for k in range(-3, 4):
                y = cy + R * k / 4
                L = vmax * (1 - (k / 4) ** 2)
                arrow(ax, xv, y, xv + L, y, GREEN, lw=2.2, ms=14)
            ax.text(xv + 38, ytop + 40, "transverse\nshear from $V$",
                    ha="center", va="bottom", color=GREEN, fontsize=17,
                    linespacing=1.1)
        if step >= 5:
            ax.plot(cx, ytop, "o", color=VIOLET, ms=12, zorder=7)
            ax.plot([cx - 12, cx - 70], [ytop + 8, ytop + 60], color=GRAY,
                    lw=0.9, zorder=6)
            ax.text(cx - 75, ytop + 64, "critical point", ha="center",
                    va="bottom", color=VIOLET, fontsize=17)
        name = f"l9-deck-section-step{step}.png"
        fig.savefig(ASSETS / name, dpi=160, facecolor="white")
        plt.close(fig)
        print("wrote", name)


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    for name in COPIES:
        shutil.copyfile(HERE / name, ASSETS / name)
        print("copied", name)
    l8_axle_loads()
    l8_axle_element()
    l9_mixer_cut()
    l9_slips()
    l10_wrist_moment()
    l10_trap_frames()
    l8_mohr_frames()
    l10_mohr_a_frames()
    l9_mohr_frames()
    l8_wall_three_frames()
    l10_element_frames()
    l10_cube_a_frames()
    l9_element_frames()
    l10_section_frames()
    l9_rank_frames()
    l10_cube_general_frames()
    l9_section_frames()


if __name__ == "__main__":
    main()
