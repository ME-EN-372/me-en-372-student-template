"""Drive the Week 4 interactive piece in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week04_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: the L9 deck's own slider (slide 11)
   still works, and the piece on slide 15 is answered from the pick to the
   verdict, with named mistakes getting their hints and every number on
   screen compared with week04_pieces_ref.py for the student's problem;
   then the worked solution and "Another shaft";
2. progress: a reload resumes at the last slide and counts the piece done;
3. a phone (390 x 844, touch) in portrait and landscape: page view, the
   piece answered by tapping, on a problem where the side governs;
4. scripts off: every slide reads as one page, answer and fallback shown;
5. offline: no request leaves the local server.

Screenshots go to --shots (default /tmp/week04-shots). Exits non-zero on the
first failure.
"""
from __future__ import annotations

import argparse
import decimal
import functools
import http.server
import re
import sys
import threading
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

import week04_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
DECK = "weeks/week-04/slides/l9-combined-loading-worked-pre-class.html"
SLIDES = 17
PIECE = "week04-l9-point"
SLIDE = 15
SEED, PHONE_SEED = 1234, 4321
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


def problem(seed: int, rnd: int = 0) -> int:
    return (seed + 1009 * hash_id(PIECE) + 7919 * rnd) % 10000


def offline(ctx, port: int):
    """Abort and record any request that would leave the local server."""
    def route(r):
        if r.request.url.startswith(f"http://127.0.0.1:{port}/") or r.request.url.startswith(("data:", "blob:")):
            r.continue_()
        else:
            external.append(r.request.url)
            r.abort()
    ctx.route("**/*", route)


def seed_store(page, base: str, seed: int):
    page.goto(base + "assets/deck/deck.css")
    page.evaluate("""([k, s]) => localStorage.setItem(k, JSON.stringify(
        {format: 'me-en-372-progress', version: 1, seed: s, created: '2026-12-31', decks: {}, pieces: {}, prefs: {}}))""",
                  [KEY, seed])


def tab_to(page, test: str, limit: int = 80):
    """Press Tab until document.activeElement satisfies the JS predicate `test`."""
    for _ in range(limit):
        page.keyboard.press("Tab")
        if page.evaluate(f"(() => {{ const e = document.activeElement; return !!(e && ({test})); }})()"):
            return
    raise AssertionError(f"Tab never reached an element where {test}")


def num(x: float) -> str:
    return f"{x:.4g}"


def fixed(v: float, d: int) -> str:
    """JavaScript's toFixed: the exact binary value rounded half up (0.625 gives 0.63, not 0.62)."""
    return str(decimal.Decimal(v).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


def st(v: float) -> str:
    """The piece's stress format: one decimal, two below 10 MPa, a true minus sign."""
    d = 2 if abs(v) < 9.995 else 1
    return fixed(0.0 if abs(v) < 0.5 * 10 ** -d else v, d).replace("-", "\u2212")


def grouped(n: int) -> str:
    """Groups of three digits split by a narrow no-break space, as the piece writes them."""
    return f"{n:,}".replace(",", "\u202f")


def entry(page, e: str, value: str):
    """Keyboard only: replace what the box holds and press Enter."""
    box = f"#{PIECE}-{e}"
    if not page.evaluate(f"document.activeElement === document.querySelector('{box}')"):
        tab_to(page, f"e.id === '{PIECE}-{e}'")
    page.keyboard.press("Control+A")
    page.keyboard.type(value)
    page.keyboard.press("Enter")


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base, SEED)
    deck = base + DECK

    # The deck's own widget, which stays inline: slide the overhang to zero.
    page.goto(deck + "#11")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    tab_to(page, "e.id === 'overhang'")
    for _ in range(6):
        page.keyboard.press("ArrowLeft")                   # 30 mm to 0 in steps of 5
    expect(page.locator("#mohrread")).to_contain_text("Bending stress 0.0 MPa and torsional shear 30.6 MPa")
    assert page.evaluate("location.hash") == "#11", "the widget's arrow keys turned the slide"
    page.screenshot(path=str(shots / "desktop-l9-slide11.png"))

    # The piece: a fiber governs on this student's first problem.
    p = problem(SEED)
    z = ref.shaft(p)
    w, P, mk = z["winner"], z["points"], z["mistakes"]
    assert w != "side", "the desktop seed should give a problem where a fiber governs"
    other = "top" if w == "bottom" else "bottom"
    page.goto(deck + f"#{SLIDE}")
    piece = page.locator(f'[data-piece="{PIECE}"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    head = piece.locator('[data-slot="figure"] p.read').first.inner_text()
    force = (lambda n: f"{n} N" if n < 1000 else (f"{n // 1000} kN" if n >= 10000 else f"{n / 1000:.1f} kN"))
    for v in (f"Problem {p}:", f"d = {z['d']} mm", f"impeller {z['s']} mm beyond its bearing",
              f"{'down' if z['down'] else 'up'} with Fr = {force(z['F'])}", f"Fa = {force(abs(z['Fa']))}",
              f"in {'tension' if z['Fa'] > 0 else 'compression'} at the bearing", f"T = {z['T']} N·m"):
        assert v in head, (v, head)
    svg = piece.locator("svg")
    expect(svg).to_contain_text(f"{z['s']} mm")
    expect(svg).to_contain_text("at the bearing")
    expect(piece.locator("button", has_text="Show the worked solution")).to_be_disabled()
    for e in ("sx", "txy", "tmax"):
        assert page.evaluate(f"document.getElementById('{PIECE}-{e}').closest('.locked') !== null"), f"{e} open before a pick"
    status = piece.locator('[data-slot="controls"] > p.fb').first
    expect(status).to_contain_text("Pick a point to unlock the stresses.")
    page.screenshot(path=str(shots / "desktop-l9-piece-start.png"))

    # Pick the other fiber first, then move to the winner with the arrow keys.
    tab_to(page, f"e.name === '{PIECE}-pick'")
    order = ["top", "bottom", "side"]
    page.keyboard.press("Space")                           # the first radio: the top
    for _ in range((order.index(other) - 0) % 3):
        page.keyboard.press("ArrowRight")
    expect(status).to_contain_text(f"Now σx at the {other}")
    for _ in range((order.index(w) - order.index(other)) % 3):
        page.keyboard.press("ArrowRight")
    expect(status).to_contain_text(f"Now σx at the {w}")
    assert page.evaluate("location.hash") == f"#{SLIDE}", "the radio's arrow keys turned the slide"
    fb = {e: page.locator(f"#{PIECE}-{e}").locator("xpath=../following-sibling::p[1]") for e in ("sx", "txy", "tmax")}

    # sigma_x: F_a/A left out, then the other fiber's sigma_x, then right.
    tab_to(page, f"e.id === '{PIECE}-sx'")
    entry(page, "sx", num(mk[w]["sx"]["noAxial"]))
    expect(fb["sx"]).to_contain_text("That leaves out Fa/A.")
    entry(page, "sx", num(mk[w]["sx"]["otherSide"]))
    expect(fb["sx"]).to_contain_text(f"That is σx at the {other}.")
    assert page.evaluate(f"document.getElementById('{PIECE}-txy').closest('.locked') !== null"), "tau_xy open after a wrong sigma_x"
    page.screenshot(path=str(shots / "desktop-l9-piece-hint.png"))
    entry(page, "sx", num(P[w]["sx"]))
    expect(fb["sx"]).to_contain_text(f"Right: σx = {st(P[w]['sx'])} MPa at the {w}.")
    assert page.evaluate(f"document.activeElement.id") == f"{PIECE}-txy", "focus did not move to tau_xy"

    # tau_xy: the transverse shear added at a fiber, then right with a minus sign.
    entry(page, "txy", num(mk[w]["txy"]["addV"]))
    expect(fb["txy"]).to_contain_text("The transverse shear is zero at the top and bottom, where Q = 0")
    entry(page, "txy", "-" + num(abs(P[w]["txy"])))
    expect(fb["txy"]).to_contain_text(f"Right: τxy = {st(abs(P[w]['txy']))} MPa in size")

    # tau_max: sigma_1, then close, then right.
    assert "s1" in mk[w]["tmax"], "sigma_1 is a named mistake on this problem"
    entry(page, "tmax", num(mk[w]["tmax"]["s1"]))
    expect(fb["tmax"]).to_contain_text("That is σ1, the largest principal stress.")
    close = P[w]["tmax"] * 1.03
    assert ref.classify(float(num(close)), P[w]["tmax"], mk[w]["tmax"]) == "close"
    entry(page, "tmax", num(close))
    expect(fb["tmax"]).to_contain_text("Close. R = √((σx/2)² + τxy²)")
    entry(page, "tmax", f"{P[w]['tmax']:.1f}")
    expect(fb["tmax"]).to_contain_text(f"Right: τmax = {st(P[w]['tmax'])} MPa at the {w}.")
    expect(status).to_contain_text(f"Right call: the {w} governs.")
    detail = piece.locator('[data-slot="figure"] > p.read').nth(1)
    expect(detail).to_contain_text(f"τmax is {st(P['top']['tmax'])} MPa at the top, {st(P['bottom']['tmax'])} at the bottom "
                                   f"and {st(P['side']['tmax'])} at the side.")
    ratio = fixed(z["s"] / z["d"], 2)
    expect(detail).to_contain_text(f"At the {w} the axial {'tension' if z['Fa'] > 0 else 'compression'} adds to the bending")
    expect(detail).to_contain_text(f"the overhang, {ratio} times the diameter")
    expect(svg).to_contain_text(f"{w}: τmax = {st(P[w]['tmax'])}")
    expect(piece.locator(".badge")).to_be_visible()
    expect(piece).to_contain_text("Solved so far: 1. Right picks: 1 of 1.")
    for k in order:
        expect(piece.locator(f"input[name='{PIECE}-pick'][value='{k}']")).to_be_disabled()
    assert page.evaluate("location.hash") == f"#{SLIDE}", "keys in the piece turned the slide"
    page.screenshot(path=str(shots / "desktop-l9-piece-verdict.png"))

    # The slide's answer, one click away; then the worked solution.
    page.evaluate("document.activeElement.blur()")
    answer = piece.locator(".frag.a")
    page.keyboard.press("ArrowRight")
    expect(answer).to_have_class(re.compile(r"\bshown\b"))
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    sol = piece.locator('[data-slot="figure"] > div.read')
    expect(sol).to_be_visible()
    a, b = st(z["ax"]), st(z["bend"])
    sign = {"top": " + " if z["tension"] == "top" else " − ", "bottom": " + " if z["tension"] == "bottom" else " − "}
    for v in (f"1. V = Fr = {grouped(z['F'])} N, M = {grouped(z['F'])}({z['s']}) = {grouped(z['M'])} N·mm",
              f"T = {grouped(z['T'] * 1000)} N·mm, Fa = {'+' if z['Fa'] > 0 else '−'}{grouped(abs(z['Fa']))} N.",
              f"2. A = πd²/4 = {fixed(z['A'], 1)} mm²; Fa/A = {a}, 32M/(πd³) = {b}, 16T/(πd³) = {st(z['tor'])}, 4V/(3A) = {st(z['tv'])} MPa.",
              f"the {z['tension']} is in bending tension",
              f"4. Top: σx = {a}{sign['top']}{b} = {st(P['top']['sx'])}, τxy = {st(z['tor'])}, τmax = √({st(abs(P['top']['C']))}² + "
              f"{st(abs(P['top']['txy']))}²) = {st(P['top']['tmax'])} MPa.",
              f"5. Bottom: σx = {a}{sign['bottom']}{b} = {st(P['bottom']['sx'])}",
              f"6. Side: σx = {a}, τxy = {st(z['tor'])} + {st(z['tv'])} = {st(P['side']['txy'])}",
              f"The {w} governs: σ1 = {st(P[w]['s1'])}, σ3 = {st(P[w]['s3'])} MPa."):
        expect(sol).to_contain_text(v)
    expect(piece.locator("button", has_text="Show the worked solution")).to_be_disabled()
    page.screenshot(path=str(shots / "desktop-l9-piece-solution.png"))

    # Another shaft: the next problem, the pick open again, the boxes locked.
    tab_to(page, "e.textContent === 'Another shaft'")
    page.keyboard.press("Enter")
    p1 = problem(SEED, 1)
    expect(piece.locator('[data-slot="figure"] p.read').first).to_contain_text(f"Problem {p1}:")
    assert page.evaluate("document.activeElement.name") == f"{PIECE}-pick", "focus did not go to the pick"
    expect(sol).to_be_hidden()
    expect(status).to_contain_text("Pick a point to unlock the stresses.")
    for k in order:
        expect(piece.locator(f"input[name='{PIECE}-pick'][value='{k}']")).to_be_enabled()
    assert page.evaluate(f"document.getElementById('{PIECE}-sx').closest('.locked') !== null"), "sigma_x open on a new shaft"
    expect(piece).to_contain_text("Solved so far: 1. Right picks: 1 of 1.")

    # Progress: resume and count; the jump menu marks the piece.
    page.goto(deck)
    expect(page.locator(".deck-toast")).to_contain_text(f"Picked up at slide {SLIDE}")
    page.keyboard.press("p")
    expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 1 of 1")
    page.keyboard.press("Escape")
    marked = page.locator("#jumpmenu button.has-piece")
    expect(marked).to_have_count(1)
    expect(marked).to_contain_text(f"{SLIDE}. Your own shaft: which point")
    assert not errors, errors
    ctx.close()


def phone(browser, base: str, shots: Path):
    p = problem(PHONE_SEED)
    z = ref.shaft(p)
    P, mk = z["points"], z["mistakes"]
    assert z["winner"] == "side", "the phone seed should give a problem where the side governs"
    for name, vp in (("portrait", {"width": 390, "height": 844}), ("landscape", {"width": 844, "height": 390})):
        ctx = browser.new_context(viewport=vp, is_mobile=True, has_touch=True, device_scale_factor=2)
        offline(ctx, PORT)
        page = ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        seed_store(page, base, PHONE_SEED)
        page.goto(base + DECK)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        slides = page.locator(".slide")
        assert slides.count() == SLIDES, slides.count()
        assert slides.nth(SLIDES - 1).is_visible(), "page view shows every slide"
        piece = page.locator(f'[data-piece="{PIECE}"]')
        piece.scroll_into_view_if_needed()
        expect(piece.locator('[data-slot="figure"] p.read').first).to_contain_text(f"Problem {p}:")
        svg = piece.locator("svg")
        narrow = name == "portrait"
        assert svg.get_attribute("viewBox").startswith("0 0 440 " if narrow else "0 0 640 "), svg.get_attribute("viewBox")
        piece.locator("label", has_text="the side, on the neutral axis").tap()
        expect(piece.locator('[data-slot="controls"] > p.fb').first).to_contain_text("Now σx at the side")

        def tap_entry(e: str, value: str):
            box = page.locator(f"#{PIECE}-{e}")
            box.scroll_into_view_if_needed()
            box.tap()
            box.fill(value)
            page.locator(f"#{PIECE}-{e} ~ button").tap()

        fb = {e: page.locator(f"#{PIECE}-{e}").locator("xpath=../following-sibling::p[1]") for e in ("sx", "txy", "tmax")}
        tap_entry("sx", num(P["side"]["sx"]))
        expect(fb["sx"]).to_contain_text(f"Right: σx = {st(P['side']['sx'])} MPa at the side.")
        tap_entry("txy", num(mk["side"]["txy"]["noV"]))
        expect(fb["txy"]).to_contain_text("That is the torsional shear alone.")
        tap_entry("txy", num(P["side"]["txy"]))
        expect(fb["txy"]).to_contain_text(f"Right: τxy = {st(P['side']['txy'])} MPa.")
        tap_entry("tmax", num(P["side"]["tmax"]))
        expect(fb["tmax"]).to_contain_text(f"Right: τmax = {st(P['side']['tmax'])} MPa at the side.")
        expect(piece.locator('[data-slot="controls"] > p.fb').first).to_contain_text("Right call: the side governs.")
        detail = piece.locator('[data-slot="figure"] > p.read').nth(1)
        expect(detail).to_contain_text(f"The overhang is short, {fixed(z['s'] / z['d'], 2)} times the diameter")
        expect(detail).to_contain_text(f"at the side τxy = {st(z['tor'])} + {st(z['tv'])} = {st(P['side']['txy'])} MPa")
        assert svg.get_attribute("viewBox").startswith("0 0 440 " if narrow else "0 0 640 "), svg.get_attribute("viewBox")
        expect(svg).to_contain_text(f"τmax = {st(P['side']['tmax'])}")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "the page scrolls sideways"
        slide = slides.nth(SLIDE - 1)
        answer = piece.locator(".frag.a")
        expect(answer).to_be_hidden()
        slide.locator(".step-btn").tap()
        expect(answer).to_be_visible()
        slide.screenshot(path=str(shots / f"phone-{name}-piece.png"))
        piece.locator("button", has_text="Show the worked solution").tap()
        expect(piece.locator('[data-slot="figure"] > div.read')).to_contain_text(
            f"6. Side: σx = {st(z['ax'])}, τxy = {st(z['tor'])} + {st(z['tv'])} = {st(P['side']['txy'])}")
        slide.screenshot(path=str(shots / f"phone-{name}-solution.png"))
        if narrow:
            slides.nth(10).screenshot(path=str(shots / "phone-portrait-slide11.png"))
            box = page.locator(".plotbox").bounding_box()
            assert box["width"] <= vp["width"], "slide 11's plot is wider than the phone"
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
    el = page.locator(f'[data-piece="{PIECE}"]')
    assert el.locator(".piece-static img").is_visible(), "the fallback picture is hidden"
    assert el.locator(".piece-static p").is_visible(), "the fallback text is hidden"
    assert el.locator(".frag.a").is_visible(), "the answer is hidden"
    assert not el.locator(".live-only").first.is_visible(), "the live part shows without scripts"
    el.scroll_into_view_if_needed()
    page.screenshot(path=str(shots / "noscript-l9-piece.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/tmp/week04-shots")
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
