# ME EN 372 Machine Design: open course

Lectures, homework with keys, finite element labs with tutorials and keys, a
product teardown project, and exams with keys, from ME EN 372 (Mechanical
System Design Fundamentals) at Brigham Young University. The course follows
Shigley's *Mechanical Engineering Design*.

**Status:** not published. The site will be served with GitHub Pages at
<https://me-en-372.github.io/me-en-372-student-template/> once the instructor
turns Pages on. Until then, build it locally (below).

## Where this sits in the repository

This repository is also the template every student repository is made from.
Its `main` branch is the student template and stays exactly that. The course
lives only on the `open-course` branch, in this `open-course/` folder, so
nothing here reaches a student repository. Work on the course happens in pull
requests into `open-course`.

## Two editions

| Edition | Where it is | Changes? |
|---|---|---|
| Fall 2026, as taught | The tag [`fall-2026-as-taught`](https://github.com/ME-EN-372/me-en-372-student-template/tree/fall-2026-as-taught/open-course) | Never. It is the course as students received it, filtered for publication. |
| Revised | The `open-course` branch | Yes, page by page, through pull requests |

The revised edition starts as an exact copy of the as-taught one. A page
changes only through a pull request, and its row in the review ledger
([`ledger/`](ledger/)) moves from `fall-2026` to `revised`.
`git diff fall-2026-as-taught open-course -- open-course/docs/weeks/week-02`
shows what changed in a week. Every page shows its edition and review status
at the top.

## Layout

| Path | What it holds |
|---|---|
| `docs/weeks/week-NN/` | One week. Revised weeks follow [the model week](docs/weeks/week-02/index.md): a week page, one page per lecture, homework and key, lab handout and key, presentations, figures, and a script that rechecks every number |
| `docs/course/` | Course-wide pages: AI-use policy, notation, schedule |
| `docs/labs/`, `docs/activities/` | Thursday lab handouts and keys, hands-on activities (as taught, until revised) |
| `docs/assessments/`, `docs/pages/` | Exams, practice exams, rubrics; course pages from Fall 2026 |
| `gitbuilding/<slug>/` | Step-by-step tutorials, built with GitBuilding and served at `/<slug>/` |
| `ledger/` | The review ledger, one CSV per area: one row per page with its edition, last change, and who has checked it |
| `hooks/`, `tools/` | The site hook that shows page status and week plans, and the checker |
| `mkdocs.yml` | Site configuration (MkDocs Material) |
| `pages-workflow.yml` | The Pages workflow, inactive until it is moved into `.github/workflows/` |

## Build it locally

```bash
cd open-course
pip install -r requirements.txt
python tools/check_open_course.py
mkdocs serve
```

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. It says where each kind of
information lives, how a page is reviewed, and what never goes in this
repository.

## License (proposed)

Course content in this folder: CC BY 4.0 ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)).
Code in this folder (figure scripts, checks, the site hook): MIT
([LICENSE-CODE.md](LICENSE-CODE.md)). Both are marked proposed until the
instructor confirms that BYU allows it. The student template on `main` keeps
its own terms in `TEMPLATE-LICENSE.md`. Third-party images keep their own
licenses, credited where they appear. The BYU name and marks are not licensed.
