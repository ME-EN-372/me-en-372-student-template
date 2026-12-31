# Homework: Generic Grading Rubric (DRAFT v0.2)

> **Applies to:** HW 1-13, one 100-point problem set per week ("Homework"
> assignment group on Canvas, file upload).
> **Deadlines:** initial submission Friday 5:00 pm MT; solution guide posts
> Monday 8:00 am MT; self-grade and corrections due Thursday 11:59 pm MT
> (Wednesday 5:00 pm until 2026-09-28).
> **Recorded grade:** the initial score, plus points earned back by the
> corrections. The share of your missed points the corrections can earn back
> equals your initial score (§1).
> **Grading mode:** student self-grading against the released solution guide,
> spot-checked by TAs.
> **Authority:** the *binding* checklist for each set is that week's solution
> guide (e.g.
> [`homework-1-solutions.md`](../../weeks/week-02/homework/homework-1-solutions.md)),
> authored from
> `homework-solution-template.md`.
> This file is the generic framework those guides instantiate.
> **AAAE category:** Explore (formative; AI as study partner per
> [`ai-use-policy.md`](../../course/ai-use-policy.md)).

Homework is *formative*: its job is to build the BYU ME structured
problem-solving habit (LO 8) before it is certified on exams and the design
project. The grading design follows from that, students grade their own
process, not just their answers.

## 1. Self-grading workflow: two deadlines

Every problem set runs on two deadlines. The solution guide is public between
them, and that is deliberate: the second deadline is the step where you grade
your own work against the guide and fix what you missed.

| Step | When |
|---|---|
| Initial submission | Friday 5:00 pm MT |
| Solution guide opens on Canvas, as the self-grade quiz's description | Monday 8:00 am MT |
| Self-grade and corrections due | Thursday 11:59 pm MT (HW13: Monday 11:59 pm MT) |
| Recorded grade | the initial score, plus what the corrections earn back |

Every weekly solution guide says the same in its "How to self-grade" section,
in the student's terms.

1. **Submit your own attempt by Friday 5:00 pm** (upload on Canvas). Nothing
   is graded at this deadline; the file is the record of what you could do
   unaided, and it sets the initial score.
2. **Read the solution guide when it posts Monday 8:00 am.**
3. **Grade your Friday submission** against the per-problem checklists in the
   guide, in a different color of ink (or as PDF annotations) so grading marks
   are distinguishable from original work. Total it out of 100. That total is
   your **initial score**.
4. **Award partial credit exactly as the checklist rows describe.** A correct
   final number with no visible setup does not earn the setup rows.
5. **Classify your errors.** Each problem's "Common errors" block names the
   highest-probability mistakes (d vs. r, mm vs. m, inverted ratios); note in
   the margin which class yours fell into. Differences from the key that are
   inside the tolerance in §2 get full credit; factor-of-2/4/10⁶ differences
   have to be hunted down and named.
6. **Corrections are optional.** For any problem you lost points on, on new
   pages appended to the marked-up set: rework the problem, then write a
   similar problem of your own with new numbers and work it with the SAFER
   method. A correction is those two parts.
7. **Upload the marked-up original plus any corrections by Thursday
   11:59 pm** in the `HW<N>: Self-Grade & Corrections` quiz, whose description
   is the solution guide and whose questions are the checklist rows.

**What the corrections are worth.** They earn back the same share of your
missed points as you earned in the first place. Score 70 on your initial work
and the corrections can earn back up to 70% of the 30 points you missed, which
is 21 points, for a recorded grade of up to 91. Score 50 and they can earn back
up to 50% of the 50 points you missed, which is 25 points, for a recorded grade
of up to 75. Corrections that are missing the SAFER rework or the problem the
student wrote earn back proportionally less.

The initial submission therefore sets the ceiling, and a problem set that was
never attempted earns nothing back.

**A late initial submission is penalised once, before any of this.** The ladder
in §5 comes off the self-graded score first, and both the base and the share
that can be earned back are then read off what is left. A self-grade of 80
handed in one day late loses 20 points, so the initial score is 60; the
corrections can earn back up to 60% of the 40 points missing, which is 24
points, for a recorded grade of up to 84. Submitting late is therefore always
worth more than not submitting, and the penalty is never applied twice.

## 2. Standard point philosophy (process rows)

Most of every problem's points live in the *process*, mirroring the
process-graded exam rubrics (see `exam-1.md` §rubric and
`assessment-plan.md` §6). When authoring a new
solution guide, allocate each problem's checklist rows in roughly these
proportions:

| Row type | What earns it | Typical share of the problem | Applies to |
|---|---|---:|---|
| Setup | System boundary chosen, knowns and unknowns listed, every assumption written down before it is used | 10-20% | every problem |
| FBD / sketch | Labeled diagram of the physical situation before any algebra | 15-25% | problems with physical geometry (see fallback below) |
| Symbolic setup | Governing equation(s) written in symbols before numbers are substituted, and the model or failure theory named and justified | 20-30% | every problem |
| Numerical result **with units** | Correct value, correct unit conversions, answer boxed/stated | 25-35% | every problem |
| Sanity / interpretation check | Order-of-magnitude check, n > 1 justification, comparison to expectation | 15-25% | every problem |

**The shares above are a starting allocation, not the grade.** What binds is
the row points printed in that week's guide.

Rules that make the framework enforceable:

- **Checklist rows sum exactly to the problem's point value; problem points
  sum to 100.** Verify both sums before releasing a guide.
- **Fallback when the FBD/sketch row does not apply.** Some problems (a
  material-property lookup, a fatigue-life calculation from a given stress
  history, a tolerance stack) have no physical geometry to draw. In those the
  guide does not print an FBD row at all, and its points go to the setup and
  symbolic-setup rows in the ratio 1:2. The guide never prints a row a
  student cannot earn, and never quietly awards one.
- **Numerical tolerance.** A numerical row is correct if the value is within
  **2% of the key** (relative to the key's value) and the units are
  dimensionally equivalent to the key's. Below 2%, rounding differences and
  chart-reading differences are free. Values read off a chart (Kt, notch
  sensitivity, Marin factors) get **5%** instead, because two people cannot
  read a chart to closer than that. Where the key's value is zero, use an
  absolute tolerance stated in the guide.
- **A wrong number carried forward is charged once.** If a later part uses an
  earlier part's wrong result but the method is right, the later part earns
  its process rows and its numerical row in full. Grade the step, not the
  inherited number.
- **No process, no process points.** The rows are independent: a submission
  that shows the right answer and nothing else earns only the result row.
- Every problem with physical geometry has a dimensioned figure in both the
  assignment and the guide (template rules 8-9), so "FBD/sketch" rows are
  gradeable against a definite reference.

## 3. Proficiency threshold (≥ 70)

A recorded total of **70 or above means the student is on track**, the same
≥ 70% proficiency threshold used for ABET reporting
(`assessment-plan.md` §7). Below 70 on a formative
assignment is not a penalty event; it is the trigger to bring the marked-up
set to office hours or Thursday lab before the next set is due. TAs tracking
the gradebook should treat repeated sub-70 recorded scores as an
early-intervention signal, not merely a grade.

## 4. Spot-check and calibration

This section has to be operational before the first set is graded in week 2,
so the numbers below are decisions rather than suggestions. Change them if you
prefer, but do not leave them open.

- **Sample size and who draws it.** Each week the lead TA re-grades **10 of
  the ~90 submissions**, drawn by sorting the gradebook export by submission
  time and taking every ninth row, plus any submission the instructor flags.
  Sorting by submission time rather than by name keeps the draw reproducible
  and stops the sample from tracking the alphabet.
- **What gets re-graded is the Wednesday upload**, both totals, because the
  recorded grade is built from both and either part can drift.
- **Calibration before the first real sample.** In week 2 **both TAs
  independently grade the same 5 submissions** and compare, problem by
  problem, before either grades anything else. Agreement is measured as the
  absolute difference in problem score. Calibration passes when **at least 4
  of the 5 submissions agree within 5 points on every problem**; if it does
  not pass, the instructor settles the disputed rows and the pair re-grades a
  fresh 5. Either way the resulting reading of each checklist row is written
  into that week's key, so the interpretation is recorded rather than
  remembered. Repeat whenever a new TA joins.
- **Where a ruling is written down.** A `homework-<n>-grading-notes.md` beside
  that week's guide holds the readings of its rows: the calibration outcome,
  and anything the instructor rules mid-week (a row suspended, a wording that
  turned out to charge for something the statement never asked for). The first
  is HW1,
  from the class of 2026-09-16. Nothing in a notes file goes on a student page.
- **What counts as agreement in the weekly sample.** Within **5 points out of
  100** on a problem, the self-grade stands and no message is sent: that is
  the width of ordinary judgement on process rows. **More than 5 points**, the
  TA score replaces the self-grade and the student gets a one-line note naming
  the row that moved, because a silent regrade teaches nothing.
- **When the two TAs disagree with each other by more than 5 points** on the
  same submission, neither score is entered. The instructor grades that
  problem and the reading goes in the key.
- **Escalation.** If more than 3 of the 10 sampled submissions in a week move
  by more than 5 points, the row that moved is ambiguous rather than the
  students being wrong. The instructor rewrites that row in the key and the
  TA re-grades every submission against the rewritten row.
- A *pattern* of inflated self-grades (process rows claimed with no visible
  process, repeated across problems or weeks) is documented, the self-grade is
  replaced with the TA grade, and the case goes to the instructor per BYU
  Honor Code procedure. As with the oral defense
  ([`oral-defense-rubric.md`](../../project/oral-defense-rubric.md) §5), the spot check
  produces *evidence*; it is not the trial.
- **None of this section appears on a student page.** Every guide used to end
  its self-grading steps with an honor line (that self-grades are checked
  against the collected submissions, and an instruction to be honest). The
  instructor cut it on 2026-09-14 as distrustful and patronising, and
  `check_style.py` now bans the wording. The spot check is a TA procedure and
  lives here; the student page says what to do and what the corrections are
  worth, and links the self-grade quiz it is turned in through.

## 5. Late work

**The ladder: 20% off per day late, floored at 30%.** It applies to both
deadlines in §1, independently.

| Days late | Credit |
|---:|---:|
| 0 | 100% |
| 1 | 80% |
| 2 | 60% |
| 3 | 40% |
| 4 or more | 30% |

Read that as one rule: each started day past the deadline costs 20 points of
the 100, and the deduction stops once it would take the score below 30 of the
100. It never raises a score that was already below 30, and it never closes
the door: work is accepted for 30% however late it is.

**Order of operations with the self-grade.** The deduction applies to the
self-graded initial score, and the corrections' earn-back share is computed from
the result, per §1. Canvas applies the deduction automatically to whatever score
is entered on the assignment, so a recorded grade that already contains the
earn-back must not simply be typed into a late submission or the ladder is
charged twice; see `canvas-lms-context.md` for the mechanics.

The two-deadline structure in §1 is what makes an ordinary per-day ladder work
on a self-graded assignment. Because the solution guide posts Monday 8:00 am,
the whole weekend of the initial ladder (Saturday at 80%, Sunday at 60%) runs
before any answer is public, which is when late work actually happens. Past
Monday morning the guide being public is a designed step in the assignment
rather than a leak, so a late initial submission is worth exactly what the
ladder says and nothing needs to be managed around it.

**Canvas enforces this, not the grader.** The ladder lives in the course-level
**Late Policy** object (`late_submission_deduction: 20`,
`late_submission_interval: day`, `late_submission_minimum_percent: 30`), so it
is applied automatically to every submission Canvas marks late, on every
assignment in the course. No TA does this arithmetic, and no weekly guide
restates the numbers.

**Never set `lock_at` on a homework assignment.** A lock date stops Canvas
accepting the submission, which is the exact submission the 30% floor exists
to accept. Set `due_at` and leave `lock_at` empty.

**Accommodations.** University-excused absence, documented illness, and
approved accommodations are handled by the instructor of record as a due-date
override for that student, which turns the ladder off for them rather than
discounting it. Ask before the deadline where you can.

## 6. Relationship to per-set guides

This file changes *policy*; the weekly guides change *content*. When
authoring or revising a solution guide: copy the skeleton from
`homework-solution-template.md`, keep the
"How to self-grade" section consistent with §1 above, and allocate checklist
rows per §2. If this framework and a released guide ever disagree, fix the
guide (or, if the framework is wrong, revise it here and propagate).
