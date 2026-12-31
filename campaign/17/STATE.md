# Campaign 17 state: interactive slides, demo videos, one home, putting it together

Goal (issue #17, first comment by sgbaird): a student with no BYU account can
open the open course, work through it alone with interactive lectures, and
pick up where they left off. Done when parts 1 to 5 of the goal comment are
finished and checked.

## How to tell it is met

1. Week 2 presentations carry 3 to 5 interactive pieces (predict or decide),
   each keyboard- and phone-usable, readable with scripts off, saved in the
   browser with export/import/reset, seeded per student, every seed checked,
   numbers checked against `check_week02.py`, Playwright screenshots posted.
   JS vs PyScript/Pyodide compared (phone-speed load time, offline, code per
   week). Pattern written in `open-course/PATTERN.md`. Every merged week then
   gets pieces the same way.
2. `open-course/docs/instructors/hosting-options.md`: one page, sources dated,
   one recommendation.
3. `open-course/docs/instructors/assistant-options.md`: 2 or 3 designs, costs
   at 50/500/5,000 students, one recommendation. Nothing deployed.
4. Chalk and taffy videos embedded (one question before each) on the page that
   teaches the idea; photoelasticity clips when their links appear in #17;
   `open-course/docs/instructors/demos-to-film.md` with 5-minute shot lists
   (at least foam beam with marker lines, plastic ruler deflection vs hand calc).
5. The nine runs' PRs (#7 to #15's branches) each read, built, checked, cold
   read (#16) findings settled, merged into `open-course`. Then a whole-course
   read as a student: contradictions, repeats, notation, dead links, every
   homework and lab has its key linked. No Pages, no release, no paper submit.

## Branch and PR (read this, future legs)

- PR head: `claude/issue-17-20261231-1303`, base `open-course`. Each leg's
  action branch starts from the last leg's branch; push your commits to your
  own branch AND fast-forward the PR head:
  `git push origin HEAD:claude/issue-17-20261231-1303` (after 60 min use the
  x-access-token URL with GH_JOB_TOKEN).
- Never touch `main`. `campaign/17/` lives at the repo root, outside the
  course folder; remove it in the final merge.
- Leg 1 found the action had cut the branch from `main`; it was reset onto
  `origin/open-course` before the first commit.

## Ownership (until each run's PR merges or its run ends, about 19:05 UTC Dec 31)

- #7 weeks 1,3,4; #8 weeks 5-7; #9 weeks 8-10; #10 weeks 11-13; #11 weeks 14-15
  (+ week-15/lab); #12 FEA labs 1,3,5,8,11,12,13 + docs/labs/**; #13
  docs/project/** + labs 4,7,9,10,14; #14 docs/assessments/**, docs/course/**
  (notation); #15 paper/, README, CONTRIBUTING, CITATION, LICENSE-*,
  docs/index.md, docs/weeks/index.md, docs/topics/index.md, docs/instructors/**,
  ledger site/weeks/topics/instructors. #16 cold read, pushes nothing.
- The runs were told nobody edits mkdocs.yml, hooks/, tools/, requirements.txt,
  pages-workflow.yml. This campaign does edit tools/, mkdocs.yml and
  gitbuilding/build_site.py (shared infrastructure nobody owns).
- Unowned, so ours now: docs/weeks/week-02/** (incl. Lab 2), docs/activities/**,
  docs/assets/ (new files only), ledger/week-02.csv, lab-02.csv, activities.csv.

## Steering from sgbaird (read the thread every hour)

- 13:34 UTC Dec 31: Pages is ON at https://me-en-372.github.io/me-en-372-student-template/
  and rebuilds on every push to `open-course` (`.github/workflows/pages.yml`),
  so whatever merges is live within minutes: check first. Ignore "do not turn
  on Pages". The everyday-examples guide and `scripts/math_markdown.py` were
  added. List anything else a page needs that is missing, in the thread.
  Fix the two broken links (week-07 lectures -> /lab-07-combined-loading/,
  Lab 11 tutorial -> 02-stage-b-part-1-...html) and add a link check to the
  site build. PR #25 edits README.md and adapt.md: keep the new wording about
  the live site. Photoelasticity links will follow in the thread.

## Plan

1. [leg 1] STATE.md, draft PR.
2. [leg 1] Week 2 interactive pieces in the L3 and L4 decks, shared engine in
   `docs/assets/deck/`, progress/seed/export/import/reset, no-JS
   fallback, Playwright tests + screenshots, seed sweep checked by a script.
3. [leg 1] JS vs Pyodide/PyScript measurement (throttled load, offline, LOC).
4. [leg 1] Drafts of hosting-options, assistant-options, demos-to-film in
   `campaign/17/drafts/` (docs/instructors is #15's until its run ends).
5. [leg 1] Chalk/taffy embeds on the activities page and Lab 2.
6. [leg 2+] Move drafts into docs/instructors with ledger rows. Review and
   merge the nine PRs as they become ready. Add pieces to each merged week.
7. [late legs] Whole-course read; dead links; keys linked; remove campaign/17.

## Log

- Leg 1 (2026-12-31, from 13:03 UTC): started.
- Leg 1 done and checked (branch at or after 0d9b36e):
  - Shared deck engine `docs/assets/deck/deck.js|css`: slide view, page view
    (phones; also the layout with scripts off), progress in localStorage key
    `me-en-372-open-course` with export/import/reset, problem number 0-9999,
    resume toast, `Deck.piece()` API. The progress button sits on the title
    slide and after the last slide (a floating one covered text on phones).
  - Week 2 pieces in `docs/weeks/week-02/slides/week02-pieces.js`: L3 belt
    (predict), critical section (seeded, decide), own shaft (seeded), books
    (predict); L4 arm tool check (seeded, decide), sorter (saved).
  - `check_week02.py`: 80 checks, 0 mismatches, incl. all 10,000 seeds and a
    Node-vs-Python comparison (`checks/week02_pieces_ref.py`, `dump_pieces.js`).
  - `checks/test_week02_pieces.py` (Playwright): desktop keyboard, phone touch
    portrait+landscape, scripts off, offline: all pass.
  - Runtime comparison in PATTERN.md ("Interactive pieces"), from
    `tools/interactive/measure_runtimes.py`: JS 0.6 s / 0.04 MB on a phone,
    Pyodide 38.8 s / 6.25 MB, PyScript+Pyodide 39.7 s, PyScript+MicroPython
    2.4 s / 0.24 MB; Python runtimes fail offline. Decision: plain JS.
  - Course pages show "Pick up where you left off" (`docs/javascripts/progress.js`).
  - Chalk and taffy clips embedded (question first, answer collapsed) on
    `weeks/week-02/lab-2.md` and `activities/chalk-tootsie-roll-failure-lab.md`.
  - Drafts in `campaign/17/drafts/`: hosting-options.md (recommends GitHub
    Pages; Material for MkDocs ends 2027-05-05, Zensical lacks hooks),
    assistant-options.md + assistant_costs.py (prices checked against the live
    pricing page 2026-12-31; Claude Sonnet 5.6 exists), demos-to-film.md.
  - Link check: `tools/check_links.py`, run by `gitbuilding/build_site.py` at
    the end of a full build (the Pages workflow's tutorial step), so a broken
    link fails the deploy. Found 77 broken; fixed 31 (site-absolute tutorial
    links made relative in build_site.py, GitBuilding "missing" links in
    unowned tutorials, ruler-buckling PDF links). The other 46 are listed in
    `tools/known-broken-links.txt` with reasons (files owned by #19, #21,
    #22, #24, #27, plus two files missing from the repo, asked for in the
    thread). Fresh CI-style build: 0 broken, 46 known.
- Leg 1 checks to rerun before any merge: `python tools/check_open_course.py`,
  `python docs/weeks/week-02/checks/check_week02.py`,
  `python docs/weeks/week-02/checks/test_week02_pieces.py`, and the full
  build `mkdocs build -d ../_site && (cd gitbuilding && python build_site.py
  --skip-pdf --skip-bom-check)` in a scratch copy (the build writes `_site/`
  folders that are not gitignored).
