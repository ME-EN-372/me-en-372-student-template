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
| `slides/*.html` | The as-taught presentation, revised concept first, engine (head, CSS, closing script) unchanged. Every question keeps its click-to-reveal answer. Figure paths become `../../../assets/figures/`; copy `vendor/` beside the deck and any new figure into `docs/assets/figures/`. |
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
```

Also: every Shigley mention is a deep link with the section and printed page
beside it. Take the links from `course/shigley-links.md` on this repository's
`main` branch (`git show origin/main:course/shigley-links.md`). Name an
equation number only when you have checked it; otherwise cite the section and
page. The links open BYU's licensed copy, so the section and page are what
every other reader uses.

## Three pitfalls hit in Week 2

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
