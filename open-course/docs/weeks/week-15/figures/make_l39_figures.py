"""Figures for Lecture 39, drawn from the CalculiX results.

Run ../checks/ccx_l39.py first: it writes ccx_l39_results.json and leaves
the nodal fields of the 4 mm and 0.25 mm bracket meshes and of the plate
meshes in a temporary folder. Each figure is written to this folder (for the
lecture page) and to docs/assets/figures/ (for the presentation).
"""
import json
import math
import tempfile
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import PolyCollection
from matplotlib.patches import FancyArrowPatch, Polygon
from matplotlib.tri import Triangulation

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[2] / "assets" / "figures"
RUN = Path(tempfile.gettempdir()) / "ccx-l39"
RES = json.loads((HERE.parent / "checks" / "ccx_l39_results.json").read_text())
NAVY, RUST, BLUE, VIOLET, GREEN, AMBER, GREY = "#14203f", "#b84f32", "#166487", "#7252a6", "#24784c", "#c98f00", "#8a8f99"
plt.rcParams.update({"font.size": 15, "text.color": NAVY, "axes.labelcolor": NAVY, "xtick.color": NAVY,
                     "ytick.color": NAVY, "axes.edgecolor": NAVY, "axes.spines.top": False,
                     "axes.spines.right": False, "mathtext.fontset": "dejavusans"})


def save(fig, name):
    for d in (HERE, ASSETS):
        fig.savefig(d / name, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


OUTLINE = np.array([(0, 0), (12, 0), (12, 60), (96, 60), (96, 72), (0, 72)])


def wall(ax, y0=0, y1=72, x=0, n=9):
    ax.plot([x, x], [y0, y1], color=NAVY, lw=3)
    for yy in np.linspace(y0 + 3, y1, n):
        ax.plot([x - 5, x], [yy - 4, yy], color=GREY, lw=1.5)


def force(ax, x=96, y=72):
    ax.add_patch(FancyArrowPatch((x - 3, y + 26), (x - 3, y + 2), arrowstyle="-|>", mutation_scale=22,
                                 color=RUST, lw=2.5))
    ax.text(x - 7, y + 16, "$F$", color=RUST, fontsize=20, ha="right")


def contour_panel(ax, h, label=None):
    f = np.load(RUN / f"field_bracket_{h:g}.npz")
    nodes, conn, vm = f["nodes"], f["conn"], f["vm"]
    quads = conn[:, :4]
    tri = Triangulation(nodes[:, 0], nodes[:, 1], np.vstack([quads[:, [0, 1, 2]], quads[:, [0, 2, 3]]]))
    pc = ax.tripcolor(tri, vm, shading="gouraud", cmap="turbo", vmin=0, vmax=vm.max())
    if h >= 4:
        ax.add_collection(PolyCollection(nodes[quads], facecolor="none", edgecolor=NAVY, lw=0.5, alpha=0.7))
    ax.add_patch(Polygon(OUTLINE, closed=True, fill=False, ec=NAVY, lw=2))
    wall(ax)
    force(ax)
    ax.set_xlim(-8, 100)
    ax.set_ylim(-4, 100)
    ax.set_aspect("equal")
    ax.axis("off")
    cb = plt.colorbar(pc, ax=ax, fraction=0.05, pad=0.02, ticks=[0, vm.max()])
    cb.ax.set_yticklabels(["0", f"{vm.max():.0f}"])
    cb.ax.set_title("von Mises\n(MPa)", fontsize=13, color=NAVY, pad=14)
    if label:
        ax.text(48, -10, label, ha="center", va="top", fontsize=16)


def contours():
    for name, labels in (("l39-bracket-contours-q.png", (None, None)),
                         ("l39-bracket-contours.png", ("117 elements, 4 mm", "29,952 elements, 0.25 mm"))):
        fig, axes = plt.subplots(1, 2, figsize=(13, 4.6))
        contour_panel(axes[0], 4, labels[0])
        contour_panel(axes[1], 0.25, labels[1])
        save(fig, name)


def plate():
    p = RES["plate"]
    n = [r["elements"] for r in p]
    kt = [r["kt"] for r in p]
    fig, (a0, a1) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.15, 1]})
    f = np.load(RUN / "field_plate_8.npz")
    nodes, conn = f["nodes"], f["conn"]
    a0.add_collection(PolyCollection(nodes[conn[:, [0, 4, 1, 5, 2, 6, 3, 7]]], facecolor="#dde6ef",
                                     edgecolor=NAVY, lw=0.6))
    for yy in np.linspace(1, 19, 6):
        a0.add_patch(FancyArrowPatch((61, yy), (70, yy), arrowstyle="-|>", mutation_scale=14, color=RUST, lw=1.6))
    a0.text(66, 22, r"$\sigma$", color=RUST, fontsize=17, ha="center")
    a0.plot([0, 0], [5, 20], color=GREEN, lw=3)
    a0.plot([5, 60], [0, 0], color=GREEN, lw=3)
    a0.text(-1.5, 13, "symmetry", rotation=90, ha="right", va="center", color=GREEN, fontsize=13)
    a0.text(32, -1.5, "symmetry", ha="center", va="top", color=GREEN, fontsize=13)
    a0.annotate("peak at the hole", xy=(0, 5), xytext=(10, 28), fontsize=13,
                arrowprops=dict(arrowstyle="->", color=NAVY))
    a0.set_xlim(-6, 72)
    a0.set_ylim(-6, 32)
    a0.set_aspect("equal")
    a0.axis("off")
    a0.set_title("one quarter of the plate, 256 elements", fontsize=14)
    a1.semilogx(n, kt, "o-", color=BLUE, lw=2, ms=8)
    for x, y in zip(n, kt):
        a1.annotate(f"{y:.3f}", (x, y), textcoords="offset points", xytext=(0, 9 if y < 2.45 or x > 3000 else -20),
                    ha="center", fontsize=12)
    hey = 2 + (1 - 0.25) ** 3
    a1.axhline(hey, color=AMBER, ls="--", lw=2)
    a1.text(14, hey - 0.012, f"Heywood formula, {hey:.2f}", color=AMBER, fontsize=13, va="top")
    a1.set_xlabel("elements in the quarter model")
    a1.set_ylabel("$K_t$ on the net section")
    a1.set_ylim(2.3, 2.52)
    fig.tight_layout()
    save(fig, "l39-plate-convergence.png")


def corner():
    b = RES["bracket"]
    n = [r["elements"] for r in b]
    pk = [r["peak_vm"] for r in b]
    tip = [-r["tip_uy"] for r in b]
    fig, (a0, a1) = plt.subplots(1, 2, figsize=(13, 4.6))
    a0.loglog(n, pk, "o-", color=RUST, lw=2, ms=8)
    for x, y in zip(n, pk):
        a0.annotate(f"{y:.0f}", (x, y), textcoords="offset points", xytext=(-6, 8), ha="right", fontsize=12)
    a0.set_xlabel("elements")
    a0.set_ylabel("peak von Mises (MPa)")
    a0.set_title("at the sharp corner: still climbing", fontsize=14)
    a0.set_yticks([200, 400, 800])
    a0.set_yticklabels(["200", "400", "800"])
    a0.minorticks_off()
    a1.semilogx(n, tip, "o-", color=BLUE, lw=2, ms=8)
    for x, y in zip(n, tip):
        a1.annotate(f"{y:.4f}", (x, y), textcoords="offset points", xytext=(0, -20), ha="center", fontsize=11)
    a1.set_ylim(0.40, 0.42)
    a1.set_xlabel("elements")
    a1.set_ylabel("tip deflection (mm, down)")
    a1.set_title("at the tip: settled", fontsize=14)
    fig.tight_layout()
    save(fig, "l39-corner-convergence.png")


def handcheck():
    b = RES["bracket"][-1]
    yy, sx = np.array(b["section_48"]).T
    fig, (a0, a1) = plt.subplots(1, 2, figsize=(13, 4.4), gridspec_kw={"width_ratios": [1.3, 1]})
    a0.add_patch(Polygon(OUTLINE, closed=True, fc="#dde6ef", ec=NAVY, lw=2))
    wall(a0)
    force(a0)
    a0.plot([48, 48], [56, 76], color=VIOLET, lw=2.5, ls="--")
    a0.annotate("", xy=(0, 52), xytext=(48, 52), arrowprops=dict(arrowstyle="<->", color=NAVY))
    a0.text(24, 50, "48 mm", ha="center", va="top", fontsize=13)
    a0.annotate("", xy=(0, 86), xytext=(96, 86), arrowprops=dict(arrowstyle="<->", color=NAVY))
    a0.text(48, 88, "96 mm", ha="center", va="bottom", fontsize=13)
    a0.set_xlim(-8, 100)
    a0.set_ylim(-4, 102)
    a0.set_aspect("equal")
    a0.axis("off")
    yc = yy - 66
    a1.plot(1000 * 48 * yc / (20 * 12 ** 3 / 12), yc, color=AMBER, lw=3, label="hand, $Mc/I$ line")
    a1.plot(sx[::4], yc[::4], "o", color=VIOLET, ms=6, label="CalculiX, 0.125 mm mesh")
    a1.axvline(0, color=GREY, lw=1)
    a1.set_xlabel(r"bending stress $\sigma_x$ (MPa)")
    a1.set_ylabel("height above the arm's\nmid-depth (mm)")
    a1.legend(frameon=False, fontsize=12, loc="upper left")
    a1.set_xlim(-115, 115)
    fig.tight_layout()
    save(fig, "l39-handcheck.png")


def restraint():
    face = next(r for r in RES["bracket"] if r["h"] == 0.5)["tip_uy"]
    finer = next(r for r in RES["bracket"] if r["h"] == 0.25)["tip_uy"]
    screwed = next(r for r in RES["restraint"] if r["h"] == 0.5)["tip_uy"]
    d_mesh = abs(finer - face) / abs(face) * 100
    d_hold = abs(screwed - face) / abs(face) * 100
    fig = plt.figure(figsize=(13, 5.2))
    for k, (x0, hold) in enumerate(((0.0, "face"), (0.33, "screwed"))):
        ax = fig.add_axes([x0, 0.18, 0.31, 0.8])
        ax.add_patch(Polygon(OUTLINE, closed=True, fc="#dde6ef", ec=NAVY, lw=2))
        force(ax)
        if hold == "face":
            wall(ax)
            ax.text(20, 30, "whole back\nface fixed", fontsize=14, va="center")
        else:
            wall(ax, 60, 72, n=3)
            for yy in (2.0, 6.0):
                ax.add_patch(plt.Circle((-2.0, yy), 2.0, fill=False, ec=NAVY, lw=1.8))
            ax.plot([-4.0, -4.0], [0, 8], color=NAVY, lw=2.5)
            ax.text(20, 82, "screwed across\nthe top 12 mm", fontsize=14, va="center")
            ax.text(20, 8, "bottom 4 mm\nbears on the wall", fontsize=14, va="center")
        ax.set_xlim(-10, 100)
        ax.set_ylim(-4, 100)
        ax.set_aspect("equal")
        ax.axis("off")
    ax = fig.add_axes([0.83, 0.25, 0.16, 0.6])
    ax.barh([1, 0], [d_mesh, d_hold], color=[BLUE, RUST], height=0.55)
    ax.set_yticks([1, 0])
    ax.set_yticklabels(["refine the mesh,\n0.5 to 0.25 mm", "change the\nrestraint"], fontsize=12)
    for yv, v in ((1, d_mesh), (0, d_hold)):
        ax.text(v + 0.2, yv, f"{v:.2f}%" if v < 1 else f"{v:.1f}%", va="center", fontsize=13)
    ax.set_xlim(0, 10)
    ax.set_xticks([0, 5, 10])
    ax.set_xlabel("change in tip\ndeflection (%)")
    save(fig, "l39-restraint.png")


if __name__ == "__main__":
    contours()
    plate()
    corner()
    handcheck()
    restraint()
    print("figures written")
