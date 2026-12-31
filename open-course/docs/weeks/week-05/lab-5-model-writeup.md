# Lab 5 model writeup: Mesh-Convergence Study (Th Oct 1)

Instructor and TA key, the writeup half. The numbers key is [`lab-05-key.md`](lab-5-key.md); this file shows what a full-marks writeup looks like, in the student template's own headings, so a TA grades against a whole target rather than a list of numbers.

**This model writeup is for version 1.0 of the sheet, which never ran.** Lab 5 on Thu Oct 1 ran version 2.1: a notched rod and a sharp corner, three screenshots and two sentences, and no stage A; [`lab-05-key.md`](lab-5-key.md) carries its model answers. The dial-gauge beam below was never loaded in class, and no earlier lab built the plate with a hole, so there was no Lab 3 archive to carry over. The numbers stay as the record of the version 1.0 target.

## What a TA looks for

| Rubric row | Full marks | Partial | Zero |
|---|---|---|---|
| Stage A demo model (4) | δ within a few percent of 1.00 mm, reaction 10 N, σ 20 MPa, hand values worked in the writeup, and the reconciliation names a real reason a measured beam reads softer than the formula (support compliance, overhang past the supports, gauge preload) | numbers right but the reconciliation only restates them, or one of the three numbers missing | section orientation wrong (δ reads 0.058 mm with the 25 mm dimension standing up) and not caught, or no hand values |
| Stage B convergence and reconciliation (6, with part 2) | at least four ladder rows with the Δ column, a stated stopping rule, converged Kt on the net section (66.7 MPa) compared to the chart 2.42 with a percent difference, A-1 names a specific cause, part 2 done to the same standard | ladder of three rows, or Kt on the gross section corrected after the histogram with the correction shown | Kt about 3.2 uncorrected (gross-section nominal), or "converged" claimed after one refinement |
| Extra credit (+2.5) | the other part-2 task at the same standard | | |

**Exit-question model answer** (coarse 120 MPa, refined 158 MPa): believe neither yet; run one more refinement and believe the refined value only if the change from 158 is under about 2 percent; the stopping rule is a change between successive meshes below a stated threshold, not closeness to a number you already expect. The two common wrong answers: "the refined one, because finer is more accurate" (no evidence of settling), and "average them" (a mesh sequence is not a sample).

**Where the numbers below come from.** Stage A and the four ladder rows are a measured reference run (Ansys 2024 R1, quadratic elements, global 4 mm, hole sizing Behavior = Hard; sibling repository `ansys/course-labs/lab05_stageA_result.txt` and the key's ladder). Element counts and run times are not in the reference record, so the model leaves them as the pair's own; a TA checks that they are present and that the count grows with each rung, not their values.

---

# Lab 05 writeup: Mesh-Convergence Study

**Lab:** 5, Thu Oct 1, 2026  **Section:** 2:00
**Pair:** Student A, Student B  **Submitted from:** Student A's repository

## Stage A: the demo from Wednesday, modeled

**What the demo was to be:** the dial-gauge beam planned for the class of Wed Sep 30 (it did not run), a 600 mm simply supported steel strip, 25 mm wide and 6 mm thick, with 20 N hung at midspan and the gauge read before the class's prediction was revealed.

Hand values (P-5): I = bh³/12 = 25 × 6³/12 = 450 mm⁴; δ = PL³/(48EI) = 20 × 600³/(48 × 200 000 × 450) = 1.000 mm; M = PL/4 = 3 000 N·mm; σ = Mc/I = 3 000 × 3/450 = 20.0 MPa; each reaction 10 N.

| Quantity | Hand value (P-5) | FEA value | % difference |
|---|---:|---:|---:|
| Midspan deflection δ (mm) | 1.000 | 1.0003 | +0.03 |
| Support reaction (N) | 10.0 | 10.00 | 0.00 |
| Peak bending stress σ (MPa) | 20.0 | 20.00 | 0.00 |



The model puts the peak moment at midspan, 3 000 N·mm, exactly where the gauge sat, and the three numbers agree with the formula to four figures because a line body is the formula. A class gauge would read a little more than the 1.00 mm prediction (the pair would write the number from the board here; the demo did not run), and the extra is the bench: the strip sat on rounded supports that give a little, and the gauge stem pushes back with its own spring, so a real beam reads softer than the ideal one.

## Objective

Does the stress concentration at a Ø10 mm hole in a 40 mm wide plate, Kt = 2.42 from Table A-15-1 on the net section, survive mesh refinement, and how far off would a single default-mesh solve have been?

## Stage B part 1: model summary

| Choice | What I used | Why |
|---|---|---|
| Geometry and idealization | 100 × 40 × 5 mm plate, Ø10 mm central hole, 2D plane stress surface body, built in this lab (no earlier lab built it) | thin plate under in-plane load; d/w = 0.25 matches the chart |
| Material | structural steel, E = 200 GPa, ν = 0.3 | stress in a linear elastic solve does not depend on E; deflection does |
| Element type | quadratic quadrilateral, plane stress, thickness 5 mm | a linear element under-reports a steep gradient |
| Mesh (element size and count at the reported result) | global 4 mm, hole edge sizing 4 → 2 → 1 → 0.5 mm, Behavior = Hard; 0.5 mm rung reported | local refinement where the gradient is; Hard so the mesher cannot bridge the hole |
| Boundary conditions | far end edge u_x = 0, one corner vertex u_y = 0 | a support set that leaves the plate free to contract; a fixed face adds a Poisson restraint that creates its own peak |
| Loads | 10 kN on the near end edge (50 MPa traction) | 50 MPa on the gross section, 10 kN over 40 × 5 mm |

## Results

Averaged nodal normal stress σ_x at the hole edge, read from a result scoped to the hole circumference at each rung:

| Run | Element size at hole (mm) | Element count | σ_max (MPa) | Kt = σ_max / 66.7 MPa | Δ Kt vs. previous (%) | Run time (s) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 (stated 4 mm) | 4 | (pair's own) | 148.8 | 2.232 | n/a | (pair's own) |
| 2 | 2 | | 157.1 | 2.356 | +5.6 | |
| 3 | 1 | | 158.8 | 2.382 | +1.1 | |
| 4 | 0.5 | | 159.7 | 2.396 | +0.6 | |



Headline: committed prediction σ_max,pred = 2.4 × 66.7 = 160 MPa; converged σ_max = 159.7 MPa; converged Kt = 2.40; chart Kt 2.42; difference −0.8 percent. The change between the last two rungs is 0.6 percent, under the 2 percent stopping rule, and the last three rungs tell one story.

Global refinement check (step 10): a global 1 mm mesh reached a Kt within 1 percent of rung 3 at roughly ten times the element count and a solve measured in minutes rather than seconds.

## Hand-calc comparison

**Hand calculation:** σ_nom,net = 10 000/(30 × 5) = 66.7 MPa; Kt = 2.42 (Howland fit; 2.4 read from the chart); σ_max,pred = 160 MPa.
**Committed prediction:** 160 MPa (Student A), 159 MPa (Student B), files linked below.
**FEA:** 159.7 MPa at the 0.5 mm rung.  **Percent difference:** −0.2 percent against 160, −0.8 percent in Kt against the chart.

The residual is chart-reading precision and a little residual mesh error, in that order. The chart is read to about ±0.05 in Kt, which is ±2 percent, larger than the gap we see, and the sequence is still rising by 0.6 percent per halving, so the exact value sits a fraction of a percent above 2.40. The support idealization does not enter: the far end is 90 mm from the hole, more than two plate widths, and the stress there reads a uniform 50 MPa.

A-2: the sequence approached from below, as P-4 predicted, because a displacement-based element averages a gradient over its own span and cannot draw a peak sharper than its shape functions. A-3: the default-mesh number, 148.8 MPa, is 7 percent under the converged value here; with the Program-Controlled 7.8 mm mesh the hole is chorded to a square and the model reports about 0.87 in Kt, which is 64 percent low, so any single-mesh number is a lower bound of unknown quality until a second mesh says otherwise. A-5: dividing by 50 MPa instead of 66.7 gives Kt = 3.19, which the chart line at 2.4 exposes at once.

## Stage B part 2: where you took it

### Case study: the mesh that sank a platform

Square hole, 10 × 10 mm with 1 mm corner radii, in the same plate, same load, same supports, same ladder (4, 2, 1, 0.5 mm at the corner), reported side by side with the round-hole ladder above. The pair's own rows go here; the reference behavior they should see (sibling repository reference runs, 2026-08-29): the round hole settles at Kt 2.434 against the chart 2.42, the 1 mm-radius square hole keeps climbing through 0.5 mm and only settles, at Kt 2.884, when the corner elements reach about 0.03 mm, and a square hole with a sharp corner never settles at all. On a 4 mm mesh the sharp square hole reads Kt 1.39, below the round hole and 43 percent under its own converged neighbor.

The tell, without being told which number is the Sleipner number, is the Δ column: a converging quantity's changes shrink by roughly the same factor each rung, and the square hole's do not. A coarse mesh at a sharp feature under-reports the very stress the feature creates, which is what the platform's tricell model did.

## Conclusion

The round-hole model can be trusted for the peak stress to within about 1 percent once the hole edge is at 1 mm elements or finer, for this load and this support set. A sharp corner cannot be trusted at any mesh until it has a real radius.

## Appendix: committed predictions

- `labs/lab-05/prediction-studenta.md` (committed 2:07 pm Thu Oct 1): σ_max,pred 160 MPa, approaches from below, Exam 1 question on shear-moment sign conventions.
- `labs/lab-05/prediction-studentb.md` (committed 2:08 pm): 159 MPa, from below, question on Mohr's circle angles.

## AI use

Asked Claude to check the Howland fit arithmetic for Kt; used the check, nothing else.
