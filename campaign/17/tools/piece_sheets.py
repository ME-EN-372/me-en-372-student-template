"""One contact sheet per week from the piece tests' screenshots.
Usage: piece_sheets.py <out dir>   (reads /tmp/weekNN-shots and /home/runner/shots/*)"""
import glob, os, re, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
BIG = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)

def files_for(n):
    fs = glob.glob(f"/tmp/week{n:02d}-shots/*.png")
    fs += [f for f in glob.glob("/home/runner/shots/*/*.png") if os.path.basename(f).startswith(f"week{n:02d}-")]
    return sorted(set(fs))

def label(f):
    b = os.path.basename(f)[:-4]
    return re.sub(r"^(week\d\d-|w\d\d-)", "", b)

def tile(f, w=None, h=None):
    im = Image.open(f).convert("RGB")
    if w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    if h and im.height > h: im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    t = Image.new("RGB", (im.width, im.height + 28), "white")
    t.paste(im, (0, 28)); ImageDraw.Draw(t).text((4, 4), label(f), fill="black", font=FONT)
    return t

def row(tiles, gap=12):
    W = sum(t.width for t in tiles) + gap * (len(tiles) - 1); H = max(t.height for t in tiles)
    r = Image.new("RGB", (W, H), "white"); x = 0
    for t in tiles: r.paste(t, (x, 0)); x += t.width + gap
    return r

for n in range(1, 16):
    fs = files_for(n)
    desk = [f for f in fs if "-desktop-" in f"-{label(f)}"]
    phone = [f for f in fs if "phone-portrait" in f][:4]
    nos = [f for f in fs if "noscript" in f][:3]
    rows = []
    for i in range(0, len(desk), 3):
        rows.append(row([tile(f, w=600) for f in desk[i:i + 3]]))
    small = [tile(f, h=640) for f in phone] + [tile(f, h=640) for f in nos]
    if small: rows.append(row(small))
    W = max(r.width for r in rows) + 24
    H = sum(r.height for r in rows) + 12 * len(rows) + 56
    sheet = Image.new("RGB", (W, H), "white")
    ImageDraw.Draw(sheet).text((12, 10), f"Week {n}: practice pieces, Playwright (desktop answered; phone portrait; scripts off)", fill="black", font=BIG)
    y = 52
    for r in rows: sheet.paste(r, (12, y)); y += r.height + 12
    if sheet.width > 1900: sheet = sheet.resize((1900, round(sheet.height * 1900 / sheet.width)), Image.LANCZOS)
    p = os.path.join(OUT, f"week{n:02d}-pieces.jpg"); sheet.save(p, quality=84, optimize=True)
    print(p, sheet.size, os.path.getsize(p) // 1024, "KB", len(desk), "desktop", len(phone), "phone", len(nos), "noscript")
