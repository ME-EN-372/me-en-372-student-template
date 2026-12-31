# Homework 9: reliability, pressure vessels and thick-walled cylinders

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 26 to
28: reliability from the scatter in strength and load, the reliability factor
in fatigue, thin-walled vessels and thick-walled cylinders.

**What every problem must show (required).** A sketch of the part with its
loads or pressures; the governing equations written in symbols before numbers
go in; the answer boxed, with units; and a one-line sanity check. **Problem 3
must be worked in the full structured format:** Given, Find, Sketch,
Assumptions, Equations, Solve, Sanity check.

Every equation you need is in Shigley Chapters 1, 3, 5 and 6; the
[notation page](../../course/notation.md) lists the symbols. Each problem's
points are in its heading; corrections to graded work are each instructor's
policy, as the [syllabus](../../course/syllabus.md) says.

## Problem 1: How often will the ramp bend? (20 points, about 12 minutes)

A pair of aluminum loading ramps lets riders push motorcycles into a pickup.
A beam calculation gives the bending stress at the middle of one ramp's rails
as $\sigma = 0.075\,W$, with $\sigma$ in MPa and $W$ in N, where $W$ is the
load on that ramp when the heavier wheel is at midspan. Over the motorcycles
the ramps are sold for, $W$ is normally distributed with a mean of 2200 N and
a standard deviation of 500 N. Lot tests of the 6061-T6 rail extrusion give a
yield strength that is normally distributed with a mean of 290 MPa and a
standard deviation of 15 MPa, independent of the load. A loading that yields
the rails bends the ramp for good.

![CAD model of an aluminum loading ramp: two C-channel rails with cross members, inclined from the ground to the tailgate end of a pickup, with a wheel load pressing down at midspan](figures/hw9-p1-ramp.png)

*One ramp, from the ground to the tailgate. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw9-p1-ramp.step)).*

What fraction of loadings will bend a ramp? The maker wants no more than one
in 10,000. By what percentage must the section modulus of the rails grow to
meet that, with the same alloy and the same motorcycles?

## Problem 2: What wall for the extinguisher shell? (20 points, about 12 minutes)

A stored-pressure fire extinguisher has a cylindrical steel shell with an
inside diameter of 150 mm, rolled from sheet and closed by a long seam weld
along its length. The shell must survive the 2.5 MPa test pressure with a
factor of safety of at least 1.5 against yielding by the distortion-energy
theory. The sheet has $S_y = 240$ MPa and comes in thicknesses of 1.0, 1.2,
1.5 and 2.0 mm. Treat the weld as being as strong as the sheet, and check the
cylindrical part of the shell, away from the domed ends.

![CAD model of a red fire extinguisher: a cylindrical shell with a long seam weld along its length, domed ends, a neck, a valve with a lever and a pressure gauge](figures/hw9-p2-extinguisher.png)

*The extinguisher. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw9-p2-extinguisher.step)).*

Which sheet thickness do you specify? State which stress the long seam weld
must carry.

## Problem 3: Can the fuel rail hold 200 MPa? (35 points, about 20 minutes)

The common rail of a diesel engine stores fuel at 200 MPa for the injectors.
It is a forged steel tube with a 10 mm bore and a 26 mm outside diameter,
plugged at both ends. The steel is quenched and tempered, with a supplier
minimum yield strength of 860 MPa. The design rule for the rail is a factor
of safety of at least 2.5 against yielding by the distortion-energy theory,
checked in the tube away from the end plugs and the cross-drilled outlets.

![CAD model of a diesel common rail: a forged tube 26 mm outside with a 10 mm bore, four injector outlets along its length, an inlet, a pressure sensor, a relief valve and mounting tabs](figures/hw9-p3-rail.png)

*The common rail. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw9-p3-rail.step)).*

Does the rail meet the rule? If it does not, could a larger outside diameter
make it meet it, and if not, what would? Work this problem in the full
structured format.

## Problem 4: Will the hitch ball's neck last? (25 points, about 16 minutes)

A trailer hitch ball is bolted to a ball mount. Its neck, the narrowest
section of the shank, is 25 mm in diameter and 45 mm below the center of the
ball. Towing over rough roads, the horizontal pull on the ball surges between
1.0 kN and 5.0 kN, millions of times over the hitch's life. The fillet at the
neck has a fatigue stress-concentration factor $K_f = 1.7$; apply it to both
the alternating and the midrange stress. The ball is AISI 1045 cold-drawn
steel, $S_{ut} = 630$ MPa and $S_y = 530$ MPa
([Shigley Table A-20, p. 1074][TA-20]). The neck's endurance limit at 50
percent reliability, with every Marin factor except $k_e$ applied, is
$S_e = 200$ MPa. Neglect the small compression from the trailer's tongue
weight.

![CAD model of a trailer hitch: a receiver tube, a ball mount with a pin, and a hitch ball whose 25 mm neck sits on the mount, with a horizontal pull acting at the ball center](figures/hw9-p4-hitch-ball.png)

*The hitch ball on its mount. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw9-p4-hitch-ball.step)).*

The hitch maker requires a fatigue factor of safety of at least 1.2 by the
modified Goodman criterion, at 99.9 percent reliability. Does the neck meet
the rule?

<!-- shigley-links -->
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
