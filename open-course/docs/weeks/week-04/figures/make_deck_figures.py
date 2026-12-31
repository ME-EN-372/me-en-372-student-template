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


if __name__ == "__main__":
    main()
