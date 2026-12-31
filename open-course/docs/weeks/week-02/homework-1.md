# Homework 1: axial and torsional stress, stress at a point, and internal loads

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 1 to 3:
factors of safety, axial and torsional stress, stress transformation and
Mohr's circle, and shear and moment diagrams.

**What every problem must show (required).** A sketch, with a free-body diagram
wherever there is a body to cut free; the governing equations written in
symbols before numbers go in; the answer boxed, with units; a one-line sanity
check; and a last line saying what you asked an AI tool and what you used from
its answer, or "None." ([AI-use policy](../../course/ai-use-policy.md)).
**Problem 4 must be worked in the full structured format:** Given, Find,
Sketch, Assumptions, Equations, Solve, Sanity check.

Every equation you need is in Shigley Chapters 1 and 3; the [notation
page](../../course/notation.md) lists the symbols and sign conventions. The
[homework grading rubric](../../assessments/rubrics/homework-grading-rubric.md)
says how a key's checklist is scored; corrections to graded work are each
instructor's policy, as the
[syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: Is the hoist rod strong enough? (20 points, about 10 minutes)

A vertical tie rod on an engine hoist is a solid round bar of AISI 1018
hot-rolled steel, 10 mm in diameter, with a yield strength $S_y = 220$ MPa
([Shigley Table A-20, p. 1074][TA-20]). At the hoist's rated load the rod
carries 6.0 kN of static tension. The shop requires a factor of safety of at
least 2.5 against yielding for lifting equipment
([§1-11, p. 15][S1-11]).

![A tie rod hanging from a fixed hoist boom with a 6.0 kN downward force at its free end, and its solid circular cross section 10 mm in diameter](figures/hw1-p1-tie-rod.png)

*The tie rod and its cross section. Drawn by
[make_hw1_figures.py](figures/make_hw1_figures.py).*

Is the rod acceptable, and what is the largest static load it can carry while
keeping a factor of safety of 2.5? Then name one thing about the rod's service
that your factor of safety does not account for, and what you would measure to
cover it.

## Problem 2: Bicycle spindle in torsion (25 points, about 12 minutes)

During a hard pedal stroke a rider pushes straight down with 600 N on the left
pedal while the cranks are horizontal. Each crank is 170 mm long from the
spindle axis to the pedal axle. The spindle is a solid steel shaft 20 mm in
diameter, and the torque from the left crank reaches the chainring on the
right through the spindle. Treat the spindle as being in pure torsion (leave
out the bending that the pedal force also causes); the steel stays elastic.

![CAD model of a bicycle bottom bracket: a 20 mm spindle with a crank on each end, the chainring on the right, a 600 N downward force on the left pedal, and the 170 mm crank length dimensioned](figures/hw1-p2-crank.png)

*Bottom bracket, cranks horizontal. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw1-p2-crank.step)).*

Find the largest normal stress and the largest shear stress at the spindle
surface, and the planes they act on. If the spindle were made of a brittle
material, along what direction on its surface would a crack run?

## Problem 3: Where would a cast iron bracket crack? (25 points, about 15 minutes)

A strain-gauge rosette on the surface of a gray cast iron bracket gives, after
conversion to stress, $\sigma_x = 80$ MPa, $\sigma_y = -40$ MPa and
$\tau_{xy} = +30$ MPa, with $x$ horizontal and $y$ vertical on the surface and
the signs as defined on the [notation page](../../course/notation.md). Gray
cast iron is brittle: it cracks perpendicular to the largest tensile stress.

Find the largest tensile stress at the gauge, and the angle from the $x$ axis
of the line along which a crack would run on the surface. Sketch the element
turned to the orientation that carries that stress.

## Problem 4: Where would the diving board break? (30 points, about 20 minutes)

A diving board is held by a pin at the rear anchor A and rests on a roller, the
fulcrum, at B, 1.2 m in front of A. The tip C is 1.8 m beyond B. A 700 N
swimmer stands at the tip. Neglect the board's own weight. The board has the
same cross section along its length.

![Diving board with a pin support at A, a roller support (the fulcrum) at B 1.2 m from A, and the free tip C 1.8 m beyond B, with a 700 N downward force at C](figures/hw1-p4-diving-board.png)

*The diving board. Drawn by [make_hw1_figures.py](figures/make_hw1_figures.py).*

If the board were overloaded, at which section would it break first? What
bending moment does that section carry, and is the top or the bottom face of
the board in tension there? Work this problem in the full structured format.

## Optional practice in Shigley

Worked examples with answers, for practice before you start (optional):
[Example 3-1, p. 93][X3-1] (free-body diagrams and reactions),
[Example 3-2, p. 97][X3-2] (shear and moment diagrams), and Section 3-12
([§3-12, p. 126][S3-12]) on torsion.

<!-- shigley-links -->
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
[X3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4/2[data-uuid-b0635ca69905464b94788dd809d7cc5d]/20[data-uuid-57f45d621e40499f94820d799839f12e]/2[data-uuid-7a9429a002504dea83e7d9395313c28a]/1:9[e%203%2C%E2%80%931]
[X3-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/46[data-uuid-c2c7dcb178d948c28daa76bfde39f5e9]/2[data-uuid-a90079570a30405e822dd271e8097db0]/1:9[e%203%2C%E2%80%932]
