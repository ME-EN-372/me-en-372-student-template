# Lab 9 model deliverable: Analysis Studio, Project Lab 2 (Th Oct 29)

Instructor and TA key, the deliverable half. The facilitation key is [`lab-09-key.md`](lab-9-key.md). Lab 9 has no FEA writeup: the deliverable is each student's committed nomination, the team's posted scope worksheet (`labs/lab-09/scope.md` in the P3 folder) with its critique block and scope check, and the exit question, submitted by Mon Nov 2, 5:00 pm. This file shows what a complete, passing set looks like. The component below is an illustration (the crank shaft of a hand-crank mixer); every team's will differ, and the numbers are the kind of numbers a team should write, with their sources, not values to match.

## What a TA looks for

| Rubric row (10 pts, completion) | Full marks | Partial | Zero |
|---|---|---|---|
| 1. Nomination P-1 to P-3 with the FBD sketch, committed before the huddle (3) | one component, material with evidence, the four tests answered, an FBD with a load magnitude and its physical reasoning, a failure-mode hypothesis naming a criterion and a feature | FBD present but the load is "assume 100 N" | committed after the huddle, or no FBD |
| 2. Scope worksheet complete (2) | every field filled; guessed inputs star-flagged; 3 to 5 dimensions with units on a dimensioned sketch; hypothesis and a first factor of safety with the strength's source | dimensions without a sketch, or a factor of safety with an unsourced strength | no worksheet |
| 3. Critique given (2) | at least two substantive, named findings on the partner team's sheet, on loads, boundary conditions, idealization or strength sources | "looks good" style findings | none |
| 4. Scope worksheet posted with all five criteria answered (2) | committed to the P3 folder before leaving; load justified in writing, boundary conditions match the hardware, idealization stated, stress and factor of safety with the strength sourced, critique block with written responses | posted with one criterion unanswered and a written conditional fix | not posted |
| 5. Exit question on Canvas (1) | the physical reasoning behind the load magnitude, and the assumption most likely wrong | | not answered |

**Exit-question model answer:** "Our load is the 10 N·m one-hand wrist torque the course states as a classroom bound, applied at the crank handle as the worst case a user can produce. The assumption most likely wrong is that the torque is steady: a user who stalls the beaters in stiff dough and jerks the handle applies an impact the static number does not cover." The two common weak answers: a number with no source ("we assumed 20 N"), and naming an assumption that is not in the reasoning ("the material might be different").

**On the factor of safety:** a rough number with a traced reasoning trail passes; a precise number with an invented strength does not. Values well below 1 are not automatically errors (a misuse or stall case can be correct) and values above about 20 usually mean the load case is not the governing one; ask, do not veto, and never coach a load until n looks comfortable.

---

# Nomination, committed before the huddle: `labs/lab-09/nomination-studenta.md`

Committed 2:06 pm, Thu Oct 29.

**P-1.** Crank shaft of the hand-crank mixer. Material: low-carbon steel, best guess; evidence: magnetic, bright zinc plating, a file skates on it less than on the beater shafts. Four tests: (1) load-bearing, yes, it takes the whole hand input; (2) measurable, yes, a plain Ø8 mm shaft with a 60 mm handle arm; (3) interesting stress state, yes, torsion plus bending at the bearing; (4) idealizable, yes, a round shaft in a plain bearing with an offset load.

**P-2.** FBD: the shaft alone, handle force F at the end of the 60 mm arm, reacted at the two housing bearings 30 mm apart; the torque F × 60 mm goes on into the worm. Load magnitude: 10 N·m, the course's stated classroom bound for a one-hand wrist torque on a handle, used as the worst case; that puts F = 10 000/60 = 167 N at the handle. Loading type at the critical section: combined torsion and bending at the inboard bearing. 

**P-3.** Ductile steel, static: distortion energy against S_y governs; the feature to watch is the shoulder where the Ø8 shaft steps down to the Ø6 worm stub, a fillet we have not measured yet.

# Scope worksheet (team 6): `labs/lab-09/scope.md`

| Field | Entry |
|---|---|
| Chosen component (+ dissent, if any) | Crank shaft. Student B nominated the worm wheel; dissent recorded: the wheel's plastic and load path are harder to bound. |
| Material + evidence | Low-carbon steel, zinc plated; magnetic, plating, file test. Strength: S_y = 250 MPa taken as the course default for an unidentified mild steel (the lowest plausible value in the family), ★ until a hardness test. |
| Idealized geometry class | Shaft: round, stepped, simply supported at two plain bearings, overhanging handle. |
| Load case: magnitude + physical justification | 10 N·m at the handle, the stated classroom bound for a sustained one-hand wrist torque; F = 167 N at the 60 mm arm. Governing case: the user stalls the beaters and keeps pushing. |
| Boundary conditions (support type, location, why realistic) | Two plain bearings 30 mm apart modeled as simple supports (radial only, rotation free): a brass sleeve cannot carry a moment. The worm end carries the torque out; modeled as a torque reaction, not a fixed end. |
| Critical dimensions (3-5, with units; ★ = guessed) | shaft Ø8.0 mm; stub Ø6.0 mm; handle arm 60 mm; bearing spacing 30 mm; shoulder fillet 0.5 mm ★ (calipers cannot reach it). Dimensioned sketch attached. |
| Critical section + governing feature | The shoulder to the Ø6 stub at the inboard bearing: largest bending moment and the full torque, with a fillet. |
| Failure-mode hypothesis + criterion | Ductile static yield, distortion energy against S_y; fatigue is the second question (the handle turns thousands of times) and needs Kf at the fillet. |
| First-pass stress at critical section / first FoS | At the Ø6 stub: T = 10 N·m, τ = 16T/(πd³) = 236 MPa; M = 167 N × 30 mm = 5.0 N·m, σ = 32M/(πd³) = 236 MPa; σ′ = √(236² + 3 × 236²) = 472 MPa before any Kt / n = 250/472 = 0.53 ★ |

The factor of safety below 1 is not treated as an error: it is the stall case at the classroom bound, and the shaft in the product has not failed in normal use, so either the real hand torque is well under 10 N·m or the steel is stronger than the default; both are noted for P3 rather than adjusted away.

**Critique block (team 3, reviewers named):**

| Reviewer finding | Owner response |
|---|---|
| 1. (R. Reviewer) The 10 N·m bound is for a handle you can wrap a hand round; the mixer crank is a knob you push with fingers, so the real bound is lower. Measure it with the bathroom scale and a lever. | Accept: measurement planned before P3; the 10 N·m stays as the upper bound until then. |
| 2. (S. Reviewer) The inboard bearing is a plastic boss, not a brass sleeve; it may deflect enough to move the critical section outboard. | Rebut in part: the sleeve is brass (we showed them), but the boss it sits in is plastic; noted as an idealization to state. |
| 3. (R. Reviewer) S_y = 250 MPa has no source. | Accept: flagged ★, hardness test requested from the shop. |

**Scope check:** all five criteria answered above ☑ Yes. Posted to the P3 folder at 2:41 pm.

**A-1 (Student A).** The team chose my nominee; the strongest finding against it was the load bound (finding 1), answered by keeping 10 N·m as the upper bound and adding a measurement before P3. **A-2 (team).** ★ S_y: hardness test in the shop, converted through Shigley Table A-23 class values. ★ fillet 0.5 mm: cast it in modeling clay and measure the impression, or photograph against a scale. **A-3 (team).** P3 skeleton: idealization, a stepped round shaft on two simple supports with an overhanging handle load and a torque reaction at the worm; load case, 10 N·m at the handle as the stall bound, with a measured value to replace it; hand-calc sequence: reactions, M and T at the shoulder, nominal σ and τ, Kt from Table A-15-8 and A-15-9 at r/d = 0.083 and D/d = 1.33, von Mises, n; the FEA question for Lab 10: does the shoulder fillet's stress concentration push the stub past yield at the stall torque?
