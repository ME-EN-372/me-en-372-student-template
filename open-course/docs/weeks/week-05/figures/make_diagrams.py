"""Loading, shear, moment and deflection diagrams for Week 5 (matplotlib only).

Sign convention: Shigley Figure 3-3 (Section 3-2, page 96). Positive shear V
acts up on the left face of a slice and down on its right face; positive
bending moment M sags the beam (compresses the top). Load intensity q is
positive upward, so a downward load of 4.0 N/mm is q = -4.0 N/mm. Deflection
y is positive upward, so a sag is negative. Mohr's circle follows the Week 2
figures: shear that turns the element clockwise is plotted up.

Every number drawn here is computed below from the stated inputs, and each
label is checked against the value the pages quote. No sentences are drawn
into the images: captions live in the pages.

Figures: l11-ex1-roller-curve, l11-ex2-jib-superposition,
l12-ex1-pump-superposition, l12-ex2-gantry-loads, l13-ex1-barbell-vm,
l13-ex2-steering-mohr.

Run:  python make_diagrams.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, FancyArrowPatch, Polygon

HERE = Path(__file__).resolve().parent
INK, LOAD, REACT, FILL = "#1f2933", "#1d4ed8", "#b91c1c", "#dbe4f3"
DIM, ZERO = "#6b7280", "#9ca3af"
E_STEEL, E_AL = 207000.0, 69000.0                  # MPa
plt.rcParams.update({"font.size": 12, "font.family": "DejaVu Sans",
                     "savefig.dpi": 200, "savefig.bbox": "tight",
                     "savefig.facecolor": "white"})


def num(v, fmt):
    """Format a value with a true minus sign."""
    return format(v, fmt).replace("-", "−")


def check(value, fmt, expected):
    """Format `value` and confirm it is the number the pages quote."""
    text = num(value, fmt)
    assert text == expected.replace("-", "−"), (text, expected)
    return text


# ----------------------------------------------------------------- helpers
def arrow(ax, tail, tip, color, lw=2.0, ms=14):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", color=color,
                                 lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0))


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


def wall(ax, x, y0, y1, d=0.04, n=7):
    """Fixed support: a wall line at x with hatching on its left."""
    ax.plot([x, x], [y0, y1], color=INK, lw=2.2)
    for yy in np.linspace(y0, y1, n):
        ax.plot([x, x - d], [yy, yy - d], color=INK, lw=1.0)


def udl(ax, x0, x1, top, n, text, beam_y=0.0, gap=None, lw=1.3, ms=9,
        text_dy=None):
    """Downward uniform load: n arrows from height `top` to the beam."""
    gap = 0.07 * (top - beam_y) if gap is None else gap
    for xx in np.linspace(x0, x1, n):
        arrow(ax, (xx, top), (xx, beam_y + gap), LOAD, lw=lw, ms=ms)
    ax.plot([x0, x1], [top, top], color=LOAD, lw=lw)
    dy = 0.08 * (top - beam_y) if text_dy is None else text_dy
    ax.text((x0 + x1) / 2, top + dy, text, color=LOAD, ha="center",
            va="bottom")


def dim_h(ax, x0, x1, y, text, text_dy, ext=None, fs=11):
    """Horizontal dimension with arrowheads; `ext` = (y_from_left,
    y_from_right) draws extension lines down or up to the dimension."""
    if ext is not None:
        for x, ye in zip((x0, x1), ext):
            ax.plot([x, x], [ye, y], color=DIM, lw=0.8)
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y + text_dy, text, color=INK, ha="center",
            va="top" if text_dy < 0 else "bottom", fontsize=fs)


def drop(ax, x, y_top, y_bot, xd, text):
    """Red vertical dimension of a deflection, from y_top down to y_bot,
    drawn at xd with short extension lines from x."""
    for yy in (y_top, y_bot):
        ax.plot([x + 4, xd + 8], [yy, yy], color=DIM, lw=0.8)
    ax.add_patch(FancyArrowPatch((xd, y_top), (xd, y_bot), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.2, color=REACT,
                                 shrinkA=0, shrinkB=0))
    ax.text(xd + 12, (y_top + y_bot) / 2, text, color=REACT, ha="left",
            va="center")


def diagram_axes(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.axhline(0, color=ZERO, lw=0.8)


def label_y(ax, text):
    ax.set_ylabel(text, rotation=0, ha="right", va="center", labelpad=8)


def screen_scale(fig, ax):
    """Inches per data unit along x and y for an axes with fixed limits."""
    pos = ax.get_position()
    w, h = fig.get_size_inches()
    (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    return pos.width * w / (x1 - x0), pos.height * h / (y1 - y0)


# ------------------------------------------ L11 Example 1: roller sag curve
def roller_curve():
    q, l = -4.0, 500.0                     # N/mm (downward), mm
    I = np.pi * 40**4 / 64                 # mm^4, solid 40 mm roller
    EI = E_STEEL * I
    R = -q * l / 2                         # N, each support
    x = np.linspace(0, l, 401)
    y = q * x * (x**3 - 2 * l * x**2 + l**3) / (24 * EI)
    y_mid = q * (l / 2) * ((l / 2)**3 - 2 * l * (l / 2)**2 + l**3) / (24 * EI)
    th_a = q * l**3 / (24 * EI)            # rad, slope at A (negative)
    r_text = check(R / 1000, ".1f", "1.0") + " kN"
    y_text = check(y_mid, ".3f", "-0.125")

    fig, axs = plt.subplots(2, 1, figsize=(8, 4.9), sharex=True,
                            gridspec_kw={"height_ratios": [1, 1.25],
                                         "hspace": 0.12})
    ax = axs[0]
    ax.plot([0, l], [0, 0], color=INK, lw=4, solid_capstyle="butt")
    pin(ax, 0, -4, 26)
    roller(ax, l, -4, 26)
    udl(ax, 0, l, 58, 11, "4.0 N/mm", gap=4, text_dy=5)
    for xx, ha, dx in ((0, "left", 10), (l, "right", -10)):
        arrow(ax, (xx, -96), (xx, -38), REACT)
        ax.text(xx + dx, -84, r_text, color=REACT, ha=ha)
    ax.text(-24, 0, "A", ha="right", va="center", fontweight="bold")
    ax.text(l + 24, 0, "B", ha="left", va="center", fontweight="bold")
    ax.set_ylim(-100, 80)
    ax.set_xlim(-60, l + 60)
    ax.axis("off")

    ax = axs[1]
    diagram_axes(ax)
    ax.plot(x, y, color=INK, lw=1.6)
    ax.plot([l / 2], [y_mid], "o", color=REACT)
    ax.set_ylim(-0.158, 0.03)
    xt = 120.0
    for xs, ys in (([0, xt], [0, th_a * xt]), ([l - xt, l], [th_a * xt, 0])):
        ax.plot(xs, ys, color=DIM, lw=1.3, ls=(0, (5, 3)))
    sx, sy = screen_scale(fig, ax)
    phi = np.arctan(-th_a * sy / sx)       # tangent angle as drawn
    t = np.linspace(0, -phi, 30)
    r_in = 0.42
    ax.plot(r_in * np.cos(t) / sx, r_in * np.sin(t) / sy, color=INK, lw=1.0)
    ax.text(0.6 * np.cos(-phi / 2) / sx, 0.6 * np.sin(-phi / 2) / sy,
            r"$\theta_A$", ha="left", va="center")
    label_y(ax, "$y$ (mm)")
    ax.set_yticks([y_mid, 0])
    ax.set_yticklabels([y_text, "0"])
    ax.set_xticks([0, l / 2, l])
    ax.set_xticklabels(["0", "250", "500"])
    ax.set_xlabel("$x$ (mm)")
    fig.savefig(HERE / "l11-ex1-roller-curve.png")
    plt.close(fig)
    return R, y_mid, th_a


# --------------------------------------- L11 Example 2: jib superposition
def jib_superposition():
    F, l = 1500.0, 3000.0                  # N at the tip, mm
    I = (80 * 160**3 - 70 * 150**3) / 12   # mm^4, 160 x 80 x 5 tube
    A = 80 * 160 - 70 * 150                # mm^2
    w = 7850e-9 * 9.81 * A                 # N/mm, steel at 7850 kg/m^3
    EI = E_STEEL * I
    d1 = F * l**3 / (3 * EI)               # tip force
    d2 = w * l**4 / (8 * EI)               # self-weight
    d3 = d1 + d2
    w_text = check(w, ".3f", "0.177") + " N/mm"
    t1 = check(-d1, ".2f", "-8.56") + " mm"
    t2 = check(-d2, ".2f", "-1.14") + " mm"
    t3 = check(-d3, ".2f", "-9.70") + " mm"
    f_text = check(F / 1000, ".1f", "1.5") + " kN"

    Ls, k = 3.0, 1.35 / d3                 # sketch length; drop scale
    xi = np.linspace(0, 1, 60)
    s1 = xi**2 * (3 - xi) / 2              # tip-force shape, 1 at the tip
    s2 = xi**2 * (6 - 4 * xi + xi**2) / 3  # uniform-load shape, 1 at the tip
    fig, ax = plt.subplots(figsize=(11.5, 3.3))
    cases = ((0.0, d1 * s1, t1, True, False),
             (5.6, d2 * s2, t2, False, True),
             (11.2, d1 * s1 + d2 * s2, t3, True, True))
    for x0, shape, tip_text, tip_force, dist in cases:
        wall(ax, x0, -0.45, 0.45, d=0.16, n=7)
        ax.plot([x0, x0 + Ls], [0, 0], color=INK, lw=4, solid_capstyle="butt")
        if dist:
            udl(ax, x0 + 0.14, x0 + (Ls if not tip_force else 2.72),
                0.62, 9 if not tip_force else 8, w_text, gap=0.04, text_dy=0.06)
        if tip_force:
            arrow(ax, (x0 + Ls, 1.05), (x0 + Ls, 0.04), LOAD)
            ax.text(x0 + Ls + 0.1, 0.88, f_text, color=LOAD, ha="left")
        ys = -k * shape
        ax.plot(x0 + Ls * xi, ys, color=INK, lw=1.4, ls=(0, (5, 3)))
        ax.plot([x0 + Ls], [ys[-1]], "o", color=REACT, ms=5)
        ax.text(x0 + Ls, ys[-1] - 0.13, tip_text, color=REACT, ha="center",
                va="top")
    for xs, sign in ((4.3, "+"), (9.9, "=")):
        ax.text(xs, 0.1, sign, fontsize=26, ha="center", va="center",
                color=INK)
    dim_h(ax, 0.0, Ls, -2.0, "3000 mm", -0.1)
    ax.set_xlim(-0.5, 15.4)
    ax.set_ylim(-2.45, 1.3)
    clean(ax)
    fig.savefig(HERE / "l11-ex2-jib-superposition.png")
    plt.close(fig)
    return w, d1, d2, d3


# ------------------------------------- L12 Example 1: pump superposition
def pump_superposition():
    F, l, a = 600.0, 200.0, 120.0          # N at C, span AB, overhang BC (mm)
    I = np.pi * 30**4 / 64                 # mm^4, solid 30 mm shaft
    EI = E_STEEL * I
    th_b = F * a * l / (3 * EI)            # rad, span AB turned by M = F a
    d_tilt = th_b * a                      # drop at C from that turn
    d_cant = F * a**3 / (3 * EI)           # overhang bending alone
    d_sum = d_tilt + d_cant
    t_tilt = check(d_tilt, ".3f", "0.070") + " mm"
    t_cant = check(d_cant, ".3f", "0.042") + " mm"
    t_sum = check(d_sum, ".3f", "0.112") + " mm"

    k = 1000.0                             # drawn drop per mm of deflection
    xa = np.linspace(0, l, 80)
    xc = np.linspace(l, l + a, 50)
    up_ab = F * a * xa * (l**2 - xa**2) / (6 * EI * l)   # AB bows upward
    tilt = -th_b * (xc - l)
    cant = -F * (xc - l)**2 * (3 * a - (xc - l)) / (6 * EI)
    Y = (0.0, -300.0, -600.0)
    fig, ax = plt.subplots(figsize=(7.4, 8.0))

    def beam_with_supports(y0):
        ax.plot([0, l + a], [y0, y0], color=INK, lw=4, solid_capstyle="butt")
        pin(ax, 0, y0 - 4, 26)
        roller(ax, l, y0 - 4, 26)

    def load(y0):
        arrow(ax, (l + a, y0 + 80), (l + a, y0 + 4), LOAD)
        ax.text(l + a + 9, y0 + 62, "600 N", color=LOAD, ha="left")

    def shape(xs, ys, y0):
        ax.plot(xs, y0 + k * ys, color=INK, lw=1.5, ls=(0, (5, 3)))

    # 1: span AB turned by the moment at B; overhang tilts as a straight line
    y0 = Y[0]
    beam_with_supports(y0)
    load(y0)
    shape(np.r_[xa, xc], np.r_[up_ab, tilt], y0)
    for xx, name, ha in ((0, "A", "center"), (l, "B", "center"),
                         (l + a - 10, "C", "right")):
        ax.text(xx, y0 + 30, name, ha=ha, va="bottom", fontweight="bold")
    phi = np.degrees(np.arctan(k * th_b))
    ax.add_patch(Arc((l, y0), 112, 112, theta1=-phi, theta2=0, color=INK,
                     lw=1.0))
    ax.text(l + 76 * np.cos(np.radians(phi / 2)),
            y0 - 76 * np.sin(np.radians(phi / 2)), r"$\theta_B$", ha="left",
            va="center")
    drop(ax, l + a, y0, y0 - k * d_tilt, l + a + 32, t_tilt)

    # 2: the overhang alone, as a cantilever fixed at B
    y0 = Y[1]
    wall(ax, l, y0 - 45, y0 + 45, d=14, n=7)
    ax.plot([l, l + a], [y0, y0], color=INK, lw=4, solid_capstyle="butt")
    load(y0)
    shape(xc, cant, y0)
    drop(ax, l + a, y0, y0 - k * d_cant, l + a + 32, t_cant)

    # 3: the sum
    y0 = Y[2]
    beam_with_supports(y0)
    load(y0)
    shape(np.r_[xa, xc], np.r_[up_ab, tilt + cant], y0)
    drop(ax, l + a, y0, y0 - k * d_sum, l + a + 32, t_sum)
    yd = y0 - 175
    ax.plot([0, 0], [y0 - 40, yd], color=DIM, lw=0.8)
    ax.plot([l, l], [y0 - 40, yd], color=DIM, lw=0.8)
    ax.plot([l + a, l + a], [y0 - k * d_sum - 12, yd], color=DIM, lw=0.8)
    dim_h(ax, 0, l, yd + 8, "200 mm", -14)
    dim_h(ax, l, l + a, yd + 8, "120 mm", -14)

    for (ya, yb), sign in (((Y[0], Y[1]), "+"), ((Y[1], Y[2]), "=")):
        ax.text(-70, (ya + yb) / 2 - 10, sign, fontsize=26, ha="center",
                va="center", color=INK)
    ax.set_xlim(-105, 470)
    ax.set_ylim(Y[2] - 225, 135)
    clean(ax)
    fig.savefig(HERE / "l12-ex1-pump-superposition.png")
    plt.close(fig)
    return th_b, d_tilt, d_cant, d_sum


# ------------------------------------------- L12 Example 2: gantry loads
def gantry_loads():
    F, l, xs = 150.0, 1200.0, (550.0, 650.0)   # N each, span, block positions
    tubes = (("80 × 80 × 4", 80, 4, "0.132"),
             ("100 × 100 × 5", 100, 5, "0.054"),
             ("120 × 120 × 6", 120, 6, "0.026"))
    a = xs[0]
    defl = []
    for name, b, t, expected in tubes:
        I = (b**4 - (b - 2 * t)**4) / 12
        # midspan deflection, two equal loads placed symmetrically
        y = 2 * F * a * (3 * l**2 - 4 * a**2) / (48 * E_AL * I)
        defl.append((name, y, check(y, ".3f", expected)))
    limit = 0.05

    fig = plt.figure(figsize=(13.0, 3.5))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.2, 1.15], wspace=0.25)
    ax = fig.add_subplot(gs[0])
    ax.plot([0, l], [0, 0], color=INK, lw=4, solid_capstyle="butt")
    pin(ax, 0, -8, 62)
    roller(ax, l, -8, 62)
    for x, ha, dx in ((xs[0], "right", -14), (xs[1], "left", 14)):
        arrow(ax, (x, 240), (x, 8), LOAD)
        ax.text(x + dx, 190, "150 N", color=LOAD, ha=ha)
    dim_h(ax, xs[0], xs[1], 290, "100 mm", 14)
    for x, name in ((0, "A"), (l, "B")):
        ax.text(x, 26, name, ha="center", va="bottom", fontweight="bold")
    dim_h(ax, 0, l, -150, "1200 mm", -18, ext=(-80, -80))
    ax.set_xlim(-90, l + 90)
    ax.set_ylim(-230, 370)
    clean(ax)

    ax = fig.add_subplot(gs[1])
    names = [d[0] for d in defl][::-1]
    vals = [d[1] for d in defl][::-1]
    texts = [d[2] for d in defl][::-1]
    ax.barh(names, vals, height=0.52, color=FILL, edgecolor=INK, lw=1.2)
    for i, (v, t) in enumerate(zip(vals, texts)):
        ax.text(v + 0.003, i, t, va="center", ha="left", color=INK)
    ax.axvline(limit, color=REACT, lw=1.4, ls=(0, (5, 3)))
    ax.text(limit + 0.003, 2.62, "limit 0.05 mm", color=REACT, ha="left",
            va="center")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlim(0, 0.155)
    ax.set_ylim(-0.5, 2.85)
    ax.set_xticks([0, 0.05, 0.10, 0.15])
    ax.set_xticklabels(["0", "0.05", "0.10", "0.15"])
    ax.set_xlabel("midspan deflection (mm)")
    ax.tick_params(axis="y", length=0)
    fig.savefig(HERE / "l12-ex2-gantry-loads.png")
    plt.close(fig)
    return defl


# -------------------------------------------- L13 Example 1: barbell
def barbell_vm():
    F = 981.0                              # N at each plate stack (100 kg)
    xa, xb, xr = 250.0, 1470.0, 1720.0     # hooks A, B; right stack (mm)
    I = np.pi * 28**4 / 64                 # mm^4, 28 mm bar
    EI = E_STEEL * I
    M_ab = -F * xa                         # N mm, constant between hooks
    xm = (xa + xb) / 2
    x = np.linspace(0, xr, 861)
    # between hooks: EI y'' = M_ab with y = 0 at both hooks
    c = M_ab / (2 * EI)
    y = c * (x - xa) * (x - xb)
    # overhangs: EI y'' = -F u, u measured from the free end, matched in
    # deflection (zero) and slope at the hook
    th_a = c * (2 * xa - xa - xb)          # slope at hook A
    C1 = th_a * EI + F * xa**2 / 2
    C2 = F * xa**3 / 6 - C1 * xa

    def overhang(u):
        return (-F * u**3 / 6 + C1 * u + C2) / EI
    y = np.where(x < xa, overhang(x), y)
    y = np.where(x > xb, overhang(xr - x), y)
    y_end, y_mid = overhang(0.0), c * (xm - xa) * (xm - xb)
    f_text = check(F, ".0f", "981") + " N"
    m_text = check(M_ab / 1000, ".0f", "-245")
    e_text = check(y_end, ".2f", "-6.81")
    c_text = check(y_mid, ".2f", "7.31")

    fig, axs = plt.subplots(4, 1, figsize=(8, 8.4), sharex=True,
                            gridspec_kw={"height_ratios": [1.15, 1, 1, 1],
                                         "hspace": 0.16})
    ax = axs[0]
    ax.plot([0, xr], [0, 0], color=INK, lw=4, solid_capstyle="butt")
    pin(ax, xa, -10, 70)
    roller(ax, xb, -10, 70)
    for xx, ha, dx in ((0, "left", 26), (xr, "right", -26)):
        arrow(ax, (xx, 200), (xx, 10), LOAD)
        ax.text(xx + dx, 150, f_text, color=LOAD, ha=ha)
    for xx, ha, dx in ((xa, "left", 26), (xb, "right", -26)):
        arrow(ax, (xx, -260), (xx, -95), REACT)
        ax.text(xx + dx, -225, f_text, color=REACT, ha=ha)
    for xx, name in ((xa, "A"), (xb, "B")):
        ax.text(xx, 28, name, ha="center", va="bottom", fontweight="bold")
    ax.set_ylim(-270, 240)
    ax.axis("off")

    ax = axs[1]
    diagram_axes(ax)
    xv = [0, 0, xa, xa, xb, xb, xr, xr]
    v = [0, -F, -F, 0, 0, F, F, 0]
    ax.fill(xv, v, color=FILL)
    ax.plot(xv, v, color=INK, lw=1.6)
    label_y(ax, "$V$ (N)")
    ax.set_yticks([-F, 0, F])
    ax.set_yticklabels([num(-F, ".0f"), "0", num(F, ".0f")])
    ax.set_ylim(-1250, 1250)

    ax = axs[2]
    diagram_axes(ax)
    xm_ = [0, xa, xb, xr]
    m = np.array([0, M_ab, M_ab, 0]) / 1000
    ax.fill_between(xm_, m, color=FILL)
    ax.plot(xm_, m, color=INK, lw=1.6)
    label_y(ax, "$M$ (N m)")
    ax.set_yticks([M_ab / 1000, 0])
    ax.set_yticklabels([m_text, "0"])
    ax.set_ylim(-320, 60)

    ax = axs[3]
    diagram_axes(ax)
    ax.plot(x, y, color=INK, lw=1.6)
    ax.plot([0, xm, xr], [y_end, y_mid, y_end], "o", color=REACT)
    label_y(ax, "$y$ (mm)")
    ax.set_yticks([y_end, 0, y_mid])
    ax.set_yticklabels([e_text, "0", c_text])
    ax.set_ylim(-9, 9.5)
    ax.set_xlim(-60, xr + 60)
    ax.set_xticks([0, xa, xm, xb, xr])
    ax.set_xticklabels(["0", "250", "860", "1470", "1720"])
    ax.set_xlabel("$x$ (mm)")
    fig.align_ylabels(axs[1:])
    fig.savefig(HERE / "l13-ex1-barbell-vm.png")
    plt.close(fig)
    return M_ab, y_end, y_mid


# ------------------------------------- L13 Example 2: steering shaft, Mohr
FS = 11


def stress_element(ax, cx, cy, s, sx=None, sy=None, txy=None, angle=0.0,
                   sx_out=True, sy_out=True, tau_pos=True, color=INK,
                   fs=FS - 1, alen=0.55, sx_dxy=None):
    """Square plane-stress element centered at (cx, cy), side s, rotated
    `angle` deg (the Week 2 helper). sx/sy/txy are label strings (None =
    omit). *_out: arrows point outward (tension). tau_pos: positive shear
    (+x face arrow toward +y)."""
    th = np.radians(angle)
    Rm = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])

    def T(p):
        return (Rm @ np.array(p)) + np.array([cx, cy])

    h = s / 2
    corners = [T(p) for p in [(-h, -h), (h, -h), (h, h), (-h, h)]]
    ax.add_patch(Polygon(corners, closed=True, fc="#e5e7eb", ec=INK, lw=1.4,
                         zorder=4))
    a0, a1 = s * 0.18, s * 0.18 + alen * s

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
            arr((0, h + a0), (0, h + a1), sy, dxy=(0, s * 0.12), va="bottom")
            arr((0, -h - a0), (0, -h - a1))
        else:
            arr((0, h + a1), (0, h + a0), sy, dxy=(s * 0.12, s * 0.62),
                ha="left", va="bottom")
            arr((0, -h - a1), (0, -h - a0))
    if txy is not None:
        g, e = h * 1.25, h * 0.75
        if tau_pos:
            arr((g, -e), (g, e), txy, dxy=(s * 0.06, s * 0.18), ha="left")
            arr((-g, e), (-g, -e))
            arr((-e, g), (e, g))
            arr((e, -g), (-e, -g))
        else:
            arr((g, e), (g, -e), txy, dxy=(s * 0.06, -s * 0.18), ha="left")
            arr((-g, -e), (-g, e))
            arr((e, g), (-e, g))
            arr((-e, -g), (e, -g))


def axis_triad(ax, x, y, s=0.45, fs=FS - 2, xname="x", yname="y"):
    """Small x-y triad in open space, away from the element."""
    for dx, dy, name, off in ((s, 0, xname, (0.06, -0.02)),
                              (0, s, yname, (-0.02, 0.06))):
        ax.add_patch(FancyArrowPatch((x, y), (x + dx, y + dy), arrowstyle="-|>",
                                     mutation_scale=10, lw=1.0, color=DIM,
                                     zorder=5))
        ax.text(x + dx + off[0], y + dy + off[1], name, color=DIM, fontsize=fs,
                ha="left" if dx else "center",
                va="center" if dx else "bottom")


def mohr_circle(ax, sx, sy, txy, labels, fmt=".1f", unit="MPa", low="2"):
    """Mohr's circle in the course convention (the Week 2 helper): shear that
    turns the element clockwise is plotted up. `txy` is signed in the Figure
    3-10 convention, so the x-face point is plotted at (sx, -txy) and
    labeled "ccw" when txy > 0. The arc runs from the x-face radius to
    sigma_1, with its arrowhead at sigma_1. `low` is the subscript of the
    left end of the circle: "3" when that stress is compressive and the
    third principal stress, zero, is normal to a free surface, so that
    sigma_1 >= sigma_2 >= sigma_3."""
    C = (sx + sy) / 2
    R = float(np.hypot((sx - sy) / 2, txy))
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(C + R * np.cos(th), R * np.sin(th), color=INK, lw=1.6)
    ax.axhline(0, color=DIM, lw=0.9)
    ax.axvline(0, color=DIM, lw=0.9)
    xp, yp = (sx, -txy), (sy, txy)
    ax.plot([xp[0], yp[0]], [xp[1], yp[1]], color=DIM, lw=1.0)
    ax.plot(*xp, "o", color=INK, ms=5)
    ax.plot(*yp, "o", color=INK, ms=5)
    ax.plot([C], [0], "o", color=INK, ms=4)
    ax.plot([C + R], [0], "o", color=REACT, ms=5)
    ax.plot([C - R], [0], "o", color=REACT, ms=5)
    ax.plot([C], [R], "o", color=REACT, ms=5)

    def n(v):
        return num(v, "g") if float(v).is_integer() else num(v, fmt)

    def put(key, text, color=INK):
        x, y, ha = labels[key]
        ax.text(x, y, text, color=color, fontsize=FS - 1, ha=ha, va="center")

    xs = "ccw" if txy > 0 else "cw"
    ys = "cw" if txy > 0 else "ccw"
    put("X", f"X ({n(sx)}, {n(abs(txy))} {xs})")
    put("Y", f"Y ({n(sy)}, {n(abs(txy))} {ys})")
    put("CR", f"C = {n(C)} {unit}\nR = {n(R)} {unit}")
    put("s1", rf"$\sigma_1 = {format(C + R, fmt)}$", REACT)
    put("s2", rf"$\sigma_{low} = {format(C - R, fmt)}$", REACT)
    put("tmax", rf"$\tau_{{max}}$ = {n(R)}", REACT)
    ang = float(np.degrees(np.arctan2(xp[1], xp[0] - C)))
    ra = 1.25 * R
    ax.plot([xp[0], C + ra * 1.03 * np.cos(np.radians(ang))],
            [xp[1], ra * 1.03 * np.sin(np.radians(ang))], color=DIM, lw=0.8,
            ls=(0, (4, 3)))
    ax.add_patch(Arc((C, 0), 2 * ra, 2 * ra, angle=0,
                     theta1=min(ang, 0), theta2=max(ang, 0),
                     color=REACT, lw=1.6))
    step = -4 if ang < 0 else 4
    ax.add_patch(FancyArrowPatch(
        (C + ra * np.cos(np.radians(step)), ra * np.sin(np.radians(step))),
        (C + ra, 0), arrowstyle="-|>", mutation_scale=12, lw=1.6,
        color=REACT, zorder=6))
    sense = "ccw" if ang < 0 else "cw"
    put("arc", rf"$2\phi_p$ = {abs(ang):.1f}° {sense}", REACT)
    sx_, sy_ = labels.get("sig", (C + 2.1 * R, 0.06 * R))
    ax.text(sx_, sy_, rf"$\sigma$ ({unit})", ha="right", va="bottom", color=INK)
    ax.text(-0.06 * R, 1.5 * R, rf"$\tau$ ({unit})", ha="right", va="top",
            color=INK)
    ax.set_xlim(*labels.get("xlim", (C - 1.9 * R, C + 2.15 * R)))
    ax.set_ylim(-1.55 * R, 1.55 * R)
    ax.set_aspect("equal")
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    return C, R


def steering_mohr():
    """Surface element of the hollow shaft (x along the shaft axis), its
    Mohr's circle, and the principal element. The torque sense is drawn so
    that tau_xy is positive (Figure 3-10 convention); the opposite torque
    mirrors every panel. The element is at the free outer surface, so the
    principal stress normal to it is sigma_2 = 0 and the compressive one in
    the plane is sigma_3."""
    T, do, di = 40000.0, 22.0, 16.0        # N mm (40 N m), mm, mm
    J = np.pi * (do**4 - di**4) / 32       # mm^4
    tau = T * (do / 2) / J                 # MPa, at the outside surface
    t_text = check(tau, ".1f", "26.6")
    with plt.rc_context({"font.size": FS, "mathtext.default": "regular"}):
        fig = plt.figure(figsize=(11.2, 3.9))
        gs = fig.add_gridspec(1, 3, width_ratios=[1, 1.6, 1.15])
        ax1 = fig.add_subplot(gs[0])
        axm = fig.add_subplot(gs[1])
        ax2 = fig.add_subplot(gs[2])

        stress_element(ax1, 0, 0, 1.0, txy=f"τ = {t_text} MPa", tau_pos=True)
        axis_triad(ax1, -1.45, -1.45)
        clean(ax1)
        ax1.set_xlim(-1.7, 2.4)
        ax1.set_ylim(-2.0, 1.9)

        R = round(tau, 1)
        mohr_circle(axm, 0.0, 0.0, R, labels={
            "X": (-0.09 * R, -1.2 * R, "right"), "Y": (0.09 * R, 1.1 * R, "left"),
            "CR": (-2.0 * R, -0.7 * R, "left"),
            "s1": (R - 0.06 * R, 0.18 * R, "right"),
            "s2": (-R - 0.06 * R, 0.18 * R, "right"),
            "tmax": (-0.09 * R, 1.1 * R, "right"),
            "arc": (1.3 * R, -0.9 * R, "left"),
            "xlim": (-2.05 * R, 2.3 * R)}, low="3")

        stress_element(ax2, 0, 0, 1.0, sx="", sy="", sx_out=True, sy_out=False,
                       angle=45, color=REACT)
        ax2.text(0.75, 1.05, f"$σ_1$ = +{t_text} MPa", color=REACT, ha="left",
                 va="bottom", fontsize=FS - 1)
        ax2.text(0.95, -1.05, f"$σ_3$ = −{t_text} MPa", color=REACT,
                 ha="left", va="top", fontsize=FS - 1)
        ax2.plot([0.45, 1.55], [0, 0], color=DIM, lw=0.9, ls=(0, (5, 3)))
        ax2.add_patch(Arc((0, 0), 2.6, 2.6, angle=0, theta1=0, theta2=45,
                          color=DIM, lw=1.2))
        ax2.text(1.35, -0.12, r"$\phi_p$ = 45° ccw", color=INK, ha="left",
                 va="top", fontsize=FS - 1)
        clean(ax2)
        ax2.set_xlim(-1.9, 2.9)
        ax2.set_ylim(-2.0, 1.9)
        fig.savefig(HERE / "l13-ex2-steering-mohr.png")
        plt.close(fig)
    return tau


if __name__ == "__main__":
    print("roller R, y_mid, theta_A =", roller_curve())
    print("jib w, tip deflections =", jib_superposition())
    print("pump theta_B, drops =", pump_superposition())
    print("gantry midspan deflections =", gantry_loads())
    print("barbell M, y_end, y_mid =", barbell_vm())
    print("steering tau =", steering_mohr())
