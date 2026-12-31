#!/usr/bin/env python3
"""HW 10 clip, "Press-fit contact pressure: sprocket on a gearmotor shaft":
the sprocket pressed onto the shaft with no key, the problem's givens on the
geometry, and a top view of the fit with the interference drawn before
pressing and the contact pressure after.

    xvfb-run -a python make_hw10_p1_sprocket_fit.py                 # the MP4 and poster
    xvfb-run -a python make_hw10_p1_sprocket_fit.py --preview 4,12,20,28,36

Needs cadquery, pyvista, matplotlib, pillow and imageio-ffmpeg; PyVista renders
off screen, which on a Linux runner needs a virtual display (xvfb-run). Units
are millimetres. The scene is in hw10_sprocket_scene.py beside this file,
shared with make_hw10_p2_hub_press_torque.py.

The machine is illustrative, not a particular model. The clip shows the givens
only: d = 10 mm, a hub 30 mm across and l = 15 mm long, both steel, and a
diametral interference of 0.020 mm. It shows no radial interference, no value
of the contact pressure (the label reads p = ?) and no account of where the
pressure comes from: those are the graded answers. The interference is drawn
far larger than scale and the label says so, and the view cuts from before
pressing to after pressing without drawing the parts deform.

What it shows, in order:

1. machine (0 to 8 s): a gearmotor with a sprocket on its output shaft and a
   short length of roller chain, labeled;
2. press (8 to 16 s): the chain off, the sprocket pressed down onto the
   shaft by a press force on its hub;
3. givens (16 to 24 s): the sprocket cut open on the shaft, labeled with the
   shaft diameter, the hub's outside diameter and length, and the material;
4. before (24 to 32 s): a top view of the fit before pressing, the shaft
   larger than the bore, the overlap drawn and the diametral interference
   given;
5. after (32 to 40 s): the same view after pressing, the contact pressure on
   the hub and on the shaft, labeled p = ?.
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

NAME = "hw10-p1-sprocket-fit"
GAP = 1.4                          # the overlap as drawn, mm (far larger than scale)
LIFT = 27.0                        # the sprocket starts this far above its seat


def build_scene(size):
    pl = ak.plotter(size)
    scene = dict(pl=pl, parts=sc.add_machine(pl))
    scene["press"] = pl.add_mesh(sc.press_arrows(), color=sc.PRESS, render=False)
    c = (0.0, 0.0)
    scene["before"] = sc.fit_rings(pl, c, sc.R - GAP / 2, sc.R + GAP / 2)
    scene["after"] = sc.fit_rings(pl, c, sc.R, sc.R, overlap=False)
    scene["p"] = pl.add_mesh(sc.pressure_arrows(c), color=sc.PRESS, render=False)
    zl = (sc.Z_PLATE, sc.Z_TOP)
    a = math.radians(45.0)
    dims = (sc.dim_line((0.6, -sc.RO - 3.0, zl[0]), (0.6, -sc.RO - 3.0, zl[1]),
                        tick=(0, 1.2, 0))
            .merge(sc.dim_line((sc.R * math.cos(a), sc.R * math.sin(a), sc.Z_TOP + 0.3),
                               (-sc.R * math.cos(a), -sc.R * math.sin(a), sc.Z_TOP + 0.3),
                               tick=(0.8, -0.8, 0))))
    scene["dims"] = pl.add_mesh(dims, color=ak.INK, line_width=4, render=False)
    return scene


SEGMENTS = [
    (0.0, 8.0, "machine", "A sprocket on a gearmotor shaft"),
    (8.0, 16.0, "press", "Pressed onto the shaft, no key"),
    (16.0, 24.0, "givens", "The shaft and hub sizes"),
    (24.0, 32.0, "before", "Before pressing: the parts overlap"),
    (32.0, 40.0, "after", "Pressed: pressure at the interface"),
]

CAM_M0 = ((150.0, -205.0, 125.0), (-24.0, 10.0, -12.0), (0.0, 0.0, 1.0), 30.0)
CAM_M1 = ((190.0, -160.0, 130.0), (-24.0, 10.0, -12.0), (0.0, 0.0, 1.0), 30.0)
CAM_PRESS = ((160.0, -190.0, 150.0), (0.0, 0.0, 14.0), (0.0, 0.0, 1.0), 30.0)
CAM_GIV = ((92.0, -112.0, 82.0), (2.0, 0.0, 13.0), (0.0, 0.0, 1.0), 30.0)
CAM_TOP = ((19.0, 0.0, sc.Z_RING + 101.0), (19.0, 0.0, sc.Z_RING), (0.0, 1.0, 0.0), 30.0)


def camera(t, kind, t0, t1):
    if kind == "machine":
        return ak.lerp_cam(CAM_M0, CAM_M1, ak.phase(t, t0, t1))
    if kind == "press":
        return ak.lerp_cam(CAM_M1, CAM_PRESS, ak.phase(t, t0, t0 + 2.0))
    if kind == "givens":
        return ak.lerp_cam(CAM_PRESS, CAM_GIV, ak.phase(t, t0, t0 + 2.0))
    return CAM_TOP


def lift(t, kind, t0):
    if kind == "press":
        return LIFT * (1 - ak.phase(t, t0 + 2.0, t0 + 6.0))
    return 0.0


def render_3d(scene, t, kind, t0, t1, k=1.0):
    pl = scene["pl"]
    dz = lift(t, kind, t0)
    mach = kind in ("machine", "press", "givens")
    top = kind in ("before", "after")
    for name, acts in scene["parts"].items():
        for a in acts:
            if name == "chain":
                a.visibility = kind == "machine"
            elif name == "sprocket":
                a.visibility = kind in ("machine", "press") or top
                a.position = (0, 0, dz)
            elif name == "sprocket_cut":
                a.visibility = kind == "givens"
            else:
                a.visibility = mach
    pa = ak.phase(t, t0 + 1.0, t0 + 1.8) * (1 - ak.phase(t, t0 + 6.2, t0 + 7.0)) \
        if kind == "press" else 0.0
    scene["press"].visibility = pa > 0.02
    scene["press"].prop.opacity = pa
    scene["press"].position = (0, 0, dz)
    for a in scene["before"]:
        a.visibility = kind == "before"
    for a in scene["after"]:
        a.visibility = kind == "after"
    ap = ak.phase(t, t0 + 1.0, t0 + 2.0) if kind == "after" else 0.0
    scene["p"].visibility = ap > 0.02
    scene["p"].prop.opacity = ap
    ad = ak.phase(t, t0 + 2.0, t0 + 2.8) if kind == "givens" else 0.0
    scene["dims"].visibility = ad > 0.02
    scene["dims"].prop.opacity = ad
    ak.set_camera(pl, camera(t, kind, t0, t1))
    img = ak.snapshot(pl)
    annotate(img, scene, t, kind, t0, t1, k, dz)
    return img


def annotate(img, scene, t, kind, t0, t1, k, dz):
    pl = scene["pl"]
    if kind == "machine":
        a = ak.phase(t, t0 + 1.0, t0 + 1.8) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (-60.0, -19.0, -24.0), -40, 90, "gearmotor", k=k, alpha=a)
        ak.callout(img, pl, (12.0, -11.0, sc.Z_TOP), 40, -100, "sprocket", k=k, alpha=a)
        ak.callout(img, pl, (sc.RP, sc.PITCH * 6, sc.Z_CHAIN + 2.0), 80, -60, "chain", k=k,
                   alpha=a)
    if kind == "press":
        a = ak.phase(t, t0 + 1.4, t0 + 2.2) * (1 - ak.phase(t, t1 - 0.6, t1 - 0.1))
        ak.callout(img, pl, (sc.R * 0.7, -sc.R * 0.7, sc.Z_TOP - 4.0), 110, 40,
                   "output shaft", k=k, alpha=a * (dz > 6.0))
        ak.callout(img, pl, (-14.0, -6.0, sc.Z_PLATE + dz + 6.0), -90, -40, "sprocket", k=k,
                   alpha=a)
        ak.callout(img, pl, (11 * math.cos(math.radians(-60)), 11 * math.sin(math.radians(-60)),
                             sc.Z_TOP + dz + 10.0), 70, -80, "press force", color=sc.PRESS,
                   k=k, alpha=ak.phase(t, t0 + 1.0, t0 + 1.8) * (1 - ak.phase(t, t0 + 6.2,
                                                                               t0 + 7.0)))
        sc.card(img, (24, 22), ["no key: the fit alone holds the sprocket"], k=k, size=22,
                alpha=ak.phase(t, t0 + 2.5, t0 + 3.3))
    if kind == "givens":
        a = ak.phase(t, t0 + 2.2, t0 + 3.0)
        ak.callout(img, pl, (3.9, -3.2, 14.0), 190, 100, "shaft: solid steel", k=k, alpha=a)
        ak.callout(img, pl, (0.0, 0.0, sc.Z_TOP + 0.3), 0, -110, "d = 10 mm", k=k, alpha=a,
                   anchor="md")
        ak.callout(img, pl, (0.6, -sc.RO - 3.0, sc.Z_TOP - 2.0), -60, -150,
                   "l = 15 mm", k=k, alpha=a)
        ak.callout(img, pl, (sc.RO * math.cos(0.5), sc.RO * math.sin(0.5), sc.Z_TOP - 3.0), 120,
                   -80, "hub: steel, 30 mm across", k=k, alpha=a)
    if kind in ("before", "after"):
        c = (0.0, 0.0)
        z = sc.Z_RING + 0.9
        ak.callout(img, pl, (sc.RO * math.cos(0.6), sc.RO * math.sin(0.6), z), 160, -60,
                   "sprocket hub", k=k)
    if kind == "before":
        a = ak.phase(t, t0 + 0.8, t0 + 1.6)
        z = sc.Z_RING + 0.9
        rb, rs = sc.R - GAP / 2, sc.R + GAP / 2
        ak.callout(img, pl, (rs * math.cos(-0.35), rs * math.sin(-0.35), z), 330, 60,
                   "shaft, larger", k=k, alpha=a)
        ak.callout(img, pl, (rb * math.cos(0.3), rb * math.sin(0.3), z), 350, -30,
                   "hub bore, smaller", k=k, alpha=a)
        ak.callout(img, pl, (sc.R * math.cos(-1.3), sc.R * math.sin(-1.3), z), 250, 150,
                   "overlap", color="#b45309", k=k, alpha=a)
        sc.card(img, (1256, 22), ["diametral interference 0.020 mm",
                                  "interference drawn far larger than scale"],
                k=k, size=22, colors=[ak.INK, ak.GRAY], right=True,
                alpha=ak.phase(t, t0 + 1.6, t0 + 2.4))
    if kind == "after":
        z = sc.Z_RING + 0.9
        ak.callout(img, pl, (0.0, 0.0, z), 330, 120, "shaft", k=k)
        th = math.radians(15.0)
        ak.callout(img, pl, ((sc.R + 3.0) * math.cos(th), (sc.R + 3.0) * math.sin(th), z), 300,
                   -10, "contact pressure p = ?", color=sc.PRESS, k=k,
                   alpha=ak.phase(t, t0 + 2.0, t0 + 2.8))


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
    t = 22.5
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
