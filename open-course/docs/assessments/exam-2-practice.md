# Exam 2 practice exam

Optional practice in the format of Exam 2 (the [exams page](index.md) has the
format and the coverage); nothing is turned in. Part A has eight
multiple-choice questions and Part B six problems, and on the exam you
answer all of them. Each question and problem carries a time estimate;
together they add up to 118 minutes of the 3 hours. The
[key](exam-2-practice-key.md) works every answer in numbered lines.

You may use what the [exams page](index.md) allows, including the
[equation sheet](equation-sheet.md). Symbols and sign conventions
are those of the [notation page](../course/notation.md). Every value a
problem needs is given in it, including the ones you would otherwise read
from a chart or a table.

## Part A: multiple choice (about 14 minutes)

Choose one answer for each question.

**A1** (about 2 minutes). A solid round shaft of a ductile steel carries
pure torsion. Its factor of safety against yielding by distortion energy,
divided by its factor of safety by the maximum-shear-stress theory, is:

- (a) 0.58
- (b) 0.87
- (c) 1.00
- (d) 1.15

*Taught in L17 ([Week 7](../weeks/week-07/index.md)); practiced in
Homework 6.*

**A2** (about 3 minutes). At the critical point of a gray cast-iron part,
the in-plane principal stresses are $\sigma_A = 60$ MPa and
$\sigma_B = -120$ MPa, and the third principal stress is zero. With
$S_{ut} = 200$ MPa and $S_{uc} = 750$ MPa, the factor of safety by the
Coulomb-Mohr theory for brittle materials is:

- (a) 1.11
- (b) 2.17
- (c) 3.33
- (d) 7.14

*Taught in L18 ([Week 7](../weeks/week-07/index.md)); practiced in
Homework 6.*

**A3** (about 2 minutes). At its critical point a part has an alternating
stress $\sigma_a = 50$ MPa and a midrange stress $\sigma_m = 50$ MPa, with
$S_e = 200$ MPa and $S_{ut} = 600$ MPa. Its fatigue factor of safety by the
modified Goodman line is:

- (a) 3.0
- (b) 4.0
- (c) 6.0
- (d) 12.0

*Taught in L22 ([Week 8](../weeks/week-08/index.md)); practiced in
Homework 7 and Homework 8.*

**A4** (about 1 minute). Which one change raises the endurance limit $S_e$
of a steel shaft, with everything else the same?

- (a) a larger diameter
- (b) a reliability of 99 percent instead of 50 percent
- (c) running at 450 °C instead of room temperature
- (d) a ground surface instead of a machined one

*Taught in L21 ([Week 8](../weeks/week-08/index.md)); practiced in
Homework 7.*

**A5** (about 2 minutes). A steel part runs $2 \times 10^4$ cycles at an
amplitude whose life is $10^5$ cycles, then $10^5$ cycles at an amplitude
whose life is $5 \times 10^5$ cycles. By Miner's rule, how many more cycles
can it run at the first amplitude?

- (a) $2 \times 10^4$
- (b) $4 \times 10^4$
- (c) $6 \times 10^4$
- (d) $8 \times 10^4$

*Taught in L25 ([Week 9](../weeks/week-09/index.md)); practiced in
Homework 8.*

**A6** (about 2 minutes). A closed-end thin-walled cylinder, inside
diameter 400 mm and wall 5 mm, holds a pressure of 2 MPa. At its outside
surface, the largest shear stress on any plane is:

- (a) 20 MPa
- (b) 40 MPa
- (c) 60 MPa
- (d) 80 MPa

*Taught in L10 ([Week 4](../weeks/week-04/index.md)) and L27
([Week 10](../weeks/week-10/index.md)); practiced in Homework 9.*

**A7** (about 1 minute). In a curved beam in bending, compared with a
straight beam of the same cross section, the neutral axis:

- (a) shifts from the centroid toward the center of curvature
- (b) passes through the centroid
- (c) shifts from the centroid away from the center of curvature
- (d) lies at the outer fiber

*Taught in L30 ([Week 11](../weeks/week-11/index.md)); practiced in
Homework 10.*

**A8** (about 1 minute). A steel hub is pressed onto a solid steel shaft.
If the radial interference is doubled and both parts stay elastic, the
torque the fit can carry:

- (a) stays the same
- (b) grows by a factor of $\sqrt{2}$
- (c) doubles
- (d) quadruples

*Taught in L29 ([Week 11](../weeks/week-11/index.md)) and
[Lab 11](../weeks/week-11/lab-11.md); practiced in Homework 10.*

## Part B: problems (about 104 minutes)

Work each problem in the course format: a sketch or free-body diagram,
your assumptions, the equations in symbols before numbers, the result with
units, and a one-line sanity check.

### B1. Will the solar-panel post yield in a gust? (about 20 minutes)

A solid steel post, 60 mm in diameter, holds an upright solar panel to one
side on a short arm at its top. The post is welded to a base plate; treat
the post as fixed at its base. The panel's center of pressure is 2.0 m
above the base and 0.6 m to the side of the post's axis. In a design gust
the wind pushes on the panel with a resultant force of 1.5 kN, horizontal
and perpendicular to the face of the panel. For the steel, $S_y = 250$ MPa.
Leave out the weights of the panel and the post.

![Two views of the post and the solar panel. Front view: a vertical post fixed at its base, with the center of the panel 2.0 m above the base and 0.6 m to the side of the post's axis, and the 1.5 kN wind force pointing into the page at that center. Top view, with the front at the bottom: the post's 60 mm circular section, the arm and the panel 0.6 m to the side, and the 1.5 kN force pushing on the front of the panel, away from the viewer of the front view](figures/e2-b1-panel-post.png)

*The post, the panel and the wind force in two views. Drawn by
[make_exam_figures.py](figures/make_exam_figures.py).*

Find the critical point at the base of the post and the stresses on it.
Find the three principal stresses, the largest shear stress, and the
factor of safety against yielding by the maximum-shear-stress theory and by
distortion energy. What post diameter would raise the distortion-energy
factor of safety to 2.5?

*Taught in L8 to L10 ([Week 4](../weeks/week-04/index.md)), L16
([Week 6](../weeks/week-06/index.md)) and L17
([Week 7](../weeks/week-07/index.md)); practiced in Homework 3, Homework 5
and Homework 6.*

### B2. Will the cast-iron shaft break when the mill jams? (about 16 minutes)

The input shaft of a hand-cranked grain mill is gray cast iron. When the
mill jams, the operator leans on the crank once; at the shoulder fillet
nearest the crank, where the shaft is 25 mm in diameter, it carries a
bending moment of 120 N m and a torque of 80 N m. The fillet's
stress-concentration factors are $K_t = 1.8$ in bending and $K_{ts} = 1.5$
in torsion; apply both. For the iron, $S_{ut} = 210$ MPa and
$S_{uc} = 750$ MPa. Leave out transverse shear.

![Side view of a stepped round shaft with a fillet at the shoulder, the smaller diameter 25 mm, a bending moment of 120 N m drawn as a curved arrow at the fillet section, and a torque of 80 N m drawn as a double-headed vector along the axis at the crank end, on the left](figures/e2-b2-mill-shaft.png)

*The shaft at the fillet: the moment drawn as a curved arrow and the torque
as a double-headed vector. Drawn by
[make_exam_figures.py](figures/make_exam_figures.py).*

Find the stresses at the fillet on the tension side and on the compression
side of the bending. Find the factor of safety against fracture at each of
those two points by the modified Mohr theory, and at the critical one by
Coulomb-Mohr as well. Would you apply $K_t$ if the shaft were a ductile
steel carrying the same single load? Say why in one sentence.

*Taught in L7 ([Week 3](../weeks/week-03/index.md)) and L18 and L19
([Week 7](../weeks/week-07/index.md)); practiced in Homework 3 and
Homework 6.*

### B3. Is the winch's pinion shaft safe in fatigue? (about 22 minutes)

The pinion shaft of a winch gearbox rotates while it carries a steady
torque of 60 N m. At the shoulder next to its bearing, the gear force,
fixed in direction, puts a bending moment of 120 N m on it. There the shaft
steps from 28 mm to 34 mm in diameter with a 1.4 mm fillet, for which
$K_t = 1.9$, $K_{ts} = 1.5$, $q = 0.82$ and $q_s = 0.86$. The steel has
$S_{ut} = 760$ MPa and $S_y = 630$ MPa. The surface is machined:
$k_a = a S_{ut}^{\,b}$ with $a = 3.04$ and $b = -0.217$ for $S_{ut}$ in MPa.
Take the size factor at the 28 mm diameter, and the load, temperature and
reliability factors as 1.

![Side view of a rotating stepped shaft, 28 mm stepping up to 34 mm at a shoulder with a 1.4 mm fillet, a bending moment of 120 N m drawn as a curved arrow at the shoulder, a steady torque of 60 N m drawn as a double-headed vector along the axis at the left end, and an arrow showing the rotation](figures/e2-b3-pinion-shaft.png)

*The shaft at the shoulder. Drawn by
[make_exam_figures.py](figures/make_exam_figures.py).*

Find $K_f$, $K_{fs}$ and the endurance limit $S_e$ of the shaft. Find the
von Mises alternating and midrange stresses at the shoulder, the fatigue
factor of safety by the modified Goodman line, and the factor of safety
against yielding on the first cycle from the von Mises stress at the peak of
the cycle.

*Taught in L20 to L22 ([Week 8](../weeks/week-08/index.md)), L23 and L24
([Week 9](../weeks/week-09/index.md)) and
[Lab 8](../weeks/week-08/lab-8.md); practiced in Homework 7 and
Homework 8.*

### B4. How many weeks will the crusher shaft last? (about 14 minutes)

A rotating steel shaft in a small rock crusher is loaded in fully reversed
bending. The fully corrected stress amplitudes at its critical shoulder,
with $K_f$ already applied, in a typical week are:

| Load | Amplitude $\sigma_a$ (MPa) | Cycles per week |
|---|---|---|
| Normal crushing | 200 | $7.0 \times 10^5$ |
| Heavy feed | 300 | $6.0 \times 10^3$ |
| Jam | 400 | 150 |

For the shaft, $S_{ut} = 720$ MPa, the corrected endurance limit is
$S_e = 240$ MPa, and the fraction of $S_{ut}$ reached at $10^3$ cycles is
$f = 0.85$.

Find the constants $a$ and $b$ of the S-N line, the life at each amplitude,
the damage per week by Miner's rule, and the expected life in weeks. Which
load uses up the most life?

*Taught in L20 ([Week 8](../weeks/week-08/index.md)) and L25
([Week 9](../weeks/week-09/index.md)); practiced in Homework 7 and
Homework 8.*

### B5. Will the shrink fit hold the flywheel? (about 18 minutes)

The steel flywheel of a log splitter's engine has a hub 100 mm in outside
diameter and 45 mm long, shrunk onto a solid steel shaft of 40 mm nominal
diameter with a diametral interference of 0.030 mm. For both parts,
$E = 207$ GPa and the coefficient of thermal expansion is
$\alpha = 11.7 \times 10^{-6}$ per °C. The coefficient of friction at the
interface is $f = 0.12$, and the hub's $S_y = 420$ MPa. The fit must carry
a peak torque of 400 N m. Treat the hub as a thick-walled cylinder as long
as the fit.

![Section through the hub and the shaft along the shaft's axis: a solid shaft 40 mm in diameter inside a hub 100 mm in outside diameter and 45 mm long, with the interface marked](figures/e2-b5-shrink-fit.png)

*The hub on the shaft, cut along the shaft's axis. Drawn by
[make_exam_figures.py](figures/make_exam_figures.py).*

Find the interface pressure, the torque the fit can carry and its factor of
safety against slipping, and the tangential, radial and von Mises stresses
at the hub bore with the factor of safety against yielding. By how much
must the hub be heated to slide onto the shaft with no clearance?

*Taught in L28 ([Week 10](../weeks/week-10/index.md)), L29
([Week 11](../weeks/week-11/index.md)) and
[Lab 11](../weeks/week-11/lab-11.md); practiced in Homework 9 and
Homework 10.*

### B6. How hard is the bike hook working? (about 14 minutes)

A wall hook for hanging a bicycle by its front wheel is bent from flat
steel bar, 6 mm thick and 16 mm deep in the plane of the bend. Its curved
part has an inner radius of 24 mm, and the design load of 400 N acts along
a vertical line through the center of curvature. For the steel,
$S_y = 250$ MPa.

![A J-shaped hook of flat bar: a vertical shank coming down on the left, a half circle of inner radius 24 mm and outer radius 40 mm around the bottom, and a short tip on the right. A 400 N force hangs from the bottom of the inside of the curve, on a vertical line through the center of curvature. A radius arrow of 24 mm runs from the center to the inside of the curve. Section A-A cuts the shank horizontally at the level of the center, and an inset shows that section seen from above: a rectangle 16 mm across, from the outer fiber on the left to the inner fiber on the right, and 6 mm thick](figures/e2-b6-bike-hook.png)

*The hook, its load and the section A-A through the center of curvature.
Drawn by [make_exam_figures.py](figures/make_exam_figures.py).*

At the section A-A, find the stresses at the inner and outer fibers and the
factor of safety against yielding. By what factor does the straight-beam
formula $Mc/I$ underestimate the bending stress at the inner fiber? Compare
the bending parts only, leaving out $F/A$.

*Taught in L30 ([Week 11](../weeks/week-11/index.md)); practiced in
Homework 10.*
