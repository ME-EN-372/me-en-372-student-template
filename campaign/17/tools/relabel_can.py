"""Replace the sigma_2 label in l2-deck-can-step2.png with sigma_3, matched to the sigma_1 label."""
import sys, io
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
matplotlib.rcParams["mathtext.fontset"] = "cm"

path = sys.argv[1]
im = Image.open(path).convert("RGBA"); a = np.array(im).astype(int)
H, W = a.shape[:2]

def purple_mask(arr):
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    return (b > r + 15) & (r > g + 10) & (b > 120)

def bbox(x0, x1, y0, y1):
    m = purple_mask(a[y0:y1, x0:x1])
    ys, xs = np.nonzero(m)
    return x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1

b1 = bbox(1080, 1160, 150, 215)   # sigma_1 label
b2 = bbox(880, 970, 150, 215)     # sigma_2 label
m = purple_mask(a[b1[1]:b1[3], b1[0]:b1[2]])
cols = a[b1[1]:b1[3], b1[0]:b1[2]][m][:, :3]
color = tuple(int(c) for c in cols[cols.sum(1).argmin()])
print("sigma_1 box", b1, "sigma_2 box", b2, "color", color)

def render(tex, fs):
    fig = plt.figure(figsize=(2, 1), dpi=200)
    fig.text(0.1, 0.3, tex, fontsize=fs, color=np.array(color) / 255)
    buf = io.BytesIO(); fig.savefig(buf, dpi=200, transparent=True); plt.close(fig)
    r = np.array(Image.open(io.BytesIO(buf.getvalue())).convert("RGBA"))
    ys, xs = np.nonzero(r[..., 3] > 40)
    return r[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

target_h = b1[3] - b1[1]; target_w = b1[2] - b1[0]
best = None
for fs in np.arange(6, 30, 0.25):
    r = render(r"$\sigma_1$", fs)
    err = abs(r.shape[0] - target_h) + abs(r.shape[1] - target_w)
    if best is None or err < best[0]:
        best = (err, fs, r.shape)
print("fit fontsize", best)
s3 = render(r"$\sigma_3$", best[1])
# white-out the sigma_2 label (with a margin) and paste sigma_3 at the same top-left
pad = 3
a[b2[1] - pad:b2[3] + pad, b2[0] - pad:b2[2] + pad, :3] = 255
out = Image.fromarray(a.astype("uint8"), "RGBA")
glyph = Image.fromarray(s3, "RGBA")
out.alpha_composite(glyph, (int(b2[0]), int(b2[3] - s3.shape[0])))
out.convert("RGB").save(path)
print("wrote", path, "sigma_3 size", s3.shape[:2])
