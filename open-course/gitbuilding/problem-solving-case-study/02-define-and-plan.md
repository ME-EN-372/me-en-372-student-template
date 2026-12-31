[case-study packet]:Parts.yaml#CaseStudyPacket
[structured worksheet]:Parts.yaml#StructuredWorksheet
[team whiteboard]:Parts.yaml#TeamWhiteboard
[failed specimen]:Parts.yaml#FailedSpecimen

# Case introduction, Define & Plan (15 min)

## Case introduction (instructor, 5 min)

The instructor presents the scenario from the
[case-study packet]{Qty: 1, Cat: part}, the twice-failed conveyor
head shaft, projecting or describing the fracture-surface notes, and
(if available) passing the [failed specimen]{Qty: 1, Cat: tool} around
base-first. Two ground rules go on the front board:

- **No calculations for the first 10 minutes.** Stages 1-3 only.
- **Every number your team writes carries a unit.** No bare numbers,
  on the worksheet or the whiteboard.

## Stage 1: Define the problem (teams, ~3 min)

On your [structured worksheet]{Qty: 1, Cat: part}, write a one-sentence
problem definition. Test it against the memo's version:

> *Weak (the memo):* "Figure out if the steel was bad."
> *Strong:* "Determine whether the nominal service loading, acting at
> the pulley-side shoulder, predicts fatigue failure of the 35 mm
> shaft section, and if not, identify what additional factor does."

Your sentence must name the **component**, the **location**, the
**suspected failure mode**, and the **decision it supports** (buy the
same shaft again, or change something).

## Stage 2: Given / Find (teams, ~4 min)

Fill the table. Three disciplines: **convert everything to one unit
system now** (SI recommended. Watch for the packet's non-metric
entries); **sort** each datum into one of three buckets, because two is not
enough here: *used in the nominal calculation*, *deferred to the verify
stage* (a real service condition that the nominal steady-state analysis
does not cover), and *not used* (genuinely irrelevant to this question);
and write *Find* as specific quantities.

| Given (SI value + source row) | Used now / deferred to verify / not used |
|---|---|
| | |
| | |
| | |

| Find | Symbol | Expected form of answer |
|---|---|---|
| e.g. shaft torque | *T* | N·m |
| e.g. bending moment at shoulder | *M* | N·m |
| e.g. fatigue factor of safety | *n* | dimensionless, ~0.5-5 |

## Stage 3: Assumptions & solution plan (teams, ~3 min)

List your assumptions **before** the plan, each with a one-clause
justification. At least four; the packet forces some of them (what is
the memo asking you to assume? what dimension is nowhere in the
table?). Then write the plan as a numbered sequence of *goals*, not
equations, e.g. "(1) torque from belt tensions, cross-check from
motor power; (2) bending moment at the shoulder from the overhung
load; (3) section stresses; (4) endurance limit with corrections and
*K*<sub>f</sub>; (5) Goodman factor of safety", on the
[team whiteboard]{Qty: 1, Cat: tool} where the instructor can see it
while circulating.

**Checkpoint before Step 3:** instructor glances at each whiteboard.
Teams whose plan trusts the "torsion-only" memo get one Socratic
question, *"what does the belt pull do to the shaft, and where does that
load land?"*, not the answer. (The packet says to treat the pulley's own
weight as negligible, so do not ask about it: there is no pulley mass in
the data and a question about it sends teams looking for a number that is
not there.)

**What this shows:** stages 1-3 are where the traps die. A unit error
caught in the Given table costs seconds; the same error caught after
the calculation costs the whole Execute phase, and uncaught, it ships
a wrong shaft. The structured method front-loads the thinking
precisely because errors compound downstream.
