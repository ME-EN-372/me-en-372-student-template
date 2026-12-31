# Homework 5: indeterminate members, combined loading and von Mises stress

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 14 to
16: the stress state where a shaft bends and twists, members held by more
supports than statics needs, and the von Mises stress against yield.

**What every problem must show (required).** A sketch, with a free-body diagram
wherever there is a body to cut free; the governing equations written in
symbols before numbers go in; the answer boxed, with units; a one-line sanity check; and a last line
saying what you asked an AI tool and what you used from its answer, or
"None." ([AI-use policy](../../course/ai-use-policy.md)). **Problem 4 must be worked in the full structured format:**
Given, Find, Sketch, Assumptions, Equations, Solve, Sanity check.

Find every indeterminate reaction from a compatibility condition, as in
[L15](l15-indeterminate.md). You may check it against the fixed-support cases
of Shigley [Table A-9, p. 1047][TA-9], and use that table's determinate cases
anywhere. Neglect stress concentrations throughout. The
[notation page](../../course/notation.md) lists the symbols. The [homework grading
rubric](../../assessments/rubrics/homework-grading-rubric.md) says how a key's
checklist is scored; corrections to graded work are each instructor's policy,
as the [syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: How does a post fixed at both ends share a load? (20 points, about 12 minutes)

A steel tube post, 50 mm outside diameter with a 4 mm wall, stands 2.4 m tall
between a concrete floor and a steel ceiling beam. It is welded to a base plate
at the bottom and to the beam at the top, so neither end can move. A hoist
bracket clamped to the post 0.8 m below the ceiling carries 12 kN downward.
Take $E = 207$ GPa; the floor and the beam do not deflect, and the load is
far too small to buckle the post. Treat the 12 kN as acting along the post's
axis.

![A vertical tube post fixed at the floor and at a ceiling beam, 2.4 m tall, with a collar 0.8 m below the ceiling carrying 12 kN downward](figures/hw5-p1-column.png)

*The post and the hoist bracket. Drawn by
[make_hw5_figures.py](figures/make_hw5_figures.py).*

Find the axial stress in the post above and below the bracket, and say which
part is in tension.

## Problem 2: Is the fan shaft safe against yielding? (25 points, about 15 minutes)

A ventilation fan is driven by a V-belt. Its solid steel shaft, 30 mm in
diameter, runs in bearings A and B, 400 mm apart, which act as simple
supports. The belt pulley is at midspan, and the two belt tensions add to a
net pull of 2.0 kN perpendicular to the shaft. The fan is mounted on the end
of the shaft beyond bearing B and takes a steady torque of 80 N m from it.
Neglect the weights of the pulley and the fan, and check the shaft against
yielding as if the loads were steady (the rotating shaft's fatigue check comes
in Week 8). The shaft steel has $S_y = 370$ MPa (supplied value).

![A shaft in bearings A and B 400 mm apart, with a pulley at midspan pulled down by 2.0 kN and a fan on the end beyond bearing B; 80 N m enters at the pulley and leaves at the fan](figures/hw5-p2-fan-shaft.png)

*The fan shaft. Drawn by [make_hw5_figures.py](figures/make_hw5_figures.py).*

Find the factor of safety against yielding at the shaft's critical section,
and say where that section is.

## Problem 3: What does a middle bracket do for a closet rod? (25 points, about 15 minutes)

A closet rod is a steel tube, 25 mm outside diameter with a 1.5 mm wall, 1.2 m
long between brackets on the two side walls; treat these end brackets as
simple supports. Hanging clothes load it with $q = -0.1$ N/mm along its whole
length. A third bracket is screwed to the back wall at midspan, holding the
rod up at the height of the end brackets. Take
$E = 207$ GPa.

![A tube 1.2 m long between two end brackets, with a middle bracket added at midspan and a uniform load from hanging clothes](figures/hw5-p3-closet-rod.png)

*The closet rod with its middle bracket. Drawn by
[make_hw5_figures.py](figures/make_hw5_figures.py).*

Find the force the middle bracket carries, and the factor by which it reduces
the largest bending stress in the rod.

## Problem 4: Does the treehouse joist need its post? (30 points, about 20 minutes)

A treehouse floor joist is a Douglas-fir board, 38 mm wide and 140 mm deep,
set on edge. It spans 1.6 m: one end is bolted between steel plates fixed to
the trunk, so treat it as built in, and the other end rests on a post, a
simple support that does not settle. The floor and the people on it load the joist with
$q = -1.5$ N/mm along its length. Take $E = 11$ GPa and an allowable bending
stress of 12 MPa for this grade (supplied values). Without the post, the joist
would be a cantilever from the trunk.

![A wood joist 1.6 m long built in at the left and resting on a post at the right, under a uniform downward load, with its 38 mm by 140 mm section on edge](figures/hw5-p4-joist.png)

*The joist, its supports and its section. Drawn by
[make_hw5_figures.py](figures/make_hw5_figures.py).*

Is the joist within its allowable bending stress with the post, and would it
be without the post? Work this problem in the full structured format.

<!-- shigley-links -->
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
