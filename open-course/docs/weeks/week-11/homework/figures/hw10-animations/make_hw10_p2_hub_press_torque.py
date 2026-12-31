#!/usr/bin/env python3
"""HW 10 clip, "Hub stress, press force and holding torque of the same fit":
the sprocket fit of the previous problem with its hub cut open, the arbor
press that pushes it on, the chain pull that loads it, and the two ends of
the drawing's tolerance band.

    xvfb-run -a python make_hw10_p2_hub_press_torque.py               # the MP4 and poster
    xvfb-run -a python make_hw10_p2_hub_press_torque.py --preview 4,12,20,28,36

Needs cadquery, pyvista, matplotlib, pillow and imageio-ffmpeg; PyVista renders
off screen, which on a Linux runner needs a virtual display (xvfb-run). Units
are millimetres. The scene is in hw10_sprocket_scene.py beside this file,
shared with make_hw10_p1_sprocket_fit.py.

The machine is illustrative, not a particular model. The clip shows the givens
only: AISI 1045 cold-drawn steel with S_y = 530 MPa, f = 0.15, the rated
output torque of 15 N m, the arbor press rated 3 tonnes-force (29.4 kN) and a
diametral interference anywhere from 0.010 mm to 0.030 mm. It shows no stress,
no factor of safety, no force and no torque value (the labels read F = ?,
T = ? and so on) and no verdict on the press, the torque or the tolerance
band: those are the graded answers. The hub's color is qualitative, the shape
of the Lamé tangential stress (Shigley Section 3-16) on a bar with no ticks,
as in the HW 9 Problem 3 clip, and the shaft is left uncolored. The
interference is drawn far larger than scale and the label says so.

What it shows, in order:

1. machine (0 to 7 s): the gearmotor, sprocket and chain, with the fit's
   givens from the previous problem;
2. hubcut (7 to 15 s): the hub, modeled as a cylinder, cut open on the shaft
   and colored by the tangential stress, the bore labeled sigma_t = ? and
   sigma_r = ?, the hub steel and its yield strength given;
3. press (15 to 23 s): a bench arbor press pushing the sprocket down onto the
   shaft, its rating given and the force on the hub labeled F = ?;
4. torque (23 to 31 s): the chain on and pulling, the rated torque and the
   friction coefficient given, the torque the fit holds labeled T = ?;
5. band (31 to 40 s): top views of the loosest and the tightest fit the
   drawing allows, labeled with their diametral interference.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hw10_sprocket_scene as sc  # noqa: E402
from hw10_sprocket_scene import ak  # noqa: E402

NAME = "hw10-p2-hub-press-torque"
SCALE = 70.0                       # drawn overlap width per mm of diametral interference
LIFT = 27.0
Z_HEAD = 78.0                      # underside of the press head
C_LOOSE, C_TIGHT = (-24.0, 0.0), (24.0, 0.0)
TH_KEEP = (0.0, 1.5 * math.pi)     # the hub with the quarter facing the camera cut away


def shape(r):
    """The shape of the Lamé tangential stress in the hub, 1 at the bore: no
    pressure is assumed, so these are not stresses."""
    return (1 + sc.RO ** 2 / r ** 2) / (1 + sc.RO ** 2 / sc.R ** 2)


def colors(val, u):
    steel = np.array(ak.rgb(sc.COLORS["sprocket"]))
    c = ak.cmap(0.95 * val)
    return (np.clip(steel * (1 - u) + c * u, 0, 1) * 255).astype(np.uint8)


def build_scene(size):
    import pyvista as pv
    pl = ak.plotter(size)
    scene = dict(pl=pl, parts=sc.add_machine(pl))
    hub = sc.hub_piece(*TH_KEEP, shape)
    hub.point_data["rgb"] = colors(hub["val"], 0)
    scene["hub"] = hub
    scene["hub_a"] = pl.add_mesh(hub, scalars="rgb", rgb=True, smooth_shading=True,
                                 ambient=0.3, diffuse=0.8, specular=0.2, render=False)
    scene["hub_e"] = pl.add_mesh(sc.hub_outline(*TH_KEEP), color=ak.INK, line_width=2,
                                 render=False)
    press = sc.press_parts()
    scene["frame"] = sc.to_actor(pl, press["frame"], sc.COLORS["press"])
    scene["ram"] = sc.to_actor(pl, press["ram"], sc.COLORS["ram"])
    a = math.radians(-45.0)
    scene["F"] = pl.add_mesh(ak.arrow_mesh((13 * math.cos(a), 13 * math.sin(a),
                                            sc.Z_TOP + 19.0), (0, 0, -1), 18.0, shaft=0.06,
                                           tip_len=0.3, tip_r=0.14),
                             color=sc.PRESS, render=False)
    end = (-sc.RP, sc.PITCH * sc.N_RUN + 2.5, sc.Z_CHAIN)
    scene["pull"] = pl.add_mesh(ak.arrow_mesh(end, (0, 1, 0), 32.0, shaft=0.05, tip_len=0.28,
                                              tip_r=0.12), color=sc.PRESS, render=False)
    scene["band"] = []
    for c, dd in ((C_LOOSE, 0.010), (C_TIGHT, 0.030)):
        g = SCALE * dd / 2
        scene["band"] += sc.fit_rings(pl, c, sc.R - g, sc.R + g)
    return scene


SEGMENTS = [
    (0.0, 7.0, "machine", "The same sprocket on its shaft"),
    (7.0, 15.0, "hubcut", "Tangential stress in the hub"),
    (15.0, 23.0, "press", "An arbor press pushes it on"),
    (23.0, 31.0, "torque", "The chain pull loads the fit"),
    (31.0, 40.0, "band", "The drawing allows a range"),
]

CAM_M0 = ((150.0, -205.0, 125.0), (-24.0, 10.0, -12.0), (0.0, 0.0, 1.0), 30.0)
CAM_M1 = ((190.0, -160.0, 130.0), (-24.0, 10.0, -12.0), (0.0, 0.0, 1.0), 30.0)
CAM_HUB = ((92.0, -112.0, 82.0), (-6.0, 0.0, 12.0), (0.0, 0.0, 1.0), 30.0)
CAM_PRESS = ((255.0, -290.0, 170.0), (10.0, 10.0, 22.0), (0.0, 0.0, 1.0), 30.0)
CAM_TORQUE = ((150.0, -175.0, 125.0), (-4.0, 22.0, -2.0), (0.0, 0.0, 1.0), 30.0)
CAM_BAND = ((0.0, -6.0, sc.Z_RING + 150.0), (0.0, -6.0, sc.Z_RING), (0.0, 1.0, 0.0), 30.0)


def camera(t, kind, t0, t1):
    if kind == "machine":
        return ak.lerp_cam(CAM_M0, CAM_M1, ak.phase(t, t0, t1))
    if kind == "hubcut":
        return ak.lerp_cam(CAM_M1, CAM_HUB, ak.phase(t, t0, t0 + 2.0))
    if kind == "press":
        return CAM_PRESS
    if kind == "torque":
        return CAM_TORQUE
    return CAM_BAND


def lift(t, kind, t0):
    if kind == "press":
        return LIFT * (1 - ak.phase(t, t0 + 2.0, t0 + 6.0))
    return 0.0


def render_3d(scene, t, kind, t0, t1, k=1.0):
    pl = scene["pl"]
    dz = lift(t, kind, t0)
    mach = kind in ("machine", "hubcut", "press", "torque")
    for name, acts in scene["parts"].items():
        for a in acts:
            if name == "chain":
                a.visibility = kind in ("machine", "torque")
            elif name == "sprocket":
                a.visibility = kind in ("machine", "press", "torque")
                a.position = (0, 0, dz)
            elif name == "sprocket_cut":
                a.visibility = False
            else:
                a.visibility = mach
    cut = kind == "hubcut"
    u = ak.phase(t, t0 + 2.5, t0 + 4.5) if cut else 0.0
    if cut:
        scene["hub"].point_data["rgb"] = colors(scene["hub"]["val"], u)
    scene["hub_a"].visibility = cut
    scene["hub_e"].visibility = cut
    pr = kind == "press"
    scene["frame"].visibility = pr
    scene["ram"].visibility = pr
    zb = sc.Z_TOP + dz
    m = np.eye(4)
    m[2, 2], m[2, 3] = Z_HEAD - zb, zb
    scene["ram"].user_matrix = m
    fa = ak.phase(t, t0 + 1.0, t0 + 1.8) if pr else 0.0
    scene["F"].visibility = fa > 0.02
    scene["F"].prop.opacity = fa
    scene["F"].position = (0, 0, dz)
    pa = ak.phase(t, t0 + 1.0, t0 + 1.8) if kind == "torque" else 0.0
    scene["pull"].visibility = pa > 0.02
    scene["pull"].prop.opacity = pa
    for a in scene["band"]:
        a.visibility = kind == "band"
    ak.set_camera(pl, camera(t, kind, t0, t1))
    img = ak.snapshot(pl)
    annotate(img, scene, t, kind, t0, t1, k, dz, u)
    return img


def annotate(img, scene, t, kind, t0, t1, k, dz, u):
    pl = scene["pl"]
    if kind == "machine":
        a = ak.phase(t, t0 + 1.0, t0 + 1.8) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (-60.0, -19.0, -24.0), -40, 90, "gearmotor", k=k, alpha=a)
        ak.callout(img, pl, (12.0, -11.0, sc.Z_TOP), 40, -100, "sprocket", k=k, alpha=a)
        ak.callout(img, pl, (sc.RP, sc.PITCH * 6, sc.Z_CHAIN + 2.0), 80, -60, "chain", k=k,
                   alpha=a)
        sc.card(img, (24, 22), ["the fit: d = 10 mm, hub 30 mm across, l = 15 mm",
                                "drawing: diametral interference 0.020 mm"],
                k=k, size=22, alpha=ak.phase(t, t0 + 2.0, t0 + 2.8))
    if kind == "hubcut":
        a = ak.phase(t, t0 + 2.0, t0 + 2.8)
        ak.callout(img, pl, (sc.RO * math.cos(2.2), sc.RO * math.sin(2.2), sc.Z_TOP - 4.0), -70,
                   -90, "hub, modeled as a cylinder", k=k, alpha=a)
        ak.callout(img, pl, (sc.R + 0.6, -0.2, sc.Z_TOP - 5.0), 20, 195,
                   "bore: σₜ = ?, σᵣ = ?", color=ak.TENSION, k=k,
                   alpha=ak.phase(t, t0 + 4.5, t0 + 5.3))
        ak.callout(img, pl, (sc.R * math.cos(-0.9), sc.R * math.sin(-0.9), sc.Z_PLATE - 3.0),
                   -160, 60, "shaft", k=k, alpha=a)
        sc.card(img, (24, 22), ["hub: AISI 1045 cold-drawn steel", "yield strength 530 MPa"], k=k,
                size=22, alpha=a)
        sc.qual_colorbar(img, k, alpha=ak.phase(t, t0 + 3.0, t0 + 4.0))
    if kind == "press":
        a = ak.phase(t, t0 + 1.0, t0 + 1.8)
        ak.callout(img, pl, (16.0, 42.0, 100.0), 90, -50, "bench arbor press", k=k, alpha=a)
        ak.callout(img, pl, (0.0, -8.5, (Z_HEAD + sc.Z_TOP + dz) / 2), -100, -40, "ram", k=k,
                   alpha=a)
        aa = math.radians(-45.0)
        ak.callout(img, pl, (13 * math.cos(aa), 13 * math.sin(aa), sc.Z_TOP + dz + 12.0), 90,
                   30, "press force F = ?", color=sc.PRESS, k=k, alpha=a)
        sc.card(img, (24, 22), ["arbor press rated 3 tonnes-force (29.4 kN)"], k=k, size=22,
                alpha=ak.phase(t, t0 + 2.0, t0 + 2.8))
    if kind == "torque":
        a = ak.phase(t, t0 + 1.4, t0 + 2.2)
        ak.callout(img, pl, (-sc.RP, sc.PITCH * sc.N_RUN + 22.0, sc.Z_CHAIN), 30, -90,
                   "chain pull", color=sc.PRESS, k=k, alpha=a)
        ak.callout(img, pl, (sc.R * math.cos(-1.2), sc.R * math.sin(-1.2), sc.Z_TOP), -80, -110,
                   "torque the fit holds: T = ?", k=k, alpha=ak.phase(t, t0 + 2.4, t0 + 3.2))
        sc.card(img, (1256, 452), ["gearmotor rated output torque 15 N·m",
                                  "friction coefficient f = 0.15"], k=k, size=22, right=True,
                alpha=ak.phase(t, t0 + 3.2, t0 + 4.0))
    if kind == "band":
        sc.card(img, (24, 22), ["the drawing's tolerance band",
                                "interference drawn far larger than scale"], k=k, size=22,
                colors=[ak.INK, ak.GRAY])
        a = ak.phase(t, t0 + 0.8, t0 + 1.6)
        for c, lines in ((C_LOOSE, ("loosest fit", "diametral 0.010 mm",
                                    "torque it holds: T = ?")),
                         (C_TIGHT, ("tightest fit", "diametral 0.030 mm",
                                    "factor of safety = ?"))):
            for i, txt in enumerate(lines):
                ak.text_at(img, pl, (c[0], c[1] - sc.RO, sc.Z_RING), txt, k=k, anchor="ma",
                           size=26 if i else 28, dy=16 + 36 * i,
                           alpha=a if i < 2 else ak.phase(t, t0 + 2.0, t0 + 2.8))
        ak.callout(img, pl, (C_TIGHT[0] + sc.R * math.cos(0.5), sc.R * math.sin(0.5),
                             sc.Z_RING + 0.9), 200, -60, "overlap", color="#b45309", k=k,
                   alpha=a)
        ak.callout(img, pl, (C_LOOSE[0] + sc.R * math.cos(2.6), sc.R * math.sin(2.6),
                             sc.Z_RING + 0.9), -200, -60, "overlap", color="#b45309", k=k,
                   alpha=a)


def draw(scene):
    def f(t, kind, t0, t1, k):
        return render_3d(scene, t, kind, t0, t1, k)
    return f


def render(preview=None):
    if preview:
        scene = build_scene(ak.VIEW)
        d = ak.preview_dir(NAME)
        f = draw(scene)
        for t in preview:
            t0, t1, kind, text = ak.segment(SEGMENTS, t)
            ak.caption(f(t, kind, t0, t1, 1.0), text).save(d / f"{t:05.2f}.png")
        print("previews in", d)
        return
    scene = build_scene(ak.VIEW)
    t = 14.0
    t0, t1, kind, _ = ak.segment(SEGMENTS, t)
    render_3d(scene, t, kind, t0, t1, 1.0).save(HERE / f"{NAME}-poster.png")
    print("wrote", f"{NAME}-poster.png")
    ak.encode(ak.run_frames(SEGMENTS, draw(scene)), HERE / f"{NAME}.mp4")
    scene["pl"].close()


if __name__ == "__main__":
    if "--preview" in sys.argv:
        render([float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")])
    else:
        render()
    sys.stdout.flush()
    import os
    os._exit(0)
