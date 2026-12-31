"""Drive the Week 3 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week03_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: each piece answered, with the numbers
   on screen compared with week03_pieces_ref.py for the student's problem,
   and the decks' own sliders (L5's resize-the-section, L6's cut and span)
   still working;
2. progress: a reload resumes at the last slide and counts the pieces done;
3. a phone (390 x 844, touch) in portrait and landscape: page view, the
   pieces answered by tapping;
4. scripts off: every slide reads as one page, answers and fallbacks shown;
5. offline: no request leaves the local server.

Screenshots go to --shots (default /tmp/week03-shots). Exits non-zero on the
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

import week03_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
DECK = "weeks/week-03/slides/l5-bending-stress-pre-class.html"
SLIDES = 14
DECK6 = "weeks/week-03/slides/l6-transverse-shear-pre-class.html"
SLIDES6 = 16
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


def tap_range(page, loc, value: float, lo: float, hi: float):
    """Tap a range input where the thumb sits for `value`, correcting by taps."""
    box = loc.bounding_box()
    thumb = 16
    step_px = (box["width"] - thumb) / (hi - lo)
    x = box["x"] + thumb / 2 + step_px * (value - lo)
    y = box["y"] + box["height"] / 2
    for _ in range(5):
        page.touchscreen.tap(x, y)
        now = float(loc.input_value())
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
    l5 = base + DECK

    # The deck's own widget, which stays inline: double the depth to 200 mm.
    page.goto(l5 + "#6")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    tab_to(page, "e.id === 'hslide'")
    for _ in range(20):
        page.keyboard.press("ArrowRight")
    expect(page.locator("#secread")).to_contain_text("Peak bending stress 24 MPa")
    assert page.evaluate("location.hash") == "#6", "the widget's arrow keys turned the slide"

    # Ruler: 100 first (the ratio of I), then 10, then a ruler 25 mm wide, keyboard only.
    page.goto(l5 + "#7")
    piece = page.locator('[data-piece="week03-l5-ruler"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    expect(piece.locator(".controls")).to_have_class(re.compile(r"\blocked\b"))
    tab_to(page, "e.name === 'week03-l5-ruler-pred'")
    for _ in range(3):
        page.keyboard.press("ArrowRight")                  # the same -> 3 -> 10 -> 100
    expect(piece.locator(".fb")).to_contain_text("that is the ratio of I")
    page.keyboard.press("ArrowLeft")                       # 100 -> 10
    expect(piece.locator(".fb")).to_contain_text("As you predicted: 10 times lower.")
    expect(piece.locator(".controls")).not_to_have_class(re.compile(r"\blocked\b"))
    r = ref.ruler(30, 3)
    expect(piece.locator("svg")).to_contain_text(f"Flat: Z = {r['flat']:.1f} mm³")
    tab_to(page, "e.id === 'week03-l5-ruler-w'")
    for _ in range(5):
        page.keyboard.press("ArrowLeft")                   # 30 -> 25 mm
    r25 = ref.ruler(25, 3)
    expect(piece.locator(".read").first).to_contain_text(f"is {r25['ratio']:.1f} times lower")
    assert page.evaluate("location.hash") == "#7", "keys in the piece turned the slide"
    page.screenshot(path=str(shots / "desktop-l5-ruler.png"))

    # Bar: width and depth swapped first, then the wrong face, then right.
    page.goto(l5 + "#8")
    p = problem("week03-l5-bar")
    b = ref.bar(p)
    piece = page.locator('[data-piece="week03-l5-bar"]')
    head = piece.locator(".read").first.inner_text()
    for v in (f"Problem {p}:", f"{b['b']} mm wide and {b['h']} mm deep", f"size of {b['M']} N·m"):
        assert v in head, (v, head)
    tab_to(page, "e.id === 'week03-l5-bar-s'")
    page.keyboard.type(num(b["mistakes"]["swap"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text("That puts the width where the depth goes")
    page.fill("#week03-l5-bar-s", num(b["mistakes"]["ch"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text("c is the distance from the neutral axis")
    page.fill("#week03-l5-bar-s", f"{b['sigma']:.1f}")
    wrong = "bottom" if b["tension"] == "top" else "top"
    tab_to(page, "e.id === 'week03-l5-bar-face'")
    page.select_option("#week03-l5-bar-face", wrong)
    tab_to(page, "e.textContent === 'Check'")
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text("The size is right, the face is not.")
    page.select_option("#week03-l5-bar-face", b["tension"])
    page.focus("#week03-l5-bar-s")
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text(f"Right: σmax = {b['sigma']:.1f} MPa, in tension on the {b['tension']} face")
    expect(piece.locator("svg")).to_contain_text(f"tension, {b['sigma']:.1f} MPa")
    page.screenshot(path=str(shots / "desktop-l5-bar.png"))

    # Progress: resume and count.
    page.goto(l5)
    expect(page.locator(".deck-toast")).to_contain_text("Picked up at slide 8")
    page.keyboard.press("p")
    expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 2 of 2")
    page.keyboard.press("Escape")

    # L6: the deck's own sliders, which stay inline.
    l6 = base + DECK6
    page.goto(l6 + "#7")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    tab_to(page, "e.id === 'cutpos'")
    for _ in range(10):
        page.keyboard.press("ArrowLeft")                   # y1/c from 0.50 to 0.00
    expect(page.locator("#cutread")).to_contain_text("is 100 percent of its value at the neutral axis")
    assert page.evaluate("location.hash") == "#7", "the cut slider's arrow keys turned the slide"
    page.goto(l6 + "#11")
    tab_to(page, "e.id === 'span'")
    for _ in range(8):
        page.keyboard.press("ArrowRight")                  # span from 1.20 to 1.60 m
    expect(page.locator("#spanread")).to_contain_text("so bending governs")
    assert page.evaluate("location.hash") == "#11", "the span slider's arrow keys turned the slide"

    # Stringer: bending first, then shear, then the skids moved in, keyboard only.
    page.goto(l6 + "#2")
    piece = page.locator('[data-piece="week03-l6-stringer"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    expect(piece.locator("img.fig")).to_be_visible()      # the deck's picture until a choice is made
    expect(piece.locator("svg")).to_be_hidden()
    expect(page.locator("#week03-l6-stringer-e")).to_be_hidden()
    tab_to(page, "e.name === 'week03-l6-stringer-pick'")
    page.keyboard.press("Space")                           # Bending
    expect(piece.locator(".fb")).to_contain_text("You predicted bending, but shear comes closer")
    page.keyboard.press("ArrowRight")                      # Shear
    expect(piece.locator(".fb")).to_contain_text("As you predicted: shear.")
    expect(piece.locator("img.fig")).to_be_hidden()
    s0 = ref.stringer(150)
    read = piece.locator("p.read")
    expect(read).to_contain_text(f"At 150 mm, shear governs: {s0['ps']} percent of its allowable, against {s0['pb']} percent for bending.")
    expect(piece.locator("svg")).to_contain_text(f"Shear, {s0['ps']} percent")
    tab_to(page, "e.id === 'week03-l6-stringer-e'")
    for _ in range(10):
        page.keyboard.press("ArrowRight")                  # 150 to 250 mm
    assert ref.stringer(250)["shear"]
    expect(read).to_contain_text("At 250 mm, shear governs")
    page.keyboard.press("ArrowRight")                      # 260 mm, past the 253 mm where the checks are equal
    r260 = ref.stringer(260)
    assert not r260["shear"]
    expect(read).to_contain_text(f"At 260 mm, bending governs: {r260['pb']} percent")
    assert page.evaluate("location.hash") == "#2", "keys in the piece turned the slide"
    page.screenshot(path=str(shots / "desktop-l6-stringer.png"))
    page.goto(l6)
    expect(page.locator(".deck-toast")).to_contain_text("Picked up at slide 2")
    page.keyboard.press("p")
    expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 1 of 1")
    page.keyboard.press("Escape")
    assert not errors, errors
    ctx.close()


def phone(browser, base: str, shots: Path):
    l5 = base + DECK
    for name, vp in (("portrait", {"width": 390, "height": 844}), ("landscape", {"width": 844, "height": 390})):
        ctx = browser.new_context(viewport=vp, is_mobile=True, has_touch=True, device_scale_factor=2)
        offline(ctx, PORT)
        page = ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        seed_store(page, base, seed=4321)
        page.goto(l5)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        assert page.locator(".slide").nth(SLIDES - 1).is_visible(), "page view shows every slide"
        # Ruler, by tapping the choice and a slider.
        ruler = page.locator('[data-piece="week03-l5-ruler"]')
        ruler.scroll_into_view_if_needed()
        ruler.locator("label", has_text="10 times lower").tap()
        expect(ruler.locator(".fb")).to_contain_text("As you predicted")
        w = page.locator("#week03-l5-ruler-w")
        w.scroll_into_view_if_needed()
        tap_range(page, w, 20, 20, 40)
        expect(ruler.locator(".read").first).to_contain_text(f"is {ref.ruler(20, 3)['ratio']:.1f} times lower")
        page.locator(".slide").nth(6).screenshot(path=str(shots / f"phone-{name}-ruler.png"))
        # Bar, typed on the phone keyboard and checked by a tap.
        b = ref.bar(problem("week03-l5-bar", seed=4321))
        bar = page.locator('[data-piece="week03-l5-bar"]')
        bar.scroll_into_view_if_needed()
        page.locator("#week03-l5-bar-s").tap()
        page.fill("#week03-l5-bar-s", num(b["mistakes"]["no6"]))
        bar.get_by_role("button", name="Check").tap()
        expect(bar.locator(".fb")).to_contain_text("Missing the 6")
        page.fill("#week03-l5-bar-s", f"{b['sigma']:.2f}")
        page.select_option("#week03-l5-bar-face", b["tension"])
        bar.get_by_role("button", name="Check").tap()
        expect(bar.locator(".fb")).to_contain_text("Right")
        page.locator(".slide").nth(7).screenshot(path=str(shots / f"phone-{name}-bar.png"))
        answer = bar.locator(".frag.a")
        expect(answer).to_be_hidden()
        page.locator(".slide").nth(7).locator(".step-btn").tap()
        expect(answer).to_be_visible()
        # Stringer, by tapping the choice and the slider.
        page.goto(base + DECK6)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        assert page.locator(".slide").nth(SLIDES6 - 1).is_visible(), "page view shows every slide"
        st = page.locator('[data-piece="week03-l6-stringer"]')
        st.scroll_into_view_if_needed()
        st.locator("label", has_text="Shear").tap()
        expect(st.locator(".fb")).to_contain_text("As you predicted: shear.")
        e = page.locator("#week03-l6-stringer-e")
        e.scroll_into_view_if_needed()
        tap_range(page, e, 300, 50, 400)
        r300 = ref.stringer(300)
        expect(st.locator("p.read")).to_contain_text(f"At 300 mm, bending governs: {r300['pb']} percent")
        page.locator(".slide").nth(1).screenshot(path=str(shots / f"phone-{name}-stringer.png"))
        answer = st.locator(".frag.a")
        expect(answer).to_be_hidden()
        page.locator(".slide").nth(1).locator(".step-btn").tap()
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
    for piece in ("week03-l5-ruler", "week03-l5-bar"):
        el = page.locator(f'[data-piece="{piece}"]')
        assert el.locator(".piece-static").first.is_visible(), f"{piece}: fallback hidden"
        assert el.locator(".frag.a").first.is_visible(), f"{piece}: answer hidden"
        assert not el.locator(".live-only").first.is_visible(), f"{piece}: live part shown without scripts"
    page.locator('[data-piece="week03-l5-ruler"]').scroll_into_view_if_needed()
    page.screenshot(path=str(shots / "noscript-l5-ruler.png"))
    page.goto(base + DECK6)
    slides = page.locator(".slide")
    assert slides.count() == SLIDES6, slides.count()
    for k in range(SLIDES6):
        assert slides.nth(k).is_visible(), f"L6 slide {k + 1} hidden with scripts off"
    el = page.locator('[data-piece="week03-l6-stringer"]')
    assert el.locator(".piece-static img").is_visible(), "stringer: the deck's picture hidden"
    assert el.locator(".frag.a").first.is_visible(), "stringer: answer hidden"
    assert not el.locator(".live-only").first.is_visible(), "stringer: live part shown without scripts"
    el.scroll_into_view_if_needed()
    page.screenshot(path=str(shots / "noscript-l6-stringer.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/tmp/week03-shots")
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
