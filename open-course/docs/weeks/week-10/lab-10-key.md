# Lab 10 key

For [Lab 10](lab-10.md). Every team models its own component, so there is no
common answer and no benchmark number to steer a team toward. A team's own
numbers are checked against its Lab 9 scope (`labs/lab-09/scope.md` in the team
repository). This key gives what full marks need, the acceptable answers to the
decision, an example checkpoint from a real run, common errors, and the running
order.

## What full marks need

| Row | Full marks | Half | Nothing |
|---|---|---|---|
| Prediction (2) | A marked image, a band (more than 25 percent above, within 25 percent, more than 25 percent below) with a physical reason, committed before the first solve, and the sentences on how it turned out | No reason, or no image | Committed after the first solve |
| Setup (2) | $E$, $\nu$ and strength with sources; the load and supports matching the scope, or each deviation with its reason; all three checks recorded | A deviation with no reason, or a check missing | No setup table |
| Convergence (4) | Three meshes, each a systematic refinement, with element size, element count, the quantity and each change; a trend call with its plan or fix | Two meshes, or a call with no plan or fix | "Looks converged", or no table |
| Comparison (2) | A tolerance with its reason written before the comparison, the same quantity at the same location on both sides, the signed $\Delta_\%$, and a cause named beyond about 25 percent | $\Delta_\%$ between two different quantities, or no tolerance written first | No comparison |

"Singular at the shoulder corner; fix: model the measured 0.5 mm fillet"
earns the same four points as "converging". The work matures in P3 and P4.

## The decision: acceptable answers

**The quantity.** Acceptable: a stress over a named region at least one wall
thickness from any sharp inside corner, point load or fixed edge; a stress at a
modeled fillet whose radius is measured or stated with a range; a displacement
at a named point; a reaction that statics alone does not fix. Not acceptable:
"the maximum von Mises stress" with no location, which almost always sits on a
support or a load, or a reaction statics fixes, which every mesh gets right.

**The call.** Converging, still moving and singular are all acceptable when
the table supports them. A real stress concentration settles toward a value as
the mesh is refined; a singularity climbs at every refinement while the rest of
the part settles. Location alone is not evidence: a fillet modeled as a sharp
corner is singular at the same place a real fillet concentrates stress.

**The comparison.** The tolerance comes first, with a reason (P3 hands it in);
one written after the comparison earns half. Expect about half the teams
outside 25 percent on the first try. The usual causes, in order: supports that differ from the hand
calculation's, $K_t$ applied in one model and not the other (or in both), a
load spread differently, a singularity, a unit slip. Naming one is enough
here; P4 tests it.

## An example checkpoint that passes

A team chose the steel crank arm of a hand-crank pencil sharpener, the arm the
partner team asked about in the [Lab 9 key](../week-09/lab-9-key.md#an-example-scope-that-passes):
a bar 8 mm wide in the plane of rotation and 3 mm thick, pressed onto the shaft
at its root, with the knob's measured 60 N acting 40 mm from the root. The
team modeled it as a cantilever, the root face fixed and the 60 N spread
over the end face at the knob's force line, in steel with $E = 200$ GPa and
$\nu = 0.3$. The numbers below are from
[ccx_lab10_crank_arm.py](../../project/ccx_lab10_crank_arm.py), a CalculiX run
of that model on quadratic hexahedral elements; an Ansys run of the same model
should agree to within a few percent.

**The quantity.** The hand calculation's critical section is the root, where
$\sigma = Mc/I = 75.0$ MPa, but the model's root is a fixed face, and the edge
of a fixed face is singular. The team read the bending stress $\sigma_x$ on the
tension face at $x = 8$ mm instead, one section depth from the root, where the
hand value is $\sigma = 60.0$ MPa, and kept the root's largest von Mises stress
beside it to show why. Its tolerance, written first: 5 percent, because
beam theory is close to exact on a straight bar of constant section away from
its ends.

| Mesh | Element size | Elements | $\sigma_x$ at $x = 8$ mm | Change | Von Mises at the root's tension corner | Change |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 mm | 160 | 60.0 MPa | | 72.7 MPa | |
| 2 | 1 mm | 1280 | 60.0 MPa | 0.03 percent | 91.4 MPa | 20 percent |
| 3 | 0.5 mm | 10 240 | 60.0 MPa | 0.00 percent | 117.5 MPa | 22 percent |

The corner is the edge of the fixed face on the tension side. On the finest
two meshes it is also the largest von Mises stress in the model; on the
coarsest, the largest (76.9 MPa) sits one element in from the root.

**The trend call.** Converging at $x = 8$ mm; singular at the root corner,
where the stress climbs at every halving and never settles. The fix is not a finer
mesh: the real root is a pressed joint with some give, so P3 reads the stress
away from the root and states the root as a modeling limit.

**The checks.** The reactions are 60.0 N and 2400 N mm, equal and opposite to
the scope's 60 N and its moment about the root, $FL$. The end of the arm
moves 0.0511 mm, against $FL^3/(3EI) = 0.0500$ mm from beam bending plus 0.0016 mm
from shear: tens of micrometers, plausible for steel under a hand load.

**The comparison.** $\Delta_\% = 0.0$ percent at $x = 8$ mm, inside the
5 percent. A cantilever's moment at any section is fixed by statics, whatever
the root's stiffness, and a straight bar of constant section away from its
ends is the case beam theory describes exactly, so this is the agreement to
expect. A component with a fillet, a hole or a part held in more than one
place will not agree this closely, and P4 asks why.

## Common errors

- **A unit slip that converges.** Lengths in meters against millimeters, or
  pascals against megapascals, move a stress by $10^3$ or $10^6$; pounds-force
  entered as newtons moves it by 4.45, which can pass for a modeling
  difference. The reactions balance whatever load was typed, so compare them
  with the scope's load in newtons; a modulus or a geometry in the wrong units
  shows in the displacement, against a hand estimate.
- **$K_t$ counted twice.** A hand value with $K_t$ compared with a model that
  resolves the fillet, then multiplied by $K_t$ again.
- **The load or a support on a point or an edge,** which makes its own peak.
- **The portrait model:** every rib, draft angle and logo kept, which costs the
  session in meshing. Model the posted idealization; a feature can be added
  back in P4 to see whether it matters.
- **Supports that quietly differ from the scope.** The setup table asks for
  each deviation and its reason.

## Running the session

| Time | Phase | If running late |
|---|---|---|
| 0 to 5 min | Predictions, alone, committed | Never cut |
| 5 to 18 min | Geometry, material, load and supports from the scope, first solve and the three checks | A team with no geometry builds the idealization from simple solids in the first two minutes |
| 18 to 30 min | Three meshes and the trend call; teaching assistants go table to table from minute 20, two minutes each | Accept "still moving" with a plan |
| 30 to 35 min | The comparison row; ask each team for its $\Delta_\%$ and cause, a snapshot only | Read the $\Delta_\%$ column aloud in a minute |
| 35 to 50 min | Further refinement, local sizing or the geometry fix; commit | Never cut the commit |
