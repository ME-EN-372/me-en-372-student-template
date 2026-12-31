"""Drive the Week 7 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week07_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: each piece answered, with the numbers
   on screen compared with week07_pieces_ref.py for the student's problem,
   and the L17 deck's own ratio slider (slide 11) still working;
2. a reload restores a piece's answers and the progress panel counts it;
3. a phone (390 x 844, touch) in portrait and landscape: page view, the
   pieces answered by tapping;
4. scripts off: every slide reads as one page, answers and fallbacks shown;
5. offline: no request leaves the local server.

Screenshots go to --shots (default /tmp/week07-shots). Exits non-zero on the
first failure.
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

import week07_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
SEED = 1234
KEY = "me-en-372-open-course"
L17 = "weeks/week-07/slides/l17-ductile-failure-pre-class.html"
L18 = "weeks/week-07/slides/l18-brittle-failure-pre-class.html"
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


def tab_to(page, test: str, limit: int = 40, back: bool = False):
    """Press Tab (or Shift+Tab) until document.activeElement satisfies the JS predicate `test`."""
    for _ in range(limit):
        page.keyboard.press("Shift+Tab" if back else "Tab")
        if page.evaluate(f"(() => {{ const e = document.activeElement; return !!(e && ({test})); }})()"):
            return
    raise AssertionError(f"Tab never reached an element where {test}")


def num(x: float) -> str:
    return f"{x:.4g}"


def f0(x: float) -> str:
    return f"{x:.0f}".replace("-", "−")


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)

    # L17, your own stress state: a slip first, then the right answers, keyboard only.
    page.goto(base + L17 + "#19")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    p = problem("week07-l17-state")
    s = ref.state(p)
    piece = page.locator('[data-piece="week07-l17-state"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    head = piece.locator(".read").first.inner_text()
    for v in (f"Problem {p}:", f"= {s['Sy']} MPa", f"= {f0(s['sA'])} MPa", f"= {f0(s['sB'])} MPa"):
        assert v in head, (v, head)
    expect(piece.locator("svg")).to_be_hidden()
    assert page.locator("#week07-l17-state-de").evaluate("e => e.closest('.locked') !== null"), "DE waits for MSS"
    tab_to(page, "e.id === 'week07-l17-state-mss'")
    slip, hint = (("noB", "zero is the middle principal stress") if s["kind"] == "mixed"
                  else ("inplane", "That is the circle through"))
    page.keyboard.type(num(s["mistakesT"][slip]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text(hint)
    page.keyboard.press("Control+A")
    page.keyboard.type(num(s["mistakesT"]["tauSy"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("compares the largest shear stress with")
    page.keyboard.press("Control+A")
    page.keyboard.type(num(s["nT"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text(f"Right: σ1 = {f0(s['s1'])}, σ2 = {f0(s['s2'])} and σ3 = {f0(s['s3'])} MPa")
    expect(piece.locator("svg")).to_be_visible()
    expect(piece.locator("svg")).to_contain_text(f"= {s['d'] / 2:.0f} MPa")
    # Focus moved to the DE box.
    assert page.evaluate("document.activeElement.id") == "week07-l17-state-de"
    page.keyboard.type(num(s["mistakesD"]["halfDE"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text("compares the von Mises stress with")
    page.keyboard.press("Control+A")
    page.keyboard.type(num(s["mistakesD"]["plus"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text("Check the sign of the middle term")
    page.keyboard.press("Control+A")
    page.keyboard.type(num(s["nD"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text(f"Right: σ′ = {s['vm']:.1f} MPa")
    assert page.evaluate("location.hash") == "#19", "typing in a piece turned the slide"
    expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
    page.screenshot(path=str(shots / "desktop-l17-state.png"))
    # The worked solution, by keyboard.
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    expect(piece.locator("[data-slot=controls] .read")).to_contain_text(f"MSS: n = Sy/(σ1 − σ3) = {s['Sy']}/{s['d']:.0f}")

    # L17 slide 11: the deck's own ratio slider still moves the load line.
    page.goto(base + L17 + "#11")
    expect(page.locator("#gp-rv")).to_contain_text("0.50")
    tab_to(page, "e.id === 'gp-r'")
    page.keyboard.press("ArrowRight")
    expect(page.locator("#gp-rv")).to_contain_text("0.51")
    assert page.evaluate("location.hash") == "#11", "the ratio slider's arrow key turned the slide"
    page.keyboard.press("End")
    expect(page.locator("#gp-pv")).to_have_text("0.0")
    page.screenshot(path=str(shots / "desktop-l17-ratio-slider.png"))

    # L18, which way up: choose a side, take the beam to fracture both ways up, keyboard only.
    page.goto(base + L18 + "#5")
    piece = page.locator('[data-piece="week07-l18-tbeam"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.locator("#week07-l18-tbeam-m").evaluate("e => e.closest('.locked') !== null"), "the beam waits for a choice"
    tab_to(page, "e.name === 'week07-l18-tbeam-pred'")
    page.keyboard.press("Space")                           # tension side
    tab_to(page, "e.id === 'week07-l18-tbeam-m'")
    for _ in range(40):
        page.keyboard.press("ArrowRight")                  # 2.00 kN m
    m = ref.tbeam("down", 2.0)
    read = piece.locator("[data-slot=figure] > .read").inner_text()
    assert f"Tension face {m['sT']:.0f} MPa" in read and f"compression face {m['sC']:.0f} MPa" in read, read
    page.keyboard.press("End")                             # 5.00 kN m: cracked
    down, up = ref.tbeam("down", 5.0), ref.tbeam("up", 5.0)
    expect(piece.locator("[data-slot=figure] > .read")).to_contain_text(f"at M = {down['Mfrac']:.2f} kN m and cracked")
    expect(piece.locator(".fb")).to_contain_text("Now turn the beam over")
    tab_to(page, "e.name === 'week07-l18-tbeam-orient'", back=True)
    page.keyboard.press("ArrowRight")                      # flange at the top
    expect(piece.locator("[data-slot=figure] > .read")).to_contain_text(f"at M = {up['Mfrac']:.2f} kN m and cracked")
    expect(piece.locator(".fb")).to_contain_text(
        f"As you predicted, the flange belongs on the tension side: the beam cracks at {down['Mfrac']:.2f} kN m "
        f"that way up and at {up['Mfrac']:.2f} kN m the other way, {down['Mfrac'] / up['Mfrac']:.1f} times the capacity.")
    assert page.evaluate("location.hash") == "#5", "keys in the piece turned the slide"
    page.screenshot(path=str(shots / "desktop-l18-tbeam.png"))

    # A reload restores the answers, and the progress panel counts the pieces.
    page.goto(base + L17 + "#19")
    page.reload()
    piece = page.locator('[data-piece="week07-l17-state"]')
    expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
    expect(page.locator("#week07-l17-state-de")).to_have_value(num(s["nD"]))
    page.keyboard.press("p")
    expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 1 of 1")
    page.keyboard.press("Escape")
    page.goto(base + L18 + "#5")
    page.keyboard.press("p")
    expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 1 of 1")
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
        # L17: page view, the answers typed and checked by tapping.
        page.goto(base + L17)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        s = ref.state(problem("week07-l17-state", seed=4321))
        piece = page.locator('[data-piece="week07-l17-state"]')
        piece.scroll_into_view_if_needed()
        answer = piece.locator(".frag.a")
        expect(answer).to_be_hidden()
        page.fill("#week07-l17-state-mss", num(s["nT"]))
        piece.get_by_role("button", name="Check").first.tap()
        expect(piece.locator(".fb").nth(0)).to_contain_text("Right")
        page.fill("#week07-l17-state-de", num(s["mistakesD"]["nocross"]))
        piece.get_by_role("button", name="Check").nth(1).tap()
        expect(piece.locator(".fb").nth(1)).to_contain_text("The middle term")
        page.fill("#week07-l17-state-de", num(s["nD"]))
        piece.get_by_role("button", name="Check").nth(1).tap()
        expect(piece.locator(".fb").nth(1)).to_contain_text("Right")
        piece.locator("xpath=ancestor::section").locator(".step-btn").tap()
        expect(answer).to_be_visible()
        piece.locator("xpath=ancestor::section").screenshot(path=str(shots / f"phone-{name}-l17-state.png"))
        # L18: tap a side, tap near the slider's right end, then turn the beam over.
        page.goto(base + L18)
        piece = page.locator('[data-piece="week07-l18-tbeam"]')
        piece.scroll_into_view_if_needed()
        piece.locator("label", has_text="tension side").tap()
        slider = page.locator("#week07-l18-tbeam-m")
        slider.scroll_into_view_if_needed()
        box = slider.bounding_box()
        page.touchscreen.tap(box["x"] + box["width"] - 3, box["y"] + box["height"] / 2)
        expect(piece.locator("[data-slot=figure] > .read")).to_contain_text("and cracked")
        piece.locator("label", has_text="at the top").tap()
        expect(piece.locator(".fb")).to_contain_text("As you predicted, the flange belongs on the tension side")
        piece.locator("xpath=ancestor::section").screenshot(path=str(shots / f"phone-{name}-l18-tbeam.png"))
        assert not errors, errors
        ctx.close()


def no_scripts(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, java_script_enabled=False)
    page = ctx.new_page()
    for deck, n in ((L17, 22), (L18, 22)):
        page.goto(base + deck)
        slides = page.locator(".slide")
        assert slides.count() == n, (deck, slides.count())
        for k in range(n):
            assert slides.nth(k).is_visible(), f"{deck}: slide {k + 1} hidden with scripts off"
        for frag in slides.locator(".frag.a").all():
            assert frag.is_visible(), "answers show with scripts off"
        static = page.locator(".piece-static").first
        static.scroll_into_view_if_needed()
        assert static.is_visible()
        assert page.locator(".live-only").first.is_hidden(), "a piece's live parts stay hidden with scripts off"
        static.locator("xpath=ancestor::section").screenshot(path=str(shots / f"noscript-{Path(deck).name[:3]}.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/tmp/week07-shots")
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
