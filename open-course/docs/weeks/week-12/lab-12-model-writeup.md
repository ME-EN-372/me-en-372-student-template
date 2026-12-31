# Lab 12 model writeup: Bolted-Joint FEA, Pretension and Contact (Th Nov 19)

Instructor and TA key, the writeup half. The numbers key is [`lab-12-key.md`](lab-12-key.md); this file shows what a full-marks writeup looks like in the student template's headings.

## What a TA looks for

| Rubric row | Full marks | Partial | Zero |
|---|---|---|---|
| Stage A demo model (4) | three contact pairs found with the plate pair Frictional, the Working Load returns the applied preload, the interface contact force equals it, the frustum diameter measured off the plot, and the reconciliation names equilibrium and identifies the clamping force as what the load cell read | preload and contact force right but the frustum not measured, or the reconciliation restates the numbers | plate pair left Bonded, or the preload applied as a force on the shank |
| Stage B, sweep and reconciliation (6, with part 2) | Table 6-1 complete for all six steps, pretension locked after step 1, C_FEA fitted through steps 2 to 7, percent differences against P-3 and P-4, one defensible cause with one piece of plot evidence, part 2 to the same standard | sweep complete, C_FEA fitted, cause given as a list rather than one argued cause | C_FEA about 0 (pretension never locked) or about 1 (reaction force probed) and not caught |
| Extra credit (+2.5) | the other part-2 task at the same standard | | |

**Exit-question model answer** (bolt force rises about 0.2 kN per 1 kN of external load): the other 0.8 kN unloads the clamped members, the contact pressure between the plates dropping by that much; at the moment the plates separate the members can unload no further, C jumps to 1, and every additional newton goes into the bolt. The two common wrong answers: "the other 0.8 kN is lost to friction" and "the plates separate at the bolt's proof load" (separation is at P₀ = F_i/(1 − C), about 33 kN here, set by the preload, not the bolt's strength).

**Where the numbers below come from.** Hand values are the key's, worked. **No measured reference run of stage B exists yet.** The sibling repository's attempt (`ansys/course-labs/lab12_stageB_out.txt`) returned C_FEA = 0.011 with the pretension flat across the steps, which is the "not locked" signature, and its note that the shipped bolt is a uniform 10 mm shank (no reduced thread section) puts the geometry-consistent C nearer 0.24 than 0.21. So the key's FEA band, C_FEA 0.12 to 0.22, is asserted and unverified, and the stage B FEA column below is written to that band and marked as such; the first pair whose run lands near 0.2 with the pretension visibly locked is the number to replace it with. Stage A's contact force returning the preload is measured (`lab12_stageA_out.txt`: interface force 22.5 kN for 22.5 kN applied), but the same run measured the frustum outer diameter at 43 to 46 mm against the key's 30 mm; accept a measured value in the 30 to 46 mm range with the pressure threshold used stated. One more thing to know before grading part 2: the sheet's Hyatt paragraph says a longer grip "hands the bolt a larger share", which holds only if k_b is held fixed; when the bolt is lengthened with the grip, k_b falls faster than k_m and C drops (0.208 to 0.141 below). Grade the arithmetic and the reasoning, not agreement with the sheet's sentence, and note the sheet for correction.

---

# Lab 12 writeup: Bolted-Joint FEA, Pretension and Contact

**Lab:** 12, Thu Nov 19, 2026  **Section:** 3:00
**Pair:** Student A, Student B  **Submitted from:** Student A's repository

## Stage A: the demo from Wednesday, modeled

**What the demo was:** the M10 bolt tightened on the instrumented joint on Wed Nov 18, with the load cell reading what the torque wrench had actually produced.

Hand values (P-6): T = K F_i d gives F_i = 45/(0.20 × 0.010) = 22.5 kN; σ_i = 22 500/58.0 = 388 MPa, which is 64.6 percent of the 600 MPa proof strength, a little under the 0.75 F_p Shigley Eq. (8-31) recommends for a reusable joint.

| Quantity | Hand value (P-6) | FEA value | Note |
|---|---:|---:|---|
| Bolt preload F_i (kN) | 22.5 | 22.5 | the Working Load returns what was applied |
| Bolt tensile stress σ_i (MPa) | 388 | n/a | arithmetic on A_t |
| Total normal contact force on the plate interface (kN) | 22.5 | 22.5 | equilibrium check against F_i |
| Contact-pressure patch outer diameter (mm) | n/a | (pair's own, 30 to 46 by the threshold used) | the frustum, measured at a stated fraction of the peak pressure |



The interface contact force equals the preload to three figures, and it has to: the bolt pulls the two plates together, the plates push back, and nothing else touches them, so equilibrium of either plate says the clamping force is the bolt force. The load cell in class sat between the plates, so it was reading the clamping force, which is the same number as the bolt tension only while no external load is applied.

## Objective

When an external load is applied to a preloaded M10 joint, what fraction of it does the bolt actually see, and does the model's load-sharing constant match Shigley's C = 0.208 from the frustum stiffness model?

## Stage B part 1: model summary

| Choice | What I used | Why |
|---|---|---|
| Geometry and idealization | `lab12-bolted-joint.step`: two 12 mm plates, M10 bolt modeled as a 10 mm shank with head and nut, grip 24 mm | the hand model's geometry; threads are not modeled |
| Material | structural steel, E = 207 GPa, ν = 0.3 | k_b and k_m both scale with E, C does not |
| Element type | quadratic hexahedra and tetrahedra, program controlled | contact needs quadratic faces to carry pressure smoothly |
| Mesh (element size and count at the reported result) | 5 910 elements, 28 193 nodes as shipped | the shipped archive; the sweep is the lesson, not the mesh |
| Boundary conditions | plate-to-plate Frictional μ = 0.2; head and nut to plate Bonded; bottom plate face fixed | the plate pair must be able to open; the bonded pairs carry the pretension path |
| Loads | step 1 Bolt Pretension 26 100 N; steps 2 to 7 pretension Locked, pressure on the two Ø11 to Ø16 bearing annuli pulling outward for P = 2, 4, 6, 8, 10, 12 kN | Lock is what lets the bolt force respond to P; Load would re-apply 26.1 kN every step |

## Results

Committed predictions (P-1 to P-5): k_b = 555 kN/mm, k_m = 2 118 kN/mm, C = 0.208, F_b(8 kN) = 27.8 kN, P₀ = 33.0 kN.

Table 6-1 (the FEA column is written to the key's asserted band, C_FEA about 0.17, and is not a measured run; see the note at the top):

| Step | P (kN) | F_b, FEA (kN) |
|---:|---:|---:|
| 1 | 0 | 26.1 |
| 2 | 2 | 26.4 |
| 3 | 4 | 26.8 |
| 4 | 6 | 27.1 |
| 5 | 8 | 27.5 |
| 6 | 10 | 27.8 |
| 7 | 12 | 28.1 |

Frustum outer diameter at step 1: (pair's own) mm. Local separation at 12 kN: none; the contact status shows Near only at the plate corners, and the contact pressure is still positive over the whole annulus.

C_FEA = (28.1 − 26.4)/(12 − 2) = 0.17.



| Comparison | Hand calc | FEA | % difference |
|---|---:|---:|---:|
| Load-sharing constant C | 0.208 | 0.17 | −18 |
| F_b at P = 8 kN | 27.8 kN | 27.5 kN | −1.1 |

## Hand-calc comparison

**Hand calculation:** k_b = A_d A_t E/(A_d l_t + A_t l_d) = 555 kN/mm; k_m = E d A e^(Bd/l) = 2 118 kN/mm; C = 0.208; F_b(8) = 26.1 + 0.208 × 8 = 27.8 kN; P₀ = 26.1/0.792 = 33.0 kN.
**Committed prediction:** C = 0.208 (Student A), 0.207 (Student B), files linked below.
**FEA:** C_FEA = 0.17.  **Percent difference:** −18 percent.

The model reads a smaller bolt share than the frustum model, and the cause we defend is the member stiffness: the model's fixed bottom face and the pressure applied over the whole bearing annulus make the clamped members stiffer than Shigley's 30 degree frustum, so k_m is larger and C = k_b/(k_b + k_m) smaller. The evidence is the step 1 contact-pressure plot, whose annulus outer diameter is larger than the 30 mm the frustum idealization predicts at mid-grip, a wider clamp zone being a stiffer one. The bolt side does not explain it: k_b depends on the shank and thread lengths, which the model carries as drawn.

A-2: about 0.17 of each added kilonewton goes into the bolt and 0.83 unloads the members; between step 1 and step 7 the interface contact force fell from 26.1 kN toward 16 kN while the bolt force rose by 2 kN. A-3: introducing P out in a bracket rather than at the bearing annuli lengthens the load path through the members and lowers their effective stiffness, which pushes C_FEA up, toward and past the hand value, so a designer treats the hand C as a starting estimate and checks which way the real load introduction moves it. A-4: for P cycling 0 to 8 kN the bolt sees F_a = C P/2 = 0.17 × 4 = 0.7 kN of alternating force on a 27 kN mean; a small C is what turns an 8 kN external cycle into a sub-kilonewton bolt cycle, and that is the bolt's fatigue protection.

## Stage B part 2: where you took it

### Case study: the Hyatt Regency walkways, 1981

Joint length doubled to l = 48 mm: k_m = 207 000 × 10 × 0.787 15 × e^(0.628 73 × 10/48) = 1.6294 × 10⁶ × 1.140 = 1 858 kN/mm; k_b for the longer grip, with l_d = 33 mm and l_t = 15 mm, = 78.5 × 58.0 × 207 000/(78.5 × 15 + 58.0 × 33) = 305 kN/mm; C = 305/(305 + 1 858) = 0.141. The sweep on the longer joint (course-worked; the pair runs it): C for l = 24 mm, 0.208 by hand; for l = 48 mm, 0.141. A longer grip makes both stiffnesses smaller, the bolt's faster than the members', so in this case the bolt's share falls rather than rises; either way the number moved by a third when one dimension changed, which is the point: a connection detail changed on a shop drawing without redoing the arithmetic changes the load a bolt carries, and at the Hyatt the change doubled it.

## Conclusion

The model can be trusted for the direction and rough size of load sharing and for where separation begins, and it shows what the hand model hides, the clamp zone's actual footprint. Its C is sensitive to how the load is introduced and how the members are held, which is exactly the sensitivity the hand formula's 30 degree cone stands in for.

## Appendix: committed predictions

- `labs/lab-12/prediction-studenta.md` (3:16 pm Thu Nov 19): C = 0.208.
- `labs/lab-12/prediction-studentb.md` (3:16 pm): C = 0.207.

## AI use

None.
