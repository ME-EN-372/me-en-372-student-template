# Homework 8: combined-loading fatigue, shaft design and cumulative damage

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It covers Lectures 23 to
25: von Mises alternating and midrange stresses, checking and sizing a shaft
for fatigue, and Miner's rule. Use the modified Goodman line for fatigue
throughout, as the lectures do.

**What every problem must show (required).** A sketch of the part with the
loads at the section you check; the governing equations written in symbols
before numbers go in; the answer boxed, with units; and a one-line sanity
check. **Problem 4 must be worked in the full structured format:** Given,
Find, Sketch, Assumptions, Equations, Solve, Sanity check.

Every equation you need is in Shigley Chapters 6 and 7 and on the
[L23](l23-combined-fatigue.md), [L24](l24-shaft-fatigue-design.md) and
[L25](l25-miners-rule.md) pages; the [notation page](../../course/notation.md)
lists the symbols. Each problem's points are in its heading; corrections to
graded work are each instructor's policy, as the
[syllabus](../../course/syllabus.md) says.

## Problem 1: Will the breaker bar's shank crack? (25 points, about 15 minutes)

A tire shop's L-shaped breaker bar has a solid shank 16 mm in diameter. The
shank runs 150 mm from the shoulder at the drive head to the bend, and the
handle runs 300 mm from the shank's axis to the middle of the grip. To loosen
each wheel nut, a technician pulls down on the grip, perpendicular to the
plane of the bar, from 0 up to 300 N and back to 0. The direct shear from the
pull is small; leave it out.

At the shoulder the shank is machined AISI 1045 cold-drawn steel,
$S_{ut} = 630$ MPa and $S_y = 530$ MPa
([Shigley Table A-20, p. 1074][TA-20]), with $S_e = 218$ MPa including every
Marin factor. The shoulder is well rounded: $K_f = 1.7$ and $K_{fs} = 1.5$.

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

## Problem 3: How large must the hoist shaft be? (20 points, about 12 minutes)

A small hoist has its rope drum keyed to the end of the gearbox output shaft,
overhanging the gearbox. The rope pulls straight down with 5.0 kN from a drum
of 120 mm pitch diameter while the drum turns at constant speed, and the pull
keeps its direction while the shaft turns. The worst position for the rope is
at the outer flange, 70 mm outboard of the inboard end of the keyseat; check
the shaft at that end of the keyseat. Neglect the weight of the drum. The bearing seats inside the
gearbox are checked separately.

The keyseat is end-milled: take $K_f = 2.14$ and $K_{fs} = 3.0$
([Table 7-1, p. 398][T7-1]). The shaft is machined from AISI 1050
cold-drawn steel, $S_{ut} = 690$ MPa and $S_y = 580$ MPa, at 50 percent
reliability and room temperature, with no other Marin effects. The design
factor of safety is 2.0.

![CAD model of a hoist drum overhanging a gearbox housing on the end of its output shaft, with the rope hanging down from the outer flange; a dimension of 70 mm runs from the inboard end of the keyseat to the rope](figures/hw8-p3-hoist-drum.png)

*The hoist drum on its shaft. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw8-p3-hoist-drum.step)).*

What diameter should the shaft have at the keyseat? Choose from the stock sizes
40, 42, 45, 48 and 50 mm.

## Problem 4: When should the team replace the race bike's axle? (30 points, about 20 minutes)

The rear axle of a BMX (bicycle motocross) race bike does not turn: the hub spins on bearings
around it, and the rider's weight bends it. A strain gauge at the axle's
critical section, converted to local stress with $K_f$ included, records three
kinds of stress cycle over one race weekend:

| Event | $\sigma_{min}$ (MPa) | $\sigma_{max}$ (MPa) | Cycles per weekend |
|---|---|---|---|
| landings off jumps | 60 | 470 | 150 |
| rhythm section | 40 | 380 | 1,200 |
| pedaling | 50 | 170 | 40,000 |

The axle is AISI 1045 cold-drawn steel, $S_{ut} = 630$ MPa and
$S_y = 530$ MPa. At the critical section $S_e = 220$ MPa with every Marin
factor applied, and $f = 0.862$. Every weekend repeats the same mix. The team
retires an axle when its predicted damage sum reaches 0.5, half the value at
which Miner's rule predicts failure.

After how many race weekends should the team replace the axle? Work this
problem in the full structured format.

## Optional practice in Shigley

Worked examples with answers, for practice before you start (optional): the
combined-loading examples in [§6-16, p. 359][S6-16], the shaft examples in
[§7-4, p. 392][S7-4], and the cumulative-damage examples in
[§6-17, p. 363][S6-17].

<!-- shigley-links -->
[S6-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4
[S6-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[T7-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/8[data-uuid-c95c6a41d85446cda0cdfad764471f38]/26[data-uuid-c6d586a3282b4b838e7c85e0bc07ab8d]/2[data-uuid-e3b4241f4f934700a15ed4c2e174a153]
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
