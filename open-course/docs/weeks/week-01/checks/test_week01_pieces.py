"""Drive the Week 1 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week01_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: each piece answered, with the numbers
   on screen compared with week01_pieces_ref.py for the student's problem,
   and the deck's own turn-the-element slider still working;
2. progress: a reload resumes at the last slide and counts the pieces done;
3. a phone (390 x 844, touch) in portrait and landscape: page view, the
   pieces answered by tapping;
4. scripts off: every slide reads as one page, answers and fallbacks shown;
5. offline: no request leaves the local server.

Screenshots go to --shots (default /tmp/week01-shots). Exits non-zero on the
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

import week01_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
DECK = "weeks/week-01/slides/l2-stress-review-pre-class.html"
SLIDES = 20
SEED = 1234
KEY = "me-en-372-open-course"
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


def minus(s: str) -> str:
    return s.replace("-", "−")


def tap_range(page, loc, value: int, lo: int, hi: int):
    """Tap a range input where the thumb sits for `value`, correcting by taps."""
    box = loc.bounding_box()
    thumb = 16
    step_px = (box["width"] - thumb) / (hi - lo)
    x = box["x"] + thumb / 2 + step_px * (value - lo)
    y = box["y"] + box["height"] / 2
    for _ in range(5):
        page.touchscreen.tap(x, y)
        now = int(loc.input_value())
        if now == value:
            return
        x -= (now - value) * step_px
    raise AssertionError(f"could not tap the slider to {value}, it shows {loc.input_value()}")


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)
    l2 = base + DECK

    # Half shaft: N m mixed with mm first, then the right stress, keyboard only.
    page.goto(l2 + "#7")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator('[data-piece="week01-l2-halfshaft"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    p = problem("week01-l2-halfshaft")
    h = ref.halfshaft(p)
    head = piece.locator(".read").first.inner_text()
    for v in (f"Problem {p}:", f"{h['d']} mm across", f"T = {h['T']} N·m"):
        assert v in head, (v, head)
    tab_to(page, "e.id === 'week01-l2-halfshaft-tau'")
    page.keyboard.type(num(h["mistakes"]["nmm"]))
    page.keyboard.press("ArrowLeft")                       # moves the caret, not the slide
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text("Off by 1000: T is in N·m and d in mm")
    page.fill("#week01-l2-halfshaft-tau", num(h["mistakes"]["rd"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text("Twice the answer")
    page.fill("#week01-l2-halfshaft-tau", f"{h['tau']:.0f}")
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text(f"Right: τmax = {h['tau']:.0f} MPa")
    expect(piece.locator("svg")).to_contain_text(f"= {h['tau']:.0f} MPa")
    assert page.evaluate("location.hash") == "#7", "keys typed in the piece turned the slide"
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    expect(piece.locator("p.read").last).to_contain_text(f"16({h['T']} × 1000 N·mm)")
    page.screenshot(path=str(shots / "desktop-l2-halfshaft.png"))

    # Bolt: shear only first, then the right element, keyboard only.
    page.goto(l2 + "#8")
    piece = page.locator('[data-piece="week01-l2-bolt"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    expect(piece.locator(".fb")).to_contain_text("Choose an element")
    tab_to(page, "e.name === 'week01-l2-bolt-pick'")
    page.keyboard.press("ArrowRight")                      # A -> B
    expect(piece.locator(".fb")).to_contain_text("That leaves out the preload")
    page.keyboard.press("ArrowRight")                      # B -> C
    expect(piece.locator(".fb")).to_contain_text("Right: the preload pulls on the faces across the shank")
    expect(piece.locator("svg")).to_contain_text("\u03c4xy")
    expect(piece.locator('[data-slot="figure"]')).not_to_contain_text("MPa")   # the slide's question asks for the values
    assert page.evaluate("location.hash") == "#8", "arrow keys in the piece turned the slide"
    page.screenshot(path=str(shots / "desktop-l2-bolt.png"))

    # The deck's own widget, which stays inline: 45 degrees of pure shear.
    page.goto(l2 + "#10")
    tab_to(page, "e.id === 'phi'")
    for _ in range(45):
        page.keyboard.press("ArrowRight")
    expect(page.locator("#sval")).to_have_text("87")
    expect(page.locator("#tdir")).to_have_text("no shear")
    assert page.evaluate("location.hash") == "#10", "the widget's arrow keys turned the slide"

    # Can: choose "on a diagonal", then turn the element to 135 degrees.
    page.goto(l2 + "#18")
    piece = page.locator('[data-piece="week01-l2-can"]')
    slider = page.locator("#week01-l2-can-phi")
    assert slider.is_disabled(), "the slider should wait for a prediction"
    tab_to(page, "e.name === 'week01-l2-can-pred'")
    page.keyboard.press("ArrowRight")                      # along the axis -> around the can
    page.keyboard.press("ArrowRight")                      # -> on a diagonal
    expect(piece.locator(".fb")).to_contain_text("Turn the element")
    tab_to(page, "e.id === 'week01-l2-can-phi'")
    page.keyboard.press("End")                             # 180 degrees
    for _ in range(9):
        page.keyboard.press("ArrowLeft")                   # 135 degrees
    assert slider.input_value() == "135", slider.input_value()
    f = ref.turned(0, 0, 1, 135)
    expect(piece.locator(".read").first).to_contain_text(minus(f"normal stress {f['s']:.2f}τ (compression)"))
    expect(piece.locator(".fb")).to_contain_text("As you predicted: on a diagonal.")
    assert page.evaluate("location.hash") == "#18", "arrow keys in the piece turned the slide"
    page.screenshot(path=str(shots / "desktop-l2-can.png"))
    for _ in range(18):
        page.keyboard.press("ArrowLeft")                   # 45 degrees: the largest tension
    expect(piece.locator(".fb")).to_contain_text("The largest tension, +τ, at 45°")

    # A click (Enter on the slide) still reveals the answer.
    page.locator("h2").filter(has_text="Twist an empty aluminum can").click()
    page.keyboard.press("ArrowRight")
    expect(piece.locator(".frag.a")).to_have_class(re.compile(r"\bshown\b"))

    # Progress: resume and count.
    page.goto(l2)
    expect(page.locator(".deck-toast")).to_contain_text("Picked up at slide 18")
    page.keyboard.press("p")
    panel = page.locator("#progress-panel")
    expect(panel).to_contain_text("Interactive pieces done here: 3 of 3")
    expect(panel).to_contain_text(f"Your problem number is {SEED}")
    page.keyboard.press("Escape")
    assert not errors, errors
    ctx.close()


def phone(browser, base: str, shots: Path):
    l2 = base + DECK
    for name, vp in (("portrait", {"width": 390, "height": 844}), ("landscape", {"width": 844, "height": 390})):
        ctx = browser.new_context(viewport=vp, is_mobile=True, has_touch=True, device_scale_factor=2)
        offline(ctx, PORT)
        page = ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        seed_store(page, base, seed=4321)
        page.goto(l2)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        assert page.locator(".slide").nth(SLIDES - 1).is_visible(), "page view shows every slide"
        # Half shaft, typed on the phone keyboard and checked by a tap.
        h = ref.halfshaft(problem("week01-l2-halfshaft", seed=4321))
        hs = page.locator('[data-piece="week01-l2-halfshaft"]')
        hs.scroll_into_view_if_needed()
        page.locator("#week01-l2-halfshaft-tau").tap()
        page.fill("#week01-l2-halfshaft-tau", num(h["mistakes"]["r8"]))
        hs.get_by_role("button", name="Check").tap()
        expect(hs.locator(".fb")).to_contain_text("Eight times the answer")
        page.fill("#week01-l2-halfshaft-tau", f"{h['tau']:.1f}")
        hs.get_by_role("button", name="Check").tap()
        expect(hs.locator(".fb")).to_contain_text("Right")
        page.locator(".slide").nth(6).screenshot(path=str(shots / f"phone-{name}-halfshaft.png"))
        # Bolt, by tapping a candidate in the drawing, then a letter.
        bolt = page.locator('[data-piece="week01-l2-bolt"]')
        bolt.scroll_into_view_if_needed()
        bolt.locator('g.cand[data-pick="D"]').tap()
        expect(bolt.locator(".fb")).to_contain_text("Moment equilibrium puts an equal shear on the y faces")
        bolt.locator("label", has_text="C").tap()
        expect(bolt.locator(".fb")).to_contain_text("Right")
        page.locator(".slide").nth(7).screenshot(path=str(shots / f"phone-{name}-bolt.png"))
        # Can, by tapping the choice and the slider.
        can = page.locator('[data-piece="week01-l2-can"]')
        can.scroll_into_view_if_needed()
        can.locator("label", has_text="along the axis").tap()
        slider = page.locator("#week01-l2-can-phi")
        slider.scroll_into_view_if_needed()
        tap_range(page, slider, 135, 0, 180)
        expect(can.locator(".fb")).to_contain_text("You predicted along the axis.")
        expect(can.locator(".fb")).to_contain_text("at 45°, along σ1")
        page.locator(".slide").nth(17).screenshot(path=str(shots / f"phone-{name}-can.png"))
        # The answer waits for its button.
        answer = can.locator(".frag.a")
        expect(answer).to_be_hidden()
        page.locator(".slide").nth(17).locator(".step-btn").tap()
        expect(answer).to_be_visible()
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
    for piece in ("week01-l2-halfshaft", "week01-l2-bolt", "week01-l2-can"):
        el = page.locator(f'[data-piece="{piece}"]')
        assert el.locator(".piece-static").first.is_visible(), f"{piece}: fallback hidden"
        assert el.locator(".frag.a").first.is_visible(), f"{piece}: answer hidden"
        assert not el.locator(".live-only").first.is_visible(), f"{piece}: live part shown without scripts"
    page.locator('[data-piece="week01-l2-can"]').scroll_into_view_if_needed()
    page.screenshot(path=str(shots / "noscript-l2-can.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/tmp/week01-shots")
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
