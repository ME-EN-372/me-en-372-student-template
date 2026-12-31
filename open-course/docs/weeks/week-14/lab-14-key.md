# Lab 14 key

For [Lab 14](lab-14.md). Every team brings its own component, so there is no
common answer. A team's numbers are checked against its Lab 9 scope and Lab 10
checkpoint file. This key gives what full marks need, the acceptable answers to
the decision, an example findings row, how to read the section's rows, the
screening arithmetic and the running order. Its numbers are recomputed by
[check_project.py](../../project/check_project.py).

## What full marks need

| Row | Full marks | Half | Nothing |
|---|---|---|---|
| Stance (3) | Both values with units, $\Delta_\%$, two ranked causes with a line of evidence for the first, and a stake with a reason other than "more detailed", committed before the team compares stances | A ranking with no evidence, or a stake with no reason | Committed after the team compared stances |
| Headline (1) | Any member says the sentence with both numbers and the difference | | The slot passes without it |
| Findings row (3) | The quantity with location and units, both values, the signed $\Delta_\%$, the first cause with its evidence, and the stake | The sign dropped, or the cause with no evidence | No row |
| Ballot (1) | Both votes and the line on why a result landed | Votes with no line | Not cast |
| Exit question (2) | Why the two numbers differ and which to stake on, and a named habit | One of the two | Not answered |

The substance is graded again in P4, so grade these for completeness.

## The decision: acceptable answers

**The hand calculation,** when the model's supports are stiffer than the real
part's, or its number sits at or near a singular feature, and the hand
calculation's $K_t$ chart matches the geometry. **The model,** when it is
converged at the location that governs, its supports and load match the part,
and it resolves something the hand calculation cannot (a fillet with no chart,
a load path the beam formula ignores). **Neither without a test,** when both
rest on the same unmeasured assumption; full marks need the test named.
"The model, because it is more detailed" earns nothing on the stake.

## An example findings row

The crank-arm team from the [Lab 10 key](../week-10/lab-10-key.md#an-example-checkpoint-that-passes):

| Field | Entry |
|---|---|
| Component, and the quantity compared | Steel crank arm of a pencil sharpener; bending stress on the tension face, 8 mm from the root, MPa |
| Hand value | 60.0 MPa |
| Model value, finest mesh | 60.0 MPa |
| $\Delta_\%$ | 0.0 percent |
| The cause ranked first | None separates them: statics fixes the moment 8 mm from the root whatever the root's stiffness, and the bar is straight and of constant section there, where beam theory is exact. Agreeing checks the arithmetic, not the root |
| The stake | Neither at the root without a test. The stress there depends on how the hub grips the arm, which neither model represents: the model's value climbs with every mesh (73, 91, 117 MPa). Until then, the hand value at the root, 75.0 MPa, as the nominal stress. The test: a strain gauge as close to the hub's edge as it fits, under the measured 60 N, against the beam value at that point |

**The ballot line, full marks.** "Team 3 showed the reactions balancing the
applied load before any stress, so I believed the stress that followed."

**The exit question, full marks.** "Our two values agree because statics
fixes the moment 8 mm from the root and the bar is straight there; at the
root itself, where the hub grips the arm, I would stake nothing on either
model until a strain gauge at the hub's edge shows whether the joint raises
the stress. The habit: writing a prediction before running a model." Two common weak answers: "the model, because it is more accurate", and
a cause that is not in the team's evidence.

## Reading the section's rows

Take them in this order, and keep it short.

1. **The sign.** Does the model read higher or lower than the hand value
   across teams? Fixed faces make a model stiff, so its displacements read low
   and its stresses at the fixed corners high; a $K_t$ in the hand calculation
   pushes the hand value up. Scatter is the usual result, and saying so is a
   fine conclusion.
2. **The causes.** Supports (a) usually dominate. If they do, the lesson is
   that analysis effort belongs in the idealization more than in the mesh.
3. **The stake.** A show of hands for each number, and a volunteer from each
   camp for thirty seconds.

The size of $\Delta_\%$ decides what to discuss first; it is not an error
estimate. Under about 5 percent is not worth an argument, 5 to 25 percent is
the ordinary gap between two careful idealizations, 25 to 50 percent usually
has one cause worth finding, and over about 50 percent means the two models
answered different questions. A team that blames mesh
error (f) for a gap over 50 percent should be asked for its Lab 10 table,
which bounds the mesh error. Say what the rows are: a comparison of two models
for each of a dozen different parts, which tests the class's habits, not a
correlation. And correct any "our model is validated" here, while there is
time to fix the sentence in P4: nobody measured the parts.

## The screening arithmetic

The screening runs 22 minutes, 1320 seconds. Each team's slot is its
highlight, the 15-second headline and 5 seconds to change over, so for $N$
teams the highlight's length is $\lfloor 1320/N \rfloor - 20$ seconds:

| Teams | Highlight | Total |
|---:|---:|---:|
| 10 | 112 s | 1320 s |
| 11 | 100 s | 1320 s |
| 12 | 90 s | 1320 s |
| 13 | 81 s | 1313 s |
| 14 | 74 s | 1316 s |

Compute it for the real roster and post it where the class reads
announcements (in Fall 2026, on Canvas) before P4a is due, so teams pick
their segment to fit. "About two minutes" does not fit: at 12 teams, 120 s
plus 20 s is 140 s a team, 1680 s in all, and the last teams and the course
close are what get cut. Build one playlist of the segments the night before,
and cut each at its length.

## Running the session

| Time | Phase | If running late |
|---|---|---|
| 0 to 5 min | Stances, alone, committed; the order of the session | Never cut |
| 5 to 27 min | Screening, with a visible timer | Nothing left to cut but the segments; recompute the length for the teams still to go and say so |
| 27 to 35 min | Teams finalize; a teaching assistant types the rows as they arrive | Can shrink to five minutes |
| 35 to 45 min | Rows read aloud, then the sign, the causes and the stake | Drop the stake volunteers |
| 45 to 47 min | Course close: what carries into capstone; P4 is due on the date on the Week 15 page; the products go to electronic-waste recycling, never back to a store ([disposal rules](../../project/index.md#safety-and-disposal)) | Never cut |
| 47 to 50 min | Ballot and exit question, alone | Never cut |
