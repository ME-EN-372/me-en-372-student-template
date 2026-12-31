Campaign #17, first merge: everything finished on #18 so far, without `campaign/17/`. #18 stays open as the campaign's working pull request.

What a student gets on the live site once this merges:

- **Week 2 lectures are interactive.** Six pieces in the L3 and L4 presentations each ask for a prediction or a decision before showing anything. Three are seeded from the student's own problem number (0 to 9999).
- **Progress stays in the browser.** The presentations remember the last slide and every answer, with export, import and reset. Course pages offer "pick up where you left off". There are no accounts and no analytics.
- **It works on a phone and with scripts off.** On a phone the presentations read as one page. With scripts off, each piece keeps a static figure and its click-to-reveal answer.
- **Pages load nothing from other sites** except a YouTube clip the student opens and the repository's star count from GitHub's API. MathJax 3.2.2 is served from `docs/assets/vendor/mathjax/`, and pages use the reader's own fonts.
- **The chalk and taffy clips** are on the Lab 2 page and the chalk activity, each with a question to answer first.
- **The hands-on activities index**, where Week 1 sends new students, says what each activity asks, where the course teaches it and how long it takes, and links its tutorial.
- **31 broken links are fixed.** The site build now runs a link check (`tools/check_links.py`, called at the end of `gitbuilding/build_site.py`), so a new broken link stops the deploy. Links already known to be broken are listed in `tools/known-broken-links.txt` with the reason and the owner. The check warns when a line there matches nothing, so the list shrinks as fixes merge.

Checked on this tree:

- `python open-course/tools/check_open_course.py`: 0 errors
- `python open-course/docs/weeks/week-02/checks/check_week02.py`: 80 checks, 0 mismatches, including all 10,000 problem numbers and the JavaScript against the Python copy of the generators
- `python open-course/docs/weeks/week-02/checks/test_week02_pieces.py` (Playwright, Chromium): desktop by keyboard, phone by touch in both orientations, scripts off, and offline all pass
- Full build as the Pages workflow runs it, in a scratch copy: `mkdocs build -d ../_site`, then `python build_site.py --skip-pdf --skip-bom-check` in `gitbuilding/`. All 44 tutorials build, and the link check reports 0 broken and the known ones listed.

Measured (`tools/interactive/measure_runtimes.py`, Chromium, phone-speed connection): plain JavaScript pages work in 0.6 s on a first visit and offline. Pyodide takes 38.8 s and fails offline. `PATTERN.md` ("Interactive pieces") has the table and the rules for adding pieces to another week.

Review ledger: changed and new pages are `revised`, and `checked_by` stays `AI only`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
