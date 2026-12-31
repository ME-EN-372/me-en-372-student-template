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
- 17:37 UTC Dec 31: spread out the usage, at most two helper agents at a
  time; push and update STATE.md after each finished piece. Review #22 as if
  ready; leave #24 until it is marked ready; check a run has ended before
  merging its branch. Read the weeks the issue 16 read-through did not
  reach. Photoelasticity clips: notch https://youtu.be/JPdHLSSYpQc (slowed,
  looped), fillet https://youtu.be/vhfmSxrq-pg (silent in parts on purpose).
- 18:29 UTC Dec 31: all ten revision runs have ended; #24 and #27 are ours
  to review and merge; #24 needs Week 10's line
  `- {day: Wed, time: "17:00", item: "Lab 9 submission", page: ../week-09/lab-9.md, required: true}`;
  check the fix on the merged tree before it goes live. (Done.) Someone
  started the Pages workflow by hand at 18:42 after #24 merged.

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
   merge the nine PRs as they become ready. Add pieces to each merged week
   (Weeks 1, 11, 14 staged in leg 1 as patches in `campaign/17/pieces/`).
   Pieces still to design, one line each (from the decks' topics): W3 where
   tau = VQ/Ib peaks and depth vs bending stress; W4 critical point of a
   shaft section; W5 superposition and ruler deflection; W6 rank von Mises;
   W7 theory choice with chalk and taffy; W8 Goodman point; W9 Miner's rule;
   W10 hoop vs axial; W12 bolt joint constant C; W15 mesh convergence and the
   singularity at a sharp corner; W13 none planned.
7. [late legs] Whole-course read; dead links; keys linked; remove campaign/17.

Status at the end of leg 3 (20:55 Dec 31): items 1 to 6 done (every week
has pieces); item 7 done except removing campaign/17 (the last leg's job):
every week, the labs, activities and course-wide pages have had a cold
read, and its fixes merged in #36 (0a3e342, 20:40). part-9 (figure
credits on 183 slides, notation for h, the paper's count of practice
pieces, every required Shigley section on By topic) passed every check
at c7369d7 and needs a PR.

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
- Leg 1, second half (after 14:00 UTC):
  - The site asks no other server for fonts or math: MathJax 3.2.2 vendored
    in `docs/assets/vendor/mathjax/` (Apache 2.0, LICENSE kept), Material
    `font: false`, and `build_site.py` points tutorials at the same copy and
    strips the Google Fonts import. Checked with outside requests blocked:
    252 equations on Week 2 L3 and 35 on ruler-buckling step 7, 0 errors.
  - Scratch merge of this branch with all nine PR branches (heads at 14:15
    UTC): `git merge-tree` finds one conflict only, #25's README.md and
    docs/instructors/adapt.md against e8fb84f (keep sgbaird's live-site
    wording; #25 also still links `pages-workflow.yml`). Every check script
    passes (14 scripts). Full build: 8 broken links, all from #21 and #24
    deleting `weeks/week-NN/lab/index.md` and `lab-N-model-writeup.md`
    pages that week indexes on #19 (weeks 3, 4), #20 (week 9), #23 (week 11)
    and #27 (week 7) still link, plus #19's L1 link to
    `../week-03/l7-stress-concentrations.md` (no such page). Posted on #19,
    #20, #21, #23, #24, #25, #27 at about 14:25 UTC. Also on #24: Labs 10
    and 14 link `/fea-validation-project/` and `/learning-portfolio/` as
    markdown (GitBuilding makes them "missing"; write them as `<a href>`).
    #27's week-07 lectures row still links `lab-07-combined-loading`.
  - Cold read (#16) posts per-PR comments and its summary on #16 at about
    18:18 UTC. Its first-hour findings on Week 2 and the course pages are in
    that summary: read it in leg 2 and settle what touches Week 2.
  - Keys (goal part 5): `python campaign/17/keys_check.py <open-course dir>`
    lists each homework and lab page and whether a key is linked from it or
    from any week page (Week 2, the model, links keys from the week page).
    On the 14:15 merged tree only `lab-3-key.md` (from #21) and
    `lab-7-key.md` (from #24) were unlinked, since #19 and #27 own the week
    pages (said so on both PRs). Weeks 4, 7, 9 and 10 still had as-taught
    homework folders, and Week 4 had no Homework 3 page or key: recheck
    after the runs end.
  - Activities (ours): `docs/activities/index.md` rewritten for a student
    (Week 1 sends new students there), the chalk sheet's header too, and a
    first name and quoted note removed from the unscheduled pull-up bar
    option (it may name a student). The graham-cracker sheet still credits
    a reviewer by name; left as a credit.
  - The tutorial bar now reads "ME EN 372 course home" (it opens the
    course home; the tutorial gallery page is not published).
  - Full CI-style build of the branch tip at 14:32: 44/44 tutorials,
    `check_links: 19606 links on 782 pages, 0 broken, 46 known`.
- Credentials: `GH_TOKEN` (the app token) works for the first 60 minutes of
  a leg only; after that use `GH_TOKEN=$GH_JOB_TOKEN`. The job token cannot
  open a pull request, and pushes or merges made with it do not start the
  Pages workflow, so the site does not rebuild. Merge in a leg's first hour.

- Leg 2 (2026-12-31, from 14:45 UTC, ends 20:00 UTC):
  - Leg 1's checks rerun on a clean tree without campaign/17: checker 0
    errors, check_week02 80/80, Playwright all pass, full build 0 broken
    (46 known).
  - **#28 merged** (squash, 14:49 UTC, e9eba3e): everything finished on
    #18 so far, without campaign/17. Pages run 52984856520 succeeded; the
    live Week 2 L3 and L4 decks run 4 and 2 pieces with no errors and no
    requests to other hosts. open-course merged back into the campaign
    branch (5568d75), so #18's diff is campaign/17 only.
  - Piece staging branches, one sub-agent each, built from the run's
    branch head plus a merge of open-course (pushed as they go):
    `campaign-17/pieces-weeks-01-03` (from revise/weeks-01-03-04),
    `-weeks-05-06` (revise/weeks-05-07), `-weeks-08-10`, `-weeks-11-12`
    (revise/weeks-11-13), `-weeks-14-15`. Brief: /home/runner/brief-common.md
    (not kept; the rules are PATTERN.md's). Piece checks live in
    `checks/check_weekNN_pieces.py`, called from a few lines at the end of
    `check_weekNN.py`. Ledger rows for changed decks: revised, #18.
    Merge the run PRs with a merge commit (not squash) so the staging
    branches, which contain the runs' commits, merge cleanly after them.
  - Run status (15:20 UTC): the project run (#13, PR #24) stopped at 14:17
    and sgbaird restarted it at 15:16 (new run in issue 13): leave #24's
    files alone until it is marked ready. The paper run (#25) stopped at
    14:56; sgbaird said review it as ready. The cold-read run (#16) stopped
    at 14:41 and will not post its summary: the campaign covers the weeks it
    did not reach (3, 4, 6, 7, 9, 10, 12, and Week 2 itself; Labs 10 and 14
    once written).
  - **#25 merged** (merge commit 4d648e9, 15:18) after a full read of the
    diff, checker 0 errors, full build 0 broken links.
  - **#29 merged** (squash 3315ee4, 15:21): instructor pages (hosting,
    assistant, demos to film) with nav and ledger rows, Week 2 shelf photo
    (CC0) and Assignment 0 part 2 row, paper recount (447 pages, 39
    revised; ledger agrees), two Week 2 feedback lines capitalized. Pages
    runs for both succeeded; the live instructor pages and Week 2 decks
    load with no errors. A merge with the app token DOES start the Pages
    workflow; one made with GH_JOB_TOKEN does not.
  - Photoelasticity clips posted by sgbaird 15:15 (notch JPdHLSSYpQc, slowed
    and looped; fillet vhfmSxrq-pg, silent in parts). Staged on
    `campaign-17/clips-week-03` (from revise/weeks-01-03-04): a
    "Seeing the peak: photoelasticity" section on the L7 page, question
    first, answers in note blocks. Chalk and taffy staged on
    `campaign-17/clips-week-07` (from revise/weeks-05-07) on the L17 page.
    YouTube blocks this runner (bot check), so the clips were judged from
    their thumbnails: a strip with two opposed semicircular notches; a
    stepped strip with a fillet. The deck slides (Week 1 L2, Week 3 L7,
    Week 7 L17) still show withheld boxes or a third-party credit: plan is a
    plain link card, no iframe, after the piece branches merge.
  - Cold reads for weeks 3, 4 (#19), 6, 7 (#27), 9, 10 (#20), 12 (#23) by
    four sub-agents, posted on those PRs (as github-actions) by 17:00 so the
    runs can fix before about 19:05. Week 2's findings come back to us.
  - Piece agents finished: weeks 5-6 (f7c53e5, 6 pieces), 8-10 (9db661a, 6),
    11-12 (b43267a, 6), 14-15 (9291a03, 5). Weeks 1-3 still running.
    Their notes: L22 slider uses S_e = 212.6 vs 213 on the card (posted on
    #20); L15's ruler widget script is dead code; Week 5 wrote its own
    number reader (engine now reads "2.44e-9", 267c71b).

- Leg 3 (2026-12-31, from 17:38 UTC, ends 22:53 UTC; the action counts
  it as leg 1 of 28 because sgbaird restarted the campaign after legs 1 and
  2 used up the seat's 5-hour limit). Steering at 17:37: at most two helper
  agents at a time; push STATE.md after each finished piece; #22 (draft) is
  to be reviewed as ready; leave #24 alone until marked ready; check that a
  run has ended before merging its branch.
  - Runs at 17:40: #21, #22, #23, #26 ended (success); #19, #20, #27 still
    running (started 13:02); #24's restarted run failed at 15:51.
  - Merged-tree check (open-course + #21 + #22 + #23 + #26 + part-3):
    checker 0 errors, every check script passes, full build 0 broken.
    Merging #21 alone breaks 14 links: the as-taught week pages (1, 3, 5,
    8, 11, 12, 13) link `lab/index.md` and `lab-N-model-writeup.md`, which
    #21 replaces with `lab-N.md`. Three wildcard lines in
    known-broken-links.txt (added in #30) cover them until #19, #27 and #20
    merge; delete them then (the build warns).
  - **#30 merged** (squash bdfb1d6, 17:46): engine fixes, resume note,
    test_resume.py, the three temporary known-broken lines.
  - **#21, #22, #23, #26 merged** (merge commits 2ef3b6a, 375813b, 22cd4cb,
    60b4c5d, 17:47) with the app token at the heads checked.
  - **#31 merged** (squash f983178, 17:50): pieces for Weeks 11, 12, 14, 15
    from the leg-2 staging branches (merged clean); check_week11/12/14/15
    0 mismatches, test_week11/12/14/15_pieces.py all pass, build 0 broken.
  - **#32 open (draft)**, head `campaign-17/part-5`: the vehicle for the
    rest of this leg (the job token cannot open a PR). First commit drops
    four known-broken lines that match nothing.
  - 17:58: #20's run ended; **#20 merged** (merge commit 265901c, 18:00)
    after a check of open-course + #20 (0 errors, 0 broken). A new project
    run for #24 started about 17:40 (issue 13) and is pushing.
  - **#32 merged** (squash e026fc2, 18:03): pieces for Weeks 8, 9, 10. One
    conflict (L25 title: the run renamed lifts to revolutions); the L25
    piece's labels and feedback now say revolutions; two piece checks
    updated to the decks' new wording (L25 `\(1/b = -7.22\)`, L27
    `\(r_i/t \ge 10\)`). check_week08/09/10 0 mismatches, browser tests pass.
  - **#33 open (draft)**, head `campaign-17/part-6`: the vehicle for the
    rest of this leg (first commit drops the Week 8 known-broken line).
  - Trial merge of open-course + #19 + #27 + #20 heads (17:58): no
    conflicts, every check passes, 0 broken; all temporary known-broken
    lines then match nothing (delete them). Piece branches on that tree:
    weeks 05-06 and week 07 merge clean; weeks 01-03 conflicts in the L7
    deck (the run rewrote the photoelasticity slide for the course's own
    clip); clips-week-07 conflicts in ledger/week-07.csv only.
  - #19 now embeds both photoelasticity clips itself on the L7 page, each
    after a question, with the captions sgbaird asked for, and an iframe in
    the L7 deck. `campaign-17/clips-week-03` is superseded: drop it. After
    #19 merges, put the page's two players inside closed
    `<details class="demo-video">` blocks as PATTERN.md says.
  - Helpers running (18:00): Week 13 pieces (branch
    `campaign-17/pieces-week-13`, from open-course) and a cold read of
    Week 2 (report only; the cold-read run's Week 2 findings were lost).
  - Tools for this leg (outside the repo, rebuilt each leg):
    venv /home/runner/venv17 (mkdocs-material, gitbuilding, playwright +
    chromium, numpy, scipy, matplotlib); /home/runner/tools17/check_tree.sh
    <worktree> runs the checker, every check_*.py and the full build.
  - **#19 merged** (merge commit a787583, 18:12) after its run ended and a
    check of open-course + #19 (0 errors, 0 broken).
  - **#33 merged** (squash ca3ff4f, 18:16): pieces for Weeks 1 and 3 (L7
    deck conflict resolved by keeping #19's photoelasticity slide; stringer
    piece P renamed F); L7 page's two clips in closed demo-video blocks; the
    AI-use line on every revised homework page (HW1-3, 7-12); sigma_0 in
    L39; k_i in L33; notation page gains the L34 bolt sigma_i exception;
    HW1 and Lab 2 keys use sigma_A, sigma_B (figures regenerated); L4 deck's
    take-home wording follows the AI-use policy.
  - **#35 merged** (squash 79108e9, 18:24): Week 2 cold-read fixes (19
    findings): L3 foam-beam link; home page section "Working through it on
    your own"; Lab 2 deliverable and tutorial (the old example PDF, which
    named a student, deleted; TA name removed from the tutorial and
    videos.yaml); pin reactions R_Ax, R_Ay; one grading sentence on HW1-3
    and 7-12; withheld-clip boxes readable on dark cards (outside weeks
    5-7 and 13). Pages deploys for #19, #33, #35 succeeded.
  - Week 2 cold-read item still open: HW1 Problem 2 reuses the L2 spindle
    (same crank and shaft, new force), against revision goal 2. Give it a
    different part (figure, key, checks).
  - **#36 open (draft)**, head `campaign-17/part-8`: the vehicle for the
    rest of this leg. First commit: Week 4 sigma_t (hoop) and sigma_0,
    tau_0 (nominal).
  - 18:29: **#27 merged** (merge commit a635a23, app token, so the site
    rebuilt) after open-course + #27 passed everything (0 broken).
  - 18:29 steering (sgbaird): all ten revision runs have ended; #24 and #27
    are ours to review and merge; #24 needs the Week 10 Lab 9 line.
  - 18:37: **#24 merged** (merge commit da763da, job token: no rebuild).
    Before merging, open-course was merged into `revise/project` and one
    commit added (996471999): Week 10's Lab 9 line -> `../week-09/lab-9.md`,
    six known-broken lines that matched nothing removed. That tree passed:
    checker 0 errors and 0 warnings, every check script, check_project.py,
    link check 0 broken and 0 known. **All nine run PRs (#19-#27) are now
    merged.**
  - #36 (part-8) so far: Week 4 sigma_t and sigma_0; notation page records
    Week 4's F_a (axial force where a transverse F acts; its CAD figures
    need CadQuery); L7 tip radius r; L2 F_n (deck and wheel figure);
    pieces for Weeks 5, 6, 7, 13 and the Week 7 clips; Weeks 5-7 AI-use
    line and grading sentence on HW4-6, sigma_0 in L19, density in words,
    L15 stiffness F/delta; Week 1 L2 sigma_A, sigma_B (figures regenerated,
    the as-taught can figure's label patched to sigma_3); after #24: Week 7
    P2 and Week 15 P4a/P4 due lines, defense days, the policy's defense
    row, tutorial titles, examiners' notes linked from adapt.md.
  - Issue 16's cold read reached Week 1, Week 11, Week 14, Labs 3, 5, 8,
    the project, the exams and the paper (comments on each PR); its Week 2
    and course-page findings were never posted (Week 2 redone this leg).
    **Not read yet: Weeks 3-10, 12, 13, 15; Labs 1, 2, 11, 12, 13.**
  - Helpers (18:40): Week 4 piece (branch `campaign-17/pieces-week-04`
    from part-8) and Week 2 piece fixes (`campaign-17/week02-pieces-fix`).
  - Also on #36 since: Lab 3 and Lab 7 keys linked from their weeks (every
    homework and lab key now linked: keys_check.py 0 missing); week pages
    name each lab as its handout does; L32 belt pull F, HW10 hand force F_h;
    paper counts refreshed (count_course.py: project labs from the labs
    index, facts' new homes; 0 mismatches); demos-to-film lists the
    photoelasticity clips as filmed; Week 15 cold read (L40 builds on L35's
    bearings and L24's shafts; L39's 2 percent rule is Lab 5's; F/A);
    Week 13 cold read (L35 -> L9 for the pressure angle; notation page
    records L35's Shigley gear symbols W^t, F face width, m, N, Y, K_v, V,
    n); Week 2 piece fixes merged (arm W to two decimals, shaft lengths in
    mm, V labels, panel focus trap and reset warning).
  - 18:56: part-8 at 5c2e33c passed everything: checker 0/0, every check
    script, 44/44 tutorials, links 0 broken / 0 known, test_resume 0
    failures. HW13 (final exam review) is withheld with the final exam: no
    instructor question needed.
  - Helpers (18:50): Week 4 piece; cold read of Weeks 3 and 5 (branch
    `campaign-17/coldread-weeks-03-05`, brief in tools17/coldread-brief.md,
    not in the repo). Still unread: Weeks 4, 6-10, 12; Labs 1, 2, 11, 12.
  - 19:20: part-8 also has the Weeks 3 and 5 cold read (merge 981a360:
    L12's two block forces, CAD and CNC spelled out, Lab 3 lengths, a
    dangling "that factor"); notation rows for shear flow f = VQ/I, the cut
    height y_1 with A', y-bar' and the centroid y-bar, the ellipse
    half-axes a, b, and D first used in L5 (3943756); the Week 4 piece
    (merge b04c50c: L9 slide 15, a seeded pump shaft, pick the governing
    point, then sigma_x, tau_xy, tau_max; the L9 deck now on the shared
    engine; check_week04 491 checks 0 mismatches; test_week04_pieces
    desktop, phone, scripts off, offline ok; numbers rechecked by hand on
    two screenshots); CAD spelled out on L1, HW1, L3 (b51ac5d). Labs 1, 11
    and 12 read by me: numbers agree, no change.
  - ledger_touch.py compares against the local `origin/open-course`: fetch
    it first, then check `git diff --stat -- open-course/ledger`.
  - Helpers (19:20): cold reads of Weeks 6 and 7
    (`campaign-17/coldread-weeks-06-07`) and Weeks 8 and 9
    (`campaign-17/coldread-weeks-08-09`). Still unread: Weeks 4, 10, 12
    and Lab 2.
  - Open from the Weeks 3 and 5 read (next leg or instructor): L13's
    Example 1 is HW2 Problem 1 with new numbers (goal 2); deck figures lack
    credit lines (STYLE rule 4); Lab 3's self-study class plot; Lab 3
    repeats the hand-in steps.

  - 19:45: merged into part-8 and pushed (head 9ac328f), each checked:
    Weeks 6 and 7 cold read (merge bfd990e: delta -> |y| in the L14
    deck, sigma_B/sigma_A for the stress ratio, R_B alt texts, named
    lecture links, HW5 P1 a post, L19 Example 2's F and l given, the
    L19 deck's brittle gap per material, Lab 7 links Lab 9's stated
    values); Weeks 8 and 9 cold read (merge 76b5ce2: q_s in Lab 8, n_f in
    the L23/L24 decks, n_i/N_i in L25 with two figures regenerated, L25's
    K_f applied once as L21 says, upright max/min, Lab 9 key H/omega and
    l, HW8 P3 figure n_d). My follow-ups: HW5 P1 says the 12 kN acts on
    the post's axis (its figure hangs it from a short arm); Lab 7 key
    "Gear-tooth contact", as the handout says; L17 deck names the Mamba
    taffy the clip shows; notation e (load eccentricity, L18) and eps_f
    (L19 in words, equation sheet); L20 deck one test speed (2,000
    rev/min, 73 minutes; check updated); Labs 8 and 13 name the
    template README their report replaces; beam-bending kit's weight
    set from Flinn (OB2066), the old supplier page being gone. Lab 2
    read: numbers agree, no change. The L9 deck's 17 slides render on
    the shared engine with no script errors.
  - External links (479 unique, outside VitalSource) checked from the
    runner: all live except bot-blocked shops and BYU pages (403/503),
    NASA NTRS (times out from here and from WebFetch: check by hand),
    and two YouTube links in the GitBuilding tutorials that refuse
    embedding (they are links, not players). Tools:
    tools17/ext_links.py, browser_status.py, deck_sheet.py.
  - Helpers (19:40): cold reads of Weeks 10 and 12
    (`campaign-17/coldread-weeks-10-12`) and Week 4
    (`campaign-17/coldread-week-04`). After them every week has had a
    cold read.
  - For the instructor (from the Weeks 6 to 9 reads): HW6 P3 repeats L19
    Example 1 (goal 2); HW7 P2, HW8 P2 to P4 follow lecture examples step
    by step with new parts; the Chapter 6 and 7 example and figure
    numbers on HW7 and the Week 8 decks cannot be checked against
    course/shigley-links.md (it lists none, and its Chapter 7 link is
    Chapter 6's address); the template's CLAUDE.md gives Lab 9's
    submission as Thu Oct 29, while the open course has Week 10's Wed
    line (set by sgbaird). HW8's Fri 8:00 pm matches the as-taught
    due-date list.

  - 20:05: merged into part-8 and pushed (head 8706389), each checked:
    Weeks 10 and 12 cold read (merge 0d47f98: L27/L28 credit von Mises
    to L16, L28 links L29, CAD spelled out, L32 five Marin factors (no
    k_f), L33/L34 link their lectures, Week 12 and L32 link the exams
    page for Exam 2's coverage); Week 4 cold read (merge d8d2fc2: L8
    cites §3-6 for Mohr's circle, c is to the outer fiber, L9 rev/min,
    L10's shear names, the L10 deck's Lab 8 pointer, the L9 deck's key
    checks point to Shigley §7-7 and Lab 8, Lab 4 key example). Every L10
    number recomputed and matching. My follow-ups: L32 tau_max upright;
    notation rows for L34's bolt group (V, e, F', F''_j, r_j), Lab 12's
    fit constants A, B, the distances b and s, the belt pulls F_1, F_2;
    Exam 2 practice A6 taught in L8 (L8 Example 2 is the air tank); the
    L13 deck's c to the outer fiber; the L8 deck's tutorial link made
    relative. Every week has now had a cold read.
  - HW1 P2 item closed: no lecture holds the bicycle spindle any more
    (L2's examples are a bolt shank and a printed link; the deck's slider
    state named "spindle" is a bare pure-shear element at 87 MPa).
  - Deck figure credits (STYLE rule 4): 183 of 468 deck slides with
    images carry no credit line; most are the course's own matplotlib
    diagrams. Left for a later leg (optional).
  - Helpers (20:00): cold reads of the course-wide pages
    (`campaign-17/coldread-course-pages`) and the activity sheets
    (`campaign-17/coldread-activities`).
  - For the instructor (from the Weeks 4, 10, 12 reads): HW9 P3 (a
    hydraulic cylinder barrel, like L27 Ex 2 and L28 Ex 1) and HW11 P2
    (L34 Example 1's bolt, so sigma_i and S_a are the lecture's numbers)
    against goal 2; HW3 P3 writes the wind force's height as h (a
    section's depth on the notation page), in a CadQuery figure; Lab 4
    key's session timing repeats the tutorial's.

  - 20:20: course-wide pages cold read merged (merge 6038da1; 16 pages:
    home page says which decks save progress and that every week has
    pieces, tells solo students to skip the oral defense and that the
    project can be done alone against its rubric (the helper's call:
    instructor may want it out); calendar 13 labs, Week 6 "No (Exam 1)";
    syllabus "Labs" row covers the project labs; lab report formula in
    words; labs index; Lab 2 and Lab 5 keys link their check scripts;
    adapt, assistant-options (links section 4 of the policy at the
    `fall-2026-as-taught` tag, verified), hosting-options (site now 278
    MB measured), demos-to-film entry 2 notation, license (MathJax 3.2.2,
    deck engine)). My follow-ups (833afde): ten notation first-use
    entries corrected; every lab due line in week front matter says
    "report"; no "this week" in Weeks 13 and 15. #36 marked ready for
    review (the job token can do it).
  - For the instructor (from the course-wide read): the template's
    CLAUDE.md on `main` says the project is 25% where `main`'s syllabus
    says 24%, and gives Lab 9's due date as Thu Oct 29 where
    `labs/README.md` and `due-dates.md` say Wed Nov 4. By topic could list
    the chapters L35, L40 and Week 4 assign (7-7, 11-1, 11-3, 14-1, 13-14),
    but that changes a count the paper checks (next leg, with paper.md).
  - Slide overflow check (tools17/deck_overflow.py, before against after
    for the 25 decks #36 changes): no slide newly overflows.

  - 20:35: activities cold read merged into part-8 (merge ec177ac; the
    eight sheets and their tutorials: notation as the lectures write it
    (F, l, Z, C, k, S_sy, y_max), Shigley sections corrected, the ruler
    ratios with each test's unsupported length (fixed-fixed 5.76),
    Tacoma Narrows out of the fatigue examples, working-alone paths,
    prediction lines marked "do not revise later"). My follow-ups: L36's
    notation sentence matches the notation page; notation K (column) for
    the ruler activity; paper.md 277 of 416 pages revised (count_course
    0 mismatches). For the instructor: sheets and tutorials run different
    designs (paper clip, bolted joint, chalk, bracket); at 30 lbf ft with
    anti-seize (K about 0.12) the bolted activity's 3/8-16 Grade 5 bolt
    would pass its proof load; the bracket tutorial's K_t at a hole where
    M is about 0; the cracker activity's quarter count; the ruler's E.
  - 20:40: **#36 merged** (squash 0a3e342, job token, so no rebuild).
    The merged tree (part-8 at b327d8b, open-course in it) passed:
    checker 0 errors 0 warnings, 39 check scripts, mkdocs, 44/44
    tutorials, links 20,409 with 0 broken, count_course 0 mismatches,
    check_symbols 0, piece tests for all 15 weeks (desktop, phone,
    scripts off, offline), test_resume 0 failures, no slide newly
    overflowing, no third-party image without a credit. open-course now
    equals b327d8b exactly.
  - 20:45: tools copied to `campaign/17/tools/` with a README. Branch
    `campaign-17/part-9` from open-course (0a3e342) for later work; its
    ledger rows point at the branch until a PR exists. Helper (20:45):
    deck credit lines (`campaign-17/credits`, from part-9).

  - 20:45: a hand-started Pages run (workflow_dispatch) built open-course
    with #36 and succeeded. Live site checked at 20:55: home page, the L9
    deck and week04-pieces.js, the L20 deck's 73 minutes, notation.html
    (bolt group), ruler-buckling-lab.html (5.76), HW5's axis sentence,
    Week 15's "Lab 13 report". (The site uses .html addresses:
    use_directory_urls is false.)
  - The three NASA NTRS citations time out from the runner but have 200
    snapshots on the Wayback Machine (2023 to 2026): valid links.
  - part-9 so far: notation h bullet (HW3 P3), L36 "Week 14", paper counts
    the presentations with pieces (25 of 39; count_course.py checks it two
    ways: the decks that load a pieces script and the decks that hold a
    data-piece element).

  - 21:05: deck credit lines merged into part-9 (merge d884548 of
    `campaign-17/credits` 23be19c): 183 slides in 32 decks now credit
    their figure (STYLE rule 4). 71 name the script. The other 112 say
    "Course figure." because no script in the repository (any branch or
    history) writes those PNG build frames: 279 frames in L3, L4, L8 to
    L13, L20 to L28 and L36 to L40, all carrying Matplotlib metadata. The
    scripts that drew them were never committed; ask the instructor
    whether they exist. Credits inside a piece's no-script fallback are
    `<div class="credit">`. Helper's checks: no overflow before or after
    in the 32 decks, every check_weekNN.py and test_weekNN_pieces.py
    passing, check_tree 0 errors and 0 broken links, contact sheets of
    nine decks; I looked at L27's.
  - 21:08: **part-9 at d884548 passed the full check**:
    - checker 0 errors 0 warnings;
    - 39 check scripts, mkdocs, 44/44 tutorials;
    - links 20,409 on 752 pages, 0 broken, 0 missing anchors;
    - test_resume 0 failures;
    - piece tests 4 ok in all 15 weeks.

    Its PR body is drafted in `campaign/17/pr-part9.md`. 34 ledger rows
    point at the branch.
  - 21:10: 16 external links answer a script with 403, 405, 502 or 503,
    so I rechecked them in a browser:
    - BYU (CloudFront), Moodle docs (Cloudflare), Amazon, eBay, Home Depot
      and Shars all block bots. Each page has an archive capture from 2025
      or 2026, or shows up in a search.
    - The Forest Products Lab site answers 502 even at its root (down as
      seen from the runner). Its Wood Handbook chapter 5 PDF has a 200
      capture from 2026-04-04.

    No link changed.
  - No new comment on #17 since 18:29 (read at 21:09).
  - 21:16: **part-9 at c7369d7: By topic now lists every Shigley section
    a lecture requires.**
    - Added: §3-17 for L15, §7-8 for L29, §8-2 for L31, and §1-17, §7-7,
      §11-1 and §14-1 for L35 and L40. Links come from
      course/shigley-links.md.
    - Optional reading stays on the week pages: §13-14, §7-5, §2-18,
      §3-8, §11-2, §11-3 and §19-3.
    - The paper says "chapters 1 to 8, 11, 14 and 19", which
      count_course.py checks against the page.
    - The topics ledger row points at the branch (35 rows now).
    - Checks: count_course 0 mismatches, checker 0 errors, check
      scripts, mkdocs, 44/44 tutorials, links 20,409 with 0 broken. The
      new links render on the built page.
    - The piece and resume tests ran on d884548. Nothing they load
      changed after that.
  - 21:25: checked that the 71 credits naming a script point at the right
    script.
    - Many deck images are built names, or byte-identical copies of the
      renders. Examples: L3's and L15's CAD images are
      make_cad_figures.py's l3-ex1-countershaft.png and l15-ex1-shaft.png.
      Week 7's make_deck_figures.py copies make_diagrams.py's figures
      under deck names, so either credit is fair.
    - One half-right case: L2 slide 9 shows two backgrounds. make_diagrams.py
      writes l2-deck-slider-mixed.png, but no script, then or now, wrote
      l2-deck-slider-spindle.png. Left as it is.
  - New tool `campaign/17/tools/full_check.sh <worktree>`: the whole
    pre-merge check in one step, about 10 minutes.
  - 21:23: full_check.sh on part-9 at c7369d7 passed everything in about
    5 minutes:
    - checker 0 errors, check scripts fail=0;
    - links 20,409 with 0 broken;
    - test_resume 0 failures;
    - piece tests 4 ok in all 15 weeks.

- Leg 4 (2026-12-31, from 21:26 UTC, ends 02:40 UTC Jan 1; the action
  counts it as leg 2 of 28). Branch `claude/issue-17-20261231-2125`.
  - Thread read at 21:27: nothing new since 18:29; leg 3's questions open.
  - part-9 reread: every added Shigley section, page and link matches
    `course/shigley-links.md`; the credit lines are plain `credit` lines.
  - **#37 opened** (part-9), ledger rows pointed at it (490a45d);
    full_check.sh on 490a45d passed everything (0 errors, fail=0, 44/44,
    20,409 links 0 broken, resume 0 failures, pieces 4 ok in all 15 weeks).
  - **#37 merged** (squash fc81d58, 21:30:47, app token): Pages run
    53041479740 started at 21:30:49.
  - Gap found: the goal asks for Playwright screenshots of each piece to be
    posted. Only Week 2's were (on #18's body). The piece tests write
    screenshots to /tmp/weekNN-shots and /home/runner/shots/... (see each
    test's `--shots` default); next: one contact sheet per week, committed
    under campaign/17/screenshots/, posted on #18.
  - 21:32: **screenshots of all 15 weeks posted on #18**
    (issuecomment-8265921903): `campaign/17/screenshots/weeks/weekNN-pieces.jpg`
    at e89a88b, made by `campaign/17/tools/piece_sheets.py` (desktop after
    an answer, phone portrait, scripts off). Every week's check sweeps all
    10,000 problem numbers (checked by grep).
  - 21:33: Pages run 53041479740 (for #37) succeeded. Live check
    (`tools17/live_check.py`, not kept): 14 pages 200; decks load with no
    errors and ask no other host; credits, By topic sections, the L7
    photoelasticity clips (question first, closed players, captions as
    asked) all live. MkDocs pages ask api.github.com for repository facts
    and log a 404 for `releases/latest` (no release yet) or a 403 (the
    runner's rate limit): harmless, gone once the instructor publishes a
    release; left alone.
  - Ansys Student (ansys.synopsys.com, read 21:35): free, Windows only,
    128K nodes/elements structural, now only for verified students and
    educators ("free student downloads are NO longer openly available").
  - **#38 opened** (`campaign-17/part-10`, from fc81d58): that sentence on
    the home page's "Working through it on your own", and PATTERN.md's code
    per week counted on all 15 weeks (341 to 814 non-blank lines, median
    449; engine 514 JS + 128 CSS; Python generator copies 50 to 202).
    Checker 0 errors; full_check.sh running on cfe809e.
  - 21:39: **#38 merged** (squash d37ae38, app token) after full_check.sh
    on cfe809e passed everything. Pages run 53042572125 succeeded; the live
    home page shows the Ansys Student sentence.
  - Leg 3's "for the instructor" items, settled against REVISION-GOALS
    goal 2 ("a different part and different loads or supports, not new
    numbers on the same problem"):
    - L13 Example 1 IS HW2 Problem 1 (barbell on J-hooks, plates outside
      the hooks) with new numbers: a violation. Helper (21:41) replaces
      HW2 P1 with a different part and supports on `campaign-17/part-11`
      (from d37ae38; page, key, CAD figure, check_week03.py, ledger). L13
      and its deck stay as they are.
    - Meet goal 2, no change: HW6 P3 (a fillet link, K_t 1.9, three
      materials) against L19 Ex 1 (a tie bar with a hole, K_t 2.2, two);
      HW9 P3 (a tie-rod cylinder whose barrel carries no axial force, rated
      for a pressure, plus the tie-rod tension) against L27 Ex 2 and L28
      Ex 1; HW11 P2 (a connecting rod's M8 bolts) against L34 Ex 1 (a
      cylinder cap's M12 bolts): sigma_i and S_a agree only because both
      are class 10.9 at 0.75 F_p; HW7 P2 and HW8 P2 to P4 use new parts.
    - Lab 12's S_p = 600 MPa: the handout says why (one preload for every
      pair) and the key accepts ISO 898-1's 580 MPa with its source. Settled.
  - 21:49: **#39 opened** (draft, app token) on the helper's first push.
    Helper finished 21:59 (head df6f035): HW2 P1 is a squat stand's safety
    arm, a 50 x 50 x 3 mm square tube cantilevered from its sleeve, 180 kg
    bar against a stop 500 mm out, twice the static weight; 1018 HR
    S_y = 220 MPa cited as HW1 and HW12 cite it (Table A-20, p. 1074);
    sigma = 105.9 MPa, n = 2.08, 249.4 kg at n = 1.5; key, CAD figure, key
    V-M figure, check_week03.py 397 checks 0 mismatches; barbell files
    deleted; "barbell" now only in Week 5. I reviewed the whole diff,
    recomputed I, Z, sigma, n, the 249.4 kg and the parallel-axis check by
    hand, looked at both figures (wall moment counterclockwise), checked the
    TA-20 link against the links file, and ran full_check.sh on df6f035 in
    a clean worktree: everything passed.
  - 22:03: **#39 merged** (squash 762bfb4, app token): Pages run
    53045424952 started.

## Next (leg 4, in order; rewritten at the end of leg 3)

Credentials: the app token (`gh` default, and the token in the remote URL)
works for a leg's first 60 minutes only, and only it can open a pull
request or start the Pages workflow (a push or merge made with it rebuilds
the site). After that use `GH_TOKEN=$GH_JOB_TOKEN gh ...` and
`git push https://x-access-token:$GH_JOB_TOKEN@github.com/ME-EN-372/me-en-372-student-template.git <refspec>`.
The job token can mark a PR ready and merge it, but its merges do not
rebuild the site. Tools: set them up from `campaign/17/tools/README.md`.

1. First hour, with the app token:
   - Read #17 for news and answers.
   - The live site was last built at 20:45 Dec 31, from a hand-started
     Pages run, and shows #36.
   - Check `campaign-17/part-9`: it starts from open-course at 0a3e342
     and has the notation h bullet, L36 "Week 14", the paper's count of
     presentations with pieces, the deck credit lines and the required
     Shigley sections on By topic (head c7369d7; see the log for its
     last full check).
   - Open part-9 as a PR to open-course with the app token, using the
     title and body drafted in `campaign/17/pr-part9.md`. Then point its
     35 ledger rows at the new PR with `ledger_touch.py <wt> <PR number>`
     (they point at the branch for now), and commit and push that.
   - Run `campaign/17/tools/full_check.sh <worktree>`. It takes about 10
     minutes and runs check_tree, test_resume and all 15 piece tests.
     Then squash-merge with the app token inside the hour, so the site
     rebuilds.
   - Check the deploy run and the live site: home page, a week page, a
     deck with a piece.
   - The commands, in order (N is the new PR's number; set up the tools
     first, from `campaign/17/tools/README.md`):

     ```bash
     R=ME-EN-372/me-en-372-student-template; ID=(-c user.name="claude[bot]" -c user.email="41898282+claude[bot]@users.noreply.github.com")
     git fetch origin open-course campaign-17/part-9
     git worktree add -B campaign-17/part-9 /home/runner/p9 origin/campaign-17/part-9
     gh pr create --repo $R --base open-course --head campaign-17/part-9 \
       --title "$(sed -n 's/^Title: //p' campaign/17/pr-part9.md)" --body "$(sed '1,2d' campaign/17/pr-part9.md)"
     /home/runner/venv17/bin/python /home/runner/tools17/ledger_touch.py /home/runner/p9 N
     git -C /home/runner/p9 "${ID[@]}" commit -qam "Ledger: part-9's rows point at #N" -m "Co-Authored-By: ..."
     git -C /home/runner/p9 push origin HEAD:campaign-17/part-9
     /home/runner/tools17/full_check.sh /home/runner/p9
     gh pr merge N --repo $R --squash --match-head-commit "$(git -C /home/runner/p9 rev-parse HEAD)"
     gh run list --repo $R --branch open-course --limit 3
     ```
2. If nothing more is asked in the thread, the goal is met. Write `stop`
   once the live site shows #36 and part-9. Before that, decide with
   sgbaird what to do with #18, whose branch only carries `campaign/17/`
   and is far behind open-course: close it, or remove `campaign/17/` and
   merge. Don't merge #18 as it is.
3. Optional, only if asked or time allows:
   - The activity sheets and their tutorials run different designs
     (paper clip, bolted joint, chalk, bracket): the instructor's call.
   - Done in leg 3, so don't redo them:
     - The paper's count of decks with pieces, on part-9.
     - The NTRS links, which are valid (archive captures).
     - The two YouTube links that refuse embedding, which are linked and
       not embedded.
     - The 16 bot-blocked shop and BYU links, which exist.
