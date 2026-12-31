"""Draw the figures for Homework 10 and its key (Week 11).

Run from any directory:  python make_hw10_figures.py
Writes PNG files next to this script. Every number drawn on a key figure is
computed below from the problem's inputs. Diagrams only; the parts are drawn
as schematics. No sentences are drawn into an image: captions live under the
images in the pages.

Style: black ink for geometry, gray for dimension lines, blue for applied
loads, red for internal loads and results. Every arrow is labeled.

Adapted from the Fall 2026 Homework 10 figure script (its helpers, the sprocket
and C-clamp drawings, the design window and the C-clamp free body).
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent

INK = "#111827"      # geometry, primary text
DIM = "#6b7280"      # dimension and extension lines
LOAD = "#1d4ed8"     # applied loads (blue)
REACT = "#b91c1c"    # internal loads and results (red)
FILL = "#e5e7eb"     # member fill
FS = 11

plt.rcParams.update({
    "font.size": FS,
    "font.family": "DejaVu Sans",
    "mathtext.default": "it",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})

# ---------------------------------------------------------------- inputs
# Problem 1: sprocket hub on a solid shaft, same steel
E = 207_000.0                     # MPa
P1_R, P1_RO, P1_L, P1_D = 5.0, 15.0, 15.0, 10.0
P1_SY, P1_F, P1_T_REQ, P1_NREQ = 530.0, 0.15, 30.0, 1.5   # MPa, -, N m, -
P1_BAND = (0.010, 0.030)          # drawing's diametral interference, mm
P1_K = E * (P1_RO**2 - P1_R**2) / (2 * P1_R * P1_RO**2)    # p per mm of delta
P1_A = (P1_RO**2 + P1_R**2) / (P1_RO**2 - P1_R**2)
P1_VMF = np.sqrt(P1_A**2 + P1_A + 1)                      # sigma'/p at the bore


def p1_p(dd):
    return P1_K * dd / 2


def p1_torque(dd):
    return np.pi / 2 * P1_F * p1_p(dd) * P1_L * P1_D**2 / 1000      # N m


def p1_n(dd):
    return P1_SY / (P1_VMF * p1_p(dd))


P1_DMIN = 2 * (2 * P1_T_REQ * 1000 / (np.pi * P1_F * P1_L * P1_D**2)) / P1_K
P1_DMAX = 2 * (P1_SY / P1_NREQ / P1_VMF) / P1_K

# Problem 2: C-clamp frame
P2_F, P2_B, P2_H, P2_RI, P2_RO, P2_ARM_INNER = 2000.0, 8.0, 20.0, 10.0, 30.0, 40.0
P2_RC = (P2_RI + P2_RO) / 2
P2_RN = P2_H / np.log(P2_RO / P2_RI)
P2_E = P2_RC - P2_RN
P2_A = P2_B * P2_H
P2_M = P2_F * (P2_ARM_INNER + P2_RC - P2_RI)                 # N mm


def curved_sigma(r, M, F, A, e, rn):
    """Curved-beam bending (opening moment positive) plus F/A."""
    return M * (rn - r) / (A * e * r) + F / A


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



# ---------------------------------------------------------------- statement figures
def hw10_p1_sprocket():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.8, 3.5),
                                   gridspec_kw={"width_ratios": [1.35, 1]})
    # left: side section (1 unit = 20 mm: shaft 10 mm, hub 30 mm, 15 mm long)
    ax1.add_patch(Rectangle((-0.375, -0.75), 0.75, 1.5, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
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
    # right: end view
    ax2.add_patch(Circle((0, 0), 1.5, fc=FILL, ec=INK, lw=1.4, zorder=3))
    ax2.add_patch(Circle((0, 0), 0.5, fc="white", ec=INK, lw=1.4, zorder=4))
    ax2.plot([-1.7, 1.7], [0, 0], color=DIM, lw=0.8, ls=(0, (6, 3)), zorder=2)
    dim_h(ax2, -0.5, 0.5, 0.85, "$d$ = 10 mm", text_dy=0.07, ext_y=0.1)
    dim_h(ax2, -1.5, 1.5, -1.85, "hub 30 mm", text_dy=-0.09, ext_y=-1.0)
    ax2.text(0, 1.75, "diametral interference\n0.010 to 0.030 mm", ha="center",
             va="bottom", color=REACT, fontsize=FS - 1)
    clean(ax2, (-2.3, 2.3), (-2.5, 2.9))
    fig.savefig(OUT / "hw10-p1-sprocket.png")
    plt.close(fig)


def hw10_p2_cclamp():
    # 1 unit = 25 mm; the screw line is 40 mm (1.6 units) from the inner surface
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.2, 3.7),
                                   gridspec_kw={"width_ratios": [1.3, 1]})
    ri, ro = 0.4, 1.2
    xs = -ri + P2_ARM_INNER / 25.0
    _cclamp_frame(ax1, ri, ro)
    ax1.plot([xs, xs], [-1.55, 1.55], color=DIM, lw=0.8, ls=(0, (6, 3)),
             zorder=2)
    arrow(ax1, (xs, 0.04), (xs, ri), color=LOAD, lw=2.2, ms=15)
    arrow(ax1, (xs, -0.04), (xs, -ri), color=LOAD, lw=2.2, ms=15)
    ax1.text(xs + 0.12, 0.2, "$F$", color=LOAD, ha="left", va="center",
             fontsize=FS, zorder=7)
    ax1.text(xs + 0.12, -0.2, "$F$", color=LOAD, ha="left", va="center",
             fontsize=FS, zorder=7)
    ax1.text(2.05, 1.35, "screw\ncenterline", ha="left", va="center",
             color=INK, fontsize=FS - 1)
    ax1.plot([xs + 0.02, 2.0], [1.45, 1.4], color=DIM, lw=0.8)
    ax1.plot([-1.32, -0.28], [0, 0], color=REACT, lw=1.2, ls=(0, (4, 2)),
             zorder=5)
    ax1.text(-1.42, 0, "section\nA-A", ha="right", va="center",
             color=REACT, fontsize=FS - 1)
    ax1.plot(0, 0, "+", color=INK, ms=7, zorder=6)
    dim_h(ax1, -ri, xs, -1.75, "40 mm", ext_y=-1.3)
    clean(ax1, (-2.4, 3.0), (-2.15, 1.75))
    # right: section A-A, to scale (1 unit = 20 mm)
    ax2.add_patch(Rectangle((-1.5, -0.2), 1.0, 0.4, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    ax2.plot([0, 0], [-0.35, 0.35], color=INK, lw=1.0)
    ax2.plot([-0.12, 0.12], [0, 0], color=INK, lw=1.0)
    ax2.text(0.18, 0.0, "center of\ncurvature", ha="left", va="center",
             color=INK, fontsize=FS - 1)
    dim_h(ax2, -0.5, 0, 0.5, "$r_i$ = 10 mm", text_dy=0.06, ext_y=0.22)
    dim_h(ax2, -1.5, -0.5, -0.45, "20 mm", text_dy=-0.08, ext_y=-0.22)
    dim_h(ax2, -1.5, 0, 1.05, "$r_o$ = 30 mm", text_dy=0.06, ext_y=0.22)
    dim_v(ax2, -0.2, 0.2, -1.75, "8 mm", text_dx=-0.08, ha="right",
          ext_x=-1.52)
    ax2.text(-0.75, -0.95, "section A-A", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-3.0, 1.7), (-1.4, 1.5))
    fig.savefig(OUT / "hw10-p2-cclamp.png")
    plt.close(fig)


def hw10_p3_vise():
    """Side view of a bench vise, schematic, 1 unit = 10 mm."""
    fig, ax = plt.subplots(figsize=(8.4, 3.6))
    ax.add_patch(Rectangle((-14, -6), 30, 2.2, fc=FILL, ec=INK, lw=1.3))  # base
    ax.add_patch(Rectangle((-14, -3.8), 5, 8.8, fc=FILL, ec=INK, lw=1.3))  # fixed jaw
    ax.add_patch(Rectangle((-14, -3.8), 5, 2.6, fc="#d1d5db", ec=INK, lw=1.0))  # nut
    ax.add_patch(Rectangle((-5, -3.8), 5, 8.8, fc=FILL, ec=INK, lw=1.3))   # movable jaw
    ax.add_patch(Rectangle((-9, 0.5), 4, 3.5, fc="#fde68a", ec=INK, lw=1.1))  # workpiece
    # screw: from the nut through the movable jaw to the handle
    ax.add_patch(Rectangle((-13.5, -3.6), 21.5, 2.2, fc="white", ec=INK, lw=1.2, zorder=4))
    for x in np.arange(-13.2, 7.6, 0.5):
        ax.plot([x, x + 0.35], [-3.6, -1.4], color=DIM, lw=0.6, zorder=5)
    ax.add_patch(Rectangle((0, -4.0), 0.8, 3.0, fc="#9ca3af", ec=INK, lw=1.1, zorder=6))  # collar
    ax.add_patch(Rectangle((7.6, -10.5), 0.9, 19.0, fc="#9ca3af", ec=INK, lw=1.1, zorder=6))  # handle
    ax.plot([8.05, 8.05], [-2.5, 8.5], color=DIM, lw=0.8, ls=(0, (6, 3)), zorder=7)
    ax.plot([-15, 9.5], [-2.5, -2.5], color=DIM, lw=0.8, ls=(0, (6, 3)), zorder=7)
    arrow(ax, (10.6, 8.3), (8.6, 8.3), color=LOAD, lw=2.2, ms=15)
    ax.text(10.8, 8.3, "hand", color=LOAD, ha="left", va="center")
    dim_v(ax, -2.5, 8.3, 11.8, "200 mm", text_dx=0.3)
    leader(ax, (-11.5, -2.6), (-19, -8.2), "nut", ha="center")
    leader(ax, (0.4, -4.0), (-1.0, -8.6), "thrust collar\n30 mm", ha="center", va="top")
    leader(ax, (4, -1.4), (2.6, 6.2), "square thread\n22 mm, pitch 5 mm", ha="center", va="bottom")
    ax.text(-7, 4.4, "workpiece", ha="center", va="bottom", fontsize=FS - 1)
    ax.text(-11.5, 2.2, "fixed\njaw", ha="center", va="center", fontsize=FS - 1)
    ax.text(-2.5, 2.2, "movable\njaw", ha="center", va="center", fontsize=FS - 1)
    clean(ax, (-21, 16), (-11.5, 10.5))
    fig.savefig(OUT / "hw10-p3-vise.png")
    plt.close(fig)


def hw10_p4_stem():
    """Section through a stem's handlebar clamp, schematic."""
    fig, ax = plt.subplots(figsize=(6.2, 3.9))
    ax.add_patch(Rectangle((0, 0), 1.0, 3.8, fc=FILL, ec=INK, lw=1.4))      # faceplate
    ax.add_patch(Rectangle((1.0, 0), 3.0, 3.8, fc=FILL, ec=INK, lw=1.4))    # stem body
    ax.add_patch(Circle((1.0, 1.9), 1.05, fc="white", ec=INK, lw=1.6, zorder=4))
    for y in (0.45, 3.35):
        ax.add_patch(Rectangle((-0.45, y - 0.25), 0.45, 0.5, fc="#9ca3af", ec=INK, lw=1.1))
        ax.add_patch(Rectangle((0, y - 0.11), 2.7, 0.22, fc="white", ec=INK, lw=1.0, zorder=5))
        for x in np.arange(1.25, 2.62, 0.18):
            ax.plot([x, x + 0.12], [y - 0.11, y + 0.11], color=DIM, lw=0.6, zorder=6)
    ax.text(0.5, 3.95, "faceplate", ha="center", va="bottom", fontsize=FS - 1)
    ax.text(2.6, 3.95, "stem body", ha="center", va="bottom", fontsize=FS - 1)
    ax.text(1.0, 1.9, "handlebar", ha="center", va="center", fontsize=FS - 1, zorder=6)
    leader(ax, (-0.45, 3.35), (-2.2, 3.35), "M5 × 0.8, class 10.9", ha="center")
    ax.text(-2.2, 2.95, "$T$ = 6 N·m", ha="center", va="center", color=LOAD)
    clean(ax, (-3.8, 4.3), (-0.4, 4.5))
    fig.savefig(OUT / "hw10-p4-stem.png")
    plt.close(fig)


# ---------------------------------------------------------------- key figures
def key_p1_window():
    dd = np.linspace(0.0005, 0.035, 300)
    lo, hi = P1_BAND
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 5.4), sharex=True)
    for ax in (a1, a2):
        ax.axvspan(lo, hi, color=FILL, zorder=0)
        ax.axvspan(P1_DMIN, P1_DMAX, ymin=0, ymax=0.04, color="#16a34a", zorder=1)
    a1.plot(dd, p1_torque(dd), color=INK, lw=2.0)
    a1.axhline(P1_T_REQ, color=LOAD, lw=1.2, ls=(0, (5, 3)))
    a1.text(0.0345, P1_T_REQ - 3, "starting torque 30 N·m", color=LOAD,
            ha="right", va="top", fontsize=FS - 1)
    for x in (P1_DMIN, lo):
        a1.plot([x], [p1_torque(x)], "o", color=REACT, ms=5, zorder=5)
    a1.annotate(f"{P1_DMIN:.4f} mm", (P1_DMIN, P1_T_REQ), (0.0008, 62),
                color=REACT, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-|>", color=DIM, lw=0.9))
    a1.annotate(f"{p1_torque(lo):.1f} N·m, loosest fit", (lo, p1_torque(lo)),
                (0.0185, 12), color=REACT, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-|>", color=DIM, lw=0.9))
    a1.set_ylabel("torque the fit holds\n(N·m)")
    a1.set_ylim(0, 120)
    a1.text((lo + hi) / 2, 108, "drawing's band", ha="center", color=DIM,
            fontsize=FS - 1)
    plot_axes_style(a1)
    a2.plot(dd, p1_n(dd), color=INK, lw=2.0)
    a2.axhline(P1_NREQ, color=REACT, lw=1.2, ls=(0, (5, 3)))
    a2.text(0.0345, P1_NREQ + 0.08, "$n$ = 1.5 required", color=REACT,
            ha="right", va="bottom", fontsize=FS - 1)
    for x in (P1_DMAX, hi):
        a2.plot([x], [p1_n(x)], "o", color=REACT, ms=5, zorder=5)
    a2.annotate(f"{P1_DMAX:.4f} mm", (P1_DMAX, P1_NREQ), (0.021, 2.6),
                color=REACT, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-|>", color=DIM, lw=0.9))
    a2.annotate(f"$n$ = {p1_n(hi):.2f}, tightest fit", (hi, p1_n(hi)),
                (0.0205, 0.35), color=REACT, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-|>", color=DIM, lw=0.9))
    a2.set_ylim(0, 4)
    a2.set_ylabel("von Mises factor of\nsafety at the hub bore")
    a2.set_xlabel("diametral interference (mm)")
    a2.set_xlim(0, 0.035)
    plot_axes_style(a2)
    fig.align_ylabels((a1, a2))
    fig.savefig(OUT / "key-p1-window.png")
    plt.close(fig)


def key_p2_fbd_stress():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.0),
                                   gridspec_kw={"width_ratios": [1.15, 1]})
    s = 25.0
    ri, ro = P2_RI / s, P2_RO / s
    rc = P2_RC / s
    xs = -ri + P2_ARM_INNER / s
    ax1.add_patch(Polygon(c_outline(ri, ro, 1.9, 90, 180), closed=True,
                          fc=FILL, ec=INK, lw=1.4, zorder=3))
    ax1.plot([-ro, -ri], [0, 0], color=REACT, lw=1.6, zorder=5)
    ax1.plot(0, 0, "+", color=INK, ms=8)
    ax1.text(0.08, -0.08, "center of\ncurvature", fontsize=FS - 2,
             color=INK, va="top")
    arrow(ax1, (xs, ri - 0.55), (xs, ri), color=LOAD, lw=2.2, ms=15)
    ax1.text(xs + 0.1, ri - 0.35, "$F$ = 2.0 kN", color=LOAD, ha="left",
             va="center", fontsize=FS - 1)
    arrow(ax1, (-rc, 0), (-rc, -0.6), color=REACT, lw=2.2, ms=15)
    ax1.text(-rc - 0.15, -0.68, "2.0 kN\ntension", color=REACT,
             ha="right", va="center", fontsize=FS - 1)
    moment_arrow(ax1, (-rc, 0), 0.34, 340, 200)
    ax1.text(-ro - 0.12, 0.2, f"$M$ = {P2_M / 1000:.0f} N·m",
             color=REACT, ha="right", va="center", fontsize=FS - 1)
    dim_h(ax1, -rc, xs, -1.0, f"{P2_ARM_INNER + P2_RC - P2_RI:.0f} mm",
          ext_y=-0.68)
    ax1.plot([xs, xs], [ri - 0.6, -1.0], color=DIM, lw=0.8, zorder=2)
    clean(ax1, (-2.9, 2.3), (-1.5, 1.4))
    r = np.linspace(P2_RI, P2_RO, 200)
    sig = curved_sigma(r, P2_M, P2_F, P2_A, P2_E, P2_RN)
    I = P2_B * P2_H**3 / 12
    sig_straight = P2_M * (P2_RC - r) / I + P2_F / P2_A
    ax2.plot(r, sig, color=REACT, lw=2.0, label="curved beam")
    ax2.plot(r, sig_straight, color=DIM, lw=1.4, ls=(0, (5, 3)),
             label="straight beam, $Mc/I + F/A$")
    ax2.axhline(0, color=DIM, lw=0.8)
    ax2.legend(frameon=False, fontsize=FS - 1, loc="upper right")
    si, so = sig[0], sig[-1]
    ax2.plot([P2_RI], [si], "o", color=INK, ms=5)
    ax2.plot([P2_RO], [so], "o", color=INK, ms=5)
    ax2.annotate(f"{si:.0f} MPa", (P2_RI, si), (P2_RI + 0.6, si + 4),
                 fontsize=FS - 1, color=INK)
    ax2.annotate(f"\u2212{abs(so):.0f} MPa", (P2_RO, so), (P2_RO - 0.6, so - 30),
                 fontsize=FS - 1, color=INK, ha="right")
    for x, lab, ha in ((P2_RN, "$r_n$ ", "right"), (P2_RC, " $r_c$", "left")):
        ax2.axvline(x, color=DIM, lw=0.7, ls=":")
        ax2.text(x, -183, lab, ha=ha, va="bottom", fontsize=FS - 1, color=INK)
    ax2.set_xlim(9, 31)
    ax2.set_ylim(-190, 330)
    ax2.set_xticks([10, 20, 30])
    ax2.set_xlabel("radius $r$ (mm), inner fiber to outer fiber")
    ax2.set_ylabel("normal stress on section A-A (MPa)")
    plot_axes_style(ax2)
    fig.savefig(OUT / "key-p2-fbd-stress.png")
    plt.close(fig)


if __name__ == "__main__":
    hw10_p1_sprocket()
    hw10_p2_cclamp()
    hw10_p3_vise()
    hw10_p4_stem()
    key_p1_window()
    key_p2_fbd_stress()
    print(f"window {P1_DMIN:.4f} to {P1_DMAX:.4f} mm; tightest n {p1_n(P1_BAND[1]):.2f}; "
          f"loosest T {p1_torque(P1_BAND[0]):.1f} N m")
