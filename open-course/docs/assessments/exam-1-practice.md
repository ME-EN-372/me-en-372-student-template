# Exam 1 practice exam

Optional practice in the format of Exam 1 (the [exams page](index.md) has the
format and the coverage); nothing is turned in. Part A has six
multiple-choice questions and Part B five problems. On the exam you answer
every Part A question and work two Part B problems of your choice in the
50-minute class period; the other three are the take-home part. Each
question and problem carries a time estimate: Part A and any two problems
add up to 30 to 36 minutes. The [key](exam-1-practice-key.md) works every answer
in numbered lines.

You may use what the exam allows: a calculator, one page of your own notes,
and the [equation sheet](equation-sheet.md). Symbols and sign conventions
are those of the [notation page](../course/notation.md). Every value a
problem needs is given in it.

## Part A: multiple choice (about 12 minutes)

Choose one answer for each question.

**A1** (about 2 minutes). A simply supported shaft of length $l$ carries a
single clockwise couple $C_0$ at midspan and nothing else. Its shear diagram
is:

- (a) zero everywhere
- (b) zero except for a jump of $C_0$ at midspan
- (c) a straight line from zero at one support to $C_0/l$ at the other
- (d) constant over the whole span, with magnitude $C_0/l$

*Taught in L3 ([Week 2](../weeks/week-02/l3-internal-loads.md)); practiced
in Homework 1 and Homework 2.*

**A2** (about 2 minutes). A solid rectangular bar, 20 mm by 60 mm, is bent
about a horizontal axis by a moment $M$. It is first set with the 20 mm side
vertical, then turned so the 60 mm side is vertical, with the same $M$. The
largest bending stress in the second position is:

- (a) one twenty-seventh of the first
- (b) one ninth of the first
- (c) one third of the first
- (d) the same as in the first

*Taught in L5 ([Week 3](../weeks/week-03/index.md)); practiced in
Homework 3.*

**A3** (about 3 minutes). A solid rectangular cantilever of depth $h$ and
length $l$ carries a force $F$ at its free end. At what length is the
largest transverse shear stress at the wall equal to 10 percent of the
largest bending stress there?

- (a) $l = 0.4h$
- (b) $l = 2.5h$
- (c) $l = 10h$
- (d) $l = 25h$

*Taught in L5 and L6 ([Week 3](../weeks/week-03/index.md)) and Lab 3.*

**A4** (about 2 minutes). On Mohr's circle, drawn with the convention of
Shigley [§3-6, p. 102][S3-6] (shear that turns an element clockwise is
plotted above the axis), the point for the $x$ face lies $60°$ clockwise
around the circle from the point for the larger in-plane principal stress,
$\sigma_A$. To line the element up with the $\sigma_A$ direction, you turn
it from the $x$ axis:

- (a) $30°$ counterclockwise
- (b) $30°$ clockwise
- (c) $60°$ counterclockwise
- (d) $120°$ clockwise

*Taught in L2 ([Week 1](../weeks/week-01/index.md)); practiced in
Homework 1 and Homework 2.*

**A5** (about 2 minutes). A solid round cantilever with a force at its free
end is replaced by one twice as long and twice the diameter, made of the
same material and carrying the same force. The tip deflection:

- (a) is divided by 8
- (b) halves
- (c) stays the same
- (d) doubles

*Taught in L11 ([Week 5](../weeks/week-05/index.md)); practiced in
Homework 4.*

**A6** (about 1 minute). A beam rests on a pin at $x = 0$ and a roller at
$x = a$, and overhangs to a free end at $x = l$, with $l > a$. You
integrate $EI\,d^2y/dx^2 = M(x)$ twice over the span between the supports,
$0 \le x \le a$. Which two conditions fix its two constants of integration?

- (a) $y(0) = 0$ and $y(l) = 0$
- (b) $y(0) = 0$ and $dy/dx = 0$ at $x = 0$
- (c) $y(a) = 0$ and $dy/dx = 0$ at $x = a$
- (d) $y(0) = 0$ and $y(a) = 0$

*Taught in L11 ([Week 5](../weeks/week-05/index.md)); practiced in
Homework 4.*

## Part B: problems (9 to 12 minutes each)

Work each problem in the course format: a sketch or free-body diagram,
your assumptions, the equations in symbols before numbers, the result with
units, and a one-line sanity check.

### B1. Where is the roof rail most heavily loaded? (about 12 minutes)

An aluminum rail that carries solar panels is 2.0 m long. It is bolted to a
roof hook at its left end A, which acts as a pin, and rests on a second hook
B, 1.5 m from A, which acts as a roller. The last 0.5 m, from B to the free
end C, overhangs. Panels and snow load the whole rail uniformly with
$q = -0.9$ kN/m (downward). Neglect the rail's own weight. The rail has the
same cross section along its length, symmetric about the axis it bends
about.

![Rail 2.0 m long on a pin at A and a roller at B 1.5 m from A, overhanging 0.5 m to the free end C, with a uniform downward load of 0.9 kN/m along its whole length](figures/e1-b1-roof-rail.png)

*The rail and its loading. Drawn by
[make_exam_figures.py](figures/make_exam_figures.py).*

Draw the shear and moment diagrams. Where is the critical section for bending,
what bending moment does it carry, and is the top or the bottom of the rail in
tension at hook B?

*Taught in L3 ([Week 2](../weeks/week-02/l3-internal-loads.md)); practiced
in Homework 1 and Homework 2.*

### B2. What stresses act on the weld line? (about 12 minutes)

A finite element model of a steel press frame gives the plane stress state
at a point on a butt weld: $\sigma_x = 70$ MPa, $\sigma_y = -10$ MPa and
$\tau_{xy} = -30$ MPa, with the signs of the
[notation page](../course/notation.md). The weld line runs at $30°$
counterclockwise from the $x$ axis.

![Square stress element with 70 MPa tension on the x faces, 10 MPa compression on the y faces, shear of 30 MPa acting down on the right face, and a weld line crossing the element at 30 degrees counterclockwise from the x axis](figures/e1-b2-weld-element.png)

*The stress element and the weld line. Drawn by
[make_exam_figures.py](figures/make_exam_figures.py).*

Find the normal stress that pulls the weld open (perpendicular to the weld
line) and the shear stress along the weld line. Then find the principal
stresses at the point, the angle from $x$ to the larger one, and the
largest in-plane shear stress.

*Taught in L2 ([Week 1](../weeks/week-01/index.md)); practiced in
Homework 1 and Homework 2.*

### B3. Does shear matter in the robot arm? (about 12 minutes)

The arm of a pick-and-place robot is an aluminum rectangular tube, 60 mm deep
and 40 mm wide outside, with 3 mm walls, so the inside is 54 mm by 34 mm. It
sticks out 750 mm from its base and carries a 300 N gripper and part at its
tip. Treat the arm as a cantilever fixed at the base, and neglect its own
weight. The aluminum stays elastic.

![Cantilever 750 mm long fixed at its base with a 300 N downward force at the tip, and the rectangular tube cross section, 40 mm wide and 60 mm deep with 3 mm walls](figures/e1-b3-robot-arm.png)

*The arm and its cross section. Drawn by
[make_exam_figures.py](figures/make_exam_figures.py).*

Find the largest bending stress and the largest transverse shear stress at
the base, and where on the cross section each acts. Is it reasonable to
leave the transverse shear out of a strength check of this arm?

*Taught in L5 and L6 ([Week 3](../weeks/week-03/index.md)) and Lab 3;
practiced in Homework 3.*

### B4. Is the camera slider stiff enough? (about 9 minutes)

A camera slider is an aluminum rail 1.2 m long, resting on a stand at each
end; treat it as simply supported. The rail weighs 20 N/m, so
$q = -20$ N/m, and the camera on its carriage, 50 N, sits at midspan. For the
rail, $E = 70$ GPa and $I = 3.0 \times 10^4\ \text{mm}^4$, and it stays
elastic. For a smooth shot, the midspan must sag no more than 1.0 mm.

![Simply supported rail 1.2 m long with a uniform downward load from its own weight of 20 N/m and a 50 N downward force at midspan, 600 mm from each support](figures/e1-b4-camera-slider.png)

*The slider rail and its loading. Drawn by
[make_exam_figures.py](figures/make_exam_figures.py).*

Is the rail stiff enough? If not, what is the smallest second moment of
area that meets the limit, with the same weight and camera?

*Taught in L11 and L12 ([Week 5](../weeks/week-05/index.md)); practiced in
Homework 4.*

### B5. How hard is the boat's propeller shaft working? (about 9 minutes)

The propeller shaft of a small boat is a steel tube, outside diameter
$d_o = 30$ mm and inside diameter $d_i = 24$ mm, 1.5 m long between the
gearbox coupling and the propeller. At full power it carries a steady
torque of 250 N m. For the steel, $G = 79$ GPa and the shear yield strength
is $S_{sy} = 200$ MPa. Leave out the thrust and any bending.

![Tube 1.5 m long with equal and opposite 250 N m torques at its two ends, drawn as double-headed vectors, and its cross section with outside diameter 30 mm and inside diameter 24 mm](figures/e1-b5-hollow-shaft.png)

*The shaft, its torques and its cross section. Drawn by
[make_exam_figures.py](figures/make_exam_figures.py).*

Find the largest shear stress, the shear stress at the inside surface, the
factor of safety against yielding, and the angle by which the propeller end
twists relative to the coupling end, in degrees.

*Taught in L2 ([Week 1](../weeks/week-01/index.md)) and Lab 2
([Week 2](../weeks/week-02/lab-2.md)); practiced in Homework 1 and Homework 2.*

<!-- shigley-links -->
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
