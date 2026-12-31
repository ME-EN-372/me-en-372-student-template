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
from statistics import NormalDist


class norm:
    """Normal density and distribution without scipy, which requirements.txt
    does not list."""

    @staticmethod
    def pdf(x, mu=0.0, sd=1.0):
        x = np.asarray(x, dtype=float)
        return np.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))

    @staticmethod
    def cdf(z):
        return NormalDist().cdf(z)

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


def key_p1_torques():
    """The three torque distributions of the post-hole digger: the peak in hard
    clay, the shear bolt's breaking torque and the gearbox's, with the two
    overlaps that set the two failure probabilities shaded."""
    fig, ax = plt.subplots(figsize=(8.6, 3.4))
    x = np.linspace(100, 2200, 1500)
    dists = [(600, 120, AMBER, "peak in hard clay"), (1100, 80, BLUE, "shear bolt breaks"),
             (1600, 150, VIOLET, "gearbox breaks")]
    for mu, sd, col, lab in dists:
        y = norm.pdf(x, mu, sd)
        ax.plot(x, y, color=col, lw=2)
        ax.text(mu, y.max() * 1.05, f"{lab}\n{mu} $\\pm$ {sd} N m", ha="center",
                va="bottom", color=col, fontsize=10)
    for (m1, s1, _c, _l), (m2, s2, _c2, _l2) in ((dists[0], dists[1]), (dists[1], dists[2])):
        ax.fill_between(x, np.minimum(norm.pdf(x, m1, s1), norm.pdf(x, m2, s2)),
                        color=GRAY, alpha=0.45)
    ax.set_ylim(0, norm.pdf(1100, 1100, 80) * 1.55)
    ax.set_xlim(100, 2200)
    ax.set_yticks([])
    ax.set_xlabel("torque at the shear bolt, N m")
    fig.tight_layout()
    save(fig, "key-p1-torques")


def key_p2_rings():
    """Required wall thickness against height in the water tank, and the plate
    chosen for each ring."""
    gam, D, Sy, n, H, h = 9.81e-3, 12000.0, 250.0, 2.5, 12.0, 2.5
    fig, ax = plt.subplots(figsize=(6.2, 4.4))
    y = np.linspace(0, H, 50)
    ax.plot(n * gam * (H - y) * D / (2 * Sy), y, color=AMBER, lw=2,
            label="required, $t = n\\,p\\,d_i/(2S_y)$")
    plates = [8, 6, 5, 5, 5]
    for k, t in enumerate(plates):
        y0, y1 = k * h, (k + 1) * h
        ax.plot([t, t], [y0, y1], color=BLUE, lw=3, label="plate chosen" if k == 0 else None)
        if k < 4:
            ax.plot([t, plates[k + 1]], [y1, y1], color=BLUE, lw=1.2)
        treq = n * gam * (H - y0) * D / (2 * Sy)
        ax.plot([treq], [y0], "o", color=AMBER, ms=5)
        ax.text(t + 0.25, (y0 + y1) / 2, f"ring {k + 1}: {t} mm", va="center", fontsize=10,
                color=INK)
    ax.axhline(H, color=GRAY, lw=1, ls=":")
    ax.text(0.2, H + 0.1, "water surface, 12 m", color=GRAY, fontsize=9, va="bottom")
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 13)
    ax.set_xlabel("wall thickness $t$, mm")
    ax.set_ylabel("height above the floor, m")
    ax.legend(fontsize=9, loc="upper right", frameon=False)
    fig.tight_layout()
    save(fig, "key-p2-rings")


def key_p3_sketch():
    """Sketch for the tie-rod cylinder: the barrel's cross section with the
    pressure on the bore, and a lengthwise section with the end caps pushed
    apart and held by the tie rods."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.0),
                               gridspec_kw={"width_ratios": [1.2, 1.6]})
    th = np.linspace(0, 2 * np.pi, 200)
    a.fill(np.r_[60 * np.cos(th), 50 * np.cos(th[::-1])],
           np.r_[60 * np.sin(th), 50 * np.sin(th[::-1])], color="#b9c6d6", lw=0)
    a.plot(60 * np.cos(th), 60 * np.sin(th), color=INK, lw=1.4)
    a.plot(50 * np.cos(th), 50 * np.sin(th), color=INK, lw=1.4)
    for ang in np.radians(np.arange(0, 360, 30)):
        a.annotate("", xy=(49 * np.cos(ang), 49 * np.sin(ang)),
                   xytext=(30 * np.cos(ang), 30 * np.sin(ang)),
                   arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4))
    a.text(0, 0, "$p_i$", ha="center", va="center", color=BLUE, fontsize=13)
    c45 = np.cos(np.radians(45))
    a.plot([0, 50 * c45, 66], [0, -50 * c45, -66], color=INK, lw=0.8)
    a.text(67, -68, "$r_i$ = 50 mm", fontsize=10, color=INK, ha="left", va="top")
    a.plot([0, -60 * c45, -66], [0, 60 * c45, 66], color=INK, lw=0.8)
    a.text(-67, 68, "$r_o$ = 60 mm", fontsize=10, color=INK, ha="right", va="bottom")
    a.text(0, -66, "$p_o$ = 0", ha="center", va="top", fontsize=10, color=INK)
    a.set_xlim(-130, 130); a.set_ylim(-85, 85)
    a.set_aspect("equal"); a.axis("off")
    # lengthwise section
    L, ri, ro, cap = 300.0, 50.0, 60.0, 30.0
    for sgn in (1, -1):
        b.add_patch(plt.Rectangle((0, sgn * ri if sgn > 0 else -ro), L, ro - ri,
                                  color="#b9c6d6", ec=INK, lw=1.2))
        b.plot([-cap - 12, L + cap + 12], [sgn * 72, sgn * 72], color=GRAY, lw=2.4)
    for x0 in (-cap, L):
        b.add_patch(plt.Rectangle((x0, -80), cap, 160, color="#8796ab", ec=INK, lw=1.2))
    for y in np.linspace(-40, 40, 5):
        b.annotate("", xy=(-1, y), xytext=(28, y),
                   arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.3))
        b.annotate("", xy=(L + 1, y), xytext=(L - 28, y),
                   arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.3))
    b.text(L / 2, 0, "$p_i$", ha="center", va="center", color=BLUE, fontsize=13)
    for xe, d in ((-cap - 12, -1), (L + cap + 12, 1)):
        for sgn in (1, -1):
            b.annotate("", xy=(xe + d * 34, sgn * 72), xytext=(xe, sgn * 72),
                       arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.6))
    b.text(L / 2, 80, "tie rod, tension $F_{rod}$", ha="center", va="bottom", color=INK, fontsize=10)
    b.text(L / 2, -84, "barrel, $\\sigma_l$ = 0", ha="center", va="top", color=INK, fontsize=10)
    b.text(-cap / 2, -92, "end cap", ha="center", va="top", fontsize=10, color=INK)
    b.text(L + cap / 2, -92, "end cap", ha="center", va="top", fontsize=10, color=INK)
    b.set_xlim(-90, L + 90); b.set_ylim(-110, 105)
    b.set_aspect("equal"); b.axis("off")
    fig.tight_layout()
    save(fig, "key-p3-sketch")


def key_p3_wall():
    ri, ro, Sy, nreq = 50.0, 60.0, 480.0, 3.0
    kt = (ro**2 + ri**2) / (ro**2 - ri**2)
    p = Sy / nreq / math.sqrt(kt**2 + kt + 1)
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    wall_plot(ax, ri, ro, p, 0)
    ax.plot([ri, ro], [0, 0], color=GREEN, lw=1.6, ls="--", label="$\\sigma_l$ = 0, open ends")
    ax.legend(fontsize=9, loc="center right", frameon=False)
    ax.set_ylim(-45, 165)
    fig.tight_layout()
    save(fig, "key-p3-wall")


def key_p4_goodman():
    """Goodman lines for the tie bar at 50 percent, at the reliability where
    n_f = 1.25 at 4000 kN, and at 99.9 percent, with the operating points."""
    Se, Sut, Sy, n_req = 265.0, 900.0, 750.0, 1.25
    s = 2.2 * 1.0e6 / (math.pi * 100**2 / 4) / 2
    ke1 = s / (Se * (1 / n_req - s / Sut))
    R1 = norm.cdf((1 - ke1) / 0.08)
    ke9 = 0.753
    n9 = 1 / (s / (ke9 * Se) + s / Sut)
    s9 = s * 3730 / 4000          # the stated rating, 3730 kN
    fig, ax = plt.subplots(figsize=(6.8, 4.4))
    for S, col, ls, lab in ((Se, BLUE, "-", f"50%: $S_e$ = {Se:g} MPa"),
                            (ke1 * Se, GREEN, "--", f"{100 * R1:.1f}%: $k_e S_e$ = {ke1 * Se:.1f} MPa"),
                            (ke9 * Se, AMBER, "-.", f"99.9%: $k_e S_e$ = {ke9 * Se:.1f} MPa")):
        ax.plot([0, Sut], [S, 0], color=col, lw=2, ls=ls, label=f"Goodman, {lab}")
    ax.plot([0, Sy], [Sy, 0], color=GRAY, lw=1.2, ls=":", label=f"first-cycle yield: $S_y$ = {Sy:g} MPa")
    ax.plot([0, 300], [0, 300], color=INK, lw=1, label="load line")
    ax.plot([s], [s], "o", color=INK, ms=6)
    ax.annotate(f"4000 kN: ({s:.1f}, {s:.1f})", xy=(s, s), xytext=(s + 60, s - 70),
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.8), fontsize=10)
    ax.plot([n_req * s], [n_req * s], "o", color=GREEN, ms=5)
    ax.annotate(f"{n_req:g} $\\times$ {s:.1f}", xy=(n_req * s, n_req * s),
                xytext=(310, 268), fontsize=9, color=GREEN,
                arrowprops=dict(arrowstyle="-", color=GREEN, lw=0.8))
    ax.plot([s9], [s9], "s", color=AMBER, ms=5)
    ax.plot([n_req * s9], [n_req * s9], "s", color=AMBER, ms=5, mfc="white")
    ax.annotate(f"{n_req:g} $\\times$ {s9:.1f}", xy=(n_req * s9, n_req * s9),
                xytext=(310, 243), fontsize=9, color=AMBER,
                arrowprops=dict(arrowstyle="-", color=AMBER, lw=0.8))
    ax.annotate(f"3730 kN: ({s9:.1f}, {s9:.1f})", xy=(s9, s9), xytext=(s9 + 60, s9 - 95),
                arrowprops=dict(arrowstyle="-", color=AMBER, lw=0.8), fontsize=10, color=AMBER)
    ax.legend(fontsize=8.5, loc="upper right", frameon=False)
    ax.set_xlim(0, Sut * 1.03)
    ax.set_ylim(0, 320)
    ax.set_xlabel("midrange stress $\\sigma_m$, MPa")
    ax.set_ylabel("alternating stress $\\sigma_a$, MPa")
    fig.tight_layout()
    save(fig, "key-p4-goodman")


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
    key_p1_torques()
    key_p2_rings()
    key_p3_sketch()
    key_p3_wall()
    key_p4_goodman()
    deck_copies()
