"""Open URLs in headless Chromium and report status and title: browser_status.py URL..."""
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36")
    pg = ctx.new_page()
    for u in sys.argv[1:]:
        try:
            r = pg.goto(u, timeout=45000, wait_until="domcontentloaded"); pg.wait_for_timeout(1500)
            print(r.status if r else None, u, "|", pg.title()[:90], "|", pg.url[:100])
        except Exception as e:
            print("ERR", u, str(e)[:80])
    b.close()
