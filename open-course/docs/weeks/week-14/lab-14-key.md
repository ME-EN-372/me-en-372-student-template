# Lab 14 Key: Showcase Part 2 & FEA Validation Wrap, Project Lab 4 (Th Dec 10)

Instructor/TA answer key for `./lab-14-showcase-fea-wrap.md`.
Final course meeting.

**This is a facilitation key, not a numerical one, and that is by design.** Lab 14 has no
common benchmark model: every team brings its own component, its own geometry, its own
loads and its own material, all of which were fixed back at Lab 9 and signed off in the
Lab 9 scope worksheet. So there is no expected stress, no expected deflection and no
expected convergence result to check a team against, and there should not be one. What
this key gives you instead is what "done" looks like, how to read the pooled table live,
and the timing arithmetic. The per-team numerical audit trail lives in each team's Lab 9
scope worksheet and Lab 10 checkpoint log, which is where a TA who wants to check a
team's numbers should look.

The session is video highlight screening, reconciliation finalize, class-pooled findings
table, course close. Feeds P4 (due **tomorrow**, Fri Dec 11, 5 pm).

---

## 0 · The screening arithmetic, before anything else

The screening block is **:03 to :25, that is 1 320 seconds**. Per team: highlight + a
15-second stand-and-state + 5 seconds of transition.

> **highlight cap = 1 320/N − 20 seconds**, for N teams

| N | Cap | Check |
|---:|---:|---|
| 10 | 110 s | 10 × 130 = 1 300 s |
| 11 | 100 s | 11 × 120 = 1 320 s |
| 12 | 90 s | 12 × 110 = 1 320 s |
| 13 | 80 s | 13 × 100 = 1 300 s |
| 14 | 74 s | 14 × 94 = 1 316 s |

**Run this against the actual roster on the Monday before and post the number**, so teams
cut their own segments to it. Earlier versions of the sheet asked for a "~2-minute"
highlight and this key quoted "~110 s/team", which are not the same instruction: 120 s
plus the 15-second statement is 135 s per team, so 12 teams need **27 minutes** in a
22-minute block, and even 10 teams need 22.5 minutes before any transitions. The failure
mode is not abstract. The last two teams get cut and the course close, which is the one
thing this key says never to cut, is the next thing to go.

---

## 1 · Expected outcomes & facilitation checklist

A section has succeeded when:

- [ ] **Every team's highlight screened at the section's cap** (or, for missing videos,
      the team delivered its headline live in the slot) with the 15-s stand-and-state:
      "hand calc said X, FEA said Y, Δ = Z%."
- [ ] **Every team handed in a pooled-findings row** with: quantity **and units**,
      both numbers, *signed* % difference (+ = FEA higher), a top-ranked cause (a, f)
      with one line of evidence, and a design-stake line.
- [ ] The **pooled table was debriefed in order**: sign pattern → cause tally → stake
      vote. Facilitation calibration for reading the table live:
      - **Sign pattern:** the two competing biases named in the sheet, fixed-face BCs
        make FEA read stiff/low on deflection but often *high* on local stress at
        constrained corners; hand-calc Kt typically pushes hand values high. Expect a
        mix; a *systematic* class-wide sign is the interesting finding, scatter is the
        default outcome. Either is a legitimate conclusion, don't force a pattern.
      - **Cause tally:** BCs (cause a) historically dominate; if so, the takeaway
        sentence is "analysis effort belongs in idealization, not mesh density." If
        Kt-handling (b) dominates instead, tie back to Labs 5/8.
      - **% bands are triage, not error estimates.** Use them to decide what to talk
        about first: under ~5% is not worth an argument; ~5-25% is ordinary daylight
        between two careful idealizations and the cause should be arguable; over ~50%
        means the two models answered *different questions* (different BCs, load path,
        or a Kt double-counted or missing), and a team claiming over 50% with cause (f)
        "mesh error" should be challenged. **Say out loud that agreement is not an error
        bound.** A 3% gap does not establish that discretization error is 3%: two models
        that inherit the same wrong assumption about how the part is held will agree
        closely and be wrong together. What bounds discretization error is the team's own
        Lab 10 convergence study, and the debrief should point at it when the question
        comes up.
      - **Say what the table is.** A cross-model reconciliation across a dozen different
        components, which is close to real certification work. Not a correlation: no
        paired variables, no coefficient, and a dozen heterogeneous parts do not support
        a general claim about simulation practice. The claim it *does* support is about
        this class's habits, which is the more interesting one.
      - **Say what today is not.** Hand calc versus FEA is verification, not validation.
        Nobody measured the part. A team whose writeup says "our model is validated" should
        be corrected here rather than in the P4 grading, while there is still time to fix
        the sentence.
      - **Stake vote:** all three camps (hand calc / FEA / neither-without-a-test) are
        defensible; "FEA because it's the computer/more detailed" is the one answer
        the sheet explicitly disallows, call it out if a volunteer offers it.
- [ ] **Ballots answered on the Canvas submission** with both peer-award votes and a "why it landed" line
      (guards against a popularity vote).
- [ ] **Course close delivered** (~2 min, scripted): the arc, what transfers to
      capstone (scope contracts, convergence discipline, reconciliation habit,
      documentation trail), P4 due tomorrow 5 pm with AI-use appendix + contribution
      statements, Exam 3 on Mon Dec 14, 11:00 am to 2:00 pm in 325 EB (3-hour paper exam, no FEA), e-waste bins by Friday (recycled, not re-donated).
- [ ] **Exit/course-close question answered on Canvas**, the last thing that happens
      in ME EN 372.

Stance spot-check (P-1-P-3): each committed stance needs two numbers + % difference, a signed
personal cause ranking with one line of evidence, and a committed stake. The A-1
dissent question later reconciles these against the team position, remind teams that
recorded dissent is rewarded in the contribution statement.

---

## 2 · Setup gotchas & common failure modes

| Symptom | Cause | Response |
|---|---|---|
| Screening at :30 with 5 teams left | Segments cut longer than the section's cap, or A/V fumbling between files | One pre-cut playlist per section, built Wed night, every segment at the cap from §0; visible countdown; cut at the cap even mid-scene (full videos are on Canvas). The cap is 1 320/N − 20 s, so 90 s at 12 teams |
| The cap was never computed and "about two minutes" was used | §0 skipped | 120 s + 15 s = 135 s/team, and 12 × 135 s = 27 min in a 22-min block. Compute the cap on the Monday before and post it |
| No highlight timestamp submitted | P4a gap | Cut segments yourself Wed night, taking the first cap-length as the fallback; missing video → team presents headline live |
| Team re-opens the model at :30 chasing a new number | Deadline panic | "Frozen model, spot-checks only", a result they can't re-verify by 5 pm tomorrow doesn't belong in P4 |
| Pooled rows mixing stress and deflection, units absent | Row sloppiness | The TA table-typist normalizes and flags; debrief reads the % column, not raw values |
| % difference entered unsigned | Sign dropped | Sign matters (+ = FEA higher), the sign pattern is debrief item 1 |
| Loudest member's ranking becomes "the team's" | Groupthink in the finalize huddle | Signed individual P-2 + A-1 dissent question are the counterweights; say so explicitly |
| Course close skipped because screening ran long | Timing collapse | Compress the debrief, never the close or the exit question |
| Ballots = popularity vote | "Why it landed" line missing | Require the line; winners announced with a one-line citation on Canvas |
| Ballots and the exit question skipped in the exit rush | Left too late | From :47 the Canvas submission is on the projector; nobody leaves before both are typed |

Staffing: one TA on playback/timer, one on the pooled table (type rows
as they arrive from :25, don't batch at :35); instructor MCs.

---

## 3 · Grading guide (10 pts: matches the lab sheet's own point table)

| Row | Criterion | Pts |
|---|---|---:|
| 1 | Stance P-1-P-3, committed personal ranking + stake commitment | 3 |
| 2 | Stand-and-state headline delivered at screening (any team member) | 1 |
| 3 | Pooled-findings row complete: numbers with units, signed %, cause + evidence, stake line | 3 |
| 4 | Ballot on Canvas: both votes + one "why it landed" line | 1 |
| 5 | Exit/course-close question answered on Canvas (completion) | 2 |

All graded from the Canvas submission and the committed stance (completion-oriented; the substance is
graded in P4 per the project rubric, the P4 reconciliation should visibly trace
today's pooled row and the Lab 9/10 paper trail). Post pooled tables + peer-award
winners to Canvas and the course GitHub after both sections.

---

## 4 · Timing plan (50 min: the tightest session of the semester; ruthless timing is the plan)

| Time | Phase | If running late |
|---|---|---|
| 0-3 | Stances committed; frame the day; state hard stops (:35 rows, :45 close) | n/a |
| 3-25 | Highlight screening: **110 s/team total** = a 90-s highlight (at N = 12) + the 15-s stand-and-state + 5 s transition. Countdown visible | The cap should have been set on Monday, so mid-stream there is nothing left to cut but the segments themselves: shorten the remaining ones by 1 320/N − 20 recomputed on the teams still to go, and say out loud that you are doing it |
| 25-35 | Reconciliation finalize; rows typed into the pooled table as teams finish | This block is the flex, it can shrink to 6 min (teams finish tonight; P4 is tomorrow) |
| 35-45 | Pooled-table debrief: sign → causes → stake vote (30-s volunteers) | Compress to sign pattern + cause tally; drop the stake volunteers |
| 45-47 | Course close (2 min, scripted) | **Never cut** |
| 47-50 | Exit/course-close question + ballot on Canvas, silent | **Never cut**, the last five minutes of the course are protected |

Cut order when behind: (1) finalize-huddle time, (2) stake-vote volunteers, (3) debrief
depth. Never cut: the screening cutoffs themselves (they're what protects everything
downstream), the course close, the exit question and ballots.
