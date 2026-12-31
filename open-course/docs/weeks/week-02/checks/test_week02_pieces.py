"""Drive the Week 2 interactive pieces in a real browser (Playwright, Chromium).

    pip install playwright && python -m playwright install chromium
    python test_week02_pieces.py [--shots DIR]

Serves open-course/docs on a local port and checks, in this order:

1. desktop slide view, keyboard only: each piece answered, with the numbers
   on screen compared with week02_pieces_ref.py for the student's problem;
2. progress: a reload resumes at the last slide; the panel keeps Tab and
   Shift+Tab inside it, and Escape closes it and gives the focus back; the
   reset confirmation names the problem number it replaces; export, reset
   and import round-trip through a file;
3. a phone (390 x 844, touch) in portrait and landscape: page view, the
   pieces answered by tapping;
4. scripts off: every slide reads as one page, answers and fallbacks shown;
5. offline: no request leaves the local server.

Screenshots go to --shots (default /tmp/week02-shots). Exits non-zero on the
first failure.
"""
from __future__ import annotations

import argparse
import functools
import http.server
import json
import re
import sys
import threading
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

import week02_pieces_ref as ref

DOCS = Path(__file__).resolve().parents[3]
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


def tab_to(page, test: str, limit: int = 40):
    """Press Tab until document.activeElement satisfies the JS predicate `test`."""
    for _ in range(limit):
        page.keyboard.press("Tab")
        if page.evaluate(f"(() => {{ const e = document.activeElement; return !!(e && ({test})); }})()"):
            return
    raise AssertionError(f"Tab never reached an element where {test}")


def text(page, sel: str) -> str:
    return page.locator(sel).first.inner_text()


def num(x: float) -> str:
    return f"{x:.4g}"


def desktop(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720}, accept_downloads=True)
    offline(ctx, PORT)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    seed_store(page, base)
    l3 = base + "weeks/week-02/slides/l3-shear-moment-pre-class.html"
    l4 = base + "weeks/week-02/slides/l4-ai-in-engineering-pre-class.html"

    # Belt: choose "shrink" and turn the belt, keyboard only.
    page.goto(l3 + "#14")
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-ready\b"))
    expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-slides\b"))
    piece = page.locator('[data-piece="week02-l3-belt"]')
    expect(piece).to_have_class(re.compile(r"\blive\b"))
    tab_to(page, "e.name === 'week02-l3-belt-pred'")
    page.keyboard.press("ArrowRight")                      # grow -> shrink
    tab_to(page, "e.name === 'week02-l3-belt-dir'")
    page.keyboard.press("ArrowRight")                      # down -> up
    assert page.evaluate("location.hash") == "#14", "arrow keys in a piece turned the slide"
    up = ref.belt("up", 300)
    read = text(page, '[data-piece="week02-l3-belt"] .read')
    assert f"RA = {up['RA']:.2f} kN" in read and f"{up['M'][0]:.0f} N·m under pulley 1" in read, read
    expect(piece.locator(".fb")).to_contain_text("As you predicted, it shrinks from 165 to 105")
    page.screenshot(path=str(shots / "desktop-l3-belt.png"))
    tab_to(page, "e.type === 'range'")
    for _ in range(5):
        page.keyboard.press("ArrowLeft")                   # 300 -> 250 mm
    m250 = ref.belt("up", 250)
    read = text(page, '[data-piece="week02-l3-belt"] .read')
    assert f"{m250['M'][0]:.0f} N·m under pulley 1 and {m250['M'][1]:.0f} N·m".replace("-", "−") in read, read

    # Critical section: a wrong section first, then the right one, keyboard only.
    page.goto(l3 + "#16")
    p = problem("week02-l3-critical")
    piece = page.locator('[data-piece="week02-l3-critical"]')
    expect(piece).to_contain_text(f"Problem {p}:")
    c = ref.critical(p)
    secs = ref.sections(c)
    right = [k for k, s in enumerate(secs) if ref.verdict(c, s) == "right"][0]
    tab_to(page, "e.getAttribute('role') === 'slider'")
    page.keyboard.press("ArrowRight")                      # section 0, bearing A
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text("A pin or roller carries no moment")
    for _ in range(right):
        page.keyboard.press("ArrowRight")
    page.keyboard.press("Enter")
    expect(piece.locator(".fb")).to_contain_text("Right.")
    best_m = c["M_L"][c["best"]] / (c["L"] * 1000)
    expect(piece.locator("svg")).to_contain_text(f"{best_m:.0f}".replace("-", "−") + " N·m")
    # Each span's V is labeled with its value, in the drawing and for screen readers.
    labels = [st["label"] for st in ref.shear_steps(c)]
    drawn = piece.locator("svg text").all_text_contents()
    assert all(lab in drawn for lab in labels), (labels, drawn)
    assert ", ".join(labels) in piece.locator("svg").get_attribute("aria-label")
    # With M shown the drawing no longer fills its box's width; a click still lands where aimed.
    box, H = piece.locator("svg").bounding_box(), float(piece.locator("svg").get_attribute("viewBox").split()[3])
    s = min(box["width"] / 520, box["height"] / H)
    page.mouse.click(box["x"] + (box["width"] - 520 * s) / 2 + 40 * s, box["y"] + (box["height"] - H * s) / 2 + 68 * s)
    expect(piece.locator(".tap")).to_contain_text("Chosen: at bearing A.")
    page.screenshot(path=str(shots / "desktop-l3-critical.png"))

    # Your own shaft: a swapped reaction gets its own hint, then the right answers.
    page.goto(l3 + "#17")
    p = problem("week02-l3-shaft")
    s = ref.shaft(p)
    piece = page.locator('[data-piece="week02-l3-shaft"]')
    head = text(page, '[data-piece="week02-l3-shaft"] .read')
    for v in (f"Problem {p}:", f"{s['L']} mm apart", f"{s['F1'] / 1000:.1f} kN", f"{s['F2'] / 1000:.1f} kN"):
        assert v in head, (v, head)
    tab_to(page, "e.id === 'week02-l3-shaft-ra'")
    page.keyboard.type(num(s["mistakesRA"]["swap"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("That is the reaction at B")
    page.fill("#week02-l3-shaft-ra", num(s["RA"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("Right")
    page.fill("#week02-l3-shaft-m", num(s["mistakesM"]["other"]))
    page.select_option("#week02-l3-shaft-loc", s["where"])
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text("moment under the other pulley")
    page.fill("#week02-l3-shaft-m", num(s["Mmax"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(1)).to_contain_text(f"Right: {s['Mmax']:.0f} N·m")
    piece.get_by_role("button", name="Show the worked solution").click()
    shown = piece.locator("div.read").last.inner_text().splitlines()
    assert shown == [t.replace("R_A", "RA").replace("R_B", "RB") for t in ref.shaft_lines(s)], shown
    page.screenshot(path=str(shots / "desktop-l3-shaft.png"))

    # Books: choose 2, then spread them end to end.
    page.goto(l3 + "#18")
    piece = page.locator('[data-piece="week02-l3-books"]')
    assert page.locator("#spread").is_disabled(), "the slider should wait for a prediction"
    tab_to(page, "e.name === 'week02-l3-books-pred'")
    for _ in range(2):
        page.keyboard.press("ArrowRight")                  # about 1 -> 1.5 -> 2
    tab_to(page, "e.id === 'spread'")
    page.keyboard.press("End")
    expect(piece.locator(".fb")).to_contain_text("As you predicted, piled gives 40")
    expect(page.locator("#bookread")).to_contain_text(f"{ref.books(1):.0f} N·m, 0.50 of the piled value")
    page.screenshot(path=str(shots / "desktop-l3-books.png"))

    # Monitor arm (L4): forgot g, then right, then judge the tool.
    page.goto(l4 + "#13")
    p = problem("week02-l4-arm")
    a = ref.arm(p)
    piece = page.locator('[data-piece="week02-l4-arm"]')
    expect(piece).to_contain_text(f"{a['m']:.1f} kg monitor sits {a['l']:.2f} m out")
    tab_to(page, "e.id === 'week02-l4-arm-m'")
    page.keyboard.type(num(a["mistakes"]["nog"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_contain_text("mass in kilograms times the reach")
    page.fill("#week02-l4-arm-m", num(a["M"]))
    page.keyboard.press("Enter")
    expect(piece.locator(".fb").nth(0)).to_have_text(ref.arm_lines(a)["right"])
    tab_to(page, "e.name === 'week02-l4-arm-v'")
    if a["tool"] != "right":
        page.keyboard.press("ArrowRight")                  # accept -> reject
    else:
        page.keyboard.press("Space")
    expect(piece.locator(".fb").nth(1)).to_have_class(re.compile(r"\bok\b"))
    page.screenshot(path=str(shots / "desktop-l4-arm.png"))

    # Sorter (L4): two answers survive a reload.
    page.goto(l4 + "#7")
    rows = page.locator('[data-piece="week02-l4-sorter"] .srow')
    rows.nth(0).get_by_role("button", name="Against").click()
    rows.nth(1).get_by_role("button", name="Adopt").click()
    page.reload()
    expect(rows.nth(0)).to_have_class(re.compile(r"\bright\b"))
    expect(rows.nth(1)).to_have_class(re.compile(r"\bwrong\b"))

    # Progress: resume, panel, export, reset, import.
    page.goto(l3)
    expect(page.locator(".deck-toast")).to_contain_text("Picked up at slide 18")
    page.keyboard.press("p")
    panel = page.locator("#progress-panel")
    expect(panel).to_be_visible()
    expect(panel).to_contain_text("Interactive pieces done here: 4 of 4")
    expect(panel).to_contain_text(f"Your problem number is {SEED}")
    page.screenshot(path=str(shots / "desktop-progress-panel.png"))
    # Tab and Shift+Tab cycle through the panel's buttons and never reach the slide behind it.
    inside = "document.getElementById('progress-panel').contains(document.activeElement)"
    active = "document.activeElement.textContent"
    names = panel.get_by_role("button").all_inner_texts()
    assert page.evaluate(active) == names[0], page.evaluate(active)
    seen = []
    for _ in range(len(names) + 2):
        page.keyboard.press("Tab")
        assert page.evaluate(inside), "Tab left the progress panel"
        seen.append(page.evaluate(active))
    assert seen[:len(names)] == names[1:] + names[:1], seen
    seen = []
    for _ in range(len(names) + 2):
        page.keyboard.press("Shift+Tab")
        assert page.evaluate(inside), "Shift+Tab left the progress panel"
        seen.append(page.evaluate(active))
    back = names[::-1]
    start = back.index(seen[0])
    assert seen[:len(names)] == back[start:] + back[:start], seen
    # Escape closes it and gives the focus back to the button that opened it.
    page.keyboard.press("Escape")
    expect(panel).to_be_hidden()
    page.evaluate("Deck.go(0)")
    tab_to(page, "!!e.closest('.deck-tools')")
    page.keyboard.press("Enter")
    expect(panel).to_be_visible()
    page.keyboard.press("Escape")
    expect(panel).to_be_hidden()
    assert page.evaluate("!!document.activeElement.closest('.deck-tools')"), page.evaluate(active)
    page.keyboard.press("p")
    with page.expect_download() as dl:
        panel.get_by_role("button", name="Export progress to a file").click()
    saved = shots / "progress-export.json"
    dl.value.save_as(saved)
    data = json.loads(saved.read_text())
    assert data["format"] == "me-en-372-progress" and data["seed"] == SEED, data
    assert all(data["pieces"][k]["done"] for k in ("week02-l3-belt", "week02-l3-critical", "week02-l3-shaft",
                                                   "week02-l3-books", "week02-l4-arm")), data["pieces"]
    # The reset confirmation says the problem number changes too.
    asked: list[str] = []
    page.once("dialog", lambda d: (asked.append(d.message), d.accept()))
    panel.get_by_role("button", name="Reset all progress").click()
    page.wait_for_load_state("load")
    page.wait_for_function("window.deckReady === true")
    assert asked and f"new problem number in place of {SEED}" in asked[0], asked
    after = page.evaluate(f"JSON.parse(localStorage.getItem('{KEY}'))")
    assert after["pieces"] == {} and after["decks"].get("week02-l3", {}).get("slide", 0) == 0, after
    page.keyboard.press("p")
    page.set_input_files("#progress-panel input[type=file]", str(saved))
    page.wait_for_function(f"(JSON.parse(localStorage.getItem('{KEY}')) || {{}}).seed === {SEED}")
    restored = page.evaluate(f"JSON.parse(localStorage.getItem('{KEY}'))")
    assert restored["pieces"]["week02-l3-shaft"]["done"], restored
    assert not errors, errors
    ctx.close()


def phone(browser, base: str, shots: Path):
    l3 = base + "weeks/week-02/slides/l3-shear-moment-pre-class.html"
    for name, vp in (("portrait", {"width": 390, "height": 844}), ("landscape", {"width": 844, "height": 390})):
        ctx = browser.new_context(viewport=vp, is_mobile=True, has_touch=True, device_scale_factor=2)
        offline(ctx, PORT)
        page = ctx.new_page()
        seed_store(page, base, seed=4321)
        page.goto(l3)
        expect(page.locator("html")).to_have_class(re.compile(r"\bdeck-pages\b"))
        assert page.locator(".slide").nth(20).is_visible(), "page view shows every slide"
        # A question slide's answer waits for its button.
        q = page.locator(".slide").nth(2)
        answer = q.locator(".frag.a").first
        expect(answer).to_be_hidden()
        q.locator(".step-btn").tap()
        expect(answer).to_be_visible()
        # Belt, by tapping.
        belt = page.locator('[data-piece="week02-l3-belt"]')
        belt.scroll_into_view_if_needed()
        belt.locator("label", has_text="shrink").tap()
        belt.locator("label", has_text="up").tap()
        expect(belt.locator(".fb")).to_contain_text("it shrinks from 165 to 105")
        page.locator(".slide").nth(13).screenshot(path=str(shots / f"phone-{name}-belt.png"))
        # Critical section, by tapping the diagram at the right section.
        p = problem("week02-l3-critical", seed=4321)
        c = ref.critical(p)
        secs = ref.sections(c)
        right = [s for s in secs if ref.verdict(c, s) == "right"][0]
        crit = page.locator('[data-piece="week02-l3-critical"]')
        # The drawing can be taller than a landscape phone's screen: bring its top into view.
        crit.locator("svg").evaluate("e => e.scrollIntoView({block: 'start'})")
        box = crit.locator("svg").bounding_box()
        x = box["x"] + (40 + 440 * right["x"] / c["L"]) * box["width"] / 520
        y = box["y"] + 68 * box["width"] / 520
        page.touchscreen.tap(x, y)
        crit.get_by_role("button", name="Check this section").tap()
        expect(crit.locator(".fb")).to_contain_text("Right.")
        page.locator(".slide").nth(15).screenshot(path=str(shots / f"phone-{name}-critical.png"))
        # Your own shaft, typed on the phone keyboard.
        s = ref.shaft(problem("week02-l3-shaft", seed=4321))
        shaft = page.locator('[data-piece="week02-l3-shaft"]')
        shaft.scroll_into_view_if_needed()
        page.fill("#week02-l3-shaft-ra", num(s["RA"]))
        shaft.get_by_role("button", name="Check").first.tap()
        expect(shaft.locator(".fb").nth(0)).to_contain_text("Right")
        page.locator(".slide").nth(16).screenshot(path=str(shots / f"phone-{name}-shaft.png"))
        # The progress panel opens from the button after the last slide.
        end = page.locator(".deck-end button")
        end.scroll_into_view_if_needed()
        end.tap()
        expect(page.locator("#progress-panel")).to_be_visible()
        expect(page.locator("#progress-panel")).to_contain_text("Your problem number is 4321")
        page.keyboard.press("Escape")
        expect(page.locator("#progress-panel")).to_be_hidden()
        ctx.close()


def no_scripts(browser, base: str, shots: Path):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, java_script_enabled=False)
    page = ctx.new_page()
    for deck, n in (("l3-shear-moment-pre-class.html", 21), ("l4-ai-in-engineering-pre-class.html", 15)):
        page.goto(base + "weeks/week-02/slides/" + deck)
        slides = page.locator(".slide")
        assert slides.count() == n, slides.count()
        for k in range(n):
            assert slides.nth(k).is_visible(), f"{deck}: slide {k + 1} hidden with scripts off"
        for frag in slides.locator(".frag.a").all()[:3]:
            assert frag.is_visible(), "answers show with scripts off"
        static = page.locator(".piece-static").first
        static.scroll_into_view_if_needed()
        assert static.is_visible()
        page.screenshot(path=str(shots / f"noscript-{deck[:2]}.png"))
    ctx.close()


def main() -> int:
    global PORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="/tmp/week02-shots")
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
