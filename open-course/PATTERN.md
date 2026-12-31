# Rebuilding a week: the pattern

Rebuild each week the way Week 2 was rebuilt. Read [STYLE.md](STYLE.md) first;
it governs every sentence. Paths below are inside `open-course/`. Write only
the files below, under `docs/weeks/week-NN/` unless stated, and only for the
weeks your task names.

## Files and what each must contain

| File | Must contain |
|---|---|
| `index.md` | The front matter below, then two or three outcomes in plain words, the Shigley reading for each lecture (section, printed page, deep link), and one line each linking the lecture pages, presentations, homework, key, lab and key. No dates, times or deadlines in the body. |
| `l<N>-<slug>.md`, one per lecture | Concept first: a few lines on what the student already knows (with the Shigley link), then the idea (what it is, why a designer needs it), the equations with every symbol defined and when they apply, then two worked examples, three "check yourself" questions with answers in `??? note "Answer"` blocks, and an equation summary table (name, equation, used for, applies when). |
| worked examples | Each: a figure from a real CAD model, given values, a solution in numbered lines with LaTeX, and the critical result named. A different object and different supports or loads from every homework problem. |
| `homework-<k>.md` | Three or four problems, points and a time estimate on each. Ask the engineering question; no a/b/c/d ladder. Every value the problem needs is given, or the problem says the student chooses and states it. One problem in the full structured format (Given, Find, Sketch, Assumptions, Equations, Solve, Sanity check). |
| `homework-<k>-key.md` | Per problem: the answer first, each assumption with the quoted problem sentence that allows it, numbered solution lines, a sanity check done a second way, figures, and a points checklist. If an assumption has no sentence to quote, fix the problem, not the key. |
| `lab-<n>.md` (already in the week folder, as taught) | Purpose, the hand calculations, the steps each with a one-line reason, at least one open decision with the criteria (not the answer), the deliverable marked required, and the scoring. Clicks live only in the GitBuilding tutorial; link it. |
| `lab-<n>-key.md` | Reference numbers (hand, the as-taught software run, any independent check), the acceptable answers to the open decision, the explanation full marks need, and common errors. |
| `slides/*.html` | The as-taught presentation, revised concept first, engine (head, CSS, closing script) unchanged until the deck gets interactive pieces; then it loads the shared engine instead (see "Interactive pieces" below). Every question keeps its click-to-reveal answer. Figure paths become `../../../assets/figures/`; copy `vendor/` beside the deck and any new figure into `docs/assets/figures/`. |
| `figures/` | Every new figure and the script that made it; STEP and STL beside each CAD render. No sentences drawn into images. |
| `checks/check_week<NN>.py` | Recomputes every number stated in the week, finds the line in the page that states it, compares, checks a second way where cheap, exits non-zero on a mismatch. |
| `docs/course/notation.md` | The one home for symbols. Define a symbol at first use with the same letter and meaning, and link this page. Only the run that owns it edits it: propose a new symbol or collision in your pull request description. |
| Deletions and the ledger | Delete the as-taught files your rebuild replaces in the same pull request, and list them in its description. Remove their rows from the review ledger (`ledger/`), add rows for new pages, and mark the pages you changed `revised`. |

Front matter schema (the site hook renders it as the week's table; it is the
only place a day, time or deadline appears):

```yaml
---
week: 2
title: Internal loads and shear and moment diagrams; AI in engineering
as_taught: Mon Sep 7 to Fri Sep 11, 2026
meetings:
  - {day: Wed, item: "L3: internal loads, shear and moment diagrams", page: l3-internal-loads.md}
due:
  - {day: Fri, time: "17:00", item: "Homework 1", page: homework-1.md, required: true}
---
```

A deliverable due in the following week (a lab report) goes in that week's
`due` list, and the handout links that week's page.

## Checks to run before you stop

```bash
cd open-course
pip install -r requirements.txt                                   # once
python docs/weeks/week-NN/checks/check_weekNN.py                  # every number, exit 0
python tools/check_open_course.py                                 # no errors
mkdocs build                                                      # read every warning your pages cause
mkdocs build -d ../_site && (cd gitbuilding && python build_site.py --skip-pdf --skip-bom-check)
                                                                  # ends with tools/check_links.py: no broken links
```

Also: every Shigley mention is a deep link with the section and printed page
beside it. Take the links from `course/shigley-links.md` on this repository's
`main` branch (`git show origin/main:course/shigley-links.md`). Name an
equation number only when you have checked it; otherwise cite the section and
page. The links open BYU's licensed copy, so the section and page are what
every other reader uses.

## Pitfalls hit in Week 2

1. **Equation numbers disagree between as-taught pages.** One key cited
   $dV/dx = q$ as Eq. (3-4); in the book, (3-3) gives $q$ and (3-4) gives $V$.
   Say "Eq. (3-3)" only for $q = dV/dx$, and do not copy an equation number
   from an as-taught page without checking it.
2. **Reused figures carry old notation and give answers away.** The as-taught
   figures labelled the principal angle $\theta_p$ (Shigley writes $\phi_p$),
   the axial load $P$ (the notation page says $F$), and the crank figure printed
   $T = FL$. Regenerate from the script with the labels fixed rather than
   copying the PNG.
3. **CadQuery on a machine with no display.** `pip install cadquery` can
   succeed and the import still fail on `libGL.so.1` or `libX11.so.6`; on
   Ubuntu, `sudo apt-get install -y libgl1 libx11-6` fixes it. In the
   matplotlib render, split long triangles and put all parts in one
   collection, or the depth sort draws far faces over near ones.
4. **CalculiX on several threads gave a wrong answer once.** One of three
   full-mesh runs of the Lab 2 bar on 4 threads reported a false 122 MPa peak
   inside the bar. `checks/ccx_lab2_torsion.py` runs on one thread
   (`OMP_NUM_THREADS=1`); do the same. On Ubuntu, install it with
   `sudo apt-get install -y calculix-ccx`.

## Interactive pieces

Week 2's presentations are the model: four pieces in
`l3-shear-moment-pre-class.html` and two in `l4-ai-in-engineering-pre-class.html`.
Each asks for a prediction or a decision before it shows anything.

| File | Holds |
|---|---|
| `docs/assets/deck/deck.js`, `deck.css` | The shared engine: slide view, page view (phones, and the layout with scripts off), saved progress with export, import and reset, the student's problem number, and `Deck.piece()`. Load it; do not copy it into a week. |
| `slides/weekNN-pieces.js` | The week's pieces: the generators first, with no page access so Node can run them, then one `Deck.piece("weekNN-lK-name", init)` per piece. |
| `checks/weekNN_pieces_ref.py`, `checks/dump_pieces.js` | The generators again in Python, and a script that prints the JavaScript's numbers for every problem number, so the check can compare the two. |
| `checks/check_weekNN_pieces.py` | Checks each piece's fixed numbers against the slide that states them, and all 10,000 problem numbers: equilibrium, the answer found a second way, one right answer, and every wrong answer a hint names kept clear of it. `check_weekNN.py` runs it at its end, so one command checks the week (Week 2 keeps these checks inside `check_week02.py`). |
| `checks/test_weekNN_pieces.py` | Playwright: desktop by keyboard only, a phone by touch in both orientations, scripts off, and offline. |

A deck with pieces loads the engine in place of its inline script: copy the
`<html data-deck="...">` tag, the stylesheet link and short script after the
deck's own style block, and the two script tags before `</body>` from a Week 2
deck. A piece is a slide body like this:

```html
<div class="body piece" data-piece="week02-l3-belt">
  <div class="piece-static">The slide without scripts: a figure and a sentence.</div>
  <div class="slot live-only" data-slot="controls"></div>
  <div class="frag a">The answer, revealed by a click as on every question slide.</div>
</div>
```

Rules for a piece:

1. It asks for a prediction or a decision first, and the rest stays locked until the student gives one.
2. Every control works by keyboard alone and by touch on a phone 390 pixels wide.
3. The slide still teaches without it: the static fallback and the click-to-reveal answer stay. With scripts off, equations show as LaTeX source.
4. A seeded problem takes its numbers from `api.problem()`, which mixes the student's saved number (0 to 9999) with the piece's name. Draw values that are exact in binary, so JavaScript and Python agree to the last digit, and redraw, a fixed number of times, any draw whose answer is ambiguous or whose wrong answers land near the right one.
5. Progress stays in the student's browser (the `localStorage` key `me-en-372-open-course`). No accounts, no analytics, no requests to other sites.

**Plain JavaScript, not Python in the page.** `tools/interactive/measure_runtimes.py`
loads four pages that compute the same seeded shaft, and the Week 2 L3 deck, in
Chromium with an empty cache on a phone-speed connection (150 ms round trip,
1.6 Mbit/s down, processor slowed four times), takes the median of three
runs, then loads each once more from the cache. Measured 2026-12-31:

| Page | Phone, first visit | Phone, cached | Downloaded before it works | With no internet |
|---|---|---|---|---|
| Plain JavaScript | 0.6 s | 0.03 s | 0.04 MB | works |
| Pyodide 314.0.8 | 38.8 s | 6.6 s | 6.25 MB | fails |
| PyScript 0.7.31 on Pyodide | 39.7 s | 6.8 s | 6.31 MB | fails |
| PyScript 0.7.31 on MicroPython | 2.4 s | 0.2 s | 0.24 MB | fails |
| Week 2 L3 deck, four pieces working | 3.2 s | 0.14 s | 0.44 MB | works |

The Python runtimes load from a content delivery network, so a copy of the
course opened without internet loses its pieces.

Code per week, counted on all 15 weeks on 2026-12-31 (lines that are not
blank): a week's `weekNN-pieces.js` runs 341 to 814 lines, median 449, and
19 to 47 KB. Every deck shares the engine, 514 lines of JavaScript and 128 of
CSS (33 KB), which the browser keeps after the first deck. Python in the page
would save only the Python copy of the generators that the checks keep
(`checks/weekNN_pieces_ref.py`, 50 to 202 lines a week); the page code is the
same length in either language. The pieces do arithmetic, so Python adds
nothing a student sees, and the checks stay in Python. Use Pyodide only for a piece that needs NumPy or SciPy in the page,
and load it when the student opens that piece.

## Demonstration clips

A clip goes on the page that teaches its idea, after a question the student
answers before playing it, as on the [Lab 2 page](docs/weeks/week-02/lab-2.md).
Put the YouTube player (the `youtube-nocookie.com` address, `loading="lazy"`)
inside a closed `<details class="demo-video" markdown>` block, so nothing loads
from YouTube until the student opens it, with a line under the player that
says anything unusual about the clip and links it on YouTube. The answer
follows in a `??? note "Answer"` block.
