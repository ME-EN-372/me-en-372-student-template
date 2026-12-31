"""Drive the Week 6 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week06_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: the L15 thrust piece answered with two
   wrong answers that get their own hints and then the right ones, its
   numbers compared with week06_pieces_ref.py for the student's problem; the
   L16 ball piece predicted and explored; L16's ratio slider (slide 7), which
   the deck kept from before, still working; progress kept over a reload;
2. a phone (390 x 844, touch) in portrait and landscape: page view, both
   pieces and the ratio slider worked by tapping;
3. scripts off: every slide reads as one page, answers and fallbacks shown;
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

import week06_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
SEED = 1234
KEY = "me-en-372-open-course"
L15 = "weeks/week-06/slides/l15-indeterminate-pre-class.html"
L16 = "weeks/week-06/slides/l16-von-mises-pre-class.html"
THRUST_SLIDE, BALL_SLIDE, RATIO_SLIDE = 12, 15, 7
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


def retype(page, value: str):
    """Replace the focused field's text, keyboard only, and submit it."""
    page.keyboard.press("Control+A")
    page.keyboard.type(value)
    page.keyboard.press("Enter")


def fmt1(x: float) -> str:
    return f"{x:.1f}".replace("-", "−")


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)

    # Thrust (L15): a wrong area, then the rigid thrust; then two wrong real
    # thrusts with their own hints, then the right one. Keyboard only.
    page.goto(base + L15 + f"#{THRUST_SLIDE}")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator('[data-piece="week06-l15-thrust"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    p = problem("week06-l15-thrust")
    s = ref.thrust(p)
    head = piece.locator(".read").first.inner_text()
    for v in (f"Problem {p}:", f"d = {s['d']} mm", f"l = {s['l']} mm", f"{s['dT']} °C warmer", f"kh = {s['kh'] // 1000} kN/mm"):
        assert v in head, (v, head)
    fb = piece.locator(".fb")
    tab_to(page, "e.id === 'week06-l15-thrust-rig'")
    page.keyboard.type(num(s["mistakesRig"]["radius"]))
    page.keyboard.press("Enter")
    expect(fb.nth(0)).to_contain_text("uses the diameter as the radius")
    retype(page, num(s["Frig"]))
    expect(fb.nth(0)).to_contain_text("Right: Frigid")
    assert page.evaluate("document.activeElement.id") == "week06-l15-thrust-f", "focus moves to the second answer"
    page.keyboard.type(num(s["mistakesF"]["rigid"]))
    page.keyboard.press("Enter")
    expect(fb.nth(1)).to_contain_text("That is the rigid-housing thrust")
    retype(page, num(s["mistakesF"]["parallel"]))
    expect(fb.nth(1)).to_contain_text("That adds the stiffnesses")
    retype(page, num(s["F"] * 1000))
    expect(fb.nth(1)).to_contain_text("Off by a factor of 1000")
    retype(page, num(s["F"]))
    expect(fb.nth(1)).to_contain_text(f"Right: F = ")
    expect(piece.locator("svg")).to_contain_text("housing stretches")
    assert page.evaluate("location.hash") == f"#{THRUST_SLIDE}", "keys typed in the piece turned the slide"
    page.screenshot(path=str(shots / "week06-desktop-l15-thrust.png"))
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    expect(piece).to_contain_text("4. Springs in series")
    page.screenshot(path=str(shots / "week06-desktop-l15-thrust-solution.png"))

    # Ball (L16): the depth slider waits for a prediction; "does not yield",
    # then 11 km, then a 200 MPa pull. Keyboard only.
    page.goto(base + L16 + f"#{BALL_SLIDE}")
    piece = page.locator('[data-piece="week06-l16-ball"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.locator("#week06-l16-ball-h").is_disabled(), "the depth slider should wait for a prediction"
    tab_to(page, "e.name === 'week06-l16-ball-pred'")
    page.keyboard.press("ArrowRight")                  # yields -> does not yield
    tab_to(page, "e.id === 'week06-l16-ball-h'")
    assert page.locator("#week06-l16-ball-pull").is_disabled(), "the pull waits for the verdict"
    page.keyboard.press("End")                          # 11 km
    deep = ref.ball(11, 0)
    expect(piece.locator(".fb")).to_contain_text("As you predicted, it does not yield")
    expect(piece.locator(".fb")).to_contain_text(fmt1(deep["s3"]) + " MPa")
    expect(piece.locator("p.read").first).to_contain_text(f"p = ρgh = {deep['p']:.1f} MPa")
    tab_to(page, "e.id === 'week06-l16-ball-pull'")
    for _ in range(20):
        page.keyboard.press("ArrowRight")               # 200 MPa
    b = ref.ball(11, 200)
    read = piece.locator("p.read").first.inner_text()
    assert f"σ′ = {b['vm']:.1f} MPa" in read and f"370/200 = {b['n']:.2f}" in read, read
    assert page.evaluate("location.hash") == f"#{BALL_SLIDE}", "arrow keys in a piece turned the slide"
    page.screenshot(path=str(shots / "week06-desktop-l16-ball.png"))

    # The ratio slider L16 kept (slide 7): Home is pure shear.
    page.goto(base + L16 + f"#{RATIO_SLIDE}")
    tab_to(page, "e.id === 'rpos'")
    page.keyboard.press("Home")
    expect(page.locator("#rread")).to_contain_text("Ratio -1.0 (pure shear): the von Mises stress is 1.732 times")
    assert page.evaluate("location.hash") == f"#{RATIO_SLIDE}", "the ratio slider turned the slide"
    page.screenshot(path=str(shots / "week06-desktop-l16-ratio.png"))

    # Progress: the ball's prediction and verdict survive a reload, and the panel counts the piece.
    page.goto(base + L16 + f"#{BALL_SLIDE}")
    page.reload()
    expect(page.locator('input[name="week06-l16-ball-pred"][value="no"]')).to_be_checked()
    expect(page.locator('[data-piece="week06-l16-ball"] .fb')).to_contain_text("pressure adds the same amount")
    page.keyboard.press("p")
    expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 1 of 1")
    page.keyboard.press("Escape")
    page.goto(base + L15)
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

        # Thrust, typed on the phone keyboard and checked by tapping.
        page.goto(base + L15)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        assert page.locator(".slide").nth(20).is_visible(), "page view shows every slide"
        s = ref.thrust(problem("week06-l15-thrust", seed=4321))
        piece = page.locator('[data-piece="week06-l15-thrust"]')
        piece.scroll_into_view_if_needed()
        page.fill("#week06-l15-thrust-rig", num(s["Frig"]))
        piece.get_by_role("button", name="Check").first.tap()
        expect(piece.locator(".fb").nth(0)).to_contain_text("Right")
        page.fill("#week06-l15-thrust-f", num(s["F"]))
        piece.get_by_role("button", name="Check").nth(1).tap()
        expect(piece.locator(".fb").nth(1)).to_contain_text("Right")
        page.locator(".slide").nth(THRUST_SLIDE - 1).screenshot(path=str(shots / f"week06-phone-{name}-l15-thrust.png"))
        # A question slide's answer waits for its button.
        q = page.locator(".slide").nth(1)
        answer = q.locator(".frag.a").first
        expect(answer).to_be_hidden()
        q.locator(".step-btn").tap()
        expect(answer).to_be_visible()

        # Ball: tap a prediction, then tap the ends of the sliders.
        page.goto(base + L16)
        piece = page.locator('[data-piece="week06-l16-ball"]')
        piece.scroll_into_view_if_needed()
        piece.locator("label", has_text="does not yield").tap()
        depth = page.locator("#week06-l16-ball-h")
        depth.scroll_into_view_if_needed()
        box = depth.bounding_box()
        page.touchscreen.tap(box["x"] + box["width"] - 2, box["y"] + box["height"] / 2)
        expect(depth).to_have_value("22")
        expect(piece.locator(".fb")).to_contain_text("As you predicted, it does not yield")
        pull = page.locator("#week06-l16-ball-pull")
        pull.scroll_into_view_if_needed()
        box = pull.bounding_box()
        page.touchscreen.tap(box["x"] + box["width"] - 2, box["y"] + box["height"] / 2)
        expect(pull).to_have_value("40")
        expect(piece.locator("p.read").first).to_contain_text("yielding is predicted")
        page.locator(".slide").nth(BALL_SLIDE - 1).screenshot(path=str(shots / f"week06-phone-{name}-l16-ball.png"))

        # The ratio slider, by tapping its left end.
        ratio = page.locator("#rpos")
        ratio.scroll_into_view_if_needed()
        box = ratio.bounding_box()
        page.touchscreen.tap(box["x"] + 2, box["y"] + box["height"] / 2)
        expect(page.locator("#rread")).to_contain_text("pure shear")
        page.locator(".slide").nth(RATIO_SLIDE - 1).screenshot(path=str(shots / f"week06-phone-{name}-l16-ratio.png"))
        assert not errors, errors
        ctx.close()


def no_scripts(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, java_script_enabled=False)
    offline(ctx, PORT)
    page = ctx.new_page()
    for deck, n, piece_slide in ((L15, 21, THRUST_SLIDE), (L16, 19, BALL_SLIDE)):
        page.goto(base + deck)
        slides = page.locator(".slide")
        assert slides.count() == n, slides.count()
        for k in range(n):
            assert slides.nth(k).is_visible(), f"{deck}: slide {k + 1} hidden with scripts off"
        sl = slides.nth(piece_slide - 1)
        static = sl.locator(".piece-static")
        static.scroll_into_view_if_needed()
        assert static.is_visible() and sl.locator(".frag.a").first.is_visible(), "fallback and answer show with scripts off"
        assert not sl.locator(".live-only").first.is_visible(), "live parts stay hidden with scripts off"
        sl.screenshot(path=str(shots / f"week06-noscript-{deck.split('/')[-1][:3]}.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/home/runner/shots/campaign-17_pieces-weeks-05-06")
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
