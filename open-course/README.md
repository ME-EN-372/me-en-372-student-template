# ME EN 372 Machine Design: open course

ME EN 372, Mechanical System Design Fundamentals, is a junior machine design
course at Brigham Young University (BYU). It follows Shigley's *Mechanical
Engineering Design*. This folder holds the course as an open course: lectures
with interactive presentations, homework keys, Thursday finite element labs
with step-by-step tutorials and keys, and a product teardown project.

**Status:** draft, still being revised. The site is at
<https://me-en-372.github.io/me-en-372-student-template/>. To build it
locally, see below.

## Build it

```bash
cd open-course
pip install -r requirements.txt
python tools/check_open_course.py   # page and ledger checks; must report 0 errors
mkdocs serve                        # the site, at http://127.0.0.1:8000/
```

The step-by-step tutorials are built separately. Each tutorial,
`gitbuilding/<slug>/`, is one GitBuilding project: run `gitbuilding build-html`
inside its folder to build it, or `gitbuilding serve` to preview it. To build
them all into one site, run `python build_site.py --skip-pdf --skip-bom-check`
in `gitbuilding/`, as [`pages.yml`](../.github/workflows/pages.yml) does on
every push to `open-course`.

## Adapt it

Fork the repository with all its branches and work on `open-course`.
[Reusing and adapting the course](docs/instructors/adapt.md) says what to
change first, how to publish your copy, and what each part needs.

## Where this sits in the repository

This repository is also the template every student repository is made from.
Its `main` branch is the student template and stays exactly that. The course
lives only on the `open-course` branch, in this `open-course/` folder, so
nothing here reaches a student repository. Work on the course happens in pull
requests into `open-course`.

## Two editions

| Edition | Where it is | Changes? |
|---|---|---|
| Fall 2026, as taught | The tag [`fall-2026-as-taught`](https://github.com/ME-EN-372/me-en-372-student-template/tree/fall-2026-as-taught/open-course) | Never. It is the course's pages as they stood in Fall 2026, filtered for publication. Several labs ran differently from their handouts; [the home page](docs/index.md#two-editions) says how. |
| Revised | The `open-course` branch | Yes, page by page, through pull requests |

The revised edition started as an exact copy of the as-taught one. A page
changes only through a pull request, and its row in the review ledger
([`ledger/`](ledger/)) moves from `fall-2026` to `revised`.
`git diff fall-2026-as-taught open-course -- open-course/docs/weeks/week-02`
shows what changed in a week. Every page shows its edition and review status
at the top.

## Layout

| Path | What it holds |
|---|---|
| `docs/weeks/week-NN/` | One week. Revised weeks follow [the model week](docs/weeks/week-02/index.md): a week page, one page per lecture, homework and key, lab handout and key, presentations, figures, and a script that rechecks every number |
| `docs/weeks/index.md`, `docs/topics/` | The course by week and by topic |
| `docs/course/` | Course-wide pages: syllabus, AI-use policy, notation, schedule |
| `docs/project/` | The product teardown project: assignments, selection sheet, rubric |
| `docs/labs/`, `docs/activities/` | The lab write-up rubric and hands-on activities |
| `docs/assessments/` | Course rubrics, and the exam material the open copy holds |
| `docs/instructors/` | Pages for instructors: adapting the course, how it was made, licenses, review status |
| `gitbuilding/<slug>/` | Step-by-step tutorials, built with GitBuilding and served at `/<slug>/` |
| `ledger/` | The review ledger, one CSV per area: one row per page with its edition, last change, and who has checked it |
| `hooks/`, `tools/` | The site hook that shows page status and week plans, and the checker |
| `scripts/` | The math helper the tutorial build uses |
| `everyday-examples/` | Everyday examples of each topic, with credited photographs |
| `paper/` | A draft paper about the course for the Journal of Open Source Education, and the script that counts its numbers |
| `mkdocs.yml` | Site configuration (MkDocs Material) |
| `../.github/workflows/pages.yml` | Builds and publishes the site on every push to `open-course` |

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. It says how to report a
problem, where each kind of information lives, how a page is reviewed, and
what never goes in this repository.

## License (proposed)

Course content in this folder: CC BY 4.0 ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)).
Code in this folder (figure scripts, checks, the site hook): MIT
([LICENSE-CODE.md](LICENSE-CODE.md)). Both are marked PROPOSED until the
instructor confirms that BYU allows it. The student template on `main` keeps
its own terms in `TEMPLATE-LICENSE.md`. Third-party images keep their own
licenses, credited where they appear. The BYU name and marks are not licensed.

## Citing

[CITATION.cff](CITATION.cff) holds the citation metadata.
