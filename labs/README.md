# Thursday FEA labs

There are 13 Thursday labs and **seven lab writeups**, one from each
finite element analysis (FEA) lab after the first. Labs 1, 4, 7, 9, 10 and 14 have no writeup: Lab 1 is the
software-setup checkoff, Lab 9 is topology optimization of a beam handed in
through its own [README](lab-09/README.md), and Labs 4, 7, 10 and 14 are project
labs whose work product goes into P2, P3 and P4. **Labs 4, 7, 9, 10 and 14 each
have a short Canvas submission of their own (required)**, done by each of you
and listed in the second table below. There is no Lab 6: Thursday, October 8
is Part 1 of Exam 1, in the same room and time slot.

| Writeup | Lab meets | Due, 5:00 pm Mountain Time |
|---|---|---|
| Lab 2, chalk in torsion | Thu Sep 10 | Wed Sep 16 |
| Lab 3, shear versus bending along a beam | Thu Sep 17 | Wed Sep 23 |
| Lab 5, mesh convergence | Thu Oct 1 | Wed Oct 7 |
| Lab 8, fatigue of an engine piston | Thu Oct 22 | Wed Oct 28 |
| Lab 11, moving parts: a gear pair and a slider-crank | Thu Nov 12 | Wed Nov 18 |
| Lab 12, bolted joint | Thu Nov 19 | **Tue Nov 24** |
| Lab 13, buckling | Thu Dec 3 | Wed Dec 9 |

Lab 12 is pulled one day earlier than the pattern, because Wed Nov 25 is a BYU
no-class day. Each lab sheet
repeats its own due date at the top. If a date on a sheet ever disagrees with
this table, the sheet is the authority.

| No writeup, Canvas submission | Lab meets | Due, 5:00 pm Mountain Time |
|---|---|---|
| [Lab 4, teardown bazaar](https://byu.instructure.com/courses/36965/quizzes/644765) | Thu Sep 24 | Fri Sep 25 |
| [Lab 7, project studio](https://byu.instructure.com/courses/36965/quizzes/644768) | Thu Oct 15 | Wed Oct 21 |
| [Lab 9, topology optimization](https://byu.instructure.com/courses/36965/quizzes/644770) | Thu Oct 29 | Wed Nov 4 |
| [Lab 10, FEA studio](https://byu.instructure.com/courses/36965/quizzes/644771) | Thu Nov 5 | Thu Nov 5 |
| [Lab 14, showcase part 2 and FEA debrief](https://byu.instructure.com/courses/36965/quizzes/644775) | Thu Dec 10 | Thu Dec 10 |

These are graded with the labs, not as part of the project's P1 to P4. Lab 7's
submission sits in the Week 7 module on Canvas and is listed again in Week 8,
the week it is due.

## Every FEA lab runs in two stages

The 50 minutes split the same way every week:

- **Stage A (about 15 minutes, 4 points).** You rebuild, in Ansys, the
  demonstration the class saw at Wednesday's lecture. See the principle
  physically on Wednesday, make the software reproduce it on Thursday.
- **Stage B (the rest, 6 points).** The week's FEA technique, verified against
  hand calculations, closing with a choice of one exploration task: a curated
  real-world case study on the same principle, or an everyday example you pick
  yourself. You set it up in lab and finish it at home. Doing the other task
  as well earns up to **2.5 points of extra credit**.

Nothing is due before a session. The hand calculations are part of the
writeup, and the one thing each of you does alone is commit a quick
prediction at the start of the session, before the model runs.

## Where the files go

One folder per lab, named after the lab number:

    labs/
      lab-02/
        prediction-<your netid>.md  your committed prediction, from the session
        writeup.md                  the writeup you wrote with your partner
        figures/                    the stage A and stage B result figures
      lab-03/
      ...

Start every writeup from [`TEMPLATE-lab-writeup.md`](TEMPLATE-lab-writeup.md).
The headings in that file are the rubric.

## One writeup per pair, committed by each of you; one prediction per person

**You write the writeup with your partner, and each of you commits it in your
own repository.** There is no shared repository: each of you pastes the link to
your own `labs/lab-NN/` folder into the Canvas lab writeup submission.

**The prediction is individual and is committed in the session, before you
solve.** Each lab sheet marks one or two items as committed predictions: a
guess at a ratio, a hand value, a location. Type yours into
`labs/lab-NN/prediction-<netid>.md` in your own repository in the session's
opening minutes, so the commit time shows it came before the model ran, and do
not revise it afterwards. Quote both partners' predictions in the writeup with
links to the files.

## What a writeup has to contain

Three pages maximum:

1. **Stage A**, about half a page: the result figure, the stage A data table,
   and two sentences reconciling the model against what the class demonstration
   actually showed.
2. **Objective**, one paragraph: what you modeled in stage B and why.
3. **Model summary**, as a table: geometry, element type, mesh (element size and
   count at the result you report), boundary conditions, loads, material.
4. **Results**, one annotated result figure (contour or plot) plus the key
   numbers. A bare screenshot with no annotation loses the communication point.
5. **Hand-calc comparison**, your hand calculation next to the FEA value, the
   percent difference, and one paragraph reconciling the gap. The hand
   calculation is worked here, in the writeup.
6. **Stage B part 2**, up to one page: the exploration task you chose, under its
   own heading. The optional second task goes under a second heading.
7. **Conclusion**, two or three sentences on when this model can be trusted.

The reconciliation paragraph is graded on the **explanation, not the
agreement**. A 30% difference with a correct diagnosis earns full credit; a 2%
match with no diagnosis does not.

Some lab sheets ask for extra items. Those fold into the Results section, and
the lab sheet says so. **Labs 5, 8, 11, 12 and 13 are the exceptions:** each one's
whole deliverable is one to three screenshots, plus a few blanks to fill in for
Labs 5 and 8, in its own README ([`labs/lab-05/README.md`](lab-05/README.md),
[`labs/lab-08/README.md`](lab-08/README.md),
[`labs/lab-11/README.md`](lab-11/README.md),
[`labs/lab-12/README.md`](lab-12/README.md),
[`labs/lab-13/README.md`](lab-13/README.md)), which says exactly what they are.

## How to hand it in

1. Commit the writeup and the figures to your own repository, with links to
   both partners' committed prediction files.
2. Open that week's **lab writeup submission** on Canvas and complete it. It
   asks for the link to the committed work, your stage A and stage B numbers,
   which part-2 task you chose, and an individual exit question.

**The Canvas submission is what gets graded**, so the lab is not finished until
it is submitted.

## Where the 10 points are

| | Points |
|---|---:|
| Stage A: Wednesday's demonstration modeled correctly, with its hand value worked in the writeup, and reconciled with what the class saw | 4 |
| Stage B: the week's technique verified against your hand calculation, your committed predictions quoted, plus the part-2 task you chose | 6 |
| **Extra credit:** the other part-2 task as well, to the same accuracy standard | +2.5 |

Points are for **accuracy and thoroughness**, judged on merit against the
table above and the rubric on the Canvas lab page, not for completion. The link box
and the exit question on the Canvas submission carry no points of their own; the
link is how your work reaches the grader and the exit question is what completes
the submission, so leaving either out costs you the rows that depend on it.

## Start geometry

The STEP file for every FEA lab is already in [`geometry/`](geometry/), so there
is nothing to download before lab. That folder's README says which file goes
with which lab. Lab 3 is the one exception: its three beam files are yours
alone, picked so that your section covers the whole range of lengths, and they
are pushed into `lab-03/` in your repository with a README naming them.

## The lab sheets themselves

The step-by-step FEA instructions are on Canvas and on the course tutorial site,
linked from each week's Canvas lab page. Several labs have a matching hands-on
tutorial you can run before the session; the lab sheet links it, and running it
first is optional.
