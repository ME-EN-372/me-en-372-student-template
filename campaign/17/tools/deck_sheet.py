"""Screenshot every slide of one deck and tile them: deck_sheet.py <docs> <deck path under docs> <out.png>"""
import sys, threading, http.server, functools, socketserver
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
docs, deck, out = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(docs))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
H = functools.partial(Q, directory=str(docs))
srv = socketserver.TCPServer(("127.0.0.1", 0), H); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
shots = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/{deck}"); pg.wait_for_timeout(800)
    n = pg.evaluate("document.querySelectorAll('section.slide, .slide').length")
    for i in range(n):
        pg.goto(f"http://127.0.0.1:{port}/{deck}#{i+1}.99"); pg.reload(); pg.wait_for_timeout(500)
        f = f"/tmp/sheet-{i:02d}.png"; pg.screenshot(path=f); shots.append(f)
    b.close()
print("slides", n, "errors", errs)
ims = [Image.open(f).resize((426, 240)) for f in shots]
cols = 4; rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 430, rows * 244), "white")
for k, im in enumerate(ims):
    sheet.paste(im, ((k % cols) * 430, (k // cols) * 244))
sheet.save(out)
