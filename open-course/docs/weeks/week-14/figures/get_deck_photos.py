"""Fetch the Wikimedia Commons photos that the Week 14 presentations show.

Each photo keeps its own license, named in the credit line under it on the
slide. The script downloads a 1280-pixel copy through Special:FilePath,
strips the metadata, caps the long side at 1280 pixels, and saves it to
docs/assets/figures/. Where a slide reveals a circle on a photo, the circle
is drawn here, and the credit line says so. It follows the photo scripts
of Weeks 11 to 13 (pull request #23).

Run from this folder: python get_deck_photos.py
"""
import io
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[3] / "assets" / "figures"
AMBER = (184, 79, 50)  # the presentations' --amber
QUEBEC = "Quebec_bridge_view_No_48_(HS85-10-18817).jpg"

# (file saved, Commons file name, license, circle (cx, cy, rx, ry) or None)
PHOTOS = [
    ("l36-deck-scaffolding-photo.jpg", "Scaffolding_-_geograph.org.uk_-_1283764.jpg", "CC BY-SA 2.0", None),
    ("l36-deck-strut-rig-photo.jpg", "Buckledmodel.JPG", "CC BY-SA 3.0", None),
    ("l36-deck-quebec-photo.jpg", QUEBEC, "public domain", None),
    # the anchor arm's lower chord beside the main pier
    ("l36-deck-quebec-chord-photo.jpg", QUEBEC, "public domain", (835, 586, 62, 34)),
    ("l38-deck-i35w-photo.jpg", "Image-I35W_Collapse_-_Day_4_-_Operations_&_Scene_(95)_edit.jpg",
     "public domain", None),
]


def fetch(name):
    url = ("https://commons.wikimedia.org/wiki/Special:FilePath/"
           + urllib.parse.quote(name) + "?width=1280")
    req = urllib.request.Request(url, headers={"User-Agent": "open-course-figures/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return Image.open(io.BytesIO(r.read())).convert("RGB")


def main():
    cache = {}
    for out, name, license_, circle in PHOTOS:
        if name not in cache:
            cache[name] = fetch(name)
            time.sleep(2)  # one request at a time, as Wikimedia asks
        im = cache[name].copy()
        im.thumbnail((1280, 1280))
        if circle:
            cx, cy, rx, ry = circle
            ImageDraw.Draw(im).ellipse((cx - rx, cy - ry, cx + rx, cy + ry),
                                       outline=AMBER, width=9)
        im.save(OUT / out, "JPEG", quality=85, optimize=True)
        print(out, im.size, license_)


if __name__ == "__main__":
    main()
