# Homework 8: combined-loading fatigue, shaft design and cumulative damage

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 23 to
25: von Mises alternating and midrange stresses, checking and sizing a shaft
for fatigue, and Miner's rule. Use the modified Goodman line for fatigue
throughout, as the lectures do.

**What every problem must show (required).** A sketch of the part with the
loads at the section you check; the governing equations written in symbols
before numbers go in; the answer boxed, with units; a one-line sanity check;
and a last line saying what you asked an AI tool and what you used from its
answer, or "None." ([AI-use policy](../../course/ai-use-policy.md)). **Problem
4 must be worked in the full structured format:** Given, Find, Sketch,
Assumptions, Equations, Solve, Sanity check.

Every equation you need is in Shigley [Chapter 6][C6] (p. 297) and Chapter 7
(p. 385) and on the [L23](l23-combined-fatigue.md),
[L24](l24-shaft-fatigue-design.md) and [L25](l25-miners-rule.md) pages; the
[notation page](../../course/notation.md) lists the symbols. The [homework
grading rubric](../../assessments/rubrics/homework-grading-rubric.md) says how
a key's checklist is scored; corrections to graded work are each instructor's
policy, as the
[syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: Will the breaker bar's shank crack? (25 points, about 15 minutes)

A tire shop's L-shaped breaker bar has a solid shank 16 mm in diameter. The
shank runs 150 mm from the shoulder at the drive head to the bend, and the
handle runs 300 mm from the shank's axis to the middle of the grip. To loosen
each wheel nut, a technician pulls down on the grip, perpendicular to the
plane of the bar, from 0 up to 350 N and back to 0. The direct shear from the
pull is small; leave it out.

At the shoulder the shank is machined AISI 1045 cold-drawn steel,
$S_{ut} = 630$ MPa and $S_y = 530$ MPa
([Shigley Table A-20, p. 1074][TA-20]), with $S_e = 243$ MPa including every
Marin factor, with the size factor of a round that does not rotate. The
shoulder is well rounded: $K_f = 1.7$ and $K_{fs} = 1.5$.

![CAD model of an L-shaped breaker bar: the socket and drive head at the upper left, a solid 16 mm shank running 150 mm from the shoulder to the bend, and a 300 mm handle to a red grip, with the pull F pointing down at the grip](figures/hw8-p1-breaker-bar.png)

*The breaker bar. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw8-p1-breaker-bar.step)).*

Does the shank have infinite life at the shoulder? What is the largest pull
the technician can repeat indefinitely without cracking it?

## Problem 2: Which feature limits the pump shaft? (25 points, about 15 minutes)

A belt-driven centrifugal pump has its shaft in two bearings, A and B, with
the V-belt pulley overhung outboard of A and the impeller overhung outboard of
B. At its duty point the shaft turns at constant speed and carries a steady
torque $T = 55$ N m from the pulley to the impeller. The belts pull on the
pulley with a total of 1.8 kN, and the water and the impeller's weight push
on the impeller with a radial force of 0.75 kN. Both forces keep their
direction while the shaft turns. Neglect the axial thrust on the impeller and
the weight of the shaft.

The shaft is machined from AISI 1045 cold-drawn steel, $S_{ut} = 630$ MPa and
$S_y = 530$ MPa. It is 20 mm in diameter under the pulley and 24 mm everywhere
else. With every Marin factor applied, $S_e = 213$ MPa at 20 mm and
$S_e = 209$ MPa at 24 mm. The two features in question are:

- the shoulder where the shaft steps up from 20 to 24 mm, between the pulley
  and bearing A, 25 mm from the plane of the belt pull, with a 2 mm fillet:
  $K_t = 1.63$, $K_{ts} = 1.34$, $q = 0.80$ and $q_s = 0.84$, with the
  stresses based on the 20 mm diameter;
- a retaining-ring groove on the 24 mm diameter, between bearing B and the
  impeller, 40 mm from the plane of the impeller force: take $K_f = 5.0$ and
  $K_{fs} = 3.0$, with the stresses based on the 24 mm diameter.

![CAD model of a pump shaft on two pillow-block bearings, with a V-belt pulley overhung at the left end and the impeller overhung at the right end; the belt pull and the impeller force point down; leaders mark the shoulder 25 mm from the pulley's center plane and the retaining-ring groove 40 mm from the impeller's center plane](figures/hw8-p2-pump-shaft.png)

*The pump shaft. The shoulder's 2 mm fillet is on the 20 mm side. CAD model
and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw8-p2-pump-shaft.step)).*

Which feature limits the shaft's fatigue life, and what is its fatigue factor
of safety?

## Problem 3: How large must the compressor shaft be? (20 points, about 12 minutes)

A single-cylinder air compressor is driven by V-belts from an electric motor.
Its crankshaft turns at constant speed in two main bearings, and the belt
pulley, which is also the flywheel, is overhung outboard of the drive-side
bearing. The belt pull and the pulley's weight add up to a steady radial
force of 2.2 kN that keeps its direction while the shaft turns. Between the
pulley and the crank, the torque in the shaft swings between 25 N m and
115 N m once per revolution, as the piston compresses air and then draws it
in; take the swing as in phase with the bending.

The critical section is the shoulder fillet between the pulley seat and the
drive-side bearing, 40 mm from the plane of the radial force, with the
stresses based on the smaller diameter $d$. For the fillet take $K_f = 1.55$
and $K_{fs} = 1.30$. The shaft is machined from AISI 1050 cold-drawn steel,
$S_{ut} = 690$ MPa and $S_y = 580$ MPa ([Table A-20, p. 1074][TA-20]). It
must have a design factor of 1.5 at 99 percent reliability and room
temperature, with no other Marin effects.

![CAD model of a compressor crankshaft's drive end: a flywheel pulley overhung outboard of the drive-side main bearing, the crank and connecting rod between the two main bearings, and the radial force pointing down at the pulley; a dimension of 40 mm runs from the plane of the force to the shoulder fillet between the pulley seat and the drive-side bearing](figures/hw8-p3-compressor-shaft.png)

*The compressor's crankshaft at its drive end. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw8-p3-compressor-shaft.step)).*

What diameter $d$ should the shaft have at the fillet? Choose from the stock
sizes 22, 25, 28, 30 and 32 mm.

## Problem 4: When should the team replace the race bike's axle? (30 points, about 20 minutes)

The rear axle of a BMX (bicycle motocross) race bike does not turn: the hub spins on bearings
around it, and the rider's weight bends it. A strain gauge at the axle's
critical section, converted to local stress with $K_f$ included, records three
kinds of stress cycle over one race weekend:

| Event | $\sigma_{\min}$ (MPa) | $\sigma_{\max}$ (MPa) | Cycles per weekend |
|---|---|---|---|
| landings off jumps | 60 | 470 | 150 |
| rhythm section | 40 | 380 | 1,200 |
| pedaling | 50 | 170 | 40,000 |

The axle is AISI 1045 cold-drawn steel, $S_{ut} = 630$ MPa and
$S_y = 530$ MPa. At the critical section $S_e = 220$ MPa with every Marin
factor applied, and $f = 0.862$. A cycle whose equivalent fully reversed
stress is below $S_e$ does no damage. Every weekend repeats the same mix. The
team retires an axle when its predicted damage sum reaches 0.5, half the value
at which Miner's rule predicts failure.

After how many race weekends should the team replace the axle? Work this
problem in the full structured format.

## Optional practice in Shigley

Sections to read for practice before you start (optional): Section 6-16
([§6-16, p. 359][S6-16]) on combined loading, Section 7-4
([§7-4, p. 392][S7-4]) on shaft design for stress, and Section 6-17
([§6-17, p. 363][S6-17]) on cumulative damage.

<!-- shigley-links -->
[C6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/234[data-uuid-679da4c52d0b4c5fbdbbf607afe27e8d]!/4
[S6-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4
[S6-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
