"""Drive the Week 8 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week08_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: both L22 pieces answered, a wrong
   answer first to see its hint, with the numbers on screen compared with
   week08_pieces_ref.py for the student's problem; the slide 10 slider
   still works on the shared engine; progress survives a reload;
2. a phone (390 x 844, touch) in portrait and landscape: page view, the
   pieces answered by tapping;
3. scripts off: every slide reads as one page, answers and fallbacks shown;
4. offline: no request leaves the local server.

Screenshots go to --shots. Exits non-zero on the first failure.
"""
from __future__ import annotations

import argparse
import functools
import http.server
import math
import re
import sys
import threading
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

import week08_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
DECK = "weeks/week-08/slides/l22-goodman-pre-class.html"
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


def fmt(v: float, d: int) -> str:
    """week08-pieces.js's fmt: rounds half up."""
    k = 10 ** d
    return f"{math.floor(abs(v) * k * (1 + 1e-12) + 0.5) / k:.{d}f}"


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


def set_slider(page, sel_id: str, value: int, step: int = 10):
    """Keyboard only: Home, then ArrowRight to the value."""
    tab_to(page, f"e.id === '{sel_id}'")
    page.keyboard.press("Home")
    for _ in range(value // step):
        page.keyboard.press("ArrowRight")
    assert page.evaluate(f"document.getElementById('{sel_id}').value") == str(value)


def svg_point(page, piece, sm: float, sa: float):
    """Screen coordinates of (sm, sa) on a piece's Goodman diagram (viewBox 560 x 360, letterboxed)."""
    box = piece.locator("svg").bounding_box()
    s = min(box["width"] / 560, box["height"] / 360)
    ox = box["x"] + (box["width"] - 560 * s) / 2
    oy = box["y"] + (box["height"] - 360 * s) / 2
    ux = 76 + (540 - 76) * sm / 1500
    uy = 290 - (290 - 24) * sa / 450
    return ox + ux * s, oy + uy * s


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)
    url = base + DECK

    # The slide 10 slider, kept from the deck's own script, works on the shared engine.
    page.goto(url + "#10")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    expect(page.locator("#gmread")).to_contain_text("1.18")
    tab_to(page, "e.id === 'gmmin'")
    for _ in range(10):
        page.keyboard.press("ArrowRight")                    # sigma_min -50 -> 0 MPa
    expect(page.locator("#gmread")).to_contain_text("n_f = 1.30")  # 250 to 0 MPa: sigma_m = sigma_a = 125 MPa
    assert page.evaluate("location.hash") == "#10", "arrow keys on the slider turned the slide"

    # Place the trailer leaf's point: a slip first, then the right point, then the bump choice.
    page.goto(url + "#13")
    piece = page.locator('[data-piece="week08-l22-place"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.evaluate("document.querySelector('[data-piece=\"week08-l22-place\"] .piece-step').inert"), \
        "the bump choice should wait for the point"
    set_slider(page, "week08-l22-place-sm", 540)               # sigma_max taken as the mean
    set_slider(page, "week08-l22-place-sa", 120)
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("That puts the mean at")
    tab_to(page, "e.id === 'week08-l22-place-sm'", back=True)
    for _ in range(12):
        page.keyboard.press("ArrowLeft")                     # 540 -> 420 MPa
    tab_to(page, "e.textContent === 'Check the point'")
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("Right: σm = 420 MPa and σa = 120 MPa")
    assert page.evaluate("location.hash") == "#13", "keys in a piece turned the slide"
    tab_to(page, "e.name === 'week08-l22-place-bump'")
    page.keyboard.press("ArrowRight")                        # 330 -> 231 MPa
    m = ref.margins(420, 120)
    expect(piece.locator(".fb").nth(1)).to_contain_text("Right. The parked weight fixes the mean")
    read = piece.locator("p.read").first.inner_text()
    for v in (f"reach {fmt(m['allow'], 0)} MPa ({fmt(m['grow'], 2)} times)", f"nf = {fmt(m['nf'], 2)}", f"ny = {fmt(m['ny'], 2)}"):
        assert v in read, (v, read)
    expect(piece.locator("svg")).to_contain_text("231 MPa")
    page.screenshot(path=str(shots / "week08-desktop-l22-place.png"))

    # Your own leaf: a Soderberg slip, then right; a slip on n_y, then right.
    page.goto(url + "#14")
    p = problem("week08-l22-own")
    o = ref.own(p)
    piece = page.locator('[data-piece="week08-l22-own"]')
    head = piece.locator("p.read").first.inner_text()
    for v in (f"Problem {p}:", f"= {o['smax']} MPa", f"= {o['smin']} MPa"):
        assert v in head, (v, head)
    assert piece.get_by_role("button", name="Show the worked solution").is_disabled()
    tab_to(page, "e.id === 'week08-l22-own-nf'")
    page.keyboard.type(num(o["mistakesNf"]["soderberg"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("the Soderberg line")
    page.fill("#week08-l22-own-nf", fmt(o["nf"], 2))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text(f"Right: nf = {fmt(o['nf'], 2)}")
    expect(piece.locator("svg")).to_contain_text("×" + fmt(o["nf"], 2))
    page.keyboard.type(num(o["mistakesNy"]["sut"]))        # the n_y box has the focus now
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text("judged against S")
    page.fill("#week08-l22-own-ny", fmt(o["ny"], 2))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text(f"Right: ny = {fmt(o['ny'], 2)}")
    expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    sol = piece.locator("div.read")
    expect(sol).to_contain_text(f"so nf = {fmt(o['nf'], 2)}")
    expect(sol).to_contain_text(f"σm = ({o['smax']} + {o['smin']})/2 = {o['sm']} MPa")
    page.screenshot(path=str(shots / "week08-desktop-l22-own.png"))

    # Progress: the answers survive a reload, and the panel counts both pieces.
    page.reload()
    expect(piece.locator(".fb").nth(1)).to_contain_text("Right")
    assert page.input_value("#week08-l22-own-ny") == fmt(o["ny"], 2)
    page.keyboard.press("p")
    expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 2 of 2")
    page.keyboard.press("Escape")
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
        slides = page.locator(".slide")
        assert slides.count() == 16 and slides.nth(15).is_visible(), "page view shows every slide"
        # Place the point by tapping the diagram, then tap the bump choice.
        place = page.locator('[data-piece="week08-l22-place"]')
        place.scroll_into_view_if_needed()
        expect(place.get_by_text("Right")).to_have_count(0)
        x, y = svg_point(page, place, 420, 120)
        page.touchscreen.tap(x, y)
        place.get_by_role("button", name="Check the point").tap()
        expect(place.locator(".fb").nth(0)).to_contain_text("Right")
        place.locator("label", has_text="231 MPa").tap()
        expect(place.locator(".fb").nth(1)).to_contain_text("Right. The parked weight fixes the mean")
        slides.nth(12).screenshot(path=str(shots / f"week08-phone-{name}-l22-place.png"))
        # Your own leaf, typed on the phone keyboard and checked by a tap.
        o = ref.own(problem("week08-l22-own", seed=4321))
        own = page.locator('[data-piece="week08-l22-own"]')
        own.scroll_into_view_if_needed()
        page.fill("#week08-l22-own-nf", fmt(o["nf"], 2))
        own.get_by_role("button", name="Check").first.tap()
        expect(own.locator(".fb").nth(0)).to_contain_text("Right")
        page.fill("#week08-l22-own-ny", fmt(o["ny"], 2))
        own.get_by_role("button", name="Check").nth(1).tap()
        expect(own.locator(".fb").nth(1)).to_contain_text("Right")
        own.get_by_role("button", name="Show the worked solution").tap()
        expect(own.locator("div.read")).to_contain_text(f"so nf = {fmt(o['nf'], 2)}")
        slides.nth(13).screenshot(path=str(shots / f"week08-phone-{name}-l22-own.png"))
        # Nothing on the two piece slides is wider than the screen.
        for k in (12, 13):
            wide = slides.nth(k).evaluate("s => s.scrollWidth > s.clientWidth + 1")
            assert not wide, f"slide {k + 1} is wider than the {name} screen"
        assert not errors, errors
        ctx.close()


def no_scripts(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, java_script_enabled=False)
    page = ctx.new_page()
    page.goto(base + DECK)
    slides = page.locator(".slide")
    assert slides.count() == 16, slides.count()
    for k in range(16):
        assert slides.nth(k).is_visible(), f"slide {k + 1} hidden with scripts off"
    for k in (12, 13):
        assert slides.nth(k).locator(".piece-static img").is_visible(), f"slide {k + 1}: fallback figure hidden"
        assert slides.nth(k).locator(".frag.a").is_visible(), f"slide {k + 1}: answer hidden with scripts off"
        assert not slides.nth(k).locator(".live-only").first.is_visible(), f"slide {k + 1}: live controls show"
    slides.nth(12).scroll_into_view_if_needed()
    slides.nth(12).screenshot(path=str(shots / "week08-noscript-l22-place.png"))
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
