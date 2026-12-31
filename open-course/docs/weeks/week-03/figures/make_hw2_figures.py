"""Figures for Homework 2 and its key (matplotlib only).

Problem figures show the givens; key figures show the solved diagrams. Sign
conventions as in make_diagrams.py: Shigley Figure 3-3 for V and M, and
sigma_x = -M y / I with y up from the neutral axis, tension drawn to the right.
Every number drawn here is computed below from the problem's givens, the same
inputs that checks/check_week03.py recomputes. No sentences are drawn into the
images: captions live in the pages.

Run:  python make_hw2_figures.py
"""
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

from make_diagrams import (COMP, FILL, HERE, INK, LOAD, REACT, SHADE, TENS,
                           arrow, label_y, pin, plt, rects, roller,
                           section_props, stress_profile, vm_axes)

G = 9.81
GRAY = "#6b7280"


def dimline(ax, p0, p1, text, side="below", fs=11, color=GRAY):
    """Dimension line with arrows at both ends and its text beside it."""
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle="<->", color=color, lw=1,
                                shrinkA=0, shrinkB=0))
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    ha, va, off = {"below": ("center", "top", (0, -3)),
                   "above": ("center", "bottom", (0, 3)),
                   "left": ("right", "center", (-4, 0)),
                   "right": ("left", "center", (4, 0))}[side]
    ax.annotate(text, (mx, my), xytext=off, textcoords="offset points",
                ha=ha, va=va, fontsize=fs, color="#374151")


def clean(ax):
    ax.set_aspect("equal")
    ax.axis("off")


# ----------------------------------------------------- Problem 2, crossbar
def crossbar():
    fig = plt.figure(figsize=(10, 6.2))
    ax = fig.add_axes([0.03, 0.55, 0.94, 0.42])
    Lf, x1c, x2c = 1000.0, 200.0, 650.0     # span and the two clamps
    ax.plot([0, Lf], [0, 0], color=INK, lw=5, solid_capstyle="butt")
    pin(ax, 0, -8, 34); roller(ax, Lf, -8, 34)
    for x in (x1c, x2c):
        arrow(ax, (x, 90), (x, 5), LOAD)
        ax.text(x + 10, 75, "clamp", color=LOAD)
    for x0, x1 in ((0, x1c), (x1c, x2c), (x2c, Lf)):
        dimline(ax, (x0, -70), (x1, -70), f"{x1 - x0:.0f}", side="below")
    ax.text(Lf + 20, -70, "mm", ha="left", va="center", color="#374151",
            fontsize=11)
    ax.set_xlim(-60, Lf + 90)
    ax.set_ylim(-110, 110)
    ax.axis("off")
    # the two sections, to one scale
    ax2 = fig.add_axes([0.08, 0.02, 0.84, 0.48])
    rects(ax2, [(0, 11, 33, 8)])
    dimline(ax2, (0, 7), (33, 7), "33", side="below")
    dimline(ax2, (-4, 11), (-4, 19), "8", side="left")
    tx = 80
    rects(ax2, [(tx, 0, 40, 30)])
    ax2.add_patch(Rectangle((tx + 2, 2), 36, 26, fc="white", ec=INK, lw=1.4))
    dimline(ax2, (tx, -4), (tx + 40, -4), "40", side="below")
    dimline(ax2, (tx + 44, 0), (tx + 44, 30), "30", side="right")
    ax2.annotate("2.0 walls", xy=(tx + 1, 15), xytext=(tx - 20, 34),
                 fontsize=11, color="#374151",
                 arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
    ax2.text(16.5, 26, "solid", ha="center", fontsize=12)
    ax2.text(tx + 20, 35, "tube", ha="center", fontsize=12)
    ax2.set_xlim(-20, 150)
    ax2.set_ylim(-14, 42)
    clean(ax2)
    fig.savefig(HERE / "hw2-p2-crossbar.png")
    plt.close(fig)


# ----------------------------------------------------- Problem 3, press bed
CH_H, CH_B, CH_TF, CH_TW, GAP = 150.0, 50.0, 9.0, 6.0, 30.0


def channel_pair():
    """Rectangles for two channels back to back, webs either side of the
    gap, y from 0 (bottom) to 150."""
    rs = []
    for s in (-1, 1):
        xw = s * GAP / 2 if s > 0 else -GAP / 2 - CH_TW
        xf = xw if s > 0 else -GAP / 2 - CH_B
        rs += [(xw, CH_TF, CH_TW, CH_H - 2 * CH_TF),
               (xf, 0, CH_B, CH_TF), (xf, CH_H - CH_TF, CH_B, CH_TF)]
    return rs


def press_bed():
    fig = plt.figure(figsize=(11, 4.2))
    ax = fig.add_axes([0.02, 0.05, 0.56, 0.9])
    Lb = 600.0
    ax.add_patch(Rectangle((-30, -25), Lb + 60, 50, fc="#e5e7eb", ec=INK,
                           lw=1.4))
    for x in (0, Lb):
        ax.add_patch(plt.Circle((x, 0), 12, fc="white", ec=INK, lw=1.4))
    pin(ax, 0, -27, 40); pin(ax, Lb, -27, 40)
    ax.add_patch(Rectangle((Lb / 2 - 40, 25), 80, 40, fc="#cfd6de", ec=INK,
                           lw=1.2))
    arrow(ax, (Lb / 2, 190), (Lb / 2, 68), LOAD, lw=2.4)
    ax.text(Lb / 2 + 12, 160, "100 kN", color=LOAD, fontweight="bold")
    dimline(ax, (0, -95), (Lb / 2, -95), "300", side="below")
    dimline(ax, (Lb / 2, -95), (Lb, -95), "300", side="below")
    ax.text(Lb + 40, -95, "mm", va="center", color="#374151", fontsize=11)
    ax.set_xlim(-70, Lb + 110)
    ax.set_ylim(-150, 200)
    clean(ax)
    ax2 = fig.add_axes([0.62, 0.05, 0.36, 0.9])
    rects(ax2, channel_pair())
    x_r = GAP / 2 + CH_B
    dimline(ax2, (x_r + 10, 0), (x_r + 10, CH_H), "150", side="right")
    dimline(ax2, (GAP / 2, CH_H + 10), (x_r, CH_H + 10), "50", side="above")
    ax2.annotate("9", xy=(x_r - 6, CH_H - 4.5), xytext=(x_r + 22, CH_H - 25),
                 fontsize=11, color="#374151",
                 arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
    ax2.annotate("6", xy=(GAP / 2 + 3, 75), xytext=(GAP / 2 + 26, 90),
                 fontsize=11, color="#374151",
                 arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
    ax2.set_xlim(-80, 125)
    ax2.set_ylim(-15, 185)
    clean(ax2)
    fig.savefig(HERE / "hw2-p3-press-bed.png")
    plt.close(fig)


# ------------------------------------------------- Problem 4, runway beam
IB_H, IB_B, IB_TF, IB_TW, PL_B, PL_T = 200.0, 100.0, 8.5, 5.6, 120.0, 10.0


def runway_section_rects():
    beam = [(-IB_B / 2, 0, IB_B, IB_TF), (-IB_TW / 2, IB_TF, IB_TW,
                                          IB_H - 2 * IB_TF),
            (-IB_B / 2, IB_H - IB_TF, IB_B, IB_TF)]
    plate = [(-PL_B / 2, IB_H, PL_B, PL_T)]
    return beam, plate


def draw_bolts(ax):
    for xb in (-30, 30):
        ax.add_patch(Rectangle((xb - 5, IB_H - IB_TF - 6), 10,
                               IB_TF + PL_T + 12, fc="#4b5563", ec=INK, lw=0.8))


def runway():
    fig = plt.figure(figsize=(11, 4.4))
    ax = fig.add_axes([0.02, 0.05, 0.58, 0.9])
    Lr = 4.0
    h = 0.2
    ax.add_patch(Rectangle((0, 0), Lr, h, fc="#e5e7eb", ec=INK, lw=1.4))
    ax.add_patch(Rectangle((0, h), Lr, 0.05, fc="#cbd5e1", ec=INK, lw=1.0))
    pin(ax, 0, 0, 0.16); roller(ax, Lr, 0, 0.16)
    xt = 1.4
    ax.add_patch(Rectangle((xt - 0.18, -0.07), 0.36, 0.1, fc="#9ca3af",
                           ec=INK, lw=1.0))
    for dx in (-0.12, 0.12):
        ax.add_patch(plt.Circle((xt + dx, 0.04), 0.035, fc="white", ec=INK,
                                lw=1.0))
    ax.add_patch(Rectangle((xt - 0.13, -0.42), 0.26, 0.3, fc="#d97706",
                           ec=INK, lw=1.0))
    ax.plot([xt, xt], [-0.42, -0.75], color=INK, lw=1.2)
    arrow(ax, (xt, -0.8), (xt, -1.25), LOAD, lw=2.4)
    ax.text(xt + 0.07, -1.1, "$W$", color=LOAD, fontsize=14)
    dimline(ax, (0, -1.45), (Lr, -1.45), "4.0 m", side="below")
    ax.set_xlim(-0.3, Lr + 0.3)
    ax.set_ylim(-1.75, 0.45)
    clean(ax)
    ax2 = fig.add_axes([0.64, 0.05, 0.34, 0.9])
    beam, plate = runway_section_rects()
    rects(ax2, beam)
    rects(ax2, plate, fc="#cbd5e1")
    draw_bolts(ax2)
    dimline(ax2, (75, 0), (75, IB_H), "200", side="right")
    dimline(ax2, (-IB_B / 2, -12), (IB_B / 2, -12), "100", side="below")
    dimline(ax2, (-PL_B / 2, IB_H + PL_T + 14), (PL_B / 2, IB_H + PL_T + 14),
            "120", side="above")
    ax2.annotate("10", xy=(PL_B / 2 - 3, IB_H + 5), xytext=(PL_B / 2 + 12,
                 IB_H + 22), fontsize=11, color="#374151",
                 arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
    ax2.annotate("8.5", xy=(IB_B / 2 - 4, IB_TF / 2), xytext=(IB_B / 2 + 14,
                 18), fontsize=11, color="#374151",
                 arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
    ax2.annotate("5.6", xy=(IB_TW / 2, 100), xytext=(26, 115), fontsize=11,
                 color="#374151",
                 arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
    ax2.set_xlim(-80, 125)
    ax2.set_ylim(-35, 250)
    clean(ax2)
    fig.savefig(HERE / "hw2-p4-runway.png")
    plt.close(fig)


# ------------------------------------------------------------ Key figures
def wall(ax, x, y0, y1, d=0.025):
    """A fixed support: a thick line with hatching on its left."""
    ax.plot([x, x], [y0, y1], color=INK, lw=2.2)
    for yy in np.linspace(y0, y1, 7):
        ax.plot([x, x - d], [yy, yy - d], color=INK, lw=1.0)


def key_p1_vm():
    F = 2 * (180 / 2) * G                 # N on one arm, set down hard
    a = 0.50                               # m, sleeve face to the bar
    M0 = -F * a                            # N m at the sleeve, hogging
    fig, axs = vm_axes("m")
    ax = axs[0]
    ax.plot([0, a], [0, 0], color=INK, lw=4, solid_capstyle="butt")
    wall(ax, 0, -0.07, 0.07)
    arrow(ax, (a, 0.16), (a, 0.01), LOAD)
    ax.text(a - 0.012, 0.13, f"{F:.0f} N", color=LOAD, ha="right")
    arrow(ax, (-0.045, -0.2), (-0.045, -0.02), REACT)
    ax.text(-0.055, -0.17, f"{F:.0f} N", color=REACT, ha="right")
    ax.add_patch(FancyArrowPatch((-0.03, 0.07), (-0.03, -0.07),
                                 connectionstyle="arc3,rad=0.6",
                                 arrowstyle="-|>", mutation_scale=13,
                                 color=REACT, lw=1.8, shrinkA=0, shrinkB=0))
    ax.text(-0.075, 0.12, f"{-M0:.1f} N m", color=REACT, ha="right")
    ax.set_ylim(-0.22, 0.2)
    ax.set_xlim(-0.2, a + 0.03)
    axs[1].fill_between([0, a], [F, F], color=FILL)
    axs[1].plot([0, 0, a, a], [0, F, F, 0], color=INK, lw=1.6)
    label_y(axs[1], "$V$ (N)")
    axs[1].set_yticks([0, F])
    axs[1].set_yticklabels(["0", f"{F:.0f}"])
    axs[2].fill_between([0, a], [M0, 0], color=FILL)
    axs[2].plot([0, 0, a], [0, M0, 0], color=INK, lw=1.6)
    label_y(axs[2], "$M$ (N m)")
    axs[2].set_yticks([M0, 0]); axs[2].set_yticklabels([f"{M0:.1f}", "0"])
    axs[2].set_xticks([0, a])
    axs[2].set_xticklabels(["0", "0.50"])
    fig.savefig(HERE / "key-p1-vm.png")
    plt.close(fig)
    return F, M0


def key_p2_stress():
    P = 300 * G / 4
    R_R = P * (200.0 + 650.0) / 1000.0     # right foot, clamps at 200 and 650
    M = R_R * 350.0                        # N mm under the second clamp, sagging
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.0))
    out = []
    for ax, (b, h, hollow, name) in zip(axs, ((33, 8, None, "solid"),
                                              (40, 30, (36, 26), "tube"))):
        if hollow:
            rs = [(-b / 2, -h / 2, b, h)]
            rects(ax, rs)
            ax.add_patch(Rectangle((-hollow[0] / 2, -hollow[1] / 2), *hollow,
                                   fc="white", ec=INK, lw=1.4))
            I = (b * h ** 3 - hollow[0] * hollow[1] ** 3) / 12
        else:
            rects(ax, [(-b / 2, -h / 2, b, h)])
            I = b * h ** 3 / 12
        s_top, s_bot = -M * (h / 2) / I, -M * (-h / 2) / I
        stress_profile(ax, 72, -h / 2, h / 2, s_bot, s_top, scale=0.08,
                       gap=2.0)
        ax.plot([-30, 34], [0, 0], color=INK, lw=0.8, ls="--")
        ax.text(-31, 0, "NA", ha="right", va="center")
        ax.set_xlim(-45, 175)
        ax.set_ylim(-20, 20)
        clean(ax)
        out.append(s_bot)
    fig.savefig(HERE / "key-p2-stress.png")
    plt.close(fig)
    return out


def key_p3_section():
    F, Lb = 100e3, 600.0
    V, M = F / 2, F * Lb / 4
    rs = channel_pair()
    A, yb, I = section_props(rs)
    fig, ax = plt.subplots(figsize=(11, 4.6))
    rects(ax, rs)
    ax.plot([-100, 100], [yb, yb], color=INK, lw=0.8, ls="--")
    ax.text(-102, yb, "NA", ha="right", va="center")
    s_top, s_bot = -M * (CH_H - yb) / I, -M * (0 - yb) / I
    stress_profile(ax, 120, 0, CH_H, s_bot, s_top, scale=0.42, gap=3)
    ax.text(120, -12, r"$\sigma$", ha="center", va="top")
    # shear stress through the depth, both webs at the neutral axis
    x0, sc = 260, 2.0
    y = np.linspace(0, CH_H, 3001)
    yy = y - yb
    hc = CH_H / 2
    in_fl = np.abs(yy) >= hc - CH_TF
    Q = np.where(in_fl, 2 * CH_B * (hc ** 2 - yy ** 2) / 2,
                 2 * (CH_B * CH_TF * (hc - CH_TF / 2)
                      + CH_TW * ((hc - CH_TF) ** 2 - yy ** 2) / 2))
    b = np.where(in_fl, 2 * CH_B, 2 * CH_TW)
    tau = V * Q / (I * b)
    ax.plot([x0, x0], [0, CH_H], color=INK, lw=1.0)
    ax.fill_betweenx(y, x0, x0 + tau * sc, color="#d9e6c3")
    ax.plot(x0 + tau * sc, y, color=INK, lw=1.4)
    tmax = tau.max()
    ax.text(x0 + tmax * sc + 3, yb, f"{tmax:.1f} MPa", va="center")
    ax.text(x0, -12, r"$\tau$", ha="center", va="top")
    ax.set_xlim(-130, 380)
    ax.set_ylim(-28, 165)
    clean(ax)
    fig.savefig(HERE / "key-p3-section.png")
    plt.close(fig)
    return I, s_bot, tmax


def key_p4_cases():
    W, Lr = 25.0, 4.0                       # kN, m
    fig, axs = plt.subplots(2, 2, figsize=(11, 5.2), sharex=True,
                            gridspec_kw={"height_ratios": [1, 1.2]})
    for col, xt in ((0, Lr / 2), (1, 0.25)):
        ax = axs[0, col]
        ax.plot([0, Lr], [0, 0], color=INK, lw=4, solid_capstyle="butt")
        for xs_ in (0, Lr):                 # supports, drawn to this scale
            ax.add_patch(Polygon([(xs_, -0.02), (xs_ - 0.12, -0.2),
                                  (xs_ + 0.12, -0.2)], closed=True,
                                 fc="white", ec=INK, lw=1.4))
            ax.plot([xs_ - 0.2, xs_ + 0.2], [-0.2, -0.2], color=INK, lw=1.4)
        arrow(ax, (xt, -0.03), (xt, -0.55), LOAD)
        ax.text(xt + 0.08, -0.45, "25 kN", color=LOAD)
        ax.set_ylim(-0.6, 0.12)
        ax.set_xlim(-0.2, Lr + 0.2)
        ax.axis("off")
    x = np.linspace(0, Lr, 801)
    Mmid = np.where(x <= Lr / 2, W * x / 2, W * (Lr - x) / 2)
    a2 = axs[1, 0]
    a2.fill_between(x, Mmid, color=FILL)
    a2.plot(x, Mmid, color=INK, lw=1.6)
    label_y(a2, "$M$ (kN m)")
    a2.set_yticks([0, W * Lr / 4]); a2.set_yticklabels(["0", f"{W*Lr/4:.0f}"])
    xt = 0.25
    RA = W * (Lr - xt) / Lr
    Vn = np.where(x < xt, RA, RA - W)
    env = W * np.maximum(1 - x / Lr, x / Lr)
    a3 = axs[1, 1]
    a3.fill_between(x, Vn, color=FILL)
    a3.plot(x, Vn, color=INK, lw=1.6)
    a3.plot(x, env, color=REACT, lw=1.2, ls="--")
    a3.plot(x, -env, color=REACT, lw=1.2, ls="--")
    label_y(a3, "$V$ (kN)")
    a3.set_yticks([-W, -W / 2, 0, W / 2, W])
    a3.set_yticklabels([f"{-W:.0f}", f"{-W/2:.1f}", "0", f"{W/2:.1f}",
                        f"{W:.0f}"])
    a3.annotate(f"{RA:.1f}", (xt / 2, RA), xytext=(xt + 0.15, RA - 4),
                fontsize=11, arrowprops=dict(arrowstyle="-", color=GRAY,
                                             lw=0.8))
    for a in (a2, a3):
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
        a.axhline(0, color="#9ca3af", lw=0.8)
        a.set_xlabel("$x$ (m)")
        a.set_xticks([0, 1, 2, 3, 4])
    fig.tight_layout()
    fig.savefig(HERE / "key-p4-cases.png")
    plt.close(fig)
    return RA


def key_p4_section():
    W, Lr = 25e3, 4000.0
    M = -W * Lr / 4                         # sign chosen so sagging is
    M = -M                                  # positive: bottom in tension
    beam, plate = runway_section_rects()
    A, yb, I = section_props(beam + plate)
    fig, ax = plt.subplots(figsize=(10, 5.0))
    rects(ax, beam)
    rects(ax, plate, fc=SHADE)
    draw_bolts(ax)
    ax.plot([-80, 80], [yb, yb], color=INK, lw=0.8, ls="--")
    ax.text(-82, yb, "NA", ha="right", va="center")
    dimline(ax, (-72, 0), (-72, yb), f"{yb:.1f}", side="left")
    ytop = IB_H + PL_T
    s_top, s_bot = -M * (ytop - yb) / I, -M * (0 - yb) / I
    stress_profile(ax, 150, 0, ytop, s_bot, s_top, scale=0.6, gap=3)
    ax.text(0, ytop + 6, "$A'$", ha="center", va="bottom")
    ax.set_xlim(-150, 300)
    ax.set_ylim(-15, 235)
    clean(ax)
    fig.savefig(HERE / "key-p4-section.png")
    plt.close(fig)
    return yb, I, s_bot, s_top


if __name__ == "__main__":
    crossbar()
    press_bed()
    runway()
    print("P1 key W, M:", key_p1_vm())
    print("P2 key bottom stresses:", key_p2_stress())
    print("P3 key I, sigma_bottom, tau_max:", key_p3_section())
    print("P4 key R_A for the hoist 0.25 m from A:", key_p4_cases())
    print("P4 key ybar, I, sigma_bottom, sigma_top:", key_p4_section())
