# Lab 10 model deliverable: FEA Studio, Project Lab 3 (Th Nov 5)

Instructor and TA key, the deliverable half. The facilitation key is [`lab-10-key.md`](lab-10-key.md). Lab 10 has no common model and no benchmark number, by design: every team analyses its own component from Lab 9. The deliverable on Canvas is one link to the team's committed work (10 points, due Thu Nov 5, 5:00 pm): each student's hot-spot prediction and the team's checkpoint log (`project/lab-10-checkpoint.md` in the team repository: setup log, convergence checkpoint with a trend call, first reconciliation row). This file shows what a complete, passing set looks like, continuing the Lab 9 illustration (the mixer crank shaft). The numbers are the kind a team should write, with their trail, not values to match.

## What a TA looks for

| What the link should show (one 10-point item, completion) | Full marks | Partial | Zero |
|---|---|---|---|
| 1. Hot-spot prediction P-1 to P-3 with the marked image, committed before the model runs | a marked image, a bracket (higher / within / lower than 25 percent) with a physical reason, one modeling choice named as the likely challenge | bracket without a reason, or no image | committed after the solve |
| 2. Setup log complete | material with E, ν and S_y; load and boundary conditions with the matches-Lab-9 boxes ticked or a deviation logged; all three sanity boxes honestly checked | a deviation unlogged | no log |
| 3. Convergence checkpoint committed | at least three runs with element counts and the checkpoint quantity, the percent change, and one of the three legal trend calls: converging (last change ≤ about 5 percent, mesh to freeze stated), still moving with a specific plan, or singular at a named feature with a geometric fix | two runs, or a trend call with no plan | "looks converged", or no table |
| 4. Pooled-table row and first reconciliation row | hand value and best FEA value are the same quantity at the same location, the signed percent difference, a front-runner cause if beyond about 25 percent | percentage computed between two different quantities | no row |

**Model answer to "concentration or singularity?"** (a good question to ask at the stations): "Our hot spot at the shoulder fillet is a physical stress concentration: the three runs read 318, 341 and 349 MPa at fillet element sizes of 0.5, 0.25 and 0.125 mm, a change of 7 percent then 2 percent, so it is settling toward a plateau, which a singularity never does." The two common weak answers: "it is a concentration because it is at a fillet" (location is not evidence; a sharp-cornered fillet stand-in is singular at the same place) and "it is converged because the colors look the same".

A "singular, with a named fix" checkpoint earns the same points as "converging". The sanity sweep is not optional: a unit slip sails through convergence.

---

# Hot-spot prediction, committed before the model runs: `project/lab-10-hotspot-studenta.md`

Committed 2:04 pm, Thu Nov 5.

**P-1.** Maximum von Mises at the shoulder where the Ø8 mm crank shaft steps down to the Ø6 mm worm stub, on the tension side of the bending. Driving feature: the 0.5 mm fillet. 

**P-2.** FEA higher by more than 25 percent. Reason: the Lab 9 hand calc is a nominal stress at the stub with no Kt applied yet, and the FEA resolves the fillet, so it will read the concentrated value, roughly Kt times the nominal, unless we model the fillet sharp, in which case it will be singular and read anything.

**P-3.** The most likely challenge is the inboard bearing modeled as a frictionless cylindrical support over the whole journal length: the real brass sleeve has clearance and touches on one side, which moves the reaction and the bending moment at the shoulder. Two sentences: it is the boundary condition we could least justify in Lab 9, and it sits 4 mm from the critical section.

# Checkpoint log (team 6): `project/lab-10-checkpoint.md`

**Model setup log**

| Field | Entry |
|---|---|
| Geometry deviations from the posted scope | Handle and knob removed; the load applied as a remote force at the handle's 60 mm arm. Fillet modeled at 0.5 mm ★ (measured from a clay impression at 0.4 to 0.6 mm). Worm thread not modeled; the stub carries the torque out as a moment on its end face. |
| Material used | Structural steel, E = 200 GPa, ν = 0.3, S_y = 250 MPa (the ★ course default until the hardness test). |
| Load applied / matches Lab 9? | 167 N at 60 mm from the axis as a remote force on the handle seat face, plus its 10 N·m torque reacted at the stub end face / ☑ Y |
| BCs applied / matches Lab 9? | Cylindrical supports at the two journals, radial only, rotation free; axial fixed at one journal end face / ☑ Y |
| Sanity sweep | deformed shape ☑ (the shaft bends toward the handle load and twists); reactions balance ☑ (167 N and 10 N·m returned at the journals and the stub); displacement plausible ☑ (0.04 mm at the handle seat, tens of microns for steel at this load) |

**Convergence checkpoint** (quantity: maximum von Mises at the shoulder fillet, scoped to the fillet face)

| Run | Elements | Checkpoint quantity (MPa) | % change vs. previous |
|---:|---:|---:|---:|
| 1 (default, 1 mm body) | 14 200 | 262 | n/a |
| 2 (0.5 mm on the fillet) | 21 800 | 318 | +21 |
| 3 (0.25 mm) | 34 500 | 341 | +7.2 |
| 4 (0.125 mm) | 58 900 | 349 | +2.3 |

Trend call: ☑ converging. Mesh to freeze for P4: 0.25 mm on the fillet, 1 mm body, since the last change is 2.3 percent and the next halving costs 70 percent more elements for less than that. Hot-spot location versus the team's P-1 predictions: at the shoulder fillet, tension side, as all three of us predicted. **Committed at:** 2:29 pm.

**First reconciliation row**

| Hand calc (Lab 9) | Best FEA value | % difference | Front-runner cause |
|---:|---:|---:|---|
| σ′ at the Ø6 stub, nominal, no Kt: 472 MPa | 349 MPa at the fillet, scoped | −26 | The two are not the same quantity: the hand value is a nominal at the stub with the torque and bending both at their full section values; the FEA reads the fillet peak, which sits at the shoulder where the bending moment is smaller than at the bearing the hand calc used. Recompute the hand value at the shoulder station with Kt before the next row. |

Pooled-table row: crank shaft, von Mises at the shoulder fillet, converging, −26 percent.

**A-1 (Student A).** The hot spot was where I predicted, at the fillet on the tension side. My P-2 bracket was wrong: I expected FEA higher by more than 25 percent because of the fillet concentration, and it read lower, because the hand calc's bending moment was taken at the bearing, 4 mm from the shoulder, and the shaft's moment falls off fast there; my reason survives once the two values are at the same station. **A-2 (team).** Converging: freeze 0.25 mm at the fillet with the 1 mm body for the P4 runs; the 2.3 percent change from the finest run is our stated discretization uncertainty. **A-3 (team).** Model description for P3: a stepped round shaft, Ø8 to Ø6 mm over a 0.5 mm fillet, 90 mm long, with the handle removed and its 167 N load applied as a remote force at a 60 mm arm on the handle seat face and the 10 N·m torque reacted as a moment on the stub end face; structural steel at E = 200 GPa, ν = 0.3, S_y = 250 MPa as the course default pending a hardness test; cylindrical supports at the two journals, radial only, one journal fixed axially; quadratic tetrahedra, 1 mm body with 0.25 mm on the fillet, 34 500 elements, chosen from a four-run ladder whose last change was 2.3 percent.
