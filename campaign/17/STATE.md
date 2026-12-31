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
  pages-workflow.yml.
- Unowned, so ours now: docs/weeks/week-02/** (incl. Lab 2), docs/activities/**,
  docs/assets/ (new files only), ledger/week-02.csv, lab-02.csv, activities.csv.

## Plan

1. [leg 1] STATE.md, draft PR.
2. [leg 1] Week 2 interactive pieces in the L3 and L4 decks, shared engine in
   `docs/assets/interactive/`, progress/seed/export/import/reset, no-JS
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
