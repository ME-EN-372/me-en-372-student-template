"""Diagrams for Week 10: reliability curves, Goodman diagrams and stresses
through the wall of pressurized cylinders.

Every number drawn here is computed from the givens stated on the pages,
with the same formulas the pages use. Labels are symbols and values only; no
sentences are drawn into the images.

Run:  python make_diagrams.py
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

HERE = Path(__file__).resolve().parent
INK, BLUE, AMBER, VIOLET, GREEN, GRAY = ("#1f2933", "#166487", "#b84f32",
                                         "#7252a6", "#24784c", "#8a8f98")
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans",
                     "axes.spines.top": False, "axes.spines.right": False})


def save(fig, stem):
    fig.savefig(HERE / f"{stem}.png", dpi=200, bbox_inches="tight",
                facecolor="white")
    plt.close(fig)
    print("wrote", stem)


def lame(r, ri, ro, pi, po):
    """Tangential and radial stress at radius r (Shigley Section 3-14)."""
    k = ri**2 * ro**2 * (po - pi) / r**2
    st = (pi * ri**2 - po * ro**2 - k) / (ro**2 - ri**2)
    sr = (pi * ri**2 - po * ro**2 + k) / (ro**2 - ri**2)
    return st, sr


# ----------------------------------------------------------------- reliability
def interference(stem, mu_s, sd_s, mu_S, sd_S, xlim, mlim):
    """Left: stress and strength densities. Right: the margin m = S - sigma,
    with the failures (m < 0) shaded."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.4))
    x = np.linspace(*xlim, 800)
    a.plot(x, norm.pdf(x, mu_s, sd_s), color=AMBER, lw=2)
    a.plot(x, norm.pdf(x, mu_S, sd_S), color=BLUE, lw=2)
    a.fill_between(x, np.minimum(norm.pdf(x, mu_s, sd_s), norm.pdf(x, mu_S, sd_S)),
                   color=GRAY, alpha=0.35)
    a.text(mu_s, norm.pdf(mu_s, mu_s, sd_s) * 1.04, f"stress $\\sigma$\n$\\mu_\\sigma$ = {mu_s:g} MPa",
           ha="center", va="bottom", color=AMBER)
    a.text(mu_S, norm.pdf(mu_S, mu_S, sd_S) * 1.04, f"strength $S$\n$\\mu_S$ = {mu_S:g} MPa",
           ha="center", va="bottom", color=BLUE)
    a.set_ylim(0, norm.pdf(mu_S, mu_S, sd_S) * 1.45 if sd_S < sd_s else norm.pdf(mu_s, mu_s, sd_s) * 1.45)
    a.set_xlabel("stress or strength, MPa")
    a.set_yticks([])
    mu_m, sd_m = mu_S - mu_s, math.hypot(sd_S, sd_s)
    m = np.linspace(*mlim, 800)
    b.plot(m, norm.pdf(m, mu_m, sd_m), color=VIOLET, lw=2)
    mm = m[m <= 0]
    b.fill_between(mm, norm.pdf(mm, mu_m, sd_m), color=AMBER, alpha=0.8)
    b.axvline(0, color=INK, lw=0.9)
    z = -mu_m / sd_m
    b.annotate(f"$z$ = {z:.2f}", xy=(0, norm.pdf(0, mu_m, sd_m)), xytext=(mlim[0] * 0.9, norm.pdf(mu_m, mu_m, sd_m) * 0.55),
               arrowprops=dict(arrowstyle="-", color=INK, lw=0.8), color=INK)
    b.text(mu_m, norm.pdf(mu_m, mu_m, sd_m) * 1.04,
           f"margin $m = S - \\sigma$\n$\\mu_m$ = {mu_m:g}, $\\hat\\sigma_m$ = {sd_m:.1f} MPa",
           ha="center", va="bottom", color=VIOLET)
    b.set_ylim(0, norm.pdf(mu_m, mu_m, sd_m) * 1.45)
    b.set_xlabel("margin $m$, MPa")
    b.set_yticks([])
    fig.tight_layout()
    save(fig, stem)


def goodman(stem, Se, Se_r, r_label, Sut, Sy, sm, sa):
    """Modified Goodman lines at 50 percent and at a higher reliability, the
    Langer yield line, and the load line through the operating point."""
    fig, ax = plt.subplots(figsize=(6.8, 4.4))
    ax.plot([0, Sut], [Se, 0], color=BLUE, lw=2,
            label=f"Goodman, 50%: $S_e$ = {Se:g} MPa")
    ax.plot([0, Sut], [Se_r, 0], color=AMBER, lw=2, ls="--",
            label=f"Goodman, {r_label}: $k_e S_e$ = {Se_r:.1f} MPa")
    ax.plot([0, Sy], [Sy, 0], color=GRAY, lw=1.2, ls=":",
            label=f"first-cycle yield: $S_y$ = {Sy:g} MPa")
    slope = sa / sm
    for S, col in ((Se, BLUE), (Se_r, AMBER)):
        m_ = 1 / (slope / S + 1 / Sut)
        ax.plot([m_], [slope * m_], "o", color=col, ms=5)
    xl = 1 / (slope / Se + 1 / Sut) * 1.15
    ax.plot([0, xl], [0, slope * xl], color=INK, lw=1, label="load line")
    ax.plot([sm], [sa], "o", color=INK, ms=6)
    ax.annotate(f"($\\sigma_m$, $\\sigma_a$) = ({sm:.1f}, {sa:.1f}) MPa",
                xy=(sm, sa), xytext=(sm + 0.10 * Sut, 0.3 * sa),
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.8), fontsize=10)
    ax.annotate(f"$S_{{ut}}$ = {Sut:g}", xy=(Sut, 0), xytext=(0.93 * Sut, 0.22 * Se),
                ha="center", color=INK, fontsize=10,
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
    ax.legend(fontsize=9, loc="upper right", frameon=False)
    ax.set_xlim(0, Sut * 1.03)
    ax.set_ylim(0, max(Se, Sy) * 1.1)
    ax.set_xlabel("midrange stress $\\sigma_m$, MPa")
    ax.set_ylabel("alternating stress $\\sigma_a$, MPa")
    fig.tight_layout()
    save(fig, stem)


# ----------------------------------------------------------------- cylinders
def wall_plot(ax, ri, ro, pi, po, sl=None, thin=None):
    r = np.linspace(ri, ro, 200)
    st, sr = lame(r, ri, ro, pi, po)
    ax.plot(r, st, color=BLUE, lw=2, label="$\\sigma_t$, Lamé")
    ax.plot(r, sr, color=AMBER, lw=2, label="$\\sigma_r$, Lamé")
    if sl is not None:
        ax.plot([ri, ro], [sl, sl], color=GREEN, lw=1.6, label="$\\sigma_l$, closed ends")
    if thin:
        for val, lab, ls in thin:
            ax.plot([ri, ro], [val, val], color=GRAY, lw=1.4, ls=ls, label=lab)
    ax.axhline(0, color=INK, lw=0.6)
    for x, (t_, r_) in ((ri, lame(ri, ri, ro, pi, po)), (ro, lame(ro, ri, ro, pi, po))):
        ax.annotate(f"{t_:.1f}", (x, t_), textcoords="offset points",
                    xytext=(6 if x == ri else -6, 4), ha="left" if x == ri else "right",
                    color=BLUE, fontsize=10)
        ax.annotate(f"{r_:.1f}", (x, r_), textcoords="offset points",
                    xytext=(6 if x == ri else -6, -12), ha="left" if x == ri else "right",
                    color=AMBER, fontsize=10)
    ax.set_xlabel("radius $r$, mm")
    ax.set_ylabel("stress, MPa")
    ax.set_xlim(ri, ro)


def l27_thin_thick():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    wall_plot(ax, 25, 35, 20, 0, thin=[(50.0, "thin wall, $p r_i/t$", "--"),
                                       (60.0, "thin wall, mean radius", ":")])
    ax.legend(fontsize=9, loc="center right", bbox_to_anchor=(1.0, 0.45), frameon=False)
    fig.tight_layout()
    save(fig, "l27-ex2-thin-thick")


def l28_boom():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    wall_plot(ax, 40, 60, 30, 0, sl=30 * 40**2 / (60**2 - 40**2))
    ax.legend(fontsize=9, loc="upper right", frameon=False)
    fig.tight_layout()
    save(fig, "l28-ex1-boom-stresses")


def l28_housing():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    wall_plot(ax, 60, 75, 0, 20, sl=-20 * 75**2 / (75**2 - 60**2))
    ax.legend(fontsize=9, loc="lower right", bbox_to_anchor=(1.0, 0.24), frameon=False)
    fig.tight_layout()
    save(fig, "l28-ex2-housing-stresses")


def key_p3_rail():
    ri, ro, p, Sy, nreq = 5.0, 13.0, 200.0, 860.0, 2.5
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 3.8))
    wall_plot(a, ri, ro, p, 0, sl=p * ri**2 / (ro**2 - ri**2))
    a.legend(fontsize=9, loc="upper right", frameon=False)
    k = np.linspace(1.2, 8, 300)
    n = []
    for kk in k:
        o = kk * ri
        st, sr = lame(ri, ri, o, p, 0)
        sl = p * ri**2 / (o**2 - ri**2)
        vm = math.sqrt(((st - sl)**2 + (sl - sr)**2 + (sr - st)**2) / 2)
        n.append(Sy / vm)
    b.plot(k, n, color=VIOLET, lw=2)
    b.axhline(nreq, color=AMBER, lw=1.4, ls="--")
    b.axhline(Sy / (math.sqrt(3) * p), color=GRAY, lw=1.2, ls=":")
    b.plot([ro / ri], [Sy / 406.55], "o", color=INK)
    b.text(ro / ri + 0.15, Sy / 406.55 - 0.08, "this rail, $n$ = 2.12", fontsize=10, va="top")
    b.text(7.9, nreq + 0.015, "required, 2.5", color=AMBER, ha="right", va="bottom", fontsize=10)
    b.text(1.1, Sy / (math.sqrt(3) * p) - 0.015, "limit, $S_y/(\\sqrt{3}\\,p)$ = 2.48",
           color=GRAY, ha="left", va="top", fontsize=10)
    b.set_xlabel("$r_o/r_i$")
    b.set_ylabel("factor of safety at the bore, $n$")
    b.set_ylim(1.2, 2.7)
    fig.tight_layout()
    save(fig, "key-p3-rail")


def key_p2_element():
    fig, ax = plt.subplots(figsize=(4.2, 3.4))
    ax.add_patch(plt.Rectangle((-1, -1), 2, 2, fill=False, lw=1.8, color=INK))
    for sgn in (-1, 1):
        ax.annotate("", xy=(sgn * 2.1, 0), xytext=(sgn * 1.05, 0),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2.2))
        ax.annotate("", xy=(0, sgn * 1.75), xytext=(0, sgn * 1.05),
                    arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.8))
    ax.text(2.15, 0.15, "$\\sigma_t$ = 157.5 MPa", color=BLUE, va="bottom", ha="left")
    ax.text(0.12, 1.8, "$\\sigma_l$ = 78.1 MPa", color=GREEN, va="bottom")
    ax.text(0, -0.05, "wall\nelement", ha="center", va="center", color=GRAY, fontsize=9)
    ax.annotate("", xy=(-2.4, -1.7), xytext=(-2.4, -0.7),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1))
    ax.text(-2.3, -0.75, "axis", fontsize=9, color=INK, va="top")
    ax.set_xlim(-2.7, 4.6); ax.set_ylim(-2.0, 2.3)
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, "key-p2-element")


def deck_copies():
    """Copy the figures the presentations use into docs/assets/figures/,
    under the deck's names. The CAD render comes from make_cad_figures.py."""
    import shutil
    assets = HERE.parents[2] / "assets" / "figures"
    for src, dst in [("l26-ex2-sign-arm", "l26-deck-sign-arm"),
                     ("l26-ex2-goodman", "l26-deck-sign-goodman")]:
        shutil.copyfile(HERE / f"{src}.png", assets / f"{dst}.png")
        print("copied", dst)


if __name__ == "__main__":
    interference("l26-ex1-interference", 120, 18, 200, 12, (40, 260), (-40, 180))
    goodman("l26-ex2-goodman", 164, 0.753 * 164, "99.9%", 470, 390, 63.97, 38.38)
    l27_thin_thick()
    l28_boom()
    l28_housing()
    interference("key-p1-interference", 165, 37.5, 290, 15, (20, 360), (-60, 300))
    goodman("key-p4-goodman", 200, 0.753 * 200, "99.9%", 630, 530, 149.61, 99.74)
    key_p3_rail()
    key_p2_element()
    deck_copies()
