# Lab 5: Mesh convergence at a groove and at a sharp corner

## Purpose

A finite element model reports a different peak stress on every mesh, so a
peak read from one mesh is not yet a result. In this lab Ansys Workbench
refines the mesh for you, loop by loop, on two parts. On a round bar with a
groove the peak changes less at each loop and settles, and the settled value
gives the stress-concentration factor $K_t$, which you compare with Shigley's
chart. At a sharp inside corner the peak rises at every loop and never
settles, because the exact stress at a corner with no radius is infinite.
Both solves finish normally; the refinement history is how you tell them
apart.

**Before the session (required):** watch the
[walkthrough video](https://www.youtube.com/watch?v=cFa10VvEJyw) and work the
hand calculations below. Every click is in the
[step-by-step tutorial](../../lab-05-mesh-convergence/index.html); this page
says what to do and why. The start files,
[`lab05-notched-rod.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-notched-rod.step)
and
[`lab05-perpendicular-beams.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-perpendicular-beams.step),
are in `labs/geometry/` of your course repository.

**Background (optional):** stress concentration and $K_t$ are in Shigley
[§3-13, p. 136][S3-13], the $K_t$ charts in [Table A-15, p. 1060][TA-15], and
mesh refinement in [§19-4, p. 982][S19-4].

## Hand calculations (for sentence 1)

The rod is $D = 24$ mm in diameter and 150 mm long, with a semicircular groove
of radius $r = 2$ mm at mid-length that leaves a root diameter $d = 20$ mm. A
force $F = 10$ kN pulls it along its axis. The material is Ansys's default
structural steel; $K_t$ does not depend on it. Symbols follow the
[notation page](../../course/notation.md).

- **H-1.** The nominal stress on the net section, at the groove root:
  $$\sigma_0 = \frac{F}{\pi d^2/4}$$
  where $\sigma_0$ is the nominal stress that Shigley's $K_t$ charts are
  based on. The model's $K_t$ is its settled peak divided by $\sigma_0$:
  $$K_t = \frac{\sigma_{\max}}{\sigma_0}$$
- **H-2.** $K_t$ from Shigley's chart for a round bar with a groove in
  tension (Figure A-15-13 in [Table A-15][TA-15]) at your $r/d$ and $D/d$.
  Your $D/d$ falls between two printed curves; say how you read between them.

## What you do, and why

1. **Import the notched rod and mesh it at the default settings.** The default
   mesh is the first loop of the refinement, not an answer.
2. **Fix one end face and pull the other with 10 kN along the axis.** The
   groove is 75 mm from each end, far enough that how the ends are held does
   not change the stress at the groove.
3. **Add a normal stress result along the rod's axis, scoped to the groove
   face only.** The refinement chases the peak of the result it is attached
   to. Left on the whole body, it can chase the edge of the fixed face, where
   the support stops the bar from narrowing as it stretches.
4. **Attach a Convergence object to that result (the maximum, an allowable
   change of 2 percent) and allow up to five refinement loops.** Ansys refines the
   mesh and solves again until two successive peaks differ by less than the
   allowable change, and it draws the history of every loop.
5. **Capture the Convergence History (Screenshot 1) and the stress contour at
   the groove (Screenshot 2).** The history is the evidence that the number
   settled; the contour shows where the peak sits.
6. **Divide the settled peak by $\sigma_0$ and compare the result with your
   chart reading.** $K_t$ is a ratio, so neither the load nor the material
   changes it.
7. **Import the perpendicular beams into a second analysis system, fix the
   bottom face of the upright, and load the free end of the arm with 1,000 N
   along the arm, in either direction.** The force has to
   turn the corner into the upright, which carries it to the base in shear
   and bending, so the sharp inside corner where the arm meets the upright is
   loaded.
8. **Add a von Mises (equivalent) stress result, scoped to the edge of the
   sharp inside corner, and run the same convergence loop with up to four
   loops.** Scoping makes the loop refine at the corner, which is where the
   question is.
9. **Capture the Convergence History (Screenshot 3).** A peak that rises at
   every loop and never meets the criterion is the result, not a failed solve.
10. **Save the project.** The optional extra credit reopens it.

## The decision you make: when the groove's peak counts as a result

The Convergence object stops when its criterion is met, but the criterion, the
scoping and the judgment that the number can be trusted are yours. Decide, and
defend it in sentence 3 of your README. Use these criteria:

- **Settled, not just stopped.** The change from loop to loop shrinks, and the
  last change is below your criterion. You may keep 2 percent or tighten it
  (to 1 percent, for example, with more loops) and report whether the peak
  moved.
- **Not met is not settled.** If the loops run out with the last change still
  above your criterion, allow more loops or refine at the groove and solve
  again before you read a number.
- **Read where the refinement happened.** The number comes from the result the
  loop refined, and Screenshot 2 shows it at the groove root. A maximum from a
  result on the whole body, or from a place the loop did not refine, is not
  evidence.
- **Plausible against the hand value.** A settled $K_t$ far from the chart
  points first at the nominal stress (net or gross section), the scoping or
  the load, and only then at the chart.
- **At the corner, no number.** A history that rises at every loop has no
  value to report. Sentence 2 says why, and what the real part has at that
  corner that the model lacks.

More than one choice earns full marks; the points are for the evidence and
the reasons.

## Deliverable (required)

The deliverable is not a report. Each partner fills in
[`labs/lab-05/README.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/lab-05/README.md)
in their own course repository (the link opens the student template's copy,
with a heading for each screenshot and blanks for the first two sentences;
write sentence 3 below them)
and submits the link to their `labs/lab-05/` folder. It is due in the week after
the lab; the day and time are listed on the [Week 6 page](../week-06/index.md).
The README contains:

- **Screenshot 1:** the notched rod's Convergence History, chart and table.
- **Screenshot 2:** the notched rod's stress contour on the groove face, the
  whole rod in frame so the groove's place on it shows,
  the legend readable.
- **Screenshot 3:** the perpendicular beams' Convergence History.
- **Sentence 1:** your settled peak, $\sigma_0$, your $K_t$, your chart reading
  (and how you read between the curves) and the
  percent difference, computed as in the
  [lab report format](../../labs/lab-writeup-rubric.md#the-percent-difference).
- **Sentence 2:** why the corner's peak never settles, and what a real part
  has there instead.
- **Sentence 3, the decision:** why your groove number is a result: the last
  change in percent, the criterion you used and what the result was scoped to.

**Extra credit (optional, up to 3 points):** two more screenshots,
[described in the tutorial](../../lab-05-mesh-convergence/index.html): the perpendicular beams with the mesh refined further at the
corner and the maximum labeled, and a sharp inside corner on a part of your
own.

| Scoring (10 points, graded for accuracy) | Points |
|---|---:|
| Screenshot 1 settled within the criterion, and sentence 1: a net-section $K_t$ within about 10 percent of the chart, with the percent difference right | 4 |
| Sentence 3, the decision: the last change, the criterion and the scoping, and why they make the number trustworthy | 2 |
| Screenshot 2: the peak at the groove root, legend readable | 1 |
| Screenshot 3 rising at every loop, and sentence 2: the reason and the fix | 3 |
| Extra credit (optional): the refined corner with its maximum labeled, and a sharp corner on a part of your own | +3 |

<!-- shigley-links -->
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S19-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/628[data-uuid-654e61a9c91943fe89c43ff5335b1315]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
