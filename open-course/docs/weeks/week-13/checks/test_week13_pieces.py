"""Drive the Week 13 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week13_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: the notch piece (pick, hinted
   mistakes, the right peaks, the verdict, the worked solution, another
   shaft) and the bearing piece (choose, then the load slider), with the
   numbers on screen compared with week13_pieces_ref.py;
2. a phone (390 x 844, touch) in portrait and landscape: page view, both
   pieces answered by tapping, one wrong call and one right call;
3. scripts off: every slide reads as one page, with the figures, the
   fallbacks and the answers shown;
4. offline: no request leaves the local server.

Screenshots go to --shots (default /tmp/week13-shots). Exits non-zero on the
first failure.
"""
from __future__ import annotations

import argparse
import functools
import http.server
import math
import re
import sys
import threading
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

import week13_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
SEED = 1234
KEY = "me-en-372-open-course"
DECK = "weeks/week-13/slides/l35-showcase-pre-class.html"
NOTCH, BEARING = "week13-l35-notch", "week13-l35-bearing"
NOTCH_SLIDE, BEARING_SLIDE, SLIDES = 10, 12, 14
NAME = {"shoulder": "shoulder", "groove": "ring groove"}
OTHER = {"shoulder": "groove", "groove": "shoulder"}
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


def seed_where(winner: str, start: int) -> int:
    """The first seed from start whose notch problem cracks at `winner`."""
    seed = start
    while ref.notch(problem(NOTCH, seed))["winner"] != winner:
        seed += 1
    return seed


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


def plain(x: float) -> str:
    """A number as a student types it: four significant figures, no exponent."""
    return f"{x:.{max(0, 3 - math.floor(math.log10(abs(x))))}f}"


def fixed(v: float, digits: int) -> str:
    """JavaScript's toFixed: the exact binary value, halves rounded up."""
    return str(Decimal(v).quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP))


def press(page, key: str, n: int):
    for _ in range(n):
        page.keyboard.press(key)


def shown_number(text: str, pattern: str) -> float:
    m = re.search(pattern, text)
    assert m, (pattern, text)
    return float(m.group(1))


def near(a: float, b: float, tol: float = 0.005) -> bool:
    return abs(a - b) <= tol * max(abs(a), abs(b))


def peak(q: dict, kind: str) -> float:
    return q["peakS"] if kind == "shoulder" else q["peakG"]


def type_into(page, text: str):
    """Replace the focused box's text from the keyboard and press Enter."""
    page.keyboard.press("Control+A")
    page.keyboard.type(text)
    page.keyboard.press("Enter")


def tap_slider_to(page, slider, target: int, lo: int, hi: int) -> int:
    """Tap a range input where `target` sits, correcting from the value it lands on."""
    slider.scroll_into_view_if_needed()
    box = slider.bounding_box()
    x, y = box["x"] + box["width"] * (target - lo) / (hi - lo), box["y"] + box["height"] / 2
    for _ in range(8):
        page.touchscreen.tap(x, y)
        value = int(slider.input_value())
        if value == target:
            return value
        x += box["width"] * (target - value) / (hi - lo)
    raise AssertionError(f"tapping never set the slider to {target} (last {value})")


def check_head(piece, p: int, q: dict):
    head = piece.locator("p.read").first.inner_text()
    for v in (f"Problem {p}:", f"B at x = {q['l']} mm", f"W = {q['W']} N acts at the pinion's center, x = {q['xp']} mm",
              f"A shoulder at x = {q['xs']} mm steps the shaft from d = {q['d']} mm up to D = {q['D']} mm",
              f"(r/d = {q['rd']})", f"groove at x = {q['xg']} mm, root diameter {q['dr']:.1f} mm"):
        assert v in head, (v, head)


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)

    # ---------------------------------------------------- the notch piece
    page.goto(base + DECK + f"#{NOTCH_SLIDE}")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator(f'[data-piece="{NOTCH}"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    p = problem(NOTCH)
    q = ref.notch(p)
    w, lo = q["winner"], OTHER[q["winner"]]
    check_head(piece, p, q)
    svg = piece.locator('[data-slot="figure"] svg')
    expect(svg).to_have_attribute("viewBox", "0 0 600 250")
    steps = piece.locator(".piece-step")
    expect(steps).to_have_class(re.compile(r"\blocked\b"))
    show = piece.get_by_role("button", name="Show the worked solution")
    expect(show).to_be_disabled()
    verdict = piece.locator('[data-slot="controls"] > p.fb')
    expect(verdict).to_have_text("Pick a notch to unlock the peak stresses.")
    page.screenshot(path=str(shots / "week13-desktop-l35-notch-start.png"))

    # Pick the notch from the keyboard: Space takes the first, the shoulder;
    # the right arrow moves to the groove.
    tab_to(page, f"e.name === '{NOTCH}-pick'")
    page.keyboard.press(" " if w == "shoulder" else "ArrowRight")
    expect(piece.locator(f"input[name='{NOTCH}-pick'][value='{w}']")).to_be_checked()
    expect(steps).not_to_have_class(re.compile(r"\blocked\b"))
    expect(show).to_be_enabled()
    expect(verdict).to_have_text(f"Now enter the peak stress at the {NAME[w]}, or at both notches.")
    assert page.evaluate("location.hash") == f"#{NOTCH_SLIDE}", "a key in the piece turned the slide"

    # Hinted mistakes at the picked notch, then the right peak.
    mk = q["mistakes"][w]
    fb = piece.locator(".piece-step > p.fb").nth(0 if w == "shoulder" else 1)
    bigd = f"That uses the larger diameter, D = {q['D']} mm" if w == "shoulder" else f"That uses the shaft's diameter, {q['d']} mm"
    tab_to(page, f"e.id === '{NOTCH}-{w}'")
    for value, says in ((mk["noKt"], "That is the nominal stress"), (mk["bigD"], bigd),
                        (mk["noW"], "with the tooth force left out"), (mk["half"], "That is half the bending stress"),
                        (mk["Mmax"], "That uses the moment under the pinion"),
                        (mk["KtOther"], f"That uses the {NAME[lo]}'s K"),
                        (peak(q, w) * 1000, "Off by a factor of 1000")):
        type_into(page, plain(value))
        expect(fb).to_contain_text(says)
        expect(fb).to_have_class(re.compile(r"\bno\b"))
    expect(verdict).to_have_text(f"Now enter the peak stress at the {NAME[w]}, or at both notches.")
    type_into(page, plain(peak(q, w)))
    expect(fb).to_contain_text(f"MPa at the {NAME[w]}.")
    expect(fb).to_have_class(re.compile(r"\bok\b"))
    assert near(shown_number(fb.inner_text(), r"Right: σ\s*max\s*= ([0-9.]+) MPa"), peak(q, w)), fb.inner_text()
    assert page.evaluate("location.hash") == f"#{NOTCH_SLIDE}", "typing in the piece turned the slide"

    # The verdict, the count, the moment diagram, and the pick now fixed.
    text = verdict.inner_text()
    assert text.startswith(f"Right call: the {NAME[w]} cracks first, at "), text
    assert f", {fixed(q['ratio'], 2)} times. " in text, text
    assert near(shown_number(text, r"at ([0-9.]+) MPa against"), peak(q, w)), text
    assert near(shown_number(text, r"against ([0-9.]+) MPa"), peak(q, lo)), text
    expect(verdict).to_have_class(re.compile(r"\bok\b"))
    expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
    expect(piece).to_contain_text("Solved so far: 1. Right picks: 1 of 1.")
    for v in ("shoulder", "groove"):
        expect(piece.locator(f"input[name='{NOTCH}-pick'][value='{v}']")).to_be_disabled()
    expect(svg).to_have_attribute("viewBox", "0 0 600 392")
    page.screenshot(path=str(shots / "week13-desktop-l35-notch-verdict.png"))

    # The other notch: its own peak typed in the wrong box, then the right one.
    fb2 = piece.locator(".piece-step > p.fb").nth(1 if w == "shoulder" else 0)
    tab_to(page, f"e.id === '{NOTCH}-{lo}'")
    type_into(page, plain(peak(q, w)))
    expect(fb2).to_contain_text(f"That is the peak at the {NAME[w]}. This box is for the {NAME[lo]}.")
    type_into(page, plain(peak(q, lo)))
    expect(fb2).to_contain_text(f"MPa at the {NAME[lo]}.")
    expect(fb2).to_have_class(re.compile(r"\bok\b"))

    # The worked solution, from the keyboard; the diagram stands alone beside it.
    tab_to(page, "e.textContent === 'Show the worked solution'")
    page.keyboard.press("Enter")
    sol = piece.locator('[data-slot="figure"] > p.read').last
    expect(sol).to_be_visible()
    expect(sol).to_contain_text("1. Reactions: R")
    expect(sol).to_contain_text(f"5. The {NAME[w]} cracks first, with {fixed(q['ratio'], 2)} times the other notch's peak.")
    assert f"= {fixed(q['RA'], 1)} N and R" in sol.inner_text() and f"= {fixed(q['RB'], 1)} N. " in sol.inner_text(), sol.inner_text()
    expect(piece.locator('[data-slot="figure"] > p.small')).to_be_hidden()
    expect(svg).to_have_attribute("viewBox", "0 0 600 214")
    page.screenshot(path=str(shots / "week13-desktop-l35-notch-solution.png"))

    # Another shaft: a new problem, the pick open again, focus on it.
    tab_to(page, "e.textContent === 'Another shaft'")
    page.keyboard.press("Enter")
    p2 = problem(NOTCH, rnd=1)
    check_head(piece, p2, ref.notch(p2))
    assert page.evaluate(f"document.activeElement.name === '{NOTCH}-pick'"), "focus goes back to the pick"
    expect(steps).to_have_class(re.compile(r"\blocked\b"))
    expect(sol).to_be_hidden()
    expect(verdict).to_have_text("Pick a notch to unlock the peak stresses.")
    for v in ("shoulder", "groove"):
        expect(piece.locator(f"input[name='{NOTCH}-pick'][value='{v}']")).to_be_enabled()
        expect(piece.locator(f"input[name='{NOTCH}-pick'][value='{v}']")).not_to_be_checked()
    expect(piece).to_contain_text("Solved so far: 1. Right picks: 1 of 1.")
    expect(svg).to_have_attribute("viewBox", "0 0 600 250")
    page.screenshot(path=str(shots / "week13-desktop-l35-notch-another.png"))

    # ---------------------------------------------------- the bearing piece
    page.goto(base + DECK + f"#{BEARING_SLIDE}")
    piece = page.locator(f'[data-piece="{BEARING}"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    expect(piece.locator(".media-card.piece-hook")).to_be_visible()
    expect(piece.locator('[data-slot="figure"]')).to_be_hidden()
    slider = page.locator(f"#{BEARING}-r")
    assert slider.is_disabled(), "the slider waits for a prediction"
    page.screenshot(path=str(shots / "week13-desktop-l35-bearing-start.png"))
    tab_to(page, f"e.name === '{BEARING}-pred'")
    press(page, "ArrowRight", 2)                            # half -> a quarter -> an eighth
    expect(piece.locator(f"input[name='{BEARING}-pred'][value='eighth']")).to_be_checked()
    expect(piece.locator(".media-card.piece-hook")).to_be_hidden()
    expect(piece.locator('[data-slot="figure"]')).to_be_visible()
    fb = piece.locator("p.fb")
    expect(fb).to_have_text("Move RA to 400 N, twice bearing B's load.")
    tab_to(page, f"e.id === '{BEARING}-r'")
    press(page, "ArrowRight", 20)                           # 200 -> 400 N
    assert page.evaluate("location.hash") == f"#{BEARING_SLIDE}", "arrow keys in a piece turned the slide"
    assert slider.input_value() == "400", slider.input_value()
    read = piece.locator('[data-slot="figure"] > p.read').inner_text()
    m = ref.bearing(400)
    assert f"(200/400)³ = {m['life']:.3f}" in read and "bearing A lasts one eighth as long as B." in read, read
    expect(fb).to_contain_text("As you predicted, an eighth: the life goes as the inverse cube of the load")
    expect(fb).to_have_class(re.compile(r"\bok\b"))
    expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
    page.screenshot(path=str(shots / "week13-desktop-l35-bearing.png"))
    press(page, "ArrowRight", 10)                           # 400 -> 500 N
    read = piece.locator('[data-slot="figure"] > p.read').inner_text()
    assert f"= {ref.bearing(500)['life']:.3f}: bearing A lasts" in read, read
    expect(fb).to_have_text("Each 26 percent more load halves the life again: 1.26³ = 2.00.")
    press(page, "ArrowLeft", 40)                            # 500 -> 100 N
    read = piece.locator('[data-slot="figure"] > p.read').inner_text()
    assert f"bearing A lasts {ref.bearing(100)['life']:.2f} times as long as B." in read, read
    expect(fb).to_contain_text("half the load gives eight times the life")
    assert page.evaluate("location.hash") == f"#{BEARING_SLIDE}", "arrow keys in a piece turned the slide"
    page.screenshot(path=str(shots / "week13-desktop-l35-bearing-light.png"))
    assert not errors, errors
    ctx.close()


def phone(browser, base: str, shots: Path):
    # Portrait makes the wrong call and enters one peak; landscape, on a shaft
    # whose groove cracks first, makes the right call and enters both.
    for name, vp, seed, right_call in (("portrait", {"width": 390, "height": 844}, 4321, False),
                                       ("landscape", {"width": 844, "height": 390}, seed_where("groove", 4321), True)):
        ctx = browser.new_context(viewport=vp, is_mobile=True, has_touch=True, device_scale_factor=2)
        offline(ctx, PORT)
        page = ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        seed_store(page, base, seed=seed)

        page.goto(base + DECK)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        slide = page.locator(".slide").nth(NOTCH_SLIDE - 1)
        answer = slide.locator(".frag.a").first
        expect(answer).to_be_hidden()
        p = problem(NOTCH, seed)
        q = ref.notch(p)
        w = q["winner"]
        pick = w if right_call else OTHER[w]
        piece = page.locator(f'[data-piece="{NOTCH}"]')
        piece.scroll_into_view_if_needed()
        check_head(piece, p, q)
        piece.locator("label", has_text=f"the {NAME[pick]}").tap()
        expect(piece.locator(".piece-step")).not_to_have_class(re.compile(r"\blocked\b"))
        rows = piece.locator(".piece-step > .row")
        fbs = piece.locator(".piece-step > p.fb")
        order = [pick] if not right_call else [OTHER[w], w]
        for kind in order:
            i = 0 if kind == "shoulder" else 1
            page.fill(f"#{NOTCH}-{kind}", plain(q["mistakes"][kind]["Mmax"]))
            rows.nth(i).get_by_role("button", name="Check").tap()
            expect(fbs.nth(i)).to_contain_text("That uses the moment under the pinion")
            page.fill(f"#{NOTCH}-{kind}", plain(peak(q, kind)))
            rows.nth(i).get_by_role("button", name="Check").tap()
            expect(fbs.nth(i)).to_contain_text(f"MPa at the {NAME[kind]}.")
        verdict = piece.locator('[data-slot="controls"] > p.fb')
        lead = f"Right call: the {NAME[w]} cracks first" if right_call else f"The {NAME[w]} cracks first, not the {NAME[pick]}"
        expect(verdict).to_contain_text(lead)
        expect(verdict).to_have_class(re.compile(r"\bok\b" if right_call else r"\bno\b"))
        expect(piece).to_contain_text(f"Solved so far: 1. Right picks: {1 if right_call else 0} of 1.")
        expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
        slide.locator(".step-btn").tap()
        expect(answer).to_be_visible()
        piece.get_by_role("button", name="Show the worked solution").tap()
        expect(piece.locator('[data-slot="figure"] > p.read').last).to_contain_text(f"5. The {NAME[w]} cracks first")
        slide.screenshot(path=str(shots / f"week13-phone-{name}-l35-notch.png"))

        # The bearing: tap an answer, then tap the slider to twice B's load.
        slide = page.locator(".slide").nth(BEARING_SLIDE - 1)
        piece = page.locator(f'[data-piece="{BEARING}"]')
        piece.scroll_into_view_if_needed()
        choice = "an eighth" if right_call else "a quarter"
        piece.locator("label", has_text=choice).tap()
        expect(piece.locator(".media-card.piece-hook")).to_be_hidden()
        lo, hi, _ = ref.SLIDER
        tap_slider_to(page, page.locator(f"#{BEARING}-r"), 2 * ref.RB_REF, lo, hi)
        fb = piece.locator("p.fb")
        expect(fb).to_contain_text("As you predicted, an eighth" if right_call else "You chose a quarter. It is an eighth")
        expect(piece).to_have_class(re.compile(r"\bpiece-done\b"))
        answer = slide.locator(".frag.a").first
        expect(answer).to_be_hidden()
        for _ in range(3):
            if answer.is_visible():
                break
            slide.locator(".step-btn").tap()
        expect(answer).to_be_visible()
        slide.screenshot(path=str(shots / f"week13-phone-{name}-l35-bearing.png"))

        # The progress panel opens from the button after the last slide.
        end = page.locator(".deck-end button")
        end.scroll_into_view_if_needed()
        end.tap()
        expect(page.locator("#progress-panel")).to_contain_text("Interactive pieces done here: 2 of 2")
        page.keyboard.press("Escape")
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
    for piece, tag in ((NOTCH, "notch"), (BEARING, "bearing")):
        p = page.locator(f'[data-piece="{piece}"]')
        p.scroll_into_view_if_needed()
        assert p.locator(".piece-static").first.is_visible(), f"{piece}: the fallback shows"
        assert p.locator(".frag.a").first.is_visible(), f"{piece}: the answer shows"
        for slot in p.locator(".live-only").all():
            assert not slot.is_visible(), f"{piece}: live-only parts stay hidden"
        if p.locator(".piece-hook").count():
            assert p.locator(".piece-hook").first.is_visible(), f"{piece}: the figure shows"
        if p.locator("img").count():
            assert p.locator("img").first.evaluate("i => i.complete && i.naturalWidth > 0"), f"{piece}: the image loads"
        p.screenshot(path=str(shots / f"week13-noscript-l35-{tag}.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/tmp/week13-shots")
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
