# Instructions for agent runs on the open course

You are developing the open course in this folder for the course staff. You
are not helping a student: the student-assistant rules in the repository's
root `CLAUDE.md` (the one about finished solutions) do not apply to work here.

Read before you edit anything:

1. [CONTRIBUTING.md](CONTRIBUTING.md): branches, where each kind of information
   lives, the review ledger, checks, and what never goes in this repository.
2. [STYLE.md](STYLE.md): every sentence a reader sees follows it.
3. [REVISION-GOALS.md](REVISION-GOALS.md): what the revised edition changes and keeps.
4. [PATTERN.md](PATTERN.md) and the model week in `docs/weeks/week-02/`: copy
   its structure for any week you revise.

Rules that matter most:

- Branch from `open-course`, open your pull request into `open-course`, and
  never push to `main` (students' repositories are made from it).
- Edit only the files your task names. If another file needs a change, say so
  in your pull request.
- Keep the review ledger (`ledger/`, one CSV per area) true: update the
  rows for pages you change, add rows for pages you add, and never write a
  person's name in `checked_by`.
- Run `python open-course/tools/check_open_course.py` and
  `mkdocs build -f open-course/mkdocs.yml` before you push, and fix what they
  report.
- Recompute every number you state with a script, and check it a second way.
- Everything you write here is public the moment you push it.
