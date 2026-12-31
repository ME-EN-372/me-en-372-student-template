# Homework 12: columns and buckling

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 36 to
38: the Euler load and end conditions, intermediate columns and eccentric
loads, and column design.

**What every problem must show (required).** A sketch of the column with its
end conditions and load; the governing equations written in symbols before
numbers go in; the answer boxed, with units; a one-line sanity check; and a
last line saying what you asked an AI tool and what you used from its answer,
or "None." ([AI-use policy](../../course/ai-use-policy.md)). **Problem 4 must
be worked in the full structured format:** Given, Find, Sketch, Assumptions,
Equations, Solve, Sanity check.

Every equation you need is in Shigley [§4-12 to §4-14, pp. 218 to 226][S4-12]
and in the lecture pages ([L36](l36-euler-columns.md),
[L37](l37-intermediate-columns.md), [L38](l38-buckling-design.md)). The
[notation page](../../course/notation.md) lists the course's symbols; this set
uses Shigley's column symbols, defined in L36: $C$ the end-condition constant
and $k$ the radius of gyration. The [homework grading
rubric](../../assessments/rubrics/homework-grading-rubric.md) says how a key's
checklist is scored; corrections to graded work are each instructor's policy,
as the [syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: What will the scale read when the pipe bows? (20 points, about 10 minutes)

A length of 3/4 in Schedule 40 PVC pipe is pushed end to end through a
luggage scale until it bows. The pipe is 1.2 m
long, and its ends sit in shallow cups that let them turn but not slide, so
treat both ends as pinned. Its section has
$I = 1.55 \times 10^4\ \text{mm}^4$ and $A = 215\ \text{mm}^2$. For rigid
PVC take $E = 3.0$ GPa and a compressive strength of 50 MPa. The pipe is
straight and pushed along its axis.

![The PVC pipe drawn as a pinned-pinned column 1.2 m long, pushed at both ends by the load P that the luggage scale reads, and its section: 26.7 mm outside diameter, I = 1.55 times 10 to the fourth mm to the fourth, A = 215 mm squared, E = 3.0 GPa](figures/hw12-p1-pvc-pipe.png)

*The pipe and its section. Drawn by
[make_hw12_figures.py](figures/make_hw12_figures.py).*

What will the luggage scale read, in kilograms, when the pipe bows? Does the
pipe fail by buckling or by crushing, and how do you know?

## Problem 2: Rate a cat-tree pole (25 points, about 15 minutes)

A floor-to-ceiling cat tree stands on one aluminum 6061-T6 tube jacked
between the floor and the ceiling: length 2.4 m, outside diameter 25 mm, wall
thickness 1.5 mm. Take $E = 71.7$ GPa (Shigley Table A-5, Appendix A) and
$S_y = 276$ MPa (the Aluminum Association's typical value for 6061-T6). A
spring in the foot presses the tube against the ceiling with 300 N, and a cat
landing on the top platform adds up to 150 N, so the tube carries up to
450 N of compression along its axis. Flat rubber pads at both ends grip the
floor and the ceiling.

![Floor-to-ceiling cat-tree pole 2.4 m long between a ceiling and a floor, with a rubber pad at the top and a spring-loaded foot with a rubber pad at the bottom; the axial load P, up to 450 N, pushes on both ends; the section is a 25 mm aluminum 6061-T6 tube with a 1.5 mm wall](figures/hw12-p2-cat-pole.png)

*The pole and its section. Drawn by
[make_hw12_figures.py](figures/make_hw12_figures.py).*

The maker has to state a factor of safety against buckling at 450 N. Choose
the end-condition constant you would rate the pole with, say why, and give
that factor of safety.

## Problem 3: Is the jack post's rating safe? (25 points, about 15 minutes)

An adjustable steel jack post props up a sagging basement beam. It is a steel
tube, outside diameter 76 mm, wall 3 mm, 2.4 m long between its plates, of
AISI 1018 hot-rolled steel, $S_y = 220$ MPa
([Shigley Table A-20, p. 1074][TA-20]) and $E = 207$ GPa. Its plates sit on
the slab and under the beam without being fastened, so treat both ends as
pinned. The maker rates the post at 30 kN. In this basement the beam bears on
the top plate 15 mm off the post's axis, and the base plate sits under the
same line, so the load acts parallel to the axis and 15 mm from it at both
ends.

![Basement jack post 2.4 m long between the slab and a sagging beam, pinned at both ends, with the beam load P and the slab's reaction P both acting on a line 15 mm off the post axis, drawn larger than scale; the section is a 76 mm AISI 1018 hot-rolled tube with a 3 mm wall](figures/hw12-p3-jack-post.png)

*The post, its load line and its section. Drawn by
[make_hw12_figures.py](figures/make_hw12_figures.py).*

Is the 30 kN rating safe for this post, first with the load on the axis and
then with the 15 mm offset? Give a factor of safety for each case and say what
the offset does to the post's margin.

## Problem 4: Choose a workbench leg (30 points, about 20 minutes)

A folding workbench needs a replacement rear leg, a solid round rod of AISI
1018 hot-rolled steel ($E = 207$ GPa, $S_y = 220$ MPa,
[Shigley Table A-20, p. 1074][TA-20]), 700 mm long between its fold-out
pivots, which act as pins at both ends. The worst-case load on the leg, the
full rated load placed unevenly with someone sitting on the corner, is 4.0 kN
of compression along its axis. The design factor against buckling is 3. Round
bar is stocked in diameters of 12, 14, 15, 16, 18 and 20 mm.

![The workbench leg drawn as a pinned-pinned solid round column 700 mm long carrying P = 4.0 kN with a design factor of 3, and its solid AISI 1018 hot-rolled section with the diameter d unknown](figures/hw12-p4-bench-leg.png)

*The leg and its section. Drawn by
[make_hw12_figures.py](figures/make_hw12_figures.py).*

Which stocked diameter should you buy? Work this problem in the full
structured format.

## Optional practice in Shigley

The worked examples in Shigley [§4-12, p. 218][S4-12] (long columns),
[§4-13, p. 221][S4-13] (intermediate columns) and [§4-14, p. 223][S4-14]
(eccentric loads) have answers to check against (optional).

<!-- shigley-links -->
[S4-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4
[S4-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4
[S4-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
