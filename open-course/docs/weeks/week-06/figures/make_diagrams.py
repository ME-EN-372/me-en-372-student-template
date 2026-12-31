"""Stress elements, Mohr's circles and plots for Week 6 (matplotlib only).

Mohr's circle follows the Week 2 figures (Shigley Section 3-6, page 102):
shear that turns the element clockwise is plotted up. With tau_xy positive
(+y on the +x face, the Figure 3-10 convention) the shear on the x faces
turns the element counterclockwise, so point x sits below the sigma axis
and point y above it. Deflections in L15 are drawn as magnitudes, measured
away from the tool.

Every number drawn here is computed below from the stated inputs, and each
label is checked against the value the pages quote. No sentences are drawn
into the images: captions live in the pages.

Figures: l14-ex1-mohr, l14-ex2-lathe-error, l15-ex1-springs,
l15-ex2-supports, l16-ex1-ellipse, l16-ex2-wall.

Run:  python3 make_diagrams.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, FancyArrowPatch, Polygon, Rectangle

HERE = Path(__file__).resolve().parent
INK, LOAD, REACT, FILL = "#1f2933", "#1d4ed8", "#b91c1c", "#dbe4f3"
DIM, ZERO = "#6b7280", "#9ca3af"
AMBER = "#b7791f"                      # third curve color (blue, red, amber)
E_STEEL = 207000.0                     # MPa
FS = 11
plt.rcParams.update({"font.size": 12, "font.family": "DejaVu Sans",
                     "savefig.dpi": 200, "savefig.bbox": "tight",
                     "savefig.facecolor": "white"})

# L14 Example 1 and L16 Example 1: the mixer shaft at bearing B
F_SIDE, L_OVER = 150.0, 600.0          # N at the paddle, mm from B
T_SHAFT, D_SHAFT = 60e3, 25.0          # N mm (60 N m), mm
SY_SHAFT = 370.0                       # MPa
# L14 Example 2 and L15 Example 2: the lathe bar
F_CUT, L_BAR, D_BAR = 300.0, 400.0, 25.0    # N, mm, mm
I_BAR = np.pi * D_BAR**4 / 64               # mm^4


def num(v, fmt):
    """Format a value with a true minus sign."""
    return format(v, fmt).replace("-", "−")


def check(value, fmt, expected):
    """Format `value` and confirm it is the number the pages quote."""
    text = num(value, fmt)
    assert text == expected.replace("-", "−"), (text, expected)
    return text


def arrow(ax, tail, tip, color, lw=2.0, ms=14, z=6):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", color=color,
                                 lw=lw, mutation_scale=ms, shrinkA=0,
                                 shrinkB=0, zorder=z))


def clean(ax):
    ax.set_aspect("equal")
    ax.axis("off")


def plot_axes(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def mixer_stresses():
    """Bending and torsion at the surface of the shaft at bearing B."""
    sx = 32 * F_SIDE * L_OVER / (np.pi * D_SHAFT**3)
    txy = 16 * T_SHAFT / (np.pi * D_SHAFT**3)
    C = sx / 2
    R = float(np.hypot(sx / 2, txy))
    return sx, txy, C, R, C + R, C - R


# ---------------------------------------------- stress element (Week 2)
def stress_element(ax, cx, cy, s, sx=None, txy=None, color=INK, fs=FS - 1,
                   alen=0.55, sx_dxy=None, t_dxy=None):
    """Square plane-stress element centered at (cx, cy), side s (the Week 2
    helper, cut down to sigma_x and a positive tau_xy): tension arrows on
    the x faces; shear +y on the +x face, +x on the +y face, and the
    opposite on the two negative faces. sx and txy are label strings."""
    h = s / 2
    ax.add_patch(Polygon([(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h),
                          (cx - h, cy + h)], closed=True, fc="#e5e7eb", ec=INK,
                         lw=1.4, zorder=4))
    a0, a1 = s * 0.18, s * 0.18 + alen * s

    def arr(tail, tip, label=None, dxy=(0, 0), ha="center", va="center"):
        ax.add_patch(FancyArrowPatch((cx + tail[0], cy + tail[1]),
                                     (cx + tip[0], cy + tip[1]),
                                     arrowstyle="-|>", mutation_scale=13,
                                     lw=1.8, color=color, shrinkA=0,
                                     shrinkB=0, zorder=6))
        if label:
            ax.text(cx + tip[0] + dxy[0], cy + tip[1] + dxy[1], label,
                    color=color, ha=ha, va=va, fontsize=fs, zorder=7)

    if sx is not None:
        arr((h + a0, 0), (h + a1, 0), sx, sx_dxy or (s * 0.1, 0), ha="left")
        arr((-h - a0, 0), (-h - a1, 0))
    if txy is not None:
        g, e = h * 1.25, h * 0.75
        arr((g, -e), (g, e), txy, t_dxy or (s * 0.06, s * 0.18), ha="left")
        arr((-g, e), (-g, -e))
        arr((-e, g), (e, g))
        arr((e, -g), (-e, -g))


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


# ------------------------------------------- L14 Example 1: Mohr's circle
def mixer_mohr():
    sx, txy, C, R, s1, s3 = mixer_stresses()
    two_phi = float(np.degrees(np.arctan2(txy, sx / 2)))
    # second way: the stress invariants of the plane element
    assert abs((s1 + s3) - sx) < 1e-9 and abs(s1 * s3 + txy**2) < 1e-9
    t_sx = check(sx, ".1f", "58.7")
    t_t = check(txy, ".1f", "19.6")
    t_C = check(C, ".1f", "29.3")
    t_R = check(R, ".1f", "35.3")
    t_s1 = check(s1, ".1f", "64.6")
    t_s3 = check(s3, ".1f", "-5.9")
    t_phi = check(two_phi, ".1f", "33.7")
    with plt.rc_context({"font.size": FS, "mathtext.default": "regular"}):
        fig = plt.figure(figsize=(10.4, 4.3))
        gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.75], wspace=0.05)
        ax1, axm = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])

        stress_element(ax1, 0, 0, 1.0, sx=f"$σ_x$ = {t_sx} MPa",
                       txy=f"$τ_{{xy}}$ = {t_t} MPa")
        axis_triad(ax1, -1.45, -1.45)
        clean(ax1)
        ax1.set_xlim(-1.7, 2.75)
        ax1.set_ylim(-1.9, 1.75)

        # Mohr's circle, clockwise shear up: x at (sx, -txy), y at (0, +txy)
        ax = axm
        th = np.linspace(0, 2 * np.pi, 400)
        ax.plot(C + R * np.cos(th), R * np.sin(th), color=INK, lw=1.6)
        ax.axhline(0, color=DIM, lw=0.9)
        ax.axvline(0, color=DIM, lw=0.9)
        xp, yp = (sx, -txy), (0.0, txy)
        ax.plot([xp[0], yp[0]], [xp[1], yp[1]], color=DIM, lw=1.0)
        for p in (xp, yp):
            ax.plot(*p, "o", color=INK, ms=5, zorder=5)
        ax.plot([C], [0], "o", color=INK, ms=4, zorder=5)
        for p in ((s1, 0), (s3, 0), (C, R)):
            ax.plot(*p, "o", color=REACT, ms=5, zorder=5)
        ax.text(sx + 2, -txy - 7.5, f"x ({t_sx}, {t_t} ccw)", ha="left",
                va="top", color=INK)
        ax.text(-2.5, txy + 2, f"y (0, {t_t} cw)", ha="right", va="bottom",
                color=INK)
        ax.text(C - 1.5, -1.8, "C", ha="right", va="top", color=INK)
        ax.text(116, 47, f"C = {t_C} MPa\nR = {t_R} MPa", ha="right",
                va="top", color=INK)
        ax.text(s1 - 1.5, 1.6, f"$σ_1$ = {t_s1}", ha="right", va="bottom",
                color=REACT)
        ax.text(s3 - 2, -1.8, f"$σ_3$ = {t_s3}", ha="right", va="top",
                color=REACT)
        ax.text(C + 1.5, R + 1.5, f"$τ_{{max}}$ = {t_R}", ha="left",
                va="bottom", color=REACT)
        # 2 phi_p: from the x radius, counterclockwise, up to sigma_1
        ang = float(np.degrees(np.arctan2(xp[1], xp[0] - C)))     # -33.7
        ra = 1.25 * R
        ax.plot([xp[0], C + 1.03 * ra * np.cos(np.radians(ang))],
                [xp[1], 1.03 * ra * np.sin(np.radians(ang))], color=DIM,
                lw=0.8, ls=(0, (4, 3)))
        ax.add_patch(Arc((C, 0), 2 * ra, 2 * ra, theta1=ang, theta2=-3,
                         color=REACT, lw=1.6))
        ax.add_patch(FancyArrowPatch(
            (C + ra * np.cos(np.radians(-4)), ra * np.sin(np.radians(-4))),
            (C + ra, 0), arrowstyle="-|>", mutation_scale=12, lw=1.6,
            color=REACT, zorder=6))
        ax.text(C + ra + 2.5, -13, rf"$2\phi_p$ = {t_phi}° ccw", ha="left",
                va="center", color=REACT)
        ax.text(116, 1.5, "σ, MPa", ha="right", va="bottom", color=INK)
        ax.text(-2, 50, "τ (cw), MPa", ha="right", va="top", color=INK)
        ax.set_xlim(-36, 117)
        ax.set_ylim(-46, 51)
        ax.set_aspect("equal")
        ax.axis("off")
        fig.savefig(HERE / "l14-ex1-mohr.png")
        plt.close(fig)
    return sx, txy, C, R, s1, s3, two_phi


# ------------------------------------- L14 Example 2: lathe diameter error
def lathe_error():
    EI = E_STEEL * I_BAR
    assert abs(I_BAR - 19174.76) < 0.01

    def err(x):
        """Diameter error: twice the bar's deflection under the tool."""
        return 2 * F_CUT * x**2 * (L_BAR - x)**2 / (3 * EI * L_BAR)
    x = np.linspace(0, L_BAR, 401)
    e200, e300 = err(200.0), err(300.0)
    t200 = check(e200, ".3f", "0.202")
    t300 = check(e300, ".3f", "0.113")
    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    ax.fill_between(x, err(x), color=FILL, lw=0)
    ax.plot(x, err(x), color=INK, lw=2.0)
    ax.plot([200], [e200], "o", color=REACT, ms=6, zorder=5)
    ax.plot([300], [e300], "o", color=REACT, ms=6, zorder=5)
    ax.text(200, e200 + 0.008, f"{t200} mm", color=REACT, ha="center",
            va="bottom")
    ax.text(306, e300 + 0.006, f"{t300} mm", color=REACT, ha="left",
            va="bottom")
    ax.set_xlim(0, L_BAR)
    ax.set_ylim(0, 0.235)
    ax.set_xticks([0, 100, 200, 300, 400])
    ax.set_xticklabels(["0\nheadstock\ncenter", "100", "200", "300",
                        "400\ntailstock\ncenter"])
    ax.set_yticks([0, 0.05, 0.10, 0.15, 0.20])
    ax.set_yticklabels(["0", "0.05", "0.10", "0.15", "0.20"])
    ax.set_xlabel("tool position from the headstock center, mm")
    ax.set_ylabel("diameter error, mm")
    plot_axes(ax)
    fig.savefig(HERE / "l14-ex2-lathe-error.png")
    plt.close(fig)
    return e200, e300


# ----------------------------------- L15 Example 1: shaft and housing springs
def spring(ax, x0, x1, y, coils, amp, lw):
    """Zigzag spring from x0 to x1 at height y, with short straight leads."""
    lead = 0.12 * (x1 - x0)
    xs = np.linspace(x0 + lead, x1 - lead, 2 * coils + 1)
    ys = y + amp * np.array([0] + [(-1) ** k for k in range(1, 2 * coils)] + [0])
    ax.plot(np.r_[x0, xs, x1], np.r_[y, ys, y], color=INK, lw=lw,
            solid_joinstyle="miter", zorder=4)


def wall_v(ax, x, y0, y1, side, n=7, d=0.12):
    """Vertical wall at x, hatched on its `side` ("left" or "right")."""
    ax.plot([x, x], [y0, y1], color=INK, lw=2.2, zorder=4)
    sgn = -1 if side == "left" else 1
    for yy in np.linspace(y0, y1, n):
        ax.plot([x, x + sgn * d], [yy, yy - d], color=INK, lw=1.0, zorder=4)


def bracket(ax, x0, x1, y, h, text, color=INK, text_dy=-0.1):
    """Square bracket under a span: legs up from y to y + h, text below."""
    ax.plot([x0, x0, x1, x1], [y + h, y, y, y + h], color=color, lw=1.3)
    ax.text((x0 + x1) / 2, y + text_dy, text, color=color, ha="center",
            va="top", fontsize=FS)


def housing_springs():
    k_s = np.pi / 4 * 40.0**2 * E_STEEL / 400.0 / 1000   # kN/mm, shaft
    k_h = 100.0                                           # kN/mm, housing
    delta = 0.144                                         # mm, free growth
    F_rigid = k_s * delta                                 # kN
    F = delta / (1 / k_s + 1 / k_h)                       # kN
    d_s, d_h = F / k_s, F / k_h
    assert abs(d_s + d_h - delta) < 1e-12
    t_ks = check(k_s, ".0f", "650")
    t_rig = check(F_rigid, ".1f", "93.6")
    t_F = check(F, ".1f", "12.5")
    t_ds = check(d_s, ".3f", "0.019")
    t_dh = check(d_h, ".3f", "0.125")
    with plt.rc_context({"font.size": FS}):
        fig = plt.figure(figsize=(11.2, 3.9))
        gs = fig.add_gridspec(1, 2, width_ratios=[1.75, 1], wspace=0.2)
        ax, axb = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])

        x0, xm, x1 = 0.0, 2.3, 4.6
        wall_v(ax, x0, -0.45, 0.45, "left")
        wall_v(ax, x1, -0.45, 0.45, "right")
        spring(ax, x0, xm - 0.09, 0.0, 6, 0.16, 2.2)      # stiff shaft
        spring(ax, xm + 0.09, x1, 0.0, 9, 0.16, 1.2)      # softer housing
        ax.add_patch(Rectangle((xm - 0.09, -0.2), 0.18, 0.4, fc="#e5e7eb",
                               ec=INK, lw=1.4, zorder=5))
        ax.text((x0 + xm) / 2, 0.32, f"shaft, {t_ks} kN/mm", ha="center",
                va="bottom", color=INK)
        ax.text((xm + x1) / 2, 0.32, f"housing, {k_h:.0f} kN/mm", ha="center",
                va="bottom", color=INK)
        bracket(ax, x0 + 0.05, xm - 0.05, -0.72, 0.12,
                f"shaft squeezed\n{t_ds} mm")
        bracket(ax, xm + 0.05, x1 - 0.05, -0.72, 0.12,
                f"housing stretched\n{t_dh} mm")
        bracket(ax, x0 + 0.05, x1 - 0.05, -1.62, 0.12,
                f"free growth {delta:.3f} mm", color=REACT)
        ax.set_xlim(-0.3, 4.9)
        ax.set_ylim(-2.05, 0.75)
        clean(ax)

        names = ["rigid\nhousing", f"housing\n{k_h:.0f} kN/mm"]
        vals, texts = [F_rigid, F], [t_rig, t_F]
        axb.bar(names, vals, width=0.55, color=FILL, edgecolor=INK, lw=1.2)
        for i, (v, t) in enumerate(zip(vals, texts)):
            axb.text(i, v + 2.5, f"{t} kN", ha="center", va="bottom",
                     color=REACT)
        axb.set_ylabel("thrust on each bearing, kN")
        axb.set_ylim(0, 110)
        axb.set_yticks([0, 25, 50, 75, 100])
        axb.tick_params(axis="x", length=0)
        plot_axes(axb)
        fig.savefig(HERE / "l15-ex1-springs.png")
        plt.close(fig)
    return k_s, F_rigid, F, d_s, d_h


# --------------------------------- L15 Example 2: three ways to hold the bar
def cumtrapz(y, x):
    out = np.zeros_like(y)
    out[1:] = np.cumsum((y[1:] + y[:-1]) / 2 * np.diff(x))
    return out


def bar_supports(n=4001):
    """Deflection of the bar under F at a = 200 mm, positive away from the
    tool, for three set-ups. Each curve comes from integrating -M/EI twice
    (M positive when it bends the bar away from the tool between supports)
    and applying the set-up's end conditions; the closed forms check it."""
    F, l, a = F_CUT, L_BAR, 200.0
    EI = E_STEEL * I_BAR
    x = np.linspace(0, l, n)
    ia = int(np.argmin(abs(x - a)))

    def twice(M):
        """v with v(0) = v'(0) = 0 for v'' = -M / EI."""
        return cumtrapz(cumtrapz(-M / EI, x), x)
    M_cant = np.where(x < a, -F * (a - x), 0.0)           # chuck only
    v_a = twice(M_cant)
    M_ss = np.where(x < a, F / 2 * x, F / 2 * (l - x))    # between centers
    w = twice(M_ss)
    v_b = w - w[-1] * x / l                                # v(l) = 0
    v_unit = twice(l - x)                                  # 1 N at the center
    R = -v_a[-1] / v_unit[-1]                              # tailstock reaction
    v_c = v_a + R * v_unit
    closed = (F * a**3 / (3 * EI), F * a**3 / (3 * EI) + F * a**2 / (2 * EI) * (l - a),
              F * l**3 / (48 * EI), 7 * F * l**3 / (768 * EI), 5 * F / 16)
    return x, ia, v_a, v_b, v_c, R, closed


def under_curve(fig, ax, x, v, text, min_px=5):
    """Write `text` under curve v, centered on the curve's peak and halfway
    between the curve and the axis, and check it clears both by min_px."""
    i = int(np.argmax(v))
    t = ax.text(x[i], v[i] / 2, text, ha="center", va="center", color=INK)
    fig.canvas.draw()
    inv = ax.transData.inverted()
    bb = t.get_window_extent().transformed(inv)
    top = v[(x >= bb.x0) & (x <= bb.x1)].min()
    t.set_y(top / 2)
    px = ax.transData.transform([(0, 0), (0, top)])[:, 1]
    gap = ((px[1] - px[0]) - t.get_window_extent().height) / 2
    assert gap >= min_px, (text, gap)
    return t


def lathe_supports():
    x, ia, v_a, v_b, v_c, R, closed = bar_supports()
    ya, yb, yc = v_a[ia], v_b[ia], v_c[ia]
    for got, exact in ((ya, closed[0]), (v_a[-1], closed[1]), (yb, closed[2]),
                       (yc, closed[3]), (R, closed[4])):
        assert abs(got - exact) < 1e-4 * max(1.0, abs(exact)), (got, exact)
    t_a = check(ya, ".3f", "0.202")
    t_b = check(yb, ".3f", "0.101")
    t_c = check(yc, ".3f", "0.044")
    check(v_a[-1], ".3f", "0.504")
    check(R, ".2f", "93.75")
    fig, ax = plt.subplots(figsize=(7.8, 5.8))
    curves = ((v_a, REACT, (0, (6, 3)), "chuck only"),
              (v_b, AMBER, (0, (8, 3, 2, 3)), "between centers"),
              (v_c, LOAD, "-", "chuck and tailstock"))
    for v, color, ls, _ in curves:
        ax.plot(x, v, color=color, lw=2.2, ls=ls)
    ax.plot([200, 200], [yc, 0.545], color=ZERO, lw=0.9, ls=(0, (3, 3)),
            zorder=0)
    ax.text(200, 0.548, "tool", ha="center", va="bottom", color=INK)
    for v, (color, *_) in zip((ya, yb, yc), [c[1:] for c in curves]):
        ax.plot([200], [v], "o", color=color, ms=7, zorder=5)
    ax.text(193, ya + 0.012, f"{t_a} mm", ha="right", va="bottom", color=INK)
    ax.text(208, yb + 0.010, f"{t_b} mm", ha="left", va="bottom", color=INK)
    ax.text(193, yc + 0.008, f"{t_c} mm", ha="right", va="bottom", color=INK)
    ax.text(318, 0.43, "chuck only", ha="right", va="bottom", color=INK)
    ax.text(330, 0.072, "between centers", ha="left", va="bottom", color=INK)
    under_curve(fig, ax, x, v_c, "chuck and tailstock")
    ax.set_xlim(0, L_BAR)
    ax.set_ylim(0, 0.56)
    ax.set_xticks([0, 100, 200, 300, 400])
    ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax.set_yticklabels(["0", "0.1", "0.2", "0.3", "0.4", "0.5"])
    ax.set_xlabel("position along the bar, mm")
    ax.set_ylabel("deflection away from the tool, mm")
    plot_axes(ax)
    fig.savefig(HERE / "l15-ex2-supports.png")
    plt.close(fig)
    return ya, yb, yc, v_a[-1], R


# ----------------------------------------- L16 Example 1: von Mises ellipse
def von_mises_ellipse():
    *_, s1, s3 = mixer_stresses()
    sa, sb = s1, s3
    vm = float(np.sqrt(sa**2 - sa * sb + sb**2))
    n = SY_SHAFT / vm
    t_a = check(sa, ".1f", "64.6")
    t_b = check(sb, ".1f", "-5.9")
    t_n = check(n, ".2f", "5.46")
    t = np.linspace(0, 2 * np.pi, 600)
    ea = SY_SHAFT * (np.cos(t) - np.sin(t) / np.sqrt(3))
    eb = SY_SHAFT * (np.cos(t) + np.sin(t) / np.sqrt(3))
    assert np.allclose(ea**2 - ea * eb + eb**2, SY_SHAFT**2)
    with plt.rc_context({"font.size": FS}):
        fig, ax = plt.subplots(figsize=(6.4, 6.4))
        ax.axhline(0, color=DIM, lw=0.9, zorder=1)
        ax.axvline(0, color=DIM, lw=0.9, zorder=1)
        ax.plot([-430, 430], [430, -430], color=ZERO, lw=1.0, ls=(0, (5, 4)),
                zorder=1)
        ax.text(-405, 420, "pure shear", color=DIM, ha="left", va="bottom",
                rotation=-45, rotation_mode="anchor")
        ax.fill(ea, eb, color=FILL, lw=0, zorder=0)
        ax.plot(ea, eb, color=INK, lw=2.0, zorder=2)
        ax.plot([0, n * sa], [0, n * sb], color=LOAD, lw=1.6, zorder=3)
        ax.plot([sa], [sb], "o", color=LOAD, ms=6, zorder=4)
        ax.plot([n * sa], [n * sb], "o", color=REACT, ms=6, zorder=4)
        ax.annotate(f"mixer shaft\n({t_a}, {t_b})", xy=(sa, sb),
                    xytext=(70, 62), ha="left", va="bottom", color=INK,
                    arrowprops=dict(arrowstyle="-", color=INK, lw=0.9,
                                    shrinkA=2, shrinkB=4))
        ax.text(n * sa + 14, n * sb - 14, f"n = {t_n}", ha="left", va="top",
                color=REACT)
        # each value just off the point where the outline crosses its axis,
        # on the side where the outline falls away
        for v in (-SY_SHAFT, SY_SHAFT):
            ax.text(v + 6, -8, num(v, ".0f"), ha="left", va="top", color=DIM,
                    fontsize=FS - 1)
        ax.text(-8, SY_SHAFT + 8, num(SY_SHAFT, ".0f"), ha="right",
                va="bottom", color=DIM, fontsize=FS - 1)
        ax.text(8, -SY_SHAFT - 8, num(-SY_SHAFT, ".0f"), ha="left", va="top",
                color=DIM, fontsize=FS - 1)
        ax.text(523, 8, "$σ_A$, MPa", ha="right", va="bottom", color=INK)
        ax.text(8, 448, "$σ_B$, MPa", ha="left", va="top", color=INK)
        ax.set_xlim(-450, 525)
        ax.set_ylim(-450, 450)
        ax.set_aspect("equal")
        ax.axis("off")
        fig.savefig(HERE / "l16-ex1-ellipse.png")
        plt.close(fig)
    return vm, n


# ---------------------------------------- L16 Example 2: cylinder wall
def cylinder_wall():
    p, ri, ro = 25.0, 40.0, 50.0                  # MPa, mm, mm
    r = np.linspace(ri, ro, 201)
    k = p * ri**2 / (ro**2 - ri**2)
    st = k * (1 + ro**2 / r**2)
    sr = k * (1 - ro**2 / r**2)
    sl = np.full_like(r, k)
    vm = np.sqrt(((st - sr)**2 + (sr - sl)**2 + (sl - st)**2) / 2)
    assert np.allclose(vm, np.sqrt(3) * p * ri**2 * ro**2 / (r**2 * (ro**2 - ri**2)))
    t_t = check(st[0], ".1f", "113.9")
    t_r = check(sr[0], ".1f", "-25.0")
    t_l = check(sl[0], ".1f", "44.4")
    t_v = check(vm[0], ".1f", "120.3")
    check(st[-1], ".1f", "88.9")
    check(abs(sr[-1]), ".1f", "0.0")
    fig, ax = plt.subplots(figsize=(7.4, 4.6))
    ax.axhline(0, color=ZERO, lw=0.9, zorder=0)
    curves = ((st, LOAD, "-", "tangential", t_t),
              (vm, INK, (0, (6, 3)), "von Mises", t_v),
              (sl, AMBER, (0, (8, 3, 2, 3)), "longitudinal", t_l),
              (sr, REACT, (0, (2, 2)), "radial", t_r))
    for s, color, ls, name, text in curves:
        ax.plot(r, s, color=color, lw=2.2, ls=ls)
        ax.plot([ri], [s[0]], "o", color=color, ms=6, zorder=5, clip_on=False)
        ax.text(ro + 0.15, s[-1], name, ha="left", va="center", color=INK)
    ax.text(ri + 0.15, st[0] - 2, t_t, ha="left", va="top", color=INK)
    ax.text(ri + 0.15, vm[0] + 2, t_v, ha="left", va="bottom", color=INK)
    ax.text(ri + 0.15, sl[0] + 2, t_l, ha="left", va="bottom", color=INK)
    ax.text(ri + 0.15, sr[0] - 2, t_r, ha="left", va="top", color=INK)
    ax.set_xlim(ri, ro)
    ax.set_ylim(-35, 130)
    ax.set_xticks([40, 42, 44, 46, 48, 50])
    ax.set_xticklabels(["40\nbore", "42", "44", "46", "48", "50\noutside"])
    ax.set_yticks([-25, 0, 25, 50, 75, 100, 125])
    ax.set_yticklabels(["−25", "0", "25", "50", "75", "100", "125"])
    ax.set_xlabel("radius, mm")
    ax.set_ylabel("stress, MPa")
    plot_axes(ax)
    fig.savefig(HERE / "l16-ex2-wall.png")
    plt.close(fig)
    return st[0], sr[0], sl[0], vm[0], st[-1], vm[-1]


if __name__ == "__main__":
    print("mixer sx, txy, C, R, s1, s3, 2phi_p =", mixer_mohr())
    print("lathe diameter error at x = 200, 300 mm =", lathe_error())
    print("springs k_s, F_rigid, F, shaft, housing =", housing_springs())
    ya, yb, yc, y_end, R = lathe_supports()
    print(f"tool deflection: chuck only {ya:.4f} mm, between centers "
          f"{yb:.4f} mm, chuck and tailstock {yc:.4f} mm")
    print(f"  (chuck-only free end {y_end:.4f} mm; tailstock reaction "
          f"{R:.2f} N)")
    print("von Mises stress, n =", von_mises_ellipse())
    print("wall: st, sr, sl, vm at the bore; st, vm outside =", cylinder_wall())
