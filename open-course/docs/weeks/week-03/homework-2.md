# Homework 2: bending stress and transverse shear

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 5 and 6:
bending stress, the critical section and point of a part in bending, and
transverse shear. Lecture 7's stress concentrations are practiced in
[Homework 3](../week-04/homework-3.md).

**What every problem must show (required).** A sketch, with a free-body diagram
wherever there is a body to cut free; the governing equations written in
symbols before numbers go in; the answer boxed, with units; a one-line sanity
check; and a last line saying what you asked an AI tool and what you used from
its answer, or "None." ([AI-use policy](../../course/ai-use-policy.md)).
**Problem 4 must be worked in the full structured format:** Given, Find,
Sketch, Assumptions, Equations, Solve, Sanity check.

Every equation you need is in Shigley [§3-10, p. 114][S3-10], and [§3-11, p.
118][S3-11], with the factor of safety in [§1-11, p. 15][S1-11]; the [notation
page](../../course/notation.md) gives the sign conventions, and each lecture
page defines its symbols. The [homework grading
rubric](../../assessments/rubrics/homework-grading-rubric.md) says how a key's
checklist is scored; corrections to graded work are each instructor's policy,
as the [syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: Will the safety arm take a permanent bend? (20 points, about 10 minutes)

A garage-gym squat stand has a safety arm on each of its two uprights, to
catch the bar when a lifter fails a squat. Each arm is a square steel tube
50 mm on a side with 3 mm walls, of AISI 1018 hot-rolled steel,
$S_y = 220$ MPa ([Shigley Table A-20, p. 1074][TA-20]). It is welded to a
sleeve pinned to the upright; treat it as a cantilever fixed at the sleeve's
front face. The bar comes down on both arms, which share its weight equally,
and can land anywhere along them out to a stop at each arm's end; against the
stops, its center is 500 mm from the sleeves. The lifter squats 180 kg, bar
and plates together. A failed lift sets the bar down on the arms suddenly,
which can momentarily double the force on them, so design for twice the
static weight. Leave out the weight of the arms themselves.

![CAD model of a squat stand's two uprights, each with a square-tube safety arm reaching forward from a sleeve, and a loaded bar resting across both arms against the stops at their ends](figures/hw2-p1-safety-arm.png)

*The safety arms with the bar against their stops, its center 500 mm from
the sleeves. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw2-p1-safety-arm.step)).*

Will an arm take a permanent bend when the 180 kg bar is set down on the arms
this way, and what is the heaviest loaded bar, bar and plates together, the
arms can take that way while keeping a factor of safety of 1.5 against a
permanent bend? Say where along the arm the stress is largest, and which face
is in tension there.

## Problem 2: Solid bar or tube for a roof-rack crossbar? (25 points, about 15 minutes)

A roof-rack maker is choosing the section of an aluminum crossbar that will
carry a rooftop tent. The tent and its two sleepers have a mass of 300 kg,
shared equally by the two crossbars, and the car is parked, so treat the load
as static. The tent sits toward the left side of the car so that its ladder
reaches the ground. On each crossbar it is held by two clamps, 200 mm and
650 mm from the left rack foot, which share its weight equally. The feet are 1000 mm apart and act as simple supports. The load is vertical, so the bars bend about their horizontal axis.
Neglect the bar's own weight.

Two sections of the same area, and so the same mass, are on the table: a
solid bar 33 mm wide and 8 mm deep, and a rectangular tube 40 mm wide and
30 mm deep with 2.0 mm walls. The alloy's yield strength is 215 MPa.

![One crossbar on two rack feet 1000 mm apart with clamp loads 200 mm and 650 mm from the left foot, and the two candidate sections drawn to scale: a solid bar 33 mm wide and 8 mm deep, and a tube 40 mm wide and 30 mm deep with 2.0 mm walls](figures/hw2-p2-crossbar.png)

*The crossbar's loading and the two candidate sections. Drawn by
[make_hw2_figures.py](figures/make_hw2_figures.py).*

Which section should the maker choose, and with what factor of safety against
yielding does it carry the parked tent?

## Problem 3: Bending or shear: which limits a press bed? (25 points, about 15 minutes)

A shop press rated at 100 kN pushes down on a part resting at the middle of
its bed. The bed is two steel channels set back to back with a gap between
them; the part rests across both, so they share the force equally. The bed
spans 600 mm between the two pins that hold it to the press frame, and each
pin acts as a simple support. Each channel is 150 mm deep, with flanges 50 mm
wide and 9 mm thick and a web 6 mm thick. Treat each channel as three
rectangles (leave out the corner radii), and neglect the bed's own weight.
The press maker allows 150 MPa in bending and 90 MPa in shear for this steel;
both values already include the maker's margin.

![A shop press bed made of two back-to-back steel channels spanning 600 mm between two frame pins, with the 100 kN press force at mid-span, and the cross section of the pair: each channel 150 mm deep with 50 by 9 mm flanges and a 6 mm web](figures/hw2-p3-press-bed.png)

*The press bed, its loading and its cross section. Drawn by
[make_hw2_figures.py](figures/make_hw2_figures.py).*

Is the bed adequate at the full rated force, which check governs, and where
is the critical point?

## Problem 4: Does a bolted cover plate let a hoist beam carry 25 kN? (30 points, about 25 minutes)

A workshop's hoist runway is a steel I-beam spanning 4.0 m between two simple
supports, and the hoist travels the full length of the beam on a trolley that
runs on the bottom flange. Treat the hoist's load on the beam as a single
point load. The beam is 200 mm deep, with flanges 100 mm wide and 8.5 mm thick
and a web 5.6 mm thick; treat it as three rectangles. Its steel has a yield
strength of 250 MPa, and the shop requires a factor of safety of 2 against
yielding. The top flange is braced sideways along its length, so the beam
cannot buckle sideways. The hoist is rated at 15 kN for the hoist, trolley
and load together. Neglect the weight of the beam and of the plate described
next.

To raise the rating to 25 kN, the shop proposes bolting a steel plate 120 mm
wide and 10 mm thick on top of the top flange along the full length of the
beam, with pairs of bolts (one on each side of the web) through the plate and
the flange at a spacing $s$. Each bolt is allowed 10 kN in shear; that value
already includes the shop's margin. Treat the 25 kN, which again covers the
hoist, trolley and load together, as a static load. Leave the bolt holes out
of the section properties, and leave out the local bending of the bottom
flange under the trolley's wheels.

![A hoist runway I-beam on two supports 4.0 m apart with the hoist hanging from a trolley on the bottom flange, and the reinforced cross section: a 200 mm deep I-beam with 100 by 8.5 mm flanges and a 5.6 mm web, and a 120 by 10 mm plate bolted on top of the top flange with one bolt on each side of the web](figures/hw2-p4-runway.png)

*The runway beam and the reinforced section. Drawn by
[make_hw2_figures.py](figures/make_hw2_figures.py).*

Can the reinforced beam carry 25 kN at the required factor of safety, and
what is the largest bolt spacing $s$ that can be used near the supports?
Work this problem in the full structured format.

## Optional practice in Shigley

Worked examples with answers, for practice before you start (optional):
[Example 3-7, p. 115][X3-7], and [Example 3-8, p. 117][X3-8] (bending
stress), and [Example 3-9, p. 123][X3-9], and [Example 3-10, p. 124][X3-10]
(transverse shear).

<!-- shigley-links -->
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
[X3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/110[data-uuid-07e81c93d4cd4a358e0c525278303dd4]/2[data-uuid-87885e8b445944efb93b353dedf2b952]/1:10[%203%E2%80%93%2C10]
[X3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/42[data-uuid-bc96f85f165e4767aae599bcf7b98691]/2[data-uuid-84603d68c9354afaa27c4b5aa8fc0b39]/1:9[e%203%2C%E2%80%937]
[X3-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/44[data-uuid-4354706c12a7446a9202e2f9fef3caa5]/16[data-uuid-47e954709ee34be58e12560b34000c30]/2[data-uuid-82cf05c33c67470d99b5a5bae1c85b01]/1:9[e%203%2C%E2%80%938]
[X3-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/106[data-uuid-112ff0686cbd45f390c0cfcee3e7d6a1]/2[data-uuid-39c0c4edff10440482a327a878669361]/1:9[e%203%2C%E2%80%939]
