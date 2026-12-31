#!/usr/bin/env python3
"""Figures and GIFs for the shear and moment sign-convention follow-up page
(canvas-live/pages/shear-and-moment-sign-convention.md).

Run from anywhere:  python gitbuilding/_shared/static/shear-moment-signs/make_sign_figures.py

One parametric beam solver draws every example the same way: a loading
panel with the supports, the applied loads and the reactions in their true
directions, then V(x), then M(x), aligned on one x axis. Each example gets a
PNG of the finished diagrams and a GIF that builds them in the order the
course teaches: loads, reactions, V walked left to right one segment at a
time, M as the running area under V.

Conventions (Shigley Figure 3-3, the Lecture 3 recording): positive V acts
up on the left face of a slice and down on the right face; positive M sags.
Internally every force is signed up-positive and V(x) and M(x) come from the
left piece: V = sum of the upward forces left of the cut, M = sum of
(upward force) x (distance to the cut) plus the integral of the distributed
load, minus any counterclockwise couple on the left piece.

Every text call keeps under five words (scripts/check_figure_captions.py);
the sentences live on the page. check_layout() fails the build if any two
labels overlap, the same test the Mohr's circle figures use.
"""
from __future__ import annotations

import io
import math
from dataclasses import dataclass, field
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

OUT = Path(__file__).resolve().parent
INK = "#111827"
DIM = "#6b7280"
LOAD = "#1d4ed8"
REACT = "#b91c1c"
FILL = "#e5e7eb"
FS = 11
plt.rcParams.update({"font.size": FS, "font.family": "DejaVu Sans", "savefig.facecolor": "white"})


# ----------------------------------------------------------------------------- model
@dataclass
class Beam:
    name: str
    L: float
    supports: list  # [(x, "pin" | "roller" | "fixed")]
    point_loads: list = field(default_factory=list)  # [(x, F)] up positive
    udl: list = field(default_factory=list)  # [(x0, x1, w)] w up positive, uniform
    fu: str = "kN"  # force unit
    fm: str = "kN·m"  # moment unit
    lu: str = "m"  # length unit
    labels: dict = field(default_factory=dict)  # x -> letter
    reactions: dict = field(default_factory=dict)  # filled by solve()

    def solve(self) -> None:
        fsum = sum(F for _, F in self.point_loads) + sum(w * (x1 - x0) for x0, x1, w in self.udl)
        kinds = [k for _, k in self.supports]
        if "fixed" in kinds:
            xf = next(x for x, k in self.supports if k == "fixed")
            mom = sum(F * (x - xf) for x, F in self.point_loads)
            mom += sum(w * ((x1 - xf) ** 2 - (x0 - xf) ** 2) / 2 for x0, x1, w in self.udl)
            self.reactions = {"R": {xf: -fsum}, "C": {xf: -mom}}  # C counterclockwise positive
        else:
            (x1s, _), (x2s, _) = sorted(self.supports)[:2]
            mom = sum(F * (x - x1s) for x, F in self.point_loads)
            mom += sum(w * ((b - x1s) ** 2 - (a - x1s) ** 2) / 2 for a, b, w in self.udl)
            r2 = -mom / (x2s - x1s)
            r1 = -fsum - r2
            self.reactions = {"R": {x1s: r1, x2s: r2}, "C": {}}

    def forces(self) -> list:
        """Every point force on the beam, reactions included, as (x, F) up positive."""
        return sorted(self.point_loads + list(self.reactions["R"].items()))

    def V(self, x: float) -> float:
        v = sum(F for xi, F in self.forces() if xi < x)
        for x0, x1, w in self.udl:
            v += w * max(0.0, min(x, x1) - x0)
        return v

    def M(self, x: float) -> float:
        m = sum(F * (x - xi) for xi, F in self.forces() if xi < x)
        for x0, x1, w in self.udl:
            b = min(x, x1)
            if b > x0:
                m += w * ((x - x0) ** 2 - (x - b) ** 2) / 2
        for xc, C in self.reactions["C"].items():
            if xc < x or math.isclose(xc, x):
                m -= C
        return m

    def breaks(self) -> list:
        xs = {0.0, self.L} | {x for x, _ in self.forces()} | {x for x0, x1, _ in self.udl for x in (x0, x1)}
        return sorted(xs)

    def segments(self) -> list:
        b = self.breaks()
        return [(b[i], b[i + 1]) for i in range(len(b) - 1) if b[i + 1] - b[i] > 1e-9]


def curve(beam: Beam, fn, x0: float, x1: float, n: int = 60):
    eps = 1e-9 * max(1.0, beam.L)
    xs = np.linspace(x0 + eps, x1 - eps, n)
    return xs, np.array([fn(x) for x in xs])


# ----------------------------------------------------------------------------- drawing helpers
def arrow(ax, tail, tip, color, lw=2.0):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", mutation_scale=15, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=6))


def curl(ax, center, r, clockwise, color, lw=1.8, head=15):
    """Three-quarter arc with a head at its end: clockwise ends at the lower right,
    counterclockwise at the lower left, so the two senses cannot be confused."""
    t0, t1 = (200, -70) if clockwise else (-20, 250)
    th = np.radians(np.linspace(t0, t1, 40))
    xs, ys = center[0] + r * np.cos(th), center[1] + r * np.sin(th)
    ax.plot(xs[:-3], ys[:-3], color=color, lw=lw, zorder=6, solid_capstyle="round")
    ax.add_patch(FancyArrowPatch((xs[-4], ys[-4]), (xs[-1], ys[-1]), arrowstyle="-|>", mutation_scale=head,
                                 lw=lw, color=color, shrinkA=0, shrinkB=0, zorder=7))


def snap(v: float) -> float:
    """Floating-point residue at a free end reads as a wrong answer; zero it.

    The cut is evaluated a hair inside each segment, so an end value carries
    (force) x (that hair); 1e-3 of a unit is far below anything a diagram shows."""
    return 0.0 if abs(v) < 1e-3 else round(v, 4)


def fmt(v: float, unit: str) -> str:
    return f"{abs(snap(v)):g} {unit}"


def signed(v: float, unit: str) -> str:
    v = snap(v)
    sign = "+" if v > 0 else "−" if v < 0 else ""
    return f"{sign}{abs(v):g} {unit}"


def draw_support(ax, x, kind, y0, h):
    if kind == "fixed":
        side = -1 if x < 1e-9 else 1
        ax.plot([x, x], [y0 - h, y0 + h], color=INK, lw=1.6, zorder=5)
        for k in range(7):
            yk = y0 - h + 2 * h * k / 6
            ax.plot([x, x + side * 0.05 * h * 6], [yk, yk - 0.4 * h], color=INK, lw=0.8, zorder=5)
        return
    tri = [(x, y0), (x - 0.5 * h, y0 - h), (x + 0.5 * h, y0 - h)]
    ax.add_patch(Polygon(tri, closed=True, fc="white", ec=INK, lw=1.3, zorder=5))
    if kind == "roller":
        r = 0.12 * h
        for dx in (-0.25 * h, 0.25 * h):
            ax.add_patch(Circle((x + dx, y0 - h - r), r, fc="white", ec=INK, lw=1.1, zorder=5))
        yb = y0 - h - 2 * r
    else:
        yb = y0 - h
    ax.plot([x - 0.7 * h, x + 0.7 * h], [yb, yb], color=INK, lw=1.2, zorder=5)


def loading_panel(ax, beam: Beam, show_reactions: bool, xpad: float):
    """Beam with supports, loads and (optionally) reactions, in true directions."""
    L = beam.L
    h = 0.05 * L
    ax.add_patch(Rectangle((0, -h / 2), L, h, fc=FILL, ec=INK, lw=1.2, zorder=4))
    a = 0.28 * L  # arrow length in x units, panel is not equal-aspect
    for x, kind in beam.supports:
        draw_support(ax, x, kind, -h / 2, 0.12 * L)
    for x0, x1, w in beam.udl:
        n = max(4, int(round((x1 - x0) / L * 12)))
        for xk in np.linspace(x0, x1, n + 1):
            arrow(ax, (xk, h / 2 + 0.55 * a), (xk, h / 2), LOAD, lw=1.2) if w < 0 else arrow(ax, (xk, -h / 2 - 0.55 * a), (xk, -h / 2), LOAD, lw=1.2)
        ax.plot([x0, x1], [h / 2 + 0.55 * a] * 2 if w < 0 else [-h / 2 - 0.55 * a] * 2, color=LOAD, lw=1.2)
        ax.text((x0 + x1) / 2, h / 2 + 0.62 * a, f"w = {abs(w):g} {beam.fu}/{beam.lu}", color=LOAD, ha="center", va="bottom", fontsize=FS - 1)
    for x, F in beam.point_loads:
        if F < 0:
            arrow(ax, (x, h / 2 + a), (x, h / 2), LOAD)
            ax.text(x + 0.015 * L, h / 2 + a, fmt(F, beam.fu), color=LOAD, ha="left", va="top", fontsize=FS - 1)
        else:
            arrow(ax, (x, -h / 2 - a), (x, -h / 2), LOAD)
            ax.text(x + 0.015 * L, -h / 2 - a, fmt(F, beam.fu), color=LOAD, ha="left", va="bottom", fontsize=FS - 1)
    if show_reactions:
        for x, R in beam.reactions["R"].items():
            if R > 0:
                arrow(ax, (x, -h / 2 - a), (x, -h / 2), REACT)
                ax.text(x + 0.015 * L, -h / 2 - a, fmt(R, beam.fu) + " up", color=REACT, ha="left", va="bottom", fontsize=FS - 1)
            elif R < 0:
                arrow(ax, (x, -h / 2), (x, -h / 2 - a), REACT)
                ax.text(x + 0.015 * L, -h / 2 - a, fmt(R, beam.fu) + " down", color=REACT, ha="left", va="top", fontsize=FS - 1)
        for x, C in beam.reactions["C"].items():
            side = 1 if x < 1e-9 else -1
            curl(ax, (x + side * 0.09 * L, h / 2 + 0.55 * a), 0.05 * L, clockwise=C < 0, color=REACT)
            ax.text(x + side * 0.16 * L, h / 2 + 0.55 * a, fmt(C, beam.fm), color=REACT, ha="left" if side > 0 else "right", va="center", fontsize=FS - 1)
    for x, name in beam.labels.items():
        ax.text(x, -h / 2 - 1.55 * a, name, color=INK, ha="center", va="top", fontsize=FS, fontweight="bold")
    # Room on the right for a reaction label at the last support ("3 kN up"):
    # the frames are saved at a fixed size, so a label past the edge is cut off.
    ax.set_xlim(-xpad, L + 2.6 * xpad)
    ax.set_ylim(-1.9 * a, 1.6 * a)
    ax.axis("off")


def diagram_panel(ax, beam: Beam, fn, upto: int, unit: str, ylabel: str, ylim, label_fn):
    """Draw fn over the first `upto` segments, with the vertical jumps between them."""
    segs = beam.segments()
    prev_end = None
    for k, (x0, x1) in enumerate(segs[:upto]):
        xs, ys = curve(beam, fn, x0, x1)
        ax.plot(xs, ys, color=INK, lw=2.0, zorder=5)
        ax.fill_between(xs, ys, 0, color=LOAD, alpha=0.12, lw=0)
        start = fn(x0 + 1e-9 * max(1.0, beam.L))
        if prev_end is None:
            ax.plot([x0, x0], [0, start], color=INK, lw=2.0, zorder=5)
        elif abs(start - prev_end) > 1e-9:
            ax.plot([x0, x0], [prev_end, start], color=INK, lw=2.0, zorder=5)
        prev_end = fn(x1 - 1e-9 * max(1.0, beam.L))
        label_fn(ax, k, x0, x1, xs, ys)
    if upto >= len(segs) and prev_end is not None and abs(prev_end) > 1e-9:
        ax.plot([beam.L, beam.L], [prev_end, 0], color=INK, lw=2.0, zorder=5)
        if fn == beam.V:  # bound methods compare equal, never identical; the closure check is the teaching point
            ax.annotate("closes to 0", (beam.L, 0), xytext=(6, 6 if prev_end < 0 else -6), textcoords="offset points",
                        ha="left", va="bottom" if prev_end < 0 else "top", color=REACT, fontsize=FS - 1)
    ax.axhline(0, color=DIM, lw=0.9)
    ax.set_ylabel(ylabel)
    ax.set_ylim(*ylim)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)


def v_label(beam: Beam, unit: str):
    def f(ax, k, x0, x1, xs, ys):
        if abs(ys[0] - ys[-1]) < 1e-9:  # flat: one value
            v = ys[0]
            ax.annotate(f"V = {signed(v, unit)}", ((x0 + x1) / 2, v), xytext=(0, 6 if v >= 0 else -6),
                        textcoords="offset points", ha="center", va="bottom" if v >= 0 else "top", color=INK, fontsize=FS - 1)
        else:  # sloped: both ends, and the zero crossing if there is one
            ax.annotate(signed(ys[0], unit), (xs[0], ys[0]), xytext=(4, 6), textcoords="offset points", ha="left", va="bottom", color=INK, fontsize=FS - 1)
            ax.annotate(signed(ys[-1], unit), (xs[-1], ys[-1]), xytext=(-4, -6), textcoords="offset points", ha="right", va="top", color=INK, fontsize=FS - 1)
            if ys[0] * ys[-1] < 0:
                xz = x0 + (x1 - x0) * ys[0] / (ys[0] - ys[-1])  # linear V: exact
                ax.plot([xz], [0], marker="o", color=REACT, ms=6, zorder=7)
                ax.annotate(f"x = {xz:g} {beam.lu}", (xz, 0), xytext=(6, 8), textcoords="offset points", ha="left", va="bottom", color=REACT, fontsize=FS - 1)
    return f


def m_label(beam: Beam, unit: str):
    def f(ax, k, x0, x1, xs, ys):
        start, end = ys[0], ys[-1]
        if k == 0 and abs(snap(start)) > 0:  # a wall moment
            ax.annotate(f"M = {signed(start, unit)}", (xs[0], start), xytext=(4, -8 if start <= 0 else 8),
                        textcoords="offset points", ha="left", va="top" if start <= 0 else "bottom", color=INK, fontsize=FS - 1)
        ax.annotate(f"M = {signed(end, unit)}", (xs[-1], end), xytext=(-4, -8 if end <= 0 else 8),
                    textcoords="offset points", ha="right", va="top" if end <= 0 else "bottom", color=INK, fontsize=FS - 1)
        # an interior extreme sits where V crosses zero; V is linear inside a
        # segment (uniform load), so the crossing and the exact M there follow.
        eps = 1e-9 * max(1.0, beam.L)
        v0, v1 = beam.V(x0 + eps), beam.V(x1 - eps)
        if v0 * v1 < 0:
            xz = x0 + (x1 - x0) * v0 / (v0 - v1)
            mz = beam.M(xz)
            ax.plot([xz], [mz], marker="o", color=REACT, ms=6, zorder=7)
            ax.annotate(f"M = {signed(mz, unit)}", (xz, mz), xytext=(0, 8 if mz > 0 else -8),
                        textcoords="offset points", ha="center", va="bottom" if mz > 0 else "top", color=INK, fontsize=FS - 1)
        # where M changes sign inside a segment (the fiber in tension swaps
        # sides), mark the zero: M is quadratic at most here, so bisect.
        if snap(ys[0]) * snap(end) < 0 or (abs(snap(ys[0])) == 0 and any(snap(y) * snap(end) < 0 for y in ys[1:-1])):
            lo, hi = x0 + eps, x1 - eps
            if beam.M(lo) * beam.M(hi) < 0:
                for _ in range(60):
                    mid = (lo + hi) / 2
                    if beam.M(lo) * beam.M(mid) <= 0:
                        hi = mid
                    else:
                        lo = mid
                xm = (lo + hi) / 2
                ax.plot([xm], [0], marker="o", color=REACT, ms=6, zorder=7)
                ax.annotate(f"M = 0, x = {xm:g} {beam.lu}", (xm, 0), xytext=(6, 8), textcoords="offset points", ha="left", va="bottom", color=REACT, fontsize=FS - 1)
        elif k > 0:
            v_in = beam.V(x0 + eps)
            # a sign change of M across the segment start is handled by the previous segment's end label
            _ = v_in
    return f


def check_layout(fig, axes) -> None:
    """Fail if any two text boxes intersect, or a text box crosses its axes' extent."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    problems = []
    for ax in axes:
        texts = [t for t in ax.texts if t.get_text().strip()]
        boxes = [(t.get_text(), t.get_window_extent(renderer)) for t in texts]
        limit = fig.bbox if not ax.axison else ax.get_window_extent(renderer)
        for i, (name_a, a) in enumerate(boxes):
            if not (a.x0 >= limit.x0 - 1 and a.x1 <= limit.x1 + 1 and a.y0 >= limit.y0 - 1 and a.y1 <= limit.y1 + 1):
                problems.append(f"crosses the axes extent: {name_a!r}")
            for name_b, b in boxes[i + 1:]:
                if a.overlaps(b):
                    problems.append(f"overlap: {name_a!r} and {name_b!r}")
    if problems:
        raise SystemExit("layout problems: " + "; ".join(problems))


# ----------------------------------------------------------------------------- one example
def render(beam: Beam, step: int, nseg: int, vlim, mlim, title: str | None):
    """step 0: loads only; 1: reactions; 2..1+nseg: V segments; 2+nseg..1+2nseg: M segments."""
    fig, (a0, a1, a2) = plt.subplots(3, 1, figsize=(7.2, 7.4), sharex=True,
                                     gridspec_kw={"height_ratios": [0.9, 1, 1], "hspace": 0.16,
                                                  "left": 0.12, "right": 0.98, "top": 0.97, "bottom": 0.08})
    xpad = 0.08 * beam.L
    loading_panel(a0, beam, show_reactions=step >= 1, xpad=xpad)
    v_up = max(0, min(nseg, step - 1))
    m_up = max(0, min(nseg, step - 1 - nseg))
    diagram_panel(a1, beam, beam.V, v_up, beam.fu, f"V ({beam.fu})", vlim, v_label(beam, beam.fu))
    diagram_panel(a2, beam, beam.M, m_up, beam.fm, f"M ({beam.fm})", mlim, m_label(beam, beam.fm))
    a2.set_xlabel(f"x ({beam.lu})")
    a2.set_xticks(beam.breaks())
    if title:
        a0.text(0.0, 1.0, title, transform=a0.transAxes, ha="left", va="top", color=INK, fontsize=FS + 1)
    fig.align_ylabels((a1, a2))
    check_layout(fig, [a0, a1, a2])
    return fig


def limits(beam: Beam):
    xs = np.linspace(0, beam.L, 400)
    eps = 1e-9 * max(1.0, beam.L)
    v = [beam.V(x + eps) for x in xs] + [beam.V(x - eps) for x in xs[1:]]
    m = [beam.M(x) for x in xs]
    def lim(vals):
        lo, hi = min(vals + [0]), max(vals + [0])
        pad = 0.35 * (hi - lo or 1.0)
        return (lo - pad, hi + pad)
    return lim(v), lim(m)


def build(beam: Beam, duration_ms: int = 1700) -> None:
    beam.solve()
    nseg = len(beam.segments())
    vlim, mlim = limits(beam)
    steps = ["1. Loads and supports", "2. Reactions"] + ["3. V, left to right"] * nseg + ["4. M, area under V"] * nseg
    # Every frame is saved at the same fixed canvas (no tight bounding box):
    # PIL crops later frames to the first frame's size, which is how "3 kN up"
    # lost its "up" in the first cut of these GIFs.
    frames = []
    stills = {0: 1, 1: 2, 1 + nseg: 3, 1 + 2 * nseg: 4}  # frame index -> step still number
    for k, label in enumerate(steps):
        fig = render(beam, k, nseg, vlim, mlim, label)
        buf = io.BytesIO()
        fig.savefig(buf, dpi=100, format="png")
        plt.close(fig)
        if k in stills:
            # The still sits behind a <summary> line that already names the
            # step, so it carries no step heading of its own.
            fig = render(beam, k, nseg, vlim, mlim, None)
            fig.savefig(OUT / f"{beam.name}-step-{stills[k]}.png", dpi=150)
            plt.close(fig)
        buf.seek(0)
        frames.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE, colors=128))
    assert len({f.size for f in frames}) == 1, "GIF frames differ in size"
    durations = [duration_ms] * (len(frames) - 1) + [duration_ms * 2]
    frames[0].save(OUT / f"{beam.name}.gif", save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=False)
    fig = render(beam, len(steps) - 1, nseg, vlim, mlim, None)
    fig.savefig(OUT / f"{beam.name}.png", dpi=170)
    plt.close(fig)
    r = beam.reactions
    print(f"{beam.name}: reactions {r['R']} couples {r['C']}; V at breaks",
          [round(beam.V(x + 1e-9), 4) for x in beam.breaks()[:-1]], "; M at breaks",
          [round(beam.M(x), 4) for x in beam.breaks()])


# ----------------------------------------------------------------------------- the sign-convention slices
def slice_(ax, cx, cy, w, h, v_positive, m_positive, title, sub):
    ax.add_patch(Rectangle((cx - w / 2, cy - h / 2), w, h, fc=FILL, ec=INK, lw=1.4, zorder=4))
    a = 0.36
    xl, xr = cx - w / 2 - 0.16, cx + w / 2 + 0.16
    s = 1 if v_positive else -1
    arrow(ax, (xl, cy - s * a), (xl, cy + s * a), REACT)
    arrow(ax, (xr, cy + s * a), (xr, cy - s * a), REACT)
    ax.text(xl - 0.08, cy, "V", color=REACT, ha="right", va="center", fontsize=FS)
    ax.text(xr + 0.08, cy, "V", color=REACT, ha="left", va="center", fontsize=FS)
    # Shigley Figure 3-3: positive M is clockwise on the left face of the
    # slice and counterclockwise on the right face; big heads, so the sense
    # reads at a glance.
    curl(ax, (cx - w / 2 + 0.05, cy + h / 2 + 0.48), 0.27, clockwise=m_positive, color=LOAD, lw=2.2, head=22)
    curl(ax, (cx + w / 2 - 0.05, cy + h / 2 + 0.48), 0.27, clockwise=not m_positive, color=LOAD, lw=2.2, head=22)
    ax.text(cx - w / 2 + 0.05, cy + h / 2 + 0.48, "M", color=LOAD, ha="center", va="center", fontsize=FS - 1)
    ax.text(cx + w / 2 - 0.05, cy + h / 2 + 0.48, "M", color=LOAD, ha="center", va="center", fontsize=FS - 1)
    ax.text(cx, cy + h / 2 + 0.95, title, color=INK, ha="center", va="bottom", fontsize=FS, fontweight="bold")
    ax.text(cx, cy - h / 2 - 0.55, sub, color=INK, ha="center", va="top", fontsize=FS - 1, linespacing=1.4)


def sign_convention_figure() -> None:
    """All four sign combinations, so no reader infers one of them cannot occur."""
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 7.0))
    axes = axes.ravel()
    for ax in axes:
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.6, 1.6)
        ax.set_ylim(-1.7, 1.9)
    slice_(axes[0], 0, 0, 1.4, 0.7, True, True, "V > 0, M > 0", "turns clockwise\nsags")
    slice_(axes[1], 0, 0, 1.4, 0.7, True, False, "V > 0, M < 0", "turns clockwise\nhogs")
    slice_(axes[2], 0, 0, 1.4, 0.7, False, True, "V < 0, M > 0", "turns counterclockwise\nsags")
    slice_(axes[3], 0, 0, 1.4, 0.7, False, False, "V < 0, M < 0", "turns counterclockwise\nhogs")
    check_layout(fig, list(axes))
    fig.savefig(OUT / "sign-convention.png", dpi=170, bbox_inches="tight")
    plt.close(fig)


# ----------------------------------------------------------------------------- the examples
BEAMS = [
    # Lecture 3's bracket: cantilever, 250 mm, 200 N at the tip.
    Beam("cantilever-tip-load", 0.25, [(0.0, "fixed")], point_loads=[(0.25, -200)], fu="N", fm="N·m",
         labels={0.0: "A (wall)", 0.125: "B", 0.25: "C"}),
    # Shigley Example 3-2 (2024 Release, p. 97): simply supported, 20 in, 200 lbf
    # at 4 in and 100 lbf at 10 in; the book finds R1 = 210 lbf, R2 = 90 lbf,
    # M = 840 lbf in at 4 in and 900 lbf in at 10 in. Both reactions up, V
    # starts positive, M sags.
    Beam("shigley-ex3-2", 20.0, [(0.0, "pin"), (20.0, "roller")], point_loads=[(4.0, -200), (10.0, -100)],
         fu="lbf", fm="lbf·in", lu="in", labels={0.0: "O", 4.0: "4 in", 10.0: "10 in", 20.0: "20 in"}),
    # Lecture 3's overhang: 2 kN/m on AB (4 m), 4 kN at C (2 m past the roller).
    Beam("overhang-distributed", 6.0, [(0.0, "pin"), (4.0, "roller")], point_loads=[(6.0, -4)], udl=[(0.0, 4.0, -2)],
         labels={0.0: "A", 4.0: "B", 6.0: "C"}),
    # Overhang with the load past the roller: the pin pulls down, V starts negative.
    Beam("overhang-tip-load", 3.0, [(0.0, "pin"), (2.0, "roller")], point_loads=[(3.0, -3)],
         labels={0.0: "A", 2.0: "B", 3.0: "C"}),
]


if __name__ == "__main__":
    sign_convention_figure()
    print("wrote sign-convention.png")
    for b in BEAMS:
        build(b)
        print("wrote", b.name + ".png and .gif")
