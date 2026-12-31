"""Figures for the L25 presentation: the crane axle's year of service and its
damage sum, built up one duty at a time, and the damage of one mountain-bike
ride on the same S-N line (matplotlib only).

The numbers are the L25 Example 1 numbers, recomputed here from the stated
inputs, the same inputs that checks/check_week09.py uses. No sentences are
drawn into the images. Each figure is written here and copied into
docs/assets/figures/, where the presentation reads it.

Run:  python make_deck_figures.py
"""
import shutil
from math import log10
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[2] / "assets" / "figures"
INK, FULL, HALF, EMPTY = "#14203f", "#b84f32", "#7252a6", "#166487"
plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans",
                     "savefig.dpi": 160, "savefig.facecolor": "white"})

# L25 Example 1 inputs
SUT, SE, F = 600.0, 200.0, 0.868
DUTIES = [("full load", 350.0, 5000, FULL), ("half load", 260.0, 50000, HALF),
          ("empty hook", 180.0, 100000, EMPTY)]
A = (F * SUT) ** 2 / SE
B = -log10(F * SUT / SE) / 3


def damage(sigma, n):
    return 0.0 if sigma <= SE else n / (sigma / A) ** (1 / B)


def save(fig, stem):
    path = HERE / f"{stem}.png"
    fig.savefig(path)
    plt.close(fig)
    shutil.copyfile(path, ASSETS / f"{stem}.png")


def duty_block():
    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    t0 = 0.0
    for name, s, n, color in DUTIES:
        cycles = {5000: 5, 50000: 9, 100000: 13}[n]
        t = np.linspace(0, cycles, 60 * cycles)
        ax.plot(t0 + t, s * np.sin(2 * np.pi * t), color=color, lw=2)
        ax.text(t0 + cycles / 2, 470, name, color=color, ha="center", va="bottom")
        ax.text(t0 + cycles / 2, 425, f"$n = {n:,}$".replace(",", "{,}"),
                color=color, ha="center", va="bottom", fontsize=11)
        t0 += cycles + 0.6
    ax.axhline(0, color="#b9bfcc", lw=1)
    ax.set_ylim(-420, 540)
    ax.set_yticks([-400, -200, 0, 200, 400])
    ax.set_xticks([])
    ax.set_xlabel("one year of service (cycle counts not to scale)")
    ax.set_ylabel(r"bending stress at the fillet, $\sigma$ (MPa)")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    save(fig, "l25-crane-duty-block")


def damage_steps():
    d = [damage(s, n) for _, s, n, _ in DUTIES]
    for step in range(5):
        fig, ax = plt.subplots(figsize=(7.2, 3.6))
        left = 0.0
        for k, ((name, s, n, color), dk) in enumerate(zip(DUTIES, d)):
            if step < k + 1 or dk == 0:
                continue
            ax.barh(0.5, dk, left=left, height=0.32, color=color)
            ax.text(left + dk / 2, 0.5, f"{dk:.3f}", color="white", ha="center",
                    va="center", fontweight="bold")
            ax.text(left + dk / 2, 0.72, name, color=color, ha="center", va="bottom")
            left += dk
        if step >= 3:
            ax.text(left + 0.02, 0.5, "empty hook: 0", color=EMPTY, ha="left",
                    va="center")
        if step == 4:
            ax.annotate("", xy=(0, 0.22), xytext=(left, 0.22),
                        arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4))
            ax.text(left / 2, 0.16, f"{left:.3f}", color=INK, ha="center", va="top")
        ax.axvline(1.0, ymin=0.05, ymax=0.95, color=INK, lw=1.6, ls="--")
        ax.text(1.0, 1.02, "failure predicted at 1", color=INK, ha="center",
                va="bottom", transform=ax.get_xaxis_transform())
        ax.set_xlim(0, 1.12)
        ax.set_ylim(0, 1)
        ax.set_yticks([])
        ax.set_xticks([0, 1])
        ax.set_xlabel(r"damage sum in one year, $\sum n_i/N_i$")
        ax.spines[["top", "right", "left"]].set_visible(False)
        fig.tight_layout()
        save(fig, f"l25-crane-damage-step{step}")


def bike_steps():
    """The mountain-bike ride on the axle's S-N line: 10,000 small bumps at
    an assumed 150 MPa and 20 drops at 350 MPa. Step 1 is the empty chart,
    step 2 adds the damage per ride, so the answer waits for a click."""
    rows = [("small bumps\n10,000 at 150 MPa", 150.0, 10000),
            ("drops\n20 at 350 MPa", 350.0, 20)]
    d = [damage(s, n) * 1e3 for _, s, n in rows]
    assert d[0] == 0.0 and abs(d[1] - 1.14) < 0.005
    for step in (1, 2):
        fig, ax = plt.subplots(figsize=(7.2, 3.8))
        for k, ((label, s, n), dk) in enumerate(zip(rows, d)):
            y = 1 - k
            if step == 2:
                ax.barh(y, dk, height=0.5, color=FULL)
                ax.text(dk + 0.02, y, f"{dk:.2f}" if dk else "0", color=INK,
                        ha="left", va="center", fontsize=17)
        ax.set_yticks([1, 0])
        ax.set_yticklabels([r[0] for r in rows], fontsize=15, color=INK)
        ax.tick_params(axis="y", length=0)
        ax.set_ylim(-0.6, 1.6)
        ax.set_xlim(0, 1.4)
        ax.set_xticks([0, 1])
        ax.tick_params(axis="x", labelsize=15, colors=INK)
        ax.set_xlabel(r"damage per ride, $\times 10^{-3}$", fontsize=17, color=INK)
        ax.spines[["top", "right", "left"]].set_visible(False)
        fig.tight_layout()
        save(fig, f"l25-deck-bike-step{step}")


if __name__ == "__main__":
    duty_block()
    damage_steps()
    bike_steps()
    print("wrote the L25 presentation figures")
