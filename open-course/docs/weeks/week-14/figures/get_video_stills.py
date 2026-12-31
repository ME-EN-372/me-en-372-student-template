"""Fetch the stills from public-domain videos that the L38 presentation shows.

Two L38 slides cite a video clip that the open copy does not carry. Both
clips are works of the United States government, in the public domain, so
each slide shows one frame of its clip instead and keeps the clip's credit
and link:

- the NTSB animation of the I-35W bridge's structure, from the copy on
  Wikimedia Commons, at 2:39, where the U10 gusset plate is shown with its
  thickness (the slide takes the plate's size from the design plans, not
  from the animation's labels a few seconds later);
- NASA's video of its liquid hydrogen test tank loaded to failure on
  December 5, 2019, from the NASA Image and Video Library, at 27.5 s, as
  the wall buckles.

The script downloads each video, takes the frame with ffmpeg (on the PATH,
or from the imageio-ffmpeg package), caps the long side at 1280 pixels and
saves it to docs/assets/figures/.

Run from this folder: python get_video_stills.py
"""
import shutil
import subprocess
import tempfile
import urllib.request
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parents[3] / "assets" / "figures"
NASA_ID = "PD003-Test-Case-13B-4693-SE-12-05-2019"

# (file saved, video URL, time of the frame)
STILLS = [
    ("l38-deck-u10-gusset-still.jpg",
     "https://upload.wikimedia.org/wikipedia/commons/9/90/"
     "I-35W_Bridge_Collapse_Structure_and_Components_and_Initial_Failure.webm",
     "2:39"),  # inside the 2:00 to 2:43 the slide cites
    ("l38-deck-sls-tank-still.jpg",
     f"https://images-assets.nasa.gov/video/{NASA_ID}/{NASA_ID}~large.mp4",
     "27.5"),
]


def ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    import imageio_ffmpeg  # pip install imageio-ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def still(url, at, tmp):
    video = Path(tmp) / "video"
    req = urllib.request.Request(url, headers={"User-Agent": "open-course-figures/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r:
        video.write_bytes(r.read())
    frame = Path(tmp) / "frame.png"
    subprocess.run([ffmpeg(), "-loglevel", "error", "-y", "-ss", at, "-i", str(video),
                    "-frames:v", "1", str(frame)], check=True)
    with Image.open(frame) as im:
        return im.convert("RGB")


def main():
    for out, url, at in STILLS:
        with tempfile.TemporaryDirectory() as tmp:
            im = still(url, at, tmp)
        im.thumbnail((1280, 1280))
        im.save(OUT / out, "JPEG", quality=85, optimize=True)
        print(out, im.size, "public domain")


if __name__ == "__main__":
    main()
