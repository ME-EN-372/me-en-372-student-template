# Homework 11: bolted joints in tension, in fatigue and in shear

Three problems, 100 points, about 70 minutes. Each problem asks an
engineering question; choosing the method is part of the work. It covers
Lectures 33 and 34, with the preload of Lecture 31: joint stiffness and load
sharing, separation, fatigue of a preloaded bolt, and a bolt group in shear.

**What every problem must show (required).** A sketch, with a free-body diagram
wherever there is a body to cut free; the governing equations written in
symbols before numbers go in; the answer boxed, with units; a one-line sanity
check; and a last line saying what you asked an AI tool and what you used from
its answer, or "None." ([AI-use policy](../../course/ai-use-policy.md)).
**Problem 2 must be worked in the full structured format:** Given, Find,
Sketch, Assumptions, Equations, Solve, Sanity check.

Every equation you need is in the [L33](l33-joint-stiffness.md) and
[L34](l34-bolt-fatigue-and-patterns.md) pages and in Shigley [§8-4, p.
448][S8-4] to [§8-12, p. 475][S8-12]; the [notation
page](../../course/notation.md) lists the symbols. The [homework grading
rubric](../../assessments/rubrics/homework-grading-rubric.md) says how a key's
checklist is scored; corrections to graded work are each instructor's policy,
as the [syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: Will the hoist hanger stay clamped? (30 points, about 20 minutes)

A chain hoist rated at 20 kN hangs from a steel hanger plate 16 mm thick. The
plate is bolted under the 12 mm bottom flange of a steel beam by two
M10 × 1.5 bolts and nuts, 100 mm apart, one on each side of the beam's web.
The bolts are property class 9.8, each 40 mm long under the head and threaded
for 26 mm. An M10 × 1.5 thread has $A_t = 58.0\ \text{mm}^2$
([Table 8-1, §8-1, p. 434][S8-1]); class 9.8 has $S_p = 650$ MPa
([Table 8-11, §8-6, p. 455][S8-6]). Take $E = 207$ GPa for the bolts, the
flange and the plate, and washer faces $1.5d$ across under the heads and the
nuts. The hanger is moved along the beam from time to time, so the bolts are
preloaded to $0.75F_p$. The hoist hangs centered between the bolts, so they
share its load equally; neglect prying and the weight of the plate.

![Hanger plate bolted under a beam's bottom flange by two bolts and nuts 100 mm apart; the flange is 12 mm thick and the plate 16 mm; a lug under the plate carries the 20 kN hoist load](figures/hw11-p1-hanger.png)

*The hanger, seen along the beam. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

The shop's rule for overhead lifting is that a bolted joint must not open
below three times the rated load. Does the hanger meet that rule, and by how
much does each bolt's tension rise when the hoist lifts its rated load?

## Problem 2: Will the connecting-rod bolts last? (35 points, about 25 minutes)

The cap on the big end of a small engine's connecting rod is held by two
M8 × 1.25 bolts of property class 10.9, threads rolled. An M8 × 1.25 thread
has $A_t = 36.6\ \text{mm}^2$ ([Table 8-1, §8-1, p. 434][S8-1]); class 10.9
has $S_p = 830$ MPa and $S_{ut} = 1040$ MPa
([Table 8-11, §8-6, p. 455][S8-6]) and a fully corrected endurance strength
$S_e = 162$ MPa (Table 8-17, [§8-11, p. 468][S8-11]). The manufacturer's
drawing gives, for each bolt, a bolt stiffness $k_b = 280$ kN/mm and a member
stiffness $k_m = 1100$ kN/mm. The cap comes off at every rebuild, so the
bolts are preloaded to $0.75F_p$.

![CAD model of a connecting rod whose cap is held to the big end by two bolts, with an arrow pulling the cap away from the rod](figures/hw11-p2-conrod.png)

*Connecting rod and cap. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw11-p2-conrod.step)).*

Once in every engine cycle, at top dead center between the exhaust and
intake strokes, the inertia of the piston and rod pulls the cap away from the
rod with a peak of 16 kN, shared equally by the two bolts; through the rest
of the cycle the pull on the cap is zero. The engine runs millions of cycles
in its life, so the bolts need infinite life with a Goodman fatigue factor of
safety of at least 1.5, and the cap must stay clamped to the rod at the peak pull.
The bolts keep their preload as the pull comes and goes.
Do the bolts meet both requirements? Work this problem in the full
structured format.

## Problem 3: Which bracket bolt carries the most? (35 points, about 25 minutes)

A steel bracket that carries a pipe is bolted to the face of a steel column
by four M12 × 1.75 bolts of property class 10.9 with nuts, at the corners of
a rectangle 100 mm wide and 150 mm tall. The pipe's weight, 15 kN, acts
straight down, 400 mm horizontally from the center of the bolt pattern; take
it as acting in the plane of the joint. Treat the joint as bearing-type:
ignore friction between the bracket and the column, so the bolts carry the
load in shear. The bracket is much stiffer than the bolts. The unthreaded
shank of each bolt crosses the shear plane, so the shear area is
$A_d = \pi d^2/4$. Class 10.9 has $S_y = 940$ MPa
([Table 8-11, §8-6, p. 455][S8-6]); take the shear yield strength as
$S_{sy} = 0.577S_y$.

![Bracket bolted to a column face by four bolts at the corners of a rectangle 100 mm wide and 150 mm tall, with a 15 kN load straight down at the end of the bracket, 400 mm from the center of the bolt pattern](figures/hw11-p3-bracket.png)

*The bracket, seen face on. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

Which bolt carries the largest shear force, and does it have a factor of
safety of at least 2.5 against yielding in shear?

<!-- shigley-links -->
[S8-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4
[S8-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/306[data-uuid-1e41c714a81b48f8b511f205c8c0b2ec]!/4
[S8-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4
[S8-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4
[S8-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4
