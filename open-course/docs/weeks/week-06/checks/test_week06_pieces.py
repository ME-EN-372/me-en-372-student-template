"""Drive the Week 6 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week06_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: the L15 thrust piece answered with two
   wrong answers that get their own hints and then the right ones, its
   numbers compared with week06_pieces_ref.py for the student's problem; the
   L16 ranking piece ranked wrong by the largest stress, then right on the
   next problem; the L16 ball piece predicted and explored; L16's ratio
   slider (slide 7), which the deck kept from before, still working;
   progress kept over a reload;
2. a phone (390 x 844, touch) in portrait and landscape: page view, all three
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
THRUST_SLIDE, RATIO_SLIDE, RANK_SLIDE, BALL_SLIDE = 12, 7, 8, 16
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


def key_to(page, test: str):
    """Like tab_to, but stays put if the focused element already satisfies `test`."""
    if not page.evaluate(f"(() => {{ const e = document.activeElement; return !!(e && ({test})); }})()"):
        tab_to(page, test)


def rank_keys(page, ranks: dict[int, int]):
    """Give panel i (0, 1, 2) the rank ranks[i] with the keyboard, panels in page order."""
    for i in sorted(ranks):
        key_to(page, f"e.parentElement && e.parentElement.getAttribute('aria-label') === 'Rank of element {'ABC'[i]}'"
                     f" && e.textContent === '{ranks[i]}'")
        page.keyboard.press("Enter")


def ranks_for(order: list[int]) -> dict[int, int]:
    """order lists the panels from closest to yielding to farthest; return each panel's rank."""
    return {panel: k + 1 for k, panel in enumerate(order)}


def num(x: float) -> str:
    return f"{x:.4g}"


def retype(page, value: str):
    """Replace the focused field's text, keyboard only, and submit it."""
    page.keyboard.press("Control+A")
    page.keyboard.type(value)
    page.keyboard.press("Enter")


def fmt1(x: float) -> str:
    return f"{x:.1f}".replace("-", "−")


def fmt0(x: float) -> str:
    return f"{x:.0f}".replace("-", "−")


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

    # Ranking (L16): first ranked by the largest stress on each element, which
    # the generator guarantees is wrong, then the next problem ranked right.
    page.goto(base + L16 + f"#{RANK_SLIDE}")
    piece = page.locator('[data-piece="week06-l16-rank"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    p = problem("week06-l16-rank")
    R = ref.rank(p)
    expect(piece.locator(".read").first).to_contain_text(f"Problem {p}:")
    for i, q in enumerate(R["states"]):
        want = f"{'ABC'[i]}: σx = {fmt0(q[0])}, σy = {fmt0(q[1])}, τxy = {fmt0(q[2])} MPa"
        expect(piece.locator(".read").nth(i + 1)).to_have_text(want)
    check = piece.get_by_role("button", name="Check my order")
    assert check.is_disabled(), "Check waits for three different ranks"
    rank_keys(page, ranks_for(R["bigOrder"]))
    key_to(page, "e.textContent === 'Check my order'")
    page.keyboard.press("Enter")
    fb = piece.locator(".slot[data-slot=controls] .fb")
    expect(fb).to_contain_text("That ranks them by the largest stress")
    for i in range(3):
        place = R["order"].index(i)
        expect(piece.locator(".fb").nth(i)).to_contain_text(
            f"σ′ = {R['vm'][i]:.1f} MPa: " + ("closest to yielding", "between", "farthest")[place])
    assert all(b.is_disabled() for b in piece.locator("[aria-label^='Rank of element'] button").all()), \
        "ranks lock once checked"
    assert page.evaluate("location.hash") == f"#{RANK_SLIDE}", "keys in the ranking piece turned the slide"
    page.screenshot(path=str(shots / "week06-desktop-l16-rank.png"))
    assert page.evaluate("document.activeElement.textContent") == "Another three", "focus moves on after Check"
    page.keyboard.press("Enter")
    R2 = ref.rank(problem("week06-l16-rank", rnd=1))
    expect(piece.locator(".read").first).to_contain_text(f"Problem {R2['problem']}:")
    rank_keys(page, ranks_for(R2["order"]))
    key_to(page, "e.textContent === 'Check my order'")
    page.keyboard.press("Enter")
    expect(fb).to_contain_text("Right.")
    expect(piece).to_contain_text("Right on the first try: 1 of 2.")
    expect(piece.locator(".badge")).to_be_visible()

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
    expect(piece.locator("p.read").first).to_contain_text(f"water pressure p = {deep['p']:.1f} MPa")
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
    expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 2 of 2")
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

        # Ranking: tap the right ranks, then Check.
        page.goto(base + L16)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        R = ref.rank(problem("week06-l16-rank", seed=4321))
        piece = page.locator('[data-piece="week06-l16-rank"]')
        piece.scroll_into_view_if_needed()
        for i, k in ranks_for(R["order"]).items():
            piece.get_by_role("group", name=f"Rank of element {'ABC'[i]}").get_by_role("button", name=str(k), exact=True).tap()
        piece.get_by_role("button", name="Check my order").tap()
        expect(piece.locator(".slot[data-slot=controls] .fb")).to_contain_text("Right.")
        page.locator(".slide").nth(RANK_SLIDE - 1).screenshot(path=str(shots / f"week06-phone-{name}-l16-rank.png"))

        # Ball: tap a prediction, then tap the ends of the sliders.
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
    for deck, n, piece_slides in ((L15, 21, (THRUST_SLIDE,)), (L16, 20, (RANK_SLIDE, BALL_SLIDE))):
        page.goto(base + deck)
        slides = page.locator(".slide")
        assert slides.count() == n, slides.count()
        for k in range(n):
            assert slides.nth(k).is_visible(), f"{deck}: slide {k + 1} hidden with scripts off"
        for piece_slide in piece_slides:
            sl = slides.nth(piece_slide - 1)
            static = sl.locator(".piece-static")
            static.scroll_into_view_if_needed()
            assert static.is_visible() and sl.locator(".frag.a").first.is_visible(), \
                "fallback and answer show with scripts off"
            assert not sl.locator(".live-only").first.is_visible(), "live parts stay hidden with scripts off"
            sl.screenshot(path=str(shots / f"week06-noscript-{deck.split('/')[-1][:3]}-slide{piece_slide}.png"))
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
