"""Build the two Week 5 opener CAD models and render them to PNG.

These replace two photos on the opening slides of the L11 and L13
presentations with course-made renders: a reverted spur gear train
(l11-gear-train) and a store shelf hung from a pegboard panel
(l13-pegboard-shelf). The solids, the renderer and the label helpers come
from make_cad_figures.py, so the look matches the other Week 5 CAD figures.
Each model is saved as STEP and STL beside its PNG, and the PNG is copied to
the shared deck assets folder. Labels are short nouns; no numbers are drawn.

Run:  python make_opener_figures.py                (both)
      python make_opener_figures.py gears shelf    (only the named models)
(Run it with python -B to leave no __pycache__ behind. CadQuery needs libGL
and libX11; see make_cad_figures.py.)
"""
import shutil
import sys

import cadquery as cq
import numpy as np

from make_cad_figures import (HERE, STEEL, SLATE, GRAY, DARK, BLUE, PAINT,
                              box, cyl_x, cyl_y, cyl_z, leader, render)

ASSETS = HERE.parents[2] / "assets" / "figures"


def save_lean(parts, stem, ang_tol=0.3, relative=True):
    """save_cad from make_cad_figures.py, made smaller for models with many
    small features (120 gear teeth, hundreds of pegboard holes). The STEP is
    written without p-curves, which any CAD reader rebuilds on import. The
    STL can take a coarser angular tolerance with an absolute 0.5 mm chord
    tolerance, so a small hole gets a few segments and a large cylinder
    keeps many."""
    asm = cq.Compound.makeCompound([p[0].val() for p in parts])
    cq.exporters.export(cq.Workplane().add(asm), str(HERE / f"{stem}.step"),
                        opt={"write_pcurves": False})
    asm.exportStl(str(HERE / f"{stem}.stl"), tolerance=0.5,
                  angularTolerance=ang_tol, relative=relative)


def to_assets(stem, name):
    shutil.copyfile(HERE / f"{stem}.png", ASSETS / name)
    print("copied", stem, "to", name)


# ------------------------------------------------------- L11 opener: gears
def spur_gear(z, m, x0, x1, y=0.0, zc=0.0, phase=0.0, bore=12.5, pa=20.0,
              backlash=0.15):
    """Spur gear of z teeth and module m (mm), its axis parallel to x through
    (y, zc), its face from x0 to x1. Each flank is one circular arc from the
    root circle, at the angle where the involute leaves the base circle,
    through the involute's points on the pitch and tip circles: close enough
    to read as an involute tooth. phase (degrees, from +y toward +z) puts the
    center line of tooth 0 there; backlash (mm) thins each flank."""
    r = m * z / 2
    rb, ra, rf = r * np.cos(np.radians(pa)), r + m, r - 1.25 * m

    def inv(a):
        return np.tan(a) - a

    def half(rho):
        """Half the angular tooth thickness at radius rho."""
        a = np.arccos(min(rb / rho, 1.0))
        return (np.pi / (2 * z) + inv(np.radians(pa)) - inv(a)
                - backlash / (2 * rho))

    h_root = half(max(rb, rf))                     # flank angle at the root

    def pt(rho, ang):
        return (y + rho * np.cos(ang), zc + rho * np.sin(ang))

    p0 = np.radians(phase)
    step = 2 * np.pi / z
    wp = cq.Workplane("YZ").moveTo(*pt(rf, p0 - h_root))
    for k in range(z):
        c = p0 + k * step
        wp = (wp.threePointArc(pt(r, c - half(r)), pt(ra, c - half(ra)))
                .threePointArc(pt(ra, c), pt(ra, c + half(ra)))
                .threePointArc(pt(r, c + half(r)), pt(rf, c + h_root)))
        end = pt(rf, c + step - h_root) if k < z - 1 else pt(rf, p0 - h_root)
        wp = wp.threePointArc(pt(rf, c + step / 2), end)
    gear = wp.close().extrude(x1 - x0).translate((x0, 0, 0))
    return gear.cut(cyl_x(bore, x0 - 1, x1 + 1, y=y, z=zc))


def gears():
    """Reverted spur gear train, a 4:1 two-stage reduction, on a base plate.
    The input shaft and the output shaft, 25 mm in diameter, share one axis
    in front (y = -45 mm), with a 30 mm gap between their inner ends. A
    center housing carries one bearing for each inner end, with an open
    window between the two; the gap sits near the window's far end, where
    nothing in front of it hides it from the camera. An outer pillow block
    carries each outer end. The countershaft behind (y = +45 mm), 300 mm
    long, runs in two pillow blocks and has both of its gears fixed to it.
    All four gears have module 3 mm and a 30 mm face. The input shaft's
    20-tooth gear (x = 225 mm) drives the countershaft's 40-tooth gear, and
    the countershaft's 20-tooth gear (x = 80 mm) drives the output shaft's
    40-tooth gear: both pairs mesh at the same 90 mm center distance, which
    puts input and output on one axis."""
    m, zs, zl = 3.0, 20, 40
    cdist = m * (zs + zl) / 2                      # 90 mm
    yio, yc, zc = -cdist / 2, cdist / 2, 78.0      # in/out axis; countershaft
    rs, fw = 12.5, 30.0                            # shaft radius; face width
    xg1, xg2 = 80.0, 225.0                         # gear center planes
    xb1, xb2 = 30.0, 270.0                         # outer bearing planes
    xl, xr = 105.0, 206.0                          # center housing ends
    g0, g1 = 129.0, 159.0                          # gap between the shafts

    def gear(n, x0, y0, phase, hub_side):
        g = spur_gear(n, m, x0 - fw / 2, x0 + fw / 2, y=y0, zc=zc, phase=phase)
        xh0 = x0 + hub_side * fw / 2               # gear face; hub 12 mm long
        xh1 = xh0 + 12 * hub_side
        hub = cyl_x(21, min(xh0, xh1), max(xh0, xh1), y=y0, z=zc).cut(
            cyl_x(rs, x0 - 40, x0 + 40, y=y0, z=zc))
        return g.union(hub)

    def pillow(x0, y0):
        housing = cyl_x(23, x0 - 16, x0 + 16, y=y0, z=zc)
        web = box(x0 - 16, x0 + 16, y0 - 15, y0 + 15, 10, zc)
        foot = box(x0 - 22, x0 + 22, y0 - 36, y0 + 36, 0, 10)
        p = housing.union(web).union(foot).cut(
            cyl_x(rs, x0 - 30, x0 + 30, y=y0, z=zc))
        for s in (-1, 1):                          # hold-down bolt heads
            p = p.union(cyl_z(5, 10, 15, x=x0, y=y0 + 26 * s))
        return p

    def center_housing(x0, x1, y0):
        """One pedestal from x0 to x1 with a bearing boss, 16 mm wide, at
        each end, one for each shaft's inner end, and an open window between
        them above the web, where the shaft ends and the gap show."""
        h = (box(x0 - 2, x1 + 2, y0 - 36, y0 + 36, 0, 10)
             .union(box(x0, x1, y0 - 15, y0 + 15, 10, zc - 18)))
        for xa in (x0, x1 - 16):
            h = (h.union(cyl_x(23, xa, xa + 16, y=y0, z=zc))
                  .union(box(xa, xa + 16, y0 - 15, y0 + 15, zc - 18, zc)))
        h = h.cut(cyl_x(rs, x0 - 5, x1 + 5, y=y0, z=zc))
        for xb_ in (x0 + 9, x1 - 9):               # hold-down bolt heads
            for sy in (-1, 1):
                h = h.union(cyl_z(5, 10, 15, x=xb_, y=y0 + 26 * sy))
        return h

    # Tooth 0 of one gear of each pair lies on the line of centers and its
    # mate has a gap centered there: phase 0 points from the in/out axis
    # toward the countershaft, 180 back, and half a pitch (180 / n degrees)
    # turns a tooth to a gap.
    out_large = gear(zl, xg1, yio, 0.0, -1)
    cs_small = gear(zs, xg1, yc, 180.0 + 180.0 / zs, -1)
    in_small = gear(zs, xg2, yio, 0.0, 1)
    cs_large = gear(zl, xg2, yc, 180.0 + 180.0 / zl, 1)
    plate = box(-10, 310, -92, 92, -12, 0)
    out_shaft = cyl_x(rs, -25, g0, y=yio, z=zc)
    in_shaft = cyl_x(rs, g1, 325, y=yio, z=zc)
    countershaft = cyl_x(rs, 0, 300, y=yc, z=zc)
    # 3 mm triangles on the plate, which the feet stand on, so the painter's
    # sort cannot draw it over their bases (the shelf board likewise)
    parts = [(plate, GRAY, 1.0, 3.0)]
    for x0 in (xb1, xb2):
        for y0 in (yio, yc):
            parts.append((pillow(x0, y0), SLATE, 1.0, 8.0))
    parts += [(center_housing(xl, xr, yio), SLATE, 1.0, 8.0),
              (out_shaft, STEEL, 1.0, 5.0), (in_shaft, STEEL, 1.0, 5.0),
              (countershaft, STEEL, 1.0, 5.0),
              (out_large, BLUE, 1.0, 10.0), (in_small, BLUE, 1.0, 10.0),
              (cs_small, PAINT, 1.0, 10.0), (cs_large, PAINT, 1.0, 10.0)]
    save_lean(parts, "l11-gear-train")

    def ann(ax):
        leader(ax, (xg1 + fw / 2, 15, 84), (98, -15, 185), "gear mesh",
               ha="center", va="bottom")
        leader(ax, (125, yc, zc + rs), (212, 90, 175), "countershaft",
               ha="center", va="bottom")
        leader(ax, (-12, yio, zc + rs), (-54, yio, 172), "output shaft",
               ha="center", va="bottom")
        leader(ax, (318, yio, zc - rs), (362, 0, -20), "input shaft",
               ha="center", va="top")
        leader(ax, (xb2, yio - 15, 40), (287, -110, -50), "bearing",
               ha="center", va="top")
        return np.array([-80, -140, -60]), np.array([400, 140, 200])

    render(parts, "l11-gear-train", elev=32, azim=-46, annotate=ann,
           size=(4.66, 4.3), tol=0.4, max_edge=20.0)
    to_assets("l11-gear-train", "l11-deck-gear-train-cad.png")


# ------------------------------------------------------- L13 opener: shelf
def shelf():
    """Store shelf on a pegboard panel. The panel's front face is the plane
    y = 0; the shelf, 900 mm wide, 300 mm deep and 18 mm thick, runs from
    x = 0 to 900 mm and from y = 0 to y = -300 mm, its top at z = 0. Two
    steel brackets at its back edge hook into the panel's holes; nothing
    holds its front edge. On it: a boxed appliance, a toaster, a kettle and
    a blender."""
    p, d_hole, t_pb = 38.1, 8.0, 5.0               # hole pitch, hole, panel
    ncol, nrow = 30, 14
    xs = 450 + (np.arange(ncol) - (ncol - 1) / 2) * p   # centered on shelf
    zs = -170 + p / 2 + np.arange(nrow) * p             # bottom edge z = -170
    xm, zm = xs.mean(), zs.mean()
    panel = (cq.Workplane("XZ").rect(ncol * p, nrow * p)
             .pushPoints([(x - xm, z - zm) for x in xs for z in zs])
             .circle(d_hole / 2).extrude(-t_pb).translate((xm, 0, zm)))
    board = box(0, 900, -300, 0, -18, 0)

    def bracket(xb):
        """Bent steel bracket under the shelf's back edge: a gusset, a flange
        on the panel face and one under the shelf, and two hooks that pass
        through the panel's holes and turn down behind it."""
        gus = (cq.Workplane("YZ").polyline([(0, -18), (-140, -18), (0, -150)])
               .close().extrude(5).translate((xb - 2.5, 0, 0)))
        b = (gus.union(box(xb - 15, xb + 15, -3, 0, -160, -18))
                .union(box(xb - 15, xb + 15, -145, 0, -21, -18)))
        for zh in (zs[3], zs[1]):                 # pins end on the tips' axis
            b = (b.union(cyl_y(2.8, -3, t_pb + 3.2, x=xb, z=zh))
                  .union(cyl_z(2.8, zh - 16, zh, x=xb, y=t_pb + 3.2)))
        return b

    xb1, xb2 = xs[6], xs[23]                       # brackets in hole columns

    # appliances, standing on the shelf top (z = 0)
    carton = box(25, 195, -245, -85, 0, 150)
    toaster = (box(225, 445, -232, -98, 0, 170).edges("|Z").fillet(30)
               .faces(">Z").edges().fillet(8))
    for yslot in (-188, -142):
        toaster = toaster.cut(box(260, 410, yslot - 10, yslot + 10, 100, 180))
    toaster = toaster.union(box(445, 457, -172, -158, 70, 92))   # lever
    xk, yk = 540.0, -165.0
    kettle_base = cyl_z(78, 0, 14, x=xk, y=yk)
    kettle = (cyl_z(68, 14, 205, x=xk, y=yk)
              .union(cyl_z(16, 205, 220, x=xk, y=yk)))            # lid knob
    handle = (cq.Workplane("XZ").center(xk + 68, 120).circle(62).circle(49)
              .extrude(12, both=True).translate((0, yk, 0)))
    spout = (cyl_x(13, -48, 0).rotate((0, 0, 0), (0, 1, 0), 35)
             .translate((xk - 58, yk, 168)))
    kettle = (kettle.union(handle).union(spout)      # spout to the front left
              .rotate((xk, yk, 0), (xk, yk, 1), 45))
    xbl, ybl = 775.0, -165.0
    blender = (box(xbl - 78, xbl + 78, ybl - 78, ybl + 78, 0, 100)
               .edges("|Z").fillet(16))
    knob = cyl_y(15, ybl - 90, ybl - 78, x=xbl, z=50)
    jar = cyl_z(60, 100, 295, x=xbl, y=ybl)
    lid = cyl_z(64, 295, 312, x=xbl, y=ybl)

    parts = [(panel, "#a3805a", 1.0, 30.0), (board, "#d9dde2", 1.0, 3.0),
             (bracket(xb1), DARK, 1.0, 15.0), (bracket(xb2), DARK, 1.0, 15.0),
             (carton, "#b5523b", 1.0, 30.0), (toaster, STEEL, 1.0, 25.0),
             (kettle_base, DARK, 1.0), (kettle, BLUE, 1.0, 25.0),
             (blender, DARK, 1.0, 25.0), (knob, STEEL, 1.0),
             (jar, "#dbe3ea", 1.0, 25.0), (lid, SLATE, 1.0)]
    save_lean(parts, "l13-pegboard-shelf", ang_tol=1.0, relative=False)

    def ann(ax):
        leader(ax, (860, 0, 300), (1000, 0, 420), "pegboard panel",
               ha="center", va="bottom")
        leader(ax, (40, -300, -9), (-60, -300, -9), "shelf", ha="right")
        return np.array([-200, -320, -200]), np.array([1100, 20, 450])

    render(parts, "l13-pegboard-shelf", elev=16, azim=-66, annotate=ann,
           size=(10.4, 5.4), tol=0.6, max_edge=40.0)
    to_assets("l13-pegboard-shelf", "l13-deck-pegboard-shelf-cad.png")


MODELS = {"gears": gears, "shelf": shelf}

if __name__ == "__main__":
    for name in (sys.argv[1:] or MODELS):
        MODELS[name]()
