"""S-N lines, Goodman diagrams, a Marin-factor bar chart and a free-body
diagram for Week 8 (matplotlib only).

Every number drawn here is computed below from the inputs stated on the
pages, the same inputs that checks/check_week08.py recomputes. Labels are
short values and symbols; no sentences are drawn into the images, and the
captions live in the pages. Colors: ink for structure (axes, failure lines),
blue and red for the operating points, each labeled directly.

Run:  python make_diagrams.py
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon

HERE = Path(__file__).resolve().parent
INK, BLUE, RED, GRID = "#1f2933", "#1d4ed8", "#b91c1c", "#d5d9e0"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans",
                     "savefig.dpi": 200, "savefig.bbox": "tight",
                     "savefig.facecolor": "white",
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK})


def f_frac(sut_mpa):
    """Fatigue strength fraction from Shigley's curve fit (S_ut in kpsi)."""
    s = sut_mpa / 6.894757
    return 1.06 - 2.8e-3 * s + 6.9e-6 * s * s


def sn_line(sut, se, f):
    a = (f * sut) ** 2 / se
    b = -math.log10(f * sut / se) / 3
    return a, b


def g(v):
    """Value label: one decimal, trailing zero dropped."""
    return f"{v:.1f}".rstrip("0").rstrip(".")


def sci(n):
    """Cycle count as a times ten to the k, three significant figures."""
    k = int(math.floor(math.log10(n)))
    return rf"${n / 10 ** k:.2f} \times 10^{{{k}}}$"


def plain_log_ticks(ax, ticks):
    ax.yaxis.set_major_locator(matplotlib.ticker.FixedLocator(ticks))
    ax.yaxis.set_major_formatter(matplotlib.ticker.FixedFormatter([str(t) for t in ticks]))
    ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())


def recessive(ax):
    ax.grid(True, which="major", color=GRID, lw=0.6)
    ax.grid(True, which="minor", color=GRID, lw=0.3, alpha=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def sn_figure(stem, sut, se, f, points, dashed=(), ticks=(50, 100, 200, 300, 500)):
    """points: (N, stress, label, color); dashed: (stress, label, color) for
    amplitudes below S_e (infinite life)."""
    a, b = sn_line(sut, se, f)
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    n1 = np.logspace(3, 6, 50)
    ax.plot(n1, a * n1 ** b, color=INK, lw=1.8)
    ax.plot([1e6, 1e8], [se, se], color=INK, lw=1.8)
    ax.plot([1e3], [f * sut], "o", color=INK, ms=5)
    ax.plot([1e6], [se], "o", color=INK, ms=5)
    ax.annotate(f"$fS_{{ut}}$ = {f * sut:.0f} MPa", (1e3, f * sut), xytext=(8, 6),
                textcoords="offset points", color=INK)
    ax.annotate(f"$S_e$ = {se:.0f} MPa", (1e7, se), xytext=(0, 6),
                textcoords="offset points", color=INK, ha="center")
    for n, s, lab, c in points:
        ax.plot([1e3, n], [s, s], color=c, lw=1.0, ls=":")
        ax.plot([n, n], [s, 0.5 * se], color=c, lw=1.0, ls=":")
        ax.plot([n], [s], "o", color=c, ms=8, mec="white", mew=1.5, zorder=5)
        ax.annotate(lab, (n, s), xytext=(-10, -6), textcoords="offset points",
                    color=INK, ha="right", va="top")
    for s, lab, c in dashed:
        ax.plot([1e3, 1e8], [s, s], color=c, lw=1.4, ls="--")
        ax.annotate(lab, (1e7, s), xytext=(0, 6), textcoords="offset points",
                    color=INK, ha="center")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1e3, 1e8)
    ax.set_ylim(0.5 * min([se] + [p[0] for p in dashed]), 1.35 * f * sut)
    plain_log_ticks(ax, ticks)
    ax.set_xlabel("Cycles to failure, $N$")
    ax.set_ylabel("Stress amplitude (MPa)")
    recessive(ax)
    fig.savefig(HERE / f"{stem}.png")
    plt.close(fig)
    print("wrote", stem)


def goodman_figure(stem, se, sut, sy, pts, fixed_mean=None):
    """pts: (sigma_m, sigma_a, label, color); draws the Goodman and Langer
    lines and a load line from the origin through each point to the Goodman
    line. fixed_mean draws a vertical load line at the first point's mean."""
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    top = 1.25 * se
    ax.plot([0, sut], [se, 0], color=INK, lw=1.8)
    ax.plot([0, sy], [sy, 0], color=INK, lw=1.2, ls="--")
    ax.annotate("Goodman", (0.18 * sut, 0.82 * se), xytext=(0.25 * sut, 1.12 * se),
                color=INK, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
    ya = 0.62 * top
    ax.annotate("Langer", (sy - ya, ya), xytext=(8, 0),
                textcoords="offset points", color=INK)
    ax.annotate(f"$S_e$ = {g(se)}", (0, se), xytext=(6, 4),
                textcoords="offset points", color=INK)
    ax.annotate(f"$S_{{ut}}$ = {g(sut)}", (sut, 0), xytext=(0.9 * sut, 0.32 * se),
                color=INK, ha="center",
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
    for sm, sa, lab, c in pts:
        nf = 1 / (sa / se + sm / sut)
        ax.plot([0, nf * sm], [0, nf * sa], color=c, lw=1.2, ls=":")
        ax.plot([nf * sm], [nf * sa], "s", color=c, ms=6, mfc="white", mew=1.5)
        ax.plot([sm], [sa], "o", color=c, ms=9, mec="white", mew=1.5, zorder=5)
        ax.annotate(lab, (sm, sa), xytext=(10, -14), textcoords="offset points",
                    color=INK)
    if fixed_mean is not None:
        sm = pts[0][0]
        sa_allow = se * (1 - sm / sut)
        ax.plot([sm, sm], [pts[0][1], sa_allow], color=RED, lw=1.4, ls="--")
        ax.plot([sm], [sa_allow], "s", color=RED, ms=6, mfc="white", mew=1.5)
        ax.annotate(fixed_mean, (sm, sa_allow), xytext=(8, 4),
                    textcoords="offset points", color=INK)
    ax.set_xlim(0, sut * 1.05)
    ax.set_ylim(0, top)
    ax.set_xlabel(r"Midrange stress $\sigma_m$ (MPa)")
    ax.set_ylabel(r"Alternating stress $\sigma_a$ (MPa)")
    recessive(ax)
    fig.savefig(HERE / f"{stem}.png")
    plt.close(fig)
    print("wrote", stem)


# ------------------------------------------------------------- L20 Example 1
E, eps = 207000.0, 300e-6
sa1 = E * eps
sa3 = 3 * sa1
a, b = sn_line(380, 146, 0.9)
N3 = (sa3 / a) ** (1 / b)
sn_figure("l20-ex1-sn", 380, 146, 0.9,
          [(N3, sa3, f"{sa3:.1f} MPa\n" + sci(N3) + " cycles", RED)],
          dashed=[(sa1, f"{sa1:.1f} MPa", BLUE)],
          ticks=(50, 100, 200, 300))

# ------------------------------------------------------------- L20 Example 2
M = 3.0e3 * 60                                   # N mm
sa = 32 * M / (math.pi * 20 ** 3)
a, b = sn_line(590, 203, 0.871)
N = (round(sa, 1) / round(a)) ** (1 / b)
sn_figure("l20-ex2-sn", 590, 203, 0.871,
          [(N, sa, f"{sa:.1f} MPa\n" + sci(N) + " rev", RED)],
          dashed=[(32 * 1.8e3 * 60 / (math.pi * 20 ** 3), "137.5 MPa", BLUE)])

# ------------------------------------------------------------- L21 Example 1
sut = 500
ka = 38.6 * sut ** -0.650
kb = 1.51 * 60 ** -0.157
ke = 0.814
se0 = 0.5 * sut
steps = [("$S_e'$", se0), (r"$\times k_a$", se0 * ka),
         (r"$\times k_b$", se0 * ka * kb), (r"$\times k_e$", se0 * ka * kb * ke)]
fig, ax = plt.subplots(figsize=(6.0, 3.4))
xs = np.arange(len(steps))
vals = [v for _l, v in steps]
ax.bar(xs, vals, width=0.55, color=[INK, BLUE, BLUE, RED], edgecolor="white", lw=2)
for x, v in zip(xs, vals):
    ax.annotate(f"{v:.3g}", (x, v), xytext=(0, 4),
                textcoords="offset points", ha="center", color=INK)
ax.set_xticks(xs, [l for l, _v in steps])
ax.set_ylabel("Endurance limit (MPa)")
ax.set_ylim(0, 290)
ax.grid(True, axis="y", color=GRID, lw=0.6)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.savefig(HERE / "l21-ex1-marin.png")
plt.close(fig)
print("wrote l21-ex1-marin")

# ------------------------------------------------------------- L22 Example 1
goodman_figure("l22-ex1-goodman", 330, 1400, 1250,
               [(420, 120, "(420, 120)", BLUE)],
               fixed_mean="231 MPa")

# ------------------------------------------------------------- L22 Example 2
A = math.pi * 22 ** 2 / 4
smax, smin = 48e3 / A, 20e3 / A
sm, sa = (smax + smin) / 2, (smax - smin) / 2
Se = 38.6 * 800 ** -0.650 * 0.85 * 0.814 * 400
goodman_figure("l22-ex2-goodman", Se, 800, 620,
               [(sm, sa, f"({sm:.1f}, {sa:.1f})", BLUE)])

# ------------------------------------------------------------- HW7 key P1
E, L, d = 207000.0, 60.0, 0.70
s4 = 3 * E * d * 4.0 / L ** 2
s2 = 3 * E * d * 2.0 / L ** 2
a, b = sn_line(1300, 420, 0.777)
N4 = (s4 / a) ** (1 / b)
sn_figure("key-p1-sn", 1300, 420, 0.777,
          [(N4, s4, f"$t$ = 4.0 mm: {s4:.0f} MPa\n" + sci(N4) + " cycles", RED)],
          dashed=[(s2, f"$t$ = 2.0 mm: {s2:.1f} MPa", BLUE)],
          ticks=(200, 300, 500, 1000))

# ------------------------------------------------------------- HW7 key P2
Se2 = 3.04 * 470 ** -0.217 * 0.85 * 0.897 * 235
A18 = math.pi * 18 ** 2 / 4
sa18, sm18 = 1.6 * 7e3 / A18, 1.6 * 11e3 / A18
goodman_figure("key-p2-goodman", Se2, 470, 390, [(sm18, sa18, f"({sm18:.1f}, {sa18:.1f})", BLUE)])

# ------------------------------------------------------------- HW7 key P3
Z = math.pi * 25 ** 3 / 32
s0min, s0max = 0.4e3 * 60 / Z, 2.8e3 * 60 / Z
sqa = lambda S: 0.246 - 3.08e-3 * S + 1.51e-5 * S ** 2 - 2.67e-8 * S ** 3
q = 1 / (1 + sqa(590 / 6.894757) / math.sqrt(2.5 / 25.4))
Kf = 1 + q * (1.63 - 1)
sm3, sa3_ = Kf * (s0max + s0min) / 2, Kf * (s0max - s0min) / 2
Se3 = 3.04 * 590 ** -0.217 * (0.370 * 25 / 7.62) ** -0.107 * 0.814 * 295
goodman_figure("key-p3-goodman", Se3, 590, 490,
               [(sm3, sa3_, f"({sm3:.1f}, {sa3_:.1f})", BLUE)])

# Free-body diagram of the spindle outboard of the shoulder, cut at the fillet.
fig, ax = plt.subplots(figsize=(6.0, 2.6))
ax.set_aspect("equal")
ax.axis("off")
ax.add_patch(Polygon([(0, -0.15), (2.4, -0.15), (2.4, 0.15), (0, 0.15)],
                     closed=True, fc="#dbe4f3", ec=INK, lw=1.4))
ax.plot([0, 0], [-0.32, 0.32], color=INK, lw=1.0, ls="--")
ax.add_patch(FancyArrowPatch((1.8, 1.05), (1.8, 0.17), arrowstyle="-|>",
                             color=BLUE, lw=2, mutation_scale=14))
ax.text(1.86, 0.72, "$F$ = 0.4 to 2.8 kN", color=INK, va="center")
ax.add_patch(FancyArrowPatch((0.12, -1.0), (0.12, -0.17), arrowstyle="-|>",
                             color=RED, lw=1.8, mutation_scale=13))
ax.text(0.2, -0.9, "$V$", color=INK, va="center")
ax.add_patch(FancyArrowPatch((-0.05, 0.45), (-0.05, -0.45), arrowstyle="-|>",
                             color=RED, lw=1.8, mutation_scale=13,
                             connectionstyle="arc3,rad=0.9"))
ax.text(-0.55, 0.62, "$M$ = 24 to 168 N m", color=INK, va="center", ha="right")
ax.annotate("", (0, 0.42), (1.8, 0.42),
            arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
ax.text(0.9, 0.56, "60 mm", ha="center", va="center", color=INK)
ax.plot([1.8, 1.8], [0.15, 0.45], color=INK, lw=0.8, ls=":")
ax.set_xlim(-2.6, 3.7)
ax.set_ylim(-1.1, 1.15)
fig.savefig(HERE / "key-p3-fbd.png")
plt.close(fig)
print("wrote key-p3-fbd")
