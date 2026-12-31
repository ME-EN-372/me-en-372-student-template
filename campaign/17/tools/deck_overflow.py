"""Report slides whose content runs past the slide: deck_overflow.py <docs> <out.json> deck.html...
Each slide is opened fully revealed (#n.99) at 1280x720; an element counts if its box ends
more than 4 px below the slide's box or right of it."""
import sys, json, threading, http.server, functools, socketserver
from playwright.sync_api import sync_playwright
docs, out, decks = sys.argv[1], sys.argv[2], sys.argv[3:]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=docs)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
JS = """() => {
  const s = [...document.querySelectorAll('section.slide')].find(x => x.classList.contains('on') || getComputedStyle(x).display !== 'none' && x.getBoundingClientRect().height > 0);
  if (!s) return null;
  const r = s.getBoundingClientRect(); let worst = 0, what = '';
  for (const e of s.querySelectorAll('*')) {
    if (e.closest('svg') && e.tagName.toLowerCase() !== 'svg') continue;
    if (e.closest('.katex-mathml')) continue;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const b = e.getBoundingClientRect(); if (!b.width || !b.height) continue;
    const over = Math.max(b.bottom - r.bottom, b.right - r.right);
    if (over > worst) { worst = over; what = e.tagName + '.' + (e.className || '') + ' ' + (e.innerText || '').slice(0, 50); }
  }
  const h2 = s.querySelector('h2'); return [Math.round(worst), what, h2 ? h2.innerText.slice(0, 60) : ''];
}"""
res = {}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720})
    for d in decks:
        pg.goto(f"http://127.0.0.1:{port}/{d}"); pg.wait_for_timeout(600)
        n = pg.evaluate("document.querySelectorAll('section.slide').length"); res[d] = []
        for i in range(n):
            pg.goto(f"http://127.0.0.1:{port}/{d}#{i+1}.99"); pg.reload(); pg.wait_for_timeout(350)
            r = pg.evaluate(JS)
            if r and r[0] > 4: res[d].append([i + 1] + r)
    b.close()
json.dump(res, open(out, "w"), indent=1)
for d, v in res.items():
    for x in v: print(d.split('/')[-1], x)
