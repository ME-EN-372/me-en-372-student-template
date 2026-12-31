#!/usr/bin/env python3
"""The one figure on the project brief: a photograph of two machine elements
from a cordless drill, with each element named by a short callout.

Source photograph: "Gear from cordless drill" by Daniel Garcia, Wikimedia
Commons, CC BY-SA 2.0
(https://commons.wikimedia.org/wiki/File:Gear_from_cordless_drill_%2849325577397%29.jpg).
The labeled image is a derivative and carries the same license.

Usage:
    python make_project_figures.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
PHOTO = OUT / "teardown-example-elements.jpg"
INK, WARM = "#0E2841", "#B0533A"

# (callout, where the leader points, where the label box sits), in the
# photograph's own 1280 x 1280 pixels: the pinion's teeth, the bearing's outer
# ring, and the joint where the pinion hub enters the bearing bore.
CALLOUTS = [
    ("spur pinion", (835, 205), (1060, 140)),
    ("deep-groove\nball bearing", (410, 660), (185, 560)),
    ("press fit", (752, 500), (1050, 450)),
]


def font(size: int):
    for face in ("DejaVuSans-Bold.ttf", "arialbd.ttf", "segoeuib.ttf"):
        try:
            return ImageFont.truetype(face, size)
        except OSError:
            continue
    return ImageFont.load_default()


def labeled_elements() -> None:
    im = Image.open(PHOTO).convert("RGB")
    draw = ImageDraw.Draw(im)
    f = font(44)
    for text, target, anchor in CALLOUTS:
        box = draw.multiline_textbbox(anchor, text, font=f, anchor="ma",
                                      spacing=6, align="center")
        pad = 16
        rect = (box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad)
        draw.rounded_rectangle(rect, radius=12, fill="white", outline=INK, width=3)
        cx = min(max(target[0], rect[0]), rect[2])
        cy = min(max(target[1], rect[1]), rect[3])
        draw.line([(cx, cy), target], fill=WARM, width=6)
        r = 12
        draw.ellipse((target[0] - r, target[1] - r, target[0] + r, target[1] + r),
                     fill=WARM, outline="white", width=3)
        draw.multiline_text(anchor, text, font=f, fill=INK, anchor="ma",
                            spacing=6, align="center")
    im = im.resize((640, 640), Image.LANCZOS)  # shown at about 320 px wide
    im.save(OUT / "teardown-example-elements-labeled.png", optimize=True)
    print("wrote teardown-example-elements-labeled.png")


if __name__ == "__main__":
    labeled_elements()
