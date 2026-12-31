"""Mohr's circles, failure envelopes, a stress distribution and factor of
safety charts for Week 7 (matplotlib only).

Mohr's circle follows the Week 2 figures: shear that turns the element
clockwise is plotted up; with no shear on the principal planes, the circles
here are the same either way. In the envelope plots, sigma_A and sigma_B are
the two in-plane principal stresses, and the third is zero.

Every number drawn here is computed below from the stated inputs, and each
label is checked against the value the pages quote, so the script stops if
an input drifts. No sentences are drawn into the images: captions live in
the pages.

Figures: l17-ex1-mohr, l17-ex2-envelopes, l18-ex1-envelopes,
l18-ex2-section, l19-ex1-factors, l19-ex2-sizing.

Run:  python3 make_diagrams.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch

HERE = Path(__file__).resolve().parent
INK, LOAD, REACT, FILL = "#1f2933", "#1d4ed8", "#b91c1c", "#dbe4f3"
DIM, ZERO, TENSION = "#6b7280", "#9ca3af", "#f6d5d2"
plt.rcParams.update({"font.size": 12, "font.family": "DejaVu Sans",
                     "mathtext.default": "regular",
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
def plain_axes(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def open_axes(ax, x0, x1, y0, y1, xname, yname, lw=0.9, x_beyond=False):
    """Axes drawn through the origin, from x0 to x1 and y0 to y1, named at
    their positive ends; the frame and ticks are removed. With x_beyond, the
    x name is written past the end of its axis, clear of an envelope edge
    that crosses the axis near that end."""
    ax.plot([x0, x1], [0, 0], color=DIM, lw=lw, zorder=1)
    ax.plot([0, 0], [y0, y1], color=DIM, lw=lw, zorder=1)
    if x_beyond:
        ax.text(x1 + 0.012 * (x1 - x0), 0, xname, ha="left", va="center",
                color=INK)
    else:
        ax.text(x1, 0.012 * (y1 - y0), xname, ha="right", va="bottom",
                color=INK)
    ax.text(-0.012 * (x1 - x0), y1, yname, ha="right", va="top", color=INK)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_aspect("equal")


def tick(ax, x, y, text, along, size, ha, va, offset):
    """Small tick at (x, y) across an axis that runs along `along` ("x" or
    "y"), with its value written beside it at `offset`. At an envelope's
    corner, the offset puts the value in the empty quadrant beside it."""
    if along == "x":
        ax.plot([x, x], [y - size, y + size], color=DIM, lw=0.9)
    else:
        ax.plot([x - size, x + size], [y, y], color=DIM, lw=0.9)
    ax.text(x + offset[0], y + offset[1], text, ha=ha, va=va, color=INK,
            fontsize=11, zorder=6, bbox=dict(fc="white", ec="none", pad=0.6))


def note(ax, p, text_at, text, color=REACT, ha="left", va="center", fs=12):
    """A result written at text_at, with a thin leader to the point p."""
    ax.plot([p[0], text_at[0]], [p[1], text_at[1]], color=DIM, lw=0.8,
            zorder=4)
    ax.text(text_at[0], text_at[1], text, color=color, ha=ha, va=va,
            fontsize=fs, zorder=6,
            bbox=dict(fc="white", ec="none", pad=1.0))


def ray_hit(point, polyline):
    """Scale factor t at which the ray from the origin through `point`
    first meets the polyline (a list of vertices)."""
    d = np.asarray(point, float)
    best = np.inf
    for p, q in zip(polyline[:-1], polyline[1:]):
        p, q = np.asarray(p, float), np.asarray(q, float)
        m = np.array([d, p - q]).T                 # t d = p + s (q - p)
        if abs(np.linalg.det(m)) < 1e-12:
            continue
        t, s = np.linalg.solve(m, p)
        if t > 0 and -1e-9 <= s <= 1 + 1e-9:
            best = min(best, t)
    return best


# ------------------------------------- L17 Example 1: receiver, Mohr's circles
def receiver_mohr():
    p, di, t = 1.2, 400.0, 3.0                     # MPa, mm, mm
    s1, s2, s3 = p * di / (2 * t), p * di / (4 * t), 0.0
    r_in, t_max = (s1 - s2) / 2, (s1 - s3) / 2
    s1_t, s2_t, s3_t = (check(v, ".0f", e) for v, e in
                        ((s1, "80"), (s2, "40"), (s3, "0")))
    r_t, tm_t = check(r_in, ".0f", "20"), check(t_max, ".0f", "40")
    fig, ax = plt.subplots(figsize=(8.0, 5.6))
    th = np.linspace(0, 2 * np.pi, 400)
    for (a, b), lw, fill in (((s3, s2), 1.4, None), ((s2, s1), 1.6, FILL),
                             ((s3, s1), 1.9, None)):
        c, r = (a + b) / 2, (b - a) / 2
        if fill:
            ax.fill(c + r * np.cos(th), r * np.sin(th), color=fill, zorder=0)
        ax.plot(c + r * np.cos(th), r * np.sin(th), color=INK, lw=lw, zorder=3)
    open_axes(ax, -16, 104, -50, 54, r"$\sigma$ (MPa)", r"$\tau$ (MPa)")
    # in-plane circle's radius, and the largest circle's
    c_in = (s1 + s2) / 2
    ax.plot([c_in, c_in], [0, r_in], color=INK, lw=1.0, zorder=4)
    ax.plot([c_in], [0], "o", color=INK, ms=4, zorder=5)
    # above the radius's end, inside the largest circle
    ax.text(c_in - 3, r_in + 1.6, f"R = {r_t} MPa", ha="center", va="bottom",
            color=INK, fontsize=11)
    ax.plot([s2, s2], [0, t_max], color=DIM, lw=1.0, ls=(0, (4, 3)), zorder=2)
    ax.plot([s2], [t_max], "o", color=REACT, ms=6, zorder=5)
    ax.text(s2, t_max + 2.0, rf"$\tau_{{max}}$ = {tm_t} MPa", ha="center",
            va="bottom", color=REACT)
    for v, name, text, ha, dx in ((s3, "3", s3_t, "right", -1.5),
                                  (s2, "2", s2_t, "left", 1.5),
                                  (s1, "1", s1_t, "left", 1.5)):
        ax.plot([v], [0], "o", color=REACT, ms=6, zorder=5)
        ax.text(v + dx, -2.2, rf"$\sigma_{name}$ = {text}", ha=ha, va="top",
                color=REACT, fontsize=11)
    ax.set_xlim(-18, 106)
    ax.set_ylim(-50, 56)
    fig.savefig(HERE / "l17-ex1-mohr.png")
    plt.close(fig)
    return s1, s2, s3, r_in, t_max


# ------------------------------------ L17 Example 2: MSS and DE envelopes
def n_mss(a, b):
    """Maximum-shear-stress factor of safety for in-plane principal
    stresses a, b (scaled by S_y), the third principal stress zero."""
    return 1.0 / (max(a, b, 0.0) - min(a, b, 0.0))


def n_de(a, b):
    """Distortion-energy factor of safety, stresses scaled by S_y."""
    return 1.0 / np.sqrt(a * a - a * b + b * b)


def ductile_envelopes():
    sy_r, st, sl = 260.0, 80.0, 40.0               # receiver, MPa
    sy_t, T, d = 1100.0, 60000.0, 12.0             # torsion bar: MPa, N mm, mm
    tau = 16 * T / (np.pi * d**3)
    rec = np.array([st, sl]) / sy_r
    bar = np.array([tau, -tau]) / sy_t
    check(rec[0], ".3f", "0.308"); check(rec[1], ".3f", "0.154")
    check(bar[0], ".3f", "0.161"); check(bar[1], ".3f", "-0.161")
    hexagon = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1), (1, 0)]
    t = np.linspace(0, 2 * np.pi, 600)             # the ellipse, on its own axes
    u, v = np.sqrt(2) * np.cos(t), np.sqrt(2 / 3) * np.sin(t)
    ea, eb = (u + v) / np.sqrt(2), (u - v) / np.sqrt(2)
    assert np.allclose(ea**2 - ea * eb + eb**2, 1.0)
    found = {}
    for name, pt, quoted, hits in (
            ("receiver", rec, ("3.25", "3.75"),
             (("1.000", "0.500"), ("1.155", "0.577"))),
            ("torsion bar", bar, ("3.11", "3.59"),
             (("0.500", "-0.500"), ("0.577", "-0.577")))):
        nm, nd = n_mss(*pt), n_de(*pt)
        assert np.isclose(ray_hit(pt, hexagon), nm)          # crossing, MSS
        q = pt * nd
        assert np.isclose(q[0]**2 - q[0] * q[1] + q[1]**2, 1.0)   # on the DE
        for p_, (xs, ys) in zip((pt * nm, q), hits):
            check(p_[0], ".3f", xs); check(p_[1], ".3f", ys)
        found[name] = (pt, nm, nd, check(nm, ".2f", quoted[0]),
                       check(nd, ".2f", quoted[1]))

    fig, ax = plt.subplots(figsize=(7.2, 7.2))
    open_axes(ax, -1.3, 1.3, -1.3, 1.3, r"$\sigma_A/S_y$", r"$\sigma_B/S_y$",
              x_beyond=True)
    g = 0.045                                      # corner to its value
    tick(ax, 1, 0, num(1, "d"), "x", 0.025, "left", "top", (g, -g))
    tick(ax, -1, 0, num(-1, "d"), "x", 0.025, "right", "bottom", (-g, g))
    tick(ax, 0, 1, num(1, "d"), "y", 0.025, "right", "bottom", (-g, g))
    tick(ax, 0, -1, num(-1, "d"), "y", 0.025, "left", "top", (g, -g))
    hx, hy = zip(*hexagon)
    ax.plot(hx, hy, color=INK, lw=1.9, zorder=3)
    ax.plot(ea, eb, color=INK, lw=1.9, ls=(0, (6, 3)), zorder=3)
    for name, (pt, nm, nd, tm, td) in found.items():
        end = pt * nd
        ax.plot([0, end[0]], [0, end[1]], color=DIM, lw=1.0, zorder=2)
        ax.plot(*pt, "o", color=REACT, ms=7, zorder=5)
        ax.plot(*(pt * nm), "o", color=REACT, ms=5, zorder=5)
        ax.plot(*end, "o", color=REACT, ms=5, zorder=5)
    pr, nm, nd, tm, td = found["receiver"]
    ax.text(pr[0] + 0.05, pr[1] - 0.04, "receiver", ha="left", va="top",
            color=INK)
    note(ax, pr * nm, (0.84, 0.80), f"n = {tm}", ha="right", va="bottom")
    note(ax, pr * nd, (1.21, 0.62), f"n = {td}", ha="left", va="bottom")
    pb, nm, nd, tm, td = found["torsion bar"]
    # name and hexagon value in the triangle between the load line, the
    # sigma_A axis and the hexagon; the ellipse's value outside it
    ax.text(0.215, -0.10, "torsion bar", ha="left", va="center", color=INK)
    note(ax, pb * nm, (0.50, -0.275), f"n = {tm}", ha="center", va="bottom")
    note(ax, pb * nd, (0.76, -0.62), f"n = {td}", ha="left", va="top")
    note(ax, (-0.56, 0.44), (-0.36, 0.20), "MSS", color=INK, ha="left",
         va="top")
    note(ax, (-0.66, 0.4906), (-0.90, 0.80), "DE", color=INK, ha="right",
         va="bottom")
    ax.set_xlim(-1.42, 1.42)
    ax.set_ylim(-1.42, 1.42)
    fig.savefig(HERE / "l17-ex2-envelopes.png")
    plt.close(fig)
    return {k: (v[1], v[2]) for k, v in found.items()}


# ------------------------------------- L18 Example 1: brittle envelopes
def n_bcm(a, b, sut, suc):
    """Coulomb-Mohr factor of safety for in-plane principal stresses
    a >= b (MPa), the third zero."""
    if b >= 0:
        return sut / a
    if a <= 0:
        return -suc / b
    return 1.0 / (a / sut - b / suc)


def n_mm(a, b, sut, suc):
    """Modified-Mohr factor of safety, a >= b (MPa), the third zero."""
    if b >= 0:
        return sut / a
    if a <= 0:
        return -suc / b
    if b >= -a:
        return sut / a
    return 1.0 / ((suc - sut) * a / (suc * sut) - b / suc)


def brittle_boundaries(sut, suc):
    """The Coulomb-Mohr boundary, closed, and the two pieces of the
    modified-Mohr boundary where it differs (fourth and second quadrants)."""
    bcm = [(sut, 0), (sut, sut), (0, sut), (-suc, 0), (-suc, -suc), (0, -suc),
           (sut, 0)]
    mm4 = [(sut, 0), (sut, -sut), (0, -suc)]
    mm2 = [(0, sut), (-sut, sut), (-suc, 0)]
    return bcm, mm4, mm2


def brittle_plot(sut, suc, points, ax):
    """Draw both boundaries and, for each (point, labels) in `points`, its
    load line to the boundaries. Each label set is (name, name_at, name_ha,
    bcm_text, bcm_at, mm_text, mm_at), where bcm_at and mm_at are
    (x, y, ha, va). Returns the crossings and the checked factors."""
    bcm, mm4, mm2 = brittle_boundaries(sut, suc)
    lim = (-860.0, 360.0)
    open_axes(ax, *lim, *lim, r"$\sigma_A$ (MPa)", r"$\sigma_B$ (MPa)",
              x_beyond=True)
    g = 13.0                                       # corner to its value
    tick(ax, sut, 0, num(sut, ".0f"), "x", 10, "left", "top", (g, -g))
    tick(ax, -suc, 0, num(-suc, ".0f"), "x", 10, "right", "top", (-g, -g))
    tick(ax, 0, sut, num(sut, ".0f"), "y", 10, "right", "bottom", (-g, g))
    tick(ax, 0, -suc, num(-suc, ".0f"), "y", 10, "right", "top", (-g, -g))
    x, y = zip(*bcm)
    ax.plot(x, y, color=INK, lw=1.9, zorder=3)
    for piece in (mm4, mm2):
        x, y = zip(*piece)
        ax.plot(x, y, color=INK, lw=1.9, ls=(0, (6, 3)), zorder=3)
    out = []
    for (a, b), (name, name_at, name_ha, bt, b_at, mt, m_at) in points:
        nb, nm = n_bcm(a, b, sut, suc), n_mm(a, b, sut, suc)
        pt = np.array([a, b])
        assert np.isclose(ray_hit(pt, bcm), nb)              # crossings agree
        assert np.isclose(ray_hit(pt, mm4), nm)
        bt_, mt_ = check(nb, ".2f", bt), check(nm, ".2f", mt)
        ax.plot([0, a * nm], [0, b * nm], color=DIM, lw=1.0, zorder=2)
        ax.plot(a, b, "o", color=REACT, ms=7, zorder=5)
        ax.plot(a * nb, b * nb, "o", color=REACT, ms=5, zorder=5)
        ax.plot(a * nm, b * nm, "o", color=REACT, ms=5, zorder=5)
        ax.text(*name_at, name, ha=name_ha, va="center", color=INK)
        note(ax, pt * nb, b_at[:2], f"n = {bt_}", ha=b_at[2], va=b_at[3])
        note(ax, pt * nm, m_at[:2], f"n = {mt_}", ha=m_at[2], va=m_at[3])
        out.append((pt * nb, pt * nm, nb, nm))
    ax.text(-150, sut + 22, "MM", ha="center", va="bottom", color=INK)
    ax.text(-400, 62, "BCM", ha="center", va="center", color=INK)
    ax.set_xlim(lim[0] - 20, lim[1] + 10)
    ax.set_ylim(lim[0] - 10, lim[1] + 20)
    return out


def coupling_envelopes():
    sut, suc = 214.0, 752.0                        # class 30 gray iron, MPa
    T, do, di = 1.5e6, 60.0, 40.0                  # N mm, mm, mm
    J = np.pi * (do**4 - di**4) / 32
    tau = T * (do / 2) / J
    check(tau, ".1f", "44.1")
    fig, ax = plt.subplots(figsize=(7.2, 7.2))
    (bcm_pt, mm_pt, nb, nm), = brittle_plot(sut, suc, [
        ((tau, -tau), ("hub", (tau + 22, -tau + 8), "left",
                       "3.78", (118, -262, "right", "top"),
                       "4.86", (236, -196, "left", "center")))], ax)
    check(bcm_pt[0], ".1f", "166.6"); check(bcm_pt[1], ".1f", "-166.6")
    check(mm_pt[0], ".1f", "214.0"); check(mm_pt[1], ".1f", "-214.0")
    fig.savefig(HERE / "l18-ex1-envelopes.png")
    plt.close(fig)
    return tau, nb, nm, bcm_pt, mm_pt


# ------------------------------------- L18 Example 2: stress across the throat
def press_section():
    F, e, b, h = 10000.0, 150.0, 40.0, 80.0        # N, mm, mm, mm
    A, I = b * h, b * h**3 / 12
    x = np.linspace(0, h, 801)                     # from the inner edge, mm
    sig = F / A + F * e * (h / 2 - x) / I
    x_na = h / 2 + (F / A) / (F * e / I)
    t0, t1 = "+" + check(sig[0], ".1f", "38.3"), check(sig[-1], ".1f", "-32.0")
    na_t = check(x_na, ".1f", "43.6")
    off_t = check(x_na - h / 2, ".1f", "3.6")
    assert np.isclose(np.trapezoid(sig, x) * b, F)  # the stresses carry F
    fig, ax = plt.subplots(figsize=(8.0, 4.6))
    ax.fill_between(x, sig, 0, where=sig >= 0, color=TENSION, lw=0,
                    interpolate=True)
    ax.fill_between(x, sig, 0, where=sig <= 0, color=FILL, lw=0,
                    interpolate=True)
    ax.plot(x, sig, color=INK, lw=1.8)
    ax.axhline(0, color=ZERO, lw=0.9)
    ax.plot([h / 2, h / 2], [-40, 44], color=DIM, lw=1.1, ls=(0, (5, 3)))
    ax.plot([x_na, x_na], [-31, 0], color=DIM, lw=1.1, ls=(0, (5, 3)))
    ax.plot([x_na], [0], "o", color=INK, ms=5, zorder=5)
    ax.text(h / 2 - 0.8, 43.5, "centroid", ha="right", va="top", color=INK)
    ax.plot([x_na, 50], [0, 11], color=DIM, lw=0.8)
    ax.text(50.4, 11.5, "neutral axis", ha="left", va="bottom", color=INK)
    ax.add_patch(FancyArrowPatch((h / 2, -27), (x_na, -27), arrowstyle="<|-|>",
                                 mutation_scale=8, lw=0.9, color=DIM,
                                 shrinkA=0, shrinkB=0))
    ax.text(h / 2 - 0.8, -27, f"{off_t} mm", ha="right", va="center",
            color=INK, fontsize=11)
    ax.plot([0, h], [sig[0], sig[-1]], "o", color=REACT, ms=6, zorder=5,
            clip_on=False)
    ax.text(1.6, sig[0], f"{t0} MPa", ha="left", va="center", color=REACT)
    ax.text(h - 1.6, sig[-1], f"{t1} MPa", ha="right", va="center",
            color=REACT)
    ax.text(15, 9, "tension", ha="center", va="center", color=INK)
    ax.text(68, -8, "compression", ha="center", va="center", color=INK)
    plain_axes(ax)
    ax.set_xlim(0, h)
    ax.set_xticks([0, 20, 40, 60, 80])
    ax.set_ylim(-42, 46)
    ax.set_yticks([-40, -20, 0, 20, 40])
    ax.set_yticklabels([num(v, "d") for v in (-40, -20, 0, 20, 40)])
    ax.set_xlabel("distance from inner edge (mm)")
    ax.set_ylabel(r"$\sigma$ (MPa)")
    fig.savefig(HERE / "l18-ex2-section.png")
    plt.close(fig)
    return sig[0], sig[-1], x_na


# ------------------------------------- L19 Example 1: tie bar, three answers
def tie_bar_factors():
    F, w, d, t, kt = 12000.0, 50.0, 20.0, 15.0, 2.2   # N, mm, mm, mm, -
    sy_steel, sut_iron = 260.0, 214.0              # MPa
    exact = F / ((w - d) * t)
    # The page carries the nominal stress to 26.67 MPa and divides by that,
    # so the bars do too. The exact 214/26.667 = 8.025 rounds either way;
    # 214/26.67 = 8.02 matches the page's written arithmetic.
    s_nom = round(exact, 2)
    check(s_nom, ".2f", "26.67")
    assert np.isclose(sut_iron / exact, 8.025)
    bars = [("steel,\nnominal stress", sy_steel / s_nom, "9.75"),
            ("gray iron,\n$K_t$ applied", sut_iron / (kt * s_nom), "3.65"),
            ("gray iron,\n$K_t$ left out", sut_iron / s_nom, "8.02")]
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    for i, (name, n, quoted) in enumerate(bars):
        text = check(n, ".2f", quoted)
        if i < 2:
            ax.bar(i, n, width=0.56, color=FILL, edgecolor=INK, lw=1.2)
        else:                                      # the upper bound, pale
            ax.bar(i, n, width=0.56, color="white", edgecolor=DIM, lw=1.2,
                   hatch="///")
        ax.text(i, n + 0.18, text, ha="center", va="bottom", color=INK)
    plain_axes(ax)
    ax.set_xticks(range(3))
    ax.set_xticklabels([b[0] for b in bars])
    ax.tick_params(axis="x", length=0)
    ax.set_xlim(-0.6, 2.6)
    ax.set_ylim(0, 11)
    ax.set_yticks([0, 2, 4, 6, 8, 10])
    ax.set_ylabel("factor of safety")
    fig.savefig(HERE / "l19-ex1-factors.png")
    plt.close(fig)
    return [b[1] for b in bars]


# ------------------------------------- L19 Example 2: winch shaft sizing
def winch_sizing():
    F, l, T, sy, nd = 1500.0, 120.0, 40000.0, 370.0, 2.5   # N, mm, N mm, MPa
    M = F * l / 4
    assert M == 45000.0
    k_de, k_mss = np.sqrt(M**2 + 0.75 * T**2), np.sqrt(M**2 + T**2)

    def n(d, k):
        return sy * np.pi * d**3 / (32 * k)

    def d_for(k):
        return (32 * nd * k / (np.pi * sy)) ** (1 / 3)
    d_de, d_mss = d_for(k_de), d_for(k_mss)
    de_t, mss_t = check(d_de, ".2f", "15.75"), check(d_mss, ".2f", "16.06")
    n16_de, n16_mss = check(n(16, k_de), ".2f", "2.62"), check(n(16, k_mss), ".2f", "2.47")
    assert n(18, k_mss) > nd > n(16, k_mss) and n(16, k_de) > nd
    d = np.linspace(14, 20, 300)
    fig, ax = plt.subplots(figsize=(8.0, 4.8))
    ax.plot(d, n(d, k_de), color=INK, lw=2.0)
    ax.plot(d, n(d, k_mss), color=INK, lw=2.0, ls=(0, (6, 3)))
    ax.axhline(nd, color=REACT, lw=1.4, ls=(0, (5, 3)))
    ax.text(19.95, nd - 0.08, r"$n_d$ = 2.5", ha="right", va="top",
            color=REACT)
    for ds, name in ((16, "16 mm"), (18, "18 mm")):
        ax.plot([ds, ds], [1.4, 5.0], color=DIM, lw=1.0, ls=(0, (4, 3)))
        ax.text(ds, 5.05, name, ha="center", va="bottom", color=INK)
    ax.text(19.6, n(19.6, k_de) + 0.12, "DE", ha="right", va="bottom",
            color=INK)
    ax.text(19.75, n(19.75, k_mss) - 0.16, "MSS", ha="left", va="top",
            color=INK)
    for p, at, text, ha, va in (((d_de, nd), (15.0, 3.05), f"{de_t} mm", "right", "bottom"),
                                ((16, n(16, k_de)), (15.55, 3.45), n16_de, "right", "bottom"),
                                ((d_mss, nd), (16.85, 2.12), f"{mss_t} mm", "left", "top"),
                                ((16, n(16, k_mss)), (16.25, 1.72), n16_mss, "left", "top")):
        ax.plot(*p, "o", color=REACT, ms=5.5, zorder=5)
        note(ax, p, at, text, ha=ha, va=va)
    plain_axes(ax)
    ax.set_xlim(14, 20)
    ax.set_ylim(1.4, 5.5)
    ax.set_xticks(range(14, 21))
    ax.set_xlabel("$d$ (mm)")
    ax.set_ylabel("factor of safety")
    fig.savefig(HERE / "l19-ex2-sizing.png")
    plt.close(fig)
    return d_de, d_mss, n(16, k_de), n(16, k_mss)


if __name__ == "__main__":
    print("receiver s1, s2, s3, R in plane, tau max =", receiver_mohr())
    print("ductile n (MSS, DE) =", ductile_envelopes())
    print("coupling tau, n BCM, n MM, crossings =", coupling_envelopes())
    print("press edge stresses, neutral axis =", press_section())
    print("tie bar n =", tie_bar_factors())
    print("winch d DE, d MSS, n at 16 mm =", winch_sizing())
