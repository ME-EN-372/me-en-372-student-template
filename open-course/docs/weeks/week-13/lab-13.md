# Lab 13: Buckling of an I-beam, an eigenvalue model against Euler's formula

## Purpose

A slender column does not crush. At a critical load it bends sideways and
keeps bending, at a stress far below yield. In this lab you load a 1 m steel
I-beam end-on in Ansys Workbench, find the loads at which it buckles with both
ends pinned and with one end fixed and the other free, and check them against
Euler's formula. Finite element analysis (FEA) splits the beam into small
elements; an eigenvalue buckling analysis finds the loads at which the
perfectly straight model can take a bent shape, the same idealized question
Euler's formula answers.

**Before the session (required):** watch the
[walkthrough video](https://www.youtube.com/watch?v=b6orsvT_oVQ) (about 8
minutes) and work the hand calculations below. Every click is in the
[step-by-step tutorial](../../lab-13-buckling-fea/index.html); this page says
what to do and why. Lab 13 meets in [Week 14](../week-14/index.md).

**Background (optional):** Shigley covers Euler columns and their end
conditions in [§4-12, p. 218][S4-12], shorter columns, where Euler's formula
no longer applies, in [§4-13, p. 221][S4-13], and columns loaded off their
axis in [§4-14, p. 223][S4-14].

![The I-beam's cross-section, and the first buckled shape for each pair of supports](../../labs/figures/lab13-section-and-supports.png)

*Left: the cross-section, with the web in the yz plane. Right: the first
buckled shape with both ends pinned and with one end fixed and the other free.
Drawn by [make_lab13_figures.py](../../labs/figures/make_lab13_figures.py).*

## Hand calculations (in your report)

The model is the start file
[`lab13-ibeam-straight.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-ibeam-straight.step):
a steel I-beam $l = 1000$ mm long, 20 mm wide and 20 mm deep, with flanges and
web 2 mm thick. Its length runs along $z$; the flanges lie along $x$ and the
web in the $yz$ plane. The material is Ansys's Structural Steel: $E = 200$ GPa,
$\nu = 0.3$ and a yield strength $S_y = 250$ MPa. Symbols follow the
[notation page](../../course/notation.md).

- **H-1.** The area $A$ and the second moments of area $I_x$ and $I_y$ about
  the $x$ and $y$ axes through the centroid, treating the section as three
  rectangles. Then the smaller radius of gyration, $k = \sqrt{I/A}$, and the
  slenderness ratio $l/k$.
- **H-2.** Euler's critical load with both ends pinned,
  $P_{cr} = C \pi^2 E I / l^2$ ([Shigley §4-12, p. 218][S4-12]), where
  $C$ is the end-condition constant (1 for two pinned ends, 1/4 for one fixed
  end and one free end) and $I$ is the second moment of area about the axis
  the section bends about. Work it with the $I$ that governs and say why it
  governs; then with the other $I$, the load at which the beam would first
  bend the other way.
- **H-3.** $P_{cr}$ with one end fixed and the other free, and the ratio
  of that load to the pinned one.
- **H-4.** Show that Euler's formula applies to the governing load with each
  pair of supports: $l/k$ exceeds the transition
  slenderness $(l/k)_1 = \left(2\pi^2 C E / S_y\right)^{1/2}$
  ([§4-12, p. 218][S4-12] and [§4-13, p. 221][S4-13]), which is the same as a
  critical stress $P_{cr}/A$ below $S_y/2$.

## What you do, and why

1. **Import the straight I-beam into a Static Structural system and link an
   Eigenvalue Buckling system to it.** The buckling analysis scales the
   stresses of the static run to find the loads at which the beam can bend
   sideways.
2. **Work in millimeters and mesh with 4 mm elements.** The walls are 2 mm
   thick; whether 4 mm is fine enough is part of the decision below.
3. **Pin both ends with Remote Displacements. At the loaded end, the face at
   $z = 1000$ mm, hold $x$ and $y$ and leave $z$ and all three rotations free;
   at the other end, $z = 0$, hold $x$, $y$, $z$ and the rotation about $z$,
   and leave the other two rotations free.** Both ends rotate like pins, the
   loaded end can move along the beam so the force compresses it, and the beam
   cannot spin about its axis.
4. **Apply a 1 N force on the loaded end face, pushing along the beam ($z$
   component $-1$ N, toward $z = 0$).** The analysis reports load multipliers $\lambda$ of the
   applied force $F$, so $P_{cr} = \lambda F$; with 1 N, each multiplier
   is a load in newtons.
5. **Ask for 20 modes, solve, and look at the load multipliers and the mode
   shapes; capture Figure 1 and the pinned half of Figure 2 now.** The higher
   modes show the beam bending the other way and in more half-waves, which
   checks the section and the supports. Step 6 replaces the pinned results.
6. **Change to one end fixed and the other free: suppress both Remote
   Displacements, add a Fixed Support on the end opposite the force, solve
   again, and capture the other half of Figure 2.** The ratio of the two first
   loads checks the supports without depending on $E$ or $I$.
7. **Make the decision below.** A load read from a model is only as good as
   the mode it came from and the mesh it was solved on.
8. **Save the project and make a Workbench archive (`.wbpz`).** The archive holds the geometry, mesh and results, so the grader
   can open your model.

## The decision you make: which mode is the beam's buckling load, and is the mesh fine enough to trust it?

Each load multiplier is a load at which the perfectly straight model could
buckle. For each pair of supports you choose the one that is this beam's
buckling load and defend it. Use these criteria:

- **The shape.** The mode you report bends the whole beam in the simplest
  shape the supports allow: one half-wave with both ends pinned, a quarter-wave
  with one end fixed and the other free. Say which way it moves, $x$ or $y$,
  and which second moment of area that uses.
- **The supports.** Compare two ratios with your hand values: the fixed-free
  load over the pinned load, and the first pinned mode that moves the other way
  over mode 1. A ratio more than 1 percent from its hand value means the
  section or a support is not what you meant, even when each load looks
  reasonable.
- **Independent of the mesh.** Solve both cases again with another element
  size (2 mm or 8 mm, say) and compare the first loads. If each changes by
  less than 1 percent, the coarser mesh is fine enough, and Table 1 can use the
  4 mm loads; if not, refine again and use the finest.
- **Stated.** Report the mode and how you identified it, both element sizes
  and both loads, and the two ratios.

More than one way of showing it can earn full marks; the points are for the
evidence and the reasons you give.

## Optional: the same beam with a bow

A real column is never perfectly straight. The start file
[`lab13-ibeam-bowed.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-ibeam-bowed.step)
is the same beam with a 2 mm bow at mid-length in the $x$ direction. Loaded in
a Static Structural run with large deflection on, it bends from the first
newton, faster and faster as the load nears the eigenvalue load. The
tutorial's page
[Optional: the beam with a bow](https://me-en-372.github.io/me-en-372-student-template/lab-13-buckling-fea/03-optional-the-beam-with-a-bow.html)
has the clicks. This part is not graded.

## Deliverable (required)

One report per pair, in the course's [lab report format](../../labs/lab-writeup-rubric.md),
as a PDF. Each partner uploads it with their own Workbench archive to the
`labs/lab-13/` folder of their course repository and submits the link to that
folder. If you started from the student template, its `labs/lab-13/README.md` asks for the screenshots the Fall 2026 class handed in; this report replaces them. The report is due in the week after the lab; the day and time are
listed on the [Week 15 page](../week-15/index.md). It contains:

- **Hand calculations:** H-1 to H-4 typed as equations, with units.
- **Table 1:** the hand load, the model's load and the percent difference (as
  the lab report format defines it) for pinned mode 1, the first pinned mode
  that moves the other way, and fixed-free mode 1; and the fixed-free to
  pinned ratio, by hand and from the model.
- **The decision:** the mode and how you identified it, the two meshes and
  their loads, and the two ratios.
- **Figure 1:** pinned mode 1, with its load multiplier and the legend
  readable, and under it a short explanation: why the beam bends that way and
  not the other, and why a steel beam buckles at a stress far below its yield
  strength.
- **Figure 2:** the load multipliers for both pairs of supports.
- **Conclusion:** what the agreement with Euler's formula shows, and what it
  does not.
- **AI use:** the one line the
  [lab report format](../../labs/lab-writeup-rubric.md#what-a-report-contains)
  asks for.

| Scoring (10 points, graded for accuracy) | Points |
|---|---:|
| H-1 to H-4 worked with units, and Table 1 within 2 percent of the hand values with the percent differences right | 3 |
| The decision: the mode identified by its shape, a second mesh, and the two ratios, with a stated reason | 3 |
| Figures 1 and 2 readable, and a correct explanation (the smaller second moment of area governs; the buckling load depends on stiffness, not strength) | 3 |
| Conclusion | 1 |

<!-- shigley-links -->
[S4-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4
[S4-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4
[S4-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4
