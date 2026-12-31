# Lab 8 model writeup: Shaft with Keyway, Kt from FEA vs. Charts (Th Oct 22)

Instructor and TA key, the writeup half. The numbers key is [`lab-08-key.md`](lab-8-key.md); this file shows what a full-marks writeup looks like in the student template's headings.

## What a TA looks for

| Rubric row | Full marks | Partial | Zero |
|---|---|---|---|
| Stage A demo model (4) | plain bar returns 50.0 MPa; notched peak read from a result scoped to the notch arcs, not the legend; both ratios computed against the hand values; the reconciliation compares the stress factor (about 3) against the life factor from class and says which is larger and why | plain bar right, notched peak read off the legend maximum, ratios computed | plain bar does not return 50 MPa and the pair went on anyway |
| Stage B, keyseat and reconciliation (6, with part 2) | three fillet sizes at the constant 1.5 ratio with the Δ column, τ_max from a Maximum Shear Stress result scoped to the fillet, Kts on the gross-section nominal 19.56 MPa, peak location noted against P-4, A-1 cause from the candidate list, q → Kf done for both Kt values, part 2 to the same standard | two rungs, or von Mises probed and corrected after the histogram | Kt about 5.2 (von Mises) not caught, or a net-section nominal used and "beating the chart" claimed |
| Extra credit (+2.5) | the other part-2 task at the same standard | | |

**Exit-question model answer** (Kts = 2.8, q ≈ 0.7): the static-yield check on a ductile shaft uses neither in full, because the material yields locally at the fillet and redistributes, so the nominal stress against S_y is the usual check; the fatigue-life check uses Kfs = 1 + q(Kts − 1) = 2.26, because a crack does not redistribute anything and the notch is felt in proportion to the material's sensitivity to it. The two common wrong answers: "Kts in both" (ignores local yielding in the static case) and "Kfs is bigger than Kts" (the sign of q < 1 backwards).

**Where the numbers below come from.** Stage A, plain and notched, is a measured reference run (sibling repository `ansys/course-labs/lab08_stagea_plain_result.txt` and `lab08_stagea_notched_result.txt`). Stage B is measured for the 3 mm, 0.30 mm and 0.20 mm rungs (`lab08_result.txt`, converged Kts 2.4913, inside the key's 2.40 to 3.22 band); the 0.133 mm rung the sheet asks for was not run in the reference, so that row is the pair's own, and a TA checks that it changes from the 0.20 mm row by under 3 percent.

---

# Lab 08 writeup: Shaft with Keyway, Kt from FEA vs. Charts

**Lab:** 8, Thu Oct 22, 2026  **Section:** 3:00
**Pair:** Student A, Student B  **Submitted from:** Student A's repository

## Stage A: the demo from Wednesday, modeled

**What the demo was:** the two paper clips flexed to failure on Wed Oct 21, one plain and one nicked, the nicked one going in a small fraction of the cycles.

Hand values (P-6), flat bar 100 × 12 × 2 mm in 1 200 N tension: gross nominal 1 200/(12 × 2) = 50.0 MPa; net nominal at the notched section 1 200/(9 × 2) = 66.7 MPa; Kt for two semicircular edge notches, r = 1.5 mm, r/d = 0.167 on the net width, read from Shigley Table A-15-5 at about 2.2.

| Quantity | Hand value (P-6) | FEA value | Note |
|---|---:|---:|---|
| Plain bar, σ_x away from the ends (MPa) | 50.0 | 50.00 | uniform to four figures; the model is right |
| Net-section nominal at the notched section (MPa) | 66.7 | | arithmetic |
| Notched bar, peak σ_x at the notch root (MPa) | 146.7 (2.2 × 66.7) | 151.7 | scoped to the notch arcs, 0.05 mm sizing |
| Kt,FEA = peak / net-section nominal | chart value 2.2 | 2.28 | +3.4 percent on the chart read |
| Peak-to-plain ratio = peak / 50.0 MPa | 2.93 | 3.03 | the number the demo was about |



The notch raised the local stress by a factor of three; in class it cut the life by a factor nearer thirty. The life factor is the larger one, and that is what fatigue does: life is a steep function of stress amplitude, so a threefold stress does not cost three times the cycles but more like a hundred times, and the notch also gives the crack a place to start.

## Objective

Does the torsional stress concentration at an end-milled keyseat fillet, r/d = 0.02, match the chart's Kts = 3.0 when the fillet is meshed until the peak settles, and what does the notch sensitivity do to the disagreement?

## Stage B part 1: model summary

| Choice | What I used | Why |
|---|---|---|
| Geometry and idealization | `lab08-keyseat-shaft.step`: Ø32 mm to Ø25 mm step, 8 × 4 mm keyseat with r = 0.5 mm floor fillets | the chart's geometry; the shoulder is there so the pair can confirm it does not govern |
| Material | structural steel, E = 200 GPa, ν = 0.3 | stress does not depend on E in a linear solve |
| Element type | quadratic tetrahedra | a linear tetrahedron cannot resolve a 0.5 mm fillet |
| Mesh (element size and count at the reported result) | global 3 mm; fillet sizing 0.30, 0.20, then 0.133 mm; reported at 0.20 mm, 45 773 elements | constant refinement ratio of 1.5, so successive changes are comparable |
| Boundary conditions | fixed support on the Ø32 end face | remote from the keyseat; face stresses there are artifacts |
| Loads | 60 N·m moment on the free end face, Deformable | the reaction summary reads 60 000 N·mm about the axis and nothing about the other two |

## Results

Table 6-1, τ_max from a Maximum Shear Stress result scoped to the keyseat fillet faces, τ_nom = 19.56 MPa:

| Fillet element size (mm) | Elements (total) | τ_max at the keyseat fillet (MPa) | Kts = τ_max/τ_nom | Δ from previous (%) |
|---:|---:|---:|---:|---:|
| 3 (global only) | 9 960 | 45.13 | 2.31 | n/a |
| 0.30 | 29 040 | 48.48 | 2.48 | +7.4 |
| 0.20 | 45 773 | 48.72 | 2.49 | +0.5 |
| 0.133 | (pair's own) | (pair's own) | | (under 3 percent expected) |

Table 6-3, the unscoped maximum: 48.48 MPa at 0.30 mm and 48.72 MPa at the finest rung, both at the keyseat floor and fillet; the fixed face reads 9.4 MPa and the loaded face 20 MPa, so no boundary artifact outran the keyseat in this model. Peak location: the keyseat floor fillet, near the semicircular end at about 100 mm along the shaft, as P-4 guessed. Shoulder fillet probe: 27 MPa, so the keyseat governs.

Table 6-2:

| Quantity | Chart-based | FEA-based | % difference |
|---|---:|---:|---:|
| Kts (torsion, keyseat fillet) | 3.00 | 2.49 | −17.0 |
| q (Fig. 6-26, r = 0.5 mm, S_ut = 600 MPa) | 0.70 | same | n/a |
| Kfs = 1 + q(Kts − 1) | 2.40 | 2.04 | −15.0 |

Committed prediction τ_max,pred: 58.7 MPa. Converged τ_max,FEA: 48.7 MPa. Percent difference: −17.0.



## Hand-calc comparison

**Hand calculation:** τ_nom = 16 × 60 000/(π × 25³) = 19.56 MPa; Kts = 3.0 (Shigley Table 7-1, r/d = 0.02); τ_max,pred = 58.7 MPa.
**Committed prediction:** 58.7 MPa (Student A), 59 MPa (Student B), files linked below.
**FEA:** 48.7 MPa at the 0.20 mm rung.  **Percent difference:** −17.0 percent.

The gap is not mesh: the last step changed the peak by half a percent, and the peak stayed at the same place. The leading cause is (a) on the candidate list, chart geometry against modeled geometry: Shigley Table 7-1's 3.0 is for a keyseat whose profile and end shape the table does not specify, while this model's semicircular end and exact 0.5 mm floor fillet are one particular keyseat, and the peak sits at the end region where the shear flow turns the corner rather than mid-slot. A-2: the coarse mesh read 2.31, 7 percent under the settled value, and the sentence for a colleague is that a single-mesh Kt is a lower bound whose distance from the answer is unknown until a second mesh says otherwise. A-3: on the effective diameter d − t = 21 mm the nominal rises to 33.0 MPa and the same peak gives Kts,net = 1.48, so a net-section convention lowers the reported Kts, by 41 percent here; it does not let a model beat the chart, and the direction is the arithmetic, not a matter of opinion. A-4: the q multiplication scales only the Kt − 1 part, so the absolute gap between the two Kf values is 0.7 times the gap between the two Kt values, 0.36 against 0.51, and the relative gap shrinks from 17 to 15 percent against the chart values.

## Stage B part 2: where you took it

### Case study: the de Havilland Comet, the other half

Square hole, 10 × 10 mm with 1 mm corner radii in the 100 × 40 × 5 mm plate, built for this task (no earlier lab built it): Kt on the net section 2.88 at convergence, which the corner reaches only at elements near 0.03 mm (reference runs of 2026-08-29); aluminum skin at S_ut = 470 MPa, q read from Fig. 6-26 on the aluminum curve at r = 1 mm (about 0.8; the pair records what they read); Kf = 1 + 0.8 × 1.88 = 2.5; a 50 MPa nominal cabin cycle applies an alternating stress of about 2.5 × 50 = 125 MPa at the corner, a number to set against the alloy's fatigue strength at the flight count the airframe is meant to reach. (Course-worked; the Comet's own skin gauge and alloy are not this plate's.) The proof test measured whether the skin survived one cycle at a higher pressure, which the static Kt of 2.9 governs; it did not measure what the corner does across ten thousand cycles, which Kf and the crack it starts govern.

## Conclusion

The keyseat model can be trusted for the fillet stress once the fillet holds three or more elements across its radius and two successive refinements move the peak under 3 percent, and its Kts of 2.5 is the number to carry into the fatigue calculation, with the chart's 3.0 as the conservative bound.

## Appendix: committed predictions

- `labs/lab-08/prediction-studenta.md` (3:13 pm Thu Oct 22): τ_max,pred 58.7 MPa, peak at the floor fillet near the slot end.
- `labs/lab-08/prediction-studentb.md` (3:13 pm): 59 MPa, peak mid-slot on the floor fillet.

## AI use

None.
