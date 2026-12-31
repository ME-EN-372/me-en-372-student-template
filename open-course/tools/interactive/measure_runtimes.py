"""Compare plain JavaScript with Python in the browser for the course's pieces.

    pip install playwright && python -m playwright install chromium
    python open-course/tools/interactive/measure_runtimes.py [--runs 3] [--json out.json]

Each page in pages/ computes the same seeded problem (Week 2's "your own
shaft", problem 1234) and sets window.__ready when the answer is on screen:

  js.html            the course's week02-pieces.js, as the deck loads it
  pyodide.html       Pyodide 314.0.8 from its CDN, running week02_pieces_ref.py
  pyscript-py.html   PyScript 0.7.31 on Pyodide, the same Python file
  pyscript-mpy.html  PyScript 0.7.31 on MicroPython

plus the real Week 2 L3 deck (ready when its four pieces are live). Every
page loads with an empty cache in a fresh browser context, on a phone-speed
connection (150 ms round trip, 1.6 Mbit/s down, 750 kbit/s up, CPU slowed
4 times: the mobile profile Lighthouse uses) and unthrottled for reference;
then once more from the warm cache. Last, each page loads with every request
outside the local server blocked, as on a course copy opened with no
network. Needs network access to the two CDNs.
"""
from __future__ import annotations

import argparse
import functools
import http.server
import json
import statistics
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parents[2]          # open-course/
PAGES = {
    "Plain JavaScript (week02-pieces.js)": "tools/interactive/pages/js.html",
    "Pyodide 314.0.8": "tools/interactive/pages/pyodide.html",
    "PyScript 0.7.31 on Pyodide": "tools/interactive/pages/pyscript-py.html",
    "PyScript 0.7.31 on MicroPython": "tools/interactive/pages/pyscript-mpy.html",
    "Week 2 L3 deck, four pieces live": "docs/weeks/week-02/slides/l3-shear-moment-pre-class.html",
}
READY = ("window.__ready !== undefined || (window.deckReady === true && "
         "document.querySelectorAll('.piece.live').length === 4)")
PHONE = {"offline": False, "latency": 150, "downloadThroughput": 1.6e6 / 8, "uploadThroughput": 750e3 / 8}
NONE = {"offline": False, "latency": 0, "downloadThroughput": -1, "uploadThroughput": -1}


def serve() -> int:
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=str(SITE))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv.server_address[1]


def load(page, cdp, url: str, timeout_s: float) -> tuple[float | None, int, str]:
    """Navigate and wait for ready. Returns (ms to ready or None, bytes, text)."""
    got = {"bytes": 0}
    cdp.on("Network.loadingFinished", lambda e: got.__setitem__("bytes", got["bytes"] + int(e.get("encodedDataLength", 0))))
    page.goto(url, wait_until="commit")
    try:
        page.wait_for_function(READY, timeout=timeout_s * 1000, polling=50)
    except Exception:
        return None, got["bytes"], ""
    ms = page.evaluate("window.__ready !== undefined ? window.__ready : performance.now()")
    time.sleep(0.3)                                   # let late transfers finish counting
    out = page.evaluate("(document.getElementById('out') || {}).textContent || ''")
    return float(ms), got["bytes"], out


def session(ctx, page, net, cpu):
    cdp = ctx.new_cdp_session(page)
    cdp.send("Network.enable")
    cdp.send("Network.emulateNetworkConditions", net)
    cdp.send("Emulation.setCPUThrottlingRate", {"rate": cpu})
    return cdp


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--json", default="")
    args = ap.parse_args()
    port = serve()
    base = f"http://127.0.0.1:{port}/"
    results = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, path in PAGES.items():
            r = results[name] = {}
            for label, net, cpu in (("phone", PHONE, 4), ("unthrottled", NONE, 1)):
                times, sizes, outs = [], [], set()
                for _ in range(args.runs):
                    ctx = browser.new_context()
                    page = ctx.new_page()
                    cdp = session(ctx, page, net, cpu)
                    ms, size, out = load(page, cdp, base + path, 300)
                    times.append(ms); sizes.append(size); outs.add(out)
                    if label == "phone" and _ == args.runs - 1:
                        cdp2 = ctx.new_cdp_session(page)  # warm: same context, cache kept
                        cdp2.send("Network.enable")
                        cdp2.send("Network.emulateNetworkConditions", net)
                        cdp2.send("Emulation.setCPUThrottlingRate", {"rate": cpu})
                        wms, wsize, _o = load(page, cdp2, base + path, 300)
                        r["phone_warm_ms"], r["phone_warm_bytes"] = wms, wsize
                    ctx.close()
                ok = [t for t in times if t is not None]
                r[label + "_ms"] = statistics.median(ok) if ok else None
                r[label + "_runs_ms"] = times
                r[label + "_bytes"] = statistics.median(sizes)
                r["answer"] = sorted(outs)
            # Offline: a copy of the course with no network.
            ctx = browser.new_context()
            ctx.route("**/*", lambda rt: rt.continue_() if rt.request.url.startswith(base) else rt.abort())
            page = ctx.new_page()
            cdp = ctx.new_cdp_session(page)
            cdp.send("Network.enable")
            ms, _s, _o = load(page, cdp, base + path, 30)
            r["offline_works"] = ms is not None
            ctx.close()
            print(name, json.dumps(r))
        browser.close()

    def sec(v):
        return "did not load" if v is None else f"{v / 1000:.1f} s"

    print("\n| Page | Phone, first visit | Phone, cached | Unthrottled | Transferred, first visit | Works offline |")
    print("|---|---|---|---|---|---|")
    for name, r in results.items():
        print(f"| {name} | {sec(r['phone_ms'])} | {sec(r.get('phone_warm_ms'))} | {sec(r['unthrottled_ms'])} | "
              f"{r['phone_bytes'] / 1e6:.2f} MB | {'yes' if r['offline_works'] else 'no'} |")
    if args.json:
        Path(args.json).write_text(json.dumps(results, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
