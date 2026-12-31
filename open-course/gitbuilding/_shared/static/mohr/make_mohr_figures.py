#!/usr/bin/env python3
"""Mohr's circle figures and GIFs for the Canvas page "Mohr's circle follow-up".

Run from this directory:  python make_mohr_figures.py
Outputs PNG and GIF files alongside this script; gitbuilding/build_site.py
publishes this folder at https://me-en-372.github.io/me-en-372-student-template/static/mohr/
so the Canvas page can reference them by absolute URL.

Convention drawn: Shigley section 3-6, Figure 3-12. Normal stress along the
horizontal axis, tension to the right. Shear that turns the element
clockwise is positive and plots above the axis, counterclockwise negative
and below, so a rotation on the circle runs the same way as the rotation of
the element, and 2 phi on the circle is phi on the part. The x-face point is
(sigma_x, +tau_xy), the y-face point (sigma_y, -tau_xy); a normal stress keeps
its algebraic sign wherever it is plotted. The top of every circle is
tau_1 = +R and the bottom tau_2 = -R. "Clockwise" and "counterclockwise" are
never abbreviated, on the page or in the pixels.

The figures carry no title and no caption sentence (the style guide's rule:
captions are text on the page, never pixels): only axes, points, dimensions
and angle callouts. Where the page asks for a stress element, two small
element sketches sit beside the circle, the x face coloured to match its
point on the circle and the phi arc drawn in the same colour as the 2 phi arc.

Every figure is checked after drawing: no two text boxes may intersect and
none may cross its axes' extent (the script fails with a message if one
does), so a label collision cannot regress silently.

The two GIFs build a circle step by step, one short line of text per frame
inside the GIF. That text is there because the instructor asked for step
text in the frames; scripts/check_figure_captions.py scans
gitbuilding/*/make_*figure*.py, one directory shallower than this file, so
it does not reach here.

Style: textbook schematic. Black ink for geometry, gray for construction,
blue for the face points, red for the principal points. Every marker is
text-labeled, so colour is never the only carrier of meaning.
"""
from __future__ import annotations

import io
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Arc, Circle, Polygon  # noqa: E402
from PIL import Image  # noqa: E402

OUT = Path(__file__).resolve().parent
INK = "#111827"
DIM = "#6b7280"
FACE = "#1d4ed8"
PRIN = "#b91c1c"
FS = 11
plt.rcParams.update({"font.size": FS, "font.family": "DejaVu Sans"})


def _signed(v: float) -> str:
    return f"{v:+g}"


def _sense(v: float) -> str:
    return "clockwise" if v > 0 else ("counterclockwise" if v < 0 else "")


def check_layout(fig, axes) -> None:
    """Fail if any two text boxes intersect, or a text box crosses its axes' extent."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    problems = []
    for ax in axes:
        texts = [t for t in ax.texts if t.get_text().strip()]
        boxes = [(t.get_text(), t.get_window_extent(renderer)) for t in texts]
        # an inset with its axis off has no visible boundary, so its texts are checked against the figure
        limit = fig.bbox if not ax.axison else ax.get_window_extent(renderer)
        for i, (name_a, a) in enumerate(boxes):
            if not (a.x0 >= limit.x0 - 1 and a.x1 <= limit.x1 + 1 and a.y0 >= limit.y0 - 1 and a.y1 <= limit.y1 + 1):
                problems.append(f"crosses the axes extent: {name_a!r}")
            for name_b, b in boxes[i + 1:]:
                if a.overlaps(b):
                    problems.append(f"overlap: {name_a!r} with {name_b!r}")
    if problems:
        sys.exit("layout check failed:\n  " + "\n  ".join(problems))

def face_label(ax, c: float, r: float, px: float, py: float, name: str) -> None:
    """A two-line face-point label placed radially outward from the circle's centre."""
    sense = _sense(py)
    # three short lines: the name, the signed coordinates, the sense word, so the label stays narrower
    # than the circle
    coord = (f"({px:g}, {_signed(py)})" + chr(10) + sense) if sense else f"({px:g}, 0)"
    dx = px - c
    if dx > 0.05 * r:
        ha, xoff = "left", 8
    elif dx < -0.05 * r:
        ha, xoff = "right", -8
    else:
        ha, xoff = "center", 0
    if py > 0:
        va, yoff = "bottom", 6
    elif py < 0:
        va, yoff = "top", -6
    else:
        va, yoff = "center", 0
    ax.plot([px], [py], marker="o", color=FACE, ms=6)
    ax.annotate(name + chr(10) + coord, (px, py), xytext=(xoff, yoff), textcoords="offset points",
                color=FACE, ha=ha, va=va)


def tau_labels(ax, c: float, r: float, sx: float, sy: float, tcw: float) -> None:
    """tau_1 = +R at the top and tau_2 = -R at the bottom, each on the side away from the nearer face point."""
    ax.plot([c, c], [r, -r], marker="o", color=PRIN, ms=4, lw=0)
    top_x = sx if tcw > 0 else sy    # the face point above the axis
    bot_x = sy if tcw > 0 else sx    # the face point below the axis
    for (y, text, near_x, sign) in [(r, f"τ₁ = +R = {r:.1f}", top_x, 1), (-r, f"τ₂ = −R = −{r:.1f}", bot_x, -1)]:
        if abs(near_x - c) <= 0.05 * r:
            # the face point sits on the vertical diameter with its label outward, so the tau label goes
            # outside the circle to the upper (lower) left with a thin leader; inside the circle the
            # circle line ran through the text (the spindle figure, 2026-09-05)
            ax.annotate(text, (c, y), xytext=(c - 0.55 * r, sign * 0.95 * r), textcoords="data",
                        color=PRIN, ha="right", va="center",
                        arrowprops=dict(arrowstyle="-", color=PRIN, lw=0.6, shrinkA=2, shrinkB=3))
        elif near_x > c:
            ax.annotate(text, (c, y), xytext=(-8, 4 if sign > 0 else -4), textcoords="offset points",
                        color=PRIN, ha="right", va="bottom" if sign > 0 else "top")
        else:
            ax.annotate(text, (c, y), xytext=(8, 4 if sign > 0 else -4), textcoords="offset points",
                        color=PRIN, ha="left", va="bottom" if sign > 0 else "top")


def draw_element(ax, sx: float, sy: float, tcw: float, rot_cw_deg: float, color_x: str,
                 face_labels: tuple[str, str, str], axis_labels: tuple[str, str], arc_label: str | None) -> None:
    """One square stress element, rotated rot_cw_deg clockwise from the reference axes.

    sx, sy: normal stresses on the element's x face and y face (tension positive).
    tcw: shear on the x face, positive clockwise on the element.
    face_labels: the three value labels (x face normal, y face normal, shear).
    axis_labels: names of the element's two axes, drawn just outside the face midpoints.
    arc_label: label for the arc from the reference x axis to this element's x axis.
    """
    ax.set_aspect("equal")
    ax.set_xlim(-1.9, 2.6)
    ax.set_ylim(-1.6, 1.6)
    ax.axis("off")
    th = -math.radians(rot_cw_deg)  # screen rotation, counterclockwise positive
    nx = (math.cos(th), math.sin(th))
    ny = (-math.sin(th), math.cos(th))
    h = 0.5
    corners = [(cx * nx[0] + cy * ny[0], cx * nx[1] + cy * ny[1])
               for cx, cy in [(-h, -h), (h, -h), (h, h), (-h, h)]]
    ax.add_patch(Polygon(corners, closed=True, fill=False, color=INK, lw=1.4))
    # reference axes as a small glyph in the corner, clear of the element and its labels
    ox, oy = -1.75, -1.45
    ax.annotate("", xy=(ox + 0.5, oy), xytext=(ox, oy), arrowprops=dict(arrowstyle="->", color=DIM, lw=0.9))
    ax.annotate("", xy=(ox, oy + 0.5), xytext=(ox, oy), arrowprops=dict(arrowstyle="->", color=DIM, lw=0.9))
    ax.text(ox + 0.55, oy - 0.06, "x", color=DIM, fontsize=FS - 1)
    ax.text(ox - 0.04, oy + 0.55, "y", color=DIM, fontsize=FS - 1)
    if abs(rot_cw_deg) > 1e-9:
        # the reference x direction through the centre, for the rotation arc to start from
        ax.plot([0, 1.0], [0, 0], color=DIM, lw=0.9, ls=":")
    # colour the x face and name the element's own axes just outside the face midpoints
    x_face = [corners[1], corners[2]]
    ax.plot([x_face[0][0], x_face[1][0]], [x_face[0][1], x_face[1][1]], color=color_x, lw=3.2)
    ax.text(0.62 * nx[0] + 0.14 * ny[0], 0.62 * nx[1] + 0.14 * ny[1], axis_labels[0], color=color_x, fontsize=FS - 1)
    ax.text(0.14 * nx[0] + 0.62 * ny[0], 0.14 * nx[1] + 0.62 * ny[1], axis_labels[1], color=INK, fontsize=FS - 1)

    def arrow(base, direction, length, color, lw=1.4):
        ax.annotate("", xy=(base[0] + length * direction[0], base[1] + length * direction[1]),
                    xytext=base, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=11))

    # normal stresses: outward for tension, inward for compression, on both faces of each pair
    for n, s in [(nx, sx), (ny, sy)]:
        if abs(s) < 1e-9:
            continue
        for sign in (1, -1):
            mid = (sign * h * n[0], sign * h * n[1])
            d = (sign * n[0], sign * n[1]) if s >= 0 else (-sign * n[0], -sign * n[1])
            if s >= 0:
                arrow(mid, d, 0.42, INK)
            else:
                arrow((mid[0] + 0.42 * d[0] * -1, mid[1] + 0.42 * d[1] * -1), d, 0.42, INK)
    # shear: clockwise on the x face means the right face pushes down and the top face pushes left
    if abs(tcw) > 1e-9:
        s = 1 if tcw > 0 else -1
        ln = 0.7
        for sign in (1, -1):
            mid = (sign * h * nx[0], sign * h * nx[1])
            d = (-s * sign * ny[0], -s * sign * ny[1])
            arrow((mid[0] - 0.5 * ln * d[0], mid[1] - 0.5 * ln * d[1]), d, ln, FACE if sign > 0 else INK)
        for sign in (1, -1):
            mid = (sign * h * ny[0], sign * h * ny[1])
            d = (-s * sign * nx[0], -s * sign * nx[1])
            arrow((mid[0] - 0.5 * ln * d[0], mid[1] - 0.5 * ln * d[1]), d, ln, INK)
    # value labels, outside the faces: x-face normal beyond the right face, y-face normal above the
    # top face, shear below the right face
    px, py = 1.6 * nx[0], 1.6 * nx[1]
    ax.text(px, py, face_labels[0], color=INK, fontsize=FS - 1, ha="left" if px >= 0 else "right", va="center")
    qx, qy = 1.2 * ny[0], 1.2 * ny[1]
    ax.text(qx, qy, face_labels[1], color=INK, fontsize=FS - 1, ha="center", va="bottom" if qy >= 0 else "top")
    if face_labels[2]:
        rx, ry = 0.55 * nx[0] - 0.95 * ny[0], 0.55 * nx[1] - 0.95 * ny[1]
        ax.text(rx, ry, face_labels[2].replace(" clockwise", chr(10) + "clockwise")
                .replace(" counterclockwise", chr(10) + "counterclockwise"),
                color=FACE, fontsize=FS - 1, ha="left" if rx >= 0 else "right", va="top")
    # the rotation arc from the reference x axis to the element's x axis
    if arc_label and abs(rot_cw_deg) > 1e-9:
        a = -rot_cw_deg  # matplotlib arcs run counterclockwise in degrees
        t1, t2 = (0, a) if a > 0 else (a, 0)
        ax.add_patch(Arc((0, 0), 1.9, 1.9, theta1=t1, theta2=t2, color=color_x, lw=1.4))
        two_line = arc_label.replace("° ", "°" + chr(10), 1)
        if a > 0:
            mid = math.radians(a / 2)
            ax.text(1.05 * math.cos(mid), 1.05 * math.sin(mid), two_line, color=color_x, fontsize=FS - 1,
                    ha="left" if math.cos(mid) >= 0 else "right", va="bottom" if math.sin(mid) >= 0 else "top")
        else:
            # clockwise: the arc runs below the reference line, the label sits just above it
            ax.text(0.75, 0.08, two_line, color=color_x, fontsize=FS - 1, ha="left", va="bottom")


def draw_circle(ax, sx: float, sy: float, tcw: float, unit: str, *, rotated=None, arc_color=DIM,
                extra_arc=None, show_axis_labels=True) -> None:
    """The circle itself, on an existing axes. Shared by the PNGs and the GIF frames."""
    c = (sx + sy) / 2
    r = math.hypot((sx - sy) / 2, tcw)
    s1, s2 = c + r, c - r
    ax.set_aspect("equal")
    pad = 0.35 * r
    ax.set_xlim(c - r - pad - 0.9 * r, c + r + pad + 0.9 * r)
    # a face point on the vertical diameter carries a three-line label straight up or down,
    # so give those circles more headroom
    head = 0.2 * r if min(abs(sx - c), abs(sy - c)) <= 0.05 * r else 0.0
    ax.set_ylim(-r - pad - head, r + pad + head)
    ax.axhline(0, color=INK, lw=1)
    ax.axvline(0, color=DIM, lw=0.8, ls=":")
    ax.add_patch(Circle((c, 0), r, fill=False, color=INK, lw=1.6))
    ax.plot([sx, sy], [tcw, -tcw], color=DIM, lw=1, ls="--")
    ax.plot([c], [0], marker="o", color=INK, ms=4)
    ax.annotate(f"C = {c:g}", (c, 0), xytext=(4, -16), textcoords="offset points", color=INK)
    face_label(ax, c, r, sx, tcw, "x face")
    face_label(ax, c, r, sy, -tcw, "y face")
    for (px, label, dy) in [(s1, f"σ₁ = {s1:.1f}", -18), (s2, f"σ₂ = {s2:.1f}", -18)]:
        ax.plot([px], [0], marker="o", color=PRIN, ms=6)
        ax.annotate(label, (px, 0), xytext=(-18, dy), textcoords="offset points", color=PRIN)
    tau_labels(ax, c, r, sx, sy, tcw)
    ang_a = math.degrees(math.atan2(tcw, sx - c))
    if abs(ang_a) > 1e-9 and r > 0:
        sense = "clockwise" if ang_a > 0 else "counterclockwise"
        theta1, theta2 = (0, ang_a) if ang_a > 0 else (ang_a, 0)
        ax.add_patch(Arc((c, 0), 0.9 * r, 0.9 * r, theta1=theta1, theta2=theta2, color=arc_color, lw=1.4))
        mid = math.radians(ang_a / 2)
        # the label sits outside the circle on the right when the arc is small, otherwise below the centre
        label = f"2φp = {abs(ang_a):.1f}°" + chr(10) + sense
        if abs(ang_a) <= 95:
            # a small arc sits near the sigma axis on the right; its label goes inside the circle,
            # below the axis, clear of the C label and the principal-point labels
            ax.annotate(label, (c + 0.45 * r, -0.62 * r), xytext=(0, 0), textcoords="offset points",
                        color=arc_color, ha="center", va="center")
        else:
            ax.annotate(label, (c, -0.5 * r if ang_a < 0 else 0.5 * r), xytext=(0, 0), textcoords="offset points",
                        color=arc_color, ha="center", va="center")
    if extra_arc:
        span, label = extra_arc
        t1, t2 = (ang_a, ang_a + span) if span > 0 else (ang_a + span, ang_a)
        ax.add_patch(Arc((c, 0), 1.15 * r, 1.15 * r, theta1=t1, theta2=t2, color=DIM, lw=1.2))
        mid = math.radians(ang_a + span / 2)
        ax.annotate(label, (c + 0.62 * r * math.cos(mid), 0.62 * r * math.sin(mid)),
                    xytext=(-6, 4), textcoords="offset points", color=DIM, ha="right")
    if rotated:
        phi_cw, sxp, txp_cw = rotated
        ax.plot([sxp], [txp_cw], marker="s", color=FACE, ms=6)
        # H's label hangs below the point, on whichever side of the centre H sits
        h_left = sxp < c
        ax.annotate("H" + chr(10) + f"({sxp:g}, {_signed(txp_cw)})" + chr(10) + _sense(txp_cw), (sxp, txp_cw),
                    xytext=(-10 if h_left else 10, -16), textcoords="offset points", color=FACE, va="top",
                    ha="right" if h_left else "left")
        ang_h = math.degrees(math.atan2(txp_cw, sxp - c))
        ax.add_patch(Arc((c, 0), 1.15 * r, 1.15 * r, theta1=min(ang_a, ang_h), theta2=max(ang_a, ang_h),
                         color=FACE, lw=1.4))
        mid = math.radians((ang_a + ang_h) / 2)
        sense = "clockwise" if phi_cw > 0 else "counterclockwise"
        # outside the circle at the arc's mid-angle, clear of the point labels inside
        ax.annotate(f"2φ = {abs(2 * phi_cw):g}° {sense}", (c + 1.22 * r * math.cos(mid), 1.22 * r * math.sin(mid)),
                    xytext=(0, 0), textcoords="offset points", color=FACE,
                    ha="left" if math.cos(mid) >= 0 else "right", va="bottom" if math.sin(mid) >= 0 else "top")
    if show_axis_labels:
        ax.set_xlabel(f"σ ({unit}), tension to the right")
        ax.set_ylabel(f"τ ({unit}): clockwise above, counterclockwise below")
    ax.grid(color="#e5e7eb", lw=0.6)


def circle_figure(name: str, sx: float, sy: float, tcw: float, unit: str,
                  rotated: tuple[float, float, float] | None = None,
                  elements: dict | None = None,
                  extra_arc: tuple[float, str] | None = None) -> None:
    """One circle PNG, optionally with two element sketches beside it.

    rotated: optional (phi_deg_cw, sigma_x_prime, tau_x_prime_cw) to mark the
        point H for an element rotated phi (clockwise positive; negative is counterclockwise).
    elements: optional dict with "given" and "second" element specs, each
        (rot_cw_deg, sx, sy, tcw, labels, axis_labels, arc_label), and "principal_arc".
    extra_arc: optional (angle_deg_counterclockwise_from_x_face_point, label).
    """
    if elements:
        fig = plt.figure(figsize=(12.4, 5.8))
        gs = fig.add_gridspec(2, 2, width_ratios=[1.7, 1], wspace=0.02, hspace=0.05)
        ax = fig.add_subplot(gs[:, 0])
        ax_e1 = fig.add_subplot(gs[0, 1])
        ax_e2 = fig.add_subplot(gs[1, 1])
        axes = [ax, ax_e1, ax_e2]
    else:
        fig, ax = plt.subplots(figsize=(8.4, 5.4))
        axes = [ax]
    arc_color = FACE if (elements and elements.get("principal_arc")) else DIM
    draw_circle(ax, sx, sy, tcw, unit, rotated=rotated, arc_color=arc_color, extra_arc=extra_arc)
    if elements:
        g = elements["given"]
        draw_element(axes[1], *g[1:4], g[0], FACE, g[4], g[5], g[6])
        s = elements["second"]
        draw_element(axes[2], *s[1:4], s[0], FACE, s[4], s[5], s[6])
    fig.tight_layout()
    check_layout(fig, axes)
    fig.savefig(OUT / f"{name}.png", dpi=170)
    plt.close(fig)


def build_gif(name: str, sx: float, sy: float, tcw: float, unit: str, turn: tuple[float, float, float, str],
              duration_ms: int = 1800) -> None:
    """Seven frames that build the circle, one short text line per frame.

    turn: (angle_deg_on_circle_counterclockwise_positive, x_target, tau_target_cw, label) for the
    last frame: the radius turned through 2 phi from the x-face point to the rotated face.
    """
    c = (sx + sy) / 2
    r = math.hypot((sx - sy) / 2, tcw)
    s1, s2 = c + r, c - r
    ang_a = math.degrees(math.atan2(tcw, sx - c))
    steps = [
        "1. Plot the x face point",
        "2. Plot the y face point",
        "3. The centre is their midpoint on the σ axis",
        "4. The radius reaches either point",
        "5. Draw the circle",
        "6. Read σ₁ and σ₂ where it crosses the axis",
        "7. Turn the radius through 2φ to reach the rotated face",
    ]
    frames = []
    for k in range(1, 8):
        fig, ax = plt.subplots(figsize=(8.0, 5.6))
        ax.set_aspect("equal")
        pad = 0.35 * r
        ax.set_xlim(c - r - pad - 0.9 * r, c + r + pad + 0.9 * r)
        ax.set_ylim(-r - pad, r + pad + 0.3 * r)
        ax.axhline(0, color=INK, lw=1)
        ax.axvline(0, color=DIM, lw=0.8, ls=":")
        ax.set_xlabel(f"σ ({unit}), tension to the right")
        ax.set_ylabel(f"τ ({unit}): clockwise above, counterclockwise below")
        ax.grid(color="#e5e7eb", lw=0.6)
        ax.text(0.02, 0.97, steps[k - 1], transform=ax.transAxes, ha="left", va="top", color=INK, fontsize=FS + 1)
        # x face point
        face_label(ax, c, r, sx, tcw, "x face")
        if k >= 2:
            face_label(ax, c, r, sy, -tcw, "y face")
            ax.plot([sx, sy], [tcw, -tcw], color=DIM, lw=1, ls="--")
        if k >= 3:
            ax.plot([c], [0], marker="o", color=INK, ms=5)
            ax.annotate(f"C = {c:g}", (c, 0), xytext=(4, -16), textcoords="offset points", color=INK)
        if k >= 4:
            ax.plot([c, sx], [0, tcw], color=INK, lw=1.4)
            mid = ((c + sx) / 2, tcw / 2)
            ax.annotate(f"R = {r:.1f}", mid, xytext=(-8, 10), textcoords="offset points", color=INK, ha="right")
        if k >= 5:
            ax.add_patch(Circle((c, 0), r, fill=False, color=INK, lw=1.6))
        if k >= 6:
            for (px, label, dy) in [(s1, f"σ₁ = {s1:.1f}", -18), (s2, f"σ₂ = {s2:.1f}", -18)]:
                ax.plot([px], [0], marker="o", color=PRIN, ms=6)
                ax.annotate(label, (px, 0), xytext=(-18, dy), textcoords="offset points", color=PRIN)
        if k >= 7:
            span, xt, tt, label = turn
            ang_t = ang_a + span
            ax.plot([c, xt], [0, tt], color=FACE, lw=1.4)
            ax.plot([xt], [tt], marker="s", color=FACE, ms=6)
            t1, t2 = (ang_a, ang_t) if span > 0 else (ang_t, ang_a)
            ax.add_patch(Arc((c, 0), 1.15 * r, 1.15 * r, theta1=t1, theta2=t2, color=FACE, lw=1.4))
            mid = math.radians(ang_a + span / 2)
            ax.annotate(label, (c + 1.22 * r * math.cos(mid), 1.22 * r * math.sin(mid)),
                        xytext=(0, 0), textcoords="offset points", color=FACE,
                        ha="left" if math.cos(mid) >= 0 else "right", va="bottom" if math.sin(mid) >= 0 else "top")
        fig.tight_layout()
        check_layout(fig, [ax])
        buf = io.BytesIO()
        fig.savefig(buf, dpi=110, format="png")
        plt.close(fig)
        buf.seek(0)
        frames.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE, colors=128))
    durations = [duration_ms] * (len(frames) - 1) + [duration_ms * 2]
    frames[0].save(OUT / f"{name}.gif", save_all=True, append_images=frames[1:], duration=durations, loop=0,
                   optimize=False)


# (rot_cw_deg, sx, sy, tcw, (x normal label, y normal label, shear label), (x axis name, y axis name), arc label)
EX34_ELEMENTS = {
    "principal_arc": False,
    "given": (0, 120, -200, 60, ("σx = 120", "σy = −200", "τxy = 60 clockwise"), ("x", "y"), None),
    "second": (-35, -41.7, -38.3, 170.9, ("σx' = −41.7", "σy' = −38.3", "τx'y' = 170.9 clockwise"), ("x'", "y'"),
               "φ = 35° counterclockwise"),
}
EX35_ELEMENTS = {
    "principal_arc": True,
    "given": (0, 80, 0, 50, ("σx = 80", "σy = 0", "τxy = 50 clockwise"), ("x", "y"), None),
    "second": (25.7, 104, -24, 0, ("σ₁ = 104", "σ₂ = −24", ""), ("1", "2"), "φp = 25.7° clockwise"),
}

CASES = [
    dict(name="ex3-5", sx=80, sy=0, tcw=50, unit="MPa", elements=EX35_ELEMENTS,
         extra_arc=(38.7, "2φ = 38.7° counterclockwise")),
    dict(name="ex3-4", sx=120, sy=-200, tcw=60, unit="MPa", rotated=(-35, -41.7, 170.9), elements=EX34_ELEMENTS),
    dict(name="p3-16b", sx=9, sy=-6, tcw=3, unit="MPa"),
    dict(name="spindle", sx=0, sy=0, tcw=87, unit="MPa"),
    dict(name="class-sep4", sx=20, sy=7, tcw=10, unit="MPa"),
]

GIFS = [
    # class example: the radius turned through 2 phi_p = 57.0 degrees clockwise reaches sigma_1
    dict(name="build-class-sep4", sx=20, sy=7, tcw=10, unit="MPa",
         turn=(-56.98, 25.4, 0.0, "2φp = 57.0° clockwise")),
    # Example 3-4: the radius turned through 2 phi = 70 degrees counterclockwise reaches H
    dict(name="build-ex3-4", sx=120, sy=-200, tcw=60, unit="MPa",
         turn=(70.0, -41.7, 170.9, "2φ = 70° counterclockwise")),
]

if __name__ == "__main__":
    for case in CASES:
        circle_figure(**case)
        print("wrote", case["name"] + ".png")
    for g in GIFS:
        build_gif(**g)
        print("wrote", g["name"] + ".gif")
