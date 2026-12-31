# Lab 3: Shear against bending, and how short a beam has to be before shear matters

## Purpose

A loaded beam carries two stresses. The bending stress is largest on the top
and bottom faces, where the moment is largest; the transverse shear stress is
largest on the neutral axis, where the bending stress is zero. The bending
stress grows with the beam's length and the shear stress does not, so on a
long enough beam the shear stress can be left out of a stress calculation. You
model one cantilever at three lengths in Ansys Workbench, check both stresses
against the hand formulas from the [Week 3](index.md) lectures, and decide,
with your lab section's results, how long a beam has to be before the shear
stress can be left out.

**Before the session (optional):** work H-1 to H-3 for your three lengths,
if you have been given them; nothing is handed in until the report. Every
click is in the
[step-by-step tutorial](../../lab-03-shear-versus-bending/index.html); this
page says what to do and why.

**Background (optional):** Shigley covers bending stress in
[§3-10, p. 114][S3-10] and transverse shear stress in beams in
[§3-11, p. 118][S3-11].

## The beam

![A square cantilever of length l, depth h and width b, fixed at x = 0 and loaded by F at x = l; the largest bending stress is on the top and bottom faces at the wall, and the largest shear stress on the neutral axis](../../labs/figures/lab03-beam-setup.png)

*The cantilever. Drawn by
[make_lab03_figure.py](../../labs/figures/make_lab03_figure.py).*

A steel bar of square section, width $b$ and depth $h$ both 100 mm, is fixed at
one end and loaded at the other by $F = 100$ N, straight down. It is Ansys's
default structural steel, with no gravity load. Only its length $l$ changes. Your
instructor assigns each student three lengths, so that across your section
they run from 50 mm to 10 m. Without an assigned set, choose three that span
that range, such as 100 mm, 1 m and 10 m. In Fall 2026 each student found the three bars as
start files in `labs/lab-03/` of their course repository; without them, draw
the bar in SpaceClaim (a 100 mm square pulled to the length), as in Lab 2. Symbols are on the
[notation page](../../course/notation.md).

## Hand calculations (in your report)

For each of your three lengths:

- **H-1.** The largest bending stress, on the top and bottom faces at the wall,

  $$\sigma_{\max} = \frac{Mc}{I} = \frac{6Fl}{bh^2}$$

  where $M = Fl$ is the bending moment at the wall, $c = h/2$ the distance from
  the neutral axis to the top face, and $I = bh^3/12$ the second moment of area
  of the section.
- **H-2.** The largest transverse shear stress, on the neutral axis,

  $$\tau_{\max} = \frac{3V}{2A} = \frac{3F}{2bh}$$

  where $V = F$ is the shear force and $A = bh$ the area of the section. Say
  why it is the same for all three beams.
- **H-3.** The ratio $\tau_{\max}/\sigma_{\max}$, simplified until only $h$
  and $l$ are left. The class plot tests it.

## What you do, and why

1. **Import your longest beam and set the units to millimeters.** Stresses
   then read in MPa, the unit of your hand values.
2. **Mesh it with 20 mm bricks.** Five elements through the depth are enough
   to show how the shear stress varies from face to face.
3. **Fix one square end face.** It is the wall.
4. **Apply 100 N in the -Y direction to the other end face.** Y runs through
   the depth. A force typed along the length pulls the beam instead of bending
   it, and the model still solves.
5. **Solve for the normal stress along the length (X) and the shear stress in
   the XY plane, and note where each Maximum and Minimum sits.** The formulas
   say where each largest value should be; the model says where it is.
6. **Plot the shear stress along a path through the depth at mid-length, in
   the middle of the width.** Mid-length is as far as the beam gets from the
   support and the load. H-2 is the average across the width, and a square
   section does not carry the shear evenly across it, so say where your path
   runs when you compare.
7. **Plot the normal stress along a path on the top face, from the wall to the
   free end.** It shows where the bending stress follows H-1's straight line
   and where the support changes it: the evidence for the decision below.
8. **Enter two numbers in your section's shared workbook: the Maximum of the
   normal stress, and the mid-depth shear stress from step 6 without its
   sign.** The workbook is a spreadsheet with one row per beam, set up and
   linked by your instructor, and its class plot compares every beam read the
   same way. The Maximum sits at the wall, where the support raises it; allow
   for that when you read the plot against H-3.
9. **Repeat steps 5 to 8 for your other two beams.** Only the length changes,
   so the support, the load and the mesh carry over; move the two paths to the
   new length.
10. **Make the decision below.**
11. **Save the project and make a Workbench archive (`.wbpz`).** It holds all
    three models, so the grader can open them.

## The decision you make: where to read the bending stress, and when shear can be left out

**Where to read the bending stress for Table 1.** The model reports one
Maximum for the whole beam, and the support, not the beam, can set it. Choose
where you read and defend it:

- **Compared like with like.** A reading at a distance $x$ from the wall is
  compared with the formula at that section, $6F(l - x)/(bh^2)$, not with
  $\sigma_{\max}$ at the wall.
- **A property of the beam.** A reading that changes when the element size
  changes, or that depends on how the support is modeled, is not the beam's
  stress. Use the top-face path to say where the stress follows the formula.
- **Stated.** Report where you read each stress on each beam, and say what you
  do for a beam too short to have a section away from both ends.

**When the shear stress can be left out.** Choose a criterion and defend it:

- **Which numbers.** Say which two stresses you compare and whether they act at
  the same point in the beam.
- **What threshold, and why.** Five percent is a common choice; whatever you
  choose, say why it is small enough for a design calculation.
- **What it implies.** Turn it into a depth-to-length ratio with H-3, and check
  it against the class plot, including the short beams.

More than one answer can earn full marks; the points are for the reasons you
give.

## Deliverable (required)

One report per pair, written together in the
[lab report format](../../labs/lab-writeup-rubric.md), as a PDF. Each partner
uploads it with their own Workbench archive to `labs/lab-03/` in their course
repository and submits the link to that folder.
The report is due in the week after the lab; the day and time are listed on
the [Week 4 page](../week-04/index.md). The report contains:

- **Hand calculations:** H-1 to H-3 typed as equations, with units.
- **Table 1:** for both partners' six beams, $h/l$, the hand and model values
  of both stresses, where each model value was read, and the percent
  differences, with the hand value as the reference.
- **The decision:** where you read the bending stress, with the top-face path
  as evidence, and your criterion for leaving out the shear stress, with the
  depth-to-length ratio it implies, read against the class plot.
- **Figures:** Figure 1, the normal stress at the fixed end of one longest
  beam, zoomed so the top face is readable, with its Maximum marked; Figure 2,
  the shear stress through the depth at mid-length of the same beam; Figure 3,
  the section's plot of both stresses against beam length on log axes, taken
  after every lab section has met, with the number of beams in it. Under them,
  say where each largest stress sits in the model and why the model departs
  from the formulas near the wall and on the short beams.
- **Conclusion:** which of your own beams could skip the shear calculation, and
  what the agreement with the formulas does and does not show.
- **AI use:** the one line the
  [lab report format](../../labs/lab-writeup-rubric.md#what-a-report-contains)
  asks for.

| Scoring (10 points, graded for accuracy) | Points |
|---|---:|
| H-1 to H-3 worked with units, and Table 1 complete for six beams with the percent differences right | 3 |
| The decision: where the bending stress was read, with evidence; a stated criterion for leaving out shear, its depth-to-length ratio, and the class plot read against it | 3 |
| Figures 1 to 3 readable, and a correct explanation of where each largest stress sits and why the model departs from the formulas | 3 |
| Conclusion | 1 |

<!-- shigley-links -->
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
