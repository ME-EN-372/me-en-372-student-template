"""Build frames drawn for the Week 12 pre-class presentations (matplotlib only).

The Lecture 33 and 34 presentations follow one joint: an M12 x 1.75 bolt of
property class 10.9, 55 mm long and threaded for 30 mm, clamping two steel
plates 20 mm thick (grip 40 mm). A_t = 84.3 mm^2 (Shigley Table 8-1),
S_p = 830 MPa and S_ut = 1040 MPa (Table 8-11) and S_e = 162 MPa for rolled
threads (Table 8-17) are stated on the slides as given; E = 207 GPa. The
preload is 0.75 F_p and the external load per bolt is P = 24 kN.

Each set is a series of frames that a deck stacks and reveals one click at a
time, so every frame of a set has the same size and layout:

* l33-deck-joint-step1..4: the joint diagram, force against deformation.
* l33-deck-boltforce-step1..4: the bolt force against the external load,
  with the separation load and the proof load.
* l33-deck-preloadlost-step1..2: the same plot for the full preload and for
  a preload cut to 5 kN.
* l34-deck-cycle-step1..3: the external load cycling from 0 to 24 kN and the
  bolt force it causes.
* l34-deck-loadline-step1..5: the Goodman diagram with the load line from
  the preload stress.
* l34-deck-gasketnf-step1..2: the fatigue factor of safety, steel on steel
  and with a soft gasket (C = 0.67, an assumed value).

Every number drawn here is computed below from those inputs, the same inputs
that ../checks/deck_checks_week12.py recomputes. No sentences are drawn into
the images: the slides carry the words. The frames go to
docs/assets/figures/, and this script never writes over a figure it did not
make.

Run:  python make_deck_figures_w12.py
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[2] / "assets" / "figures"
DPI = 160
# The deck's own colors, as in its other Lecture 33 and 34 figures.
INK, GRAY = "#0e2841", "#8a8a8a"
BLUE, VIOLET, AMBER = "#156082", "#7252a6", "#b0533a"
plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "cm",
                     "savefig.facecolor": "white", "font.size": 15})

# ------------------------------------------------------------------ the joint
E, d, At, l, L = 207_000.0, 12.0, 84.3, 40.0, 55.0          # MPa, mm
Ad = math.pi * d ** 2 / 4
LT = 2 * d + 6
ld, lt = L - LT, l - (L - LT)
kb = Ad * At * E / (Ad * lt + At * ld) / 1000                 # kN/mm
km = 0.5774 * math.pi * E * d / (2 * math.log(
    5 * (0.5774 * l + 0.5 * d) / (0.5774 * l + 2.5 * d))) / 1000
C = kb / (kb + km)
Sp, Sut, Se = 830.0, 1040.0, 162.0
Fp = At * Sp / 1000                                           # kN
Fi = 0.75 * Fp
P = 24.0                                                      # kN
P0 = Fi / (1 - C)
Fb = Fi + C * P
Fm_abs = Fi - (1 - C) * P
sig_i = Fi * 1000 / At
sig_a = C * P * 1000 / (2 * At)
Sa = Se * (Sut - sig_i) / (Sut + Se)
nf = Sa / sig_a
C_gasket = 0.67
sig_a_g = C_gasket * P * 1000 / (2 * At)
nf_g = Sa / sig_a_g
Fi_low = 5.0
P0_low = Fi_low / (1 - C)

FIGSIZE = (7.6, 4.9)


def new_axes(xlabel, ylabel):
    fig, ax = plt.subplots(figsize=FIGSIZE, dpi=DPI)
    fig.subplots_adjust(left=0.17, right=0.95, bottom=0.17, top=0.84)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(INK)
    ax.tick_params(colors=INK)
    ax.set_xlabel(xlabel, color=INK, fontsize=17)
    fig.text(0.02, 0.985, ylabel, ha="left", va="top", color=INK, fontsize=16)
    return fig, ax


def save(fig, name):
    path = OUT / f"{name}.png"
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    print("wrote", path.name)


# ------------------------------------------------- L33: the joint diagram
def joint_diagram():
    di = Fi / kb                       # bolt stretch at preload, mm
    dm = Fi / km                       # member squeeze at preload, mm
    dP = C * P / kb                    # extra stretch under P, mm
    for step in (1, 2, 3, 4):
        fig, ax = new_axes("stretch or squeeze from the untightened state (mm)",
                           "force\n(kN)")
        ax.set_xlim(0, 0.16)
        ax.set_ylim(0, 80)
        ax.set_xticks([0, 0.16])
        ax.set_xticklabels(["0", "0.16"])
        ax.set_yticks([0, 80])
        x = np.array([0, 0.145])
        ax.plot(x, kb * x, color=BLUE, lw=3.2, zorder=3)
        ax.text(0.06, kb * 0.06 - 9, "bolt, slope $k_b$", color=BLUE,
                fontsize=15, ha="left", va="top")
        if step >= 2:
            xm = np.array([di - 0.011, di + dm])
            ax.plot(xm, Fi - km * (xm - di), color=VIOLET, lw=3.2, zorder=3)
            ax.text(di + dm + 0.003, 6, "members,\nslope $-k_m$", color=VIOLET,
                    fontsize=15, ha="left", va="bottom")
            ax.plot([di], [Fi], "o", color=INK, ms=8, zorder=5)
            ax.plot([di, di], [0, Fi], color=GRAY, lw=0.9, ls=":", zorder=2)
            ax.text(di - 0.004, Fi + 2, f"$F_i = {Fi:.1f}$", color=INK,
                    fontsize=15, ha="right", va="bottom")
        if step >= 3:
            xs = di + dP
            ax.plot([xs, xs], [Fi - (1 - C) * P, Fi + C * P], color=AMBER,
                    lw=4, zorder=4, solid_capstyle="butt")
            ax.text(xs + 0.003, Fi - 0.3 * P, f"$P = {P:.0f}$", color=AMBER,
                    fontsize=17, ha="left", va="center")
        if step >= 4:
            ax.plot([di + dP], [Fb], "o", color=BLUE, ms=8, zorder=5)
            ax.plot([di + dP], [Fm_abs], "o", color=VIOLET, ms=8, zorder=5)
            ax.text(di + dP + 0.012, Fb - 1, f"$F_b = {Fb:.1f}$", color=BLUE,
                    fontsize=15, ha="left", va="center")
            ax.text(di + dP - 0.004, Fm_abs - 4, f"$|F_m| = {Fm_abs:.1f}$",
                    color=VIOLET, fontsize=15, ha="right", va="top")
        save(fig, f"l33-deck-joint-step{step}")


# ----------------------------------------- L33: bolt force against the load
def bolt_force():
    for step in (1, 2, 3, 4):
        fig, ax = new_axes("external load, $P$ (kN)", "bolt force,\n$F_b$ (kN)")
        ax.set_xlim(0, 80)
        ax.set_ylim(0, 80)
        ax.set_xticks([0, 80])
        ax.set_yticks([0, 80])
        ax.plot([0, 80], [0, 80], color="#b9bfcc", lw=1.2, ls="--", zorder=1)
        ax.plot([0, P0], [Fi, P0], color=BLUE, lw=3.2, zorder=3)
        ax.text(3, Fi - 3, f"slope $C = {C:.3f}$", color=BLUE, fontsize=15,
                va="top")
        if step >= 2:
            ax.plot([P], [Fb], "o", color=BLUE, ms=8, zorder=5)
            ax.text(P + 1, Fb - 3, f"${Fb:.1f}$ at $P = {P:.0f}$", color=BLUE,
                    fontsize=15, va="top")
        if step >= 3:
            ax.plot([P0, 80], [P0, 80], color=AMBER, lw=3.2, zorder=3)
            ax.plot([P0], [P0], "o", color=AMBER, ms=8, zorder=5)
            ax.text(P0 + 1.5, P0 - 4, f"$P_0 = {P0:.1f}$", color=AMBER,
                    fontsize=15, va="top")
            ax.text(71, 79, "$F_b = P$", color=AMBER, fontsize=15,
                    ha="right", va="top")
        if step >= 4:
            ax.plot([0, 80], [Fp, Fp], color=INK, lw=1.6, ls=(0, (6, 4)),
                    zorder=2)
            ax.text(2, Fp + 1.5, f"proof load $F_p = {Fp:.2f}$", color=INK,
                    fontsize=15, va="bottom")
        save(fig, f"l33-deck-boltforce-step{step}")


# --------------------------------------------- L33: a joint that lost its preload
def preload_lost():
    for step in (1, 2):
        fig, ax = new_axes("external load, $P$ (kN)", "bolt force,\n$F_b$ (kN)")
        ax.set_xlim(0, P)
        ax.set_ylim(0, 60)
        ax.set_xticks([0, P])
        ax.set_xticklabels(["0", f"{P:.0f}"])
        ax.set_yticks([0, 60])
        ax.plot([0, P], [Fi, Fi + C * P], color=BLUE, lw=3.2, zorder=3)
        ax.text(P, Fi + C * P + 1.5, f"$F_i = {Fi:.1f}$ kN", color=BLUE,
                fontsize=15, ha="right", va="bottom")
        if step >= 2:
            ax.plot([0, P0_low, P], [Fi_low, P0_low, P], color=AMBER, lw=3.2,
                    zorder=3)
            ax.plot([P0_low], [P0_low], "o", color=AMBER, ms=8, zorder=5)
            ax.text(P0_low + 0.6, P0_low - 1.5, f"$P_0 = {P0_low:.1f}$",
                    color=AMBER, fontsize=15, va="top")
            ax.text(P, P - 4, f"$F_i = {Fi_low:.0f}$ kN", color=AMBER,
                    fontsize=15, ha="right", va="top")
        save(fig, f"l33-deck-preloadlost-step{step}")


# ------------------------------------------------- L34: a cycling load in time
def cycle():
    t = np.linspace(0, 3, 600)
    Pt = P / 2 * (1 - np.cos(2 * np.pi * t))
    for step in (1, 2, 3):
        fig, ax = new_axes("time", "force\n(kN)")
        fig.subplots_adjust(right=0.70)
        ax.set_xlim(0, 3)
        ax.set_ylim(0, 65)
        ax.set_xticks([0])
        ax.set_yticks([0, 65])
        ax.plot(t, Pt, color=AMBER, lw=3, zorder=3)
        ax.text(3.08, P / 2, f"external load $P$,\n0 to {P:.0f} kN",
                color=AMBER, fontsize=14, va="center", clip_on=False)
        if step >= 2:
            ax.plot(t, Fi + C * Pt, color=BLUE, lw=3, zorder=3)
            ax.text(3.08, Fi + C * P / 2,
                    f"bolt force $F_b$,\n{Fi:.1f} to {Fb:.1f} kN", color=BLUE,
                    fontsize=14, va="center", clip_on=False)
        if step >= 3:
            ax.annotate("", xy=(0.5, Fb), xytext=(0.5, Fi - 0.2),
                        arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4))
            ax.text(0.56, Fi - 6, f"$CP = {C * P:.2f}$", color=INK,
                    fontsize=15, va="top")
        save(fig, f"l34-deck-cycle-step{step}")


# ------------------------------------- L34: Goodman with the preload load line
def load_line():
    sig_m_op = sig_i + sig_a
    for step in (1, 2, 3, 4, 5):
        fig, ax = new_axes("midrange stress, $\\sigma_m$ (MPa)",
                           "alternating stress,\n$\\sigma_a$ (MPa)")
        ax.set_xlim(0, 1120)
        ax.set_ylim(0, 190)
        ax.set_xticks([0, Sut])
        ax.set_xticklabels(["0", f"$S_{{ut}} = {Sut:.0f}$"])
        ax.set_yticks([0, Se])
        ax.set_yticklabels(["0", f"$S_e = {Se:.0f}$"])
        ax.plot([0, Sut], [Se, 0], color=INK, lw=3, zorder=3)
        if step >= 2:
            ax.plot([sig_i], [0], "o", color=GRAY, ms=9, zorder=5,
                    clip_on=False)
            ax.text(sig_i - 15, 8, f"$\\sigma_i = {sig_i:.1f}$", color=GRAY,
                    fontsize=15, ha="right", va="bottom")
        if step >= 3:
            ax.plot([sig_i, sig_i + Sa], [0, Sa], color=VIOLET, lw=2.4,
                    ls=(0, (5, 3)), zorder=4)
            ax.plot([sig_m_op], [sig_a], "o", color=BLUE, ms=9, zorder=5)
            ax.text(sig_m_op + 22, sig_a, f"$\\sigma_a = {sig_a:.1f}$",
                    color=BLUE, fontsize=15, va="center")
        if step >= 4:
            ax.plot([sig_i + Sa], [Sa], "o", color=AMBER, ms=9, zorder=5)
            ax.text(sig_i + Sa + 22, Sa + 4, f"$S_a = {Sa:.1f}$", color=AMBER,
                    fontsize=15, va="bottom")
        if step >= 5:
            ax.text(sig_i + Sa + 22, Sa + 40,
                    f"$n_f = S_a/\\sigma_a = {nf:.2f}$", color=INK,
                    fontsize=15, va="bottom")
        save(fig, f"l34-deck-loadline-step{step}")


# ------------------------------------- L34: fatigue factor with a soft gasket
def gasket_bars():
    for step in (1, 2):
        fig, ax = plt.subplots(figsize=(7.6, 3.6), dpi=DPI)
        fig.subplots_adjust(left=0.36, right=0.95, bottom=0.24, top=0.9)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(INK)
        ax.tick_params(colors=INK, left=False)
        ax.set_xlim(0, 3)
        ax.set_ylim(-0.6, 1.6)
        ax.set_xticks([0, 1, 2, 3])
        ax.set_yticks([1, 0])
        ax.set_yticklabels(
            [f"steel on steel\n$C = {C:.3f}$, $\\sigma_a = {sig_a:.1f}$ MPa",
             f"soft gasket\n$C = {C_gasket:.2f}$, $\\sigma_a = {sig_a_g:.1f}$ MPa"],
            fontsize=13, color=INK)
        ax.set_xlabel("fatigue factor of safety, $n_f$", color=INK, fontsize=16)
        ax.axvline(1, color=GRAY, lw=1.2, ls=":", zorder=1)
        ax.text(1.03, 1.5, "$n_f = 1$", color=GRAY, fontsize=14, va="center")
        ax.barh([1], [nf], height=0.55, color=BLUE, zorder=3)
        ax.text(nf - 0.06, 1, f"{nf:.2f}", color="white", fontsize=17,
                fontweight="bold", ha="right", va="center", zorder=4)
        if step >= 2:
            ax.barh([0], [nf_g], height=0.55, color=AMBER, zorder=3)
            ax.text(nf_g + 0.06, 0, f"{nf_g:.2f}", color=AMBER, fontsize=17,
                    fontweight="bold", ha="left", va="center", zorder=4)
        save(fig, f"l34-deck-gasketnf-step{step}")


if __name__ == "__main__":
    print(f"k_b = {kb:.1f} kN/mm, k_m = {km:.0f} kN/mm, C = {C:.4f}, "
          f"F_i = {Fi:.2f} kN, F_b = {Fb:.2f} kN, P_0 = {P0:.2f} kN, "
          f"sigma_a = {sig_a:.2f} MPa, S_a = {Sa:.2f} MPa, n_f = {nf:.3f}")
    joint_diagram()
    bolt_force()
    preload_lost()
    cycle()
    load_line()
    gasket_bars()
