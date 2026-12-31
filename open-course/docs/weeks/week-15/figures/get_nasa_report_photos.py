"""Fetch the two photos of the space station's solar joints on L40 slide 2.

Both are NASA photographs, public domain, printed as Figures 8 and 9 of
C. DellaCorte, T. L. Krantz and M. J. Dube, "ISS Solar Array Alpha Rotary
Joint (SARJ) Bearing Failure and Recovery: Technical and Project Management
Lessons Learned", NASA/TP-2011-217116, 2011. The script downloads the report
from NASA's Technical Reports Server, or from its Internet Archive copy when
that server cannot be reached, takes the largest image on each figure's page,
cuts off the caption printed under the photo (the slide has its own), and
saves the photo to docs/assets/figures/.

Needs PyMuPDF (pip install pymupdf). Run from this folder:
python get_nasa_report_photos.py
"""
import io
import sys
import urllib.request
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image

OUT = Path(__file__).resolve().parents[3] / "assets" / "figures"
NTRS = "https://ntrs.nasa.gov/api/citations/20110015384/downloads/20110015384.pdf"
SOURCES = [NTRS, "https://web.archive.org/web/20261001201540id_/" + NTRS]

# (file saved, PDF page that holds the figure, what it shows)
PHOTOS = [
    ("l40-deck-sarj-starboard-photo.jpg", 10, "Figure 8: the starboard joint after about 3 months"),
    ("l40-deck-sarj-port-photo.jpg", 11, "Figure 9: the port joint after 2 years"),
]


def fetch():
    for url in SOURCES:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "open-course-figures/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                data = r.read()
            if data[:5] == b"%PDF-":
                return data
        except OSError as e:
            print(f"{url}: {e}", file=sys.stderr)
    sys.exit("could not download NASA/TP-2011-217116")


def photo_without_caption(im):
    """Cut at the first band of white rows: the gap between photo and caption."""
    white = (np.asarray(im.convert("L"), dtype=float) > 240).mean(axis=1)
    for r in range(len(white) - 6):
        if white[r:r + 6].min() > 0.995:
            return im.crop((0, 0, im.width, r))
    return im


def main():
    doc = pymupdf.open(stream=fetch(), filetype="pdf")
    for out, page, what in PHOTOS:
        images = doc[page - 1].get_images(full=True)
        xref = max(images, key=lambda x: x[2] * x[3])[0]
        im = Image.open(io.BytesIO(doc.extract_image(xref)["image"])).convert("RGB")
        im = photo_without_caption(im)
        im.save(OUT / out, "JPEG", quality=90, optimize=True)
        print(out, im.size, what)


if __name__ == "__main__":
    main()
