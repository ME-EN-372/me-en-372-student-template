# Lab 14: Showcase, part 2, and the finite element wrap-up

## Purpose

The last lab of the course. The section watches a highlight from each team's
showcase video, each team settles how its hand calculation and its finite
element model compare and why, and the class reads every team's answer
together to see whether one cause of the differences dominates.

The lab moves [P4, the final analysis package](../../project/p4-report-and-video.md)
forward: the findings row below is the core of P4's comparison with the hand
calculation, its diagnosis and its engineering decision (see the
[rubric](../../project/rubric.md#p4-final-analysis-package-31-points)), and
the screening is the audience for [P4a](../../project/p4-report-and-video.md#p4a-the-showcase-video).
The lab meets in [Week 15](../week-15/index.md). The clicks for committing and
submitting are in the [step-by-step tutorial](../../lab-14-showcase-fea-wrap/index.html).

**Before the session (required):** hand in P4a with the start time of the
segment to screen. The segment's length is set from the number of teams
(90 seconds for 12), and your instructor posts it before P4a is due. Bring your team's
near-final P4 comparison and the [Lab 10](../week-10/lab-10.md) checkpoint
file.

**Background (optional):** the checks from outside the model in
[L39, trusting a finite element result](../week-15/l39-fea-credibility.md#checks-from-outside-the-model):
a hand check verifies a model, and only the real part validates it.

## What you do, and why

1. **Alone, in the first five minutes, write your component's hand value and
   model value with units, the signed difference $\Delta_\%$ (defined under
   the [P4 rubric](../../project/rubric.md#p4-final-analysis-package-31-points)),
   your ranking of the two most likely causes of the difference from the list
   below with one line of evidence for the first, and the number you would
   stake a design decision on. Commit it to `labs/lab-14/stance.md` in your own course
   repository.** A stance written before the team talks keeps every member's
   view on the record, and a disagreement you can state is a P4 paragraph half
   written.
2. **Watch each team's highlight. As each one ends, a member of that team
   says the headline in one sentence, in 15 seconds: "the hand calculation
   said X, the model said Y, a difference of Z percent."** A number stated
   after the video tests whether the video carried it. Note one video where
   the result landed, and why, for the ballot on the Lab 14 submission
   (below).
3. **As a team, compare your stances and agree on the ranking, the stake and
   the findings row, recording any dissent.** P4 speaks with one voice, and a
   recorded minority view is evidence the team weighed the alternatives.
4. **Make the matching edits to the P4 comparison now. Check a number on your
   finished model if you must, but start no new modeling.** A result you cannot check
   again before P4 is due does not belong in P4.
5. **Read your findings row aloud in twenty seconds, then look at the whole
   section's rows: does the model read higher or lower than the hand
   calculation across teams, which cause comes up most, and how many teams
   stake their decision on each number?** A dozen components analyzed the same
   way show which habits matter; one project cannot.
6. **Answer the exit question alone.** It asks what you take from the
   project, which is yours rather than the team's.

The causes to rank, the same list for every team so the section's rows can be
compared:

| | Cause |
|---|---|
| a | The supports idealized differently in the two models |
| b | The stress-concentration factor $K_t$ handled differently: applied in one and not the other, or in both |
| c | The load's magnitude or how it is spread |
| d | Geometry removed from the model |
| e | Material properties |
| f | Mesh (discretization) error |

## The decision you make: which number you would stake a design decision on

The hand calculation, the model, or neither without a test. More than one
answer can earn full marks; the points are for the reasons. Use these
criteria:

- **Which model matches the real part where it governs.** Compare the
  supports, the load and the geometry at the critical section, not the level
  of detail.
- **Whether the model's number is trustworthy as a number.** It comes from
  your converged mesh, read away from any singular feature.
- **Whether the hand calculation's $K_t$ fits.** The chart's geometry matches
  the part's, and its radius is measured or stated with a range.
- **Whether agreement proves anything.** Two models that share an
  assumption, such as an unmeasured fillet radius, or a rigid support on a
  part held in more than one place, agree and are wrong together. Comparing them checks the arithmetic of both; only a measurement
  of the real part tests the assumption. "Neither without a test" names the
  test.

"The model, because it is more detailed" is not a reason.

## The findings row

Copy this table into `labs/lab-14/findings.md` in the team repository and fill
in every row.

| Field | Entry |
|---|---|
| Component, and the quantity compared with its location and units | |
| Hand value | |
| Model value, finest mesh | |
| $\Delta_\%$, signed (positive when the model reads higher) | |
| The cause ranked first (a to f), with one line of evidence | |
| The number you would stake a design decision on, and why | |

## Deliverable (required)

- **Each student:** the stance, committed to `labs/lab-14/stance.md` in your
  own course repository in the first five minutes, and the Lab 14 submission
  (in Fall 2026, on Canvas) with
    - the ballot: one video where the result landed, and why, in a line; and a
      vote for the team with the best explanation of a difference between hand
      calculation and model, and one for the best teardown story;
    - the exit question, answered alone: in two sentences, why your hand
      calculation and your model differ, and which number you would stake a
      design decision on; in one sentence, the habit from this course you
      expect to keep using;
    - the link to the team's findings row.
- **Each team:** the headline sentence at the screening, and the findings row,
  read aloud and committed as `labs/lab-14/findings.md` in the team
  repository.

The day and time it is due are on the [Week 15 page](../week-15/index.md).

| Scoring (10 points) | Points |
|---|---:|
| Your stance, committed before the team compares stances: both values with units, $\Delta_\%$, two ranked causes with evidence for the first, and a stake with its reason | 3 |
| Your team's headline sentence at the screening | 1 |
| The findings row complete: the quantity with units, both values, the signed $\Delta_\%$, the first cause with its evidence, and the stake | 3 |
| The ballot: both votes and the line on why a result landed | 1 |
| The exit question | 2 |
