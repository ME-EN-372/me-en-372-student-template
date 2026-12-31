"""Fetch the Wikimedia Commons photos that this week's presentations show.

Each photo keeps its own license, named in the credit line under it on the
slide. The script downloads a 1280-pixel copy through Special:FilePath,
strips the metadata, caps the long side at 1280 pixels, and saves it to
docs/assets/figures/. Where a slide reveals a circle on a photo, the circle
is drawn here, and the credit line says so.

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

# (file saved, Commons file name, license, circle (cx, cy, rx, ry) or None)
PHOTOS = [
    ("l29-deck-wheelset-photo.jpg", 'Asse_ferrov._"sala_montata".jpg', "CC BY-SA 4.0", None),
    ("l29-deck-fretting-photo.jpg", "Corrosion_de_contact_sur_un_bout_d'arbre_01.jpg", "CC BY-SA 3.0", None),
    ("l30-deck-hook-photo.jpg", "Lifting_hook_with_a_safety_latch_hanging_from_a_bridge_crane_-_2.jpg", "CC0", None),
    ("l30-deck-c-clamp-photo.jpg", "C-clamp_3in_20141224_0996.jpg", "CC BY-SA 3.0", None),
    ("l31-deck-lug-nuts-photo.jpg", "Lug-nuts.jpg", "CC BY 2.0", None),
]


def fetch(name):
    url = ("https://commons.wikimedia.org/wiki/Special:FilePath/"
           + urllib.parse.quote(name) + "?width=1280")
    req = urllib.request.Request(url, headers={"User-Agent": "open-course-figures/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return Image.open(io.BytesIO(r.read())).convert("RGB")


def main():
    for out, name, license_, circle in PHOTOS:
        im = fetch(name)
        time.sleep(2)  # one request at a time, as Wikimedia asks
        im.thumbnail((1280, 1280))
        if circle:
            cx, cy, rx, ry = circle
            ImageDraw.Draw(im).ellipse((cx - rx, cy - ry, cx + rx, cy + ry),
                                       outline=AMBER, width=9)
        im.save(OUT / out, "JPEG", quality=85, optimize=True)
        print(out, im.size, license_)


if __name__ == "__main__":
    main()
