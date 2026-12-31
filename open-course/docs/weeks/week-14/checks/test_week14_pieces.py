"""Drive the Week 14 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week14_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: each piece answered, with the numbers
   on screen compared with week14_pieces_ref.py for the student's problem;
2. a phone (390 x 844, touch) in portrait and landscape: page view, the
   pieces answered by tapping;
3. scripts off: every slide reads as one page, with the figures, the
   fallbacks and the answers shown;
4. offline: no request leaves the local server.

Screenshots go to --shots (default /tmp/week14-shots). Exits non-zero on the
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

import week14_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
SEED = 1234
KEY = "me-en-372-open-course"
SLIDES = "weeks/week-14/slides/"
L36, L37, L38 = "l36-euler-columns-pre-class.html", "l37-johnson-columns-pre-class.html", "l38-buckling-design-pre-class.html"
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


def press(page, key: str, n: int):
    for _ in range(n):
        page.keyboard.press(key)


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)

    # L36 scaffold: choose "none", then the stronger steel, then closer braces.
    page.goto(base + SLIDES + L36 + "#2")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator('[data-piece="week14-l36-scaffold"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    expect(piece.locator(".media-card.piece-hook")).to_be_visible()
    expect(piece.locator('[data-slot="figure"]')).to_be_hidden()
    assert page.locator("#week14-l36-scaffold-sy").is_disabled(), "the sliders wait for a prediction"
    tab_to(page, "e.name === 'week14-l36-scaffold-pred'")
    press(page, "ArrowRight", 2)                            # about 50 percent -> a little -> none
    expect(piece.locator(".media-card.piece-hook")).to_be_hidden()
    expect(piece.locator('[data-slot="figure"]')).to_be_visible()
    tab_to(page, "e.id === 'week14-l36-scaffold-sy'")
    press(page, "ArrowRight", 24)                           # 235 -> 355 MPa
    assert page.evaluate("location.hash") == "#2", "arrow keys in a piece turned the slide"
    hi = ref.scaffold(355, 2500)
    read = piece.locator("p.read").first.inner_text()
    assert f"P\ncr\n = {hi['P']:.1f} kN" in read or f"Pcr = {hi['P']:.1f} kN" in read or f"{hi['P']:.1f} kN" in read, read
    assert f"l/k = {hi['lk']:.0f}" in read and f"transition, {hi['lk1']:.0f}" in read, read
    expect(piece.locator(".fb")).to_contain_text("As you predicted: none. both tubes buckle at 37.9 kN")
    expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
    page.screenshot(path=str(shots / "week14-desktop-l36-scaffold.png"))
    tab_to(page, "e.id === 'week14-l36-scaffold-l'")
    press(page, "ArrowLeft", 10)                            # 2.5 -> 1.5 m
    m = ref.scaffold(355, 1500)
    read = piece.locator("p.read").first.inner_text()
    assert "below the transition" in read and f"{m['P']:.1f} kN" in read and f"{m['Pbase']:.1f} kN" in read, read
    page.screenshot(path=str(shots / "week14-desktop-l36-scaffold-braced.png"))

    # L37 rods: choose "fewer", then slide until both rods are Euler columns.
    page.goto(base + SLIDES + L37 + "#2")
    piece = page.locator('[data-piece="week14-l37-rods"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.locator("#week14-l37-rods-l").is_disabled(), "the slider waits for a prediction"
    tab_to(page, "e.name === 'week14-l37-rods-pred'")
    page.keyboard.press("ArrowRight")                       # 100 times -> fewer
    r = ref.rods(100)
    read = piece.locator("p.read").first.inner_text()
    for v in (f"{r['short']['P']:.1f} kN", f"{r['long']['P']:.2f} kN", f"{round(r['ratio'])} times weaker"):
        assert v in read, (v, read)
    expect(piece.locator(".fb")).to_contain_text("As you predicted, fewer")
    page.screenshot(path=str(shots / "week14-desktop-l37-rods.png"))
    tab_to(page, "e.id === 'week14-l37-rods-l'")
    press(page, "ArrowRight", 7)                            # 100 -> 275 mm
    assert page.evaluate("location.hash") == "#2", "arrow keys in a piece turned the slide"
    expect(piece.locator(".fb")).to_contain_text("exactly 100 times")
    expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
    read = piece.locator("p.read").first.inner_text()
    assert "100 times weaker" in read, read
    page.screenshot(path=str(shots / "week14-desktop-l37-rods-euler.png"))

    # L38 prop rod: three hinted mistakes, then the right diameter.
    page.goto(base + SLIDES + L38 + "#7")
    p = problem("week14-l38-prop")
    q = ref.prop(p)
    piece = page.locator('[data-piece="week14-l38-prop"]')
    expect(piece).to_contain_text(f"Problem {p}:")
    head = piece.locator("p.read").first.inner_text()
    for v in (f"{q['l']} mm long", f"P = {q['P']} N"):
        assert v in head, (v, head)
    tab_to(page, "e.id === 'week14-l38-prop-d'")
    page.keyboard.type(num(q["mistakes"]["noFactor"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text("factor of safety is left out")
    page.fill("#week14-l38-prop-d", num(q["mistakes"]["radius"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text("a radius")
    wrong = [k for k in q["mistakes"] if k.startswith("C")][0]
    page.fill("#week14-l38-prop-d", num(q["mistakes"][wrong]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text(f"C = {wrong[1:]}")
    expect(piece.locator(".fb")).to_have_class(re.compile(r"\bno\b"))
    page.fill("#week14-l38-prop-d", num(q["d"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text(f"Right: d = {q['d']:.2f} mm")
    expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    expect(piece.locator(".slot p.read").last).to_contain_text(f"= {q['d']:.2f} mm")
    page.screenshot(path=str(shots / "week14-desktop-l38-prop.png"))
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

        # L36: the question's answer waits for its button; then the piece, by tapping.
        page.goto(base + SLIDES + L36)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        slide = page.locator(".slide").nth(1)
        answer = slide.locator(".frag.a").first
        expect(answer).to_be_hidden()
        piece = page.locator('[data-piece="week14-l36-scaffold"]')
        piece.scroll_into_view_if_needed()
        piece.locator("label", has_text="none").tap()
        sy = page.locator("#week14-l36-scaffold-sy")
        sy.scroll_into_view_if_needed()
        box = sy.bounding_box()
        page.touchscreen.tap(box["x"] + box["width"] * 0.85, box["y"] + box["height"] / 2)
        value = int(sy.input_value())
        assert value > 235, f"tapping the slider did not move it ({value})"
        m = ref.scaffold(value, 2500)
        read = piece.locator("p.read").first.inner_text()
        assert f"{m['P']:.1f} kN" in read and f"transition, {m['lk1']:.0f}" in read, read
        slide.locator(".step-btn").tap()
        expect(answer).to_be_visible()
        slide.screenshot(path=str(shots / f"week14-phone-{name}-l36-scaffold.png"))

        # L37: tap "fewer", then tap far along the slider: both rods Euler.
        page.goto(base + SLIDES + L37)
        piece = page.locator('[data-piece="week14-l37-rods"]')
        piece.scroll_into_view_if_needed()
        piece.locator("label", has_text="fewer times").tap()
        rl = page.locator("#week14-l37-rods-l")
        rl.scroll_into_view_if_needed()
        box = rl.bounding_box()
        page.touchscreen.tap(box["x"] + box["width"] * 0.9, box["y"] + box["height"] / 2)
        assert int(rl.input_value()) >= 275, rl.input_value()
        expect(piece.locator(".fb")).to_contain_text("exactly 100 times")
        page.locator(".slide").nth(1).screenshot(path=str(shots / f"week14-phone-{name}-l37-rods.png"))

        # L38: type the diameter on the phone keyboard and tap Check.
        page.goto(base + SLIDES + L38)
        q = ref.prop(problem("week14-l38-prop", seed=4321))
        piece = page.locator('[data-piece="week14-l38-prop"]')
        piece.scroll_into_view_if_needed()
        page.fill("#week14-l38-prop-d", num(q["mistakes"]["noFactor"]))
        piece.get_by_role("button", name="Check").tap()
        expect(piece.locator(".fb")).to_contain_text("factor of safety is left out")
        page.fill("#week14-l38-prop-d", num(q["d"]))
        piece.get_by_role("button", name="Check").tap()
        expect(piece.locator(".fb")).to_contain_text(f"Right: d = {q['d']:.2f} mm")
        page.locator(".slide").nth(6).screenshot(path=str(shots / f"week14-phone-{name}-l38-prop.png"))
        # The progress panel opens from the button after the last slide.
        end = page.locator(".deck-end button")
        end.scroll_into_view_if_needed()
        end.tap()
        expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 1 of 1")
        page.keyboard.press("Escape")
        assert not errors, errors
        ctx.close()


def no_scripts(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, java_script_enabled=False)
    page = ctx.new_page()
    for deck, n, piece in ((L36, 15, "week14-l36-scaffold"), (L37, 14, "week14-l37-rods"), (L38, 14, "week14-l38-prop")):
        page.goto(base + SLIDES + deck)
        slides = page.locator(".slide")
        assert slides.count() == n, (deck, slides.count())
        for k in range(n):
            assert slides.nth(k).is_visible(), f"{deck}: slide {k + 1} hidden with scripts off"
        p = page.locator(f'[data-piece="{piece}"]')
        p.scroll_into_view_if_needed()
        assert p.locator(".piece-static").first.is_visible(), f"{deck}: the fallback shows"
        assert p.locator(".frag.a").first.is_visible(), f"{deck}: the answer shows"
        for slot in p.locator(".live-only").all():
            assert not slot.is_visible(), f"{deck}: live-only parts stay hidden"
        if p.locator(".piece-hook").count():
            assert p.locator(".piece-hook").first.is_visible(), f"{deck}: the figure shows"
        p.screenshot(path=str(shots / f"week14-noscript-{deck[:3]}.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/tmp/week14-shots")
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
