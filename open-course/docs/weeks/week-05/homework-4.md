# Homework 4: deflection, and designing for stiffness

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 11 to
13: bending stress and deflection on one part, deflection by integration and
by superposition, and sizing a part to a deflection limit.

**What every problem must show (required).** A sketch, with a free-body diagram
wherever there is a body to cut free; the governing equations written in
symbols before numbers go in; the answer boxed, with units; a one-line sanity check; and a last line
saying what you asked an AI tool and what you used from its answer, or
"None." ([AI-use policy](../../course/ai-use-policy.md)). **Problem 4 must be worked in the full structured format:**
Given, Find, Sketch, Assumptions, Equations, Solve, Sanity check.

You may use the beam cases of Shigley [Table A-9, p. 1047][TA-9] anywhere. The
deflection $y$ is positive upward, so a sag is negative; a magnitude with its
direction stated ("2.7 mm down") is equally correct. The
[notation page](../../course/notation.md) lists the symbols. The [homework grading
rubric](../../assessments/rubrics/homework-grading-rubric.md) says how a key's
checklist is scored; corrections to graded work are each instructor's policy,
as the [syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: Is the footbridge plank strong enough, and stiff enough? (25 points, about 15 minutes)

A trail crew bridges a 2.0 m creek with a single Douglas-fir plank, 140 mm wide
and 38 mm thick, laid flat on the banks (treat the ends as simple supports).
An 800 N hiker stops at midspan. The plank's own weight is neglected. For this
grade of Douglas fir take $E = 11$ GPa along the grain and an allowable
bending stress of 12 MPa (supplied values). The trail standard limits the sag
under a hiker to the span divided by 360.

![A plank on simple supports spanning 2.0 m with an 800 N downward force at midspan, and its cross section, 140 mm wide and 38 mm thick, laid flat](figures/hw4-p1-plank.png)

*The plank and its cross section. Drawn by
[make_hw4_figures.py](figures/make_hw4_figures.py).*

Is the plank strong enough, and is it stiff enough? Then compare the same plank
stood on edge: by what factor does each of the stress and the sag drop, and
why are the two factors different?

## Problem 2: Will the tank lid still seal? (30 points, about 20 minutes)

The side walls of an open-top steel water tank are stiffened by vertical flat
bars, 500 mm apart, welded to the tank floor and free at the top. Each bar
carries the water pressure on a 500 mm wide strip of wall. The tank is 1.2 m
deep and full of water (density 1000 kg/m³). The bars are steel, 12 mm thick
and 75 mm deep (the depth is perpendicular to the wall), with $E = 207$ GPa.
Treat each bar as a cantilever fixed at the floor; the thin wall plate adds
nothing to its stiffness. A lid that seals against the top of the wall can
follow at most 3 mm of outward movement.

![A vertical stiffener fixed at the tank floor, 1200 mm tall, loaded by water pressure that grows from zero at the surface to q0 at the floor; a plan view of the wall with stiffeners 500 mm apart; and the 12 mm by 75 mm section of one bar](figures/hw4-p2-tank-stiffener.png)

*One stiffener with its load, the wall seen from above, and the bar's section.
Drawn by [make_hw4_figures.py](figures/make_hw4_figures.py).*

How far does the top of a bar move outward when the tank is full, and does the
lid seal? If it does not, which of the bars the supplier stocks (12 mm thick
and 80, 90 or 100 mm deep) is the shallowest that works?

## Problem 3: How far has the bracket already dropped? (15 points, about 8 minutes)

A hanging-plant bracket is a flat steel bar 6 mm thick and 32 mm deep (the
32 mm is vertical), cantilevered 400 mm from its wall plate, with
$E = 207$ GPa. A 180 N plant hangs from the tip.

![A cantilevered flat bar 400 mm long with a 180 N force at the tip and a planned hook at midspan, 200 mm from the wall; its section is 6 mm wide and 32 mm tall](figures/hw4-p3-plant-bracket.png)

*The bracket and its section. Drawn by
[make_hw4_figures.py](figures/make_hw4_figures.py).*

You plan to add a second hook at midspan, 200 mm from the wall. How far has the
bar already dropped there under the plant alone, and how does that compare
with half the tip deflection?

## Problem 4: How thick must the shelf be? (30 points, about 20 minutes)

A pine shelf spans 900 mm between two brackets (treat them as simple
supports) and is 250 mm deep front to back, so 250 mm is the width $b$ of its
section. It carries 22 kg of books spread evenly along its length and a 6 kg
speaker at midspan. Take $E = 9$ GPa along the grain and neglect the shelf's
own weight. A shelf that should not look sagged is held to a sag of the span
divided by 360.

![A shelf on simple supports spanning 900 mm, with 22 kg of books spread along it and a 6 kg speaker at midspan; its section is 250 mm wide with thickness h](figures/hw4-p4-bookshelf.png)

*The shelf and its section. Drawn by
[make_hw4_figures.py](figures/make_hw4_figures.py).*

What is the thinnest whole-millimeter board that meets the limit, and would the
18 mm board the shop has in stock do? Work this problem in the full structured
format.

## Optional practice in Shigley

Worked examples with answers, for practice before you start (optional):
[Example 4-1, p. 184][X4-1] (deflection by integration) and
[Examples 4-2, p. 187][X4-2], [4-3, p. 188][X4-3] and [4-4, p. 189][X4-4]
(superposition).

<!-- shigley-links -->
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
[X4-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/52[data-uuid-08394682a50147f2b9e473fac049bc3d]/2[data-uuid-6a570648959b40ed817a3a2e9ac74dc8]/1:9[e%204%2C%E2%80%931]
[X4-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/10[data-uuid-6165310aae5a4f539cbc8ee8fe8959a2]/2[data-uuid-c176317c087b448298a89787ed74fe99]/1:9[e%204%2C%E2%80%932]
[X4-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/18[data-uuid-30a43377afbd483fbbc4e96f50b0703b]/2[data-uuid-3ea347b13dc14927b6fe25026d291dfb]/1:9[e%204%2C%E2%80%933]
[X4-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/22[data-uuid-4ea4b0e8ef3542eb989ddf89c96beef3]/2[data-uuid-1334b421f8d54d9b9fc0a79b664339db]/1:9[e%204%2C%E2%80%934]
