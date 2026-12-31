You are doing a student's cold read of {WEEKS} of an open ME EN 372 (Machine Design) course, and fixing what you find, as part of campaign 17 on GitHub issue #17 of ME-EN-372/me-en-372-student-template. Everything you push is public.

## Who reads it
Read as a junior in mechanical engineering who has passed statics and mechanics of materials, has never seen this course, has no BYU account and is working through it alone (the home page's "Working through it on your own" section says what such a student skips). The textbook is Shigley's Mechanical Engineering Design.

## Setup
- Fetch, then make your own worktree: `git -C /home/runner/work/me-en-372-student-template/me-en-372-student-template worktree add /home/runner/{WT} -b {BRANCH} origin/campaign-17/part-8`. Work only there.
- Read first: `open-course/REVISION-GOALS.md`, `open-course/STYLE.md`, `open-course/CONTRIBUTING.md` (one home for each kind of information), `open-course/PATTERN.md`, and `open-course/docs/course/notation.md` (the course's symbols; e.g. sigma_A, sigma_B are the in-plane principal stresses and sigma_1 >= sigma_2 >= sigma_3 the ranked three; nominal stresses sigma_0, tau_0; every force is F except P for a bolted joint's external load and a column's axial load; N is a life in cycles; a stiffness always carries a subscript; a density is named in words; a notch root radius is r).
- Pages for {WEEKS}: `open-course/docs/weeks/week-NN/` (index.md, the lecture pages lNN-*.md, homework and key, lab handout and key, `slides/*.html` presentations with their interactive pieces `slides/weekNN-pieces.js`, `checks/check_weekNN.py`). Build or read the site as you like; `/home/runner/venv17/bin/mkdocs build -d /tmp/{WT}-site` from `open-course/` builds it.

## What to look for
Where a student would get lost; a term or symbol used before it is defined; a vague pointer instead of a named page or problem; a value a key uses that its problem never gives; numbers that disagree between a page, its presentation, its homework or key, or another week; instructions that contradict another page; a due date, point value or policy restated somewhere other than its one home; notation that breaks the notation page; text written to sell rather than teach; a homework problem that is a lecture example with new numbers (revision goal 2). Recompute at least three numbers in each week yourself.

## Fix, then report
- Fix what is clearly wrong, directly, keeping the page's voice: short plain sentences, no new requirements for students. When page text a check script quotes changes, update the snippet in `checks/check_weekNN.py` (or the piece checks) so the check still finds it; when a figure label changes, rerun its matplotlib script (figures needing CadQuery cannot be regenerated: leave those and say so).
- Do not invent table values (Marin factors, K_t charts, strengths); if a page needs one it lacks, report it. Shigley links come only from `course/shigley-links.md` or links already on the page; never construct a VitalSource address. No student names, grades or comments, nothing about the course's third or final exam, no copied textbook text or figures.
- Every page you change: set its row in `open-course/ledger/week-NN.csv` to revised, 2026-12-31, change_ref `https://github.com/ME-EN-372/me-en-372-student-template/pull/36`, checked_by `AI only` (`/home/runner/venv17/bin/python /home/runner/tools17/ledger_touch.py /home/runner/{WT} 36` does it). Run `git -C /home/runner/{WT} fetch -q origin open-course` first, since the tool compares against `origin/open-course`, and afterwards check `git diff --stat -- open-course/ledger` lists only rows for pages you changed; revert any others.
- Before reporting: `/home/runner/tools17/check_tree.sh /home/runner/{WT}` (checker 0 errors, every check script passes, 0 broken links), and any `checks/test_weekNN_pieces.py` for a week whose presentation you touched; then `git -C /home/runner/{WT} clean -fdq open-course; rm -rf /home/runner/{WT}/_site`.
- Push only to `{BRANCH}`, after each week: `git push https://x-access-token:$GH_JOB_TOKEN@github.com/ME-EN-372/me-en-372-student-template.git HEAD:{BRANCH}` (never print a token or the environment). Commit with `git -c user.name="claude[bot]" -c user.email="41898282+claude[bot]@users.noreply.github.com" commit`, each message ending with the line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Never touch `main` or `open-course`, never open a PR, never merge, never change `.github/workflows`, do not start other agents.

## Time
Check `date -u` as you go. Push after each week, and report within about 75 minutes of starting even if a week is unfinished; say what you did not reach.

## Report back (short)
Branch head SHA; per week, the findings that matter most with what you changed (page, short quote, fix); the numbers you recomputed (yours against the page's); and the judgment calls you did not make, for me or the instructor.
