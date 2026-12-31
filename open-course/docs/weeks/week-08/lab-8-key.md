# Lab 8 key

For [Lab 8](lab-8.md). Model: the start file
[`lab08-keyseat-shaft.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-keyseat-shaft.step), a
steel shaft stepped from 32 mm to $d = 25$ mm, with an end-milled keyseat in
the 25 mm section 8 mm wide, 4 mm deep and 32 mm long (rounded ends of 4 mm
radius, centered 50 mm from the free end) and floor fillets of $r = 0.5$ mm. $T = 60$ N m on the 25 mm end face, the 32 mm end
face fixed, $E = 200$ GPa, $\nu = 0.3$, $S_{ut} = 600$ MPa.

## Reference numbers

Peak maximum shear stress on the keyseat's floor fillets, from a result scoped
to those faces, quadratic tetrahedra, 3 mm elements away from the keyseat:

| Fillet element size | Ansys Workbench, August 2026 draft | $K_{ts}$ | CalculiX, independent check | $K_{ts}$ |
|---|---:|---:|---:|---:|
| 3 mm, no refinement | 45.13 MPa (9 960 elements) | 2.31 | 41.87 MPa (14 552 elements) | 2.14 |
| 0.30 mm | 48.48 MPa (29 040 elements) | 2.48 | 47.95 MPa (23 964 elements) | 2.45 |
| 0.20 mm | 48.72 MPa (45 773 elements) | 2.49 | 48.71 MPa (37 212 elements) | 2.49 |
| 0.133 mm | not run | | 47.95 MPa (73 353 elements) | 2.45 |

The Ansys values are the reference run made for the August 2026 draft of
this lab, recorded in the draft's model write-up; the
[course video](https://www.youtube.com/watch?v=2GMW66gFWfc) refines it on
screen. They are not class results: the Fall 2026 class ran a different Lab 8,
an engine piston in fatigue.

The 3 mm rows differ by 7 percent because a 3 mm element cannot resolve a
0.5 mm fillet, so each reading depends on where a mesher puts its nodes; once
the fillet is refined the two solvers agree within about 1 percent.

| Quantity | Hand | Ansys Workbench, August 2026 draft | CalculiX |
|---|---:|---:|---:|
| Nominal shear stress on the 25 mm section, $\tau_0$ | 19.56 MPa | within 0.05 percent, away from the keyseat | 19.57 MPa between the step and the keyseat |
| $K_{ts}$ | 3.0 (table) | 2.49 | 2.45 to 2.49 |
| Peak at the fillet | 58.7 MPa (table) | 48.72 MPa | 47.95 to 48.71 MPa |
| $K_{fs}$ with $q_s = 0.7$ | 2.40 (table) | 2.04 | 2.02 to 2.04 |

**Hand values.**

1. $\tau_0 = \dfrac{16T}{\pi d^3} = \dfrac{16(60\,000\ \text{N mm})}{\pi (25\ \text{mm})^3} = 19.56\ \text{MPa}$
2. Table of first estimates (§7-4): $K_{ts} = 3.0$ for an end-milled keyseat in torsion at
   $r/d = 0.02$, so $\tau_\max = 3.0(19.56) = 58.7$ MPa.
3. Notch sensitivity in shear from the chart in §6-10 at $r = 0.5$ mm and
   $S_{ut} = 600$ MPa: $q_s \approx 0.7$ (accept a legible reading from 0.65 to
   0.75). $K_{fs} = 1 + 0.7(3.0 - 1) = 2.40$ with the table's $K_{ts}$, and
   $K_{fs} = 1 + 0.7(2.49 - 1) = 2.04$ with the model.
4. Percent difference, with the table's value as the hand value:
   $100\,\lvert 2.49 - 3.0 \rvert / 3.0 = 17.0$ percent, the model below the
   table. The $q_s$ step scales only $K_{ts} - 1$, so the gap in $K_{fs}$ is $q_s$
   times the gap in $K_{ts}$: $2.40 - 2.04 = 0.36 \approx 0.7(0.51)$, a
   difference of about 15 percent.

The CalculiX run is [ccx_lab8_keyseat.py](../../labs/checks/ccx_lab8_keyseat.py):
the start file meshed by gmsh in quadratic tetrahedra (C3D10), graded from
3 mm down to the fillet size on the four floor-fillet faces, the 25 mm end face
tied to a rigid body carrying the 60 000 N mm moment. The reaction
moment at the fixed face is 60 000 N mm. The hand values are recomputed by
[check_lab8.py](../../labs/checks/check_lab8.py).

## Where the peak sits, and why the model reads below the table

**Location.** On the floor fillets along the straight sides of the keyseat,
highest at mid-length and the same on both sides, falling toward the rounded
ends: in the CalculiX run about 48 MPa at mid-length and at most 42 MPa on the
rounded ends. Mid-length is farthest from both ends, where the section is most
like a long keyseat. A pair that reports "on the floor fillet" is right;
mid-length on the straight part is the full answer.

**The gap to 3.0 is not the mesh.** Two solvers agree within about 1 percent,
and from 0.30 mm on the readings change by under 2 percent from mesh to mesh.
A second way: the same cross section solved as two-dimensional torsion (a
keyseat long enough that its ends do not matter, in the same script) gives
$K_{ts} = 2.57$, so the short length of this keyseat lowers the model's value
by only 3 to 5 percent. The rest is the table: Shigley's 3.0 is a rounded first
estimate for end-milled keyseats in general, and the factor depends on the
keyseat's width, depth and fillet. Accept any cause that names a geometric
difference between this keyseat and the table's, says which way it moves the
factor, and does not blame the mesh after a converged ladder.

## The decision: acceptable answers

**Settled.** Both reference runs meet a 3 percent tolerance from 0.30 mm on
(Ansys $+0.5$ percent from 0.30 to 0.20 mm; CalculiX $+1.6$ then $-1.6$
percent). A reading that wanders by a percent or two, rather than climbing, is
settled: the wander comes from the unstructured mesh. The jump from the 3 mm
mesh is large ($+7.4$ percent in Ansys), which is why one refinement is not
enough. A pair that reports the 3 mm value, or refines once, does not earn the
settled part.

**Which $K_{ts}$.** Each of these earns full marks with its reasons:

- **The table's 3.0:** conservative; the fillet an end mill leaves is seldom
  specified or inspected, so the model's exact 0.5 mm radius may not be the
  part's; a fatigue failure of a shaft is costly.
- **The model's 2.49:** converged, and it is this keyseat; acceptable when the
  pair says the fillet radius would be specified on the drawing and inspected.
- **A value between**, or the model's value with a stated margin, with the
  reason.

What does not earn the row: a choice with no reason; calling the model "more
accurate" without the convergence evidence; carrying $K_{ts}$ rather than
$K_{fs}$ into the fatigue check. An overestimated $K_{ts}$ is the conservative
error for fatigue; an underestimated one predicts a longer life than the shaft
has.

## Figure 1 and the explanation

Full marks need the scoped plot zoomed until the fillet's colors are readable,
the probed peak labeled with its value, and an explanation that puts the peak
on the floor fillet at mid-length and names a specific reason for the gap to
the table (above).

## Common errors

- **Reading von Mises instead of maximum shear.** The fillet is in pure shear,
  where von Mises is $\sqrt{3}$ times the maximum shear: about 84 MPa and a
  "factor" near 4.3.
- **Dividing by a net-section nominal.** On a 21 mm diameter ($25 - 4$ mm),
  $16T/(\pi d^3) = 33.0$ MPa and the same peak gives 1.48. A smaller section
  carries a larger nominal, so this lowers the factor; it never raises it.
- **Reading the overall maximum.** The step's inside corner is sharp in the
  start file, so once the mesh there is refined the largest value in the model
  moves to it: in CalculiX about 26 MPa with 3 mm elements there, then 34, 61
  and 86 MPa at 1, 0.3 and 0.1 mm. It never settles, as the corner in
  [Lab 5](../week-05/lab-5.md) did not. The supports are quiet (the 32 mm
  section carries only 9.33 MPa), but they are not the comparison either.
- **The torque typed as 60 instead of 60 000 N mm:** every stress a thousand
  times too small, $\tau_0 = 0.0196$ MPa.
- **Stopping at the 3 mm mesh:** 2.31 in Ansys, low by 7 percent, and the peak
  may not even be on the fillet.
- **Treating agreement with the table as the goal.** A converged model is the
  better number for this keyseat; the decision is whether the part will match
  it.
