# Homework 6: static failure theories

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 17 to
19: yielding of ductile parts by the maximum-shear-stress (MSS) and
distortion-energy (DE) theories, fracture of brittle parts by the
brittle Coulomb-Mohr (BCM) and modified-Mohr (MM) theories, and choosing between them.

**What every problem must show (required).** A sketch, with a free-body diagram
wherever there is a body to cut free; the governing equations written in
symbols before numbers go in; the answer boxed, with units; a one-line sanity check; and a last line
saying what you asked an AI tool and what you used from its answer, or
"None." ([AI-use policy](../../course/ai-use-policy.md)). **Problem 4 must be worked in the full structured format:**
Given, Find, Sketch, Assumptions, Equations, Solve, Sanity check.

All loads are steady. Where a problem gives a material's elongation, use it to
decide whether the material is ductile or brittle. The
[notation page](../../course/notation.md) lists the symbols. The [homework grading
rubric](../../assessments/rubrics/homework-grading-rubric.md) says how a key's
checklist is scored; corrections to graded work are each instructor's policy,
as the [syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: Does the bolt yield while it is being tightened? (20 points, about 12 minutes)

A steel bolt is tightened with a wrench. At the moment the tightening stops,
the plain round shank, 10 mm in diameter, carries an axial tension of 20 kN
and, from the friction in the threads, a torque of 30 N m. The bolt steel has
$S_y = 640$ MPa (supplied value) and is ductile.

![A bolt clamping two plates, with the 10 mm shank carrying 20 kN of tension and 30 N m of torque from the wrench](figures/hw6-p1-bolt.png)

*The bolt as it is tightened. Drawn by
[make_hw6_figures.py](figures/make_hw6_figures.py).*

Does the shank yield at that moment? Give its factor of safety by both MSS and
DE.

## Problem 2: Will the cast-iron pipe bracket break? (25 points, about 15 minutes)

A wall bracket that carries a pipe is cast in class 30 gray iron, with
$S_{ut} = 214$ MPa and $S_{uc} = 752$ MPa (supplied values). A round boss,
30 mm in diameter, sticks straight out of the wall for 100 mm; at its end an
arm reaches 150 mm sideways, level and at right angles to the boss, to a
clamp that carries 1.2 kN of the pipe's weight. Treat the boss as built in
at the wall, and neglect the transverse shear and any stress concentration
where the boss meets the wall.

![A round boss 30 mm in diameter built into a wall and 100 mm long, with an arm at its end reaching 150 mm sideways to a pipe clamp that carries 1.2 kN downward](figures/hw6-p2-pipe-bracket.png)

*The pipe bracket. Drawn by [make_hw6_figures.py](figures/make_hw6_figures.py).*

Find the factor of safety of the boss against fracture, by BCM and by MM.

## Problem 3: Which material will the link survive in? (25 points, about 15 minutes)

A flat tension link narrows at a shoulder fillet, and at the narrow section
the nominal stress is 40 MPa. For this fillet, $K_t = 1.9$ (supplied value).
The link is made in one of three materials (supplied values):

| Material | Strengths | Elongation at fracture |
|---|---|---|
| Cold-drawn 1018 steel | $S_y = 370$ MPa | 15 percent |
| Class 30 gray iron | $S_{ut} = 214$ MPa, $S_{uc} = 752$ MPa | under 1 percent |
| Cast acrylic | $S_{ut} = 70$ MPa | 3 percent |

![A flat link in tension that narrows at a shoulder fillet, with the nominal stress of 40 MPa at the narrow section](figures/hw6-p3-link.png)

*The tension link. Drawn by [make_hw6_figures.py](figures/make_hw6_figures.py).*

In which of the three materials does the link survive, and with what factor
of safety? Choosing the failure theory and the treatment of $K_t$ for each
material is part of the answer.

## Problem 4: How thick must the mower spindle be? (30 points, about 20 minutes)

A riding mower's blade spindle is a solid steel shaft in two bearings 100 mm
apart, which act as simple supports. The belt pulley is on the top end,
40 mm above the upper bearing, and the belt pulls it sideways with a net
600 N. The blade, on the bottom end below the lower bearing, takes a steady
25 N m from the shaft; neglect the blade's own forces on the shaft. The steel
is ductile, with $S_y = 390$ MPa (supplied value). The design factor is 2.5,
and the shaft can be made in 12, 14, 16 or 18 mm.

![A vertical spindle in two bearings 100 mm apart, with a belt pulley 40 mm above the upper bearing pulled sideways by 600 N and a blade below the lower bearing taking 25 N m](figures/hw6-p4-spindle.png)

*The mower spindle. Drawn by
[make_hw6_figures.py](figures/make_hw6_figures.py).*

Which diameter should the spindle have at the upper bearing to keep it from
yielding? Size it by DE, and say whether MSS would change the choice. (The
rotating spindle's fatigue check comes in Week 8.) Work this problem in the
full structured format.
