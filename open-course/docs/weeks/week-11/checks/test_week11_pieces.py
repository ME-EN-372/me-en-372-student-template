"""Drive the Week 11 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week11_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: the L29 tolerance band, the L30
   curvature slider and the L31 screw answered, with the numbers on screen
   compared with week11_pieces_ref.py for the student's problem;
2. a phone (390 x 844, touch) in portrait and landscape: page view, all
   three pieces answered by tapping;
3. scripts off: every slide reads as one page, answers and fallbacks shown;
4. offline: no request leaves the local server.

Screenshots go to --shots (default /tmp/week11-shots). Exits non-zero on the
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

import week11_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
WEEK = Path(__file__).resolve().parents[1]
SEED = 1234
KEY = "me-en-372-open-course"
external: list[str] = []
L29 = "weeks/week-11/slides/l29-press-and-shrink-fits-pre-class.html"
L30 = "weeks/week-11/slides/l30-curved-beams-pre-class.html"
L31 = "weeks/week-11/slides/l31-threads-preload-pre-class.html"
L29_SLIDE, L30_SLIDE, L31_SLIDE = 14, 10, 10          # slide numbers of the pieces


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


def curve_text(k: float) -> tuple[str, str, str]:
    c = ref.curve(k)
    return f"{c['e']:.4f}", f"{c['inner']:.3f}", f"{c['outer']:.3f}".replace("-", "−")


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)

    # L29 tolerance band: a wrong end first, then the right ends, keyboard only.
    page.goto(base + L29 + f"#{L29_SLIDE}")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    piece = page.locator('[data-piece="week11-l29-band"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.locator("#week11-l29-band-dd").is_disabled(), "the slider should wait for both choices"
    tab_to(page, "e.name === 'week11-l29-band-torque'")
    page.keyboard.press("Space")                            # loosest
    expect(piece.locator(".fb").nth(0)).to_contain_text("Right: the loosest fit holds the least torque, 0.82")
    tab_to(page, "e.name === 'week11-l29-band-stress'")
    page.keyboard.press("Space")                            # loosest: wrong
    expect(piece.locator(".fb").nth(1)).to_contain_text("No: the loosest fit stresses the hub least")
    page.keyboard.press("ArrowRight")                       # tightest
    expect(piece.locator(".fb").nth(1)).to_contain_text("Right: the tightest fit stresses the hub most, 214 MPa, n = 2.3")
    tab_to(page, "e.id === 'week11-l29-band-dd'")
    page.keyboard.press("End")
    hi = ref.fit(0.059)
    expect(piece.locator('[data-slot="figure"] p.read')).to_contain_text(
        f"At 0.059 mm: the fit holds {hi['T']:.2f} kN·m, and the hub bore sees {hi['vm']:.0f} MPa, n = {hi['n']:.1f}.")
    page.keyboard.press("Home")
    lo = ref.fit(0.018)
    expect(piece.locator('[data-slot="figure"] p.read')).to_contain_text(f"the fit holds {lo['T']:.2f} kN·m")
    assert page.evaluate("location.hash") == f"#{L29_SLIDE}", "keys in a piece turned the slide"
    page.screenshot(path=str(shots / "w11-desktop-l29-band.png"))
    # The hidden static build no longer takes clicks: three steps remain.
    page.locator("body").click(position={"x": 5, "y": 5})
    for _ in range(3):
        page.keyboard.press("ArrowRight")
    expect(piece.locator(".frag.a")).to_have_class(re.compile(r"\bshown\b"))

    # L30 curvature slider: locked until a prediction, then slid by keyboard.
    page.goto(base + L30 + f"#{L30_SLIDE}")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator('[data-piece="week11-l30-curve"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    assert page.locator("#rch").is_disabled(), "the slider should wait for a prediction"
    expect(piece.locator(".fb")).to_contain_text("Choose an answer to unlock the slider")
    e15, i15, o15 = curve_text(1.5)
    expect(page.locator("#eh")).to_have_text(e15)
    expect(page.locator("#ri")).to_have_text(i15)
    tab_to(page, "e.name === 'week11-l30-curve-pred'")
    page.keyboard.press("ArrowRight")                       # further in -> back to the centroid
    tab_to(page, "e.id === 'rch'")
    page.keyboard.press("End")                              # r_c/h = 20
    e20, i20, o20 = curve_text(20)
    expect(page.locator("#eh")).to_have_text(e20)
    expect(page.locator("#ri")).to_have_text(i20)
    expect(page.locator("#ro")).to_have_text(o20)
    expect(piece.locator(".fb")).to_contain_text("As you predicted: e/h falls from 0.057")
    page.keyboard.press("Home")
    for _ in range(20):
        page.keyboard.press("ArrowRight")                   # 1.5 -> 11.5
    e115, i115, _ = curve_text(11.5)
    expect(page.locator("#rchv")).to_have_text("11.5")
    expect(page.locator("#ri")).to_have_text(i115)
    assert i115 == "1.030", i115
    expect(page.locator("#eh")).to_have_text(e115)
    page.keyboard.press("ArrowLeft")                        # 11.0: not within 3 percent yet
    expect(piece.locator(".fb")).to_contain_text("percent above Mc/I")
    page.keyboard.press("ArrowRight")
    expect(piece.locator(".fb")).to_contain_text("where the inner fiber reads 1.030")
    assert page.evaluate("location.hash") == f"#{L30_SLIDE}", "arrow keys in a piece turned the slide"
    page.screenshot(path=str(shots / "w11-desktop-l30-curve.png"))

    # L31 your own screw: a mistake gets its own hint, then the right tan(lambda) and verdict.
    page.goto(base + L31 + f"#{L31_SLIDE}")
    p = problem("week11-l31-hold")
    s = ref.screw(p)
    piece = page.locator('[data-piece="week11-l31-hold"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    head = piece.locator(".read").first.inner_text()
    for v in (f"Problem {p}:", f"d = {s['d']} mm", f"p = {s['p']} mm", f"f = {s['f']:.2f}"):
        assert v in head, (v, head)
    step2 = piece.locator(".piece-step")
    expect(step2).to_have_class(re.compile(r"\blocked\b"))
    tab_to(page, "e.id === 'week11-l31-hold-tan'")
    page.keyboard.type(num(s["mistakes"]["major"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("major diameter")
    page.fill("#week11-l31-hold-tan", num(s["mistakes"]["degrees"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("in degrees")
    page.fill("#week11-l31-hold-tan", num(s["tan"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text(f"Right: tan λ = {s['tan']:.4f}")
    expect(step2).not_to_have_class(re.compile(r"\blocked\b"))
    tab_to(page, "e.name === 'week11-l31-hold-v'")
    if s["holds"]:
        page.keyboard.press("Space")
    else:
        page.keyboard.press("ArrowRight")                   # holds -> slips
    expect(piece.locator(".fb").nth(1)).to_have_class(re.compile(r"\bok\b"))
    expect(piece.locator(".fb").nth(1)).to_contain_text(f"T_L = {s['TL']:.2f}".replace("-", "−").replace("T_L", "TL"))
    assert page.evaluate("location.hash") == f"#{L31_SLIDE}", "keys in a piece turned the slide"
    page.screenshot(path=str(shots / "w11-desktop-l31-hold.png"))
    # The worked solution, then another screw, by keyboard.
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    expect(piece.locator('[data-slot="figure"] p.read').last).to_contain_text(f"= {s['tan']:.4f}")
    tab_to(page, "e.textContent === 'Another screw'")
    page.keyboard.press("Enter")
    p2 = problem("week11-l31-hold", rnd=1)
    expect(piece).to_contain_text(f"Problem {p2}:")
    s2 = ref.screw(p2)
    page.fill("#week11-l31-hold-tan", num(s2["tan"] * 1000))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("tan λ has no unit")
    # Progress survives a reload.
    page.reload()
    expect(piece).to_contain_text(f"Problem {p2}:")
    state = page.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).pieces")
    assert all(state[k]["done"] for k in ("week11-l29-band", "week11-l30-curve", "week11-l31-hold")), state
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

        page.goto(base + L29)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        piece = page.locator('[data-piece="week11-l29-band"]')
        piece.scroll_into_view_if_needed()
        piece.locator(".choices").nth(0).locator("label", has_text="loosest").tap()
        expect(piece.locator(".fb").nth(0)).to_have_class(re.compile(r"\bok\b"))
        piece.locator(".choices").nth(1).locator("label", has_text="tightest").tap()
        expect(piece.locator(".fb").nth(1)).to_have_class(re.compile(r"\bok\b"))
        slider = page.locator("#week11-l29-band-dd")
        expect(slider).to_be_enabled()
        box = slider.bounding_box()
        page.touchscreen.tap(box["x"] + 2, box["y"] + box["height"] / 2)
        um = int(slider.input_value())
        assert um <= 20, um
        c = ref.fit(um / 1000)
        expect(piece.locator('[data-slot="figure"] p.read')).to_contain_text(f"the fit holds {c['T']:.2f} kN·m")
        svg = piece.locator("svg").bounding_box()
        assert svg["height"] > 100 and svg["width"] <= vp["width"], svg
        page.locator(".slide").nth(L29_SLIDE - 1).screenshot(path=str(shots / f"w11-phone-{name}-l29-band.png"))

        page.goto(base + L30)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        piece = page.locator('[data-piece="week11-l30-curve"]')
        piece.scroll_into_view_if_needed()
        piece.locator("label", has_text="back to the centroid").tap()
        slider = page.locator("#rch")
        expect(slider).to_be_enabled()
        box = slider.bounding_box()
        assert box["width"] >= 120, box
        page.touchscreen.tap(box["x"] + box["width"] - 2, box["y"] + box["height"] / 2)
        k = float(slider.input_value())
        assert k >= 19, k
        e, i, _ = curve_text(k)
        expect(page.locator("#ri")).to_have_text(i)
        expect(piece.locator(".fb")).to_contain_text("As you predicted")
        plot = page.locator("#curveplot").bounding_box()
        assert plot["height"] > 100 and plot["width"] <= vp["width"], plot
        page.locator(".slide").nth(L30_SLIDE - 1).screenshot(path=str(shots / f"w11-phone-{name}-l30-curve.png"))

        page.goto(base + L31)
        s = ref.screw(problem("week11-l31-hold", seed=4321))
        piece = page.locator('[data-piece="week11-l31-hold"]')
        piece.scroll_into_view_if_needed()
        page.locator("#week11-l31-hold-tan").tap()
        page.fill("#week11-l31-hold-tan", num(s["tan"]))
        piece.get_by_role("button", name="Check").tap()
        expect(piece.locator(".fb").nth(0)).to_contain_text("Right")
        piece.locator("label", has_text="holds the 5 kN" if s["holds"] else "lets the load turn it down").tap()
        expect(piece.locator(".fb").nth(1)).to_have_class(re.compile(r"\bok\b"))
        svg = piece.locator("svg").bounding_box()
        assert svg["height"] > 40 and svg["width"] <= vp["width"], svg
        page.locator(".slide").nth(L31_SLIDE - 1).screenshot(path=str(shots / f"w11-phone-{name}-l31-hold.png"))
        assert not errors, errors
        ctx.close()


def no_scripts(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, java_script_enabled=False)
    page = ctx.new_page()
    for deck, short in ((L29, "l29"), (L30, "l30"), (L31, "l31")):
        n = (DOCS / deck).read_text().count('<section class="slide')
        page.goto(base + deck)
        slides = page.locator(".slide")
        assert slides.count() == n, (slides.count(), n)
        for k in range(n):
            assert slides.nth(k).is_visible(), f"{deck}: slide {k + 1} hidden with scripts off"
        piece_slide = slides.nth({"l29": L29_SLIDE, "l30": L30_SLIDE, "l31": L31_SLIDE}[short] - 1)
        assert piece_slide.locator(".piece-static").first.is_visible()
        assert piece_slide.locator(".frag.a").first.is_visible(), "answers show with scripts off"
        assert not piece_slide.locator(".live-only").first.is_visible(), "live parts hide with scripts off"
        piece_slide.scroll_into_view_if_needed()
        piece_slide.screenshot(path=str(shots / f"w11-noscript-{short}.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/tmp/week11-shots")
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
