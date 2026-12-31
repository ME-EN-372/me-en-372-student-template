# Oral Defense: Rubric

> **Used by:** the design project. Every student
> defends their team's project individually and receives their own score.
> **Weight:** 10% of your course grade, separate from the project artifact,
> which is worth 25%.
> **When:** not on the calendar yet. The window will be posted on Canvas and
> sign-ups will open at least two weeks before the first slot. Nothing about
> this assessment is due until that posting exists.
> **Conditions:** in person, no AI, no internet.

The oral defense is where you talk an examiner through your own analysis. It is
scored on whether you can explain and defend the engineering in your report, not
on presentation polish.

## 1. Format and logistics

- **Duration:** 12 minutes per student. About 9.5 minutes of defense, plus
  buffer for transitions and for the examiners to write up the rubric.
- **Location:** a small classroom or the instructor's office, with two examiners
  present: the instructor plus a teaching assistant (TA) or a second faculty
  member.
- **What you may bring:** printed copies of your team's P1 to P4 deliverables,
  one printed page of your own notes, a calculator, and a pencil. No phone, no
  laptop, no smartwatch.
- **Your report is open in front of you, and looking something up is not
  scored.** What is scored is what you say about what you find. There is no
  clock on finding a page.
- **What you may not bring:** anything connected to the internet, any AI tool,
  and any second person. You defend your team's work alone.
- **Recording:** with your written consent the defense is audio-recorded, so
  that a grade appeal has something to appeal to. Recordings are deleted at the
  end of the term per FERPA.

## 2. Structure (about 9.5 minutes)

| Phase | Time | What happens |
|---|---:|---|
| Stand and deliver | 2 min | You present the headline result of the project, unprompted: what the product was, what component you analyzed, and what number you got. |
| Q1, *contribution* | 1.5 min | "Name one calculation or design decision you personally owned. Walk us through it, and tell us where its inputs came from." |
| Q2, *load path* | 1.5 min | "Walk us through a load-path free-body diagram from your P2 or P3 package. Why those reactions?" |
| Q3, *failure modes* | 1.5 min | "Which failure modes can your component actually reach? Take one you checked and one you ruled out, and say why for each." |
| Q4, *finite element analysis (FEA)* | 1.5 min | "Show us your mesh-convergence evidence. What decision does the FEA support that the hand calculation did not?" |
| Q5, *perturbation* | 1.5 min | "In P3 you assumed X. What if X were half, or double? Predict the direction first, then justify it." |

All five questions are asked. Follow-ups inside a question are fine; the five
themselves are fixed, because the six rubric rows are scored from them.

**How to prepare.** Know where every number in your report came from and which
tier of the measurement hierarchy it sits in (project brief, section 7). Be
ready to reproduce one intermediate step of something you did yourself, on
paper, without the spreadsheet. Practice saying the headline result out loud in
two minutes. Q5 is not a trick: predicting the direction of a change before you
calculate it is the habit the course is teaching.

## 3. Rubric (100 pts, scaled to 10% of course grade)

Each row is scored at one of five levels and names the learning outcome (LO) it
is evidence for. **The points are printed, so there is nothing to interpret:** a
level 3 on a 20-point row is 15 points, not 3 and not 75% of something else.

| Dimension | 4, exemplary | 3, proficient | 2, developing | 1, novice | 0, absent |
|---|---|---|---|---|---|
| **Authorship of your own contribution** (LO 9) <br> **24 / 18 / 12 / 6 / 0** | Names a calculation or decision they owned, reproduces one intermediate step of it on paper, sources every input in that step, and says who on the team checked it | Names it and reproduces the step; one input unsourced, or the team review not described | Names it and describes the method, but cannot reproduce a step | Names a contribution the report does not support, or describes only what the team did | Cannot name a contribution of their own |
| **Free-body and load-path reasoning** (LO 1, 2) <br> **20 / 15 / 10 / 5 / 0** | Produces the free-body diagram, names every reaction and why it exists, and traces the load from input to ground through the parts that carry it | Produces the free-body diagram and names every reaction correctly | Produces the free-body diagram; one reaction wrong or missing | Distinguishes force, moment and stress but cannot produce a consistent free-body diagram | No free-body diagram |
| **Failure-mode reasoning, for the modes your component reaches** (LO 2, 4, 6) <br> **16 / 12 / 8 / 4 / 0** | For each mode checked, names the criterion and why that criterion fits this material and this loading; names a mode ruled out with a reason specific to the component | Names the criterion for each mode checked and applies it correctly; the ruled-out mode is named but the reason is generic | States a criterion and applies it, but cannot say why it fits | Names a criterion that does not fit the material or the loading | No criterion cited |
| **FEA judgment** (LO 7) <br> **16 / 12 / 8 / 4 / 0** | States the quantity the mesh study converged and the evidence for it, the engineering decision the FEA supports, and one limit of that decision | Discusses convergence and the boundary-condition choices behind the model | Describes the model they ran but cannot critique it | Reports the FEA number as the answer, with no model detail | Cannot describe the model |
| **Sensitivity: response to a perturbation** (Bloom: Evaluate) <br> **16 / 12 / 8 / 4 / 0** | Predicts the direction, names the governing relation, and states the assumption that limits the prediction | Predicts the direction and names the governing relation | Predicts the direction correctly, no relation named | Answers substantively, direction wrong | No substantive response |
| **Communication** (LO 9), scored from the whole defense <br> **8 / 6 / 4 / 2 / 0** | Every answer starts with the answer; numbers come with units; a term the examiner questions gets defined on request | Answers are complete and audible; some arrive before the point is stated | The content is there, but the examiner has to ask twice to get it | Answers are fragmentary | Cannot convey a result |

**Total: 100 points.** All six rows at level 4 is 100; all six at level 3 is 75.

### Rules that apply to every row

- **Your modes, not a list.** The failure-mode row is scored on the modes your
  own component can actually reach, which is exactly what your P3 failure-mode
  hypothesis named: static yielding always, plus whichever of fatigue,
  buckling, joint separation, contact or deflection your component's service
  loading makes real. **Eliminating a mode earns the same credit as checking
  one**, provided the reason is specific to your component. A student whose
  bracket sees one static load is asked why fatigue is not in play, and a
  complete answer to that question scores 4. Nobody is asked to recite a theory
  their component has no use for.
- **The FEA row applies to everyone**, because every team builds a model: P3
  requires a preliminary one and P4 a converged one
  (`final-design-project.md`). What varies between
  students is the component, not whether there is a model to defend.
- **Correct method, wrong number, full marks.** An arithmetic slip costs
  nothing on any row. It is noted on the sheet so you know, and the row is
  scored on the method.
- **Slow is not lower.** Accent, pace, hesitation and stage fright are not
  scored. A student who uses the full 90 seconds and gets there scores what
  they got to.
- **No row is scored from nothing.** If a probe did not produce evidence for
  its row, the examiners ask again before you leave the room rather than
  guessing at a level.

## 4. Instructor materials, examiner guidance

Everything from here down is for the examiners and is dropped from the
student-facing render. Keep every heading below §3 starting with "Instructor
materials": `_strip_instructor_sections` re-evaluates at every heading of any
level, so a plain `###` subheading inside this section would switch the render
back on and leak the rest of it to students.

**Scoring protocol.**

- **Independent provisional ratings.** Each examiner marks all six rows alone,
  without discussion, before the student leaves the room.
- **Reconcile row by row, immediately.** Where the two agree, that level
  stands. Where they are one level apart, they discuss and agree; if they have
  not agreed inside a minute, record the average of the two point values.
- **Escalate at more than one level.** A gap of more than one level on any row
  sends that row to the instructor, who scores it from the recording. Two or
  more such rows on the same student sends the whole defense.
- **Record the final score before the next student starts.**

**Calibration.**

- **The first three defenses of the first session are the calibration set.**
  Score them independently, reconcile all six rows on all three, and enter
  nothing until that is done. If any row differs by more than one level on any
  of the three, agree the wording of that row's anchors in writing, then
  re-score all three against the agreed wording.
- Repeat the calibration set whenever a new examiner joins the pair.
- **Drift check.** At the end of each day, both examiners independently
  re-score the recording of that day's first defense. If either set has moved
  by more than one level on any row, review the day's scores against the
  written anchors. This replaces per-day quartile re-ranking, which compared
  students to each other rather than to the criteria.

**Running the room.**

- **Do not merge or drop questions.** All five are asked, because the six rows
  are scored from them. Follow-ups inside a question are encouraged.
- **Do not ask gotcha questions.** Pick perturbations that are plausible for
  the student's own component.
- **Do not penalize accent, speed, or stage fright.** The rubric is about
  engineering ownership, not presentation polish.
- **Authorship follow-up.** If the defense and the contribution statement in
  P4 describe different work, note "needs follow-up" on the rubric rather than
  raising it in the room, and consult the Office of Student Success per BYU
  Honor Code procedure. The defense produces evidence, it is not the hearing.

## 5. Instructor materials, scheduling (open)

**The window is option 2 below, and the sheet exists.** Defenses run in four
three-hour blocks in week 15, Mon Dec 7 to Thu Dec 10, two examiner pairs in
parallel at 12 minutes a student: 120 slots for a cohort of about 96. The
student-facing sheet is `oral-defense-signup.md`,
generated by `scripts/make_defense_slots.py` from the window at the top of that
file, so moving the window is one edit and one command. Friday Dec 11 is left
clear because P4 is due that afternoon, which means students defend the work as
it stands rather than the submitted package; the sheet says so.

Two things are still the instructor's to do, and until they are done the sheet
is a plan rather than a promise: **book the rooms and the four examiners**, and
**create the Canvas appointment group** (Calendar, then Create, then Appointment
Group; 12-minute slots over those blocks, limit 2 students per slot). Both are
tracked in `docs/course-review/open-decisions.md`.

Everything below is the arithmetic that picked option 2, kept because a smaller
cohort or a second grader changes the answer.

**The arithmetic, so the options can be compared.** About 96 students at
12 minutes each is 1,152 minutes, or **19.2 hours of examiner-pair time**. With
N pairs running in parallel the wall clock is 19.2 / N hours: 9.6 hours at two
pairs, 6.4 at three, 4.8 at four. Every option below is a way of paying that
bill.

| Option | Wall clock | What it costs |
|---|---|---|
| **1. The scheduled finals period, parallel pairs.** Exam 3 sits in the Testing Center window, so the class's assigned finals slot is free (schedule design notes) | A 3-hour slot with 4 pairs seats 60 defenses, about two thirds of the cohort; the rest needs a second block | 4 rooms and 8 examiners at once, and the defense has to be made formally part of the final for attendance to be obligatory |
| **2. Sign-up appointment blocks, weeks 14 to 15** | 19.2 pair-hours over ten working days is about one hour a day for two pairs | No class time lost, but the most calendar management, and it lands on top of P4 (due Fri Dec 11) and Exam 3 preparation |
| **3. Convert Labs 13 and 14 (Thu Dec 3 and Dec 10)** | Two 50-minute sections per Thursday, 4 pairs, seats 33 per Thursday, so 66 across both | Costs the Lab 14 showcase debrief, which is what that period exists for, and still does not cover the cohort |
| **4. Team defense, individually scored.** 20 to 24 teams at 25 minutes | 8.3 to 10 pair-hours, about half | Cheapest way to keep the instrument, but less evidence per student, and the confident member tends to answer for the quiet one. Needs a rubric edit: each member takes Q1 plus one other probe drawn at random |
| **5. Shorten the slot to 8 minutes.** 1 min headline, 4 probes at 1.25 min, 2 min buffer | 12.8 pair-hours, a third off | One rubric row loses its probe. Drop that row and rescale rather than scoring it unobserved |
| **6. One examiner for routine defenses**, the second present only for the calibration set and for flagged defenses | Wall clock unchanged, examiner cost halved | Gives up the independent-rating protocol in §4, which is what the reliability of this rubric rests on |

Options 1 to 3 are room-and-people problems and need no change here. Options 4
to 6 change the instrument, so choosing one means editing §2 and §3 as well.

## 6. Instructor materials, provenance

Rubric structure adapted from PR #8 §4.1 ("oral exams or short viva defenses")
and §4.4 ("oral defense of design calculations, modeling choices, and safety
and ethical tradeoffs"); the authentication rationale is the synthesis in PR #8
§3 (Evangelista 2025; Khlaif et al. 2025; Farraj 2026). Full entries are in
`references.md`. Those sources support using an oral defense
as one authorship check among several; they are not cited here for any stronger
claim than that.

> **Changelog.** **v0.3 (2026-08-15)**, Edison C-31: the level-to-points
> mapping is now printed in every row (row maxima moved to 24/20/16/16/16/8 so
> each level is a whole number of points and the total stays 100); the
> authorship row is scored through contribution probes rather than through how
> fast a student can find a page, and the 10-second rule is gone; perturbation
> is scored in one row instead of three places; the failure-mode row is scored
> on the modes the student's own component reaches, with ruling a mode out
> worth the same as checking one; a contribution probe (Q1) was added so the
> individual score has individual evidence; the examiner protocol now requires
> independent ratings, row-by-row reconciliation, an escalation threshold and a
> calibration set, and the norm-referenced quartile re-rank is replaced by a
> criterion-referenced drift check; the unscheduled defense is stated as
> unscheduled, with the examiner-hour arithmetic and six options in §5.
>
> **v0.2 (2026-08-15)**, published to students as a Canvas page and rewritten
> for that audience: the D1-D7 deliverable names, which belonged to the
> superseded individual re-design project, corrected to P1-P4; examiner
> questions rewritten around the teardown project; examiner guidance and
> provenance moved under "Instructor materials" headings so the student render
> drops them (`_strip_instructor_sections`); "how to prepare" added, because a
> rubric students can read is only useful if it says what to do with it.
