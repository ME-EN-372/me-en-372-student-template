#!/usr/bin/env python3
"""Whiteboard frames and a slow GIF for HW3 Problem 4 on the board.

Homework 3 Problem 4 (canvas-weekly/Week 4/Homework/README.md): an L-shaped
breaker bar, handle a = 250 mm with F = 250 N straight down at its end,
shank d = 16 mm and b = 200 mm from the handle joint to the socket. At the
socket end of the shank: the load reduction (T, M, V), the two candidate
critical points, the numerical comparison that picks one, and sigma, tau,
sigma 1 and tau max there. Numbers follow homework-3-solutions.md, Problem 4,
and are computed here so the frames cannot disagree with the page.

This is the graded problem, so the page stays unpublished until the solution
guide releases. Same style and helpers as make_p2_board_frames.py beside this
script and the Shigley 3-53 board example under Week 4/Lecture Content. The
page is mirrored in canvas-live/pages/hw3-problem-4-on-the-board.md.

    python "canvas-weekly/Week 4/Homework/figures/make_p4_board_frames.py"

Outputs board-p4/frame-01.png ... and board-p4/board-p4.gif beside this
script. Requires matplotlib and Pillow.
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

OUT = Path(__file__).resolve().parent / "board-p4"
OUT.mkdir(exist_ok=True)

FONT = "Segoe Print"
plt.rcParams.update({
    "font.family": FONT,
    "mathtext.fontset": "custom",
    "mathtext.rm": FONT,
    "mathtext.it": FONT,
    "mathtext.bf": FONT,
    "mathtext.fallback": "cm",
})

INK = "#1c2f7a"
BLACK = "#222222"
RED = "#b8312f"
GREEN = "#1d7f45"
GHOST = "#8a93b8"
DIM = "#777777"

FS = 21
FS_TITLE = 26
LINE = 0.52


def sketchy(artist, scale=1.1, length=220.0, randomness=3.0):
    artist.set_sketch_params(scale=scale, length=length, randomness=randomness)
    return artist


def new_board():
    fig = plt.figure(figsize=(16, 9), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    ax.set_aspect("equal")
    ax.set_axis_off()
    fig.patch.set_facecolor("white")
    frame = FancyBboxPatch((0.18, 0.18), 15.64, 8.64, boxstyle="round,pad=0,rounding_size=0.18",
                           fc="#fdfdfb", ec="#c4c4bf", lw=3, zorder=0)
    ax.add_patch(frame)
    ax.add_patch(Rectangle((0.18, 0.0), 15.64, 0.16, fc="#d8d8d3", ec="none", zorder=0))
    return fig, ax


def write(ax, x, y, s, size=FS, color=INK, ha="left", va="top", **kw):
    return ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va, zorder=5, **kw)


def extent(ax, fig, artist):
    fig.canvas.draw()
    bb = artist.get_window_extent(fig.canvas.get_renderer())
    (x0, y0), (x1, y1) = ax.transData.inverted().transform([[bb.x0, bb.y0], [bb.x1, bb.y1]])
    return x0, y0, x1, y1


def box_around(ax, fig, text_artist, color=RED, pad=0.12):
    x0, y0, x1, y1 = extent(ax, fig, text_artist)
    rect = Rectangle((x0 - pad, y0 - pad), (x1 - x0) + 2 * pad, (y1 - y0) + 2 * pad,
                     fill=False, ec=color, lw=2.6, zorder=4)
    ax.add_patch(sketchy(rect, scale=1.4, length=160, randomness=4))
    return rect


def write_then_box(ax, fig, x, y, left, answer, size=FS, va="top", gap=0.14):
    lead = write(ax, x, y, left, size=size, va=va)
    x0, y0, x1, y1 = extent(ax, fig, lead)
    ans = write(ax, x1 + gap, (y0 + y1) / 2, answer, size=size, color=RED, va="center")
    box_around(ax, fig, ans)
    return lead, ans


def check_mark(ax, x, y, size=0.32, color=GREEN):
    xs = [x, x + 0.38 * size, x + size]
    ys = [y + 0.45 * size, y, y + size]
    ln, = ax.plot(xs, ys, color=color, lw=3.2, solid_capstyle="round", zorder=5)
    sketchy(ln, scale=1.2, length=120, randomness=3)


def write_then_check(ax, fig, x, y, s, size=FS, gap=0.25):
    t = write(ax, x, y, s, size=size, color=GREEN)
    x0, y0, x1, y1 = extent(ax, fig, t)
    check_mark(ax, x1 + gap, y0 + 0.02)
    return t


def arrow(ax, tail, tip, color=BLACK, lw=2.4, scale=22):
    a = FancyArrowPatch(tail, tip, arrowstyle="-|>", mutation_scale=scale, lw=lw,
                        color=color, zorder=5, shrinkA=0, shrinkB=0)
    ax.add_patch(sketchy(a, scale=1.0, length=200, randomness=2.5))
    return a


def line(ax, xs, ys, color=BLACK, lw=2.4, **kw):
    ln, = ax.plot(xs, ys, color=color, lw=lw, solid_capstyle="round", zorder=3, **kw)
    return sketchy(ln)


def circle(ax, c, r, color=BLACK, lw=2.6, **kw):
    circ = Circle(c, r, fill=False, ec=color, lw=lw, zorder=3, **kw)
    ax.add_patch(sketchy(circ, scale=1.0, length=260, randomness=2.5))
    return circ


def dim_along(ax, p0, p1, text, offset=(0, -0.3), color=DIM, size=FS - 4):
    (x0, y0), (x1, y1) = p0, p1
    ox, oy = offset
    line(ax, [x0 + ox, x1 + ox], [y0 + oy, y1 + oy], color=color, lw=1.6)
    for x, y in ((x0, y0), (x1, y1)):
        line(ax, [x, x + ox], [y, y + oy], color=color, lw=1.2, linestyle=(0, (3, 3)))
    write(ax, (x0 + x1) / 2 + ox * 1.35, (y0 + y1) / 2 + oy * 1.35, text, size=size, color=color,
          ha="center", va="center")


# --------------------------------------------------------------------------
# the problem's numbers
# --------------------------------------------------------------------------
F_N = 250.0
A_MM = 250.0          # handle arm
B_MM = 200.0          # shank, joint to socket
D_MM = 16.0

T_NMM = F_N * A_MM
M_NMM = F_N * B_MM
V_N = F_N
AREA = math.pi * D_MM**2 / 4
PID3 = math.pi * D_MM**3
TAU_V = 4 * V_N / (3 * AREA)
TAU_T = 16 * T_NMM / PID3
TAU_K = TAU_T + TAU_V
SIG_H = 32 * M_NMM / PID3
CENTER = SIG_H / 2
RADIUS = math.hypot(CENTER, TAU_T)
SIG1 = CENTER + RADIUS
SIG2 = CENTER - RADIUS
TAU_MAX = RADIUS


def numbers() -> dict:
    return {"T_Nmm": T_NMM, "M_Nmm": M_NMM, "V_N": V_N, "A_mm2": AREA, "pi_d3_mm3": PID3,
            "tau_V_MPa": TAU_V, "tau_T_MPa": TAU_T, "tau_K_MPa": TAU_K, "sigma_H_MPa": SIG_H,
            "center_MPa": CENTER, "R_MPa": RADIUS, "sigma1_MPa": SIG1, "sigma2_MPa": SIG2,
            "tau_max_MPa": TAU_MAX, "ratio_d_over_3a": D_MM / (3 * A_MM)}


# --------------------------------------------------------------------------
# board 1
# --------------------------------------------------------------------------


def b1_title(fig, ax):
    write(ax, 0.45, 8.62, "Breaker bar: which point on the shank is critical?", size=FS_TITLE, color=BLACK)
    line(ax, [0.45, 11.2], [8.05, 8.02], color=BLACK, lw=2.0)


def b1_given(fig, ax):
    y = 7.75
    write(ax, 0.45, y, "Given:", color=BLACK)
    rows = ["L-shaped breaker bar on a seized bolt",
            "handle a = 250 mm,  F = 250 N straight down at its end",
            "shank d = 16 mm solid steel,  b = 200 mm, joint to socket",
            "section: the socket end of the shank"]
    for i, s in enumerate(rows):
        write(ax, 1.05, y - (i + 1) * LINE, s, size=FS - 2)


# oblique sketch: shank along x, handle toward the viewer (+z, down-right), F down (-y)
K = 0.015
ZDIR = (0.62, -0.42)
ORIGIN = (1.55, 3.9)      # the socket end of the shank


def p3(x, y, z):
    ox, oy = ORIGIN
    return ox + K * x + K * z * ZDIR[0], oy + K * y + K * z * ZDIR[1]


def rod(ax, p_from, p_to, w, fc="#e4e6ee"):
    (x0, y0), (x1, y1) = p_from, p_to
    dx, dy = x1 - x0, y1 - y0
    n = math.hypot(dx, dy)
    nx, ny = -dy / n * w, dx / n * w
    poly = Polygon([[x0 + nx, y0 + ny], [x1 + nx, y1 + ny], [x1 - nx, y1 - ny], [x0 - nx, y0 - ny]],
                   closed=True, fill=True, fc=fc, ec=BLACK, lw=2.2, zorder=4)
    ax.add_patch(sketchy(poly))


def b1_sketch(fig, ax):
    ox, oy = ORIGIN
    # the fixed block with the bolt, at the socket end
    ax.add_patch(sketchy(Rectangle((ox - 0.75, oy - 0.55), 0.55, 1.1, fill=True, fc="#eeeeea",
                                    ec=BLACK, lw=2.4, zorder=2)))
    for j in range(5):
        yy = oy - 0.45 + j * 0.25
        line(ax, [ox - 0.72, ox - 0.25], [yy - 0.12, yy + 0.05], lw=1.3, color=DIM)
    # socket
    rod(ax, (ox - 0.2, oy), (ox + 0.25, oy), 0.2, fc="#d9dbe3")
    S, J = p3(0, 0, 0), p3(B_MM, 0, 0)
    H = p3(B_MM, 0, A_MM)
    rod(ax, (ox + 0.25, oy), J, K * D_MM / 2)
    rod(ax, J, H, K * D_MM / 2)
    rod(ax, (H[0] - 0.55 * ZDIR[0], H[1] - 0.55 * ZDIR[1]), H, 0.17, fc="#d9dbe3")   # grip
    write(ax, ox - 0.45, oy + 0.62, "socket end", size=FS - 5, color=BLACK, ha="center", va="bottom")
    write(ax, J[0] + 0.25, J[1] + 0.25, "joint", size=FS - 5, color=BLACK, va="bottom")
    write(ax, (S[0] + J[0]) / 2, oy + 0.2, "shank, d = 16", size=FS - 5, color=DIM, ha="center", va="bottom")
    write(ax, (J[0] + H[0]) / 2 - 0.45, (J[1] + H[1]) / 2 - 0.05, "handle", size=FS - 5, color=DIM,
          ha="right", va="center")
    # the force, straight down at the grip
    arrow(ax, (H[0], H[1] + 1.15), (H[0], H[1] + 0.22), color=INK, lw=2.6)
    write(ax, H[0] + 0.15, H[1] + 1.05, "F = 250 N", color=INK, va="center")
    dim_along(ax, (S[0], oy - K * D_MM / 2), (J[0], oy - K * D_MM / 2), "b = 200", offset=(0, -0.45))
    dim_along(ax, J, H, "a = 250", offset=(0.3, 0.45))
    tx, ty = 8.3, 3.2
    arrow(ax, (tx, ty), (tx + 0.65, ty), color=DIM, lw=1.8, scale=14)
    arrow(ax, (tx, ty), (tx, ty + 0.65), color=DIM, lw=1.8, scale=14)
    arrow(ax, (tx, ty), (tx + 0.65 * ZDIR[0], ty + 0.65 * ZDIR[1]), color=DIM, lw=1.8, scale=14)
    write(ax, tx + 0.75, ty, "x", size=FS - 4, color=DIM, va="center")
    write(ax, tx, ty + 0.75, "y", size=FS - 4, color=DIM, ha="center", va="bottom")
    write(ax, tx + 0.8 * ZDIR[0], ty + 0.8 * ZDIR[1] - 0.05, "z", size=FS - 4, color=DIM, ha="center", va="top")


def b1_find(fig, ax):
    y = 1.75
    write(ax, 0.45, y, "Find:", color=BLACK, size=FS - 2)
    write(ax, 1.55, y, "(a) T, M, V at the socket end   (b) the two candidate points and their stresses",
          size=FS - 5)
    write(ax, 1.55, y - 0.45, "(c) which one governs, with numbers   (d) σ, τ, σ1 and τmax there", size=FS - 5)


def b1_loads(fig, ax):
    x, y = 9.4, 7.75
    write(ax, x, y, "(a) carry F to the socket end:", color=BLACK)
    write(ax, x + 0.3, y - LINE, "the handle twists the shank:", size=FS - 3, color=BLACK)
    write_then_box(ax, fig, x + 0.6, y - 2 * LINE, "T = F a = 250(0.250) =", f"{T_NMM / 1000:.1f} N·m", size=FS - 1)
    write(ax, x + 0.3, y - 3.15 * LINE, "the shank's own length is the bending arm:", size=FS - 3, color=BLACK)
    write_then_box(ax, fig, x + 0.6, y - 4.15 * LINE, "M = F b = 250(0.200) =", f"{M_NMM / 1000:.0f} N·m", size=FS - 1)
    write_then_box(ax, fig, x + 0.6, y - 5.3 * LINE, "V = F =", f"{V_N:.0f} N", size=FS - 1)
    write_then_check(ax, fig, x + 0.3, y - 6.4 * LINE, "a goes with T, b goes with M", size=FS - 4)


def b1_candidates(fig, ax):
    x, y = 9.4, 3.9
    write(ax, x, y, "(b) two candidates on the section:", color=BLACK)
    write(ax, x + 0.3, y - LINE, "H, top and bottom:  σ = 32M/π$d^3$ and τ = 16T/π$d^3$,", size=FS - 5)
    write(ax, x + 0.6, y - 1.8 * LINE, "no transverse shear there", size=FS - 5)
    write(ax, x + 0.3, y - 2.7 * LINE, "K, on the neutral axis:  τ = 16T/π$d^3$ + 4V/3A,", size=FS - 5)
    write(ax, x + 0.6, y - 3.5 * LINE, "σ = 0 there", size=FS - 5)
    # end view of the shank with H and K marked
    cx, cy, r = 14.75, 1.35, 0.5
    circle(ax, (cx, cy), r)
    line(ax, [cx - 1.15 * r, cx + 1.15 * r], [cy, cy], color=DIM, lw=1.4, linestyle=(0, (6, 4)))
    for px, py, lab, dx, dy in ((cx, cy + r, "H", 0.0, 0.14), (cx, cy - r, "H", 0.0, -0.4),
                                (cx - r, cy, "K", -0.4, 0.0), (cx + r, cy, "K", 0.16, 0.0)):
        ax.add_patch(Circle((px, py), 0.08, fc=RED, ec=RED, zorder=6))
        write(ax, px + dx, py + dy, lab, size=FS - 5, color=RED, ha="left" if dx > 0 else "center",
              va="bottom" if dy > 0 else "top" if dy < 0 else "center")


def b1_section(fig, ax):
    y = 0.85
    write(ax, 0.45, y, "section:", color=BLACK, size=FS - 2)
    write(ax, 1.9, y, rf"A = π$d^2$/4 = {AREA:.1f} $\mathrm{{mm^2}}$,   π$d^3$ = {PID3:,.0f} $\mathrm{{mm^3}}$",
          size=FS - 4)


# --------------------------------------------------------------------------
# board 2
# --------------------------------------------------------------------------


def b2_carry(fig, ax):
    write(ax, 0.45, 8.62,
          rf"T = {T_NMM / 1000:.1f} N·m     M = {M_NMM / 1000:.0f} N·m     V = {V_N:.0f} N     d = 16 mm     "
          rf"A = {AREA:.1f} $\mathrm{{mm^2}}$     π$d^3$ = {PID3:,.0f} $\mathrm{{mm^3}}$",
          size=FS - 4, color=GHOST)
    line(ax, [0.45, 15.5], [8.1, 8.07], color="#c4c4bf", lw=1.6)


def b2_compare(fig, ax):
    x, y = 0.45, 7.75
    write(ax, x, y, "(c) at K, the two shears:", color=BLACK)
    write_then_box(ax, fig, x + 0.6, y - LINE,
                   rf"$τ_V = \dfrac{{4V}}{{3A}} = \dfrac{{4(250)}}{{3({AREA:.1f})}}$ =", f"{TAU_V:.2f} MPa", size=FS - 1)
    write_then_box(ax, fig, x + 0.6, y - 2.5 * LINE,
                   rf"$τ_T = \dfrac{{16T}}{{πd^3}} = \dfrac{{16(62{{,}}500)}}{{{PID3:,.0f}}}$ =", f"{TAU_T:.1f} MPa",
                   size=FS - 1)
    write(ax, x + 0.6, y - 4.0 * LINE, f"K is pure shear, τ = {TAU_K:.1f} MPa:  σ1 = τmax = {TAU_K:.1f} MPa",
          size=FS - 4)
    write_then_check(ax, fig, x + 0.6, y - 4.85 * LINE,
                     f"transverse shear adds {100 * TAU_V / TAU_T:.1f}%; finish the comparison anyway", size=FS - 5)


def b2_h(fig, ax):
    x, y = 0.45, 4.75
    write(ax, x, y, "(d) at H, bending plus torsion:", color=BLACK)
    write_then_box(ax, fig, x + 0.6, y - LINE,
                   rf"$σ = \dfrac{{32M}}{{πd^3}} = \dfrac{{32(50{{,}}000)}}{{{PID3:,.0f}}}$ =", f"{SIG_H:.1f} MPa",
                   size=FS - 1)
    write_then_box(ax, fig, x + 0.6, y - 2.5 * LINE, "τ = 16T/π$d^3$ =", f"{TAU_T:.1f} MPa", size=FS - 1)


def element(ax, cx, cy, sig, tau):
    h = 0.45
    ax.add_patch(sketchy(Rectangle((cx - h, cy - h), 2 * h, 2 * h, fill=True, fc="#f7f7f3", ec=BLACK,
                                    lw=2.4, zorder=3)))
    arrow(ax, (cx + h, cy), (cx + h + 0.7, cy), color=RED)
    arrow(ax, (cx - h, cy), (cx - h - 0.7, cy), color=RED)
    g = 0.14
    arrow(ax, (cx + h + g, cy - h), (cx + h + g, cy + h), color=INK, scale=16)
    arrow(ax, (cx - h - g, cy + h), (cx - h - g, cy - h), color=INK, scale=16)
    arrow(ax, (cx - h, cy + h + g), (cx + h, cy + h + g), color=INK, scale=16)
    arrow(ax, (cx + h, cy - h - g), (cx - h, cy - h - g), color=INK, scale=16)
    write(ax, cx + h + 0.8, cy + 0.02, f"σ = {sig:.1f}", size=FS - 5, color=RED, va="center")
    write(ax, cx, cy + h + 0.3, f"τ = {tau:.1f}", size=FS - 5, color=INK, ha="center", va="bottom")
    write(ax, cx, cy - h - 0.3, "σ = 0 on the free surface", size=FS - 6, color=DIM, ha="center", va="top")


def b2_element(fig, ax):
    write(ax, 0.45, 2.45, "element at H:", color=BLACK, size=FS - 4)
    element(ax, 1.6, 1.25, SIG_H, TAU_T)


def b2_mohr(fig, ax):
    x0, y0 = 10.15, 4.8
    s = 0.024
    write(ax, 8.6, 7.75, "Mohr's circle at H:", color=BLACK)
    arrow(ax, (x0 + s * SIG2 - 0.6, y0), (x0 + s * SIG1 + 0.6, y0), color=DIM, lw=1.6, scale=12)
    arrow(ax, (x0, y0 - 2.6), (x0, y0 + 2.5), color=DIM, lw=1.6, scale=12)
    write(ax, x0 + s * SIG1 + 0.65, y0, "σ", size=FS - 3, color=DIM, va="center")
    write(ax, x0 - 0.12, y0 + 2.4, "τ", size=FS - 3, color=DIM, ha="right", va="center")
    cx = x0 + s * CENTER
    circle(ax, (cx, y0), s * RADIUS, color=INK)
    circle(ax, (x0 + s * SIG1 / 2, y0), s * SIG1 / 2, color=DIM, lw=1.4)
    circle(ax, (x0 + s * SIG2 / 2, y0), s * abs(SIG2) / 2, color=DIM, lw=1.4)
    px, py = x0 + s * SIG_H, y0 + s * TAU_T
    qx, qy = x0, y0 - s * TAU_T
    line(ax, [px, qx], [py, qy], color=INK, lw=1.8)
    for ppx, ppy in ((px, py), (qx, qy)):
        ax.add_patch(Circle((ppx, ppy), 0.07, fc=INK, ec=INK, zorder=6))
    write(ax, px + 0.15, py + 0.05, f"x face ({SIG_H:.1f}, {TAU_T:.1f})", size=FS - 6, color=INK, va="bottom")
    write(ax, qx + 0.2, qy - 0.12, f"y face (0, -{TAU_T:.1f})", size=FS - 6, color=INK, va="top")
    ax.add_patch(Circle((cx, y0), 0.06, fc=BLACK, ec=BLACK, zorder=6))
    write(ax, cx + 0.08, y0 - 0.12, f"C = {CENTER:.1f}", size=FS - 6, color=BLACK, va="top")
    for val, lab, ha, dx in ((SIG1, "σ1", "center", 0.0), (SIG2, "σ3", "right", -0.05)):
        ax.add_patch(Circle((x0 + s * val, y0), 0.08, fc=RED, ec=RED, zorder=6))
        write(ax, x0 + s * val + dx, y0 - 0.32, f"{lab} = {val:.1f}", size=FS - 5, color=RED, ha=ha, va="top")
    write(ax, x0 - 0.1, y0 + 0.55, "σ2 = 0", size=FS - 5, color=RED, ha="right", va="bottom")
    arrow(ax, (cx, y0), (cx, y0 + s * RADIUS), color=RED, lw=2.0, scale=14)
    write(ax, cx - 0.12, y0 + s * RADIUS * 0.55, f"τmax = R = {TAU_MAX:.1f}", size=FS - 5, color=RED,
          ha="right", va="center")
    write(ax, 8.8, 2.0, rf"C = σ/2 = {CENTER:.1f},   R = $\sqrt{{{CENTER:.1f}^2 + {TAU_T:.1f}^2}}$ = {RADIUS:.1f}",
          size=FS - 5)
    write(ax, 8.8, 1.5, f"σ1 = {SIG1:.1f} MPa,   σ3 = {SIG2:.1f} MPa,   τmax = {TAU_MAX:.1f} MPa", size=FS - 5)


def b2_verdict(fig, ax):
    x, y = 4.3, 2.45
    write(ax, x, y, "H or K?", color=BLACK)
    t = write(ax, x, y - 0.55,
              f"H: σ1 = {SIG1:.1f}, τmax = {TAU_MAX:.1f} MPa\nK: σ1 = {TAU_K:.1f}, τmax = {TAU_K:.1f} MPa\n"
              "H governs, on both measures",
              color=RED, linespacing=1.3, size=FS - 5)
    box_around(ax, fig, t, pad=0.14)


def b2_close(fig, ax):
    write(ax, 8.8, 0.85, r"$τ_V / τ_T$ = d / 3a = 2.1%:  when would K ever win?", size=FS - 5, color=BLACK)


BOARD_1 = [b1_title, b1_given, b1_sketch, b1_find, b1_loads, b1_candidates, b1_section]
BOARD_2 = [b2_carry, b2_compare, b2_h, b2_element, b2_mohr, b2_verdict, b2_close]

FRAMES = [
    ("Given", BOARD_1[:2]),
    ("Sketch", BOARD_1[:3]),
    ("Find", BOARD_1[:4]),
    ("Part (a), the load reduction", BOARD_1[:5]),
    ("Part (b), the two candidates", BOARD_1[:6]),
    ("Section properties", BOARD_1[:7]),
    ("Part (c), the shears at K", BOARD_2[:2]),
    ("Part (d), the stresses at H", BOARD_2[:3]),
    ("The element at H", BOARD_2[:4]),
    ("Mohr's circle at H", BOARD_2[:5]),
    ("Which point governs", BOARD_2[:6]),
    ("Closing question", BOARD_2[:7]),
]

HOLD_S = 4.0
HOLD_END_S = 8.0


def render_frames() -> list[Path]:
    paths = []
    for n, (label, steps) in enumerate(FRAMES, 1):
        fig, ax = new_board()
        for step in steps:
            step(fig, ax)
        path = OUT / f"frame-{n:02d}.png"
        fig.savefig(path, dpi=100, facecolor="white")
        plt.close(fig)
        paths.append(path)
        print(f"wrote {path.name}: {label}")
    return paths


def build_gif(paths: list[Path]) -> Path:
    frames = []
    for p in paths:
        im = Image.open(p).convert("RGB")
        frames.append(im.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))
    board_ends = {5, len(FRAMES) - 1}
    durations = [int(1000 * (HOLD_END_S if i in board_ends else HOLD_S)) for i in range(len(frames))]
    gif = OUT / "board-p4.gif"
    frames[0].save(gif, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=False)
    print(f"wrote {gif.name}: {len(frames)} frames, {sum(durations) / 1000:.0f} s per loop, "
          f"{gif.stat().st_size / 1e6:.2f} MB")
    return gif


if __name__ == "__main__":
    for k_, v in numbers().items():
        print(f"{k_:18s} {v:,.3f}")
    build_gif(render_frames())
