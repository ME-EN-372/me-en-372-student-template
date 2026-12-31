"""Drive the Week 5 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week05_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: the L11 boom piece and both L12 pieces
   answered, with the numbers on screen compared with week05_pieces_ref.py,
   then reloads that resume at the last slide with the pieces counted done;
2. a phone (390 x 844, touch) in portrait and landscape: page view, all three
   pieces answered by tapping and dragging;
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

import week05_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
DECK = "weeks/week-05/slides/l12-worked-deflection-pre-class.html"
D11 = "weeks/week-05/slides/l11-deflection-pre-class.html"
SEED = 1234
KEY = "me-en-372-open-course"
N_SLIDES = 16
N11 = 18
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


def tab_to(page, test: str, limit: int = 40):
    """Press Tab until document.activeElement satisfies the JS predicate `test`."""
    for _ in range(limit):
        page.keyboard.press("Tab")
        if page.evaluate(f"(() => {{ const e = document.activeElement; return !!(e && ({test})); }})()"):
            return
    raise AssertionError(f"Tab never reached an element where {test}")


def touch_drag(page, cdp, sel: str, frac: float):
    """Drag a range input's thumb with one finger to frac of its track."""
    el = page.locator(sel)
    el.scroll_into_view_if_needed()
    box = el.bounding_box()
    lo, hi, v = float(el.get_attribute("min")), float(el.get_attribute("max")), float(el.input_value())
    y = box["y"] + box["height"] / 2
    x0 = box["x"] + 8 + (v - lo) / (hi - lo) * (box["width"] - 16)
    x1 = box["x"] + 8 + frac * (box["width"] - 16)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x0, "y": y}]})
    for k in range(1, 11):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x0 + (x1 - x0) * k / 10, "y": y}]})
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})


def retype(page, text: str):
    """Replace the focused input's text from the keyboard: select all, then type."""
    page.keyboard.press("Control+A")
    page.keyboard.type(text)


def num(x: float) -> str:
    return f"{x:.4g}"


def mm(x: float, d: int = 3) -> str:
    return f"{x:.{d}f}"


def boom_text(l: int) -> str:
    o = ref.boom(l)
    return (f"Reach {l / 1000:.1f} m: the tip force gives {-o['y1']:.2f} mm and the own weight {-o['y2']:.2f} mm, "
            f"{-o['y']:.2f} mm in all, against l/250 = {o['limit']:.1f} mm")


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)

    # L11 boom: the slider waits for an answer; choose "fails", then reach
    # out to 3.6 m, keyboard only.
    page.goto(base + D11 + "#16")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    piece = page.locator('[data-piece="week05-l11-boom"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.locator("#week05-l11-boom-l").is_disabled(), "the slider should wait for an answer"
    expect(piece.locator(".read")).to_contain_text(boom_text(3000) + ": inside, with 2.30 mm to spare.")
    expect(piece.locator(".fb")).to_contain_text("Choose an answer to unlock the slider.")
    tab_to(page, "e.name === 'week05-l11-boom-pred'")
    page.keyboard.press("ArrowRight")                              # passes -> fails
    expect(piece.locator(".fb")).to_contain_text("Now slide the reach to 3.6 m.")
    tab_to(page, "e.id === 'week05-l11-boom-l'")
    for _ in range(6):
        page.keyboard.press("ArrowRight")                          # 3.0 -> 3.6 m
    o = ref.boom(3600)
    expect(piece.locator(".read")).to_contain_text(boom_text(3600) + f": past it by {-o['y'] - o['limit']:.2f} mm.")
    expect(piece.locator(".fb")).to_contain_text("As you predicted: at 3.6 m the tip moves 17.15 mm")
    expect(piece.locator(".fb")).to_have_class(re.compile(r"\bok\b"))
    assert page.evaluate("location.hash") == "#16", "arrow keys in a piece turned the slide"
    page.screenshot(path=str(shots / "week05-desktop-l11-boom.png"))
    page.goto(base + D11)
    expect(page.locator(".deck-toast")).to_contain_text("Picked up at slide 16")
    page.keyboard.press("p")
    expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 1 of 1")
    page.keyboard.press("Escape")
    url = base + DECK

    # Overhang: the sliders wait for an answer; choose "shorten", then move
    # bearing A out 50 mm and shorten the overhang 50 mm, keyboard only.
    page.goto(url + "#2")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator('[data-piece="week05-l12-overhang"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.locator("#week05-l12-overhang-l").is_disabled(), "the sliders should wait for an answer"
    base_state = ref.overhang(200, 120)
    expect(piece.locator(".read")).to_contain_text(f"The impeller moves {mm(-base_state['yC'])} mm, 45 percent")
    tab_to(page, "e.name === 'week05-l12-overhang-pred'")
    page.keyboard.press("ArrowRight")                              # spread -> shorten
    tab_to(page, "e.id === 'week05-l12-overhang-l'")
    for _ in range(5):
        page.keyboard.press("ArrowRight")                          # 200 -> 250 mm
    o = ref.overhang(250, 120)
    expect(piece.locator(".read")).to_contain_text(f"The impeller moves {mm(-o['yC'])} mm")
    expect(piece.locator(".fb")).to_contain_text("Now shorten the overhang")
    tab_to(page, "e.id === 'week05-l12-overhang-a'")
    for _ in range(5):
        page.keyboard.press("ArrowLeft")                           # 120 -> 70 mm
    o = ref.overhang(250, 70)
    expect(piece.locator(".read")).to_contain_text(f"The impeller moves {mm(-o['yC'])} mm")
    expect(piece.locator(".fb")).to_contain_text("As you predicted: shortening the overhang helps")
    assert page.evaluate("location.hash") == "#2", "arrow keys in a piece turned the slide"
    page.screenshot(path=str(shots / "week05-desktop-l12-overhang.png"))
    # Past the clearance, the readout says the impeller rubs.
    for _ in range(13):
        page.keyboard.press("ArrowRight")                          # 70 -> 200 mm
    tab_to(page, "e.id === 'week05-l12-overhang-l'")
    page.keyboard.press("End")                                     # 400 mm
    assert ref.overhang(400, 200)["share"] > 1
    expect(piece.locator(".read")).to_contain_text("so it rubs the wear ring")

    # Your own acrylic beam: wrong I, right I, wrong reading, right reading,
    # then the bench reading judged, keyboard only.
    page.goto(url + "#14")
    p = problem("week05-l12-gauge")
    g = ref.gauge(p)
    piece = page.locator('[data-piece="week05-l12-gauge"]')
    head = piece.locator(".read").first.inner_text()
    for v in (f"Problem {p}:", f"{g['b']} mm wide", f"{g['h']} mm deep", f"{g['l']} mm apart", f"carries {g['F']} N"):
        assert v in head, (v, head)
    step3 = piece.locator(".piece-step").nth(1)
    expect(step3).to_be_hidden()
    assert page.locator("#week05-l12-gauge-y").is_disabled(), "the reading waits for I"
    tab_to(page, "e.id === 'week05-l12-gauge-i'")
    page.keyboard.type(num(g["mistakesI"]["swap"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("b and h are swapped")
    retype(page, num(g["mistakesI"]["modulus"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("section modulus")
    retype(page, num(g["I"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("Right: I =")
    expect(step3).to_be_hidden()
    page.keyboard.type(num(g["mistakesY"]["cantilever"]))       # the focus moved to the reading
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text("cantilever's coefficient")
    retype(page, num(g["mistakesY"]["meters"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text("span went in meters")
    retype(page, num(g["y"] / 1000))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text("Off by a factor of 1000")
    retype(page, num(g["y"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text(f"Right: the gauge should read {g['y']:.2f} mm")
    expect(step3).to_be_visible()
    expect(step3).to_contain_text(f"the gauge reads {g['reading']:.2f} mm")
    tab_to(page, "e.name === 'week05-l12-gauge-v'")
    page.keyboard.press("Space" if g["inside"] else "ArrowRight")
    expect(piece.locator(".fb").nth(2)).to_have_class(re.compile(r"\bok\b"))
    expect(piece.locator(".fb").nth(2)).to_contain_text(f"between {g['lo']:.2f} and {g['hi']:.2f} mm")
    assert page.evaluate("location.hash") == "#14", "keys in a piece turned the slide"
    page.screenshot(path=str(shots / "week05-desktop-l12-gauge.png"))
    # The worked solution, then another beam with new numbers.
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    expect(piece.locator("p.read").last).to_contain_text(f"= {g['y']:.2f} mm, with E = 3.2 GPa")
    tab_to(page, "e.textContent === 'Another beam'")
    page.keyboard.press("Enter")
    p2 = problem("week05-l12-gauge", rnd=1)
    expect(piece).to_contain_text(f"Problem {p2}:")
    expect(piece.locator(".piece-step").nth(1)).to_be_hidden()

    # Progress: a reload resumes here, and both pieces count as done.
    page.goto(url)
    expect(page.locator(".deck-toast")).to_contain_text("Picked up at slide 14")
    page.keyboard.press("p")
    panel = page.locator("#progress-panel")
    expect(panel).to_contain_text("Interactive pieces done here: 2 of 2")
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
        assert page.locator(".slide").nth(N_SLIDES - 1).is_visible(), "page view shows every slide"
        # Overhang, by tapping: the answer, then each slider's track.
        ov = page.locator('[data-piece="week05-l12-overhang"]')
        ov.scroll_into_view_if_needed()
        ov.locator("label", has_text="Shorten the overhang").tap()
        cdp = ctx.new_cdp_session(page)
        touch_drag(page, cdp, "#week05-l12-overhang-l", 0.9)            # a finger drags each thumb
        touch_drag(page, cdp, "#week05-l12-overhang-a", 0.1)
        l = int(page.locator("#week05-l12-overhang-l").input_value())
        a = int(page.locator("#week05-l12-overhang-a").input_value())
        assert l > 200 and a < 120, (l, a)
        expect(ov.locator(".read")).to_contain_text(f"The impeller moves {mm(-ref.overhang(l, a)['yC'])} mm")
        expect(ov.locator(".fb")).to_contain_text("As you predicted")
        page.locator(".slide").nth(1).screenshot(path=str(shots / f"week05-phone-{name}-overhang.png"))
        # Acrylic beam: typed on the phone keyboard, checked and judged by taps.
        g = ref.gauge(problem("week05-l12-gauge", seed=4321))
        ga = page.locator('[data-piece="week05-l12-gauge"]')
        ga.scroll_into_view_if_needed()
        page.fill("#week05-l12-gauge-i", num(g["I"]))
        ga.get_by_role("button", name="Check").nth(0).tap()
        expect(ga.locator(".fb").nth(0)).to_contain_text("Right")
        page.fill("#week05-l12-gauge-y", num(g["y"]))
        ga.get_by_role("button", name="Check").nth(1).tap()
        expect(ga.locator(".fb").nth(1)).to_contain_text("Right")
        ga.locator("label", has_text="Inside the range" if g["inside"] else "Outside it").tap()
        expect(ga.locator(".fb").nth(2)).to_have_class(re.compile(r"\bok\b"))
        page.locator(".slide").nth(13).screenshot(path=str(shots / f"week05-phone-{name}-gauge.png"))
        # L11 boom: the answer by a tap, then a finger drags the reach out.
        page.goto(base + D11)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        assert page.locator(".slide").nth(N11 - 1).is_visible(), "page view shows every slide"
        bm = page.locator('[data-piece="week05-l11-boom"]')
        bm.scroll_into_view_if_needed()
        wrong = name == "landscape"                                  # one wrong answer, one right
        bm.locator("label", has_text="Yes, it still passes" if wrong else "No, it fails").tap()
        cdp = ctx.new_cdp_session(page)
        touch_drag(page, cdp, "#week05-l11-boom-l", 0.9)
        l = int(page.locator("#week05-l11-boom-l").input_value())
        assert l >= 3600, l
        expect(bm.locator(".read")).to_contain_text(boom_text(l))
        expect(bm.locator(".fb")).to_contain_text(("Not as you predicted" if wrong else "As you predicted") +
                                                  ": at 3.6 m the tip moves 17.15 mm")
        expect(bm.locator(".fb")).to_have_class(re.compile(r"\bno\b" if wrong else r"\bok\b"))
        page.locator(".slide").nth(15).screenshot(path=str(shots / f"week05-phone-{name}-boom.png"))
        page.goto(base + DECK)
        # A question slide's answer waits for its button.
        q = page.locator(".slide").nth(1)
        answer = q.locator(".frag.a").first
        expect(answer).to_be_hidden()
        q.locator(".step-btn").tap()
        expect(answer).to_be_visible()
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
    for piece in ("week05-l12-overhang", "week05-l12-gauge"):
        el = page.locator(f'[data-piece="{piece}"]')
        assert el.locator(".piece-static").is_visible(), piece
        assert el.locator(".frag.a").is_visible(), piece
        assert not el.locator(".live-only").first.is_visible(), piece
    page.locator('[data-piece="week05-l12-gauge"] .piece-static').scroll_into_view_if_needed()
    page.screenshot(path=str(shots / "week05-noscript-l12.png"))
    page.goto(base + D11)
    slides = page.locator(".slide")
    assert slides.count() == N11, slides.count()
    for k in range(N11):
        assert slides.nth(k).is_visible(), f"L11 slide {k + 1} hidden with scripts off"
    el = page.locator('[data-piece="week05-l11-boom"]')
    assert el.locator(".piece-static").is_visible()
    assert el.locator(".frag.a").is_visible()
    assert not el.locator(".live-only").first.is_visible()
    el.locator(".piece-static").scroll_into_view_if_needed()
    page.screenshot(path=str(shots / "week05-noscript-l11.png"))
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
