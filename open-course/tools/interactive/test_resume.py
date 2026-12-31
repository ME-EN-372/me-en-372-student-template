#!/usr/bin/env python3
"""Check the "pick up where you left off" note on course pages.

    mkdocs build -d /tmp/site            # from open-course/
    python tools/interactive/test_resume.py /tmp/site

Serves the built site locally and, in Chromium with an empty browser, checks
that the note is absent with nothing saved; points to the previous course
page after two pages; skips the page it is on; points to a presentation when
that was opened last; and is gone after the progress panel's reset. Exits 1
on a failure.
"""
import functools
import http.server
import sys
import threading

from playwright.sync_api import sync_playwright

site = sys.argv[1] if len(sys.argv) > 1 else "/tmp/site"


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=site))
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_address[1]}/"
failures = []


def check(label, ok):
    print(("ok   " if ok else "FAIL ") + label)
    if not ok:
        failures.append(label)


def note(page):
    loc = page.locator(".resume-note")
    return loc.inner_text() if loc.count() else ""


with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context()
    page = ctx.new_page()
    page.goto(base + "index.html")
    check("no note with nothing saved", note(page) == "")
    page.goto(base + "weeks/week-02/l3-internal-loads.html")
    check("no note on the first course page", note(page) == "")
    page.goto(base + "weeks/week-02/homework-1.html")
    check("second page points to the first", "L3" in note(page))
    page.goto(base + "index.html")
    check("home points to the last page opened", "Homework 1" in note(page))
    page.goto(base + "weeks/week-02/homework-1.html")
    check("a page does not point to itself", "L3" in note(page) and "Homework 1" not in note(page))
    page.goto(base + "weeks/week-02/slides/l3-shear-moment-pre-class.html#3")
    page.wait_for_timeout(500)
    page.goto(base + "index.html")
    check("home points to the presentation opened last", "slide 3" in note(page))
    page.goto(base + "weeks/week-02/slides/l3-shear-moment-pre-class.html")
    page.wait_for_function("window.deckReady === true")
    page.keyboard.press("p")
    page.once("dialog", lambda d: d.accept())
    page.locator("#progress-panel").get_by_role("button", name="Reset all progress").click()
    page.wait_for_load_state("load")
    page.wait_for_function("window.deckReady === true")
    page.goto(base + "index.html")
    check("no note after the progress panel's reset", note(page) == "")
    browser.close()
server.shutdown()
print(f"{len(failures)} failure(s)")
sys.exit(1 if failures else 0)
