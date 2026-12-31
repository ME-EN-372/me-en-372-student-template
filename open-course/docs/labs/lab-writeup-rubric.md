# Thursday Lab Writeup: Generic 10-Point Rubric (DRAFT v0.3)

> **Applies to:** the nine FEA-lab writeups (from Labs 2, 3, 5, 6, 7, 8, 11, 12
> and 13) in
> `../../lab-sheets/thursday-labs/`.
> One writeup per pair, ≤ 3 pages, due 5:00 pm MT the following Wednesday
> (Tue Nov 24 for Lab 12 and Tue Dec 8 for Lab 13); submitted by upload to the
> course GitHub, with the link pasted into the Canvas lab writeup submission.
> **Authority:** each week's lab sheet defines the required deliverable content
> **and the row-by-row breakdown the TA marks**; this file is the generic
> dimension frame those breakdowns instantiate. Where the two disagree, the
> sheet wins.
> **Character:** writeups are graded **for accuracy and thoroughness, on
> merit**, not for completion. That is the ruling on PR 168, and it replaced
> an earlier completion-oriented framing. FEA is certified later, in the design
> project's P3 and P4 deliverables
> (`final-design-project.md`).

## 1. The 10-point frame

Every FEA lab is worth **10 points on Canvas**, split the way the two-stage lab
structure splits the session (issue 149, adopted 2026-08-20):

| Dimension | Full credit looks like | Pts (of 10) | Scored |
|---|---|---:|---|
| **Stage A: the demo, modeled** | Wednesday's class demonstration rebuilt in Ansys, its numbers within a few percent of the hand values worked in the writeup, and two sentences reconciling the model against what the class actually saw | 4 | per pair |
| **Stage B: technique verified, and taken somewhere** | The week's technique run correctly and reconciled against the hand calculation with a cause named, with the prediction each partner committed before solving quoted and never revised, **plus** the part-2 exploration task (the curated case study or the student's own everyday example) done accurately | 6 | per pair |
| **Extra credit: the other part-2 task** | The second exploration task as well, held to the same accuracy standard. Awarded in SpeedGrader rather than by a quiz question, so the assignment stays out of 10 | +2.5 | per pair |
| **Total** | | **10 (+2.5)** | |

There is no before-session deliverable. The one the course used to have was
removed on 2026-08-28 (from-scratch walkthrough, video 1 at 03:53), across
the whole course, and its two points went into the work it used to precede. The hand
calculations are worked in the writeup, and each partner's quick prediction is
committed to their repository at the start of the session, before the model
runs. The 6 stage B points are carried in each sheet's instructor key as 4 for
the verification and 2 for the part-2 task, so a grader in SpeedGrader gets one
box per rubric row. `POINTS` in `scripts/build_lab_submissions.py` mirrors that
split into the Canvas quiz.

Two things on the Canvas submission carry **no points of their own** and are
still not optional: the link box, because it is how the work reaches the
grader, and the exit question, because an absent or bad-faith answer holds the
submission at incomplete. Both are stated that way on the page a student reads.

## 2. Level anchors

The anchors below say what each score means, so two TAs mark the same writeup
the same way. Note that they are accuracy anchors: doing every item and getting
them wrong is not an 8.

Both Thursday sections run the same lab, so a student who cannot make their
own section attends the other one the same day and loses nothing.

**Stage A, 4 points, scored per pair.**

| Pts | What it takes |
|---:|---|
| 4 | The hand value for the demonstration worked in the writeup, every stage A number within a few percent of it, and the reconciliation says where the model puts the effect and whether that is where the demonstration put it |
| 3 | Numbers right, reconciliation restates them rather than comparing the model to the demonstration |
| 2 | Hand value missing from the writeup, or a number wrong in a way the sheet's own check would have caught (a plain bar that does not return the nominal stress, a ratio that should be 4 and is not) |
| 1 | Model built, no hand value and no reconciliation |
| 0 | Stage A absent, or it documents a different model than the one the sheet describes |

**Stage B completeness, 3 of the 6 points, scored per pair.**

| Pts | What it takes |
|---:|---|
| 3 | Every item the sheet asks for is present, each one carries the data the sheet names, and both partners' committed predictions are quoted from the files committed before solving |
| 2 | Every item present, but one is thin: a model-summary table missing the mesh size, a result figure with no value labeled at the location of interest, a prediction quoted without its link |
| 1 | One required item absent, or two items thin |
| 0 | No writeup, or the writeup documents a different model than the one built |

**FEA vs. hand-calc reconciliation, 2 points, scored per pair.**

| Pts | What it takes |
|---:|---|
| 2 | Both numbers reported with units, % difference computed per §3, and a cause named that points at a specific modeling choice (mesh density, a boundary condition, an idealization in the closed-form formula, a material property) **and** says which direction that choice pushes the result |
| 1 | Numbers and % difference present, a cause named but not tied to a specific choice or to a direction |
| 0 | No comparison, or a % difference asserted without the two numbers behind it |

**Grade the explanation, not the agreement.** A 30% discrepancy with a
specific, direction-carrying diagnosis earns 2. A 2% agreement with no
reconciliation paragraph earns 0 on this row. When a pair loses a point here,
write the one sentence that points at the cause they missed; the feedback is
the point of the row.

**Communication quality, 1 point, scored per pair.**

| Pts | What it takes |
|---:|---|
| 1 | Within 3 pages; the result figure is annotated with the quantity and its value at the location of interest; the table is legible at 100% zoom; the conclusion says in 2-3 sentences when the model can be trusted and for what |
| 0 | Any of those four fails |

**Units are part of every row.** State the unit system once in the
model-summary table, put units on every input and every reported result, and
convert before computing a % difference. A number with no units does not earn
the row it sits in.

## 3. How to compute the % difference

The hand calculation is the reference, always, so that everyone's number means
the same thing:

```
% difference = 100 × |FEA - hand| / |hand|
```

Convert both values to the same units first. Where direction matters (a
deflection that FEA puts above or below the beam-theory value, say), also
report the signed difference `100 × (FEA - hand) / |hand|` and say which way
it went. Where the hand value is zero, do not divide: report the absolute
difference with its units, and the sheet says what counts as small.

## 4. Individual and shared points

The writeup is one document per pair and all 10 points are shared rows,
marked once, with both partners receiving the same subtotal. Two things stay
individual without carrying points of their own: the prediction each partner
commits before solving (quoted in the writeup, and a missing or post-hoc one
costs the stage B completeness row), and the exit question on the Canvas
submission, which completes the submission.

## 5. Weeks this rubric does not cover

- **Lab 1 (onboarding):** graded as a software-setup verification supporting A0,
  not a writeup, complete/incomplete against the Lab 1 sheet's checklist. It has
  no stage A either: only one lecture precedes it, and that lecture has no demo
  for a lab to model.
- **Project labs (4, 9, 10, 14):** no writeup and no stage A. Attendance and participation are
  recorded and the work product feeds the design-project deliverables (P2 to
  P4), which are graded under
  `final-design-project.md`. Award the lab's 10
  points as a participation credit per the sheet's individual-accountability
  elements.
- **When a sheet substitutes an item** (Lab 8's optional teardown-shaft
  dimensions, for instance) the sheet wins and its replacement carries the
  same points as the item it replaces. A dimension is never dropped from the
  total and never awarded to everyone by default: if a week genuinely has no
  reconciliation to do, that sheet names the task that takes its place and
  what it is worth, and this file's 10-point total still holds.

## 6. Late work and make-ups

**The same ladder as homework: 20% off per day late, floored at 30%, enforced
by the course-level Canvas Late Policy.** The numbers, the reason a lock date
is never set, and the accommodation route are in
[`homework-grading-rubric.md`](../assessments/rubrics/homework-grading-rubric.md) §5; they are not
repeated here so that they cannot drift apart.

Two things specific to labs:

- **A late writeup is still graded and still returned.** Writeups are due
  Wednesday so that feedback lands before the next Thursday lab, and one graded
  after the next lab has run has lost most of its value. Return grades inside that
  window where you can, but grade the late ones too.
- **Missed sessions are made up the same day.** Both Thursday sections run the
  same lab, so attending the other section is the standard fix and needs no
  paperwork. A university-excused absence that neither section can cover goes
  to the instructor of record as a due-date override, the same route as
  homework.
