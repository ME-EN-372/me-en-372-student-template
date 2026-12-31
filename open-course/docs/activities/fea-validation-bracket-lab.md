# Lab Sheet: 3D-Printed FEA Validation: Prediction-Test-Diagnose Bracket Challenge

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** FEA-01 &nbsp;|&nbsp; **Version:** 1.0 (2026-07)
**What this lab certifies:** you can estimate how much a member deflects; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.
**Shigley sections:** [§4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/172[data-uuid-e7d2f304bc194794b78de135a435ec6a]!/4) to [§4-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/176[data-uuid-71741d22d65c44608277f6c0eedb6c07]!/4) (beam deflection); Ch. 19 / FEA appendix (finite-element analysis overview)
**Duration:** 2 × 50 min (Session 1 in the CAD lab or as homework; Session 2 in lecture) &nbsp;|&nbsp; **Group size:** 3 students
**Per-group materials cost:** ≈ \$8, \$15 Year 1 (printed bracket + clamp share + washers), mostly reusable

> *Full handout for Activity 7.3 in `./hands-on-activities.md`. Built around a **standardized specimen** for every team, a **required mesh-convergence and boundary-condition check**, and a **percent-error diagnosis with a revised prediction**. See `./hands-on-activities-edison-round3-wow-factor.md`.*

A public web version of this activity lives at <../fea-validation-project/>.

---

## 1 · Learning Objectives

By the end of this two-session lab you should be able to:

1. Predict the tip deflection of a bracket under a known load three ways: hand calculation, FEA, and physical measurement, and explain why the three numbers differ.
2. Perform and document a **mesh-convergence check**, and state why a single-mesh FEA result is not evidence of anything.
3. Choose between at least two **boundary-condition idealizations** of a real clamp (perfectly fixed face vs. compliant/partial contact) and quantify how much the choice changes the prediction.
4. Distinguish **verification** ("did I solve the equations right?") from **validation** ("does my model represent the experiment?").
5. Diagnose a prediction, measurement discrepancy by ranking candidate causes (boundary compliance, material-property uncertainty, mesh error, measurement resolution, FDM anisotropy) and defend the ranking with a revised prediction.

---

## 2 · Background (read **before** Session 1)

FEA is an approximate model, and its output is controlled by choices *you* make: geometry idealization, boundary conditions, load application, element type, mesh density, and material properties. A printed PLA part adds one more layer of reality: FDM parts are **anisotropic**, stiffness and strength depend on print orientation, infill, and layer adhesion, so the "PLA modulus" in the material library is at best a starting guess (nominal E ≈ 2.0-3.5 GPa depending on print parameters).

Every team receives the **same instructor-printed bracket** (same geometry, same print orientation, same filament spool). This is deliberate: when all teams test nominally identical parts, every team confronts the *same* discrepancy between model and measurement and must explain it, the class-pooled plot at the end will show whether the scatter is in the parts or in the models.

For a cantilever of length L with a tip load W, the small-deflection hand prediction is

$$\delta = \frac{W L^3}{3 E I}$$

Your bracket is *not* a perfect prismatic cantilever (it has a clamped root region, fillets, and possibly ribs), which is exactly why the hand calculation, the FEA, and the measurement will all disagree, by amounts you will diagnose.

![Standardized bracket load-test setup](figures/bracket-load-test-setup.svg)

![The accountability cycle used in this lab](figures/predict-test-diagnose-cycle.svg)

**Prerequisite reading:** Shigley [§4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/172[data-uuid-e7d2f304bc194794b78de135a435ec6a]!/4) to [§4-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/176[data-uuid-71741d22d65c44608277f6c0eedb6c07]!/4); the course FEA tutorial (Activity 7.1 materials). Optional: Bailey (2015) on 3D-printed FEA validation.

---

## 3 · Warm-up (before Session 2; the P-3 prediction is committed at the start of the session)

Complete **individually** after Session 1. Your P-3 and P-5 values are **signed, committed predictions**, you will not revise them after testing; Section 7 asks you to reconcile them instead.

**P-1.** Using the bracket drawing (linked from the activity page) and E = 2.3 GPa (instructor-measured for this filament batch), hand-calculate the tip deflection δ_hand for the specified test load W. Treat the bracket as a prismatic cantilever from the clamp face; state I and L explicitly.

**P-2.** Run the FEA with the *default* mesh and a fully-fixed root face. Record δ_FEA,coarse and the element count.

**P-3.** Perform a mesh-convergence check: refine the mesh at least twice and tabulate δ_FEA vs. element count. Report your converged δ_FEA,conv. **Sign and date this value, it is your committed FEA prediction.**

**P-4.** Re-run the converged model with a second boundary-condition idealization (e.g., fix only the bolt-hole/clamped strip instead of the whole face, or add a compliant pad). Record δ_FEA,BC2, how much did the BC choice move the answer, in percent?

**P-5.** Write your **final committed prediction** δ_pred (you may pick either BC model or interpolate, justify in one sentence) and your predicted ranking of the three numbers (δ_hand, δ_FEA, δ_meas) from smallest to largest, with a one-sentence physical reason. **Sign it.**

---

## 4 · Materials

### Per-group materials (3 students)

| Item | Qty | Notes |
|---|---:|---|
| Instructor-printed PLA bracket (standardized geometry, orientation, spool) | 1 | Do **not** substitute your own print, standardization is the point. ~\$1-3 each at the BYU Prototyping Lab. |
| Small C-clamp (2-in) | 1 | Shared from the ruler-buckling kit (BOM Tier 1/2). Snug, do not crank: crushing the bracket root changes the boundary condition you are trying to model (and that itself is worth discussing). |
| Loading cord + washer stack or slotted weights (known W) | 1 set | Instructor pre-weighs; W sized for a **deliberately large elastic** deflection (several mm), not failure. |
| Printed mm-scale fiducial card + binder clip stand | 1 | Read δ by eye or from phone slow-motion video. |
| Digital caliper (shared) | 1 per ~6 groups | Verify as-printed thickness, prints vary. |
| Worksheet: [`scratch/fea-validation-bracket.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch) in one member's repository, with the tables from Section 6 | 1 per group | |

---

## 5 · Procedure (Session 2, 50 min)

Work as a group of three. Rotate roles: **fixture/loader**, **reader/videographer**, **recorder**.

### Setup and measurement (15 min)

1. Verify as-printed dimensions with the caliper (root thickness, arm depth); record deviations from the drawing.
2. Clamp the bracket root to the desk edge exactly as shown in the figure; mount the fiducial card behind the tip and zero it.
3. **Before loading**, each student states their committed δ_pred aloud; the recorder types all three into the worksheet file, no revisions from here on.
4. Hang the load W smoothly. Read the tip deflection δ_meas from the fiducial (or from a phone video frame). Unload, re-zero, and repeat for **3 trials**; average.
5. Enter your team's δ_meas average into the class spreadsheet / board table (the instructor projects the growing class plot of δ_pred vs. δ_meas, one point per team).

### Diagnosis and revised prediction (20 min)

6. Compute percent errors: hand vs. measured, converged FEA vs. measured (both BC models).
7. As a team, **rank** the candidate causes of your largest discrepancy: (a) boundary compliance at the clamp, (b) uncertain E for this print, (c) residual mesh error, (d) measurement resolution, (e) FDM anisotropy / as-printed geometry. Justify the top-ranked cause in two sentences using evidence you can point to (e.g., caliper deviation, BC sensitivity from P-4).
8. Make **one revised model change** consistent with your top-ranked cause (e.g., back-calculate an effective E; switch BC model; use measured thickness) and record the revised prediction δ_rev. One change only, this is a diagnosis, not curve-fitting.

### Class-pooled reveal and debrief (15 min)

9. Instructor shows the completed class plot of predicted vs. measured deflection with the 1:1 line, where does the class cloud sit, above, below, or on the line, and what single physical explanation covers most teams?
10. Optional instructor demo: load one sacrificial bracket to failure under the document camera; compare the failure location to the FEA stress hot-spot.

---

## 6 · Data Tables

### Committed predictions (filled before loading: no revisions)

| Quantity | Value | Units |
|---|---:|---|
| δ_hand (P-1) | | mm |
| δ_FEA, converged, fixed-face (P-3) | | mm |
| δ_FEA, alternate BC (P-4) | | mm |
| Committed δ_pred (P-5, signed) | | mm |

### Measurement

| Trial | δ_meas (mm) |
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
| FEA (alternate BC) vs. measured | |
| Revised prediction δ_rev vs. measured | |

Top-ranked discrepancy cause and evidence: ______________________________________________

---

## 7 · Analysis

**A-1.** *(Reconciliation.)* Which of your three committed numbers was closest to δ_meas? Was your P-5 predicted ranking correct? If not, identify the specific modeling choice that misled you.

**A-2.** Your mesh-convergence table (P-3): how much did δ change from the default mesh to the converged mesh, in percent? If a classmate reported only a single-mesh FEA number, what specifically is wrong with treating it as "the FEA answer"?

**A-3.** Verification vs. validation: classify each of your checks (P-3 mesh study, P-4 BC comparison, Step 4 measurement) as verification or validation, one sentence of justification each.

**A-4.** Your one-change revision (Step 8): did δ_rev land closer to δ_meas? Explain why a *single* physically-motivated change is more defensible than tuning several parameters until the numbers match.

**A-5.** The class plot: was the class cloud biased to one side of the 1:1 line? What does a *systematic* bias (every team off in the same direction) tell you that your team's single data point cannot?

---

## 8 · Deliverables

Each **group** commits one worksheet file, `scratch/fea-validation-bracket.md` (all tables, the discrepancy ranking, A-1 through A-5), before the end of class.

Each **student** individually:

- P-1 through P-5 worked in the writeup, with the P-3 prediction committed to [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) before loading.
- **Exit question (last 5 minutes, alone, no discussion; typed under today's heading in `scratch/predictions.md` and committed before you leave):** *Your FEA and your experiment disagree by 20%. In two sentences: name one verification step and one validation step you would perform before deciding which one to trust, and why "refine the mesh" cannot fix a wrong boundary condition.*

Due: **end of Session 2**.

---

## 9 · Wrap-up / Debrief Prompts (instructor-led)

- Class-pooled plot: predicted vs. measured with the 1:1 line, discuss the systematic bias, if any (typically boundary compliance makes real brackets *more* flexible than fixed-face FEA).
- Show of hands: whose alternate-BC model (P-4) moved the prediction by more than 15%? What does that imply about how much time engineers should spend on mesh density vs. boundary conditions?
- If we repeated this with a bracket each team *designed themselves* (the original Activity 7.3 format), what would we gain (ownership) and what would we lose (comparability)? When is each the right choice?
- Where in industry does this exact three-way comparison happen? (Certification testing, correlation reports, digital-twin calibration.)

---

