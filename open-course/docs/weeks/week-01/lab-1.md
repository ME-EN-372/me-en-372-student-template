# Lab 1: Finite element onboarding, a first model of a steel bracket

## Purpose

Lab 1 sets up the tools for the semester and reads a first finite element
model. In the first quarter hour you commit a file to your course repository;
then, with a partner, you load a steel bracket into Ansys Workbench, fix one
end, load the other, and read the stress and deflection at three points.
Finite element analysis (FEA) solves for the stress and deflection in many
small elements, so it reports a number everywhere; this lab starts the habit
of deciding which number describes the part. The session ends by forming your
teardown team for the [design project](../../project/index.md).

**Before the session (optional):** watch the
[walkthrough video](https://www.youtube.com/watch?v=gONKzxTlIh8), in which a
teaching assistant does the whole session in order. Every click is in the
[step-by-step tutorial](../../lab-01-fea-onboarding/index.html); this page
says what to do and why. You need your engineering computer-lab login, and
the course repository made from the GitHub username you submitted for
Assignment 0, Part 1 (see the [Week 1 page](index.md)).

**Background (optional):** Shigley [§19-1, p. 976][S19-1] introduces the
finite element method. The hand values below use bending stress,
[§3-10, p. 114][S3-10], and the cantilever with an end load in
[Table A-9, p. 1047][TA-9].

## The model

| Item | Value |
|---|---|
| Plate | $l = 120$ mm long, $b = 40$ mm wide, $t = 6$ mm thick |
| Hole | 12 mm diameter, on the centerline, 30 mm from the fixed end |
| Support | the 40 by 6 mm end face nearer the hole, fixed |
| Load | $F = 100$ N, perpendicular to the plate, spread over the other end face |
| Material | Ansys structural steel, $E = 200$ GPa, $\nu = 0.30$ |

The start file, `lab01-onboarding-bracket.step`, is in the `labs/geometry/`
folder of your course repository
([public copy](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab01-onboarding-bracket.step)).

![The bracket in top view with regions A to D and probe points 1 to 3](../../labs/figures/lab01-bracket-regions-probes.png)

*Top view, dimensions in mm, axes as in the start file. Regions: A, the
fixed end face, and D, the loaded end face, both seen edge-on and drawn heavy;
B, the edge of the hole; C, the top face. Probe points: 1 on the top face at
the edge of the hole, where you choose (the decision below); 2 on the top
face, 75 mm from the support; 3 at the center of the loaded end face. The load
points into the page, in $-z$. Drawn by
[make_lab01_figures.py](../../labs/figures/make_lab01_figures.py).*

## Hand values (worked here, to check the model)

Lab 1 hands in no calculations; these values tell you at once whether the
model is set up right. The plate is a cantilever bent out of its plane. Its
section has the second moment of area $I = bt^3/12 = 720$ mm⁴, and the
bending stress at its top face is $\sigma = Mc/I$, where $M$ is the bending
moment at the section and $c = t/2 = 3$ mm (symbols as on the
[notation page](../../course/notation.md)).

- **Point 2**, 75 mm from the support, where the moment is
  $M = F(l - 75\ \text{mm}) = 4500$ N mm:

  $$\sigma = \frac{Mc}{I} = \frac{(4500\ \text{N mm})(3\ \text{mm})}{720\ \text{mm}^4} = 18.8\ \text{MPa}$$

- **Point 1**, at the hole, 30 mm from the support. The moment is
  $M = 9000$ N mm and the net section is $b - 12 = 28$ mm wide, with
  $I_\text{net} = 504$ mm⁴, so the nominal stress is

  $$\sigma_0 = \frac{Mc}{I_\text{net}} = \frac{(9000\ \text{N mm})(3\ \text{mm})}{504\ \text{mm}^4} = 53.6\ \text{MPa}$$

  The hole raises the stress at its edge above this by the stress
  concentration factor $K_t$ ([Shigley §3-13, p. 136][S3-13]). The model
  measures it: $K_t$ is the stress at point 1 divided by 53.6 MPa. Shigley
  charts $K_t$ for this part, a rectangular bar with a transverse hole in
  bending, against the same net-section stress, in
  [Table A-15, p. 1060][TA-15]; reading it is optional, and it gives point 1
  a check that does not come from the model.

- **Point 3**, the deflection $y$ of the loaded end of a plain cantilever (no
  hole); it is downward, so $y$ is negative:

  $$y = -\frac{Fl^3}{3EI} = -\frac{(100\ \text{N})(120\ \text{mm})^3}{3(200\,000\ \text{MPa})(720\ \text{mm}^4)} = -0.400\ \text{mm}$$

- **The support.** The section at the wall carries $M = Fl = 12\,000$ N mm,
  a nominal bending stress of 50.0 MPa.

## What you do, and why

1. **Open your course repository and commit `labs/lab-01/results-<netid>.md`
   with one line in it, where `<netid>` is your university login name.**
   Everything you hand in this semester goes into
   folders like this one.
2. **Post a first question to `@claude` in an issue in your repository.** It
   is Assignment 0, Part 2, and carries no Lab 1 points.
3. **Launch Ansys Workbench and SolidWorks, and check that both licenses
   work.** A license problem found now is fixed in minutes by a teaching
   assistant.
4. **Import the start file into a Static Structural analysis and generate the
   default mesh.** The geometry is given, so the time goes to the steps every
   model has: mesh, supports, loads and results.
5. **Fix the whole end face nearer the hole (region A).** It stands in for the
   wall the bracket is welded or bolted to. Fixing one edge instead puts the
   whole reaction on a line and creates a stress the bracket does not have.
6. **Apply 100 N perpendicular to the plate on the far end face (region D),
   entered as components: $-100$ N in $z$.** Components make the direction
   explicit: in the start file $z$ is normal to the plate, so the arrow points
   out of the plate's plane, downward.
7. **Solve for the equivalent (von Mises) stress and the total deformation.**
   The von Mises stress combines the stress components at a point into one
   number; on the top face, away from the hole and the support, it equals the
   bending stress.
8. **Probe the stress at point 2 and the deflection at point 3, then probe
   around the edge of the hole (region B) on the top face (region C).** Points
   2 and 3 have hand values above, and a point 2 reading outside 17.5 to
   20.0 MPa means a unit, a face or a direction is wrong. Where you read point 1 at the hole is the
   decision below.
9. **Note the largest stress on the plot and where it sits, then play the
   deformation animation.** The largest number on the plot is part of the
   decision. The animation enlarges the deflection by a display scale factor;
   the real movement is a fraction of a millimeter.
10. **Optional, if your pair finishes early: refine the mesh on the fixed end
    face and at the hole (regions A and B) to 0.5 mm and then to 0.25 mm,
    solving each time, and watch which numbers move.** A number that keeps
    growing as the elements get smaller belongs to the mesh, not to the part;
    one that settles belongs to the part.
11. **Form your teardown team and read the product requirements together.**
    A team is four or five students from the same lab section, because the
    project labs meet by section.
12. **Fill in your results file, commit it, and submit** (below).

## The decision you make: where to read the stress at the hole

The nominal stress at the hole is 53.6 MPa, and the stress at its edge is
higher by the factor $K_t$. The model gives a different stress at every point
around the hole and through the thickness, and its largest stress can sit
where the support or the load is applied. Choose where you read point 1 and
defend it in one or two sentences in your results file, saying why the
largest stress on the plot is or is not the stress at the hole. Use these
criteria:

- **On the section the hand value describes.** The 53.6 MPa is a bending
  stress on the top face of the section through the hole. Probe around the
  edge of the hole on that face and say where the stress is largest.
- **Where the model matches the real part.** The model joins the plate to a
  rigid wall at a perfectly sharp corner, where a real bracket has a weld or
  a radius, and it spreads the load evenly over the end face. The hole is
  modeled as it would be made.
- **Independent of the mesh, if your pair ran the optional refinement (step 10
  here, step 18 in the tutorial).** A number that keeps
  growing as the elements get smaller belongs to the mesh; say which of point 1
  and the plot's largest stress settled.

The points are for the place you choose and the reasons you give.

## Deliverable (required)

Each student hands in their own, due the day of the lab at the time listed
on the [Week 1 page](index.md). There is no
report for Lab 1: reports start with [Lab 2](../week-02/lab-2.md), in the
[lab report format](../../labs/lab-writeup-rubric.md).

- **`labs/lab-01/results-<netid>.md`** in your own course repository (if the
  folder's README says nothing has to go there, this page replaces it),
  committed in the session, with: the stress at point 1 and where you read
  it, the stress at point 2 and the deflection at point 3, each with its
  unit; the largest stress on the plot and where it sits; and your sentences
  on the decision. If you ran step 10, add what point 1 and the largest
  stress read on the refined mesh (optional). End with one line on AI use:
  what you asked an AI tool and what you used, or "None", as the
  [AI-use policy](../../course/ai-use-policy.md) asks of lab work.
- **The Lab 1 submission**, where the course collects assignments (Canvas at
  BYU): the link to your course repository, and the same numbers and
  sentences.

| Scoring (10 points, graded for accuracy) | Points |
|---|---:|
| The link to your course repository, and it opens | 2 |
| `labs/lab-01/results-<netid>.md` committed during the session (the first commit, in step 1, counts) | 2 |
| Points 1, 2 and 3, each with its unit and in the range a correctly set-up model gives: point 2 from 17.5 to 20.0 MPa, point 3 from 0.40 to 0.43 mm, point 1 at the place you chose (1 point each); and the decision: where you read point 1 and where the plot's largest stress sits, with reasons that meet the criteria (3 points) | 6 |

<!-- shigley-links -->
[S19-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/622[data-uuid-320ba27ce8ad4f548ad4022ed77f0b0d]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
