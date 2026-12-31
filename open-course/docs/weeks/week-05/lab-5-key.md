# Lab 5 key

For [Lab 5](lab-5.md). Models: the notched rod, $D = 24$ mm, $d = 20$ mm,
groove radius $r = 2$ mm, 150 mm long, $F = 10$ kN; and the perpendicular
beams, 20 mm square, with a sharp inside corner and 1,000 N along the arm.
Structural steel ($K_t$ does not depend on it).

## Reference numbers

| Quantity | Hand | Ansys Workbench, Fall 2026 | CalculiX, independent check |
|---|---:|---:|---:|
| Nominal stress on the net section, $\sigma_0$ | 31.8 MPa | | |
| Peak axial stress at the groove root | 70.0 MPa ($K_t$ of 2.2 from the chart) | 73.8 MPa, settled at 2 percent | 73.8 MPa, finest of five meshes |
| $K_t = \sigma_{\max}/\sigma_0$ | about 2.2 (chart) | 2.32 | 2.32 |
| Peak at the sharp corner | none: the exact stress is infinite | rises at every loop | 9.6, 11.0, 13.3, 14.0, 17.1 MPa as the element size halves from 2 to 0.125 mm |

**Hand values.**

1. $\sigma_0 = \dfrac{F}{\pi d^2/4} = \dfrac{10\,000\ \text{N}}{\pi (20\ \text{mm})^2/4} = 31.8\ \text{MPa}$
2. $r/d = 2/20 = 0.10$ and $D/d = 24/20 = 1.2$, between the printed curves
   for 1.15 and 1.5 in Figure A-15-13: $K_t$ of about 2.2. Accept readings
   from 2.1 to 2.3.
3. The chart's peak, $K_t \sigma_0 = 2.2 \times 31.8 = 70.0$ MPa.

[check_lab5.py](../../labs/checks/check_lab5.py) recomputes every number on
this page and the handout.

**The Fall 2026 run.** A teaching assistant's
[recorded test run](https://www.youtube.com/watch?v=tsPnQYCChC4) of the lab's setup settled at
73.825 MPa on its last loop: $K_t = 73.825/31.831 = 2.32$, which is 5.4
percent above a chart reading of 2.2. Two reference solves at 30 kN gave
2.333; $K_t$ is a ratio, so the load does not change it.

**The CalculiX check.** [ccx_lab5_notched_rod.py](../../labs/checks/ccx_lab5_notched_rod.py)
models the rod as axisymmetric, with quadratic quadrilaterals (CAX8), one end
fixed and the 10 kN as a uniform traction on the other, for five meshes from
0.4 mm to 0.025 mm at the groove. The peak goes 73.98, 73.87, 73.83, 73.81,
73.81 MPa, each change under 0.2 percent, and settles at $K_t = 2.32$, 0.02
percent below the Ansys run. Checked a second way: the shank far from the
groove reads 22.10 MPa, which is $F/(\pi D^2/4)$, and the axial force
integrated across the net section is 9,993 N against 10,000 N. The
axisymmetric quadrilaterals approach the peak from above and the Ansys
tetrahedra from below; what both histories share is a change that shrinks.

[ccx_lab5_sharp_corner.py](../../labs/checks/ccx_lab5_sharp_corner.py) meshes
the perpendicular beams with quadratic tetrahedra (C3D10), graded down to an
element size $h$ along the corner edge, with the as-taught supports and load.
The largest von Mises stress on the edge rises at every halving of $h$, by
14, 21, 5 and 22 percent, and no change falls under 2 percent. In linear
elasticity the stress near a sharp 90 degree inside corner grows without
bound as the distance to the corner shrinks, roughly as that distance to the
power $-0.46$, so every refinement finds a higher peak.

![Two plots of peak stress against element size, the size halving from left to right. Left, the groove: 73.98, 73.87, 73.83, 73.81 and 73.81 MPa as h goes from 0.4 to 0.025 mm, a flat line just above the dashed chart value of 70.0 MPa. Right, the sharp inside corner: 9.6, 11.0, 13.3, 14.0 and 17.1 MPa as h goes from 2 to 0.125 mm, higher at every step.](../../labs/figures/lab05-convergence-histories.png)

*Peak stress against element size in the two CalculiX checks. The groove's
peak (left) settles; the corner's (right) rises at every halving. Drawn by
[make_lab05_figures.py](../../labs/figures/make_lab05_figures.py).*

## The screenshots and sentence 1

Screenshot 1 shows a history whose last change is under the criterion, and
sentence 1 gives a net-section $K_t$ from 2.2 to 2.4 against a chart reading
from 2.1 to 2.3, with the percent difference taken with the chart as the
reference (5.4 percent for the Ansys run against 2.2). Screenshot 2 shows the
peak at the groove root with the whole rod in frame and the legend readable.
Screenshot 3 shows a history that rises at every loop.

## The decision: acceptable answers

**Sentence 3.** Full marks need the last change in percent, the criterion and
the scoping, and one reason they make the number a result: the changes shrank
from loop to loop, the peak sits at the groove root where the loop refined, or
the $K_t$ is close to the chart. Either criterion earns the row: the 2 percent
the tutorial uses, or a tighter one with more loops, reported with how far the
peak moved (about a percent or less). An example, with an illustrative last
change:

> The groove's peak is a result: the last loop changed it by 0.4 percent,
> under the 2 percent criterion, the changes shrank at every loop, and the
> result was scoped to the groove face, where Screenshot 2 puts the peak.

"Ansys said it converged", with no number and no scoping, earns at most 1 of
the 2 points. A peak read from a result on the whole body earns none.

For discussion after the lab: a coarse mesh reads 120 MPa and a refined one
158 MPa. Which do you believe? Neither yet: refine once more, and accept the
value when the change from the previous mesh falls under a stated threshold.
Closeness to a number you already expect is not a stopping rule, and neither
is averaging two meshes.

**Sentence 2.** A sharp inside corner has no radius, linear elasticity gives an
infinite stress there, and so every refinement reports a higher peak. A real
part has a radius at that corner, a fillet or at least the edge left by the
cutting tool. To get a number, model the real radius (the optional start file
[`lab05-tee-fillet.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-tee-fillet.step)
has the same kind of corner with a 3 mm fillet), or take the nominal stress
and a chart $K_t$ for that radius.

## Common errors

- **$K_t$ near 3.3:** the peak divided by the gross-section stress,
  $F/(\pi D^2/4) = 22.1$ MPa, instead of the net section: $73.8/22.1 = 3.34$.
- **$K_t$ well below 2.2:** the result left on all bodies, or a loop stopped
  after the default mesh, which reads far below the settled peak.
- **A corner that "converges":** the result was not scoped to the corner edge,
  or was scoped to a face a few elements away. Ask to see the scoping.
- **The force typed as 10 instead of 10 000 N:** every stress a thousand
  times too small, so the peak is near 0.07 MPa, and dividing it by the hand
  value of 31.8 MPa gives a $K_t$ near 0.002, which catches it.
- **Refining the corner until the number looks right.** Any peak from that
  history is set by the last mesh, not by the part.

Scoping a result away from a sharp edge comes back in
[Lab 8](../week-08/lab-8.md), at the keyseat.
