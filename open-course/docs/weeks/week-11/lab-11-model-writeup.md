# Lab 11 model writeup: Pressure-Vessel Shell and Press-Fit Models (Th Nov 12)

Instructor and TA key, the writeup half. The numbers key is [`lab-11-key.md`](lab-11-key.md); this file shows what a full-marks writeup looks like in the student template's headings.

## What a TA looks for

| Rubric row | Full marks | Partial | Zero |
|---|---|---|---|
| Stage A demo model (4) | axisymmetric, Frictional contact with the drawn interference kept (Add Offset, not Adjust to Touch), mid-length pressure and total normal force recorded, press-in force computed from the normal force, and the reconciliation names stiffness: steel's modulus turns one part in 800 of strain into about 90 MPa | pressure right but the press-in force compared to the hand value without noticing the end peaks make the total force larger than p × 2πRL | contact pressure about zero (Adjust to Touch) and not caught, or Bonded contact |
| Stage B, both models and reconciliation (6, with part 2) | Model A tables complete with the path at mid-length matched to Lamé within a few percent; Model B contact right, Table 6-2 complete, Table 6-3 recorded at two mesh sizes with the conclusion that the end peak does not settle; A-1 to A-6 physical rather than restated; part 2 to the same standard | Model A right, Model B mid-length pressure right but the end peak reported as a result | plane stress left on (bore hoop off by more than 5 percent) and not caught, or the hub end pinned axially so the end effect vanishes |
| Extra credit (+2.5) | the other part-2 task at the same standard | | |

**Exit-question model answer** (150 MPa mid-length, a peak at the hub end that grew with refinement, "Adjust to Touch" would report about 0): the Adjust to Touch zero is a setting artifact, it deletes the interference; the end peak is the real effect of a finite hub the infinite-hub hand calc cannot see; and the fact that the peak grows under refinement says the model's sharp corner has no converged value, so the number to design with is the pressure a known distance in from the face, not the peak. The two common wrong answers: "the peak is the artifact" (it is a real effect with an unconverged magnitude) and "refine until the peak settles" (a zero-radius corner never does).

**Where the numbers below come from.** Stage A is a measured reference run (sibling repository `ansys/course-labs/lab11_stagea_result.txt`: p at mid-length 88.9, 90.9 and 92.2 MPa at 1, 0.5 and 0.25 mm; total normal force 178.6 to 182.0 kN). Model A is measured (`lab11_cylinder_out.txt`: bore hoop 91.27 MPa at 1 mm and 91.28 at 0.5 mm, radial −39.99, OD hoop 51.28, von Mises 116.5 open-ended and 114.1 with both axial edges held). Model B is measured (`lab11_pressfit_out.txt`: mid-length 151.9 MPa, 2 mm in 179.4 MPa, end peak 296 → 406 → 497 MPa at 1, 0.25 and 0.125 mm, total normal force 1 020 kN, hub-bore hoop 274 MPa, hub-bore von Mises 370 MPa). Element counts at the graded rungs: Model A 6 000 at 0.5 mm; Model B 8 666 at 0.125 mm.

---

# Lab 11 writeup: Pressure-Vessel Shell and Press-Fit Models

**Lab:** 11, Thu Nov 12, 2026  **Section:** 2:00
**Pair:** Student A, Student B  **Submitted from:** Student B's repository

## Stage A: the demo from Wednesday, modeled

**What the demo was:** the hub pressed onto the shaft on the arbor press on Wed Nov 11, the handle taking real effort for an interference nobody could see.

Hand values (P-6): solid Ø25.03 mm shaft into a Ø25.00 bore, Ø50 hub, 15 mm long, μ = 0.15, radial interference δ = 0.015 mm. Eq. 3-61 with the same steel both sides: p = Eδ(r_o² − R²)/(2Rr_o²) = 200 000 × 0.015 × (625 − 156.25)/(2 × 12.5 × 625) = 90.0 MPa; F = μ p (2πRL) = 0.15 × 90 × 2π × 12.5 × 15 = 15.9 kN, about 1.6 tonnes.

| Quantity | Hand value (P-6) | FEA value | % difference |
|---|---:|---:|---:|
| Interface pressure at mid-length (MPa), graded | 90.0 | 90.9 | +1.0 |
| Total normal contact force on the interface (N), reported | 106 000 (p × 2πRL) | 180 900 | +71 |
| Press-in force F = μ × normal force (N), reported | 15 900 | 27 100 | +71 |



The mid-length pressure lands within 1 percent of eq. 3-61, and the press-in force does not, because the hand formula spreads a uniform pressure over the whole 15 mm and the model's pressure rises steeply within about 2 mm of each free end of the hub; on a hub this short the two end regions are a third of the length, so the integrated force reads 1.7 times the uniform estimate, and the press felt about that much heavier than 1.6 tonnes would suggest. The property that turns a 30 micrometer overlap into that force is stiffness: 0.015 mm on a 12.5 mm radius is a strain of about one part in 800, and a modulus of 200 GPa makes one part in 800 into 250 MPa of hoop-scale stress, 90 MPa of it as interface pressure.

## Objective

Does a 2D axisymmetric model reproduce Lamé's thick-wall stresses in a 50 mm bore, 80 mm outer radius cylinder at 40 MPa, and does a press fit of a Ø50 shaft into a 100 mm hub with 0.05 mm radial interference reproduce eq. 3-61's 150 MPa at mid-length while showing what the hand formula cannot see at the hub ends?

## Stage B part 1: model summary

| Choice | What I used | Why |
|---|---|---|
| Geometry and idealization | A: `lab11-cylinder-axisym`, r_i = 50, r_o = 80, 50 mm long, 2D axisymmetric about Y; B: `lab11-pressfit-axisym`, Ø50 shaft 60 mm long in a 100 × 40 hub, 0.05 mm drawn overlap | axisymmetry is the physics; the drawn overlap is the interference |
| Material | structural steel, E = 200 GPa, ν = 0.3, S_y = 420 MPa for the hub check | stresses depend on the interference and E, not on strength; the strength is the yield check |
| Element type | quadratic quadrilaterals, axisymmetric | the writeup reports element type; quadratic resolves the radial gradient |
| Mesh (element size and count at the reported result) | A: 1 mm then 0.5 mm, 6 000 elements; B: 1 mm with contact-face refinement 0.25 then 0.125 mm, 8 666 elements | A converges fast (smooth); B's graded rows converge, its end peak does not |
| Boundary conditions | A: 40 MPa on the bore edge, frictionless on both axial edges; B: u_y = 0 on the shaft's two end edges, 10 mm clear of the hub, weak springs on, both hub end faces free | A's end supports enforce plane sections; B's free hub ends are the physics the end-effect question is about |
| Loads | A: pressure only; B: the interference, contact Frictional μ = 0.2, Augmented Lagrange, Add Offset with no ramping | Adjust to Touch would delete the interference |

## Results

Table 6-1, Model A, path at the axial mid-length y = 25 mm:

| Quantity | Hand calc (committed) | FEA (1 mm) | FEA (0.5 mm) | % diff |
|---|---:|---:|---:|---:|
| σ_t at bore (MPa) | 91.3 | 91.27 | 91.28 | −0.02 |
| σ_t at OD (MPa) | 51.3 | 51.28 | 51.28 | −0.04 |
| σ_r at bore (MPa) | −40.0 | −39.99 | −40.00 | 0.00 |
| Thin-wall σ_t = p·r_m/t (MPa) | 86.7 | n/a | n/a | −5.1 vs. Lamé bore |

Bore von Mises 114.1 MPa with both axial edges held (plane strain, σ_y ≈ 15 MPa in the wall), against 116.5 MPa for the open-ended Lamé calculation.

Table 6-2, Model B, the graded table, at the 0.125 mm contact refinement:

| Quantity | Hand calc (committed) | FEA | % diff |
|---|---:|---:|---:|
| Contact pressure, hub mid-length (MPa) | 150 | 151.9 | +1.3 |
| Contact pressure, 2 mm in from the hub end face (MPa) | higher (P-4) | 179.4 | 1.18× mid-length |
| Total normal contact force on the interface (kN) | 942 | 1 020 | +8.3 |
| Hub-bore σ_t, mid-length (MPa) | 250 | 274 | +9.6 |
| Hub-bore von Mises σ′ (MPa) vs. S_y = 420 MPa | 350 | 370 | +5.7, n = 1.14 |

Table 6-3, the hub-end peak, diagnostic: 406 MPa at 0.25 mm, 497 MPa at 0.125 mm, +22 percent between the rows, and 296 MPa at the 1 mm mesh before either. It is not settling.



## Hand-calc comparison

**Hand calculation:** A: Lamé factor 25.64 MPa, bore hoop 91.3, OD hoop 51.3, bore radial −40.0; B: p = 150 MPa, hub-bore hoop 250 MPa, von Mises 350 MPa.
**Committed prediction:** bore σ_t 91 MPa, p 150 MPa, hub σ_t 250 MPa (Student A); 91, 150, 250 (Student B), files linked below.
**FEA:** A bore hoop 91.28 MPa; B mid-length pressure 151.9 MPa.  **Percent difference:** −0.02 percent and +1.3 percent.

Model A agrees with Lamé to a hundredth of a percent because the problem is smooth and axisymmetric and the mesh resolves a gentle gradient; the only choice that moves anything is holding both axial edges, which makes the wall plane strain and adds a 15 MPa axial stress that lowers the bore von Mises from 116.5 to 114.1 MPa without touching σ_t or σ_r. Model B's mid-length pressure is within 1.3 percent of eq. 3-61, and the differences that remain are physical: the hub is 40 mm long rather than infinite, so the pressure climbs toward both free ends (1.18 times the mid-length value 2 mm in), the total normal force integrates 8 percent above p × 2πRL because of those end regions, and the hub-bore hoop stress at mid-length reads 10 percent above the infinite-hub value for the same reason.

A-2: thin-wall theory lands 5 percent under the bore hoop but describes a uniform hoop stress with no radial component, which is wrong in kind at t/r_i = 0.6; below t/r of about 0.1 the two pictures merge. A-3: von Mises is largest at the bore, where σ_t is largest and σ_r is most negative; an external pressure, a thermal gradient or autofrettage residual stress would move it. A-4: for torque capacity use the mid-length or hand pressure, an integrated quantity; for local yielding and fretting at the hub face use the pressure 2 mm in; the Table 6-3 peak answers neither because it has no converged value. A-5: the peak grew 22 percent between the two rows; what the model needs to give a meaningful peak is the edge break the real hub has, a 0.5 mm chamfer or radius on the bore at the end face, which turns the corner into something a mesh can converge on. A-6: T = μ p (2πRL) R = 0.2 × 151.9 × 6 283 × 25 = 4.8 kN·m, eighty times the 60 N·m the Lab 8 keyed shaft carried, without a keyseat's stress concentration.

## Stage B part 2: where you took it

### Case study: Aloha Airlines 243, 1988

Cabin radius 1.88 m, 1.0 mm aluminum skin, 0.055 MPa differential: hoop σ_t = pr/t = 0.055 × 1 880/1.0 = 103 MPa; longitudinal σ_l = pr/2t = 52 MPa. A row of Ø4 mm rivet holes at 25 mm pitch in the hoop direction: d/w = 4/25 = 0.16, and Table A-15-1 gives Kt about 2.6 on the net section; the net-section nominal is 103 × 25/21 = 123 MPa, so the hole-edge hoop stress is about 2.6 × 123 = 320 MPa on every pressurisation. The hoop stress is twice the longitudinal and the lap joint runs along the fuselage, so the joint carries the hoop load across it, and a line of rivet holes across the larger of the two stresses is the place to look. (Course-worked; the chart read is the pair's.)

## Conclusion

The axisymmetric cylinder model can be trusted to a fraction of a percent for the Lamé stresses and is a verification, not a validation. The press-fit model can be trusted for the mid-length pressure, the total force and the hub stresses to within about ten percent of the infinite-hub formulas, and for the direction of the end effect; it cannot be trusted for the end peak's value until the end has a radius.

## Appendix: committed predictions

- `labs/lab-11/prediction-studenta.md` (2:16 pm Thu Nov 12): bore σ_t 91 MPa, p 150 MPa, hub σ_t 250 MPa, end pressure higher.
- `labs/lab-11/prediction-studentb.md` (2:16 pm): same three values, end pressure higher.

## AI use

Asked Claude to check the Lamé arithmetic at r = 65 mm; used the check.
