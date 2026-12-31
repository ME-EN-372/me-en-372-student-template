#!/usr/bin/env python3
"""Whiteboard frames and a slow GIF for the HW3 Problem 2 board example.

The board example is the composite-section question of Homework 3 Problem 2
(centroid, parallel-axis theorem, bending stress on a T-section) on a
different part with different numbers, so the homework answers are not on
the board: a cast-iron T-section bracket cantilevered 0.5 m from a wall with
8 kN at the tip. It adds the transverse shear stress at the neutral axis
(Lecture 6) and ends on three stress elements, which is where Lecture 8
(Mon Sep 21, 2026, combined loading) starts.

Same style and helpers as the HW2 Problem 1 board example
(canvas-weekly/Week 3/Homework/figures/make_p1_board_frames.py on branch
claude/hw2-p1-board-example-20260914). The page is mirrored in
canvas-live/pages/hw3-problem-2-on-the-board.md.

    python "canvas-weekly/Week 4/Homework/figures/make_p2_board_frames.py"

Outputs board-p2/frame-01.png ... and board-p2/board-p2.gif beside this
script. Requires matplotlib and Pillow.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

OUT = Path(__file__).resolve().parent / "board-p2"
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

# Marker colours.
INK = "#1c2f7a"      # blue marker: the working
BLACK = "#222222"    # black marker: the sketches
RED = "#b8312f"      # red marker: boxed answers
GREEN = "#1d7f45"    # green marker: checks
GHOST = "#8a93b8"    # what was carried over from the previous board
DIM = "#777777"

FS = 21              # body text, points at 100 dpi
FS_TITLE = 26
LINE = 0.52          # line pitch in inches

# --------------------------------------------------------------------------
# drawing helpers, all in inches on a 16 by 9 board
# --------------------------------------------------------------------------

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
    # marker tray along the bottom edge
    ax.add_patch(Rectangle((0.18, 0.0), 15.64, 0.16, fc="#d8d8d3", ec="none", zorder=0))
    return fig, ax


def write(ax, x, y, s, size=FS, color=INK, ha="left", va="top", **kw):
    return ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va, zorder=5, **kw)


def box_around(ax, fig, text_artist, color=RED, pad=0.12):
    """A hand-drawn box around an already-placed text artist."""
    fig.canvas.draw()
    bb = text_artist.get_window_extent(fig.canvas.get_renderer())
    (x0, y0), (x1, y1) = ax.transData.inverted().transform([[bb.x0, bb.y0], [bb.x1, bb.y1]])
    rect = Rectangle((x0 - pad, y0 - pad), (x1 - x0) + 2 * pad, (y1 - y0) + 2 * pad,
                     fill=False, ec=color, lw=2.6, zorder=4)
    ax.add_patch(sketchy(rect, scale=1.4, length=160, randomness=4))
    return rect


def extent(ax, fig, artist):
    """Data-coordinate bounding box of a placed artist: (x0, y0, x1, y1)."""
    fig.canvas.draw()
    bb = artist.get_window_extent(fig.canvas.get_renderer())
    (x0, y0), (x1, y1) = ax.transData.inverted().transform([[bb.x0, bb.y0], [bb.x1, bb.y1]])
    return x0, y0, x1, y1


def write_then_box(ax, fig, x, y, left, answer, size=FS, va="top", gap=0.14):
    """Write `left` at (x, y), then `answer` right after it in red, boxed.

    The answer is placed from the measured extent of what precedes it, so a
    fraction or a long line never leaves the box floating beside nothing.
    """
    lead = write(ax, x, y, left, size=size, va=va)
    x0, y0, x1, y1 = extent(ax, fig, lead)
    ans = write(ax, x1 + gap, (y0 + y1) / 2, answer, size=size, color=RED, va="center")
    box_around(ax, fig, ans)
    return lead, ans


def check_mark(ax, x, y, size=0.32, color=GREEN):
    xs = [x, x + 0.38 * size, x + size]
    ys = [y + 0.45 * size, y, y + size]
    line, = ax.plot(xs, ys, color=color, lw=3.2, solid_capstyle="round", zorder=5)
    sketchy(line, scale=1.2, length=120, randomness=3)


def write_then_check(ax, fig, x, y, s, size=FS, gap=0.25):
    """A green line of working with a tick placed after its measured end."""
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


def support(ax, x, y, s=0.22):
    tri = Polygon([[x, y], [x - s, y - s * 1.4], [x + s, y - s * 1.4]], closed=True,
                  fill=False, ec=BLACK, lw=2.2, zorder=3)
    ax.add_patch(sketchy(tri))
    line(ax, [x - 1.6 * s, x + 1.6 * s], [y - 1.4 * s, y - 1.4 * s], lw=2.0)


def dim(ax, x0, x1, y, text, color=DIM):
    line(ax, [x0, x1], [y, y], color=color, lw=1.6)
    for x in (x0, x1):
        line(ax, [x, x], [y - 0.1, y + 0.1], color=color, lw=1.6)
    write(ax, (x0 + x1) / 2, y - 0.06, text, size=FS - 3, color=color, ha="center", va="top")



# The problem's numbers, computed here so the frames cannot disagree with
# the page (the page quotes these same values).
F_N = 8000.0
L_MM = 500.0
BF, TF = 80.0, 20.0      # flange, on top
TW, HW = 20.0, 80.0      # web
H = HW + TF

V_N = F_N
M_NMM = F_N * L_MM
A_W, A_F = TW * HW, BF * TF
Y_W, Y_F = HW / 2, HW + TF / 2
YBAR = (A_W * Y_W + A_F * Y_F) / (A_W + A_F)
I_W = TW * HW**3 / 12 + A_W * (YBAR - Y_W) ** 2
I_F = BF * TF**3 / 12 + A_F * (Y_F - YBAR) ** 2
I_TOT = I_W + I_F
C_TOP, C_BOT = H - YBAR, YBAR
SIG_TOP = M_NMM * C_TOP / I_TOT
SIG_BOT = M_NMM * C_BOT / I_TOT
Q_NA = TW * YBAR * YBAR / 2
TAU_NA = V_N * Q_NA / (I_TOT * TW)


def numbers() -> dict:
    return {"M_Nmm": M_NMM, "ybar_mm": YBAR, "I_web_mm4": I_W, "I_flange_mm4": I_F, "I_mm4": I_TOT,
            "sigma_top_MPa": SIG_TOP, "sigma_bot_MPa": SIG_BOT, "Q_mm3": Q_NA, "tau_NA_MPa": TAU_NA}


def tsection(ax, cx, y0, k, color=BLACK):
    """The T outline, flange on top, bottom of the web at y0, k inches per mm."""
    pts = [[cx - k * TW / 2, y0], [cx + k * TW / 2, y0], [cx + k * TW / 2, y0 + k * HW],
           [cx + k * BF / 2, y0 + k * HW], [cx + k * BF / 2, y0 + k * H], [cx - k * BF / 2, y0 + k * H],
           [cx - k * BF / 2, y0 + k * HW], [cx - k * TW / 2, y0 + k * HW]]
    p = Polygon(pts, closed=True, fill=True, fc="#eeeeea", ec=color, lw=2.6, zorder=3)
    ax.add_patch(sketchy(p))


# board 1 ------------------------------------------------------------------

def b1_title(fig, ax):
    write(ax, 0.45, 8.62, "T-section bracket in bending", size=FS_TITLE, color=BLACK)
    line(ax, [0.45, 7.2], [8.05, 8.02], color=BLACK, lw=2.0)


def b1_given(fig, ax):
    y = 7.75
    write(ax, 0.45, y, "Given:", color=BLACK)
    rows = ["cast-iron bracket, cantilever, L = 500 mm",
            "F = 8 kN down at the tip",
            "flange 80 × 20 mm, on top",
            "web 20 × 80 mm"]
    for i, s in enumerate(rows):
        write(ax, 1.05, y - (i + 1) * LINE, s)


def b1_sketch(fig, ax):
    xw, xt, yb = 0.9, 4.6, 3.85
    line(ax, [xw, xw], [yb - 0.75, yb + 0.75], lw=3.2)
    for j in range(6):
        yy = yb - 0.7 + j * 0.27
        line(ax, [xw - 0.25, xw], [yy - 0.18, yy], lw=1.6, color=DIM)
    ax.add_patch(sketchy(Rectangle((xw, yb - 0.16), xt - xw, 0.32, fill=True, fc="#eeeeea", ec=BLACK, lw=2.4, zorder=3)))
    arrow(ax, (xt - 0.05, yb + 1.05), (xt - 0.05, yb + 0.2), color=INK, lw=2.6)
    write(ax, xt + 0.1, yb + 0.95, "F", color=INK, va="center")
    dim(ax, xw, xt, yb - 0.6, "L = 500 mm")
    k = 0.02
    cx, y0 = 6.3, yb - 1.0
    tsection(ax, cx, y0, k)
    write(ax, cx, y0 + k * H + 0.05, "80", size=FS - 4, color=DIM, ha="center", va="bottom")
    write(ax, cx + k * BF / 2 + 0.1, y0 + k * (HW + TF / 2), "20", size=FS - 4, color=DIM, va="center")
    write(ax, cx + k * TW / 2 + 0.12, y0 + k * HW / 2, "80", size=FS - 4, color=DIM, va="center")
    write(ax, cx, y0 - 0.05, "20", size=FS - 4, color=DIM, ha="center", va="top")


def b1_find(fig, ax):
    y = 2.2
    write(ax, 0.45, y, "Find:", color=BLACK)
    rows = [r"(a) $\bar{y}$ and I      (b) σ at the top and the bottom",
            r"(c) τ at the neutral axis"]
    for i, s in enumerate(rows):
        write(ax, 1.05, y - (i + 1) * LINE, s)


def b1_wall(fig, ax):
    x, y = 8.3, 8.0
    write(ax, x, y, "Cut at the wall:  V = F = 8 kN")
    write(ax, x, y - LINE, r"M = F L = (8000)(500) = 4×$10^6$ N·mm")
    write(ax, x, y - 2 * LINE, "hogging: top in tension, bottom in compression", size=FS - 3, color=DIM)


def b1_centroid(fig, ax):
    x, y = 8.3, 6.25
    write(ax, x, y, "(a) from the bottom of the web:", color=BLACK)
    write(ax, x + 0.6, y - LINE, r"web: A = 1600, y = 40;   flange: A = 1600, y = 90", size=FS - 3)
    write_then_box(ax, fig, x + 0.6, y - 2 * LINE,
                   r"$\bar{y} = \dfrac{ΣA\,y}{ΣA} = \dfrac{1600(40) + 1600(90)}{3200}$ =", "65 mm")


def b1_inertia(fig, ax):
    x, y = 8.3, 4.05
    write(ax, x, y, r"I = Σ ( b$h^3$/12 + A$d^2$ ),   d = 25 mm for both", color=BLACK)
    write(ax, x + 0.6, y - LINE, r"web:  20($80^3$)/12 + 1600($25^2$) = 1,853,333", size=FS - 2)
    write(ax, x + 0.6, y - 2 * LINE, r"flange:  80($20^3$)/12 + 1600($25^2$) = 1,053,333", size=FS - 2)
    write_then_box(ax, fig, x + 0.6, y - 3.1 * LINE, "I =", r"2.907×$10^6$ $\mathrm{mm^4}$")


# board 2 ------------------------------------------------------------------

def b2_carry(fig, ax):
    write(ax, 0.45, 8.62,
          r"V = 8 kN     M = 4×$10^6$ N·mm     $\bar{y}$ = 65 mm     I = 2.907×$10^6$ $\mathrm{mm^4}$",
          size=FS - 2, color=GHOST)
    line(ax, [0.45, 15.5], [8.1, 8.07], color="#c4c4bf", lw=1.6)


def b2_sigma(fig, ax):
    x, y = 0.45, 7.75
    write(ax, x, y, "(b) σ = M c / I", color=BLACK)
    write(ax, x + 0.6, y - LINE, "top:  c = 100 - 65 = 35 mm")
    write_then_box(ax, fig, x + 0.6, y - 2 * LINE, r"$σ = \dfrac{(4×10^6)(35)}{2.907×10^6}$ =", "48.2 MPa (T)")
    write(ax, x + 0.6, y - 3.6 * LINE, "bottom:  c = 65 mm")
    write_then_box(ax, fig, x + 0.6, y - 4.6 * LINE, r"$σ = \dfrac{(4×10^6)(65)}{2.907×10^6}$ =", "89.4 MPa (C)")


def b2_tau(fig, ax):
    x, y = 0.45, 4.25
    write(ax, x, y, "(c) τ = V Q / (I b)  at the neutral axis,  b = 20 mm", color=BLACK)
    write(ax, x + 0.6, y - LINE, r"Q = (20 · 65)(32.5) = 42,250 $\mathrm{mm^3}$")
    write_then_box(ax, fig, x + 0.6, y - 2 * LINE, r"$τ = \dfrac{(8000)(42,250)}{(2.907×10^6)(20)}$ =", "5.8 MPa")


def b2_picture(fig, ax):
    k = 0.02
    cx, y0 = 10.3, 5.75
    tsection(ax, cx, y0, k)
    yna = y0 + k * YBAR
    line(ax, [cx - 1.1, cx + 3.6], [yna, yna], color=DIM, lw=1.4, linestyle=(0, (6, 4)))
    write(ax, cx - 1.15, yna, "N.A.", size=FS - 4, color=DIM, ha="right", va="center")
    write(ax, cx - 1.0, (y0 + yna) / 2 - 0.2, "65", size=FS - 4, color=DIM, ha="right", va="center")
    write(ax, cx - 1.0, (yna + y0 + k * H) / 2 + 0.1, "35", size=FS - 4, color=DIM, ha="right", va="center")
    px, s = cx + 2.4, 1.3 / SIG_BOT
    line(ax, [px, px], [y0, y0 + k * H], color=DIM, lw=1.6)
    top = Polygon([[px, yna], [px + s * SIG_TOP, y0 + k * H], [px, y0 + k * H]], closed=True, fill=True,
                  fc="#f3d4d3", ec=RED, lw=2.0, zorder=2)
    bot = Polygon([[px, yna], [px - s * SIG_BOT, y0], [px, y0]], closed=True, fill=True,
                  fc="#d8e3f3", ec=INK, lw=2.0, zorder=2)
    ax.add_patch(sketchy(top))
    ax.add_patch(sketchy(bot))
    write(ax, px + s * SIG_TOP + 0.12, y0 + k * H, "48 T", size=FS - 3, color=RED, va="center")
    write(ax, px + 0.12, y0 + 0.05, "89 C", size=FS - 3, color=INK, va="center")


def element(ax, cx, cy, kind, label, color):
    h = 0.42
    ax.add_patch(sketchy(Rectangle((cx - h, cy - h), 2 * h, 2 * h, fill=False, ec=BLACK, lw=2.4, zorder=3)))
    if kind == "T":
        arrow(ax, (cx + h, cy), (cx + h + 0.55, cy), color=color)
        arrow(ax, (cx - h, cy), (cx - h - 0.55, cy), color=color)
    elif kind == "C":
        arrow(ax, (cx + h + 0.6, cy), (cx + h + 0.05, cy), color=color)
        arrow(ax, (cx - h - 0.6, cy), (cx - h - 0.05, cy), color=color)
    else:
        g = 0.13
        arrow(ax, (cx + h + g, cy - h), (cx + h + g, cy + h), color=color, scale=16)
        arrow(ax, (cx - h - g, cy + h), (cx - h - g, cy - h), color=color, scale=16)
        arrow(ax, (cx - h, cy + h + g), (cx + h, cy + h + g), color=color, scale=16)
        arrow(ax, (cx + h, cy - h - g), (cx - h, cy - h - g), color=color, scale=16)
    write(ax, cx, cy - h - 0.3, label, size=FS - 4, color=color, ha="center", va="top")


def b2_elements(fig, ax):
    write(ax, 8.6, 5.2, "Stress elements at the wall:", color=BLACK)
    element(ax, 9.7, 3.75, "T", "top: σ = 48", RED)
    element(ax, 12.1, 3.75, "S", "N.A.: τ = 5.8", GREEN)
    element(ax, 14.5, 3.75, "C", "bottom: σ = 89", INK)


def b2_close(fig, ax):
    x, y = 8.6, 2.35
    write(ax, x, y, "Which point is critical?", color=BLACK)
    write_then_check(ax, fig, x, y - LINE, "cast iron is weak in tension: flange on the tension side", size=FS - 4)
    write(ax, x, y - 2 * LINE, "F off-center adds a torque T: which element changes?", size=FS - 4)


def b2_answers(fig, ax):
    x, y = 0.45, 1.85
    write(ax, x, y, "Answers:", color=BLACK)
    t = write(ax, x + 1.9, y,
              "(a) 65 mm,  2.907×$10^6$ $\\mathrm{mm^4}$\n(b) 48.2 MPa T,  89.4 MPa C\n(c) 5.8 MPa",
              color=RED, linespacing=1.3, size=FS - 2)
    box_around(ax, fig, t, pad=0.14)


BOARD_1 = [b1_title, b1_given, b1_sketch, b1_find, b1_wall, b1_centroid, b1_inertia]
BOARD_2 = [b2_carry, b2_sigma, b2_tau, b2_picture, b2_elements, b2_close, b2_answers]

FRAMES = [
    ("Given", BOARD_1[:2]),
    ("Sketch", BOARD_1[:3]),
    ("Find", BOARD_1[:4]),
    ("Loads at the wall", BOARD_1[:5]),
    ("Part (a), the centroid", BOARD_1[:6]),
    ("Part (a), the moment of inertia", BOARD_1[:7]),
    ("Part (b), the bending stresses", BOARD_2[:2]),
    ("Part (c), the transverse shear stress", BOARD_2[:3]),
    ("The stress picture", BOARD_2[:4]),
    ("Three stress elements", BOARD_2[:5]),
    ("Which point is critical", BOARD_2[:6]),
    ("Answers", BOARD_2[:7]),
]

HOLD_S = 4.0
HOLD_END_S = 8.0     # the last frame of each board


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
    gif = OUT / "board-p2.gif"
    frames[0].save(gif, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=False)
    print(f"wrote {gif.name}: {len(frames)} frames, {sum(durations) / 1000:.0f} s per loop, {gif.stat().st_size / 1e6:.2f} MB")
    return gif


if __name__ == "__main__":
    for k_, v in numbers().items():
        print(f"{k_:16s} {v:,.3f}")
    build_gif(render_frames())
