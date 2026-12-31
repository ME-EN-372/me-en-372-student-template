# Lab 9: Analysis studio, idealize your component

## Purpose

Your team turns the component it chose at [Lab 7](../week-07/lab-7.md) into
something you can calculate: a load with its source, supports that match how
the part is held, a critical section, and a first stress and factor of safety
with the strength's source named. Then another team critiques it, and you post
the result as your scope.

The lab moves [P3, the analysis plan](../../project/p3-analysis.md) forward: the
posted scope is the idealization, load case, failure-mode hypothesis and first
hand calculation that P3 develops, and if it changes later, P3 says what changed
and why. Every number on it carries its tier, as the
[project brief](../../project/index.md#where-every-number-comes-from) requires.
The clicks for committing the files and submitting are in the
[step-by-step tutorial](../../lab-09-analysis-studio/index.html).

**Before the session (required):** bring the component, calipers if you have
them, your Lab 7 geometry and your P2 free-body diagrams.

**Background (optional):** Shigley [§5-11, p. 278][S5-11] on choosing a failure
criterion, [§3-13, p. 136][S3-13] on stress concentration, and, if your
hypothesis is fatigue, [§6-9, p. 321][S6-9] on the endurance limit modifying
factors. A teaching assistant's
[topology optimization walkthrough](https://youtu.be/SVfiJzFaix8), recorded in
Fall 2026 when this session ran that exercise instead, shows Ansys keeping only
the material that carries a beam's load, a picture of where the load path and
the critical section run.

## What you do, and why

1. **Alone, in the first eight minutes, commit a free-body diagram of the
   component with a load magnitude and its reasoning, and a failure-mode
   hypothesis: the criterion and the one feature you would watch.** Estimates
   made before the team talks show where your assumptions differ.
2. **As a team, compare the estimates and agree on one load case, recording any
   dissent.** The load is the assumption most likely to be challenged later, and
   a recorded minority view is useful in P4.
3. **Measure the three to five dimensions that set the stress, on a dimensioned
   sketch.** The sketch becomes P3's idealization figure.
4. **Choose the supports and the load magnitude (the decision below), and show
   the supports on the part.** The supports decide where the critical section
   is, and the load scales every stress.
5. **Find the critical section where the load and a feature combine, not only
   where the moment is largest.** A fillet or a hole at a smaller moment can
   govern.
6. **Compute the nominal stresses there and a first factor of safety against
   your hypothesized mode, with the strength's source named and every assumed
   input marked.** A stress needs only a load and a geometry, but a factor of
   safety needs a strength, and an invented strength gives a number that looks
   exactly like a real one.
7. **Swap worksheets with your partner team for four minutes each way, on
   loads, supports, idealization and strength sources, writing at least two
   named findings on theirs.** Loads and supports, not algebra, are where
   analyses go wrong, and a scope is cheapest to fix before a model is built on
   it.
8. **Accept or rebut each finding on your own worksheet, in writing.** A written
   answer is something P3 can cite; silence is not.
9. **Check the worksheet against the five criteria below and commit it to your
   team repository before you leave.** It is your scope.
10. **Answer the exit question on Canvas, alone.**

## The decisions you make: the load and the supports

More than one answer can earn full marks; the points are for the reasons.

**The load magnitude.** Prefer, in this order: a measurement of your product
(a luggage scale on a handle, a weighed part, a measured spring rate); a
nameplate or a datasheet; a stated classroom value from the table below. Take
the worst credible case in normal use (usually a stall, a jam or the end of
travel), and write the source beside the number.

| Human effort | Stated classroom value |
|---|---:|
| One-hand power grip, sustained | 150 N |
| One-finger push on a button or lever | 10 to 50 N |
| Wrist torque, one hand twisting a handle | 10 N m |
| Body weight leaned on a part | 700 N |

These are teaching bounds, not measured data: real values vary widely with the
person, the grip and the posture. Cite one as "the course's stated classroom
value", and use a measurement of your own product when you have one.

**The supports.** Show on the part how it is held, then pick the idealization
that matches:

- A plain bearing or bushing carries force but almost no moment: a simple
  support.
- A part clamped or pressed along a length carries moment: closer to a fixed
  support, and only as stiff as what holds it.
- A screw boss in a plastic housing is not rigid. If you model it as fixed, say
  which way that biases the stress.

## The scope worksheet

Copy this table into the file you commit, and fill in every row.

| Field | Entry |
|---|---|
| Component, and any dissent | |
| Material, and the evidence for it | |
| Idealized geometry (beam, shaft, plate, column, pin, bracket) | |
| Load case: magnitude, direction, and its source and tier | |
| Supports: type, location, and why they match the part | |
| Critical dimensions, with units and tiers | |
| Critical section, and the feature that makes it critical | |
| Failure-mode hypothesis, and its criterion | |
| First stress, first factor of safety, and the strength's source | |

Under it, the partner team's findings (at least two, each with the reviewer's
name) and your written accept or rebut for each. Before you commit, all five
criteria must be answered: the load justified with its source; supports that
match the part; the simplifications stated; a stress and a factor of safety at a
feature-driven critical section with the strength sourced; and the critique
block complete.

## Deliverable (required)

- **Each student:** the free-body diagram and hypothesis, committed to
  `labs/lab-09/` in your own course repository before the team huddle, and the
  exit question on the Lab 9 submission on Canvas: in one sentence, the physical
  reasoning behind your team's load magnitude; in a second, the assumption in
  that reasoning most likely to be wrong.
- **Each team:** the scope worksheet with its critique block, committed as
  `labs/lab-09/scope.md` in the team repository. Each student pastes its
  link on the Canvas submission.

The day and time it is due are on the [Week 10 page](../week-10/index.md).

| Scoring (10 points) | Points |
|---|---:|
| Your free-body diagram, load magnitude with its reasoning, and hypothesis, committed before the huddle | 3 |
| The scope worksheet complete: every row filled, dimensions with units, assumed inputs marked, a first factor of safety with the strength's source | 2 |
| The critique your team gave: at least two substantive, named findings on the partner team's worksheet | 2 |
| The worksheet committed with all five criteria answered | 2 |
| The exit question | 1 |

<!-- shigley-links -->
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S5-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/226[data-uuid-69a26e135e2a405ebc278589a2e40d86]!/4/2[data-uuid-d66ca7131eeb45cb883a4fbdb3eb3a83]/8[data-uuid-735b3e816ce54b51840be4fd5cd55f37]/3:106[ail%2Cure]
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
