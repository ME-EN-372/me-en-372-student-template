"""Drive the Week 12 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week12_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: each L33 piece answered, with the
   numbers on screen compared with week12_pieces_ref.py for the student's
   problem; the deck's own aluminum-plate slider still works;
2. a phone (390 x 844, touch) in portrait and landscape: page view, the
   pieces answered by tapping;
3. scripts off: every slide reads as one page, answers and fallbacks shown;
4. offline: no request leaves the local server.

Screenshots go to --shots (default /tmp/week12-shots). Exits non-zero on the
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

import week12_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
DECK = "weeks/week-12/slides/l33-joint-stiffness-pre-class.html"
DECK34 = "weeks/week-12/slides/l34-bolt-fatigue-patterns-pre-class.html"
SLIDES34, ROTOR, TRY34 = 18, 11, 10
SEED = 1234
KEY = "me-en-372-open-course"
SLIDES = 19
SHARE, PROOF, ALU = 9, 10, 11          # slide numbers as the deck shows them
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


def touch_drag(page, x0: float, x1: float, y: float, steps: int = 12):
    """Drag one finger from x0 to x1 at height y, as real touch events."""
    cdp = page.context.new_cdp_session(page)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x0, "y": y}]})
    for i in range(1, steps + 1):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x0 + (x1 - x0) * i / steps, "y": y}]})
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    cdp.detach()


def num(x: float) -> str:
    return f"{x:.4g}"


def kn(x: float, d: int) -> str:
    return f"{x:.{d}f}".replace("-", "−")


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)
    url = base + DECK

    # Your own joint: a swapped-stiffness share, then the right share; F_m
    # typed with its sign; a missing-preload clamp, then the right clamp.
    page.goto(url + f"#{SHARE}")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator('[data-piece="week12-l33-share"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    p = problem("week12-l33-share")
    s = ref.share(p)
    head = piece.locator(".read").first.inner_text().replace("\u00a0", " ")
    for v in (f"Problem {p}:", f"kb = {s['kb']} kN/mm", f"km = {s['km']} kN/mm",
              f"Fi = {s['Fi']} kN", f"P = {s['P']} kN per bolt"):
        assert v in head, (v, head)
    assert piece.locator("#week12-l33-share-clamp").evaluate("e => e.closest('.locked') !== null"), "step 2 waits"
    tab_to(page, "e.id === 'week12-l33-share-bolt'")
    page.keyboard.type(num(s["mistakesShare"]["members"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("That is the members' share")
    page.fill("#week12-l33-share-bolt", num(s["mistakesShare"]["total"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("the bolt's whole tension")
    page.fill("#week12-l33-share-bolt", num(s["bolt"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text(f"Right: C = {s['C']:.4f}, so the bolt takes CP = {kn(s['bolt'], 2)} kN")
    expect(piece.locator("svg")).to_contain_text(f"takes {kn(s['bolt'], 2)} kN")
    assert page.evaluate("document.activeElement.id") == "week12-l33-share-clamp", "focus moves to step 2"
    page.keyboard.type(num(s["mistakesClamp"]["noFi"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text("That is what the members give up")
    page.fill("#week12-l33-share-clamp", num(s["Fm"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text(f"so {kn(s['clamp'], 2)} kN of clamp is left")
    expect(piece.locator(".fb").nth(1)).to_have_class(re.compile(r"\bok\b"))
    assert page.evaluate("location.hash") == f"#{SHARE}", "typing in a piece turned the slide"
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    expect(piece.locator(".read").last).to_contain_text(f"F_b = CP + F_i = {kn(s['Fb'], 2)} kN".replace("F_b", "Fb").replace("F_i", "Fi"))
    page.screenshot(path=str(shots / "w12-desktop-l33-share.png"))
    # Another joint draws the next problem number.
    tab_to(page, "e.textContent === 'Another joint'")
    page.keyboard.press("Enter")
    expect(piece).to_contain_text(f"Problem {problem('week12-l33-share', rnd=1)}:")

    # Separation or the proof load: the slider waits for a prediction.
    page.goto(url + f"#{PROOF}")
    piece = page.locator('[data-piece="week12-l33-proof"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.locator("#week12-l33-proof-p").is_disabled(), "the load waits for a prediction"
    expect(piece.locator("svg")).not_to_contain_text("faces part")
    tab_to(page, "e.name === 'week12-l33-proof-pred'")
    page.keyboard.press("ArrowRight")                     # the faces part -> the proof load
    page.keyboard.press("ArrowLeft")                      # back: the faces part
    expect(piece.locator("label.picked")).to_have_text("The faces part")
    tab_to(page, "e.id === 'week12-l33-proof-p'")
    j = ref.joint(15, 24)
    expect(piece.locator(".read").last).to_contain_text(f"Fb = {j['Fb']:.1f} kN, and the members keep {-j['Fm']:.1f} kN of clamp")
    for _ in range(40):
        page.keyboard.press("ArrowRight")                 # 24 -> 64 kN: the faces still touch
    assert page.evaluate("location.hash") == f"#{PROOF}", "arrow keys in a piece turned the slide"
    expect(piece.locator(".fb")).not_to_contain_text("As you predicted")
    page.keyboard.press("ArrowRight")                     # 65 kN: past P_0
    j = ref.joint(15, 65)
    expect(piece.locator(".fb")).to_contain_text("As you predicted, the faces part first, at 64.7 kN")
    expect(piece.locator(".read").last).to_contain_text(f"The faces parted first, at P0 = {j['P0']:.1f} kN.")
    expect(piece.locator("svg")).to_contain_text(f"faces part, {j['P0']:.1f}")
    page.screenshot(path=str(shots / "w12-desktop-l33-proof.png"))
    tab_to(page, "e.id === 'week12-l33-proof-fi'")
    for _ in range(3):
        page.keyboard.press("ArrowRight")                 # 0.75 -> 0.90
    j = ref.joint(18, 65)
    assert j["first"] == "proof"
    expect(piece.locator(".read").last).to_contain_text(f"The bolt reached its proof load first, at P = {j['Pproof']:.1f} kN")
    expect(piece.locator(".fb")).to_contain_text(f"(1 − C)Fp = {j['switchFi']:.1f} kN the proof load comes first")
    page.screenshot(path=str(shots / "w12-desktop-l33-proof-high-preload.png"))

    # The deck's own slider (aluminum plates) still works on the shared engine.
    page.goto(url + f"#{ALU}")
    tab_to(page, "e.id === 'l33-E'")
    for _ in range(3):
        page.keyboard.press("ArrowLeft")
    assert page.evaluate("location.hash") == f"#{ALU}", "the aluminum slider turned the slide"
    expect(page.locator("#l33-E-out")).to_have_text("204 GPa")
    page.fill("#l33-E", "71")
    expect(page.locator("#l33-C")).to_contain_text("0.404")

    # The brake rotor (L34): the opposite bolt first, then the right one, then
    # move the caliper half way to the next bolt, keyboard only.
    page.goto(base + DECK34 + f"#{ROTOR}")
    piece = page.locator('[data-piece="week12-l34-rotor"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.locator("#week12-l34-rotor-cal").is_disabled(), "the caliper waits for a check"
    tab_to(page, "e.name === 'week12-l34-rotor-pick'")          # bolt 1
    for _ in range(4):
        page.keyboard.press("ArrowRight")                        # bolt 5, opposite the caliper
    tab_to(page, "e.textContent === 'Check'")
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text("Opposite the caliper")
    expect(piece.locator("svg")).not_to_contain_text("4.0")
    for _ in range(6):                                           # back to the bolt choices
        page.keyboard.press("Shift+Tab")
        if page.evaluate("document.activeElement.name") == "week12-l34-rotor-pick":
            break
    assert page.evaluate("document.activeElement.value") == "5", "Shift+Tab returns to the chosen bolt"
    for _ in range(3):
        page.keyboard.press("ArrowLeft")                         # bolt 2
    tab_to(page, "e.textContent === 'Check'")
    page.keyboard.press("Enter")
    r0 = ref.rotor(30)
    expect(piece.locator(".fb")).to_contain_text("Right. The pad force is the same force at the center plus a couple")
    expect(piece.locator("svg")).to_contain_text(f"{r0['max']:.1f}")
    expect(piece.locator(".read").last).to_contain_text(f"Largest: {r0['max']:.1f}, on bolt 2; smallest: 2.0.")
    assert page.evaluate("location.hash") == f"#{ROTOR}", "keys in the rotor piece turned the slide"
    page.screenshot(path=str(shots / "w12-desktop-l34-rotor.png"))
    tab_to(page, "e.id === 'week12-l34-rotor-cal'")
    page.keyboard.press("ArrowLeft")
    page.keyboard.press("ArrowLeft")                             # 30 -> 0 degrees: between bolts 2 and 3
    r1 = ref.rotor(0)
    assert r1["hardest"] == [2, 3]
    expect(piece.locator(".read").last).to_contain_text(f"Largest: {r1['max']:.1f}, on bolts 2 and 3, a pair")
    page.screenshot(path=str(shots / "w12-desktop-l34-rotor-pair.png"))
    # L34's own slider (preload and C) still works on the shared engine.
    page.goto(base + DECK34 + f"#{TRY34}")
    tab_to(page, "e.id === 'l34-fi'")
    page.keyboard.press("ArrowRight")
    assert page.evaluate("location.hash") == f"#{TRY34}", "the preload slider turned the slide"
    expect(page.locator("#l34-fi-out")).to_have_text("0.80")
    page.goto(base + DECK34)
    page.keyboard.press("p")
    expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 1 of 1")
    page.keyboard.press("Escape")

    # Progress: both pieces saved as done.
    page.goto(url)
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
        assert page.locator(".slide").nth(SLIDES - 1).is_visible(), "page view shows every slide"
        # Your own joint, typed on the phone keyboard and checked by tapping.
        s = ref.share(problem("week12-l33-share", seed=4321))
        share = page.locator('[data-piece="week12-l33-share"]')
        share.scroll_into_view_if_needed()
        page.fill("#week12-l33-share-bolt", num(s["mistakesShare"]["whole"]))
        share.get_by_role("button", name="Check").first.tap()
        expect(share.locator(".fb").nth(0)).to_contain_text("That is the whole load")
        page.fill("#week12-l33-share-bolt", num(s["bolt"]))
        share.get_by_role("button", name="Check").first.tap()
        expect(share.locator(".fb").nth(0)).to_contain_text("Right")
        page.fill("#week12-l33-share-clamp", num(s["clamp"]))
        share.get_by_role("button", name="Check").nth(1).tap()
        expect(share.locator(".fb").nth(1)).to_contain_text("Right")
        page.locator(".slide").nth(SHARE - 1).screenshot(path=str(shots / f"w12-phone-{name}-l33-share.png"))
        # Separation or proof: tap a prediction, then tap the far end of the load slider.
        proof = page.locator('[data-piece="week12-l33-proof"]')
        proof.scroll_into_view_if_needed()
        proof.locator("label", has_text="The bolt reaches its proof load").tap()
        slider = page.locator("#week12-l33-proof-p")
        slider.scroll_into_view_if_needed()
        box = slider.bounding_box()
        y = box["y"] + box["height"] / 2
        start = box["x"] + 8 + (box["width"] - 16) * int(slider.input_value()) / 90     # on the thumb
        touch_drag(page, start, box["x"] + box["width"] + 20, y)
        value = int(slider.input_value())
        assert value >= 85, f"dragging the thumb to the end of the slider set {value}"
        expect(proof.locator(".fb")).to_contain_text("Not the proof load: the faces part first, at 64.7 kN")
        page.locator(".slide").nth(PROOF - 1).screenshot(path=str(shots / f"w12-phone-{name}-l33-proof.png"))
        # The brake rotor: tap bolt 2 on the drawing, then Check.
        page.goto(base + DECK34)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        rotor = page.locator('[data-piece="week12-l34-rotor"]')
        svg = rotor.locator("svg")
        svg.scroll_into_view_if_needed()
        box = svg.bounding_box()
        sc = min(box["width"] / 420, box["height"] / 400)
        ox, oy = box["x"] + (box["width"] - 420 * sc) / 2, box["y"] + (box["height"] - 400 * sc) / 2
        bx, by = 210 + 52 * 0.8660254, 200 - 52 * 0.5                 # bolt 2, at 30 degrees, in drawing units
        page.touchscreen.tap(ox + bx * sc, oy + by * sc)
        expect(rotor.locator("label.picked")).to_have_text("2")
        rotor.get_by_role("button", name="Check").tap()
        expect(rotor.locator(".fb")).to_contain_text("Right.")
        page.locator(".slide").nth(ROTOR - 1).screenshot(path=str(shots / f"w12-phone-{name}-l34-rotor.png"))
        # Nothing on the piece slides is wider than the phone.
        wide = page.evaluate("""() => [...document.querySelectorAll('.piece *')].filter(e => {
            const r = e.getBoundingClientRect(); return r.width > 0 && r.right > innerWidth + 1; }).length""")
        assert wide == 0, f"{wide} piece elements stick out past the screen in {name}"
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
    for n in (SHARE, PROOF):
        slide = slides.nth(n - 1)
        assert slide.locator(".piece-static").is_visible(), f"slide {n}: fallback hidden"
        assert slide.locator(".frag.a").is_visible(), f"slide {n}: answer hidden"
        assert slide.locator(".live-only").first.is_hidden(), f"slide {n}: live part shown without scripts"
    slides.nth(PROOF - 1).scroll_into_view_if_needed()
    page.screenshot(path=str(shots / "w12-noscript-l33.png"))
    page.goto(base + DECK34)
    slides = page.locator(".slide")
    assert slides.count() == SLIDES34, slides.count()
    for k in range(SLIDES34):
        assert slides.nth(k).is_visible(), f"L34 slide {k + 1} hidden with scripts off"
    slide = slides.nth(ROTOR - 1)
    assert slide.locator(".piece-static img").is_visible(), "L34 rotor: the photo shows without scripts"
    assert slide.locator(".frag.a").is_visible(), "L34 rotor: the answer shows without scripts"
    assert slide.locator(".live-only").first.is_hidden(), "L34 rotor: live part shown without scripts"
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/tmp/week12-shots")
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
