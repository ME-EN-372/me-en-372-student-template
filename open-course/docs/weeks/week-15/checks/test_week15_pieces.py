"""Drive the Week 15 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week15_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: the mesh study (slide 2) and the hand
   check (slide 10) answered, with the numbers on screen compared with
   week15_pieces_ref.py; a reload keeps both, and the progress panel counts
   them;
2. a phone (390 x 844, touch) in portrait and landscape: page view, both
   pieces answered by tapping;
3. scripts off: every slide reads as one page, answers and fallbacks shown;
4. offline: no request leaves the local server.

Screenshots go to --shots (default /tmp/week15-shots). Exits non-zero on the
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

import week15_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
DECK = "weeks/week-15/slides/l39-fea-credibility-pre-class.html"
SEED = 1234
KEY = "me-en-372-open-course"
N_SLIDES = 15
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
    """Four significant figures, never in exponent form."""
    return f"{x:.4g}" if abs(x) < 1000 else f"{x:.0f}"


def pct_text(d: float, dec: int) -> str:
    return "under 0.01 %" if d < 0.01 else f"{d:.{dec}f} %"


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)

    # Mesh study: choose 689, refine to the finest mesh, keyboard only.
    page.goto(base + DECK + "#2")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator('[data-piece="week15-l39-mesh"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    slider = page.locator("#week15-l39-mesh-m")
    assert slider.is_disabled(), "the mesh slider should wait for a decision"
    expect(piece.locator(".fb")).to_contain_text("Choose an answer to unlock the mesh study")
    tab_to(page, "e.name === 'week15-l39-mesh-pred'")
    page.keyboard.press("ArrowRight")                      # 217 -> 689
    expect(piece.locator("input[value='689']")).to_be_checked()
    tab_to(page, "e.id === 'week15-l39-mesh-m'")
    page.keyboard.press("End")                             # mesh 6, 0.125 mm
    assert page.evaluate("location.hash") == "#2", "keys in a piece turned the slide"
    last = ref.mesh_step(5)
    table = piece.locator("table.meshread")
    for t in (f"{last['corner']:.0f} MPa", f"{last['hole']:.1f} MPa", f"{last['tip']:.4f} mm",
              pct_text(last["dCorner"], 1), pct_text(last["dHole"], 2), pct_text(last["dTip"], 2)):
        expect(table).to_contain_text(t)
    expect(piece.locator(".fb")).to_contain_text("You chose 689 MPa.")
    expect(piece.locator(".fb")).to_contain_text("324.8 MPa")
    expect(piece.locator(".fb")).to_have_class(re.compile(r"\bno\b"))
    expect(piece.locator("output")).to_have_text("6 of 6, 0.125 mm")
    expect(piece.locator("svg")).to_contain_text("942 MPa")
    page.screenshot(path=str(shots / "week15-desktop-l39-mesh.png"))
    page.keyboard.press("Home")                            # back to mesh 1
    first = ref.mesh_step(0)
    expect(table).to_contain_text(f"{first['corner']:.0f} MPa")
    expect(table).to_contain_text("first mesh")
    page.keyboard.press("ArrowRight")
    page.keyboard.press("ArrowRight")                      # mesh 3: the hole and the tip pass the rule
    third = ref.mesh_step(2)
    expect(table).to_contain_text(pct_text(third["dHole"], 2))
    expect(table.locator("td.ok")).to_have_count(2)
    page.keyboard.press("End")

    # Hand check: a mistake gets its own hint, then the right answer, keyboard only.
    page.goto(base + DECK + "#10")
    p = problem("week15-l39-handcheck")
    h = ref.handcheck(p)
    piece = page.locator('[data-piece="week15-l39-handcheck"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    head = piece.locator(".read").first.inner_text()
    for v in (f"Problem {p}:", f"b = {h['b']} mm", f"h = {h['h']} mm", f"L = {h['L']} mm", f"x = {h['x']} mm"):
        assert v in head, (v, head)
    tab_to(page, "e.id === 'week15-l39-handcheck-s'")
    fb = piece.locator(".fb")
    for kind, words in (("full", "That uses the whole arm"), ("fromWall", "That uses the distance from the wall"),
                        ("swapI", "Check I."), ("cDepth", "Check c")):
        page.keyboard.press("Control+A")
        page.keyboard.type(num(h["mistakes"][kind]))
        page.keyboard.press("Enter")
        expect(fb).to_contain_text(words)
    page.keyboard.press("Control+A")
    page.keyboard.type(num(h["sigma"] * 1000))
    page.keyboard.press("Enter")
    expect(fb).to_contain_text("Off by a factor of 1000")
    page.keyboard.press("Control+A")
    page.keyboard.type(num(h["sigma"]))
    page.keyboard.press("Enter")
    expect(fb).to_contain_text(f"Right: σ = {h['sigma']:.1f} MPa")
    expect(fb).to_have_class(re.compile(r"\bok\b"))
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    sol = piece.locator("div.read")
    expect(sol).to_be_visible()
    expect(sol).to_contain_text(f"= {h['sigma']:.1f} MPa")
    assert page.evaluate("location.hash") == "#10", "keys in a piece turned the slide"
    page.screenshot(path=str(shots / "week15-desktop-l39-handcheck.png"))

    # A reload keeps both pieces; the progress panel counts them.
    page.goto(base + DECK + "#2")
    piece = page.locator('[data-piece="week15-l39-mesh"]')
    expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
    expect(piece.locator("input[value='689']")).to_be_checked()
    expect(page.locator("#week15-l39-mesh-m")).to_have_value("5")
    page.keyboard.press("p")
    panel = page.locator("#progress-panel")
    expect(panel).to_contain_text("Interactive pieces done here: 2 of 2")
    page.keyboard.press("Escape")
    expect(panel).to_be_hidden()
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
        assert slides.nth(N_SLIDES - 1).is_visible(), "page view shows every slide"
        # The question slide's answer waits for its button.
        q = slides.nth(1)
        answer = q.locator(".frag.a").first
        expect(answer).to_be_hidden()
        # Mesh study, by tapping: a choice, then the far end of the slider's track.
        mesh = page.locator('[data-piece="week15-l39-mesh"]')
        mesh.scroll_into_view_if_needed()
        mesh.locator("label", has_text="neither").tap()
        slider = page.locator("#week15-l39-mesh-m")
        slider.scroll_into_view_if_needed()
        box = slider.bounding_box()
        page.touchscreen.tap(box["x"] + box["width"] - 2, box["y"] + box["height"] / 2)
        expect(slider).to_have_value("5")
        expect(mesh.locator(".fb")).to_contain_text("As you chose: neither.")
        expect(mesh.locator(".fb")).to_have_class(re.compile(r"\bok\b"))
        q.locator(".step-btn").tap()
        expect(answer).to_be_visible()
        slides.nth(1).screenshot(path=str(shots / f"week15-phone-{name}-l39-mesh.png"))
        # Hand check, typed on the phone keyboard and checked with a tap.
        h = ref.handcheck(problem("week15-l39-handcheck", seed=4321))
        hand = page.locator('[data-piece="week15-l39-handcheck"]')
        hand.scroll_into_view_if_needed()
        expect(hand).to_contain_text(f"x = {h['x']} mm from the wall")
        page.fill("#week15-l39-handcheck-s", num(h["mistakes"]["full"]))
        hand.get_by_role("button", name="Check").tap()
        expect(hand.locator(".fb")).to_contain_text("That uses the whole arm")
        page.fill("#week15-l39-handcheck-s", num(h["sigma"]))
        hand.get_by_role("button", name="Check").tap()
        expect(hand.locator(".fb")).to_contain_text("Right")
        hand.get_by_role("button", name="Another bracket").tap()
        h2 = ref.handcheck(problem("week15-l39-handcheck", seed=4321, rnd=1))
        expect(hand).to_contain_text(f"Problem {h2['problem']}:")
        hand.get_by_role("button", name="Show the worked solution").tap()
        expect(hand.locator("div.read")).to_contain_text(f"= {h2['sigma']:.1f} MPa")
        slides.nth(9).screenshot(path=str(shots / f"week15-phone-{name}-l39-handcheck.png"))
        assert not errors, errors
        ctx.close()


def no_scripts(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, java_script_enabled=False)
    page = ctx.new_page()
    page.goto(base + DECK)
    slides = page.locator(".slide")
    assert slides.count() == N_SLIDES, slides.count()
    for k in range(N_SLIDES):
        assert slides.nth(k).is_visible(), f"slide {k + 1} hidden with scripts off"
    for k in (1, 9):
        s = slides.nth(k)
        assert s.locator(".frag.a").first.is_visible(), f"slide {k + 1}: the answer shows with scripts off"
        assert s.locator(".piece-static").first.is_visible(), f"slide {k + 1}: the fallback shows"
        assert not s.locator(".live-only").first.is_visible(), f"slide {k + 1}: live parts stay hidden"
    assert slides.nth(1).locator("img.media").is_visible(), "the two contour plots show"
    slides.nth(1).screenshot(path=str(shots / "week15-noscript-l39-mesh.png"))
    slides.nth(9).screenshot(path=str(shots / "week15-noscript-l39-handcheck.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/tmp/week15-shots")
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
