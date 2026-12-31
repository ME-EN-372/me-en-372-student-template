# Homework 10: press fits, curved beams, and threads

Four problems, 100 points, about 75 minutes. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 29 to
31: press and shrink fits, curved beams, power screws, and bolt torque and
preload.

**What every problem must show (required).** A sketch, with a free-body diagram
wherever there is a body to cut free; the governing equations written in
symbols before numbers go in; the answer boxed, with units; a one-line sanity
check; and a last line saying what you asked an AI tool and what you used from
its answer, or "None." ([AI-use policy](../../course/ai-use-policy.md)).
**Problem 2 must be worked in the full structured format:** Given, Find,
Sketch, Assumptions, Equations, Solve, Sanity check.

Every equation you need is in Shigley [§3-16, p. 144][S3-16], [§3-18, p.
146][S3-18], [§7-8, p. 418][S7-8], [§8-2, p. 438][S8-2] and [§8-8, p.
461][S8-8], and on the lecture pages for L29 to L31; the [notation
page](../../course/notation.md) lists the symbols. The [homework grading
rubric](../../assessments/rubrics/homework-grading-rubric.md) says how a key's
checklist is scored; corrections to graded work are each instructor's policy,
as the [syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: Will every sprocket made to this drawing work? (30 points, about 25 minutes)

A chain sprocket is pressed onto the output shaft of a gearmotor, with no key.
The shaft is solid, 10 mm in diameter, hardened, and much stronger than the
sprocket, so only the sprocket's hub needs a check. The hub is AISI 1045
cold-drawn steel ($S_y = 530$ MPa, [Shigley Table A-20, p. 1074][TA-20]),
30 mm in outside diameter and 15 mm long; treat it as a thick cylinder with
free ends. Both parts are steel with $E = 207$ GPa. The drawing allows any
diametral interference from 0.010 mm to 0.030 mm. Take the coefficient of
friction at the interface as $f = 0.15$.

The gearmotor's starting torque is 30 N m, and the fit must carry it without
slipping. The hub must keep a factor of safety of at least 1.5 against
yielding.

![Side section and end view of a sprocket hub on a solid 10 mm gearmotor shaft: the hub is 30 mm in outside diameter and 15 mm long, with a diametral interference of 0.010 to 0.030 mm](figures/hw10-p1-sprocket.png)

*The sprocket's hub on the gearmotor shaft. Drawn by
[make_hw10_figures.py](figures/make_hw10_figures.py).*

Does every sprocket made to this drawing meet both requirements? If not, what
range of diametral interference would you put on the drawing?

## Problem 2: What clamping force can this C-clamp's frame take? (30 points, about 25 minutes)

A C-clamp's frame is machined from AISI 1045 cold-drawn steel
($S_y = 530$ MPa). When the screw is tightened on a workpiece, the workpiece
pushes the screw and the opposite jaw apart with the clamping force $F$, along
the screw's centerline. The critical section A-A is at the back of the C,
where the frame is curved: inner radius $r_i = 10$ mm and outer radius
$r_o = 30$ mm about the center of curvature, with a rectangular section 8 mm
thick (out of the plane of the C) and 20 mm deep. Section A-A is
perpendicular to the screw's centerline, which is 40 mm from the inner
surface of the frame at that section.

![C-clamp frame with the workpiece pushing the two jaws apart with force F along the screw centerline, 40 mm from the inner surface of the curved section A-A at the back of the C; the section detail shows a rectangle 8 mm thick and 20 mm deep with inner radius 10 mm and outer radius 30 mm](figures/hw10-p2-cclamp.png)

*The C-clamp's frame and section A-A. Drawn by
[make_hw10_figures.py](figures/make_hw10_figures.py).*

The clamp is sold as good for a clamping force of 2.0 kN. Does the frame keep
a factor of safety of 2 against yielding at that force? If not, what force
rating would you print on the clamp? Work this problem in the full structured
format.

## Problem 3: How hard do you push on the vise handle? (25 points, about 15 minutes)

A bench vise's screw is a single-start square thread with a major diameter of
22 mm and a pitch of 5 mm. Turning it pushes the movable jaw through a thrust
collar of mean diameter 30 mm. Take a friction coefficient of 0.15 for both
the thread and the collar. The handle is turned by a hand 200 mm from the
screw's axis.

![Side view of a bench vise: the screw runs from a nut in the fixed jaw through the movable jaw, with a thrust collar against the movable jaw and the handle at the end; the hand is 200 mm from the screw axis](figures/hw10-p3-vise.png)

*The bench vise, schematic. Drawn by
[make_hw10_figures.py](figures/make_hw10_figures.py).*

How hard must you push on the handle to clamp a workpiece with 4.0 kN, and
will the jaw stay clamped when you let go?

## Problem 4: Does anti-seize push a stem bolt past its proof load? (15 points, about 10 minutes)

A bicycle stem clamps the handlebar with four M5 × 0.8 bolts of property class
10.9. An M5 × 0.8 thread has a tensile-stress area $A_t = 14.2$ mm²
([Table 8-1, §8-1, p. 434][S8-1]), and class 10.9 has a proof strength
$S_p = 830$ MPa ([Table 8-11, §8-6, p. 455][S8-6]). The stem is marked
"6 N m max", a value its maker set for dry threads, for which $K = 0.20$. A
mechanic coats the threads with anti-seize, which drops $K$ to 0.12, and
tightens each bolt to the marked 6 N m.

![Section through a bicycle stem's handlebar clamp: the faceplate and the stem body clamp the handlebar between them, held by M5 × 0.8 class 10.9 bolts tightened to 6 N m](figures/hw10-p4-stem.png)

*The stem's handlebar clamp, in section. Drawn by
[make_hw10_figures.py](figures/make_hw10_figures.py).*

How does each bolt's clamping force compare with the dry value the stem maker
intended, and is the bolt still below its proof load?

## Optional practice in Shigley

The worked examples in [§3-16, p. 144][S3-16] and [§7-8, p. 418][S7-8]
(fits), [§3-18, p. 146][S3-18] (curved beams), and [§8-2, p. 438][S8-2] and
[§8-8, p. 461][S8-8] (screws and bolts) carry their answers, for practice
before you start (optional).

<!-- shigley-links -->
[S3-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4
[S3-18]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4
[S7-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4
[S8-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4
[S8-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/302[data-uuid-17535baa46cb4f91acd7a52c3e5defd1]!/4
[S8-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4
[S8-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
