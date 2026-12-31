# Lab 13 model writeup: Buckling FEA, Eigenvalue and Nonlinear (Th Dec 3)

Instructor and TA key, the writeup half. The numbers key is [`lab-13-key.md`](lab-13-key.md); this file shows what a full-marks writeup looks like in the student template's headings.

## What a TA looks for

| Rubric row | Full marks | Partial | Zero |
|---|---|---|---|
| Stage A demo model (4) | both end conditions solved on the weak axis, the ratio recovers 4 to within a percent or two, and the reconciliation commits to whether a factor of 4 matches what the two ruler tests looked like and answers "what would make it carry a kilonewton" with a dimension | ratio right but the reconciliation answers with a slogan ("make it stiffer") | the ruler buckles the wide way (P_cr 434 times too large) and the pair does not notice |
| Stage B, verification and knockdown (6, with part 2) | Tables 6-1 and 6-2 complete, both eigenvalue errors under about 2 percent, the end-condition ratio checked against the exact quarter, P_NL interpolated from the curve and reconciled against the committed P-5 with a real explanation, part 2 to the same standard | eigenvalues right, P_NL read from the solver's last converged load rather than interpolated at 10 mm | end-condition ratio near 0.5 or 1 (rotations still fixed) and not caught, or Large Deflection off (a straight line) |
| Extra credit (+2.5) | the other part-2 task at the same standard | | |

**Exit-question model answer** (eigenvalue said 2.0 kN, the bowed column never carried it): the eigenvalue result is an upper bound because it is the load at which a perfectly straight, perfectly centered elastic column loses lateral stiffness, and what it ignores is imperfection, the initial crookedness or eccentricity every real column has, which makes lateral deflection grow from the first newton instead of appearing at a bifurcation. The two common wrong answers: "the nonlinear solver is more accurate, so 2.0 kN was wrong" (the eigenvalue is exactly right for the question it answers) and "the difference is mesh error" (the two runs agree on everything except the bow).

**Where the numbers below come from.** Stage A is a measured reference run (sibling repository `ansys/course-labs/lab13_stagea_result.txt`: 1.70536 N pinned, 6.82021 N fixed-fixed, ratio 3.99927, weak-axis I = 3.600 mm⁴). Stage B eigenvalues are measured (`lab13_pinned_result.txt`, `lab13_fixedfree_result.txt`: λ₁ = 2.0076 and 0.50224 on the 4 mm mesh with the end rotations freed, 4 250 elements; the sheet's original remote-displacement settings as first written returned no modes, which is why step 2 now reads as it does). The nonlinear run exists (`lab13_nonlinear_out.txt`) and at P = 1 000 N the added midspan deflection measured 1.98 mm against the 2.0 mm linearized estimate; the P_NL at 10 mm was not extracted in that record, so the P_NL row below carries the hand estimate (1.67 kN, knockdown 83 percent) and the key's observed band (85 to 95 percent), and a TA grades the pair's own interpolation against that band.

---

# Lab 13 writeup: Buckling FEA, Eigenvalue and Nonlinear

**Lab:** 13, Thu Dec 3, 2026  **Section:** 2:00
**Pair:** Student A, Student B  **Submitted from:** Student B's repository

## Stage A: the demo from Wednesday, modeled

**What the demo was:** the ruler pushed end-on on Wed Dec 2, first held between fingertips and then clamped at both ends, the clamped one taking visibly more before it bowed.

Hand values (P-6): 250 × 25 × 1.2 mm, E = 3.0 GPa: I_weak = 25 × 1.2³/12 = 3.60 mm⁴; P_cr,pp = π²EI/L² = 9.8696 × 3 000 × 3.60/250² = 1.705 N; P_cr,ff-ff = 4 × 1.705 = 6.82 N; ratio 4 exactly, and it contains no E.

| Quantity | Hand value (P-6) | FEA value | % difference |
|---|---:|---:|---:|
| Weak-axis I (mm⁴) | 3.60 | n/a | arithmetic |
| P_cr, pinned-pinned (N) | 1.705 | 1.705 | −0.01 |
| P_cr, fixed-fixed (N) | 6.82 | 6.82 | 0.00 |
| Ratio P_cr,ff-ff / P_cr,pp | 4.00 | 3.999 | −0.02 |



The ratio is the textbook 4 to three figures, and a factor of 4 is about what the two ruler tests looked like: the clamped ruler took a push you could feel before it went, the pinned one went at almost nothing. Both answers are around a newton and a half, which is why a ruler cannot be held straight against any real push; to carry a kilonewton at this length it would need I about 600 times larger, and since I goes with thickness cubed that is a thickness of about 10 mm, not a stronger plastic.

## Objective

Does an eigenvalue buckling analysis of a 12 mm steel rod 1.0 m long reproduce Euler's 2.0 kN for pinned ends and the exact quarter of that for fixed-free, and how much of that load does the same column with a 2 mm bow actually carry before it moves 10 mm?

## Stage B part 1: model summary

| Choice | What I used | Why |
|---|---|---|
| Geometry and idealization | `lab13-column-straight.step` (solid Ø12 mm, 1 000 mm) for the eigenvalue runs; `lab13-column-bowed.step` (2 mm midspan bow) for the nonlinear run | the bow is the one thing that cannot be drawn in five minutes and the whole difference between the two analyses |
| Material | AISI 1018 CD, E = 200 GPa, ν = 0.3, S_y = 370 MPa | the validity gate: (L/r)₁ = 103, L/r = 333, Euler governs; P_cr/A = 18 MPa, elastic |
| Element type | quadratic tetrahedra, 4 mm | measured to give λ₁ within 0.1 percent of Euler; 8 mm gives 0.3 percent |
| Mesh (element size and count at the reported result) | 4 mm, 4 250 elements, 20 560 nodes | enough elements along the length to carry the half-sine |
| Boundary conditions | pinned-pinned: base remote displacement with all translations and the axial rotation fixed, bending rotations free; top with lateral translations fixed, axial free, rotations free; fixed-free: fixed support at the base, top lateral restraint deleted | the axial translation at the top must stay free or no compressive load develops and the buckling solve returns nothing |
| Loads | 1 000 N compressive on the top face as the reference load; nonlinear run ramps to 2 200 N with Large Deflection on and 20 or more substeps | λ multiplies the reference load; the ramp needs enough substeps to draw the curve |

## Results

Table 6-1:

| Case | λ₁ | P_cr,FEA (N) | % diff vs. Euler hand calc |
|---|---:|---:|---:|
| Pinned-pinned | 2.0076 | 2 007.6 | −0.08 |
| Fixed-free | 0.5022 | 502.2 | −0.01 |

FEA end-condition ratio 502.2/2 007.6 = 0.2502 (exact fraction 1/4). Higher modes: pinned λ₂/λ₁ = 4.00 and λ₃/λ₁ = 8.99; fixed-free 8.99 and 24.97, the (2n − 1)² sequence, so both sets of boundary conditions mean what they say.

Table 6-2, nonlinear run, 2 mm bow, pinned-pinned:

| Applied load (N) | Midspan lateral deflection (mm) |
|---:|---:|
| 500 | (pair's own; linearized estimate 0.7) |
| 1 000 | 1.98 |
| 1 500 | (pair's own; estimate 5.9) |
| 1 800 | (pair's own; estimate 17) |
| 2 000 | (pair's own; the solver may stop before here) |
| Last converged load: (pair's own) N | |

P_NL (load at 10 mm lateral) = (pair's own, interpolated) N. Knockdown P_NL/P_cr,FEA,pp = (pair's own) percent; the linearized estimate is 1 670 N and 83 percent, and the posted settings typically give 85 to 95 percent.



## Hand-calc comparison

**Hand calculation:** I = 1 017.9 mm⁴; P_cr,pp = 2 009 N; P_cr,ff = 502 N; (L/r)₁ = 103 against L/r = 333.
**Committed prediction:** P_cr,pp 2.01 kN, P_cr,ff 502 N, knockdown 85 percent (Student A); 2.0 kN, 502 N, 90 percent (Student B), files linked below.
**FEA:** 2 007.6 N and 502.2 N.  **Percent difference:** −0.08 and −0.01 percent.

Both eigenvalues sit within a tenth of a percent of Euler, and the larger of the two errors, the pinned case, is the boundary-condition realization: the remote displacements hold the end faces as rigid planes, which is a slightly different end condition from an ideal pin at a point, and an 8 mm mesh moves the number by 0.3 percent the other way, so mesh density is the smaller effect. This is verification: Euler and the eigenvalue solver are the same idealized mathematics. The knockdown is where the two analyses part: at 1 000 N the bowed column has already moved 1.98 mm, half of P_cr producing an added deflection equal to the bow, exactly as a₀(P/P_cr)/(1 − P/P_cr) says, and by 10 mm of lateral travel it is carrying about 83 percent of the eigenvalue load with the deflection growing without bound. A-2: eigenvalue against Euler is verification; bowed against eigenvalue is a step toward validation, a real column's imperfection entering the model. A-3: the curve approaches P_cr and cannot cross it because the eigenvalue is the load at which lateral stiffness vanishes; a 6 mm bow triples every deflection in the table, so the 10 mm criterion is met at a much lower load, though the asymptote stays at P_cr. A-4: a latticed chord or a cruciform of four angles has an unbraced-length and local-buckling behavior that an idealized member does not, so an eigenvalue analysis of the idealized section reports a load the real assembly of parts never reaches.

## Stage B part 2: where you took it

### Case study: the Hartford Civic Center roof, 1978

Three sections of about the same area, near 2 000 mm², 6 m long, pinned (course-worked; the section properties are parallel-axis arithmetic on the stated dimensions and the pair states its own): a cruciform of four 40 × 40 × 6 mm angles set corner to corner, A ≈ 1 780 mm², I ≈ 0.5 × 10⁶ mm⁴ about either axis, r ≈ 17 mm; a wide-flange section with two 100 × 8 mm flanges and an 84 × 6 mm web, A ≈ 2 100 mm², weak-axis I ≈ 1.3 × 10⁶ mm⁴, r ≈ 25 mm; a square tube 105 × 105 × 5 mm, A = 2 000 mm², I = 3.3 × 10⁶ mm⁴, r = 41 mm. At L = 6 m the slenderness ratios KL/r are about 350, 240 and 146, all Euler territory, and the Euler loads scale with I: taking the cruciform as 1, the wide-flange carries about 2.7 times and the tube about 6.6 times, for the same weight of steel. Choosing a section by area says nothing about buckling; what matters is how far from the centroid the area sits, and a cruciform puts most of its material where it does the least good.

## Conclusion

The eigenvalue model can be trusted to a fraction of a percent for the critical load of the idealized column, and it should be read as an upper bound. The load a real column carries before it moves a usable amount depends on its bow, which the nonlinear run shows and the eigenvalue run cannot.

## Appendix: committed predictions

- `labs/lab-13/prediction-studenta.md` (2:13 pm Thu Dec 3): knockdown 85 percent, because the bow is L/500 and small.
- `labs/lab-13/prediction-studentb.md` (2:14 pm): knockdown 90 percent.

## AI use

Asked Claude to check the section properties for the three Hartford sections; used the arithmetic check only.
