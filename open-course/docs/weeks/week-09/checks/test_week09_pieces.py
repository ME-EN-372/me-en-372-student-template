"""Drive the Week 9 interactive piece in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week09_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: the L25 duty-block piece answered with
   two wrong damage sums (each gets its own hint), the right one, a wrong
   life and the right one, with the numbers on screen compared with
   week09_pieces_ref.py for the student's problem; the slider slide after it
   still works, and its arrow keys move the slider, not the slide;
2. a phone (390 x 844, touch) in portrait and landscape: page view, the
   piece answered by typing and tapping;
3. scripts off: every slide reads as one page, answers and fallback shown;
4. offline: no request leaves the local server.

Screenshots go to --shots. Exits non-zero on the first failure.
"""
from __future__ import annotations

import argparse
import functools
import http.server
import re
import sys
import threading
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

import week09_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
SEED = 1234
KEY = "me-en-372-open-course"
PIECE = "week09-l25-block"
DECK = "weeks/week-09/slides/l25-miners-rule-pre-class.html"
SLIDES = 16
external: list[str] = []


def serve() -> int:
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=str(DOCS))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv.server_address[1]


def hash_id(s: str) -> int:
    h = 0
    for ch in s:
        h = (h * 31 + ord(ch)) % 10000
    return h


def problem(piece: str, seed: int = SEED, rnd: int = 0) -> int:
    return (seed + 1009 * hash_id(piece) + 7919 * rnd) % 10000


def offline(ctx, port: int):
    """Abort and record any request that would leave the local server."""
    def route(r):
        if r.request.url.startswith(f"http://127.0.0.1:{port}/") or r.request.url.startswith(("data:", "blob:")):
            r.continue_()
        else:
            external.append(r.request.url)
            r.abort()
    ctx.route("**/*", route)


def seed_store(page, base: str, seed: int = SEED):
    page.goto(base + "assets/deck/deck.css")
    page.evaluate("""([k, s]) => localStorage.setItem(k, JSON.stringify(
        {format: 'me-en-372-progress', version: 1, seed: s, created: '2026-12-31', decks: {}, pieces: {}, prefs: {}}))""",
                  [KEY, seed])


def tab_to(page, test: str, limit: int = 60):
    """Press Tab until document.activeElement satisfies the JS predicate `test`."""
    for _ in range(limit):
        page.keyboard.press("Tab")
        if page.evaluate(f"(() => {{ const e = document.activeElement; return !!(e && ({test})); }})()"):
            return
    raise AssertionError(f"Tab never reached an element where {test}")


def num(x: float) -> str:
    return f"{x:.4g}"


def sig3(x: float) -> str:
    return f"{round(x, 3 - len(str(int(x)))):,.0f}"


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)
    page.goto(base + DECK + "#10")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator(f'[data-piece="{PIECE}"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    p = problem(PIECE)
    b = ref.block(p)
    expect(piece).to_contain_text(f"Problem {p}:")
    table = piece.locator("table")
    for k in range(3):
        expect(table.locator("tr").nth(k + 1)).to_contain_text(f"{b['n'][k]:,}")
        expect(table.locator("tr").nth(k + 1)).to_contain_text(str(b["s"][k]))
    expect(table).to_contain_text("?")
    assert page.locator(f"#{PIECE}-life").evaluate("e => e.closest('.locked') !== null"), "life step should be locked"
    assert piece.get_by_role("button", name="Show the worked solution").is_disabled(), "solution waits for a try"
    fb = piece.locator(".fb")
    # Damage sum: inverted, then a segment left out (or the empty hook priced below S_e), then right.
    tab_to(page, f"e.id === '{PIECE}-d'")
    page.keyboard.type(num(b["mistakesD"]["inverted"]))
    page.keyboard.press("Enter")
    expect(fb.nth(0)).to_contain_text("upside down")
    assert page.evaluate("location.hash") == "#10", "Enter in a piece turned the slide"
    if "below" in b["mistakesD"]:
        page.fill(f"#{PIECE}-d", num(b["mistakesD"]["below"]))
        page.keyboard.press("Enter")
        expect(fb.nth(0)).to_contain_text("costs nothing")
    else:
        page.fill(f"#{PIECE}-d", num(b["mistakesD"]["drop2"]))
        page.keyboard.press("Enter")
        expect(fb.nth(0)).to_contain_text("leaves out the empty-hook segment")
    page.fill(f"#{PIECE}-d", num(b["mistakesD"]["drop0"]))
    page.keyboard.press("Enter")
    expect(fb.nth(0)).to_contain_text("leaves out the full-load segment")
    page.fill(f"#{PIECE}-d", num(b["D"]))
    page.keyboard.press("Enter")
    expect(fb.nth(0)).to_contain_text(f"Right: D = {b['D']:.3f}")
    for k in range(3):
        cell = "infinite" if b["N"][k] is None else sig3(b["N"][k])
        expect(table.locator("tr").nth(k + 1)).to_contain_text(cell)
    expect(piece.locator("svg")).to_contain_text(f"{b['D']:.3f} of the life")
    # Life: the damage itself first (the focus moved to the life box), then right.
    assert page.evaluate(f"document.activeElement.id") == f"{PIECE}-life"
    page.keyboard.type(num(b["D"]))
    page.keyboard.press("Enter")
    expect(fb.nth(1)).to_contain_text("That is the damage for one year")
    page.fill(f"#{PIECE}-life", num(b["life"]))
    page.keyboard.press("Enter")
    expect(fb.nth(1)).to_contain_text(f"Right: the axle lasts {b['life']:.2f} years")
    expect(piece.locator(".badge")).to_be_visible()
    # The worked solution, reached by keyboard.
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    expect(piece).to_contain_text(f"Life = 1/D = 1/{b['D']:.3f} = {b['life']:.2f} years")
    page.screenshot(path=str(shots / "week09-desktop-l25-block.png"))
    # A reload keeps the answers.
    page.reload()
    expect(fb.nth(1)).to_contain_text("Right: the axle lasts")
    # Another duty block: a new problem number.
    tab_to(page, "e.textContent === 'Another duty block'")
    page.keyboard.press("Enter")
    expect(piece).to_contain_text(f"Problem {problem(PIECE, rnd=1)}:")
    # Slide 11 keeps its slider widget, run by the deck's own inline script.
    page.goto(base + DECK + "#11")
    expect(page.locator("#mb-D")).to_have_text("0.616")
    tab_to(page, "e.id === 'mb-n1'")
    for _ in range(5):
        page.keyboard.press("ArrowLeft")                   # 5000 -> 2500 full-load revolutions
    expect(page.locator("#mb-D")).to_have_text("0.474")
    expect(page.locator("#mb-B")).to_have_text("2.11")
    assert page.evaluate("location.hash") == "#11", "arrow keys on the slider turned the slide"
    assert not errors, errors
    ctx.close()


def phone(browser, base: str, shots: Path):
    for name, vp in (("portrait", {"width": 390, "height": 844}), ("landscape", {"width": 844, "height": 390})):
        ctx = browser.new_context(viewport=vp, is_mobile=True, has_touch=True, device_scale_factor=2)
        offline(ctx, PORT)
        page = ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        seed_store(page, base, seed=4321)
        page.goto(base + DECK)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        slide = page.locator(".slide").nth(9)
        piece = slide.locator(f'[data-piece="{PIECE}"]')
        expect(piece).to_have_class(re.compile(r"\blive\b"))
        answer = slide.locator(".frag.a")
        expect(answer).to_be_hidden()
        b = ref.block(problem(PIECE, seed=4321))
        piece.scroll_into_view_if_needed()
        page.locator(f"#{PIECE}-d").tap()
        page.fill(f"#{PIECE}-d", num(b["mistakesD"]["percent"]))
        piece.get_by_role("button", name="Check").first.tap()
        expect(piece.locator(".fb").nth(0)).to_contain_text("looks like a percent")
        page.fill(f"#{PIECE}-d", num(b["D"]))
        piece.get_by_role("button", name="Check").first.tap()
        expect(piece.locator(".fb").nth(0)).to_contain_text("Right")
        page.locator(f"#{PIECE}-life").tap()
        page.fill(f"#{PIECE}-life", num(b["mistakesLife"]["left"]))
        piece.get_by_role("button", name="Check").nth(1).tap()
        expect(piece.locator(".fb").nth(1)).to_contain_text("fraction of the life left")
        page.fill(f"#{PIECE}-life", num(b["life"]))
        piece.get_by_role("button", name="Check").nth(1).tap()
        expect(piece.locator(".fb").nth(1)).to_contain_text("Right")
        slide.locator(".step-btn").tap()
        expect(answer).to_be_visible()
        width = page.evaluate("document.documentElement.scrollWidth")
        assert width <= vp["width"] + 1, f"page scrolls sideways on the phone: {width}"
        slide.screenshot(path=str(shots / f"week09-phone-{name}-l25-block.png"))
        # The slider slide still answers to touch.
        n1 = page.locator("#mb-n1")
        n1.scroll_into_view_if_needed()
        box = n1.bounding_box()
        page.touchscreen.tap(box["x"] + 0.25 * box["width"], box["y"] + box["height"] / 2)
        expect(page.locator("#mb-n1v")).not_to_have_text("5000")
        assert not errors, errors
        ctx.close()


def no_scripts(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, java_script_enabled=False)
    page = ctx.new_page()
    page.goto(base + DECK)
    slides = page.locator(".slide")
    assert slides.count() == SLIDES, slides.count()
    for k in range(SLIDES):
        assert slides.nth(k).is_visible(), f"slide {k + 1} hidden with scripts off"
    piece = slides.nth(9)
    assert piece.locator(".piece-static").is_visible(), "the fallback shows with scripts off"
    assert piece.locator(".frag.a").is_visible(), "the answer shows with scripts off"
    assert not piece.locator(".live-only").first.is_visible()
    piece.scroll_into_view_if_needed()
    piece.screenshot(path=str(shots / "week09-noscript-l25-block.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/home/runner/shots/campaign-17_pieces-weeks-08-10")
    args = ap.parse_args()
    shots = Path(args.shots)
    shots.mkdir(parents=True, exist_ok=True)
    PORT = serve()
    base = f"http://127.0.0.1:{PORT}/"
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for step in (desktop, phone, no_scripts):
            step(browser, base, shots)
            print(f"ok  {step.__name__}")
        browser.close()
    assert not external, f"requests left the local server: {external}"
    print("ok  offline: no request left the local server")
    print(f"screenshots in {shots}")
    return 0


PORT = 0
if __name__ == "__main__":
    sys.exit(main())
