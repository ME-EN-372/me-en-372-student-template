# Lab Sheet: 3D-Printed FEA Validation: Prediction-Test-Diagnose Bracket Challenge

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** FEA-01 &nbsp;|&nbsp; **Version:** 1.0 (2026-07)
**What this lab certifies:** you can estimate how much a member deflects; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.
**Shigley sections:** [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182 and [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187 (beam deflection, with the beam tables, [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047); [§19-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/628[data-uuid-654e61a9c91943fe89c43ff5335b1315]!/4), p. 982 (mesh generation) and [§19-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/632[data-uuid-22cf9d5c07394cc2bb6604ae9918a5cc]!/4/2[data-uuid-04035d2df3d6491dbd01a039424f016d]/6[data-uuid-94c7ab2c4c2449d2abc912415c8875c6]/1:783[upp%2Cort]), p. 985 (boundary conditions)
**Duration:** 2 × 50 min (Session 1 in the CAD lab or as homework; Session 2 in lecture) &nbsp;|&nbsp; **Group size:** 3 students
**Per-group materials cost:** ≈ \$8 to \$15 in the first year (printed bracket + clamp share + washers), mostly reusable

This sheet gives every team the same printed bracket. The [bracket tutorial](../fea-validation-project/index.html) is the version in which each team designs and prints its own bracket inside a set envelope, with a worked example of the hand calculation. Working alone, follow the tutorial to design and print a bracket, then use this sheet's predictions, tables and analysis on it.

---

## 1 · Learning Objectives

By the end of this two-session lab you should be able to:

1. Predict the tip deflection of a bracket under a known load three ways: hand calculation, FEA, and physical measurement, and explain why the three numbers differ.
2. Perform and document a **mesh-convergence check**, and state why a single-mesh FEA result is not evidence of anything.
3. Choose between at least two **boundary-condition idealizations** of a real clamp (perfectly fixed face vs. compliant/partial contact) and quantify how much the choice changes the prediction.
4. Distinguish **verification** ("did I solve the equations right?") from **validation** ("does my model represent the experiment?").
5. Diagnose a discrepancy between prediction and measurement by ranking candidate causes (boundary compliance, material-property uncertainty, mesh error, measurement resolution, anisotropy of the printed part) and defend the ranking with a revised prediction.

---

## 2 · Background (read **before** Session 1)

Finite element analysis (FEA) is an approximate model, and its output is controlled by choices *you* make: geometry idealization, boundary conditions, load application, element type, mesh density, and material properties. A printed PLA part adds one more layer of reality: parts printed by fused deposition modeling (FDM) are **anisotropic**. Stiffness and strength depend on print orientation, infill, and layer adhesion, so the "PLA modulus" in the material library is at best a starting guess (nominal $E$ ≈ 2.0 to 3.5 GPa depending on print parameters).

Every team receives the **same instructor-printed bracket** (same geometry, same print orientation, same filament spool). This is deliberate: when all teams test nominally identical parts, every team confronts the *same* discrepancy between model and measurement and must explain it. The class-pooled plot at the end will show whether the scatter is in the parts or in the models.

For a cantilever of length $l$ with a force $F$ at its free end, the small-deflection hand prediction of the tip deflection is (Shigley [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047, as in [L11](../weeks/week-05/l11-deflection.md))

$$y_{\max} = -\frac{F l^3}{3EI} \qquad \text{(cantilever, end force)}$$

The minus sign means downward; the tables below record the size of the deflection, $y$, in mm.

Your bracket is *not* a perfect prismatic cantilever (it has a clamped root region, fillets, and possibly ribs), which is exactly why the hand calculation, the FEA, and the measurement will all disagree, by amounts you will diagnose.

![Standardized bracket load-test setup](figures/bracket-load-test-setup.svg)

![The accountability cycle used in this lab](figures/predict-test-diagnose-cycle.svg)

**Prerequisite reading:** Shigley [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182 and [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187; for the finite element model, [L39](../weeks/week-15/l39-fea-credibility.md) and Shigley [§19-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/632[data-uuid-22cf9d5c07394cc2bb6604ae9918a5cc]!/4/2[data-uuid-04035d2df3d6491dbd01a039424f016d]/6[data-uuid-94c7ab2c4c2449d2abc912415c8875c6]/1:783[upp%2Cort]), p. 985.

---

## 3 · Warm-up (before Session 2; the P-3 prediction is committed at the start of the session)

Complete **individually** after Session 1. Your P-3 and P-5 values are **signed, committed predictions**, you will not revise them after testing; Section 7 asks you to reconcile them instead.

**P-1.** Using the dimensions of your bracket (the instructor's drawing, or your own design from the tutorial) and $E$ = 2.3 GPa (measured by the instructor for this filament batch; working alone, choose a value in the tutorial's 2.5 to 3.5 GPa range and state it), hand-calculate the tip deflection $y_{\text{hand}}$ for the test load $F$. Treat the bracket as a prismatic cantilever from the clamp face; state $I$ and $l$ explicitly.

**P-2.** Run the FEA with the *default* mesh and a fully-fixed root face. Record $y_{\text{FEA,coarse}}$ and the element count.

**P-3.** Perform a mesh-convergence check: refine the mesh at least twice and tabulate $y_{\text{FEA}}$ against element count. Report your converged $y_{\text{FEA,conv}}$. **Sign and date this value, it is your committed FEA prediction.**

**P-4.** Re-run the converged model with a second boundary-condition idealization (e.g., fix only the bolt-hole/clamped strip instead of the whole face, or add a compliant pad). Record $y_{\text{FEA,alt}}$. How much did the boundary-condition choice move the answer, in percent?

**P-5.** Write your **final committed prediction** $y_{\text{pred}}$ (you may pick either boundary-condition model or interpolate; justify in one sentence) and your predicted ranking of the three numbers ($y_{\text{hand}}$, $y_{\text{FEA}}$, $y_{\text{meas}}$) from smallest to largest, with a one-sentence physical reason. **Sign it.**

---

## 4 · Materials

### Per-group materials (3 students)

| Item | Qty | Notes |
|---|---:|---|
| Instructor-printed PLA bracket (standardized geometry, orientation, spool) | 1 | Do **not** substitute your own print in class: standardization is the point. About \$1 to \$3 of filament each. |
| Small C-clamp (2-in) | 1 | Shared from the ruler-buckling kit. Snug, do not crank: crushing the bracket root changes the boundary condition you are trying to model (and that itself is worth discussing). |
| Loading cord + washer stack or slotted weights (known weight $F$) | 1 set | Instructor pre-weighs; $F$ sized for a **deliberately large elastic** deflection (several mm), not failure. |
| Printed mm-scale fiducial card + binder clip stand | 1 | Read the deflection by eye or from phone slow-motion video. |
| Digital caliper (shared) | 1 per ~6 groups | Verify as-printed thickness: prints vary. |
| Worksheet: [`scratch/fea-validation-bracket.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch) in one member's repository, with the tables from Section 6 | 1 per group | |

---

## 5 · Procedure (Session 2, 50 min)

Work as a group of three. Rotate roles: **fixture/loader**, **reader/videographer**, **recorder**.

### Setup and measurement (15 min)

1. Verify as-printed dimensions with the caliper (root thickness, arm depth); record deviations from the drawing.
2. Clamp the bracket root to the desk edge exactly as shown in the figure; mount the fiducial card behind the tip and zero it.
3. **Before loading**, each student states their committed $y_{\text{pred}}$ aloud; the recorder types all three into the worksheet file, with no revisions from here on.
4. Hang the load $F$ smoothly. Read the tip deflection $y_{\text{meas}}$ from the fiducial (or from a phone video frame). Unload, re-zero, and repeat for **3 trials**; average.
5. Enter your team's average $y_{\text{meas}}$ into the class spreadsheet / board table (the instructor projects the growing class plot of $y_{\text{pred}}$ against $y_{\text{meas}}$, one point per team).

### Diagnosis and revised prediction (20 min)

6. Compute percent errors: hand vs. measured, converged FEA vs. measured (both boundary-condition models).
7. As a team, **rank** the candidate causes of your largest discrepancy: (a) boundary compliance at the clamp, (b) uncertain E for this print, (c) residual mesh error, (d) measurement resolution, (e) FDM anisotropy / as-printed geometry. Justify the top-ranked cause in two sentences using evidence you can point to (e.g., caliper deviation, boundary-condition sensitivity from P-4).
8. Make **one revised model change** consistent with your top-ranked cause (e.g., back-calculate an effective $E$; switch boundary-condition model; use measured thickness) and record the revised prediction $y_{\text{rev}}$. One change only: this is a diagnosis, not curve-fitting.

### Class-pooled reveal and debrief (15 min)

9. Instructor shows the completed class plot of predicted vs. measured deflection with the 1:1 line. Where does the class cloud sit: above, below, or on the line? What single physical explanation covers most teams?
10. Optional instructor demo: load one sacrificial bracket to failure under the document camera; compare the failure location to the FEA stress hot-spot.

---

## 6 · Data Tables

### Committed predictions (filled before loading: no revisions)

| Quantity | Value | Units |
|---|---:|---|
| $y_{\text{hand}}$ (P-1) | | mm |
| $y_{\text{FEA}}$, converged, fixed face (P-3) | | mm |
| $y_{\text{FEA}}$, alternate boundary condition (P-4) | | mm |
| Committed $y_{\text{pred}}$ (P-5, signed) | | mm |

### Measurement

| Trial | $y_{\text{meas}}$ (mm) |
|---:|---:|
| 1 | |
| 2 | |
| 3 | |
| **Average** | |

### Errors and revision

| Comparison | % error |
|---|---:|
| Hand vs. measured | |
| FEA (fixed face) vs. measured | |
| FEA (alternate boundary condition) vs. measured | |
| Revised prediction $y_{\text{rev}}$ vs. measured | |

Top-ranked discrepancy cause and evidence: ______________________________________________

---

## 7 · Analysis

**A-1.** *(Reconciliation.)* Which of your three committed numbers was closest to $y_{\text{meas}}$? Was your P-5 predicted ranking correct? If not, identify the specific modeling choice that misled you.

**A-2.** Your mesh-convergence table (P-3): how much did the deflection change from the default mesh to the converged mesh, in percent? If a classmate reported only a single-mesh FEA number, what specifically is wrong with treating it as "the FEA answer"?

**A-3.** Verification vs. validation: classify each of your checks (P-3 mesh study, P-4 boundary-condition comparison, Step 4 measurement) as verification or validation, one sentence of justification each.

**A-4.** Your one-change revision (Step 8): did $y_{\text{rev}}$ land closer to $y_{\text{meas}}$? Explain why a *single* physically-motivated change is more defensible than tuning several parameters until the numbers match.

**A-5.** The class plot: was the class cloud biased to one side of the 1:1 line? What does a *systematic* bias (every team off in the same direction) tell you that your team's single data point cannot?

---

## 8 · Deliverables

Each **group** commits one worksheet file, `scratch/fea-validation-bracket.md` (all tables, the discrepancy ranking, A-1 through A-5), before the end of class.

Each **student** individually:

- P-1 through P-5 worked in the writeup, with the P-3 prediction committed to [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) before loading.
- **Exit question (last 5 minutes, alone, no discussion; typed under the session's date heading in `scratch/predictions.md` and committed before you leave):** *Your FEA and your experiment disagree by 20%. In two sentences: name one verification step and one validation step you would perform before deciding which one to trust, and why "refine the mesh" cannot fix a wrong boundary condition.*

Due: **end of Session 2**.

---

## 9 · Wrap-up / Debrief Prompts (instructor-led)

- Class-pooled plot: predicted vs. measured with the 1:1 line. Discuss the systematic bias, if any (typically boundary compliance makes real brackets *more* flexible than fixed-face FEA).
- Show of hands: whose alternate boundary-condition model (P-4) moved the prediction by more than 15%? What does that imply about how much time engineers should spend on mesh density vs. boundary conditions?
- If we repeated this with a bracket each team *designed themselves* (the [tutorial's](../fea-validation-project/index.html) format), what would we gain (ownership) and what would we lose (comparability)? When is each the right choice?
- Where in industry does this exact three-way comparison happen? (Certification testing, correlation reports, digital-twin calibration.)

---

