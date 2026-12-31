# Contributing to the open course

Corrections and improvements are welcome from anyone: an instructor adapting
the course, a student who found an error, or an AI agent run working for the
course staff. The same rules apply to all of them.

## Report a problem or ask a question

Open an issue on the
[repository](https://github.com/ME-EN-372/me-en-372-student-template/issues)
with the page's address and what is wrong, or with your question about using
or adapting the course. Everything in an issue is public, so leave out
student names, grades and anything else from the list at the end of this
page.

## Before you change a page

Read [STYLE.md](STYLE.md), [REVISION-GOALS.md](REVISION-GOALS.md) and the
model week ([`docs/weeks/week-02/`](docs/weeks/week-02/index.md), with its
[PATTERN.md](PATTERN.md)).

## How a change gets in

1. Branch from `open-course` (never from `main`, which is the student
   template). Name the branch after the work, for example
   `revise/weeks-03-05`. From outside the course team, fork the repository
   with all its branches first.
2. Change only the files your task names (from outside the team, the pages
   your fix needs). Two pull requests never edit the same file; if you need a
   change in a file someone else owns, say so in your pull request instead.
3. Update your pages' rows in the review ledger, `ledger/` (below).
4. Run `python open-course/tools/check_open_course.py` and fix every error.
   Build the site with `mkdocs build -f open-course/mkdocs.yml` and fix any
   warning your pages cause.
5. Open a pull request into `open-course`. Say what changed and why, which
   revision goals it serves, and how every number was checked.

## One home for each kind of information

Each fact is written in one place. Everything else links to it.

| Kind of information | Its home | Everywhere else |
|---|---|---|
| When classes meet and what is due | The week page's front matter (`docs/weeks/week-NN/index.md`); the site renders it on that page and in the course schedule | Never restate a day, time or deadline in prose |
| Course policies: grading, late work, collaboration, AI use, exam rules | The syllabus and `docs/course/ai-use-policy.md` | Link the section |
| Symbols, units and sign conventions | `docs/course/notation.md` | Define a symbol at first use with the same letter and meaning, and link the notation page |
| Equations allowed on exams | The equation sheet | A lecture page may derive an equation, using the sheet's symbols |
| Software click paths | The lab's GitBuilding tutorial (`gitbuilding/<slug>/`) | The handout links the tutorial and holds the purpose, the decisions and the deliverable |
| Project expectations | One project brief and one rubric | Week pages link them |
| Exam format, length and coverage | The exams page | Week pages link it |
| Points for one assignment | That assignment's page | The syllabus holds only the category weights |
| Who checked a page, and when | The review ledger, `ledger/*.csv` | Pages show it automatically; never write it on a page |
| Credits and licenses | The credit line beside each item, and the license files | |

## The review ledger

The ledger has one row per page a reader can open (MkDocs pages,
presentations, tutorial pages). It is split into one CSV file per area so that
two pull requests revising different areas never edit the same file. The
checker decides the file from the page's path:

| Pages | Ledger file |
|---|---|
| A week's lab pages: `docs/weeks/week-NN/lab-*.md` and `docs/weeks/week-NN/lab/` | `ledger/lab-NN.csv`, NN being the week's number |
| The rest of `docs/weeks/week-NN/` | `ledger/week-NN.csv` |
| A lab's tutorial, `gitbuilding/lab-NN-*/` | `ledger/lab-NN.csv`, NN being the lab's number |
| The other `gitbuilding/` tutorials | `ledger/tutorials.csv` |
| Any other folder under `docs/`, such as `docs/course/`, `docs/labs/` or the "By week" page `docs/weeks/index.md` | The file named after the folder: `ledger/course.csv`, `ledger/labs.csv`, `ledger/weeks.csv` |
| Pages directly in `docs/` | `ledger/site.csv` |

A new page needs a new row in its area's file; the checker reports a page
with no row, a row with no page, and a row in the wrong file. The columns:

| Column | Meaning |
|---|---|
| `path` | The file, relative to `open-course/` |
| `edition` | `fall-2026` (unchanged since the as-taught tag) or `revised` |
| `last_change` | Date of the last change that matters to a reader (YYYY-MM-DD) |
| `change_ref` | The pull request that made it (required for `revised`) |
| `checked_by` | `AI only`, or the name of the person who read and approved the page as it now stands |
| `checked_on` | The date of that person's check (empty for `AI only`) |
| `evidence` | A link to that person's own review or comment in this repository saying they checked the page (empty for `AI only`) |

Rules:

- **An agent never writes a person's name in `checked_by`.** Only the person,
  or someone recording that person's review with a link to it, may.
- A page changed after its check goes back to `AI only`: the check covered
  the old text.
- `AI only` means no person has checked the page as it now stands, whoever
  drafted it. An agent that reviewed a page still leaves `AI only`.
- New pages get a row; deleted pages lose theirs. The checker fails otherwise.

## Every number is checked twice

A revised week has `docs/weeks/week-NN/checks/check_weekNN.py`, which
recomputes every number stated in the week and exits non-zero on a mismatch.
Check each result a second way as well: equilibrium of the whole part, the area
under the shear diagram against the change in moment, units, a limiting case.
A finite element result is checked against a hand calculation and an
independent run (CalculiX, `sudo apt-get install calculix-ccx`, or Ansys).
Say in the pull request what was checked and how.

## Figures

Figures of physical parts come from real computer-aided design (CAD) models
(CadQuery or another CAD tool), with the model file and the script beside the image. Diagrams
(free bodies, shear and moment diagrams, Mohr's circles) are drawn with
matplotlib. No sentence is drawn into an image: captions are text under the
image, followed by a credit line naming the script or the source and license.

## Never put in this repository

It is public, and so is every issue and pull request.

- Student names, grades, comments or work, or anything that identifies a student.
- Material from other instructors' courses, including exam problems and slides.
- Exam papers or keys marked as held back, and material for the third exam and its review.
- Text, figures, tables or problems copied from a textbook. Cite the section and page instead.
- Passwords, tokens, or links into the university's learning management system or file storage.
- Links to private repositories.

If a task seems to need something from that list, leave it out, say so in the
pull request, and carry on with the rest.
