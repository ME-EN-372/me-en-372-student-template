# Homework 7: fatigue life, real endurance limits and the Goodman diagram

Three problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 20 to
22: the S-N diagram and fatigue life, the Marin factors and notch sensitivity,
and fluctuating stresses with the Goodman diagram.

**What every problem must show (required).** A sketch, with a free-body diagram
wherever there is a body to cut free; the governing equations written in
symbols before numbers go in; the answer boxed, with units; a one-line sanity
check; and a last line saying what you asked an AI tool and what you used from
its answer, or "None." ([AI-use policy](../../course/ai-use-policy.md)).
**Problem 3 must be worked in the full structured format:** Given, Find,
Sketch, Assumptions, Equations, Solve, Sanity check.

Every equation you need is in Shigley [§6-7 to §6-13][S6-7] and on the lecture
pages for [L20](l20-fatigue-sn-curves.md), [L21](l21-marin-notch.md) and
[L22](l22-goodman.md); the [notation page](../../course/notation.md) lists the
symbols. The [homework grading
rubric](../../assessments/rubrics/homework-grading-rubric.md) says how a key's
checklist is scored; corrections to graded work are each instructor's policy,
as the [syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: Why do the feeder springs crack? (30 points, about 20 minutes)

A vibratory bowl feeder sorts screws for an assembly line. Its bowl sits on
three flat steel springs, and an electromagnet shakes the bowl at 60 Hz. Each
spring is a strip 60 mm long between its two clamps, 30 mm wide and 4.0 mm
thick. In service each spring's top clamp moves sideways by 0.70 mm either
way relative to its bottom clamp, and the clamps stay parallel. For a strip
bent this way, the bending moment at each clamp is $M = 6EI\delta/l^2$, where
$\delta$ is the sideways motion of one clamp relative to the other and $l$ is
the strip's length. The strip is spring steel with $S_{ut} = 1300$ MPa,
$S_y = 1100$ MPa and $E = 207$ GPa; fatigue tests of this strip give its
endurance limit, with every correction included, as $S_e = 420$ MPa, and its
fatigue strength fraction is $f = 0.777$.

![CAD model of a vibratory bowl feeder: a round bowl with a spiral track inside, sitting on three inclined flat springs clamped between the bowl's underside and a heavy base](figures/hw7-p1-feeder.png)

*The feeder, with one of its three flat springs between the base and the
bowl. CAD model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw7-p1-feeder.step)).*

The springs crack after about an hour and a half of running. Show that fatigue
predicts this. Then choose a strip thickness that gives the springs an
infinite life with a factor of safety of at least 1.5. The feeder is tuned to
the total stiffness of its springs: say how you would keep that stiffness the
same with your thinner strip.

## Problem 2: How thick must the screen's hanger rods be? (30 points, about 20 minutes)

A vibrating screen in a gravel plant hangs from four steel rods, one at each
corner. The screen's weight puts a steady 11 kN of tension in each rod, and
its exciter shakes it up and down so that the tension in each rod swings by
7 kN either way, about 15 times a second, for as long as the plant runs. Each
rod is turned from AISI 1020 cold-drawn bar, $S_{ut} = 470$ MPa and
$S_y = 390$ MPa ([Table A-20, p. 1074][TA-20]), so its surface is machined. At
its top the rod steps up, through a shoulder fillet, to a head that rests on
the frame; with this fillet, the fatigue stress-concentration factor in axial
loading is $K_f = 1.6$, applied to the stress in the rod body of diameter $d$. The screen runs at room
temperature, and the plant asks for 90 percent reliability and a fatigue
factor of safety of at least 2.0 by the modified Goodman criterion.

![CAD model of a vibrating screen: an inclined screen box with a mesh deck and an exciter on top, hanging by four round rods whose heads rest on an overhead steel frame](figures/hw7-p2-screen.png)

*The screen and its four hanger rods. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw7-p2-screen.step)).*

Choose the smallest diameter $d$, in whole millimeters, that meets the plant's
requirement, and check that the rod does not yield on the first cycle.

## Problem 3: Is the tractor's front spindle safe? (40 points, about 25 minutes)

A garden tractor's front wheel turns on two bearings around a stub axle, the
spindle, which does not rotate. The spindle is machined AISI 1040 cold-drawn
steel, $S_{ut} = 590$ MPa and $S_y = 490$ MPa
([Table A-20, p. 1074][TA-20]). Where it meets the steering knuckle, the
spindle steps from $D = 30$ mm to $d = 25$ mm through a fillet of radius
$r = 2.5$ mm; for $D/d = 1.2$ and $r/d = 0.10$, the chart for a round shaft
with a shoulder fillet in bending (Figure A-15-9 in
[Table A-15, p. 1060][TA-15]) gives
$K_t = 1.63$. The wheel load acts on the spindle 60 mm from the shoulder,
midway between the bearings. On rough lawns the wheel load varies between
0.4 kN and 2.8 kN, about once per meter of travel, and the tractor is built
to run 2000 hours at an average 8 km/h. It works at room temperature. A broken
spindle drops the front of the tractor, so use 99 percent reliability, and the
manufacturer requires a factor of safety of at least 1.5 against every
failure mode.

![CAD model of a garden tractor's front wheel assembly: a steering knuckle with a stepped stub axle, the wheel hub on two bearings around it, and the tire, with the shoulder fillet where the spindle meets the knuckle](figures/hw7-p3-spindle.png)

*The front spindle, knuckle and wheel hub. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw7-p3-spindle.step)).*

Is the spindle safe for the life of the tractor? Report its governing factor
of safety and the failure mode it guards against. Work this problem in the
full structured format.

## Optional practice in Shigley

Worked examples with answers, for practice before you start (optional): the
idealized S-N diagram in [§6-8, p. 316][S6-8] (Example 6-2), the Marin
factors in [§6-9, p. 321][S6-9] (Examples 6-3 to 6-6), notch sensitivity in
[§6-10, p. 332][S6-10] (Examples 6-7 and 6-8), and the fluctuating-stress
diagram in [§6-12, p. 339][S6-12] (Examples 6-9 to 6-11). The examples
themselves have no direct links.

<!-- shigley-links -->
[S6-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4
[S6-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[S6-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
