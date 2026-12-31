#!/usr/bin/env python3
"""Homework 8: one animated, annotated 3D render per problem, each part shown
in the machine it sits in (issue 448, Thu Oct 29, 2026).

    xvfb-run -a python make_hw8_animations.py --problem 1            # one MP4 and its poster
    xvfb-run -a python make_hw8_animations.py --problem 1 --preview 3,9,20
    xvfb-run -a python make_hw8_animations.py --all
    python make_hw8_animations.py --step                             # STEP files in hw8-animations/cad/

Needs cadquery, pyvista, matplotlib, pillow and imageio-ffmpeg (pip install
...). PyVista renders offscreen, which on a Linux runner needs a virtual
display, hence xvfb-run. Units are millimetres, newtons and MPa.

The style follows the Oct 27 project showcase renders (the parts come
together from an exploded view, then the camera moves round them), the HW 7
Problem 3 compactor animation (make_link_animation.py in Week 8) and the
pedal crank animation of PR 439: a white background, the part the problem is
about in amber, labels on leader lines, loads in blue, the critical section
in red, and a caption band under the view. Captions are six words at most.

Every number on screen is from the Homework 8 statement (README.md beside
this folder) or, for Problem 1, from the Homework 3 Problem 3 statement it
builds on. No answer to a graded part appears: no alternating or midrange
stress, no factor of safety, no life, and for Problem 2 no internal moment
or torque, because part (a) asks for them. Stress colors are the nominal
bending stress, drawn as a share of its peak, never as a number. Problem 3's
last segment names the governing feature, as the issue asks.

The machines around the parts are illustrative: sized like the real thing,
drawn for these problems, and not analyzed.
"""

from __future__ import annotations

import argparse
import math
import os
import sys
from pathlib import Path

import cadquery as cq
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "hw8-animations"

FPS = 20
VIEW = (1280, 640)                      # the 3D view; the caption band goes under it
BAND = 80
FADE = 0.5                              # crossfade into each segment, s
POSTER_HOLD = 1.2                       # s on the poster frame before the animation

INK = "#111827"
GRAY = "#4b5563"
LOAD = "#1d4ed8"                        # loads, as in the HW 7 and pedal animations
CRIT = "#b91c1c"                        # the critical section
PART = "#f59e0b"                        # the part the problem is about
TENSION, COMPRESSION = "#b40426", "#3b4cc0"


# ------------------------------------------------------------------ geometry
def V(*p):
    return cq.Vector(*[float(c) for c in p])


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def cyl(p, axis, r, h):
    return cq.Solid.makeCylinder(r, h, V(*p), V(*axis))


def cyl_between(a, b, r):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return cyl(tuple(a), tuple(b - a), r, float(np.linalg.norm(b - a)))


def ring(p, axis, r_out, r_in, h):
    return cyl(p, axis, r_out, h).cut(cyl(p, axis, r_in, h))


def tube(points, r):
    """A round tube through straight segments, with ball joints."""
    out = None
    for a, b in zip(points[:-1], points[1:]):
        seg = cyl_between(a, b, r)
        joint = cq.Solid.makeSphere(r, V(*b))
        out = seg.fuse(joint) if out is None else out.fuse(seg).fuse(joint)
    return out


def revolve_x(profile):
    """Revolve a closed (x, r) profile, r >= 0, about the x axis."""
    pts = [(float(x), float(r)) for x, r in profile]
    return (cq.Workplane("XY").polyline(pts).close()
            .revolve(360, (0, 0, 0), (1, 0, 0)).val())


def fillet_arc(cx, cr, rad, a0, a1, n=10):
    """Points on an arc in the (x, r) plane, angles in degrees."""
    return [(cx + rad * math.cos(math.radians(a)), cr + rad * math.sin(math.radians(a)))
            for a in np.linspace(a0, a1, n)]


def hex_prism(p, axis, across_flats, h):
    """A hexagonal prism (a nut) along an axis through p."""
    r = across_flats / math.sqrt(3)
    p, axis = np.asarray(p, float), np.asarray(axis, float)
    axis = axis / np.linalg.norm(axis)
    wp = cq.Workplane(cq.Plane(origin=tuple(p), xDir=tuple(perp(axis)), normal=tuple(axis)))
    return wp.polygon(6, 2 * r).extrude(h).val()


def perp(axis):
    a = np.asarray(axis, float)
    t = np.array([0, 0, 1.0]) if abs(a[2]) < 0.9 else np.array([1.0, 0, 0])
    v = np.cross(a, t)
    return v / np.linalg.norm(v)


def gear_disc(p, axis, r_root, r_tip, teeth, h, r_bore=0.0):
    """A toothed disc: a polygon of teeth extruded along the axis."""
    pts = []
    for k in range(teeth):
        a0 = 2 * math.pi * k / teeth
        da = 2 * math.pi / teeth
        for frac, rr in ((0.0, r_root), (0.18, r_root), (0.32, r_tip), (0.62, r_tip),
                         (0.76, r_root)):
            a = a0 + frac * da
            pts.append((rr * math.cos(a), rr * math.sin(a)))
    p, axis = np.asarray(p, float), np.asarray(axis, float)
    axis = axis / np.linalg.norm(axis)
    wp = cq.Workplane(cq.Plane(origin=tuple(p), xDir=tuple(perp(axis)), normal=tuple(axis)))
    disc = wp.polyline(pts).close().extrude(h).val()
    if r_bore > 0:
        disc = disc.cut(cyl(tuple(p - axis), tuple(axis), r_bore, h + 2))
    return disc


def rgb(hex_color):
    return np.array([int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)])


# ------------------------------------------------------------------- meshes
def to_mesh(solid, tol=0.25, ang=0.15):
    import pyvista as pv
    v, tri = solid.tessellate(tol, ang)
    pts = np.array([q.toTuple() for q in v])
    faces = np.hstack([np.full((len(tri), 1), 3), np.array(tri)]).ravel()
    mesh = pv.PolyData(pts, faces).clean()
    mesh = mesh.compute_normals(split_vertices=True, feature_angle=35)
    edges = mesh.extract_feature_edges(feature_angle=35, boundary_edges=True,
                                       non_manifold_edges=False, manifold_edges=False)
    return mesh, edges


def rot(axis, angle, about=(0, 0, 0)):
    """4x4 rotation by angle (rad) about an axis through a point."""
    a = np.asarray(axis, float)
    a = a / np.linalg.norm(a)
    c, s = math.cos(angle), math.sin(angle)
    x, y, z = a
    r = np.array([[c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s],
                  [y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s],
                  [z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)]])
    m = np.eye(4)
    m[:3, :3] = r
    p = np.asarray(about, float)
    m[:3, 3] = p - r @ p
    return m


def trans(*v):
    m = np.eye(4)
    m[:3, 3] = v
    return m


class Part:
    """One solid in the scene: its mesh, its actors, and how it is drawn."""

    def __init__(self, name, solid, color, tol=0.25, ang=0.15, stress=False, edges=True,
                 edge_width=1.0, smooth=True):
        self.name, self.color, self.stress = name, color, stress
        self.mesh, self.edges = to_mesh(solid, tol, ang)
        self.local = self.mesh.points.copy()
        self.show_edges, self.edge_width, self.smooth = edges, edge_width, smooth
        self.actors = []

    def add(self, pl):
        if self.stress:
            self.mesh.point_data["rgb"] = np.tile((rgb(self.color) * 255).astype(np.uint8),
                                                  (self.mesh.n_points, 1))
            a = pl.add_mesh(self.mesh, scalars="rgb", rgb=True, smooth_shading=self.smooth,
                            specular=0.25, specular_power=20, ambient=0.25, diffuse=0.8,
                            render=False)
        else:
            a = pl.add_mesh(self.mesh, color=self.color, smooth_shading=self.smooth,
                            specular=0.3, specular_power=20, render=False)
        self.actors = [a]
        if self.show_edges and self.edges.n_points:
            self.actors.append(pl.add_mesh(self.edges, color=INK, line_width=self.edge_width,
                                           render=False))
        return self

    def pose(self, m=None, opacity=1.0, visible=True):
        m = np.eye(4) if m is None else m
        for a in self.actors:
            a.user_matrix = m
            a.visibility = visible and opacity > 0.02
            a.prop.opacity = opacity
        self.matrix = m

    def world_points(self):
        m = getattr(self, "matrix", np.eye(4))
        return self.local @ m[:3, :3].T + m[:3, 3]

    def paint(self, values, blend=1.0):
        """Per-vertex colors: values in [-1, 1] on the coolwarm map, blended
        with the part's own color by `blend`."""
        c = cmap(values)
        base = rgb(self.color)[None, :]
        blend = np.asarray(blend, float)
        if blend.ndim:
            blend = blend[:, None]
        out = base * (1 - blend) + c * blend
        self.mesh.point_data["rgb"] = (np.clip(out, 0, 1) * 255).astype(np.uint8)


def cmap(u):
    import matplotlib
    return matplotlib.colormaps["coolwarm"]((np.clip(u, -1, 1) + 1) / 2)[..., :3]


# ------------------------------------------------------------ overlay actors
def arrow_actor(pl, color=LOAD):
    import pyvista as pv
    return pl.add_mesh(pv.Arrow(start=(0, 0, 0), direction=(1, 0, 0), scale=1.0, tip_length=0.22,
                                tip_radius=0.09, shaft_radius=0.035),
                       color=color, render=False)


def place_arrow(a, start, direction, length, width=None, visible=True):
    """Point a unit arrow from start along direction, `length` mm long."""
    if not visible or length < 1e-3:
        a.visibility = False
        return
    d = np.asarray(direction, float)
    d = d / np.linalg.norm(d)
    w = width if width is not None else length
    y = perp(d)
    z = np.cross(d, y)
    m = np.eye(4)
    m[:3, 0], m[:3, 1], m[:3, 2] = d * length, y * w, z * w
    m[:3, 3] = start
    a.user_matrix = m
    a.visibility = True


def arc_arrow_mesh(sweep=270.0, tube_r=0.05, head_len=0.32, head_r=0.13, start=0.0):
    """A curved arrow at unit radius in the local xy plane, turning
    counterclockwise about +z from angle `start` through `sweep` degrees."""
    import pyvista as pv
    a = np.radians(np.linspace(start, start + sweep, 80))
    pts = np.c_[np.cos(a), np.sin(a), np.zeros_like(a)]
    shaft = pv.Spline(pts, 200).tube(radius=tube_r, n_sides=16)
    end = a[-1]
    tip = np.array([math.cos(end), math.sin(end), 0.0])
    tangent = np.array([-math.sin(end), math.cos(end), 0.0])
    head = pv.Cone(center=tip + tangent * head_len / 2, direction=tangent, height=head_len,
                   radius=head_r, resolution=24)
    return shaft.merge(head.triangulate())


def arc_actor(pl, color=LOAD, **kw):
    return pl.add_mesh(arc_arrow_mesh(**kw), color=color, smooth_shading=True, render=False)


def place_arc(a, center, axis, radius, x_dir=None, visible=True):
    """Put a unit arc arrow round `axis` through `center`; the arc's local x
    goes along x_dir. The arrow turns by the right-hand rule about `axis`."""
    if not visible:
        a.visibility = False
        return
    z = np.asarray(axis, float)
    z = z / np.linalg.norm(z)
    x = perp(z) if x_dir is None else np.asarray(x_dir, float)
    x = x - z * (x @ z)
    x = x / np.linalg.norm(x)
    y = np.cross(z, x)
    m = np.eye(4)
    m[:3, 0], m[:3, 1], m[:3, 2] = x * radius, y * radius, z * radius
    m[:3, 3] = center
    a.user_matrix = m
    a.visibility = True


def ring_actor(pl, color=CRIT, minor=0.06):
    import pyvista as pv
    return pl.add_mesh(pv.ParametricTorus(ringradius=1.0, crosssectionradius=minor),
                       color=color, smooth_shading=True, render=False)


def place_ring(a, center, axis, radius, visible=True):
    place_arc(a, center, axis, radius, visible=visible)


def dot_actor(pl, color=INK):
    import pyvista as pv
    return pl.add_mesh(pv.Sphere(radius=1.0, theta_resolution=24, phi_resolution=24),
                       color=color, smooth_shading=True, render=False)


def place_dot(a, p, r, visible=True):
    m = np.eye(4) * r
    m[3, 3] = 1
    m[:3, 3] = p
    a.user_matrix = m
    a.visibility = visible


def line_actor(pl, color=GRAY, width=3):
    import pyvista as pv
    return pl.add_mesh(pv.Line((0, 0, 0), (1, 0, 0)), color=color, line_width=width,
                       render=False)


def place_line(a, p, q, visible=True):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = np.eye(4)
    n = np.linalg.norm(d)
    if n < 1e-9 or not visible:
        a.visibility = False
        return
    u = d / n
    y = perp(u)
    m[:3, 0], m[:3, 1], m[:3, 2] = d, y, np.cross(u, y)
    m[:3, 3] = p
    a.user_matrix = m
    a.visibility = True


class Dimension:
    """A dimension line between two points with arrowheads at both ends."""

    def __init__(self, pl, color=GRAY):
        import pyvista as pv
        self.line = line_actor(pl, color, 3)
        self.heads = [pl.add_mesh(pv.Cone(center=(0.5, 0, 0), direction=(1, 0, 0), height=1.0,
                                          radius=0.38, resolution=20), color=color,
                                  render=False) for _ in range(2)]

    def place(self, p, q, head=7.0, visible=True):
        p, q = np.asarray(p, float), np.asarray(q, float)
        place_line(self.line, p, q, visible)
        u = (q - p) / np.linalg.norm(q - p)
        for a, tip, d in ((self.heads[0], p, -u), (self.heads[1], q, u)):
            if not visible:
                a.visibility = False
                continue
            y = perp(d)
            m = np.eye(4)
            m[:3, 0], m[:3, 1], m[:3, 2] = d * head, y * head, np.cross(d, y) * head
            m[:3, 3] = tip - d * head
            a.user_matrix = m
            a.visibility = True

    def hide(self):
        for a in [self.line] + self.heads:
            a.visibility = False


# ---------------------------------------------------------------- 2D overlay
def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def phase(t, t0, t1):
    return ease((t - t0) / (t1 - t0))


def unit(*v):
    v = np.array(v, float)
    return v / np.linalg.norm(v)


_FONTS = {}


def font(size, bold=False):
    key = (size, bold)
    if key not in _FONTS:
        from matplotlib import font_manager
        from PIL import ImageFont
        name = "DejaVu Sans:bold" if bold else "DejaVu Sans"
        _FONTS[key] = ImageFont.truetype(font_manager.findfont(name), size)
    return _FONTS[key]


def caption(img, text):
    """The picture with a plain caption band under it."""
    from PIL import Image, ImageDraw
    w, h = img.size
    out = Image.new("RGB", (w, h + BAND), "#f3f4f6")
    out.paste(img, (0, 0))
    d = ImageDraw.Draw(out)
    size = 30
    while d.textlength(text, font=font(size)) > w - 60:
        size -= 1
    d.text((w / 2, h + BAND / 2), text, fill=INK, font=font(size), anchor="mm")
    return out


def project(pl, p):
    pl.renderer.SetWorldPoint(*[float(c) for c in p], 1.0)
    pl.renderer.WorldToDisplay()
    x, y, _ = pl.renderer.GetDisplayPoint()
    return x, pl.window_size[1] - y


def runs(text):
    """Split 'K_{fs} = 1.5' into [(text, is_subscript), ...]."""
    out, i = [], 0
    while i < len(text):
        j = text.find("_{", i)
        if j < 0:
            out.append((text[i:], False))
            break
        if j > i:
            out.append((text[i:j], False))
        k = text.index("}", j)
        out.append((text[j + 2:k], True))
        i = k + 1
    return out


def rich_width(d, text, size):
    return sum(d.textlength(t, font=font(int(size * 0.72) if sub else size))
               for t, sub in runs(text))


def rich_text(d, xy, text, size, color, anchor="lm", halo=4):
    """Text with _{...} subscripts, anchored like PIL's l/m/r + m/s/a."""
    x, y = xy
    w = rich_width(d, text, size)
    if anchor[0] == "m":
        x -= w / 2
    elif anchor[0] == "r":
        x -= w
    v = anchor[1]
    placed = []
    for t, sub in runs(text):
        f = font(int(size * 0.72) if sub else size)
        placed.append((x, y + (size * 0.22 if sub else 0), t, f))
        x += d.textlength(t, font=f)
    # every halo first, then every glyph, so no halo covers a neighbour
    for xx, yy, t, f in placed:
        if halo:
            d.text((xx, yy), t, fill="white", font=f, anchor="l" + v, stroke_width=halo,
                   stroke_fill="white")
    for xx, yy, t, f in placed:
        d.text((xx, yy), t, fill=color, font=f, anchor="l" + v)


def callout(img, pl, p, dx, dy, text, color=INK, size=22, anchor=None, alpha=1.0):
    """A label offset (dx, dy) px from 3D point p, with a leader line and a
    white halo so it reads over the parts. Lines of text split on newlines."""
    from PIL import ImageDraw
    if alpha <= 0.02:
        return
    layer = img if alpha >= 0.98 else img.copy()
    d = ImageDraw.Draw(layer)
    x, y = project(pl, p)
    if abs(dx) + abs(dy) > 0:
        d.line([(x, y), (x + dx, y + dy)], fill=color, width=3)
    lines = text.split("\n")
    lh = size * (1.32 if "_{" in text else 1.22)
    if anchor is None:
        side = "r" if dx < 0 else "l"
        px = x + dx + (-8 if dx < 0 else 8)
        y0 = y + dy - (len(lines) - 1) * lh / 2
        for i, line in enumerate(lines):
            rich_text(d, (px, y0 + i * lh), line, size, color, anchor=side + "m")
    else:
        # anchor "ms" puts the block above the leader's end, "ma" below it
        px = x + dx
        if anchor.endswith("s"):
            y0 = y + dy - 6 - (len(lines) - 1) * lh
        else:
            y0 = y + dy + 6
        for i, line in enumerate(lines):
            rich_text(d, (px, y0 + i * lh), line, size, color, anchor=anchor)
    if layer is not img:
        from PIL import Image
        img.paste(Image.blend(img, layer, alpha))


def text_at(img, pl, p, text, color=INK, size=22, anchor="mm", dy=0, alpha=1.0):
    callout(img, pl, p, 0, dy, text, color, size, anchor=anchor if anchor != "mm" else None,
            alpha=alpha) if anchor != "mm" else _text_mm(img, pl, p, text, color, size, dy, alpha)


def _text_mm(img, pl, p, text, color, size, dy, alpha):
    from PIL import Image, ImageDraw
    layer = img if alpha >= 0.98 else img.copy()
    d = ImageDraw.Draw(layer)
    x, y = project(pl, p)
    d.text((x, y + dy), text, fill=color, font=font(size), anchor="mm", stroke_width=4,
           stroke_fill="white")
    if layer is not img:
        img.paste(Image.blend(img, layer, alpha))


def panel(img, xy, size, draw, alpha=1.0):
    """A white rounded panel at xy (px) with a matplotlib drawing in it.
    `draw(fig)` draws on a figure of the panel's size."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image, ImageDraw
    w, h = size
    plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans"})
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100)
    fig.patch.set_alpha(0)
    draw(fig)
    fig.canvas.draw()
    im = Image.frombuffer("RGBA", fig.canvas.get_width_height(), fig.canvas.buffer_rgba())
    plt.close(fig)
    layer = img.copy()
    dd = ImageDraw.Draw(layer, "RGBA")
    x, y = xy
    dd.rounded_rectangle([x - 6, y - 6, x + w + 6, y + h + 6], radius=12,
                         fill=(255, 255, 255, 236), outline=(209, 213, 219, 255), width=2)
    layer.paste(im, (x, y), im)
    img.paste(Image.blend(img, layer, alpha) if alpha < 0.98 else layer)


def colorbar(img, x0, y0, label="bending stress, share of its peak", alpha=1.0):
    """A vertical coolwarm bar: tension red, compression blue, no numbers."""
    from PIL import Image, ImageDraw
    bw, bh = 24, 230
    layer = img.copy()
    d = ImageDraw.Draw(layer, "RGBA")
    d.rounded_rectangle([x0 - 120, y0 - 50, x0 + bw + 112, y0 + bh + 40], radius=10,
                        fill=(255, 255, 255, 230))
    u = np.linspace(1, -1, bh)[:, None]
    bar = (cmap(np.repeat(u, bw, axis=1)) * 255).astype(np.uint8)
    layer.paste(Image.fromarray(bar), (x0, y0))
    d = ImageDraw.Draw(layer)
    d.rectangle([x0, y0, x0 + bw, y0 + bh], outline=INK, width=2)
    d.text((x0 + bw / 2, y0 - 28), label, fill=INK, font=font(17), anchor="ms")
    for v, txt in ((1, "tension"), (0, "zero"), (-1, "compression")):
        yy = y0 + (1 - (v + 1) / 2) * bh
        d.line([(x0 + bw, yy), (x0 + bw + 6, yy)], fill=INK, width=2)
        d.text((x0 + bw + 10, yy), txt, fill=INK, font=font(17), anchor="lm")
    img.paste(Image.blend(img, layer, alpha) if alpha < 0.98 else layer)


# ------------------------------------------------------------------ the run
def lerp(a, b, u):
    return tuple(np.asarray(p, float) + (np.asarray(q, float) - np.asarray(p, float)) * u
                 for p, q in zip(a, b))


def orbit(focus, direction, dist, deg):
    """Camera position: `direction` from `focus`, turned `deg` about z."""
    d = unit(*direction) * dist
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    d = np.array([c * d[0] - s * d[1], s * d[0] + c * d[1], d[2]])
    return np.asarray(focus, float) + d, np.asarray(focus, float)


class Movie:
    """The machinery every problem shares: a plotter, a timeline of segments
    (start, end, kind, caption), and the frame loop."""

    segments: list = []
    poster_t: float = 5.0
    slug = "hw8"

    def __init__(self, size=VIEW):
        import pyvista as pv
        self.size = size
        self.pl = pv.Plotter(off_screen=True, window_size=size)
        self.pl.set_background("white")
        self.pl.enable_depth_peeling(number_of_peels=6)
        self.pl.enable_anti_aliasing("ssaa")
        self.build()

    # each problem fills these in
    def build(self):
        raise NotImplementedError

    def update(self, t, kind, t0, t1):
        raise NotImplementedError

    def annotate(self, img, t, kind, t0, t1):
        pass

    # ---------------------------------------------------------------------
    @property
    def duration(self):
        return self.segments[-1][1]

    def segment(self, t):
        for seg in self.segments:
            if seg[0] <= t < seg[1]:
                return seg
        return self.segments[-1]

    def camera(self, pos, focus, up=(0, 0, 1)):
        self.pl.camera_position = [tuple(pos), tuple(focus), tuple(up)]
        self.pl.reset_camera_clipping_range()

    def view(self, t):
        """The 3D view at time t with its overlay, no caption band."""
        from PIL import Image
        t0, t1, kind, _ = self.segment(t)
        self.update(t, kind, t0, t1)
        self.pl.render()
        img = Image.fromarray(self.pl.screenshot(return_img=True))
        self.annotate(img, t, kind, t0, t1)
        return img

    def frame(self, t, prev=None):
        from PIL import Image
        t0, t1, kind, text = self.segment(t)
        img = self.view(t)
        if prev is not None and t0 > 0 and t < t0 + FADE:
            img = Image.blend(prev, img, ease((t - t0) / FADE))
        return img, caption(img, text)

    def preview(self, times, folder):
        folder.mkdir(parents=True, exist_ok=True)
        for t in times:
            _, framed = self.frame(t)
            framed.save(folder / f"{self.slug}-{t:05.2f}.png")
            print("wrote", folder / f"{self.slug}-{t:05.2f}.png")

    def render(self):
        import imageio.v2 as imageio
        OUT.mkdir(parents=True, exist_ok=True)
        mp4 = OUT / f"{self.slug}.mp4"
        n = int(round(self.duration * FPS))
        writer = imageio.get_writer(mp4, fps=FPS, codec="libx264", quality=7,
                                    pixelformat="yuv420p", macro_block_size=8,
                                    ffmpeg_params=["-movflags", "+faststart"])
        # Canvas's media player shows a video's first frame until it is
        # played and takes no poster of its own, so each video opens on its
        # poster: the labeled frame at poster_t, held, then faded into t = 0.
        from PIL import Image
        _, poster_frame = self.frame(self.poster_t)
        for _ in range(int(POSTER_HOLD * FPS)):
            writer.append_data(np.asarray(poster_frame))
        prev_seg, last = None, None
        for i in range(n):
            t = i / FPS
            seg = self.segment(t)
            raw, framed = self.frame(t, prev=last if seg != prev_seg else None)
            if t < FADE:
                framed = Image.blend(poster_frame, framed, ease(t / FADE))
            writer.append_data(np.asarray(framed))
            prev_seg, last = seg, raw
        writer.close()
        poster = OUT / f"{self.slug}-poster.jpg"
        poster_frame.save(poster, quality=90)
        total = n + int(POSTER_HOLD * FPS)
        print(f"wrote {mp4.name} {mp4.stat().st_size / 1e6:.2f} MB, {total} frames; {poster.name}")


# ===================================================================== P1
# The bottom-bracket spindle of HW 3 Problem 3: x along the spindle, toward
# the crank; y forward; z up. The drive-side bearing (the critical section)
# is at x = 40 and the pedal's load line 117 mm outboard of it, at x = 157,
# as in the HW 3 figure; the crank is 170 mm.
P1_BEARING_X, P1_LOAD_X, P1_CRANK = 40.0, 157.0, 170.0
P1_D = 20.0


class Spindle(Movie):
    slug = "hw8-p1-spindle"
    poster_t = 19.0
    segments = [
        (0.0, 7.0, "assemble", "A bicycle bottom bracket, assembled"),
        (7.0, 13.0, "labels", "The spindle from Homework 3"),
        (13.0, 21.0, "loads", "Bending and torque at the bearing"),
        (21.0, 33.0, "turn", "The spindle turns; the load does not"),
        (33.0, 42.0, "element", "Bending reverses; the torque holds"),
    ]
    OMEGA = 2 * math.pi / 4.0           # one turn every 4 s, slowed for the eye

    def build(self):
        pl = self.pl
        # forward is -y: the down tube runs forward and up, the seat tube and
        # the chainstays back
        shell = ring((-34, 0, 0), (1, 0, 0), 21, 17.5, 68)
        seat = cyl_between((0, 0, 0), (0, 0.292 * 270, 0.956 * 270), 16)
        down = cyl_between((0, 0, 0), (0, -0.669 * 330, 0.743 * 330), 19)
        bore = cyl((-40, 0, 0), (1, 0, 0), 17.5, 80)
        stays = [cyl_between((s * 26, 10, -4), (s * 62, 240, 20), 9) for s in (1, -1)]
        tubes = seat.cut(bore).fuse(down.cut(bore))
        for st in stays:
            tubes = tubes.fuse(st.cut(bore))
        self.bike = Part("frame tubes", tubes.cut(cyl((-40, 0, 0), (1, 0, 0), 20.5, 80)),
                         "#0f766e", tol=0.6).add(pl)
        self.shell = Part("bottom-bracket shell", shell, "#0f766e", tol=0.3).add(pl)

        def cup(x0, outboard):
            body = ring((x0, 0, 0), (1, 0, 0), 22, P1_D / 2 + 0.05, 12)
            flange = ring((x0 + (0 if outboard > 0 else 9), 0, 0), (1, 0, 0), 24.5,
                          P1_D / 2 + 0.05, 3)
            return body.fuse(flange)
        self.cup = Part("drive-side bearing", cup(P1_BEARING_X - 6, 1), "#cbd5e1").add(pl)
        self.cup2 = Part("other bearing", cup(-P1_BEARING_X - 6, -1), "#cbd5e1").add(pl)

        prof = [(-62, 0), (-62, 9), (-61, 10), (103, 10), (104, 9), (104, 0)]
        self.spindle = Part("spindle", revolve_x(prof), PART, tol=0.12, stress=True).add(pl)

        # the crank points forward (-y) at angle zero, the power position
        r0, r1 = 19.0, 13.0
        wp = cq.Workplane("YZ", origin=(96, 0, 0))
        arm = (wp.moveTo(0, r0).lineTo(-P1_CRANK, r1).lineTo(-P1_CRANK, -r1).lineTo(0, -r0)
               .close().extrude(14).val())
        arm = arm.fuse(cyl((96, 0, 0), (1, 0, 0), r0, 14)).fuse(
            cyl((96, -P1_CRANK, 0), (1, 0, 0), r1, 14))
        arm = arm.fuse(cyl((110, 0, 0), (1, 0, 0), 9, 3))
        self.crank = Part("crank", arm, "#6b7280").add(pl)
        self.paxle = Part("pedal axle", cyl((110, -P1_CRANK, 0), (1, 0, 0), 6.5, 97),
                          "#9ca3af").add(pl)
        body = (cq.Workplane("XY").box(90, 100, 20).edges("|Z").fillet(10).val()
                .translate(V(P1_LOAD_X, 0, 0)))
        self.pedal = Part("pedal", body, "#374151").add(pl)

        self.force = arrow_actor(pl)
        self.ring = ring_actor(pl, CRIT, minor=0.08)
        self.dot = dot_actor(pl, INK)
        self.m_arc = arc_actor(pl, LOAD, sweep=140, start=20, tube_r=0.04, head_len=0.22,
                               head_r=0.1)
        self.t_arc = arc_actor(pl, LOAD, sweep=270, tube_r=0.06, head_len=0.32, head_r=0.15)
        self.t_far = arc_actor(pl, LOAD, sweep=270, tube_r=0.06, head_len=0.32, head_r=0.15)
        self.dim = Dimension(pl)
        self.ext = [line_actor(pl, GRAY, 2) for _ in range(2)]

    # -----------------------------------------------------------------
    def theta(self, t):
        """Spindle angle about +x. Seen from the drive side the crank turns
        forward over the top, which is positive about +x here."""
        if t < 21.0:
            return 0.0
        return self.OMEGA * (t - 21.5) * phase(t, 21.0, 22.0)

    def pedal_centre(self, th):
        return np.array([P1_LOAD_X, -P1_CRANK * math.cos(th), -P1_CRANK * math.sin(th)])

    def point(self, th):
        """The marked point on the surface at the critical section; on top at
        angle zero."""
        return (rot((1, 0, 0), th) @ np.array([P1_BEARING_X, 0, P1_D / 2 + 0.3, 1.0]))[:3]

    def update(self, t, kind, t0, t1):
        th = self.theta(t)
        spin = rot((1, 0, 0), th)
        # exploded view: the bearings, the spindle and the crank come in
        # along the axis, one after another
        u_cup, u_sp, u_cr = phase(t, 0.6, 3.0), phase(t, 1.6, 4.2), phase(t, 2.8, 5.2)

        def ex(u, d):
            return trans(d * (1 - u), 0, 0)
        see = phase(t, 21.5, 23.0) if t >= 21.0 else 0.0
        gone = phase(t, 26.0, 28.0)
        self.bike.pose(opacity=(1 - 0.75 * see) * (1 - gone))
        self.shell.pose(opacity=1 - 0.86 * see)
        self.cup.pose(ex(u_cup, 120), opacity=1 - 0.82 * see)
        self.cup2.pose(ex(u_cup, -120), opacity=1 - 0.82 * see)
        self.spindle.pose(ex(u_sp, -330) @ spin)
        dim_crank = 1 - 0.65 * phase(t, 33.0, 34.5)
        for p in (self.crank, self.paxle):
            p.pose(ex(u_cr, 260) @ spin, opacity=dim_crank)
        pc = self.pedal_centre(th)
        self.pedal.pose(ex(u_cr, 260) @ trans(*(pc - np.array([P1_LOAD_X, 0, 0]))),
                        opacity=dim_crank)

        u_load = phase(t, 13.0, 14.2)
        L = 115 * u_load
        place_arrow(self.force, pc + np.array([0, 0, 12 + L]), (0, 0, -1), L, width=115,
                    visible=t >= 13.0 and u_load > 0.05)
        place_ring(self.ring, (P1_BEARING_X - 2.2, 0, 0), (1, 0, 0), P1_D / 2 + 1.0,
                   visible=t >= 14.0)
        # the bending moment at the section: an arc in the xz plane under the
        # spindle, as in the statement's figure; the torque round the axis
        arcs = 15.0 <= t < 33.0
        place_arc(self.m_arc, (P1_BEARING_X, 0, 0), (0, 1, 0), 34, x_dir=(1, 0, 0),
                  visible=arcs)
        place_arc(self.t_arc, (P1_BEARING_X + 24, 0, 0), (1, 0, 0), 19, x_dir=(0, 0, 1),
                  visible=arcs)
        # the reaction at the far end is left out: beside the M label it read
        # as a second moment; the arcs at the section carry the loads
        place_arc(self.t_far, (-74, 0, 0), (-1, 0, 0), 19, x_dir=(0, 0, 1), visible=False)
        dim_on = 14.0 <= t < 21.0
        y_d, z_d = -P1_CRANK, -78.0
        self.dim.place((P1_BEARING_X, y_d, z_d), (P1_LOAD_X, y_d, z_d), head=8, visible=dim_on)
        place_line(self.ext[0], (P1_BEARING_X, -6, -24), (P1_BEARING_X, y_d, z_d - 10), dim_on)
        place_line(self.ext[1], (P1_LOAD_X, y_d, -12), (P1_LOAD_X, y_d, z_d - 10), dim_on)

        place_dot(self.dot, self.point(th), 1.9, visible=t >= 21.0)

        # nominal bending stress, fixed in space: tension on top at the
        # bearing, falling to zero at the far bearing and toward the load line
        if t >= 21.0:
            w = self.spindle.world_points()
            x = w[:, 0]
            m = np.where(x >= P1_BEARING_X, (P1_LOAD_X - x) / (P1_LOAD_X - P1_BEARING_X),
                         np.clip((x + P1_BEARING_X) / (2 * P1_BEARING_X), 0, 1))
            self.spindle.paint(m * np.clip(w[:, 2] / (P1_D / 2), -1, 1),
                               blend=phase(t, 21.5, 23.0))
        else:
            self.spindle.paint(np.zeros(self.spindle.mesh.n_points), blend=0.0)

        wide = orbit((62, -40, 30), (-0.75, -1.0, 0.72), 720, -12 + 20 * phase(t, 0, 13))
        loads_cam = orbit((88, -60, -12), (-0.70, -1.0, 0.62), 640, 6)
        close = orbit((P1_BEARING_X + 12, -10, 0), (-0.35, -1.0, 0.38), 330, 0)
        closer = orbit((P1_BEARING_X + 50, 0, 0), (-0.28, -1.0, 0.3), 245, 0)
        if t < 13.0:
            cam = wide
        elif t < 21.0:
            cam = lerp(wide, loads_cam, phase(t, 13.0, 15.0))
        elif t < 33.0:
            turn_wide = orbit((70, -10, 0), (-0.62, -1.0, 0.42), 700, 4)
            cam = lerp(loads_cam, turn_wide, phase(t, 21.0, 22.5))
            cam = lerp(cam, close, phase(t, 26.0, 29.0))
        else:
            cam = lerp(close, closer, phase(t, 33.0, 35.0))
        self.camera(*cam)

    # -----------------------------------------------------------------
    def annotate(self, img, t, kind, t0, t1):
        pl = self.pl
        th = self.theta(t)
        pc = self.pedal_centre(th)
        if kind == "assemble" and t > 5.4:
            a = phase(t, 5.4, 6.0)
            callout(img, pl, (0, 0.292 * 200, 0.956 * 200), -80, -10, "bike frame", INK, alpha=a)
            callout(img, pl, (P1_BEARING_X, 0, 22), 70, -80, "bearing", INK, alpha=a)
            callout(img, pl, (P1_LOAD_X + 30, -P1_CRANK - 30, 10), 70, -40, "pedal", INK,
                    alpha=a)
        if kind == "labels":
            a = phase(t, 7.0, 7.6)
            callout(img, pl, (-20, -14, -15), -120, 50,
                    "bike frame:\nbottom-bracket shell", INK, alpha=a)
            callout(img, pl, (P1_BEARING_X + 6, -12, -18), 90, 70, "drive-side bearing", INK,
                    alpha=a)
            callout(img, pl, (72, 0, -10), -30, 120,
                    "spindle: solid, d = 20 mm,\nmachined AISI 1045 CD", INK, anchor="ma",
                    alpha=phase(t, 7.6, 8.2))
            callout(img, pl, (103, -110, 12), 40, -90, "crank, 170 mm", INK, anchor="ms",
                    alpha=phase(t, 8.2, 8.8))
            callout(img, pl, (P1_LOAD_X + 40, -P1_CRANK - 40, 10), 70, 40, "pedal", INK,
                    alpha=phase(t, 8.2, 8.8))
        if kind == "loads":
            a = phase(t, 13.4, 14.2)
            callout(img, pl, pc + np.array([0, 0, 110]), 60, -10, "600 N, straight down",
                    LOAD, alpha=a)
            callout(img, pl, ((P1_BEARING_X + P1_LOAD_X) / 2, -P1_CRANK, -78), 0, 12,
                    "117 mm", GRAY, anchor="ma", alpha=a)
            b = phase(t, 14.4, 15.2)
            callout(img, pl, (P1_BEARING_X, 0, P1_D / 2 + 1), -60, -120,
                    "critical section:\nat the drive-side bearing", CRIT, anchor="ms", alpha=b)
            c = phase(t, 15.4, 16.2)
            callout(img, pl, (P1_BEARING_X - 26, 0, -24), -70, 60, "M = 70.2 N\u00b7m",
                    LOAD, alpha=c)
            callout(img, pl, (P1_BEARING_X + 24, 0, 20), 50, -80, "T = 102 N\u00b7m",
                    LOAD, alpha=c)
        if kind == "turn":
            a = phase(t, 21.6, 22.4)
            if t < 26.5:
                callout(img, pl, pc + np.array([0, 0, 70]), 70, 0,
                        "the pedal force stays\nstraight down", LOAD, alpha=a)
            if t > 23.0:
                colorbar(img, 1090, 190, alpha=phase(t, 23.0, 23.6))
            if t > 29.0:
                b = phase(t, 29.0, 29.6)
                callout(img, pl, (P1_BEARING_X + 24, 0, 20), 40, -90,
                        "T = 102 N\u00b7m, treated as\nsteady at its peak", LOAD, alpha=b)
                callout(img, pl, (P1_BEARING_X - 26, 0, -24), -40, 70, "M = 70.2 N\u00b7m",
                        LOAD, alpha=b)
                callout(img, pl, self.point(th), -110, -40, "a point on the surface", INK,
                        alpha=b)
        if kind == "element":
            callout(img, pl, self.point(th), -90, -110, "the point", INK, anchor="ms")
            self.element_panel(img, th)

    def element_panel(self, img, th):
        """The stress element at the point: the bending stress follows the
        point's height (the load's direction is fixed), the shear does not."""
        from matplotlib.patches import FancyArrowPatch, Rectangle
        z = math.cos(th)                    # the point's height over the radius

        def draw(fig):
            ax = fig.add_axes([0, 0, 1, 1])
            ax.set_xlim(-2.4, 2.4)
            ax.set_ylim(-2.3, 2.5)
            ax.set_aspect("equal")
            ax.set_axis_off()
            ax.text(0, 2.25, "stress element at the point", ha="center", va="center",
                    fontsize=17, color=INK, weight="bold")
            ax.add_patch(Rectangle((-0.7, -0.7), 1.4, 1.4, fill=True, fc="#fde68a",
                                   ec=INK, lw=2.5))

            def arr(p, q, col):
                ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=22,
                                             lw=3, color=col))
            sl = 1.15 * z
            col = TENSION if z > 0 else COMPRESSION
            if abs(sl) > 0.04:
                for sg in (1, -1):
                    if z > 0:           # tension: arrows point away from the element
                        arr((sg * 0.78, 0), (sg * (0.78 + sl), 0), col)
                    else:               # compression: arrows point at it
                        arr((sg * (0.78 + abs(sl)), 0), (sg * 0.78, 0), col)
            tl = 0.62
            arr((-0.45 * tl, 0.84), (0.45 * tl, 0.84), LOAD)
            arr((0.45 * tl, -0.84), (-0.45 * tl, -0.84), LOAD)
            arr((0.84, -0.45 * tl), (0.84, 0.45 * tl), LOAD)
            arr((-0.84, 0.45 * tl), (-0.84, -0.45 * tl), LOAD)
            word = "tension" if z > 0.05 else ("compression" if z < -0.05 else "zero")
            ax.text(0, -1.5, f"bending stress: {word}", ha="center", fontsize=16,
                    color=col if abs(z) > 0.05 else GRAY)
            ax.text(0, -2.0, "torsional shear: steady", ha="center", fontsize=16, color=LOAD)
        panel(img, (870, 110), (370, 390), draw)


# ===================================================================== P2
# The breaker bar of HW 3 Problem 4 on a car's lug nut. World: x along the
# shank, out of the wheel; y across; z up; the hub's centre at the origin.
# Bar coordinates: the same axes, origin on the shank's axis at the shoulder
# (the critical section). The shank runs b = 200 mm to the handle's centre
# line, the handle a = 250 mm along -y to the grip's centre, and the force
# pushes straight down there, as in HW 3, so the top of the shank is the
# tension side, as the guide says. Pushing down on a handle that points to
# the mechanic's left turns the nut anticlockwise, which loosens it.
P2_A, P2_B, P2_D, P2_F = 250.0, 200.0, 16.0, 250.0
P2_PCD_R = 57.15                        # a 5 x 114.3 mm bolt circle
P2_ORIGIN = np.array([46.0, 0.0, P2_PCD_R])     # the shoulder, in world
P2_BEND_R = 18.0
P2_GAIN = 8.0                           # deflection drawn this many times larger


def p2_tire_profile():
    pts = []
    x0, x1, r0, r1, c = -112.0, 92.0, 206.0, 318.0, 44.0
    for cx, cr, a0, a1 in ((x1 - c, r1 - c, 0, 90), (x0 + c, r1 - c, 90, 180)):
        pts += fillet_arc(cx, cr, c, a0, a1, 12)
    pts = [(x1, r0)] + pts + [(x0, r0)]
    return pts


class BreakerBar(Movie):
    slug = "hw8-p2-breaker-bar"
    poster_t = 22.4
    segments = [
        (0.0, 7.0, "assemble", "A breaker bar on a lug nut"),
        (7.0, 13.0, "labels", "The breaker bar from Homework 3"),
        (13.0, 25.0, "pulls", "Each pull: from zero and back"),
        (25.0, 34.0, "shoulder", "The critical section: the shoulder"),
        (34.0, 42.0, "element", "Both stresses rise and fall together"),
    ]
    PULL = 3.6                          # s per pull, rest included

    def build(self):
        pl = self.pl
        tire = revolve_x(p2_tire_profile())
        self.tire = Part("tire", tire, "#1f2937", tol=1.0, ang=0.2).add(pl)
        rim = ring((-110, 0, 0), (1, 0, 0), 208, 198, 200)
        lips = [ring((x, 0, 0), (1, 0, 0), 215, 198, 8) for x in (-114, 86)]
        face = cyl((-14, 0, 0), (1, 0, 0), 199, 12)
        for k in range(5):
            a = math.radians(90 + 36 + 72 * k)
            face = face.cut(cyl((-20, 0, 0), (1, 0, 0), 1, 1).translate(V(0, 0, 0)))
            face = face.cut(cyl((-20, 128 * math.cos(a), 128 * math.sin(a)), (1, 0, 0), 46, 30))
        face = face.cut(cyl((-20, 0, 0), (1, 0, 0), 32, 30))
        wheel = rim.fuse(lips[0]).fuse(lips[1]).fuse(face)
        self.wheel = Part("wheel", wheel, "#d1d5db", tol=0.8, ang=0.2).add(pl)
        hub = cyl((-40, 0, 0), (1, 0, 0), 31, 44)
        self.hub = Part("hub", hub, "#6b7280", tol=0.5).add(pl)
        nuts = None
        for k in range(5):
            a = math.radians(90 + 72 * k)
            c = (0, P2_PCD_R * math.cos(a), P2_PCD_R * math.sin(a))
            n = hex_prism(c, (1, 0, 0), 19, 22).fuse(cyl(c, (1, 0, 0), 11.2, 4))
            nuts = n if nuts is None else nuts.fuse(n)
        self.nuts = Part("lug nuts", nuts, "#9ca3af", tol=0.3).add(pl)

        # the socket over the top nut, and the bar
        sock = cyl((-40, 0, 0), (1, 0, 0), 13.5, 38).translate(V(*P2_ORIGIN))
        self.socket = Part("socket", sock, "#cbd5e1", tol=0.3).add(pl)
        neck_r, rf = 6.0, 1.6
        prof = [(-9, 0), (-9, neck_r)] + fillet_arc(-rf, neck_r + rf, rf, 270, 360, 10) + [
            (0, P2_D / 2), (1.0, P2_D / 2), (1.0, 0)]
        neck = revolve_x(prof)
        path = (cq.Workplane("XY").moveTo(0.5, 0).lineTo(P2_B - P2_BEND_R, 0)
                .threePointArc((P2_B - P2_BEND_R + P2_BEND_R * math.sin(math.pi / 4),
                                -P2_BEND_R + P2_BEND_R * math.cos(math.pi / 4)),
                               (P2_B, -P2_BEND_R))
                .lineTo(P2_B, -P2_A - 50))
        body = (cq.Workplane("YZ", origin=(0.5, 0, 0)).circle(P2_D / 2)
                .sweep(path, transition="round").val())
        grip = cyl((P2_B, -P2_A + 50, 0), (0, -1, 0), 14.0, 100)
        bar = neck.fuse(body).fuse(grip)
        self.bar = Part("breaker bar", bar, PART, tol=0.15, stress=True).add(pl)
        self.bar_edges0 = self.bar.edges.points.copy()

        self.force = arrow_actor(pl)
        self.ring = ring_actor(pl, CRIT, minor=0.08)
        self.dot = dot_actor(pl, INK)
        self.dim_a, self.dim_b = Dimension(pl), Dimension(pl)

    # -----------------------------------------------------------------
    def load(self, t):
        """F / F_max: three pulls from zero and back, each a half sine with a
        rest, from t = 14 s, and again in the element segment."""
        def pulses(u):
            if u < 0:
                return 0.0
            k = u % self.PULL
            return math.sin(math.pi * k / 2.4) if k < 2.4 else 0.0
        if 13.0 <= t < 25.0:
            return pulses(t - 14.0)
        if 25.0 <= t < 34.0:
            return 1.0 * phase(t, 25.0, 26.5)
        if t >= 34.0:
            return pulses(t - 34.6)
        return 0.0

    def deform(self, pts, f):
        """Bar points (bar coordinates) under F = f F_max, drawn P2_GAIN times
        larger: the shank bends as a cantilever from the socket and twists
        evenly along its length; the handle rides on the shank's end and bends
        as a cantilever from the elbow."""
        x, y, z = pts[:, 0].copy(), pts[:, 1].copy(), pts[:, 2].copy()
        g = P2_GAIN * f
        d_shank, phi_tip, d_handle = 1.0 * g, 0.0245 * g, 1.95 * g   # mm, rad, mm at F_max
        s = np.clip(x, 0, P2_B) / P2_B
        on_handle = y < -P2_BEND_R + 0.5
        # the shank: a twist about its own axis, then the bending drop
        phi = phi_tip * np.where(on_handle, 1.0, s)
        c, sn = np.cos(phi), np.sin(phi)
        y2 = y * c - z * sn
        z2 = y * sn + z * c
        w = -d_shank * s ** 2 * (3 - s) / 2
        hs = np.clip(-y - P2_BEND_R, 0, P2_A) / (P2_A - P2_BEND_R)
        w_h = np.where(on_handle, -d_handle * hs ** 2 * (3 - hs) / 2, 0.0)
        return np.c_[x, y2, z2 + w + w_h]

    def update(self, t, kind, t0, t1):
        f = self.load(t)
        u_s = phase(t, 0.8, 3.4)
        u_b = phase(t, 1.8, 4.6)
        ex_s = trans(260 * (1 - u_s), 0, 0)
        ex_b = trans(360 * (1 - u_b), 0, 0)
        for prt in (self.tire, self.wheel, self.hub, self.nuts):
            prt.pose(opacity=1.0 - 0.0 * f)
        self.socket.pose(ex_s)
        m = ex_b @ trans(*P2_ORIGIN)
        pts = self.deform(self.bar.local, f)
        self.bar.mesh.points = pts
        self.bar.edges.points = self.deform(self.bar_edges0, f)
        self.bar.pose(m)
        # the nominal bending stress in the shank, tension on top
        if 13.0 <= t:
            xs = self.bar.local[:, 0]
            zs = self.bar.local[:, 2]
            ys = self.bar.local[:, 1]
            shank = ys > -P2_BEND_R + 0.5
            val = np.where(shank, f * (P2_B - np.clip(xs, 0, P2_B)) / P2_B
                           * np.clip(zs / (P2_D / 2), -1, 1), 0.0)
            self.bar.paint(val, blend=phase(t, 13.5, 14.5) * shank.astype(float))
        else:
            self.bar.paint(np.zeros(self.bar.mesh.n_points), blend=0.0)

        grip = self.grip_point(f)
        L = 175 * max(f, 0.0)
        place_arrow(self.force, grip + np.array([0, 0, 16 + L]), (0, 0, -1), L, width=175,
                    visible=t >= 13.0 and f > 0.03)
        on_ring = t >= 25.5
        place_ring(self.ring, P2_ORIGIN + np.array([0.6, 0, 0]), (1, 0, 0), P2_D / 2 + 1.2,
                   visible=on_ring)
        place_dot(self.dot, P2_ORIGIN + np.array([4.0, 0, P2_D / 2 + 0.3]), 1.6,
                  visible=t >= 27.0)
        dims = 10.0 <= t < 13.0
        zd = P2_PCD_R
        self.dim_b.place(P2_ORIGIN + np.array([0, 0, 48]), P2_ORIGIN + np.array([P2_B, 0, 48]),
                         head=9, visible=dims)
        self.dim_a.place(P2_ORIGIN + np.array([P2_B + 40, 0, 0]),
                         P2_ORIGIN + np.array([P2_B + 40, -P2_A, 0]), head=9, visible=dims)

        wide = orbit((130, -105, 10), (0.55, -0.72, 0.6), 860, -6 + 12 * phase(t, 0, 13))
        mid = orbit((150, -110, 30), (0.55, -0.72, 0.62), 820, 6)
        close = orbit(P2_ORIGIN + np.array([30, -8, 0]), (0.42, -0.85, 0.5), 250, 0)
        closer = orbit(P2_ORIGIN + np.array([62, -6, 0]), (0.38, -0.9, 0.42), 210, 0)
        if t < 13.0:
            cam = wide
        elif t < 25.0:
            cam = lerp(wide, mid, phase(t, 13.0, 15.0))
        elif t < 34.0:
            cam = lerp(mid, close, phase(t, 25.0, 27.5))
        else:
            cam = lerp(close, closer, phase(t, 34.0, 35.5))
        self.camera(*cam)

    def grip_point(self, f):
        p = self.deform(np.array([[P2_B, -P2_A, 14.0]]), f)[0]
        return p + P2_ORIGIN

    # -----------------------------------------------------------------
    def annotate(self, img, t, kind, t0, t1):
        pl = self.pl
        f = self.load(t)
        o = P2_ORIGIN
        if kind == "assemble" and t > 5.2:
            a = phase(t, 5.2, 5.8)
            callout(img, pl, (60, -215, 150), -40, -40, "a car's wheel", INK, alpha=a)
            callout(img, pl, o + np.array([P2_B, -P2_A + 30, 14]), -60, 70, "breaker bar",
                    INK, alpha=a)
        if kind == "labels":
            a = phase(t, 7.0, 7.6) * (1 - phase(t, 9.6, 10.0))
            callout(img, pl, (0, P2_PCD_R * math.cos(math.radians(162)),
                              P2_PCD_R * math.sin(math.radians(162)) - 9), -90, 70,
                    "lug nut", INK, alpha=a)
            callout(img, pl, o + np.array([-20, 0, 13.5]), -80, -90, "socket", INK, alpha=a)
            callout(img, pl, o + np.array([P2_B, -P2_A - 30, -14]), -40, 80, "grip", INK,
                    alpha=a)
            b = phase(t, 10.0, 10.6)
            callout(img, pl, o + np.array([P2_B * 0.3, 0, 8]), -150, -60,
                    "shank: solid, d = 16 mm,\nmachined AISI 1045 CD", INK, alpha=b)
            callout(img, pl, o + np.array([P2_B * 0.62, 0, 48]), 50, -40, "b = 200 mm", GRAY,
                    alpha=b)
            callout(img, pl, o + np.array([P2_B + 40, -P2_A * 0.5, 0]), 40, 30, "a = 250 mm",
                    GRAY, alpha=b)
        if kind == "pulls":
            a = phase(t, 13.6, 14.4)
            g = self.grip_point(f)
            callout(img, pl, g + np.array([0, 0, 90]), -70, -10, "handle force F", LOAD,
                    alpha=a * min(1.0, 3 * f))
            callout(img, pl, o + np.array([P2_B * 0.45, 0, 8]), -230, -90,
                    "the shank bends and twists\n(deflection drawn 8 times larger)", INK,
                    anchor="ms", alpha=phase(t, 16.0, 16.8))
            colorbar(img, 1100, 330, label="bending stress in the shank",
                     alpha=phase(t, 14.0, 14.8))
            self.force_panel(img, t, alpha=a)
        if kind == "shoulder":
            a = phase(t, 26.6, 27.4)
            callout(img, pl, o + np.array([0.6, 0, -P2_D / 2 - 2]), -40, 120,
                    "critical section: the shoulder\ninto the square drive", CRIT,
                    anchor="ma", alpha=a)
            b = phase(t, 28.0, 28.8)
            callout(img, pl, o + np.array([2.0, 0, P2_D / 2 + 1]), -80, -120,
                    "K_{f} = 1.7 in bending\nK_{fs} = 1.5 in torsion", CRIT,
                    anchor="ms", alpha=b)
            c = phase(t, 29.6, 30.4)
            callout(img, pl, o + np.array([4.0, 0, P2_D / 2 + 0.6]), 130, -90,
                    "top of the shank:\nbending peaks here", INK, alpha=c)
            colorbar(img, 1100, 330, label="bending stress in the shank")
        if kind == "element":
            callout(img, pl, o + np.array([4.0, 0, P2_D / 2 + 0.6]), -40, -120,
                    "the point at the top", INK, anchor="ms")
            self.element_panel(img, f)

    def force_panel(self, img, t, alpha=1.0):
        """The handle force against time, as in the statement's figure."""
        def draw(fig):
            ax = fig.add_axes([0.2, 0.25, 0.74, 0.6])
            tt = np.linspace(13.0, 25.0, 500)
            ff = np.array([self.load(v) for v in tt]) * P2_F
            ax.plot(tt, ff, color=LOAD, lw=1.2, alpha=0.25)
            m = tt <= t
            ax.plot(tt[m], ff[m], color=LOAD, lw=3)
            ax.plot([t], [self.load(t) * P2_F], "o", color=LOAD, ms=8)
            ax.set_ylim(-15, 290)
            ax.set_xlim(13.0, 25.0)
            ax.set_yticks([0, 125, 250])
            ax.set_xticks([])
            ax.tick_params(labelsize=13)
            ax.axhline(250, color=GRAY, lw=1, ls="--")
            ax.axhline(0, color=GRAY, lw=1, ls="--")
            for sd in ("top", "right"):
                ax.spines[sd].set_visible(False)
            ax.set_ylabel("F (N)", fontsize=14)
            ax.set_xlabel("time: one pull per lug nut", fontsize=13, color=GRAY)
        panel(img, (880, 40), (360, 230), draw, alpha=alpha)

    def element_panel(self, img, f):
        from matplotlib.patches import FancyArrowPatch, Rectangle

        def draw(fig):
            ax = fig.add_axes([0, 0, 1, 1])
            ax.set_xlim(-2.4, 2.4)
            ax.set_ylim(-2.3, 2.5)
            ax.set_aspect("equal")
            ax.set_axis_off()
            ax.text(0, 2.25, "stress element at the top", ha="center", va="center",
                    fontsize=17, color=INK, weight="bold")
            ax.add_patch(Rectangle((-0.7, -0.7), 1.4, 1.4, fill=True, fc="#fde68a",
                                   ec=INK, lw=2.5))

            def arr(p, q, col):
                ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=22,
                                             lw=3, color=col))
            sl = 1.15 * f
            if sl > 0.04:
                for sg in (1, -1):
                    arr((sg * 0.78, 0), (sg * (0.78 + sl), 0), TENSION)
            tl = 0.75 * f
            if tl > 0.03:
                arr((-0.45 * tl, 0.84), (0.45 * tl, 0.84), LOAD)
                arr((0.45 * tl, -0.84), (-0.45 * tl, -0.84), LOAD)
                arr((0.84, -0.45 * tl), (0.84, 0.45 * tl), LOAD)
                arr((-0.84, 0.45 * tl), (-0.84, -0.45 * tl), LOAD)
            ax.text(0, -1.5, "bending stress: zero, up, zero", ha="center", fontsize=15,
                    color=TENSION)
            ax.text(0, -2.0, "torsional shear: zero, up, zero", ha="center", fontsize=15,
                    color=LOAD)
        panel(img, (870, 110), (370, 390), draw)


# ===================================================================== P3
# The mid-drive spindle: x along it, toward the chainring (the drive side);
# y forward... here -y is forward; z up. The shoulder is at x = 0, from
# D = 24 mm (x < 0) down to d = 20 mm with a 2 mm fillet; the retaining-ring
# groove is on the 20 mm diameter at x = 40, cut to DIN 471 for a 20 mm shaft
# (19.0 mm root, 1.3 mm wide). The motor's output gear brings the torque in
# on the 24 mm section and the chainring takes it out past the groove, so the
# steady torque passes through both features, as the statement says. The
# moments are drawn where the statement puts them; nothing here derives them.
P3_GROOVE_X = 40.0


class MidDrive(Movie):
    slug = "hw8-p3-ebike-spindle"
    poster_t = 18.5
    segments = [
        (0.0, 7.0, "assemble", "An e-bike's mid-drive motor"),
        (7.0, 13.0, "inside", "The spindle carries a steady torque"),
        (13.0, 22.0, "features", "Two stress raisers on one spindle"),
        (22.0, 32.0, "loads", "The bending stays put; the spindle turns"),
        (32.0, 38.5, "both", "Run the check at each feature"),
        (38.5, 45.0, "governs", "The groove governs"),
    ]
    OMEGA = 2 * math.pi / 4.0

    def build(self):
        pl = self.pl
        prof = ([(-122, 0), (-122, 11), (-121, 12)]
                + fillet_arc(2, 12, 2, 180, 270, 12)
                + [(P3_GROOVE_X - 0.65, 10), (P3_GROOVE_X - 0.65, 9.5),
                   (P3_GROOVE_X + 0.65, 9.5), (P3_GROOVE_X + 0.65, 10),
                   (96, 10), (97, 9), (97, 0)])
        self.spindle = Part("spindle", revolve_x(prof), PART, tol=0.05, ang=0.08).add(pl)

        housing = (cq.Workplane("XY").box(112, 190, 180).edges().fillet(28).val()
                   .translate(V(-37, -35, 30)))
        housing = housing.cut(cyl((-130, 0, 0), (1, 0, 0), 23, 200))
        self.housing = Part("motor housing", housing, "#374151", tol=0.8, ang=0.2).add(pl)
        tubes = cyl_between((-37, -110, 105), (-37, -110 - 0.669 * 300, 105 + 0.743 * 300), 22)
        tubes = tubes.fuse(cyl_between((-37, 30, 115), (-37, 30 + 0.292 * 260, 115 + 0.956 * 260), 17))
        for sx in (12, -86):
            tubes = tubes.fuse(cyl_between((sx, 55, 0), (sx + (40 if sx > 0 else -40), 380, 40), 11))
        self.tubes = Part("frame", tubes, "#1e40af", tol=0.8).add(pl)
        self.motor = Part("motor", cyl((-88, -40, 55), (1, 0, 0), 37, 41), "#6b7280", tol=0.5).add(pl)
        self.pinion = Part("pinion", gear_disc((-45, -40, 55), (1, 0, 0), 10.5, 14, 12, 12),
                           "#9ca3af", tol=0.3).add(pl)
        self.gear = Part("output gear", gear_disc((-45, 0, 0), (1, 0, 0), 52, 56, 56, 12, 12.05),
                         "#9ca3af", tol=0.3).add(pl)
        brg = lambda x0, ri, ro: ring((x0, 0, 0), (1, 0, 0), ro, ri, 12)
        self.bearings = Part("bearings", brg(-92, 12.05, 23.5).fuse(brg(3, 10.05, 21)),
                             "#cbd5e1", tol=0.3).add(pl)
        self.spacer = Part("spacer", ring((15, 0, 0), (1, 0, 0), 13, 10.05, P3_GROOVE_X - 0.7 - 15),
                           "#94a3b8", tol=0.3).add(pl)
        clip = ring((P3_GROOVE_X - 0.6, 0, 0), (1, 0, 0), 12.6, 9.5, 1.2)
        clip = clip.cut(box(P3_GROOVE_X - 2, P3_GROOVE_X + 2, -2.5, 2.5, 8, 14))
        for sy in (1, -1):
            clip = clip.fuse(cyl((P3_GROOVE_X - 0.6, sy * 4.2, 13.2), (1, 0, 0), 1.9, 1.2))
        self.clip = Part("retaining ring", clip, "#111827", tol=0.08, edges=False).add(pl)
        ringed = gear_disc((62, 0, 0), (1, 0, 0), 76, 80, 38, 3, 60)
        spider = cyl((55, 0, 0), (1, 0, 0), 18, 15)
        for k in range(4):
            a = math.radians(45 + 90 * k)
            spider = spider.fuse(cyl_between((62, 0, 0), (62, 66 * math.cos(a), 66 * math.sin(a)), 6))
        self.chainring = Part("chainring", ringed.fuse(spider), "#1f2937", tol=0.4).add(pl)
        self.cranks = []
        for x0, sgn in ((84, 1), (-124, -1)):
            wp = cq.Workplane("YZ", origin=(x0, 0, 0))
            arm = (wp.moveTo(0, 19).lineTo(-170 * sgn, 13).lineTo(-170 * sgn, -13)
                   .lineTo(0, -19).close().extrude(14).val())
            arm = arm.fuse(cyl((x0, 0, 0), (1, 0, 0), 19, 14)).fuse(
                cyl((x0, -170 * sgn, 0), (1, 0, 0), 13, 14))
            self.cranks.append(Part("crank", arm, "#4b5563", tol=0.5).add(pl))

        self.m_arcs = [arc_actor(pl, LOAD, sweep=140, start=20, tube_r=0.045, head_len=0.24,
                                 head_r=0.11) for _ in range(2)]
        self.t_arc = arc_actor(pl, LOAD, sweep=270, tube_r=0.06, head_len=0.32, head_r=0.15)
        self.rings = [ring_actor(pl, CRIT, minor=0.07) for _ in range(2)]
        self.dots = [dot_actor(pl, INK) for _ in range(2)]
        self.glow = ring_actor(pl, CRIT, minor=0.16)

    # -----------------------------------------------------------------
    def theta(self, t):
        if t < 22.0:
            return 0.0
        return self.OMEGA * (t - 22.5) * phase(t, 22.0, 23.0)

    def points(self, th):
        """The two critical points on the surface, on top at angle zero: the
        root of the shoulder fillet and the root of the groove."""
        sp = rot((1, 0, 0), th)
        a = sp @ np.array([1.0, 0, 10.0 + 0.6, 1.0])
        b = sp @ np.array([P3_GROOVE_X, 0, 9.5 + 0.5, 1.0])
        return a[:3], b[:3]

    def update(self, t, kind, t0, t1):
        th = self.theta(t)
        spin = rot((1, 0, 0), th)
        u_sp, u_r, u_l = phase(t, 0.6, 3.4), phase(t, 2.2, 4.8), phase(t, 3.0, 5.4)
        see = phase(t, 7.0, 8.4)
        close = phase(t, 13.0, 15.0)
        self.tubes.pose(opacity=1 - 0.85 * see - 0.15 * close)
        self.housing.pose(opacity=1 - 0.88 * see - 0.12 * close)
        for prt in (self.motor, self.pinion):
            prt.pose(opacity=1 - 0.7 * close)
        self.spindle.pose(trans(-360 * (1 - u_sp), 0, 0) @ spin)
        self.gear.pose(trans(-360 * (1 - u_sp), 0, 0) @ spin, opacity=1 - 0.6 * close)
        self.bearings.pose(opacity=1 - 0.75 * close)
        self.spacer.pose(trans(260 * (1 - u_r), 0, 0) @ spin, opacity=1 - 0.6 * close)
        # the retaining ring lifts out of its groove to show it, then goes back
        lift = phase(t, 15.5, 16.5) * (1 - phase(t, 20.5, 21.5))
        clip_m = trans(260 * (1 - u_r) + 13 * lift, 0, 0) @ spin
        self.clip.pose(clip_m)
        fade_ring = 1 - 0.9 * close
        self.chainring.pose(trans(300 * (1 - u_r), 0, 0) @ spin, opacity=fade_ring)
        self.cranks[0].pose(trans(300 * (1 - u_r), 0, 0) @ spin, opacity=fade_ring)
        self.cranks[1].pose(trans(-300 * (1 - u_l), 0, 0) @ spin, opacity=fade_ring)

        loads = t >= 22.0
        place_arc(self.m_arcs[0], (1.0, 0, 0), (0, 1, 0), 17, x_dir=(1, 0, 0), visible=loads)
        place_arc(self.m_arcs[1], (P3_GROOVE_X, 0, 0), (0, 1, 0), 14.5, x_dir=(1, 0, 0),
                  visible=loads)
        place_arc(self.t_arc, (21.0, 0, 0), (1, 0, 0), 17, x_dir=(0, 0, 1), visible=loads)
        rings_on = t >= 14.5
        place_ring(self.rings[0], (1.0, 0, 0), (1, 0, 0), 11.6, visible=rings_on)
        place_ring(self.rings[1], (P3_GROOVE_X, 0, 0), (1, 0, 0), 11.2,
                   visible=rings_on and t < 38.5)
        pa, pb = self.points(th)
        place_dot(self.dots[0], pa, 0.9, visible=t >= 22.5)
        place_dot(self.dots[1], pb, 0.9, visible=t >= 22.5)
        g = phase(t, 38.6, 39.4)
        place_ring(self.glow, (P3_GROOVE_X, 0, 0), (1, 0, 0), 11.8, visible=g > 0.02)

        wide = orbit((-10, -30, 40), (0.75, -1.0, 0.62), 760, -10 + 20 * phase(t, 0, 13))
        mid = orbit((10, -20, 20), (0.55, -1.0, 0.5), 520, 0)
        feat = orbit((20, 0, 0), (0.28, -1.0, 0.42), 170, 0)
        loads_cam = orbit((22, 0, -4), (0.32, -1.0, 0.38), 190, 0)
        if t < 7.0:
            cam = wide
        elif t < 13.0:
            cam = lerp(wide, mid, phase(t, 7.0, 9.5))
        elif t < 22.0:
            cam = lerp(mid, feat, phase(t, 13.0, 15.5))
        else:
            cam = lerp(feat, loads_cam, phase(t, 22.0, 24.0))
        self.camera(*cam)

    # -----------------------------------------------------------------
    def annotate(self, img, t, kind, t0, t1):
        pl = self.pl
        th = self.theta(t)
        if kind == "assemble" and t > 5.5:
            a = phase(t, 5.5, 6.1)
            callout(img, pl, (-37, -35, 120), -90, -40, "mid-drive motor", INK, alpha=a)
            callout(img, pl, (63, 0, -80), 60, 60, "chainring", INK, alpha=a)
            callout(img, pl, (-117, 90, -100), -80, 30, "crank", INK, alpha=a)
        if kind == "inside":
            a = phase(t, 8.6, 9.2)
            callout(img, pl, (-39, 0, -56), -90, 60, "output gear: torque in", LOAD, alpha=a)
            callout(img, pl, (-70, -40, 92), -60, -60, "motor", INK, alpha=a)
            callout(img, pl, (63, 0, 80), 40, -70, "chainring: torque out", LOAD, alpha=a)
            callout(img, pl, (30, 0, -10), 30, 110,
                    "spindle: machined AISI 1045 CD", INK, anchor="ma",
                    alpha=phase(t, 9.4, 10.0))
        if kind == "features":
            a = phase(t, 15.0, 15.6)
            callout(img, pl, (1.0, 0, 12), -40, -110,
                    "shoulder: D = 24 mm to d = 20 mm,\nfillet r = 2 mm",
                    INK, anchor="ms", alpha=a)
            b = phase(t, 16.6, 17.2)
            callout(img, pl, (P3_GROOVE_X, 0, 10), 70, -110,
                    "retaining-ring groove\non the 20 mm diameter", INK, anchor="ms", alpha=b)
            c = phase(t, 18.0, 18.6)
            callout(img, pl, (1.0, 0, -11.6), -60, 90,
                    "K_{t} = 1.63, K_{ts} = 1.34\nq = 0.80, q_{s} = 0.84", CRIT,
                    anchor="ma", alpha=c)
            callout(img, pl, (P3_GROOVE_X, 0, -11.2), 60, 90,
                    "K_{f} = 5.0, K_{fs} = 3.0\n(q = 1)", CRIT, anchor="ma", alpha=c)
        if kind in ("loads", "both", "governs"):
            a = phase(t, 22.4, 23.2) if kind == "loads" else 1.0
            callout(img, pl, (-8, 0, -15), -60, 80, "M = 50 N\u00b7m", LOAD, alpha=a)
            callout(img, pl, (P3_GROOVE_X + 8, 0, -12.5), 60, 80, "M = 15 N\u00b7m", LOAD,
                    alpha=a)
            callout(img, pl, (21.0, 0, 17), 20, -100, "T = 60 N\u00b7m, steady,\nthrough both",
                    LOAD, anchor="ms", alpha=a)
        if kind == "loads" and t > 25.0:
            b = phase(t, 25.0, 25.6)
            panel_text(img, (40, 40), ["Both moments keep their direction",
                                       "while the spindle turns."], alpha=b)
        if kind == "both":
            pa, pb = self.points(th)
            a = phase(t, 32.4, 33.0)
            callout(img, pl, (1.0, 0, 12.6), -120, -60, "check here", CRIT, alpha=a)
            callout(img, pl, (P3_GROOVE_X, 0, 12.0), 120, -60, "and here", CRIT, alpha=a)
        if kind == "governs":
            a = phase(t, 39.2, 39.8)
            callout(img, pl, (P3_GROOVE_X, 0, 12.0), 110, -70,
                    "the retaining-ring\ngroove governs", CRIT, size=26, alpha=a)


def panel_text(img, xy, lines, alpha=1.0, size=21):
    """A small white panel with a few lines of plain text."""
    from PIL import Image, ImageDraw
    layer = img.copy()
    d = ImageDraw.Draw(layer, "RGBA")
    w = max(rich_width(d, ln, size) for ln in lines) + 32
    h = len(lines) * size * 1.35 + 22
    x, y = xy
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=(255, 255, 255, 236),
                        outline=(209, 213, 219, 255), width=2)
    d = ImageDraw.Draw(layer)
    for i, ln in enumerate(lines):
        rich_text(d, (x + 16, y + 11 + (i + 0.5) * size * 1.35), ln, size, INK, anchor="lm",
                  halo=0)
    img.paste(Image.blend(img, layer, alpha) if alpha < 0.98 else layer)


# ===================================================================== P4
# A garden cart, then its wheel carried two ways, side by side as in the
# statement's figure. Each design is built in its own coordinates: x along
# the axle toward the wheel, -y forward, z up, the wheel's centre at x = 85,
# section A at x = 35, just inboard of the wheel. The ground pushes up on the
# tire, so at A the bottom of the axle is the tension side in both designs.
# The axle is not colored by stress: as a beam it carries a larger moment at
# the clamp face than at A, and the statement names A as the section to
# check, so the frame shows A, the point on its surface and the given moment.
P4_D, P4_WHEEL_X, P4_A_X, P4_R = 15.0, 85.0, 35.0, 190.0
P4_ORIGIN = {"A": np.array([-330.0, 3000.0, 0.0]), "B": np.array([250.0, 3000.0, 0.0])}
P4_BUMP = 1.3                           # s between bumps
P4_REV = 3.2                            # s per wheel revolution
P4_V = 2 * math.pi * P4_R / P4_REV      # ground speed, mm/s


def p4_wheel(x0):
    """A cart wheel on the x axis at x0: tire, rim with spokes, hub."""
    prof = []
    for a in np.linspace(-math.pi / 2, math.pi / 2, 16):
        prof.append((x0 + 40 * math.sin(a), P4_R - 36 + 36 * math.cos(a)))
    prof = [(x0 + 40, P4_R - 40)] + prof[::-1] + [(x0 - 40, P4_R - 40)]
    tire = revolve_x(prof)
    rim = ring((x0 - 30, 0, 0), (1, 0, 0), P4_R - 38, P4_R - 48, 60)
    hub = ring((x0 - 25, 0, 0), (1, 0, 0), 24, 8.0, 50)
    spokes = None
    for k in range(5):
        a = 2 * math.pi * k / 5
        sp = cyl_between((x0, 20 * math.cos(a), 20 * math.sin(a)),
                         (x0, (P4_R - 46) * math.cos(a), (P4_R - 46) * math.sin(a)), 9)
        spokes = sp if spokes is None else spokes.fuse(sp)
    return tire, rim.fuse(hub).fuse(spokes)


class CartAxles(Movie):
    slug = "hw8-p4-cart-axles"
    poster_t = 18.0
    segments = [
        (0.0, 6.5, "cart", "A garden cart"),
        (6.5, 13.0, "designs", "Two ways to carry the wheel"),
        (13.0, 25.0, "bumps", "Same bumps, same moment at A"),
        (25.0, 32.0, "designA", "Design A: the axle stays still"),
        (32.0, 39.0, "designB", "Design B: the axle turns with the wheel"),
        (39.0, 45.0, "both", "Same loads, two ways to carry them"),
    ]

    def build(self):
        pl = self.pl
        # ---- the cart, at the origin: x across, -y forward, ground at z = 0
        outer = box(-300, 300, -330, 470, 380, 650)
        inner = box(-296, 296, -326, 466, 384, 660)
        self.tray = Part("tray", outer.cut(inner), "#15803d", tol=1.0).add(pl)
        rails = None
        for sx in (-285, 285):
            r_ = box(sx - 15, sx + 15, -420, 760, 345, 375)
            rails = r_ if rails is None else rails.fuse(r_)
        for y0 in (-380, 420):
            rails = rails.fuse(box(-285, 285, y0 - 12, y0 + 12, 350, 372))
        for sx in (-285, 285):
            rails = rails.fuse(box(sx - 10, sx + 10, -12, 12, 190, 350))
            rails = rails.fuse(cyl_between((sx, -400, 360), (sx, -430, 0), 11))
        handle = tube([(-285, 750, 365), (-285, 900, 760), (285, 900, 760), (285, 750, 365)], 13)
        self.cart_frame = Part("cart frame", rails.fuse(handle), "#334155", tol=0.8).add(pl)
        self.cart_wheels = []
        for sgn in (1, -1):
            tire, rest = p4_wheel(0)
            m = trans(sgn * 375, 0, 190) @ (rot((0, 0, 1), math.pi) if sgn < 0 else np.eye(4))
            t_ = Part("tire", tire, "#1f2937", tol=1.0, ang=0.2).add(pl)
            r_ = Part("rim", rest, "#e5e7eb", tol=0.8).add(pl)
            self.cart_wheels.append((t_, r_, m))
        stub = cyl((285, 0, 190), (1, 0, 0), 7.5, 130).fuse(cyl((-415, 0, 190), (1, 0, 0), 7.5, 130))
        self.cart_axles = Part("stub axles", stub, PART, tol=0.3).add(pl)

        # ---- the two designs, side by side
        self.parts = {}
        for key in ("A", "B"):
            o = P4_ORIGIN[key]
            T = trans(*o)
            rail = box(-150, 30, -150, 150, 120, 150) if key == "A" else box(-150, 30, -150, 150, 120, 150)
            if key == "A":
                clamp = box(-45, 0, -30, 30, -32, 120).cut(cyl((-50, 0, 0), (1, 0, 0), 7.6, 60))
                clamp = clamp.fuse(cyl((-22, -40, 22), (0, 1, 0), 5, 80))
                frame = rail.fuse(clamp)
                axle = revolve_x([(-45, 0), (-45, 7.5), (128, 7.5), (128, 0)])
                extra = hex_prism((112, 0, 0), (1, 0, 0), 22, 10).fuse(
                    ring((108, 0, 0), (1, 0, 0), 14, 7.6, 4))
                bearings = ring((P4_WHEEL_X - 23, 0, 0), (1, 0, 0), 20, 7.6, 10).fuse(
                    ring((P4_WHEEL_X + 13, 0, 0), (1, 0, 0), 20, 7.6, 10))
            else:
                frame = rail
                for x0 in (-105, -20):
                    blk = box(x0, x0 + 20, -32, 32, -28, 120).cut(cyl((x0 - 1, 0, 0), (1, 0, 0), 17, 22))
                    frame = frame.fuse(blk)
                axle = revolve_x([(-115, 0), (-115, 7.5), (128, 7.5), (128, 0)])
                key_ = box(P4_WHEEL_X - 20, P4_WHEEL_X + 20, -2.5, 2.5, 6.0, 10.0)
                axle = axle.fuse(key_)
                extra = hex_prism((112, 0, 0), (1, 0, 0), 22, 10).fuse(
                    ring((108, 0, 0), (1, 0, 0), 14, 7.6, 4))
                bearings = ring((-105, 0, 0), (1, 0, 0), 16.9, 7.6, 20).fuse(
                    ring((-20, 0, 0), (1, 0, 0), 16.9, 7.6, 20))
            tire, rest = p4_wheel(P4_WHEEL_X)
            d = {
                "frame": Part("frame", frame, "#334155", tol=0.5).add(pl),
                "axle": Part("axle", axle, PART, tol=0.12).add(pl),
                "nut": Part("nut", extra, "#9ca3af", tol=0.2).add(pl),
                "bearings": Part("bearings", bearings, "#cbd5e1", tol=0.3).add(pl),
                "tire": Part("tire", tire, "#1f2937", tol=1.0, ang=0.2).add(pl),
                "rim": Part("rim", rest, "#e5e7eb", tol=0.6).add(pl),
                "ground": Part("ground", box(P4_WHEEL_X - 50, P4_WHEEL_X + 50, -520, 520,
                                             -P4_R - 14, -P4_R), "#d6d3d1", tol=1.0).add(pl),
                "T": T,
            }
            d["bumps"] = [Part("bump", cyl((P4_WHEEL_X - 50, 0, -P4_R - 2), (1, 0, 0), 11, 100),
                               "#a8a29e", tol=0.6).add(pl) for _ in range(4)]
            d["arrow"] = arrow_actor(pl)
            d["ring"] = ring_actor(pl, CRIT, minor=0.08)
            d["dot"] = dot_actor(pl, INK)
            self.parts[key] = d

    # -----------------------------------------------------------------
    def moment(self, t):
        """M at A, N m: 20 to 60 with every bump, from t = 13 s."""
        if t < 13.0:
            return 40.0
        return 40.0 - 20.0 * math.cos(2 * math.pi * (t - 13.0) / P4_BUMP)

    def wheel_angle(self, t):
        return 2 * math.pi * t / P4_REV

    def point(self, key, t):
        """The marked point on the surface at A, at the bottom at t = 13 s."""
        o = P4_ORIGIN[key]
        ang = self.wheel_angle(t) - self.wheel_angle(13.0) if key == "B" else 0.0
        p = rot((1, 0, 0), ang) @ np.array([P4_A_X, 0, -(P4_D / 2 + 0.4), 1.0])
        return p[:3] + o

    def update(self, t, kind, t0, t1):
        spin = self.wheel_angle(t)
        cart = t < 8.0
        u = phase(t, 0.5, 3.5)
        for sgn, (tire, rim, m) in zip((1, -1), self.cart_wheels):
            mm = trans(sgn * 260 * (1 - u), 0, 0) @ m @ rot((1, 0, 0), spin * sgn)
            tire.pose(mm, visible=cart)
            rim.pose(mm, visible=cart)
        for prt in (self.tray, self.cart_frame, self.cart_axles):
            prt.pose(visible=cart)
        M = self.moment(t)
        for key, d in self.parts.items():
            T = d["T"]
            ws = rot((1, 0, 0), spin)
            for name in ("frame", "bearings", "ground"):
                d[name].pose(T, visible=not cart)
            ghost = 1.0 - 0.6 * phase(t, 13.0, 14.0) - 0.28 * (phase(t, 25.0, 26.0) - phase(t, 39.0, 40.0))
            d["tire"].pose(T @ ws, visible=not cart, opacity=ghost)
            d["rim"].pose(T @ ws, visible=not cart, opacity=ghost)
            turn = ws if key == "B" else np.eye(4)
            d["axle"].pose(T @ turn, visible=not cart)
            d["nut"].pose(T @ turn, visible=not cart)
            # the ground slides back under the wheel; a bump is under it
            # each time the moment peaks
            gap = P4_V * P4_BUMP
            lead = (P4_V * (t - 13.0 - P4_BUMP / 2)) % gap
            for k, bp in enumerate(d["bumps"]):
                yk = (k - 1) * gap - lead
                bp.pose(T @ trans(0, yk, 0), visible=not cart and t >= 13.0 and abs(yk) < 500)
            L = 60 + 140 * (M - 20) / 40
            tip = T[:3, 3] + np.array([P4_WHEEL_X + 62, 0, -P4_R + 6])
            place_arrow(d["arrow"], tip - np.array([0, 0, L]), (0, 0, 1), L, width=110,
                        visible=t >= 13.0)
            place_ring(d["ring"], T[:3, 3] + np.array([P4_A_X, 0, 0]), (1, 0, 0), P4_D / 2 + 1.2,
                       visible=t >= 8.0)
            place_dot(d["dot"], self.point(key, t), 1.7, visible=t >= 13.0)

        mid = (P4_ORIGIN["A"] + P4_ORIGIN["B"]) / 2 + np.array([60, 0, -40])
        cart_cam = orbit((0, 150, 300), (0.9, -1.0, 0.55), 2300, -15 + 25 * phase(t, 0, 8))
        side = orbit(mid + np.array([70, 0, 0]), (0.18, -1.0, 0.3), 1480, 0)
        a_cam = orbit(P4_ORIGIN["A"] + np.array([P4_A_X, 0, 0]), (-0.38, -1.0, -0.12), 210, 0)
        b_cam = orbit(P4_ORIGIN["B"] + np.array([P4_A_X, 0, 0]), (-0.38, -1.0, -0.12), 210, 0)
        if t < 6.5:
            cam = cart_cam
        elif t < 8.0:
            cam = cart_cam
        elif t < 25.0:
            cam = side
        elif t < 32.0:
            cam = lerp(side, a_cam, phase(t, 25.0, 27.0))
        elif t < 39.0:
            cam = lerp(a_cam, b_cam, phase(t, 32.0, 34.0))
        else:
            cam = lerp(b_cam, side, phase(t, 39.0, 41.0))
        self.camera(*cam)

    # -----------------------------------------------------------------
    def annotate(self, img, t, kind, t0, t1):
        pl = self.pl
        oa, ob = P4_ORIGIN["A"], P4_ORIGIN["B"]
        if kind == "cart" and t > 3.8:
            a = phase(t, 3.8, 4.4)
            callout(img, pl, (0, 0, 650), -60, -50, "tray", INK, alpha=a)
            callout(img, pl, (375 + 30, 0, 190 + 120), 60, -60, "wheel", INK, alpha=a)
            callout(img, pl, (330, 0, 190), 90, 60, "axle", INK, alpha=a)
        if kind == "designs" or (kind == "bumps" and t < 15.0):
            a = phase(t, 8.0, 8.6) if kind == "designs" else 1 - phase(t, 14.0, 15.0)
            callout(img, pl, oa + np.array([-20, 0, 125]), 10, -60,
                    "Design A: the axle is clamped to the frame;\nthe wheel turns on bearings in its hub",
                    INK, anchor="ms", size=19, alpha=a)
            callout(img, pl, ob + np.array([-60, 0, 125]), 10, -60,
                    "Design B: the wheel is keyed to the axle;\nthe axle turns in bearings on the frame",
                    INK, anchor="ms", size=19, alpha=a)
            b = phase(t, 9.6, 10.2) if kind == "designs" else a
            for o in (oa, ob):
                callout(img, pl, o + np.array([P4_A_X, 0, -9]), -30, 70, "A", CRIT, size=26,
                        anchor="ma", alpha=b)
            callout(img, pl, oa + np.array([P4_A_X - 30, 0, 7]), -20, -150 + 10,
                    "axle: solid, d = 15 mm,\nmachined AISI 1045 CD", INK, anchor="ms", size=19,
                    alpha=phase(t, 11.0, 11.6) if kind == "designs" else a)
        if kind in ("bumps", "both"):
            a = phase(t, 13.6, 14.2) if kind == "bumps" else 1.0
            M = self.moment(t)
            for o in (oa, ob):
                callout(img, pl, o + np.array([P4_WHEEL_X + 62, 0, -P4_R - 90]), 50, 30,
                        "ground reaction:\nalways up", LOAD, size=19, alpha=a)
            self.moment_panel(img, t, alpha=a)
        if kind == "designA":
            a = phase(t, 27.0, 27.6)
            callout(img, pl, self.point("A", t), -160, 110, "this point stays at the bottom",
                    INK, anchor="ma", alpha=a)
            text_at(img, pl, oa + np.array([P4_A_X, 0, -24]), "tension side", TENSION, size=21,
                    alpha=a)
            text_at(img, pl, oa + np.array([P4_A_X, 0, 26]), "compression side", COMPRESSION,
                    size=21, alpha=a)
            self.moment_panel(img, t)
        if kind == "designB":
            a = phase(t, 34.0, 34.6)
            callout(img, pl, self.point("B", t), -170, -110, "this point goes round",
                    INK, alpha=a)
            text_at(img, pl, ob + np.array([P4_A_X, 0, -24]), "tension side", TENSION, size=21,
                    alpha=a)
            text_at(img, pl, ob + np.array([P4_A_X, 0, 26]), "compression side", COMPRESSION,
                    size=21, alpha=a)
            self.moment_panel(img, t)
        if kind == "both":
            for o, word in ((oa, "Design A"), (ob, "Design B")):
                text_at(img, pl, o + np.array([20, 0, 170]), word, INK, size=24)

    def moment_panel(self, img, t, alpha=1.0):
        def draw(fig):
            ax = fig.add_axes([0.2, 0.28, 0.74, 0.56])
            t0 = max(13.0, t - 5.0)
            tt = np.linspace(t0, t0 + 5.0, 300)
            mm = np.array([self.moment(v) for v in tt])
            m = tt <= t
            ax.plot(tt, mm, color=LOAD, lw=1.2, alpha=0.25)
            ax.plot(tt[m], mm[m], color=LOAD, lw=3)
            ax.plot([t], [self.moment(t)], "o", color=LOAD, ms=8)
            ax.set_ylim(0, 70)
            ax.set_yticks([0, 20, 40, 60])
            ax.set_xticks([])
            ax.tick_params(labelsize=12)
            for sd in ("top", "right"):
                ax.spines[sd].set_visible(False)
            ax.set_ylabel("M at A (N\u00b7m)", fontsize=13)
            ax.set_xlabel("time, over the bumps", fontsize=12, color=GRAY)
        panel(img, (990, 16), (270, 170), draw, alpha=alpha)


# ===================================================================== P5
# A BMX race bike's rear wheel: x along the axle, toward the drive side; -y
# forward; z up; the hub's centre at the origin. The axle is clamped in the
# dropouts by its nuts and the hub turns on bearings round it, as the
# homework's context notes, which is why the statement's amplitudes are
# "equivalent fully reversed" ones with the mean stress folded in. The
# statement does not say where the critical section is; it is drawn on the
# drive side between the hub's bearing and the dropout, where the axle's
# unsupported span is longest. Its diameter is not labeled because the
# statement does not give one (the 15 mm drawn matches S_e = 220 MPa in the
# reference data). Arrow lengths follow each block's amplitude.
P5_CRIT_X = 50.0
P5_BLOCKS = [("Jump landings", 400, "200"), ("Rhythm-section hits", 300, "1,000"),
             ("Chain pull while pedaling", 180, "50,000")]


class BmxAxle(Movie):
    slug = "hw8-p5-bmx-axle"
    poster_t = 17.0
    segments = [
        (0.0, 7.0, "assemble", "A BMX race bike's rear wheel"),
        (7.0, 13.5, "inside", "The hub turns; the axle stays put"),
        (13.5, 20.5, "landings", "Block 1: jump landings"),
        (20.5, 27.5, "hits", "Block 2: rhythm-section hits"),
        (27.5, 35.0, "chain", "Block 3: chain pull while pedaling"),
        (35.0, 42.0, "weekend", "One race weekend, three blocks"),
    ]
    REV = 2.4                           # s per wheel turn while pedaling

    def build(self):
        pl = self.pl
        axle = revolve_x([(-76, 0), (-76, 6.5), (-75, 7.5), (75, 7.5), (76, 6.5), (76, 0)])
        self.axle = Part("axle", axle, PART, tol=0.08).add(pl)
        nuts = hex_prism((61, 0, 0), (1, 0, 0), 19, 10).fuse(hex_prism((-71, 0, 0), (1, 0, 0), 19, 10))
        self.nuts = Part("axle nuts", nuts, "#9ca3af", tol=0.2).add(pl)
        frame = None
        for sx in (1, -1):
            plate = box(sx * 55 - (6 if sx < 0 else 0), sx * 55 + (6 if sx > 0 else 0), -45, 25, -23, 23)
            plate = plate.cut(box(-80, 80, -2, 30, -7.6, 7.6))
            cs = cyl_between((sx * 58, -30, 0), (sx * 32, -420, -10), 11)
            ss = cyl_between((sx * 58, -20, 18), (sx * 32, -260, 430), 9)
            part = plate.fuse(cs).fuse(ss)
            frame = part if frame is None else frame.fuse(part)
        self.bike = Part("frame", frame, "#334155", tol=0.8).add(pl)
        shell = revolve_x([(-34, 9.0), (-34, 31), (-30, 31), (-30, 19), (28, 19), (28, 31),
                           (32, 31), (32, 9.0)])
        cog = gear_disc((40, 0, 0), (1, 0, 0), 30, 34.5, 16, 3, 12)
        driver = ring((32, 0, 0), (1, 0, 0), 14, 9.0, 12)
        self.hub = Part("hub", shell.fuse(driver), "#d1d5db", tol=0.3).add(pl)
        self.cog = Part("cog", cog, "#374151", tol=0.3).add(pl)
        self.bearings = Part("hub bearings", ring((-30, 0, 0), (1, 0, 0), 15, 7.6, 9).fuse(
            ring((33, 0, 0), (1, 0, 0), 13.5, 7.6, 9)), "#94a3b8", tol=0.3).add(pl)
        spokes = None
        for k in range(36):
            side = 31.0 if k % 2 == 0 else -33.0
            a0 = 2 * math.pi * k / 36
            a1 = a0 + (0.35 if k % 4 < 2 else -0.35)
            sp = cyl_between((side, 27 * math.cos(a0), 27 * math.sin(a0)),
                             (side * 0.25, 196 * math.cos(a1), 196 * math.sin(a1)), 1.0)
            spokes = sp if spokes is None else spokes.fuse(sp)
        self.spokes = Part("spokes", spokes, "#9ca3af", tol=0.4, edges=False).add(pl)
        rim = ring((-16, 0, 0), (1, 0, 0), 204, 193, 32)
        self.rim = Part("rim", rim, "#e5e7eb", tol=0.8).add(pl)
        prof = []
        for a in np.linspace(-math.pi / 2, math.pi / 2, 18):
            prof.append((25 * math.sin(a), 226 + 24 * math.cos(a)))
        tire = revolve_x([(25, 203)] + prof[::-1] + [(-25, 203)])
        self.tire = Part("tire", tire, "#1f2937", tol=1.0, ang=0.2).add(pl)
        chain = box(38.5, 41.5, -420, 0, 31.5, 36.5).fuse(box(38.5, 41.5, -420, 0, -36.5, -31.5))
        self.chain = Part("chain", chain, "#111827", tol=0.5, edges=False).add(pl)

        self.f_ground = arrow_actor(pl)
        self.f_chain = arrow_actor(pl)
        self.ring = ring_actor(pl, CRIT, minor=0.09)
        self.glow = ring_actor(pl, CRIT, minor=0.2)

    # -----------------------------------------------------------------
    def block(self, t):
        for i, (lo, hi) in enumerate(((13.5, 20.5), (20.5, 27.5), (27.5, 35.0))):
            if lo <= t < hi:
                return i
        return None

    def pulse(self, t, t0, period):
        u = (t - t0) % period
        return max(0.0, math.sin(math.pi * u / (0.55 * period))) if u < 0.55 * period else 0.0

    def update(self, t, kind, t0, t1):
        spin = rot((1, 0, 0), -2 * math.pi * max(t - 27.5, 0) / self.REV
                   if 27.5 <= t < 35.0 else 0.0)
        if t >= 35.0:
            spin = rot((1, 0, 0), -2 * math.pi * (35.0 - 27.5) / self.REV)
        u_w, u_a, u_n = phase(t, 0.5, 3.0), phase(t, 2.0, 4.3), phase(t, 3.6, 5.6)
        drop = trans(0, 0, -420 * (1 - u_w))
        see = phase(t, 7.0, 8.5) * (1 - 0.0 * phase(t, 35.0, 36.0))
        wheel_op = 1 - 0.72 * see
        self.bike.pose(opacity=1 - 0.6 * (phase(t, 7.0, 8.5) - phase(t, 13.5, 14.5))
                       - 0.45 * phase(t, 35.0, 36.0))
        self.axle.pose(trans(260 * (1 - u_a), 0, 0))
        self.nuts.pose(trans(0, 0, 0) @ trans(120 * (1 - u_n), 0, 0))
        for prt in (self.hub, self.cog):
            prt.pose(drop @ spin, opacity=1 - 0.55 * see if prt is self.hub else 1.0)
        self.bearings.pose(drop, opacity=1.0)
        for prt in (self.spokes, self.rim, self.tire):
            prt.pose(drop @ spin, opacity=wheel_op)
        self.chain.pose(opacity=1.0, visible=t >= 5.0)
        place_ring(self.ring, (P5_CRIT_X, 0, 0), (1, 0, 0), 8.9, visible=t >= 9.5)
        g = phase(t, 35.5, 36.5)
        place_ring(self.glow, (P5_CRIT_X, 0, 0), (1, 0, 0), 9.6, visible=g > 0.05)
        b = self.block(t)
        f_up, f_chain = 0.0, 0.0
        if b == 0:
            f_up = 400 / 400 * self.pulse(t, 14.6, 2.2)
        elif b == 1:
            f_up = 300 / 400 * self.pulse(t, 21.4, 1.2)
        elif b == 2:
            f_chain = 180 / 400 * (0.75 + 0.25 * math.sin(2 * math.pi * (t - 27.5) / (self.REV / 2)))
        L = 190 * f_up
        place_arrow(self.f_ground, (0, -40, -252 - L), (0, 0, 1), L, width=190,
                    visible=L > 4)
        Lc = 260 * f_chain
        place_arrow(self.f_chain, (40, -150, 34), (0, -1, 0), Lc, width=200, visible=Lc > 4)

        wide = orbit((10, -60, 40), (0.95, -0.75, 0.45), 1250, -14 + 22 * phase(t, 0, 13.5))
        hub = orbit((32, 0, 2), (0.55, 0.85, 0.62), 260, 0)
        loads = orbit((10, -80, -70), (0.9, -0.85, 0.3), 1050, 0)
        if t < 7.0:
            cam = wide
        elif t < 13.5:
            cam = lerp(wide, hub, phase(t, 7.0, 9.0))
        elif t < 35.0:
            cam = lerp(hub, loads, phase(t, 13.5, 15.0))
        else:
            cam = orbit((15, -40, 0), (0.85, -0.8, 0.4), 720, 25 * phase(t, 35.0, 42.0))
        self.camera(*cam)

    # -----------------------------------------------------------------
    def annotate(self, img, t, kind, t0, t1):
        pl = self.pl
        if kind == "assemble" and t > 5.6:
            a = phase(t, 5.6, 6.2)
            callout(img, pl, (58, -280, 290), 60, -20, "frame", INK, alpha=a)
            callout(img, pl, (0, 160, 160), 70, -40, "wheel", INK, alpha=a)
            callout(img, pl, (40, -200, 34), -20, -90, "chain", INK, anchor="ms", alpha=a)
        if kind == "inside":
            a = phase(t, 8.6, 9.2)
            callout(img, pl, (-10, 0, 19), -40, -110, "hub: turns on bearings", INK,
                    anchor="ms", alpha=a)
            callout(img, pl, (-50, 0, -7.5), -60, 110,
                    "axle: clamped in the dropouts,\nmachined AISI 1045 CD", INK, anchor="ma",
                    alpha=a)
            b = phase(t, 10.0, 10.6)
            callout(img, pl, (P5_CRIT_X, 0, 8.9), 70, -110, "critical section", CRIT,
                    anchor="ms", alpha=b)
            callout(img, pl, (58, -20, -23), 90, 60, "dropout", INK, alpha=b)
        b = self.block(t)
        if b is not None or kind == "weekend":
            self.block_panel(img, b, alpha=phase(t, 13.6, 14.2) if kind == "landings" else 1.0)
        if b == 0 and t > 14.2:
            callout(img, pl, (0, -40, -330), -80, 0, "landing force", LOAD,
                    alpha=phase(t, 14.2, 14.8))
        if b == 1:
            callout(img, pl, (0, -40, -320), -80, 0, "each hit", LOAD)
        if b == 2:
            callout(img, pl, (40, -330, 40), 0, -70, "chain pull", LOAD, anchor="ms")
        if kind == "weekend":
            callout(img, pl, (P5_CRIT_X, 0, 9.6), 90, -100, "critical section", CRIT,
                    anchor="ms", alpha=phase(t, 35.6, 36.2))

    def block_panel(self, img, active, alpha=1.0):
        """The statement's table, with the block being shown picked out."""
        def draw(fig):
            ax = fig.add_axes([0, 0, 1, 1])
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.set_axis_off()
            ax.text(0.03, 0.9, "equivalent fully reversed amplitude", fontsize=13, color=GRAY)
            ax.text(0.03, 0.8, "at the critical section, per race weekend", fontsize=13,
                    color=GRAY)
            ax.text(0.03, 0.64, "block", fontsize=13, color=GRAY, weight="bold")
            ax.text(0.78, 0.64, "amplitude", fontsize=13, color=GRAY, weight="bold", ha="right")
            ax.text(0.97, 0.64, "cycles", fontsize=13, color=GRAY, weight="bold", ha="right")
            for i, (name, amp, cyc) in enumerate(P5_BLOCKS):
                y = 0.47 - 0.17 * i
                on = active is None or active == i
                col = INK if on else "#9ca3af"
                if active == i:
                    ax.add_patch(__import__("matplotlib").patches.FancyBboxPatch(
                        (0.01, y - 0.065), 0.98, 0.13, boxstyle="round,pad=0.005",
                        fc="#fef3c7", ec="#f59e0b", lw=1.5))
                ax.text(0.03, y, name, fontsize=14, color=col, va="center",
                        weight="bold" if active == i else "normal")
                ax.text(0.78, y, f"{amp} MPa", fontsize=14, color=col, va="center", ha="right")
                ax.text(0.97, y, cyc, fontsize=14, color=col, va="center", ha="right")
        panel(img, (780, 22), (480, 210), draw, alpha=alpha)


PROBLEMS = {1: Spindle, 2: BreakerBar, 3: MidDrive, 4: CartAxles, 5: BmxAxle}


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--problem", type=int, action="append")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--preview", help="comma-separated times, s")
    ap.add_argument("--preview-dir", default="/tmp/hw8-preview")
    args = ap.parse_args()
    probs = sorted(PROBLEMS) if args.all else (args.problem or [])
    for k in probs:
        movie = PROBLEMS[k]()
        if args.preview:
            movie.preview([float(v) for v in args.preview.split(",")], Path(args.preview_dir))
        else:
            movie.render()
        movie.pl.close()


if __name__ == "__main__":
    main()
    sys.stdout.flush()
    os._exit(0)                         # cadquery can segfault tearing down at exit
