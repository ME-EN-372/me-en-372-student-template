"""Goodman diagrams, S-N lines and a sizing curve for Week 9 (matplotlib only).

Every number drawn here is computed below from the stated inputs, the same
inputs that checks/check_week09.py recomputes. No sentences are drawn into the
images: captions live in the pages.

Run:  python make_diagrams.py
"""
from math import log10, pi, sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
INK, LINE, POINT, YIELD, FILL = "#1f2933", "#1d4ed8", "#b91c1c", "#6b7280", "#dbe4f3"
plt.rcParams.update({"font.size": 12, "font.family": "DejaVu Sans",
                     "savefig.dpi": 200, "savefig.bbox": "tight",
                     "savefig.facecolor": "white"})


# ------------------------------------------------------------------ helpers
def goodman(stem, Se, Sut, Sy, points, xmax=None, ymax=None, se_labels=None):
    """points: list of (label, sigma_m, sigma_a[, (dx, dy, ha)[, Se of the point]]).
    Draws the modified Goodman line, the Langer first-cycle yield line, and a
    load line from the origin through each point to its own Goodman line. A
    point that carries its own S_e gets a second, dash-dot Goodman line, and
    se_labels then names each line."""
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    xmax = xmax or 1.05 * Sut
    ymax = ymax or 1.15 * max(Sy, Se)
    ax.fill_between([0, Sut], [Se, 0], 0, color=FILL, lw=0)
    ax.plot([0, Sut], [Se, 0], color=LINE, lw=2.2)
    ax.plot([0, Sy], [Sy, 0], color=YIELD, lw=1.4, ls="--")
    ax.text(Sut, Se * 0.08, f"  $S_{{ut}}$ = {Sut:.0f}", color=LINE, va="bottom")
    other = sorted({p[4] for p in points if len(p) > 4 and p[4] != Se})
    for se2 in other:
        ax.plot([0, Sut], [se2, 0], color=LINE, lw=1.4, ls="-.")
    names = se_labels or {}
    label = " $S_e$ = " + "\n and ".join(f"{v:.0f}{names.get(v, '')}"
                                          for v in [Se] + other)
    ax.text(0, max([Se] + other), label, color=LINE, va="bottom", ha="left")
    ax.text(Sy * 0.52, Sy * 0.52, f"  $S_y$ = {Sy:.0f}", color=YIELD,
            va="bottom", ha="left")
    for label, sm, sa, *rest in points:
        dx, dy, ha = rest[0] if rest else (8, -4, "left")
        se_pt = rest[1] if len(rest) > 1 else Se
        n = 1 / (sa / se_pt + sm / Sut)
        ax.plot([0, n * sm], [0, n * sa], color=POINT, lw=1.0, ls=":")
        ax.plot([sm], [sa], "o", color=POINT, ms=7)
        ax.plot([n * sm], [n * sa], "o", mfc="white", mec=POINT, ms=7)
        ax.annotate(label, (sm, sa), xytext=(dx, dy), textcoords="offset points",
                    color=POINT, va="top", ha=ha)
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel(r"midrange von Mises stress $\sigma'_m$ (MPa)")
    ax.set_ylabel(r"alternating $\sigma'_a$ (MPa)")
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(HERE / f"{stem}.png")
    plt.close(fig)


def sn_line(stem, Sut, Se, f, levels, nmin=1e3, nmax=1e7):
    """levels: list of (label, sigma) in MPa. Plots the S-N line and marks
    each stress level at its life, or on the endurance limit if below it."""
    a = (f * Sut) ** 2 / Se
    b = -log10(f * Sut / Se) / 3
    lo = min([Se] + [s for _, s in levels]) * 0.8
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    N = np.logspace(3, 6, 50)
    ax.plot(N, a * N ** b, color=LINE, lw=2.2)
    ax.plot([1e6, nmax], [Se, Se], color=LINE, lw=2.2)
    ax.text(1.3e6, Se * 1.04, f"$S_e$ = {Se:.0f}", color=LINE, va="bottom")
    ax.text(1.1e3, f * Sut * 1.03, f"$f\\,S_{{ut}}$ = {f * Sut:.0f}",
            color=LINE, va="bottom")
    for label, s in levels:
        if s > Se:
            Ni = (s / a) ** (1 / b)
            ax.plot([nmin, Ni], [s, s], color=POINT, lw=0.9, ls=":")
            ax.plot([Ni, Ni], [lo, s], color=POINT, lw=0.9, ls=":")
            ax.plot([Ni], [s], "o", color=POINT, ms=7)
            ax.annotate(label, (Ni, s), xytext=(8, 4), textcoords="offset points",
                        color=POINT)
        else:
            ax.plot([nmin, nmax], [s, s], color=YIELD, lw=0.9, ls=":")
            ax.annotate(label, (2e6, s), xytext=(0, -4), textcoords="offset points",
                        color=YIELD, va="top")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(nmin, nmax)
    ax.set_ylim(lo, f * Sut * 1.25)
    ax.set_yticks([v for v in (50, 100, 150, 200, 300, 400, 500, 600)
                   if lo < v < f * Sut * 1.25])
    ax.get_yaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
    ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_xlabel("cycles to failure $N$")
    ax.set_ylabel(r"fully reversed stress $\sigma_{ar}$ (MPa)")
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(HERE / f"{stem}.png")
    plt.close(fig)


def vm_shaft(d, M, T, Kf, Kfs, Ma=None, Mm=0.0, Ta=0.0, Tm=None):
    """Return (sigma'_a, sigma'_m) in MPa for a round shaft, d in mm, N*m."""
    Ma = M if Ma is None else Ma
    Tm = T if Tm is None else Tm
    c = 32e3 / (pi * d ** 3)
    t = 16e3 / (pi * d ** 3)
    sa = sqrt((Kf * c * Ma) ** 2 + 3 * (Kfs * t * Ta) ** 2)
    sm = sqrt((Kf * c * Mm) ** 2 + 3 * (Kfs * t * Tm) ** 2)
    return sa, sm


# ------------------------------------------------------------------ figures
def main():
    # L23 Example 1: mixer pinion shaft, d = 25 mm, M = 120 N*m rotating
    # bending, T = 180 N*m steady, Kf = 1.65, Kfs = 1.35, 1050 CD machined.
    Se1 = 0.7359 * 0.8806 * 345   # see the check script for each factor
    sa, sm = vm_shaft(25, 120, 180, 1.65, 1.35)
    goodman("l23-ex1-goodman", Se1, 690, 580, [("fillet", sm, sa)],
            xmax=720, ymax=640)

    # L24 Example 1: reducer shaft, d = 30 mm, two features, 1045 CD machined.
    Se2 = 0.7506 * 0.8636 * 315
    s1 = vm_shaft(30, 150, 120, 1.523, 1.296)
    s2 = vm_shaft(30, 120, 120, 2.14, 3.0)
    goodman("l24-ex1-goodman", Se2, 630, 530,
            [("shoulder", s1[1], s1[0], (-8, 4, "right")),
             ("keyseat", s2[1], s2[0], (8, -6, "left"))],
            xmax=660, ymax=600)

    # L25 Example 1: crane trolley axle, Sut = 600, Se = 200, f = 0.868.
    sn_line("l25-ex1-sn", 600, 200, 0.868,
            [("full load", 350), ("half load", 260), ("empty hook", 180)])

    # L25 Example 2: tractor lower link, Sut = 570, Se = 110, f from Sut.
    Sut, Se = 570, 110
    s_kpsi = Sut / 6.89476
    f = 1.06 - 2.8e-3 * s_kpsi + 6.9e-6 * s_kpsi ** 2
    levels = []
    for label, smax, smin in (("rock strikes", 280, -20),
                              ("headland drops", 220, -60),
                              ("steady draft", 130, 30)):
        s_a, s_m = (smax - smin) / 2, (smax + smin) / 2
        levels.append((label, s_a / (1 - s_m / Sut)))
    sn_line("l25-ex2-sn", Sut, Se, f, levels)

    # Homework 8 key, P1: breaker bar, d = 16 mm, 0 to 350 N at 300 mm and
    # 150 mm, Kf = 1.7, Kfs = 1.5, Se = 243 given (non-rotating k_b), 1045 CD.
    M, T = 350 * 0.150, 350 * 0.300
    sa, sm = vm_shaft(16, None, None, 1.7, 1.5, Ma=M / 2, Mm=M / 2,
                      Ta=T / 2, Tm=T / 2)
    goodman("key-p1-goodman", 243, 630, 530, [("shoulder", sm, sa, (8, 14, "left"))],
            xmax=660, ymax=600)

    # P2: pump shaft. Shoulder on 20 mm, M = 1.8 kN x 25 mm, Se = 213 given;
    # groove on 24 mm, M = 0.75 kN x 40 mm, Se = 209 given; T = 55 steady.
    s1 = vm_shaft(20, 1.8 * 25, 55, 1 + 0.80 * 0.63, 1 + 0.84 * 0.34)
    s2 = vm_shaft(24, 0.75 * 40, 55, 5.0, 3.0)
    goodman("key-p2-goodman", 213, 630, 530,
            [("shoulder", s1[1], s1[0], (-8, 4, "right"), 213),
             ("groove", s2[1], s2[0], (8, -6, "left"), 209)],
            xmax=660, ymax=600,
            se_labels={213: " (shoulder)", 209: " (groove)"})

    # P3: compressor crankshaft at the pulley-end shoulder fillet. M_a = 2.2 kN
    # x 40 mm, M_m = 0, T between 25 and 115 N*m (T_m = 70, T_a = 45),
    # Kf = 1.55, Kfs = 1.30, 1050 CD machined, k_e = 0.814 (99 percent), n = 1.5.
    ka, ke = 3.04 * 690 ** -0.217, 1 - 0.08 * 2.326
    Ma3, Tm3, Ta3 = 2.2 * 40, 70, 45

    def n_at(x):
        a_, m_ = vm_shaft(x, None, None, 1.55, 1.30, Ma=Ma3, Mm=0, Ta=Ta3, Tm=Tm3)
        return 1 / (a_ / (ka * (x / 7.62) ** -0.107 * ke * 345) + m_ / 690)

    d = np.linspace(20, 32, 200)
    n = np.array([n_at(x) for x in d])
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    ax.plot(d, n, color=LINE, lw=2.2)
    ax.axhline(1.5, color=YIELD, lw=1.2, ls="--")
    for ds in (22, 25, 28, 30, 32):
        ns = n_at(ds)
        ax.plot([ds], [ns], "o", color=POINT, ms=6)
        ax.annotate(f"{ns:.2f}", (ds, ns), xytext=(-6, 8),
                    textcoords="offset points", color=POINT, ha="right")
    ax.text(20.2, 1.53, "$n_d$ = 1.5", color=YIELD, va="bottom")
    ax.set_xlabel("shaft diameter at the fillet $d$ (mm)")
    ax.set_ylabel("fatigue factor of safety $n_f$")
    ax.set_xticks([20, 22, 25, 28, 30, 32])
    ax.set_xlim(19.5, 32.5)
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(HERE / "key-p3-sizing.png")
    plt.close(fig)

    # P4: BMX race axle, Sut = 630, Se = 220, f = 0.862. Each event's
    # equivalent fully reversed stress from its sigma_min and sigma_max.
    levels = []
    for label, smin, smax in (("landings", 60, 470), ("rhythm section", 40, 380),
                              ("pedaling", 50, 170)):
        s_a, s_m = (smax - smin) / 2, (smax + smin) / 2
        levels.append((label, s_a / (1 - s_m / 630)))
    sn_line("key-p4-sn", 630, 220, 0.862, levels)


if __name__ == "__main__":
    main()
    print("wrote the Week 9 diagrams")
