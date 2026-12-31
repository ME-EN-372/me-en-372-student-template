# Homework 9: reliability, pressure vessels and thick-walled cylinders

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 26 to
28: reliability from the scatter in strength and load, the reliability factor
in fatigue, thin-walled vessels and thick-walled cylinders.

**What every problem must show (required).** A sketch of the part with its
loads or pressures; the governing equations written in symbols before numbers
go in; the answer boxed, with units; a one-line sanity check; and a last line
saying what you asked an AI tool and what you used from its answer, or "None."
([AI-use policy](../../course/ai-use-policy.md)). **Problem 3 must be worked in
the full structured format:** Given, Find, Sketch, Assumptions, Equations,
Solve, Sanity check.

Every equation you need is on the [L26](l26-reliability.md),
[L27](l27-pressure-vessels.md) and [L28](l28-thick-walled-cylinders.md) pages,
with the modified Goodman line from [L22](../week-08/l22-goodman.md), from
Shigley [§1-13, p. 22][S1-13], [§3-14, p. 138][S3-14], [§5-5, p. 261][S5-5],
[§6-9, p. 321][S6-9] and [§6-13, p. 345][S6-13]; the [notation
page](../../course/notation.md) lists the symbols. The [homework grading
rubric](../../assessments/rubrics/homework-grading-rubric.md) says how a key's
checklist is scored; corrections to graded work are each instructor's policy,
as the [syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: Will the shear bolt break before the gearbox? (20 points, about 15 minutes)

A post-hole digger on a tractor's three-point hitch drives its auger from the
tractor's power take-off through a right-angle gearbox. A shear bolt joins
the auger to the gearbox's output shaft. It is a mechanical fuse: when the
auger strikes a buried rock, the torque rises until something breaks, and the
bolt is meant to break first, because a bolt costs far less than a gearbox.

The three torques below are at the shear bolt. They are normally distributed
and independent of each other:

- the peak torque each time the auger bites into hard clay: mean 600 N m,
  standard deviation 120 N m;
- the breaking torque of the bolts, from lot tests: mean 1100 N m, standard
  deviation 80 N m;
- the breaking torque of the gearbox, from the maker's tests: mean 1600 N m,
  standard deviation 150 N m.

![CAD model of a tractor-mounted post-hole digger: a boom from the three-point hitch carrying a right-angle gearbox, a driveshaft from the power take-off to the gearbox, and an auger with a helical flight joined to the gearbox's output shaft by a shear bolt](figures/hw9-p1-post-hole-digger.png)

*The post-hole digger's gearbox and auger. Computer-aided design (CAD) model
and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw9-p1-post-hole-digger.step)).*

How often will the bolt break needlessly in hard clay, and how often will a
rock strike break the gearbox instead of the bolt? The maker wants no more
than one needless break in 10,000 bites into hard clay, and no more than one
broken gearbox in 1000 rock strikes. Could a bolt with a different mean
breaking torque, and the same spread, meet both targets? If not, would a bolt
whose breaking torque has half the spread, a standard deviation of 40 N m,
meet both targets, and over what range of mean breaking torque?

## Problem 2: Which plate for each ring of the water tank? (20 points, about 12 minutes)

A welded steel tank stores a small town's drinking water. It is 12 m across
inside, and an overflow pipe stops the water at a depth of 12 m; a vented
roof keeps the water surface at atmospheric pressure. The wall is five rings
of steel plate, each 2.5 m tall, welded edge to edge and, at the bottom, to
the floor. The floor rests on the foundation and carries the water's weight.
Water weighs 9.81 kN per cubic meter. The plate has a minimum
yield strength of 250 MPa and comes in thicknesses of 5, 6, 8, 10 and 12 mm.
The rule for the wall is a factor of safety of at least 2.5 against yielding
by the distortion-energy theory, with each ring checked as a thin cylinder
under the water pressure at its bottom edge. Neglect the weight of the roof
and of the wall, and leave out the joint to the floor, which is checked
separately.

![CAD model of a welded steel water tank on a concrete ring foundation: a cylindrical wall of five plate rings, a conical roof with a vent, an overflow pipe down the side and a caged ladder](figures/hw9-p2-water-tank.png)

*The water tank. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw9-p2-water-tank.step)).*

Which plate thickness does each ring need? What fraction of the wall's steel
does stepping the rings save, compared with building all five rings from the
bottom ring's plate?

## Problem 3: What pressure can the tie-rod cylinder be rated for? (35 points, about 20 minutes)

An industrial hydraulic cylinder of the tie-rod type has a honed steel barrel
with a 100 mm bore and a 120 mm outside diameter. The barrel is clamped
between two square end caps by four tie rods, one at each corner, tightened
only enough to seal the barrel's ends; neglect their preload. When the piston
is stalled against an end cap, the oil pushes the two caps apart with the
pressure times the bore area, and the four tie rods share that force equally,
so the barrel itself carries no force along its axis. The outside of the
barrel is at atmospheric pressure. The barrel steel has a minimum yield
strength of 480 MPa. The maker rates a cylinder at the highest pressure at
which the barrel has a factor of safety of at least 3 against yielding by the
distortion-energy theory, checked away from the ports and the end caps.

![CAD model of a tie-rod hydraulic cylinder, with a quarter of the barrel cut away to show the 100 mm bore: a round barrel 120 mm outside between two square end caps, four tie rods with nuts at the corners, a piston and a piston rod](figures/hw9-p3-tie-rod-cylinder.png)

*The tie-rod cylinder, cut away to show the wall. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw9-p3-tie-rod-cylinder.step)).*

What pressure can this cylinder be rated for, and what tension does each tie
rod then carry? Work this problem in the full structured format.

## Problem 4: How reliable are the die-casting machine's tie bars? (25 points, about 16 minutes)

A die-casting machine holds its die shut with a clamping force of 4000 kN,
carried by four tie bars that join its platens. On each shot the four bars
share the clamping force equally: each is loaded in tension from zero to a
quarter of it and back to zero, several million times over the machine's
life. A bar's critical section is the undercut where its thread ends, 100 mm
in diameter, where the fatigue stress-concentration factor is $K_f = 2.2$;
apply it to both the alternating and the midrange stress. The bars are a
quenched and tempered alloy steel with $S_{ut} = 900$ MPa and
$S_y = 750$ MPa, and a bar's endurance limit at 50 percent reliability, with
every Marin factor except $k_e$ applied, is $S_e = 265$ MPa.

![CAD model of the clamping unit of a die-casting machine: a stationary platen, a moving platen and a rear platen joined by four round tie bars with nuts on their threaded ends, and the two die halves between the stationary and moving platens](figures/hw9-p4-tie-bars.png)

*The clamping unit and its four tie bars. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw9-p4-tie-bars.step)).*

The maker's rule for a tie bar is a fatigue factor of safety of at least 1.25
by the modified Goodman criterion. At 4000 kN, up to what reliability does a
bar meet the rule? The plant asks for 99.9 percent reliability: what is the
largest clamping force the machine could then be rated for?

<!-- shigley-links -->
[S1-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/58[data-uuid-d65c09d11a10416eb223feabe538927f]!/4
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
