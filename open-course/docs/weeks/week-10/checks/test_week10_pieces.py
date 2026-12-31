"""Drive the Week 10 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week10_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: the can piece (slide 6) and the seeded
   steam-line piece (slide 9) answered, with the numbers on screen compared
   with week10_pieces_ref.py for the student's problem; a reload resumes;
2. a phone (390 x 844, touch) in portrait and landscape: page view, the
   pieces answered by tapping, and nothing wider than the screen;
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

import week10_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
DECK = "weeks/week-10/slides/l27-pressure-vessels-pre-class.html"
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


def sig(v: float) -> str:
    """The pieces' three-significant-figure format (sig() in week10-pieces.js)."""
    a = abs(v)
    if abs(v - round(v)) < 1e-9 and a < 10000:
        s = str(int(round(v)))
    else:
        s = f"{v:.{0 if a >= 100 else 1 if a >= 10 else 2 if a >= 1 else 3}f}"
    return s.replace("-", "−")


def touch_drag(ctx, page, x0: float, x1: float, y: float, steps: int = 12):
    """Drag one finger from (x0, y) to (x1, y) with real touch events."""
    cdp = ctx.new_cdp_session(page)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x0, "y": y}]})
    for k in range(1, steps + 1):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x0 + (x1 - x0) * k / steps, "y": y}]})
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    cdp.detach()


def retype(page, value: str):
    """Replace the focused text field's contents by keyboard alone."""
    page.keyboard.press("Control+A")
    page.keyboard.type(value)


SEAM_HINT = {"long": "A seam along the pipe is pulled apart", "girth": "A girth weld runs around the pipe"}


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)
    url = base + DECK

    # The can (slide 6): the sliders wait for a choice; choose 100 MPa, then thicken the wall.
    page.goto(url + "#6")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator('[data-piece="week10-l27-can"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.locator("#week10-l27-can-t").is_disabled(), "the sliders should wait for a prediction"
    expect(piece.locator(".fb")).to_contain_text("Choose an answer")
    tab_to(page, "e.name === 'week10-l27-can-pred'")
    page.keyboard.press("ArrowRight")                      # 1 -> 10 MPa
    page.keyboard.press("ArrowRight")                      # 10 -> 100 MPa
    assert page.evaluate("location.hash") == "#6", "arrow keys in a piece turned the slide"
    c = ref.can(300, 10)
    expect(piece.locator(".fb")).to_contain_text("As you predicted: about 100 MPa. The slide's can gives 99 MPa")
    read = piece.locator('[data-slot="figure"] .read').inner_text()
    assert f"σt = {sig(c['st'])} MPa and σl = {sig(c['sl'])} MPa" in read and "di/t = 660" in read, read
    expect(piece.locator("output").first).to_have_text("0.30 MPa (44 psi)")
    page.screenshot(path=str(shots / "week10-desktop-l27-can.png"))
    tab_to(page, "e.id === 'week10-l27-can-t'")
    for _ in range(10):
        page.keyboard.press("ArrowRight")                  # 0.10 -> 0.20 mm
    c2 = ref.can(300, 20)
    read = piece.locator('[data-slot="figure"] .read').inner_text()
    assert f"σt = {sig(c2['st'])} MPa" in read and f"di/t = {sig(c2['dt'])}" in read, read
    expect(piece.locator("output").nth(1)).to_have_text("0.20 mm")
    expect(piece.locator(".fb")).to_contain_text("halve the wall and the hoop stress doubles")
    assert page.evaluate("location.hash") == "#6", "arrow keys on a slider turned the slide"

    # Your own steam line (slide 9): half the hoop stress gets its hint, then the right answers.
    page.goto(url + "#9")
    n = problem("week10-l27-pipe")
    q = ref.pipe(n)
    piece = page.locator('[data-piece="week10-l27-pipe"]')
    head = piece.locator('[data-slot="figure"] .read').first.inner_text()
    t_txt = str(int(q["t"])) if q["t"] % 1 == 0 else f"{q['t']:.1f}"
    for v in (f"Problem {n}:", f"inside diameter of {q['d']} mm", f"wall {t_txt} mm thick", f"runs at {q['bar']} bar"):
        assert v in head, (v, head)
    expect(piece.locator(".piece-step")).to_have_class(re.compile(r"\blocked\b"))
    assert piece.get_by_role("button", name="Show the worked solution").is_disabled()
    tab_to(page, "e.id === 'week10-l27-pipe-st'")
    page.keyboard.type(num(q["mistakesT"]["half"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("half the hoop stress: either the longitudinal formula, or the inside radius")
    retype(page, num(q["mistakesT"]["noconv"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("1 bar is 0.1 MPa")
    retype(page, num(q["st"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text(f"Right: σt = {sig(q['st'])} MPa")
    assert page.evaluate("document.activeElement.id") == "week10-l27-pipe-seam", "focus should move to the weld step"
    page.keyboard.type(num(q["mistakesSeam"]["other"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text(SEAM_HINT[q["seam"]])
    retype(page, num(q["seamStress"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text(f"{sig(q['seamStress'])} MPa")
    expect(piece.locator(".fb").nth(1)).to_have_class(re.compile(r"\bok\b"))
    expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
    expect(piece.locator("svg")).to_contain_text(f"= {sig(q['seamStress'])} MPa")
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    expect(piece.locator('[data-slot="figure"] div.read')).to_contain_text(f"= {sig(q['st'])} MPa")
    assert page.evaluate("location.hash") == "#9"
    page.screenshot(path=str(shots / "week10-desktop-l27-pipe.png"))

    # A reload resumes at slide 9, and the panel counts both pieces done.
    page.goto(url)
    expect(page.locator(".deck-toast")).to_contain_text("Picked up at slide 9")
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
        assert page.locator(".slide").count() == 13
        # The can, by tapping: choose, then tap the far end of the pressure slider.
        can = page.locator('[data-piece="week10-l27-can"]')
        can.scroll_into_view_if_needed()
        can.locator("label", has_text="100 MPa").tap()
        expect(can.locator(".fb")).to_contain_text("As you predicted: about 100 MPa")
        slider = page.locator("#week10-l27-can-p")
        slider.scroll_into_view_if_needed()
        box = slider.bounding_box()
        assert box["height"] >= 24 and box["width"] >= 140, box
        touch_drag(ctx, page, box["x"] + 0.4 * box["width"], box["x"] + box["width"] + 20, box["y"] + box["height"] / 2)
        expect(slider).to_have_value("600")
        c = ref.can(600, 10)
        expect(can.locator('[data-slot="figure"] .read')).to_contain_text(f"σt = {sig(c['st'])} MPa")
        page.locator(".slide").nth(5).screenshot(path=str(shots / f"week10-phone-{name}-can.png"))
        # Your own steam line, typed on the phone keyboard and checked by tapping.
        q = ref.pipe(problem("week10-l27-pipe", seed=4321))
        pipe = page.locator('[data-piece="week10-l27-pipe"]')
        pipe.scroll_into_view_if_needed()
        page.fill("#week10-l27-pipe-st", num(q["mistakesT"]["double"]))
        pipe.get_by_role("button", name="Check").first.tap()
        expect(pipe.locator(".fb").nth(0)).to_contain_text("twice the hoop stress")
        page.fill("#week10-l27-pipe-st", num(q["st"]))
        pipe.get_by_role("button", name="Check").first.tap()
        expect(pipe.locator(".fb").nth(0)).to_contain_text("Right")
        page.fill("#week10-l27-pipe-seam", num(q["seamStress"]))
        pipe.get_by_role("button", name="Check").nth(1).tap()
        expect(pipe.locator(".fb").nth(1)).to_have_class(re.compile(r"\bok\b"))
        pipe.get_by_role("button", name="Show the worked solution").tap()
        expect(pipe.locator('[data-slot="figure"] div.read')).to_contain_text("1. Thin?")
        page.locator(".slide").nth(8).screenshot(path=str(shots / f"week10-phone-{name}-pipe.png"))
        # A question slide's answer waits for its button.
        ans = page.locator(".slide").nth(8).locator(".frag.a")
        expect(ans).to_be_hidden()
        page.locator(".slide").nth(8).locator(".step-btn").tap()
        expect(ans).to_be_visible()
        wide = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        assert wide <= 1, f"{name}: the page is {wide} px wider than the screen"
        assert not errors, errors
        ctx.close()


def no_scripts(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, java_script_enabled=False)
    page = ctx.new_page()
    page.goto(base + DECK)
    slides = page.locator(".slide")
    assert slides.count() == 13, slides.count()
    for k in range(13):
        assert slides.nth(k).is_visible(), f"slide {k + 1} hidden with scripts off"
    for pid in ("week10-l27-can", "week10-l27-pipe"):
        p = page.locator(f'[data-piece="{pid}"]')
        assert p.locator(".piece-static").is_visible(), f"{pid}: fallback hidden"
        assert p.locator(".frag.a").is_visible(), f"{pid}: answer hidden"
        assert not p.locator(".live-only").first.is_visible(), f"{pid}: live part shown without scripts"
    page.locator('[data-piece="week10-l27-pipe"]').scroll_into_view_if_needed()
    page.screenshot(path=str(shots / "week10-noscript-l27.png"))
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
