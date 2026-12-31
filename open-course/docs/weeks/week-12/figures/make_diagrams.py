"""Joint diagrams, the frustum section, Goodman diagrams, bolt-pattern shear
vectors and the Homework 11 problem drawings for Week 12 (matplotlib only).

Every number drawn here is computed below from the stated inputs, the same
inputs that checks/check_week12.py recomputes. No sentences are drawn into the
images: captions live in the pages.

Run:  python make_diagrams.py
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle, Circle

HERE = Path(__file__).resolve().parent
INK, LOAD, BOLT, MEMB, FILL = "#1f2933", "#1d4ed8", "#b45309", "#047857", "#dbe4f3"
GRAY = "#6b7280"
plt.rcParams.update({"font.size": 12, "font.family": "DejaVu Sans",
                     "savefig.dpi": 200, "savefig.bbox": "tight",
                     "savefig.facecolor": "white"})
E_STEEL = 207000.0  # MPa


# ----------------------------------------------------------------- formulas
def k_bolt(d, At, E, grip, L, LT):
    Ad = math.pi * d ** 2 / 4
    ld = L - LT
    lt = grip - ld
    return Ad * At * E / (Ad * lt + At * ld)


def k_members_same(E, d, grip):
    return 0.5774 * math.pi * E * d / (
        2 * math.log(5 * (0.5774 * grip + 0.5 * d) / (0.5774 * grip + 2.5 * d)))


def k_frustum(E, d, t, D):
    return 0.5774 * math.pi * E * d / math.log(
        (1.155 * t + D - d) * (D + d) / ((1.155 * t + D + d) * (D - d)))


def arrow(ax, tail, tip, color, lw=2.0, ms=14):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", color=color,
                                 lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0))


def dim(ax, p0, p1, text, off=(0, 0), ha="center", va="center", color=INK):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<|-|>", color=color,
                                 lw=0.9, mutation_scale=9, shrinkA=0, shrinkB=0))
    mx, my = (p0[0] + p1[0]) / 2 + off[0], (p0[1] + p1[1]) / 2 + off[1]
    ax.text(mx, my, text, color=color, ha=ha, va=va, fontsize=11)


# ------------------------------------------------------------ joint diagram
def joint_diagram(stem, kb, km, Fi, P):
    """Force against deformation. kb, km in kN/mm, Fi and P in kN."""
    C = kb / (kb + km)
    db0 = Fi / kb * 1000          # bolt stretch at preload, micrometers
    dm0 = Fi / km * 1000          # member squeeze at preload
    dP = P / (kb + km) * 1000     # extra stretch under P
    Fb, Fm = Fi + C * P, Fi - (1 - C) * P
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    x = np.array([0, db0 + dP * 1.6])
    ax.plot(x, kb * x / 1000, color=BOLT, lw=2.2)
    xm = np.array([db0 - dP * 0.6, db0 + dm0])
    ax.plot(xm, Fi - km * (xm - db0) / 1000, color=MEMB, lw=2.2)
    ax.text(db0 * 0.45, kb * db0 * 0.45 / 1000 + Fi * 0.06, "bolt",
            color=BOLT, ha="right")
    ax.text(db0 + dm0 * 0.55, Fi * 0.45 + Fi * 0.04, "members", color=MEMB)
    ax.plot([db0], [Fi], "o", color=INK, ms=5)
    ax.plot([0, db0], [Fi, Fi], color=GRAY, lw=0.8, ls=":")
    ax.text(db0 * 0.02, Fi - Fb * 0.012, f"$F_i$ = {Fi:.1f} kN", ha="left", va="top")
    xP = db0 + dP
    ax.plot([xP, xP], [Fm, Fb], color=LOAD, lw=2.4)
    ax.plot([0, xP], [Fb, Fb], color=GRAY, lw=0.8, ls=":")
    ax.text(db0 * 0.02, Fb + Fb * 0.012, f"$F_b$ = {Fb:.1f} kN", ha="left",
            va="bottom")
    ax.text(xP + db0 * 0.04, (Fi + Fb) / 2, f"$CP$ = {C * P:.2f} kN",
            color=BOLT, va="center")
    ax.text(xP + db0 * 0.04, (Fi + Fm) / 2, f"$(1 - C)P$ = {(1 - C) * P:.2f} kN",
            color=MEMB, va="center")
    ax.text(xP + db0 * 0.04, Fm - Fb * 0.03, f"$P$ = {P:.2f} kN",
            color=LOAD, va="top")
    ax.set_xlim(0, db0 + dm0 * 1.05)
    ax.set_ylim(0, Fb * 1.12)
    ax.set_xlabel("deformation from the unloaded state (µm)")
    ax.set_ylabel("force (kN)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.savefig(HERE / f"{stem}.png")
    plt.close(fig)
    print("wrote", stem)


# ------------------------------------------------------- frustum section
def frusta_section(stem):
    """Section through one bolt of L33 Example 2: cast-iron foot (20 mm) on
    an aluminum plate (15 mm); cones of 30 degrees from 18 mm bearing faces
    meet at mid-grip, giving three frusta."""
    d, dw, t_ci, t_al = 12.0, 18.0, 20.0, 15.0
    grip = t_ci + t_al
    tan30 = math.tan(math.radians(30))
    fig, ax = plt.subplots(figsize=(7.4, 5.4))
    W = 46
    ax.add_patch(Rectangle((-W, 0), 2 * W, t_al, fc="#d6dbe1", ec=INK, lw=1))
    ax.add_patch(Rectangle((-W, t_al), 2 * W, t_ci, fc="#9aa3ad", ec=INK, lw=1))
    # bolt, head and nut
    ax.add_patch(Rectangle((-d / 2, -11), d, grip + 18.5, fc="white", ec=INK, lw=1))
    ax.add_patch(Rectangle((-9, grip), 18, 7.5, fc="#4b5563", ec=INK, lw=1))
    ax.add_patch(Rectangle((-9, -10.8), 18, 10.8, fc="#4b5563", ec=INK, lw=1))
    mid = grip / 2
    for sgn in (-1, 1):
        # upper cone (from the head) and lower cone (from the nut)
        ax.plot([sgn * dw / 2, sgn * (dw / 2 + mid * tan30)], [grip, mid],
                color=INK, lw=1.4)
        ax.plot([sgn * dw / 2, sgn * (dw / 2 + mid * tan30)], [0, mid],
                color=INK, lw=1.4)
    # shade the three frusta (right half shown hatched lightly)
    r_mid = dw / 2 + mid * tan30
    r_int = dw / 2 + t_al * tan30
    f1 = [(d / 2, grip), (dw / 2, grip), (r_mid, mid), (d / 2, mid)]
    f2 = [(d / 2, 0), (dw / 2, 0), (r_int, t_al), (d / 2, t_al)]
    f3 = [(d / 2, t_al), (r_int, t_al), (r_mid, mid), (d / 2, mid)]
    for poly, col in ((f1, "#fde68a"), (f2, "#bfdbfe"), (f3, "#fecaca")):
        for sgn in (1, -1):
            ax.add_patch(Polygon([(sgn * x, y) for x, y in poly], closed=True,
                                 fc=col, ec=INK, lw=0.6, alpha=0.9))
    ax.text(15.5, (grip + mid) / 2, "1", ha="center", va="center", fontsize=14,
            fontweight="bold")
    ax.text(14.0, t_al / 2, "2", ha="center", va="center", fontsize=14,
            fontweight="bold")
    ax.text(21.5, (t_al + mid) / 2 - 0.2, "3", ha="center", va="center",
            fontsize=11, fontweight="bold")
    ax.plot([-W - 4, W + 4], [mid, mid], color=GRAY, lw=0.8, ls="--")
    dim(ax, (-W - 10, t_al), (-W - 10, grip), "20 mm", off=(-2, 0), ha="right")
    dim(ax, (-W - 10, 0), (-W - 10, t_al), "15 mm", off=(-2, 0), ha="right")
    dim(ax, (W + 8, mid), (W + 8, grip), "17.5 mm", off=(2, 0), ha="left")
    dim(ax, (W + 8, 0), (W + 8, mid), "17.5 mm", off=(2, 0), ha="left")
    ax.text(-W + 2, t_al + t_ci - 3, "cast iron", va="top", fontsize=11)
    ax.text(-W + 2, 3, "aluminum", va="bottom", fontsize=11)
    ax.text(W + 10, mid + 0.6, "mid-grip", color=GRAY, va="bottom", ha="left",
            fontsize=10)
    ax.set_xlim(-W - 30, W + 34)
    ax.set_ylim(-14, grip + 10)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(HERE / f"{stem}.png")
    plt.close(fig)
    print("wrote", stem)


# ------------------------------------------------------------ Goodman
def goodman(stem, Se, Sut, si, sa, xmax=None):
    Sa = Se * (Sut - si) / (Sut + Se)
    sm = si + sa
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.plot([0, Sut], [Se, 0], color=INK, lw=2)
    ax.text(Sut * 0.22, Se * 0.78 + Se * 0.04, "Goodman line", va="bottom",
            rotation=0)
    ax.plot([si, si + Sa * 1.25], [0, Sa * 1.25], color=BOLT, lw=1.6, ls="--")
    ax.plot([si], [0], "o", color=BOLT, ms=6)
    ax.text(si - Sut * 0.012, Se * 0.03, f"$\\sigma_i$ = {si:.1f}", ha="right",
            va="bottom", color=BOLT)
    ax.plot([sm], [sa], "o", color=LOAD, ms=7)
    ax.annotate(f"($\\sigma_m$, $\\sigma_a$) = ({sm:.1f}, {sa:.1f})", xy=(sm, sa),
                xytext=(sm - Sut * 0.04, sa + Se * 0.16), ha="right", va="bottom",
                color=LOAD, arrowprops=dict(arrowstyle="-", color=LOAD, lw=0.8))
    ax.plot([si + Sa], [Sa], "s", color=INK, ms=6)
    ax.text(si + Sa + Sut * 0.015, Sa, f"$S_a$ = {Sa:.1f}", va="bottom")
    ax.text(Sut + Sut * 0.01, Se * 0.03, f"$S_{{ut}}$ = {Sut:.0f}", ha="left",
            va="bottom")
    ax.text(Sut * 0.01, Se + Se * 0.02, f"$S_e$ = {Se:.0f}", ha="left",
            va="bottom")
    ax.set_xlim(0, (xmax or Sut) * 1.16)
    ax.set_ylim(0, Se * 1.18)
    ax.set_xlabel("midrange stress $\\sigma_m$ (MPa)")
    ax.set_ylabel("alternating stress $\\sigma_a$ (MPa)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.savefig(HERE / f"{stem}.png")
    plt.close(fig)
    print("wrote", stem)


# -------------------------------------------------- bolt-pattern vectors
def pattern_vectors(stem, bolts, V_vec, M, load_pt=None, extra=None, scale=1.0,
                    ring=None, worst_label=None):
    """bolts: list of (x, y) from the centroid, mm. V_vec: the load on the
    part (N); the bolts push back with -V_vec/n each (primary). M: the load's
    moment about the centroid (N mm, counterclockwise positive); the bolts
    resist it with -M, shared in proportion to r."""
    n = len(bolts)
    r2 = sum(x * x + y * y for x, y in bolts)
    prim = -np.array(V_vec) / n
    fig, ax = plt.subplots(figsize=(6.8, 5.6))
    if ring:
        ax.add_patch(Circle((0, 0), ring, fill=False, ec=GRAY, lw=0.8, ls="--"))
    worst = max(bolts, key=lambda b: np.linalg.norm(
        prim + (-M) * np.array([-b[1], b[0]]) / r2))
    for (x, y) in bolts:
        sec = (-M) * np.array([-y, x]) / r2
        tot = prim + sec
        ax.add_patch(Circle((x, y), 3.2, fc="#4b5563", ec=INK, zorder=3))
        arrow(ax, (x, y), (x + prim[0] * scale, y + prim[1] * scale), LOAD,
              lw=1.6, ms=11)
        arrow(ax, (x, y), (x + sec[0] * scale, y + sec[1] * scale), BOLT,
              lw=1.6, ms=11)
        # every bolt that ties with the largest resultant is drawn bold
        lw = 2.6 if np.linalg.norm(tot) >= 0.999 * np.linalg.norm(
            prim + (-M) * np.array([-worst[1], worst[0]]) / r2) else 1.4
        arrow(ax, (x, y), (x + tot[0] * scale, y + tot[1] * scale), INK, lw=lw,
              ms=13)
    ax.plot([0], [0], "+", color=INK, ms=12, mew=1.5)
    if load_pt is not None:
        ax.plot([load_pt[0]], [load_pt[1]], "o", color=LOAD, ms=5)
    if worst_label:
        ax.text(worst[0] + worst_label[1][0], worst[1] + worst_label[1][1],
                worst_label[0], ha="center", va="center", fontsize=11)
    if extra:
        extra(ax)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(HERE / f"{stem}.png")
    plt.close(fig)
    print("wrote", stem, "worst bolt", worst)


def legend_vectors(ax, x0, y0, dy):
    for k, (col, txt) in enumerate(((LOAD, "primary, $F'$"),
                                    (BOLT, "secondary, $F''$"),
                                    (INK, "resultant"))):
        arrow(ax, (x0, y0 - k * dy), (x0 + 12, y0 - k * dy), col, lw=1.6, ms=10)
        ax.text(x0 + 15, y0 - k * dy, txt, va="center", fontsize=11)


# ------------------------------------------------------ Homework drawings
def hanger(stem):
    """Homework 11, Problem 1: hoist hanger plate under a beam flange."""
    fig, ax = plt.subplots(figsize=(7.6, 5.4))
    tf, tp, s = 12, 16, 100
    ax.add_patch(Rectangle((-110, 0), 220, tf, fc="#9aa3ad", ec=INK))
    ax.add_patch(Rectangle((-8, tf), 16, 60, fc="#9aa3ad", ec=INK))   # web
    ax.add_patch(Rectangle((-80, -tp), 160, tp, fc="#c9ced6", ec=INK))
    for x in (-s / 2, s / 2):
        ax.add_patch(Rectangle((x - 5, -tp - 12), 10, 40, fc="white", ec=INK))
        ax.add_patch(Rectangle((x - 8, tf), 16, 6.5, fc="#4b5563", ec=INK))
        ax.add_patch(Rectangle((x - 8, -tp - 8.4), 16, 8.4, fc="#4b5563", ec=INK))
    # lug and hoist hook
    ax.add_patch(Polygon([(-14, -tp), (14, -tp), (10, -tp - 34), (-10, -tp - 34)],
                         fc="#c9ced6", ec=INK))
    ax.add_patch(Circle((0, -tp - 26), 4.5, fc="white", ec=INK))
    ax.plot([0, 0], [-tp - 30.5, -tp - 50], color=INK, lw=2)
    arrow(ax, (0, -tp - 52), (0, -tp - 92), LOAD, lw=2.4)
    ax.text(4, -tp - 78, "20 kN", color=LOAD, fontweight="bold", va="center")
    dim(ax, (-s / 2, -tp - 104), (s / 2, -tp - 104), "100 mm", off=(0, -5))
    dim(ax, (124, 0), (124, tf), "12 mm", off=(3, 0), ha="left")
    dim(ax, (124, -tp), (124, 0), "16 mm", off=(3, 0), ha="left")
    ax.annotate("beam flange", xy=(-92, tf / 2), xytext=(-128, tf + 24),
                fontsize=11, arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
    ax.annotate("hanger plate", xy=(-70, -tp / 2), xytext=(-128, -tp - 34),
                fontsize=11, arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
    ax.annotate("M10 × 1.5 bolt, 40 mm long,\nand nut (two)", xy=(s / 2 + 8, tf + 4),
                xytext=(60, 62), fontsize=11, arrowprops=dict(arrowstyle="-",
                color=INK, lw=0.9))
    ax.set_xlim(-130, 175)
    ax.set_ylim(-tp - 118, 80)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(HERE / f"{stem}.png")
    plt.close(fig)
    print("wrote", stem)


def bracket(stem):
    """Homework 11, Problem 3: bracket on a column face, four bolts."""
    fig, ax = plt.subplots(figsize=(8.2, 5.0))
    ax.add_patch(Rectangle((-110, -160), 220, 320, fc="#e5e7eb", ec=GRAY))
    ax.add_patch(Polygon([(-80, -110), (80, -110), (420, -20), (420, 20),
                          (80, 110), (-80, 110)], fc="#c9ced6", ec=INK))
    for x in (-50, 50):
        for y in (-75, 75):
            ax.add_patch(Circle((x, y), 6, fc="#4b5563", ec=INK))
    ax.plot([0], [0], "+", color=INK, ms=12, mew=1.5)
    arrow(ax, (400, 0), (400, -120), LOAD, lw=2.4)
    ax.text(408, -95, "15 kN", color=LOAD, fontweight="bold")
    dim(ax, (-50, 135), (50, 135), "100 mm", off=(0, 9))
    dim(ax, (-135, -75), (-135, 75), "150 mm", off=(-6, 0), ha="right")
    dim(ax, (0, -175), (400, -175), "400 mm", off=(0, -10))
    ax.plot([0, 0], [-170, -6], color=GRAY, lw=0.7, ls=":")
    ax.plot([400, 400], [-170, -125], color=GRAY, lw=0.7, ls=":")
    ax.text(-104, -150, "column face", fontsize=11, color=GRAY)
    ax.text(150, 62, "bracket", fontsize=11)
    ax.set_xlim(-200, 470)
    ax.set_ylim(-200, 160)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(HERE / f"{stem}.png")
    plt.close(fig)
    print("wrote", stem)


if __name__ == "__main__":
    # L33 Example 1 and L34 Example 1: hydraulic cylinder cap, M12 class 10.9
    At12, d12 = 84.3, 12.0
    P_cap = 16.0 * math.pi * 80 ** 2 / 4 / 8 / 1000                  # kN
    kb1 = k_bolt(d12, At12, E_STEEL, 40, 55, 30) / 1000               # kN/mm
    km1 = k_members_same(E_STEEL, d12, 40) / 1000
    Fi1 = 0.75 * At12 * 830 / 1000
    joint_diagram("l33-joint-diagram", kb1, km1, Fi1, P_cap)
    frusta_section("l33-ex2-frusta")
    C1 = kb1 / (kb1 + km1)
    goodman("l34-ex1-goodman", 162, 1040, Fi1 * 1000 / At12,
            C1 * P_cap * 1000 / (2 * At12))

    # L34 Example 2: brake rotor, six bolts on a 44 mm circle, pad force at +x
    T = 785 * 0.350 * 1000            # N mm
    Fpad = T / 70.0                   # N, on the rotor at (70, 0), pointing -y
    rotor_bolts = [(22 * math.cos(math.radians(60 * k)),
                    22 * math.sin(math.radians(60 * k))) for k in range(6)]

    def rotor_extra(ax):
        arrow(ax, (70, 18), (70, -18), LOAD, lw=2.2)
        ax.text(74, 0, "pad force", color=LOAD, va="center", fontsize=11)
        ax.add_patch(Circle((0, 0), 70, fill=False, ec=GRAY, lw=0.6, ls=":"))
        legend_vectors(ax, -95, 62, 11)

    # pad force on the rotor at (70, 0) along -y: moment about the hub = -Fpad*70
    pattern_vectors("l34-ex2-shear-vectors", rotor_bolts, (0, -Fpad), -Fpad * 70,
                    scale=0.012, ring=22, extra=rotor_extra)

    # Homework 11 drawings
    hanger("hw11-p1-hanger")
    bracket("hw11-p3-bracket")

    # Key figures
    At10 = 58.0
    kbh = k_bolt(10, At10, E_STEEL, 28, 40, 26) / 1000
    kmh = k_members_same(E_STEEL, 10, 28) / 1000
    joint_diagram("key-p1-joint-diagram", kbh, kmh, 0.75 * At10 * 650 / 1000, 10.0)
    Cr = 280 / (280 + 1100)
    joint_diagram("key-p2-joint-diagram", 280.0, 1100.0, 0.75 * 36.6 * 830 / 1000, 8.0)
    goodman("key-p2-goodman", 162, 1040, 0.75 * 830, Cr * 8000 / (2 * 36.6))
    br_bolts = [(x, y) for x in (-50, 50) for y in (-75, 75)]

    def br_extra(ax):
        legend_vectors(ax, -150, -100, 18)

    pattern_vectors("key-p3-shear-vectors", br_bolts, (0, -15000), -15000 * 400,
                    scale=0.0042, extra=br_extra)
