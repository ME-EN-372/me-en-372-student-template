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
* l34-deck-bracket-step1..5: a bracket on three bolts in a line, 75 mm apart,
  carrying 6 kN at 250 mm from the middle bolt: the primary shear, the
  secondary shear and their resultants on the bolts, then the bolts 150 mm
  apart. Forces in kN, lengths in mm.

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

P_SHOWN = 40.0          # kN, how far the bolt line runs before step 3

# The bracket of the L34 bolt-group slides: three bolts in a vertical line,
# s apart, and a load V at e from the middle bolt, the centroid.
V_BR, E_BR, S_BR, S_BR_WIDE = 6.0, 250.0, 75.0, 150.0      # kN, mm


def bracket_forces(s_mm):
    """Primary and secondary shear (kN) and the resultant on an end bolt."""
    Fp1 = V_BR / 3
    M = V_BR * E_BR                                   # kN mm
    Fs = M * s_mm / (2 * s_mm ** 2)
    return Fp1, Fs, math.hypot(Fp1, Fs)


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
        # Until step 3 the line stops short of the separation load, so the
        # frames that ask for it do not show it.
        ax.plot([0, P0 if step >= 3 else P_SHOWN],
                [Fi, P0 if step >= 3 else Fi + C * P_SHOWN],
                color=BLUE, lw=3.2, zorder=3)
        ax.text(3, Fi - 3, f"slope $C = {C:.3f}$", color=BLUE, fontsize=15,
                va="top")
        if step >= 2:
            ax.plot([P], [Fb], "o", color=BLUE, ms=8, zorder=5)
            ax.text(P + 1, Fb - 3, f"${Fb:.1f}$ at $P = {P:.0f}$", color=BLUE,
                    fontsize=15, va="top")
        if step >= 3:
            ax.plot([0, 80], [0, 80], color="#b9bfcc", lw=1.2, ls="--",
                    zorder=1)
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
        if step >= 4:
            ax.plot([sig_m_op], [sig_a], "o", color=BLUE, ms=9, zorder=5)
            ax.text(sig_m_op + 22, sig_a, f"$\\sigma_a = {sig_a:.1f}$",
                    color=BLUE, fontsize=15, va="center")
        if step >= 5:
            ax.plot([sig_i + Sa], [Sa], "o", color=AMBER, ms=9, zorder=5)
            ax.text(sig_i + Sa + 22, Sa + 4, f"$S_a = {Sa:.1f}$", color=AMBER,
                    fontsize=15, va="bottom")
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


# ------------------------------------------ L34: an eccentric load on a bracket
def bracket():
    k = 13.0                                   # mm of drawing per kN of force
    label = dict(fontsize=14)
    for step in (1, 2, 3, 4, 5):
        s_mm = S_BR_WIDE if step == 5 else S_BR
        Fp1, Fs, Fr = bracket_forces(s_mm)
        fig, ax = plt.subplots(figsize=FIGSIZE, dpi=DPI)
        fig.subplots_adjust(left=0.01, right=0.99, bottom=0.01, top=0.99)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-290, 400)
        ax.set_ylim(-235, 245)
        h = s_mm + 35
        ax.add_patch(plt.Rectangle((-45, -h), 90, 2 * h, fc="#e6edf5",
                                   ec=INK, lw=1.6, zorder=1))
        ax.add_patch(plt.Polygon([(45, 30), (265, 12), (265, -8), (45, -50)],
                                 closed=True, fc="#e6edf5", ec=INK, lw=1.6,
                                 zorder=1))
        ys = (s_mm, 0.0, -s_mm)
        for y in ys:
            ax.add_patch(plt.Circle((0, y), 11, fc="#c9d3e0", ec=INK, lw=1.6,
                                    zorder=2))
        # The load hangs from the tip of the arm, e from the middle bolt.
        ax.annotate("", xy=(250, -85), xytext=(250, -11),
                    arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=2.4,
                                    mutation_scale=18, shrinkA=0, shrinkB=0))
        ax.text(262, -55, f"$V = {V_BR:.0f}$ kN", color=AMBER, fontsize=15,
                va="center")
        ye = h + 25
        ax.plot([0, 0], [h + 5, ye + 8], color=GRAY, lw=0.8)
        ax.plot([250, 250], [95, ye + 8], color=GRAY, lw=0.8)
        ax.annotate("", xy=(0, ye), xytext=(250, ye),
                    arrowprops=dict(arrowstyle="<->", color=INK, lw=1.0,
                                    shrinkA=0, shrinkB=0))
        ax.text(125, ye + 6, f"$e = {E_BR:.0f}$", color=INK, fontsize=14,
                ha="center", va="bottom")
        # bolt spacing
        for y0, y1 in ((0, s_mm), (-s_mm, 0)):
            ax.annotate("", xy=(-60, y0), xytext=(-60, y1),
                        arrowprops=dict(arrowstyle="<->", color=INK, lw=1.0,
                                        shrinkA=0, shrinkB=0))
            ax.text(-70, (y0 + y1) / 2, f"{s_mm:.0f}", color=INK,
                    fontsize=14, ha="right", va="center")
        for y in ys:
            ax.plot([-66, -14], [y, y], color=GRAY, lw=0.8, zorder=1.5)

        def arrow(x0, y0, dx, dy, color, lw):
            ax.annotate("", xy=(x0 + dx, y0 + dy), xytext=(x0, y0),
                        arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                        mutation_scale=16, shrinkA=0,
                                        shrinkB=0), zorder=4)
        if step >= 2:
            for y in ys:
                arrow(0, y, 0, -k * Fp1, BLUE, 2.2)
            ax.text(52, -s_mm - 8, f"$F^{{\\prime}} = {Fp1:.0f}$ kN",
                    color=BLUE, ha="left", va="top", **label)
        if step >= 3:
            arrow(0, s_mm, k * Fs, 0, VIOLET, 2.2)
            arrow(0, -s_mm, -k * Fs, 0, VIOLET, 2.2)
            ax.text(k * Fs + 8, s_mm, f"$F^{{\\prime\\prime}} = {Fs:.0f}$ kN",
                    color=VIOLET, ha="left", va="center", **label)
            ax.text(-k * Fs - 8, -s_mm,
                    f"$F^{{\\prime\\prime}} = {Fs:.0f}$ kN",
                    color=VIOLET, ha="right", va="center", **label)
        if step >= 4:
            arrow(0, s_mm, k * Fs, -k * Fp1, INK, 2.8)
            arrow(0, -s_mm, -k * Fs, -k * Fp1, INK, 2.8)
            ax.text(k * Fs + 8, s_mm - k * Fp1 - 6, f"{Fr:.1f} kN", color=INK,
                    fontsize=15, ha="left", va="top", fontweight="bold")
            ax.text(-k * Fs - 8, -s_mm - k * Fp1 - 6, f"{Fr:.1f} kN",
                    color=INK, fontsize=15, ha="right", va="top",
                    fontweight="bold")
        save(fig, f"l34-deck-bracket-step{step}")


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
    bracket()
