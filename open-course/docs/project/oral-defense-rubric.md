# Oral defense

Every student defends the team's project alone, in a short appointment with two
examiners, and receives their own score out of 100. It is scored on whether you
can explain and defend the engineering in your team's work, not on presentation
polish. The defense's share of the course grade is in the
[syllabus](../course/syllabus.md#assessment), the
[project brief](index.md) describes the work you defend, and the
[project rubric](rubric.md) scores the team deliverables. The appointment
window and the sign-up are on the [Week 15 page](../weeks/week-15/index.md).

## Format

- **Twelve minutes per student**, about nine and a half of them questions,
  with two examiners: the instructor and a teaching assistant or a second
  faculty member.
- **You may bring** printed copies of your team's P1 to P4, one printed page of
  your own notes, a calculator and a pencil. Looking something up in your
  report is not scored; what you say about what you find is.
- **Not allowed:** a phone, a laptop, a smartwatch, anything connected to the
  internet, any AI tool, and any second person.
- **Recording:** with your written consent the defense is audio-recorded, so a
  grade appeal has something to appeal to.

## The questions

| Part | Time | What you are asked |
|---|---:|---|
| Headline | 2 min | Unprompted: what the product was, which component you analyzed, and the number you got |
| Q1, contribution | 1.5 min | Name one calculation or design decision you owned. Walk through it, and say where its inputs came from |
| Q2, load path | 1.5 min | Walk through a load-path free-body diagram from your P2 or P3. Why those reactions? |
| Q3, failure modes | 1.5 min | Which failure modes can your component reach? Take one you checked and one you ruled out, and say why for each |
| Q4, finite element model | 1.5 min | Show your mesh convergence evidence. What decision does the model support that the hand calculation did not? |
| Q5, a change | 1.5 min | Your analysis assumed some value; what if it were half, or double? Give the direction of the change, then the reason |

All five questions are asked, with follow-ups inside each, because the six rows
below are scored from them.

**To prepare,** know where every number in your team's work came from and its
tier (measured, sourced or assumed; see the [brief](index.md#where-every-number-comes-from)).
Be ready to reproduce one intermediate step of something you did yourself, on
paper, without the spreadsheet, and practice giving the headline in two
minutes.

## Rubric (100 points)

Each row is scored at one of five levels, and the points for each level are
printed in the row: a level 3 on the 20-point row is 15 points.

| Row (points at levels 4, 3, 2, 1, 0) | 4, exemplary | 3, proficient | 2, developing | 1, novice | 0, absent |
|---|---|---|---|---|---|
| **Your own contribution** (24, 18, 12, 6, 0) | Names a calculation or decision they owned, reproduces one intermediate step on paper, sources every input in that step, and says who on the team checked it | Names it and reproduces the step; one input unsourced, or the team's check not described | Names it and describes the method, but cannot reproduce a step | Names a contribution the team's work does not support, or describes only what the team did | Cannot name a contribution of their own |
| **Free body and load path** (20, 15, 10, 5, 0) | Draws the free-body diagram, names every reaction and why it exists, and traces the load from input to ground through the parts that carry it | Draws the diagram and names every reaction correctly | Draws the diagram; one reaction wrong or missing | Tells force, moment and stress apart but cannot draw a consistent diagram | No free-body diagram |
| **Failure modes your component reaches** (16, 12, 8, 4, 0) | For each mode checked, names the criterion and why it fits this material and loading; names a mode ruled out, with a reason specific to the component | Names and applies the criterion for each mode checked; the ruled-out mode has a generic reason | States and applies a criterion, but cannot say why it fits | Names a criterion that does not fit the material or the loading | No criterion |
| **Finite element judgment** (16, 12, 8, 4, 0) | States the quantity the mesh study converged and the evidence, the decision the model supports, and one limit of that decision | Discusses convergence and the boundary conditions behind the model | Describes the model but cannot critique it | Reports the model's number as the answer, with no model detail | Cannot describe the model |
| **Response to a change** (16, 12, 8, 4, 0) | Gives the right direction, names the governing relation, and states the assumption that limits the answer | Gives the right direction and names the relation | Gives the right direction, no relation named | Answers with substance, direction wrong | No substantive answer |
| **Communication**, from the whole defense (8, 6, 4, 2, 0) | Every answer starts with the answer; numbers have units; a term the examiner questions is defined | Answers complete and audible; some arrive before the point is stated | The content is there, but the examiner has to ask twice | Answers are fragmentary | Cannot convey a result |

Rules for every row:

- **The failure-mode row is scored on your component's own modes**, the ones
  your P3 hypothesis named. Ruling a mode out with a reason specific to the
  component earns the same as checking it.
- **The method is scored, not the arithmetic.** An arithmetic slip is noted so
  you know, and costs nothing.
- **Pace is not scored.** Accent, hesitation and nerves are not part of any
  row; an answer that takes the full time scores what it reaches.
- **No row is scored from nothing.** If a question produced no evidence for its
  row, the examiners ask again before you leave.

## For examiners

- Each examiner scores all six rows alone before discussing them, then the two
  reconcile row by row before the student leaves. A one-level gap is discussed
  and, if it is not settled in a minute, scored as the average of the two
  levels' points. A gap of more than one level goes to the instructor, who
  scores that row from the recording.
- The first three defenses are a calibration set: both examiners score them
  independently and agree in writing on the wording of any row that differed by
  more than one level before entering scores. Repeat it when a new examiner
  joins.
- Pick the change in Q5 from values the student's own component depends on.
- If the defense and the student's P4 contribution statement describe different
  work, note it on the score sheet and follow the university's academic
  integrity procedure afterwards; do not raise it in the room.
