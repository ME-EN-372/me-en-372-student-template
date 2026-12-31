"""Free-body, shear and moment diagrams for Week 2 (matplotlib only).

Sign convention: Shigley Figure 3-3 (Section 3-2, page 96). Positive shear V
acts up on the left face of a slice and down on its right face; positive
bending moment M sags the beam (compresses the top). Load intensity q is
positive upward, so a downward load of 5 kN/m is q = -5 kN/m.

Every number drawn here is computed below from the stated inputs, the same
inputs that checks/check_week02.py recomputes. No sentences are drawn into the
images: captions live in the pages.

Run:  python make_diagrams.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, FancyArrowPatch, Polygon, Rectangle

HERE = Path(__file__).resolve().parent
INK, LOAD, REACT, FILL = "#1f2933", "#1d4ed8", "#b91c1c", "#dbe4f3"
plt.rcParams.update({"font.size": 12, "font.family": "DejaVu Sans",
                     "savefig.dpi": 200, "savefig.bbox": "tight",
                     "savefig.facecolor": "white"})


def arrow(ax, tail, tip, color, lw=2.0, ms=14):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", color=color,
                                 lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0))


def moment(ax, c, r, side, positive_ccw, color, label=None, lab_xy=None):
    """Curved moment arrow drawn beside a face at c.

    side = "right" draws the arc bulging to the right of the face, "left" to
    the left. The arrow runs from below the face to above it; bulging right
    that is counterclockwise, bulging left it is clockwise.
    """
    ccw_if_up = side == "right"
    up = positive_ccw == ccw_if_up
    p0, p1 = (c[0], c[1] - r), (c[0], c[1] + r)
    if not up:
        p0, p1 = p1, p0
    # Arc3 puts the control point at midpoint + rad * (dy, -dx)
    dy = p1[1] - p0[1]
    rad = 0.6 if (side == "right") == (dy > 0) else -0.6
    ax.add_patch(FancyArrowPatch(p0, p1, connectionstyle=f"arc3,rad={rad}",
                                 arrowstyle="-|>", mutation_scale=13,
                                 color=color, lw=1.8, shrinkA=0, shrinkB=0))
    if label:
        ax.text(*lab_xy, label, color=color, ha="center", va="center")


def clean(ax):
    ax.set_aspect("equal")
    ax.axis("off")


def pin(ax, x, y, h=0.09):
    ax.add_patch(Polygon([(x, y), (x - h * 0.7, y - h), (x + h * 0.7, y - h)],
                         closed=True, fc="white", ec=INK, lw=1.6))
    ax.plot([x - h, x + h], [y - h, y - h], color=INK, lw=1.6)


def roller(ax, x, y, h=0.09):
    ax.add_patch(Polygon([(x, y), (x - h * 0.7, y - h * 0.75),
                          (x + h * 0.7, y - h * 0.75)], closed=True, fc="white",
                         ec=INK, lw=1.6))
    for dx in (-0.35 * h, 0.35 * h):
        ax.add_patch(plt.Circle((x + dx, y - h * 0.88), h * 0.12, fc="white",
                                ec=INK, lw=1.3))
    ax.plot([x - h, x + h], [y - h, y - h], color=INK, lw=1.6)


def wall(ax, x, y0, y1):
    ax.plot([x, x], [y0, y1], color=INK, lw=2.2)
    for yy in np.linspace(y0, y1, 7):
        ax.plot([x, x - 0.04], [yy, yy - 0.04], color=INK, lw=1.0)


# ------------------------------------------------------------------ notation
def sign_convention():
    fig, ax = plt.subplots(figsize=(10, 3.2))
    # left and right pieces either side of a cut
    for x0, x1 in ((0.0, 1.0), (1.25, 2.25)):
        ax.add_patch(Rectangle((x0, -0.08), x1 - x0, 0.16, fc="#e5e7eb",
                               ec=INK, lw=1.5))
    ax.plot([1.0, 1.0], [-0.08, 0.08], color=INK, lw=2.5)
    ax.plot([1.25, 1.25], [-0.08, 0.08], color=INK, lw=2.5)
    arrow(ax, (0.96, 0.3), (0.96, 0.0), REACT)        # V down on left piece
    ax.text(0.93, 0.27, "$V$", color=REACT, ha="right")
    arrow(ax, (1.29, -0.3), (1.29, 0.0), REACT)       # V up on right piece
    ax.text(1.32, -0.27, "$V$", color=REACT, ha="left")
    moment(ax, (1.0, 0.0), 0.16, "right", True, INK, "$M$", (1.05, 0.33))
    moment(ax, (1.25, 0.0), 0.16, "left", False, INK, "$M$", (1.2, 0.33))
    # a slice dx
    sx0, sx1 = 3.0, 3.6
    ax.add_patch(Rectangle((sx0, -0.12), sx1 - sx0, 0.24, fc="#e5e7eb", ec=INK,
                           lw=1.5))
    arrow(ax, (sx0 - 0.02, -0.3), (sx0 - 0.02, -0.02), REACT)
    ax.text(sx0 - 0.06, -0.3, "$V$", color=REACT, ha="right", va="bottom")
    arrow(ax, (sx1 + 0.02, 0.3), (sx1 + 0.02, 0.02), REACT)
    ax.text(sx1 - 0.02, 0.36, "$V + dV$", color=REACT, ha="center")
    moment(ax, (sx0, 0.0), 0.2, "left", False, INK, "$M$", (2.78, 0.28))
    moment(ax, (sx1, 0.0), 0.2, "right", True, INK, "$M + dM$", (3.92, 0.28))
    ax.annotate("", xy=(sx1, -0.42), xytext=(sx0, -0.42),
                arrowprops=dict(arrowstyle="<->", color="#6b7280", lw=1))
    ax.text((sx0 + sx1) / 2, -0.47, "$dx$", ha="center", va="top")
    # axes triad
    arrow(ax, (-0.25, -0.4), (0.05, -0.4), "#6b7280", lw=1.2, ms=10)
    arrow(ax, (-0.25, -0.4), (-0.25, -0.12), "#6b7280", lw=1.2, ms=10)
    ax.text(0.08, -0.4, "$x$", va="center")
    ax.text(-0.25, -0.08, "$y$", ha="center")
    ax.set_xlim(-0.4, 4.3)
    ax.set_ylim(-0.6, 0.45)
    clean(ax)
    fig.savefig(HERE / "notation-sign-convention.png")
    plt.close(fig)


# --------------------------------------------------------- diagram helpers
def vm_axes(xmax, unit_x="m"):
    fig, axs = plt.subplots(3, 1, figsize=(8, 6.4), sharex=True,
                            gridspec_kw={"height_ratios": [1.1, 1, 1]})
    for a in axs[1:]:
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
        a.axhline(0, color="#9ca3af", lw=0.8)
    axs[0].axis("off")
    axs[2].set_xlabel(f"$x$ ({unit_x})")
    return fig, axs


def label_y(ax, text):
    ax.set_ylabel(text, rotation=0, ha="right", va="center", labelpad=8)


# ------------------------------------------------------- Example 1, shaft
def countershaft_vm():
    L, a, b = 0.400, 0.100, 0.300          # m: bearing span, pulley 1, pulley 2
    F1, F2 = 1800.0, 1200.0                 # N, both downward
    RB = (F1 * a + F2 * b) / L
    RA = F1 + F2 - RB
    xs = np.array([0, a, a, b, b, L])
    V = np.array([RA, RA, RA - F1, RA - F1, RA - F1 - F2, RA - F1 - F2])
    M1 = RA * a
    M2 = M1 + (RA - F1) * (b - a)
    fig, axs = vm_axes(L)
    ax = axs[0]
    ax.plot([0, L], [0, 0], color=INK, lw=4, solid_capstyle="butt")
    pin(ax, 0, -0.012, 0.03); roller(ax, L, -0.012, 0.03)
    for x, F in ((a, F1), (b, F2)):
        arrow(ax, (x, 0.07), (x, 0.004), LOAD)
        ax.text(x + 0.006, 0.06, f"{F/1000:.1f} kN", color=LOAD)
    for x, R, n in ((0, RA, "A"), (L, RB, "B")):
        arrow(ax, (x, -0.11), (x, -0.05), REACT)
        ax.text(x + (0.008 if x == 0 else -0.008), -0.1, f"{R/1000:.2f} kN",
                color=REACT, ha="left" if x == 0 else "right")
        ax.text(x, 0.02, n, ha="center", va="bottom", fontweight="bold")
    ax.set_ylim(-0.12, 0.09)
    ax.set_xlim(-0.03, L + 0.03)
    axs[1].fill_between(xs, V / 1000, step=None, color=FILL)
    axs[1].plot(xs, V / 1000, color=INK, lw=1.6)
    label_y(axs[1], "$V$ (kN)")
    axs[1].set_yticks([RA / 1000, (RA - F1) / 1000, -RB / 1000])
    axs[1].set_yticklabels([f"{RA/1000:.2f}", f"{(RA-F1)/1000:.2f}",
                            f"{-RB/1000:.2f}"])
    xm = [0, a, b, L]
    Mm = [0, M1, M2, 0]
    axs[2].fill_between(xm, Mm, color=FILL)
    axs[2].plot(xm, Mm, color=INK, lw=1.6)
    axs[2].plot([a], [M1], "o", color=REACT)
    label_y(axs[2], "$M$ (N m)")
    axs[2].set_yticks([0, M2, M1])
    axs[2].set_yticklabels(["0", f"{M2:.0f}", f"{M1:.0f}"])
    axs[2].set_xticks([0, a, b, L])
    axs[2].set_xticklabels(["0", "0.1", "0.3", "0.4"])
    fig.savefig(HERE / "l3-ex1-countershaft-vm.png")
    plt.close(fig)
    return RA, RB, M1, M2


# ------------------------------------------------------- Example 2, tine
def forklift_vm():
    l, c, w = 1.000, 0.800, 5000.0           # m, m, N/m downward over 0..c
    W = w * c
    M0 = -W * c / 2
    x = np.linspace(0, l, 401)
    V = np.where(x < c, w * (c - x), 0.0)
    M = np.where(x < c, -w * (c - x) ** 2 / 2, 0.0)
    fig, axs = vm_axes(l)
    ax = axs[0]
    ax.plot([0, l], [0, 0], color=INK, lw=4, solid_capstyle="butt")
    wall(ax, 0, -0.08, 0.08)
    for xx in np.linspace(0.02, c, 9):
        arrow(ax, (xx, 0.09), (xx, 0.006), LOAD, lw=1.3, ms=9)
    ax.plot([0.02, c], [0.09, 0.09], color=LOAD, lw=1.3)
    ax.text(c / 2, 0.1, "5.0 kN/m", color=LOAD, ha="center", va="bottom")
    arrow(ax, (-0.07, -0.15), (-0.07, -0.03), REACT)
    ax.text(-0.09, -0.13, "4.0 kN", color=REACT, ha="right")
    moment(ax, (-0.05, 0.0), 0.07, "left", True, REACT, "1.6 kN m",
           (-0.2, 0.1))
    ax.text(l, 0.015, "tip", ha="center", va="bottom")
    ax.set_ylim(-0.16, 0.16)
    ax.set_xlim(-0.25, l + 0.03)
    axs[1].fill_between(x, V / 1000, color=FILL)
    axs[1].plot(x, V / 1000, color=INK, lw=1.6)
    label_y(axs[1], "$V$ (kN)")
    axs[1].set_yticks([0, W / 1000]); axs[1].set_yticklabels(["0", "4.0"])
    axs[2].fill_between(x, M / 1000, color=FILL)
    axs[2].plot(x, M / 1000, color=INK, lw=1.6)
    axs[2].plot([0], [M0 / 1000], "o", color=REACT)
    label_y(axs[2], "$M$ (kN m)")
    axs[2].set_yticks([M0 / 1000, 0]); axs[2].set_yticklabels(["-1.6", "0"])
    axs[2].set_xticks([0, c, l]); axs[2].set_xticklabels(["0", "0.8", "1.0"])
    fig.savefig(HERE / "l3-ex2-forklift-vm.png")
    plt.close(fig)
    return W, M0


if __name__ == "__main__":
    sign_convention()
    print("countershaft RA, RB, M1, M2 =", countershaft_vm())
    print("forklift W, M0 =", forklift_vm())
