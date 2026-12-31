#!/usr/bin/env python3
"""The log-splitter cylinder bracket from the Mon Oct 12, 2026 board page, as
CAD: the bracket itself and the parts it is fastened to, plus a disassembly
animation that ends on the bracket alone with the finite element node marked.

    python make_bracket_assembly.py --step     # STEP files in board-bracket/cad/
    xvfb-run -a python make_bracket_assembly.py  # the animation and two stills

Needs cadquery, pyvista, pillow and imageio-ffmpeg (pip install ...). PyVista
renders offscreen, which on a Linux runner needs a virtual display, hence
xvfb-run. Units are millimetres throughout.

Coordinates: x runs along the beam from the bracket toward the wedge and the
foot plate, y across the beam, z up. The top face of the beam is z = 0 and the
pin's axis is the line x = 0, z = 100.

The parts, and what holds what:

* the bracket (1018 cold-drawn, machined from one bar): a 200 x 150 x 25 base
  with two 25 mm lugs, a 40 mm gap between them, 8 mm fillets at the lug roots,
  a 32.5 mm pin bore 75 mm above the base, and four 17.5 mm bolt holes;
* four M16 bolts, washers and nuts through the base and the beam's top flange;
* the beam, a W6 x 25 wide-flange section (162 mm deep, 154 mm flange);
* the pin (32 mm, headed, with a cotter pin) through the lugs and the tang on
  the cylinder's base end;
* the hydraulic cylinder (4 in bore, 4.5 in barrel), its rod, and the wedge it
  pushes along the beam; the log; the foot plate at the far end of the beam.

The cylinder pushes the wedge into the log, so it pushes back on the pin
toward -x. The lugs bend about their roots, and the fillet on the cylinder
side (+x) of each lug root is in tension: that is where the board problem's
finite element node sits, at NODE below.

The geometry is illustrative, sized to look like the mount on a 20 ton
splitter (4 in bore). No stress analysis was run on it: the board problem's
stresses come from its own statement, not from this model.
"""

from __future__ import annotations

import math
import os
import sys
from pathlib import Path

import cadquery as cq
import numpy as np

OUT = Path(__file__).resolve().parent / "board-bracket"

# ------------------------------------------------------------------ geometry
D, BF, TF, TW = 162.0, 154.0, 11.6, 8.1      # W6 x 25
BEAM_X0, BEAM_X1 = -150.0, 1850.0
BASE_T, H_PIN = 25.0, 75.0                   # base thickness, pin above base top
Z_PIN = BASE_T + H_PIN                       # 100
LUG_IN, LUG_OUT = 20.0, 45.0                 # lug faces, |y|
PIN_R, BORE_R = 16.0, 16.25
R_FIL = 8.0
BOLTS = [(sx * 80.0, sy * 50.0) for sx in (-1, 1) for sy in (-1, 1)]

# The finite element node: on the root fillet of the near lug (y < 0), on the
# cylinder side, halfway round the fillet's arc and mid-thickness of the lug.
NODE = np.array([50.0 + R_FIL * (1 - math.cos(math.pi / 4)),
                 -(LUG_IN + LUG_OUT) / 2,
                 BASE_T + R_FIL * (1 - math.sin(math.pi / 4))])


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, cq.Vector(x0, y0, z0))


def cyl(p, axis, r, h):
    return cq.Solid.makeCylinder(r, h, cq.Vector(*p), cq.Vector(*axis))


def hex_prism(x, y, z0, h, across_flats):
    return (cq.Workplane("XY").workplane(offset=z0).center(x, y)
            .polygon(6, across_flats / math.cos(math.pi / 6)).extrude(h).val())


def bracket():
    base = (cq.Workplane("XY").box(200, 150, BASE_T, centered=(True, True, False))
            .edges("|Z").fillet(12).val())
    body = base
    for sign in (-1, 1):
        y0, y1 = sorted((sign * LUG_IN, sign * LUG_OUT))
        lug = box(-50, 50, y0, y1, BASE_T - 1, Z_PIN).fuse(
            cyl((0, y0, Z_PIN), (0, 1, 0), 50, y1 - y0))
        body = body.fuse(lug)
    body = body.clean()
    sel = cq.selectors.BoxSelector((-51, -46, BASE_T - 0.1), (51, 46, BASE_T + 0.1))
    body = cq.Workplane().add(body).edges(sel).fillet(R_FIL).val()
    body = body.cut(cyl((0, -60, Z_PIN), (0, 1, 0), BORE_R, 120))
    for x, y in BOLTS:
        body = body.cut(cyl((x, y, -1), (0, 0, 1), 8.75, BASE_T + 2))
    return body


def beam():
    b = (box(BEAM_X0, BEAM_X1, -BF / 2, BF / 2, -TF, 0)
         .fuse(box(BEAM_X0, BEAM_X1, -TW / 2, TW / 2, -D + TF, -TF))
         .fuse(box(BEAM_X0, BEAM_X1, -BF / 2, BF / 2, -D, -D + TF)))
    for x, y in BOLTS:
        b = b.cut(cyl((x, y, -TF - 1), (0, 0, 1), 8.75, TF + 2))
    foot = box(BEAM_X1, BEAM_X1 + 20, -125, 125, -D, 300)
    return b.clean(), foot


def fasteners():
    """Per bolt: (bolt, washer, nut). Head on top of the base, nut under the
    beam's top flange."""
    out = []
    for x, y in BOLTS:
        bolt = (hex_prism(x, y, BASE_T, 10, 24)
                .fuse(cyl((x, y, -TF - 3 - 14 - 5), (0, 0, 1), 8, BASE_T + TF + 3 + 14 + 5)))
        washer = cyl((x, y, -TF - 3), (0, 0, 1), 15, 3).cut(
            cyl((x, y, -TF - 4), (0, 0, 1), 8.5, 5))
        nut = hex_prism(x, y, -TF - 3 - 14, 14, 24).cut(
            cyl((x, y, -TF - 20), (0, 0, 1), 8, 24))
        out.append((bolt, washer, nut))
    return out


def pin():
    head = cyl((0, -LUG_OUT - 1 - 10, Z_PIN), (0, 1, 0), 24, 10)
    shank = cyl((0, -LUG_OUT - 1, Z_PIN), (0, 1, 0), PIN_R, 2 * LUG_OUT + 18)
    p = head.fuse(shank).cut(cyl((0, LUG_OUT + 9, Z_PIN - 30), (0, 0, 1), 3.2, 60))
    cotter = cyl((0, LUG_OUT + 9, Z_PIN - 26), (0, 0, 1), 3, 52)
    return p, cotter


def cylinder():
    """Barrel with its base-end tang, end caps, gland and two ports."""
    tang = box(0, 95, -19, 19, Z_PIN - 40, Z_PIN + 40).fuse(
        cyl((0, -19, Z_PIN), (0, 1, 0), 40, 38))
    tang = tang.cut(cyl((0, -30, Z_PIN), (0, 1, 0), BORE_R, 60))
    c = (tang.fuse(cyl((90, 0, Z_PIN), (1, 0, 0), 60, 60))
         .fuse(cyl((150, 0, Z_PIN), (1, 0, 0), 57, 670))
         .fuse(cyl((820, 0, Z_PIN), (1, 0, 0), 60, 50))
         .fuse(cyl((870, 0, Z_PIN), (1, 0, 0), 40, 20)))
    for x in (195, 775):
        c = c.fuse(cyl((x, 0, Z_PIN + 50), (0, 0, 1), 14, 30))
    return c.clean()


def rod():
    return cyl((890, 0, Z_PIN), (1, 0, 0), 22, 130)


def wedge():
    slide = (box(1010, 1230, -90, 90, 0, 15)
             .fuse(box(1010, 1230, -90, -80, -26, 0))
             .fuse(box(1010, 1230, 80, 90, -26, 0))
             .fuse(box(1010, 1230, -90, -70, -26, -16))
             .fuse(box(1010, 1230, 70, 90, -26, -16)))
    block = box(1010, 1060, -40, 40, 15, 165)
    blade = (cq.Workplane("XY").workplane(offset=15)
             .polyline([(1060, -32), (1230, 0), (1060, 32)]).close()
             .extrude(285).val())
    return slide.fuse(block).fuse(blade).clean()


def log():
    return cyl((1390, 0, 190), (1, 0, 0), 190, BEAM_X1 - 1390)


STEEL, DARK = "#9ca3af", "#4b5563"
COLORS = {
    "bracket": "#f59e0b",      # the part on the board, amber so it stands out
    "beam": STEEL, "foot plate": STEEL,
    "bolt": DARK, "washer": "#6b7280", "nut": DARK,
    "pin": "#6b7280", "cotter pin": "#6b7280",
    "cylinder": "#374151", "rod": "#e5e7eb", "wedge": "#6b7280",
    "log": "#8b5a2b",
}


def model():
    """[(name, solid, group)] for every part; group says how it moves."""
    parts = [("bracket", bracket(), "bracket")]
    b, foot = beam()
    parts += [("beam", b, "beam"), ("foot plate", foot, "beam")]
    for i, (bolt, washer, nut) in enumerate(fasteners(), 1):
        parts += [(f"bolt {i}", bolt, "bolt"), (f"washer {i}", washer, "nut"),
                  (f"nut {i}", nut, "nut")]
    p, cotter = pin()
    parts += [("pin", p, "pin"), ("cotter pin", cotter, "cotter")]
    parts += [("cylinder", cylinder(), "cylinder"), ("rod", rod(), "cylinder"),
              ("wedge", wedge(), "cylinder"), ("log", log(), "log")]
    return parts


def color_of(name):
    return COLORS.get(name.rstrip(" 0123456789"), STEEL)


def write_step():
    """The whole assembly as one STEP of named parts, and the bracket alone."""
    cad = OUT / "cad"
    cad.mkdir(parents=True, exist_ok=True)
    asm = cq.Assembly(name="log-splitter-bracket-assembly")
    for name, solid, _ in model():
        r, g, b = (int(color_of(name)[i:i + 2], 16) / 255 for i in (1, 3, 5))
        asm.add(cq.Workplane().add(solid), name=name, color=cq.Color(r, g, b))
    asm.export(str(cad / "log-splitter-bracket-assembly.step"))
    cq.exporters.export(cq.Workplane().add(bracket()),
                        str(cad / "log-splitter-cylinder-bracket.step"))
    print("wrote", sorted(p.name for p in cad.glob("*.step")))


# ----------------------------------------------------------------- animation
FPS = 30
W, H, STRIP = 1280, 640, 80            # 3D view, plus a caption strip below
INK, LOAD, NODE_RED = "#111827", "#1d4ed8", "#dc2626"
LIFT = 60.0                            # how far the bracket rises off the beam

# (start, end) in seconds for each step, and the caption shown during it.
STEPS = [
    (0.0, 3.0, "A log splitter. The hydraulic cylinder pushes the wedge into the log."),
    (3.0, 6.0, "The cylinder's base end is pinned to a steel bracket bolted to the beam."),
    (6.0, 8.5, "Four bolts and nuts hold the bracket to the beam's top flange."),
    (8.5, 11.0, "The pin joins the bracket's two lugs to the tang on the cylinder's base end."),
    (11.0, 13.5, "The cylinder pushes back on that pin as hard as the wedge pushes on the log."),
    (13.5, 15.5, "The bracket: AISI 1018 cold-drawn steel, machined from one bar."),
    (15.5, 23.5, "The bracket: AISI 1018 cold-drawn steel, machined from one bar."),
    (23.5, 29.0, "Red dot: the node on the root fillet where the model's von Mises stress peaks."),
]
DURATION = STEPS[-1][1]


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def phase(t, t0, t1):
    return ease((t - t0) / (t1 - t0))


def motion(group, t):
    """(offset in mm, opacity) of a group of parts at time t."""
    off, alpha = np.zeros(3), 1.0
    if group == "nut":
        u = phase(t, 6.2, 7.4)
        off = np.array([0, 0, -90.0]) * u
        alpha = 1 - phase(t, 7.2, 8.0)
    elif group == "bolt":
        u = phase(t, 6.8, 8.0)
        off = np.array([0, 0, 140.0]) * u
        alpha = 1 - phase(t, 7.8, 8.5)
    elif group == "cotter":
        u = phase(t, 8.6, 9.3)
        off = np.array([0, 0, 90.0]) * u
        alpha = 1 - phase(t, 9.1, 9.6)
    elif group == "pin":
        u = phase(t, 9.3, 10.5)
        off = np.array([0, -240.0, 0]) * u
        alpha = 1 - phase(t, 10.3, 11.0)
    elif group == "cylinder":
        u = phase(t, 11.2, 13.0)
        off = np.array([600.0, 0, 0]) * u
        alpha = 1 - phase(t, 12.4, 13.5)
    elif group == "log":
        alpha = 1 - phase(t, 4.0, 6.0)
    elif group == "beam":
        alpha = 1 - phase(t, 14.0, 15.5)
    elif group == "bracket":
        off = np.array([0, 0, LIFT]) * phase(t, 13.6, 15.0)
    return off, alpha


CAM_WIDE = (np.array([2050.0, -2120, 1165]), np.array([860.0, 0, 20]))
CAM_CLOSE = (np.array([560.0, -760, 470]), np.array([20.0, 0, 50]))
ORBIT_FOCUS = np.array([0.0, 0, 70 + LIFT])
ORBIT_R, ORBIT_Z = 620.0, 290.0
ORBIT_AZ0 = math.atan2(CAM_CLOSE[0][1], CAM_CLOSE[0][0])


def camera(t):
    """(position, focal point) at time t."""
    if t < 3.0:
        return CAM_WIDE
    if t < 13.5:
        u = phase(t, 3.0, 5.8)
        return tuple(a + (b - a) * u for a, b in zip(CAM_WIDE, CAM_CLOSE))
    orbit0 = (ORBIT_FOCUS + [ORBIT_R * math.cos(ORBIT_AZ0),
                             ORBIT_R * math.sin(ORBIT_AZ0), ORBIT_Z], ORBIT_FOCUS)
    if t < 15.5:
        u = phase(t, 13.5, 15.5)
        return tuple(a + (b - a) * u for a, b in zip(CAM_CLOSE, orbit0))
    az = ORBIT_AZ0 + 2 * math.pi * phase(t, 15.5, 23.5)
    return (ORBIT_FOCUS + [ORBIT_R * math.cos(az), ORBIT_R * math.sin(az), ORBIT_Z],
            ORBIT_FOCUS)


def to_mesh(solid):
    import pyvista as pv
    v, tri = solid.tessellate(0.3, 0.25)
    pts = np.array([q.toTuple() for q in v])
    faces = np.hstack([np.full((len(tri), 1), 3), np.array(tri)]).ravel()
    mesh = pv.PolyData(pts, faces).clean()
    edges = mesh.extract_feature_edges(feature_angle=35, boundary_edges=False,
                                       non_manifold_edges=False,
                                       manifold_edges=False)
    return mesh.compute_normals(split_vertices=True, feature_angle=35), edges


def font(size):
    from matplotlib import font_manager
    from PIL import ImageFont
    return ImageFont.truetype(font_manager.findfont("DejaVu Sans"), size)


def caption(img, text):
    """The 3D view with the caption strip under it."""
    from PIL import Image, ImageDraw
    out = Image.new("RGB", (W, H + STRIP), "#f3f4f6")
    out.paste(img, (0, 0))
    d = ImageDraw.Draw(out)
    f = font(27)
    d.text((W / 2, H + STRIP / 2), text, fill=INK, font=f, anchor="mm")
    return out


def project(pl, p):
    pl.renderer.SetWorldPoint(*p, 1.0)
    pl.renderer.WorldToDisplay()
    x, y, _ = pl.renderer.GetDisplayPoint()
    return x, H - y


def callout(img, pl, p, dx, dy, text, color):
    """A label offset (dx, dy) pixels from 3D point p, with a leader line."""
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    x, y = project(pl, p)
    f = font(24)
    d.line([(x, y), (x + dx, y + dy)], fill=color, width=3)
    anchor = ("r" if dx < 0 else "l") + "m"
    d.multiline_text((x + dx + (-8 if dx < 0 else 8), y + dy), text, fill=color,
                     font=f, anchor=anchor, align="right" if dx < 0 else "left",
                     spacing=6)


def render(preview=None):
    """The MP4, the GIF and two stills; or, with preview=[t, ...], only the
    frames at those times, as preview-<t>.png in the current directory."""
    import imageio.v2 as imageio
    import imageio_ffmpeg
    import pyvista as pv
    from PIL import Image

    parts = model()
    pl = pv.Plotter(off_screen=True, window_size=(W, H))
    pl.set_background("white")
    pl.enable_depth_peeling(number_of_peels=6)
    pl.enable_anti_aliasing("ssaa")
    actors = []
    for name, solid, group in parts:
        mesh, edges = to_mesh(solid)
        a = [pl.add_mesh(mesh, color=color_of(name), smooth_shading=True,
                         specular=0.3, specular_power=20)]
        if edges.n_points:
            a.append(pl.add_mesh(edges, color=INK, line_width=1.4))
        actors.append((group, a))
    node = pl.add_mesh(pv.Sphere(radius=6, center=NODE), color=NODE_RED)
    arrow = pl.add_mesh(pv.Arrow(start=(230, -LUG_OUT - 6, Z_PIN), direction=(-1, 0, 0),
                                 scale=230, tip_length=0.18, tip_radius=0.07,
                                 shaft_radius=0.025), color=LOAD)
    pl.render()

    mp4 = OUT / "bracket-disassembly.mp4"
    n = int(round(DURATION * FPS))
    times = preview if preview else [i / FPS for i in range(n + 1)]
    writer = None if preview else imageio.get_writer(
        mp4, fps=FPS, codec="libx264", quality=8, pixelformat="yuv420p",
        macro_block_size=8)
    stills = {}
    for i, t in enumerate(times):
        for group, acts in actors:
            off, alpha = motion(group, t)
            for a in acts:
                a.position = off
                a.prop.opacity = alpha
                a.visibility = alpha > 0.01
        node.visibility = t >= 13.5
        node.position = np.array([0, 0, LIFT]) * phase(t, 13.6, 15.0)
        arrow.visibility = t >= 23.5
        arrow.position = node.position
        pos, foc = camera(t)
        pl.camera_position = [tuple(pos), tuple(foc), (0, 0, 1)]
        pl.reset_camera_clipping_range()
        pl.render()
        img = Image.fromarray(pl.screenshot(return_img=True))
        if t >= 23.5:
            p_node = NODE + node.position
            callout(img, pl, p_node, -130, 85,
                    "finite element node: von Mises peak\n"
                    "\u03c3x = 120, \u03c3y = \u221240, \u03c4xy = 60 MPa", NODE_RED)
            callout(img, pl, np.array([150.0, -LUG_OUT - 6, Z_PIN + LIFT]), 40, -90,
                    "pin force from the cylinder", LOAD)
        text = next(c for t0, t1, c in STEPS if t0 <= t < t1 or t1 == DURATION)
        frame = caption(img, text)
        if preview:
            frame.save(f"preview-{t:05.2f}.png")
            continue
        writer.append_data(np.asarray(frame))
        if abs(t - 5.9) < 0.5 / FPS:
            stills["bracket-assembly.png"] = frame
        if i == n:
            stills["bracket-alone.png"] = frame
    if preview:
        return
    writer.close()
    for name, frame in stills.items():
        frame.save(OUT / name)
    pl.close()

    gif = OUT / "bracket-disassembly.gif"
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    vf = ("fps=12,scale=800:-1:flags=lanczos,split[a][b];"
          "[a]palettegen=max_colors=96:stats_mode=diff[p];"
          "[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle")
    os.system(f'"{ff}" -y -loglevel error -i "{mp4}" -vf "{vf}" -loop 0 "{gif}"')
    for p in (mp4, gif, *(OUT / s for s in stills)):
        print(f"wrote {p.name}  {p.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    if "--step" in sys.argv:
        write_step()
        # The files are complete here, but cadquery 2.8 can segfault tearing
        # down Assembly objects at interpreter exit (see make_figures_cad.py in
        # Week 4).
        os._exit(0)
    if "--preview" in sys.argv:
        render([float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")])
    else:
        render()
