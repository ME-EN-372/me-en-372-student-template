# Lab Sheet: Semester Design-Build-Test Competition: Scaffolded Prediction-to-Failure Challenge

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** DBT-02 &nbsp;|&nbsp; **Version:** 1.0 (2026-07)
**What this lab certifies:** you can draw the free body and the shear-moment diagrams of a real part; estimate how much a member deflects; choose a static failure theory and defend the safety factor it gives; predict when a compression member buckles; build a finite element model you can defend, and know when to trust it; work a problem with the structured method this course grades; and take the analysis to a real product and write it up.
**Shigley sections:** [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114 (bending stress); [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182 to [§4-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/176[data-uuid-71741d22d65c44608277f6c0eedb6c07]!/4), p. 189 (deflection) and [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]), p. 218 to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4), p. 221 (buckling); [§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4), p. 259 to [§5-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/226[data-uuid-69a26e135e2a405ebc278589a2e40d86]!/4/2[data-uuid-d66ca7131eeb45cb883a4fbdb3eb3a83]/8[data-uuid-735b3e816ce54b51840be4fd5cd55f37]/3:106[ail%2Cure]), p. 278 (static failure); [§19-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/632[data-uuid-22cf9d5c07394cc2bb6604ae9918a5cc]!/4/2[data-uuid-04035d2df3d6491dbd01a039424f016d]/6[data-uuid-94c7ab2c4c2449d2abc912415c8875c6]/1:783[upp%2Cort]), p. 985 (boundary conditions in a finite element model)
**Duration:** semester-long (3-4 class touchpoints + homework); one 50-min test-day class &nbsp;|&nbsp; **Group size:** 5-6 students (~15 teams at 90 students)
**Per-team materials cost:** ≈ \$5 to \$10 build materials; class-level fixtures ≈ \$180 to \$410 one-time

The step-by-step version of this activity is the [design-build-test tutorial](../design-build-test/index.html), written for the two-session [mini competition](design-build-test-mini-competition-lab.md); its checkpoints and test day are the same skills at a smaller scale.

---

## 1 · Learning Objectives

By the end of this project you should be able to:

1. Convert a structure of your own design into a defensible free-body diagram, load path, and set of boundary conditions.
2. Distinguish, in predictions and in the post-mortem, stiffness (deflection) from strength, and instability-driven buckling from material yielding or fracture.
3. Select and apply an appropriate static failure criterion at your structure's critical location, and predict the first failure mode and load in writing before testing.
4. Build an FEA model whose convergence and boundary-condition choices are documented and checked, and use it to corroborate (not replace) hand analysis.
5. Diagnose, individually and in writing, why your structure's measured stiffness and failure load differed from prediction, attributing the error among material properties, geometry, joints, boundary conditions, mesh, and failure-model choice.

---

## 2 · Background

This is the capstone activity of the course's hands-on sequence: each team designs, analyzes, fabricates, and publicly tests a load-bearing structure to failure. Unlike an open-ended competition, **every team works to the same specification**, identical design envelope, material allowance (balsa batch or tightly volume-capped 3D-print allocation), attachment interface, and loading geometry. The constraint is what makes the final leaderboard meaningful and what forces the interesting engineering: within a fixed material budget, stiffness, strength, and buckling resistance must be traded against each other deliberately.

Scoring reflects professional practice: **prediction accuracy and failure diagnosis are weighted above maximum load.** Strength-to-weight remains a live (and loud) secondary competition, with separate recognition for best prediction, best strength-to-weight, and best failure diagnosis, so there are multiple ways to "win."

A note on scope: a balsa truss mainly exercises axial members, joints, and buckling; a printed bracket emphasizes continuum stress and layer effects. Checkpoints CP-1, CP-2 and CP-4 are **individual**, so each student's own analysis is on file beside the team's. This project supplements, and does not by itself replace, individual assessment of the course outcomes.

![Standardized load-test setup](figures/bracket-load-test-setup.svg)

![The accountability cycle used in this project](figures/predict-test-diagnose-cycle.svg)

**Prerequisite reading:** most of the course: Shigley [Chapters 3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/120[data-uuid-14a05948c766434991e806e48c21f5e5]!/4) to 5 and the buckling sections, [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]), p. 218 to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4), p. 221; for the finite element model, [L39](../weeks/week-15/l39-fea-credibility.md).

---

## 3 · Checkpoints (staged across the semester; CP-1, CP-2, CP-4 are individual)

**No specimen is accepted on test day without all four checkpoints on file.** CP-4 is committed to your repository, and the commit time is what seals it: it cannot be revised.

**CP-1, free-body diagram (FBD) and load path** *(individual; due ~week 8).* Your own FBD of the team's frozen design under the specified test load: reactions at the standard interface, load path from load point to supports, critical member/section marked, expected first failure mode named and justified in two sentences.

**CP-2, Hand prediction** *(individual; due ~week 10).* Predicted stiffness (N/mm at the load point) and predicted first-failure load and mode, with the governing calculation shown: axial/bending stress at the critical section with the chosen failure criterion, **or** Euler/Johnson buckling of the critical compression member, whichever governs, with one line showing you checked both.

**CP-3, finite element analysis (FEA) verification** *(team; due ~week 12).* Model of the frozen design including: mesh-convergence table (peak stress and load-point deflection at ≥ 3 refinements), boundary-condition statement with a photo of the real interface next to the modeled constraint, and predicted stiffness + peak-stress location. One paragraph: where the FEA and CP-2 hand numbers disagree and which you trust more, and why.

**CP-4, Committed prediction** *(individual; due 48 h before test day).* Committed to your repository: failure load (N), failure location (marked sketch), failure mode. Within-team disagreement is expected and is discussed in the debrief.

---

## 4 · Materials & Safety

### Per-team allocation (identical for all teams)

| Item | Qty | Notes |
|---|---:|---|
| Balsa allocation (single batch) **or** 3D-print volume cap (e.g., ≤ 60 cm³ PLA, instructor-sliced) | fixed | Volume cap keeps print queues and recurring cost feasible (a flat \$50 recurring estimate is optimistic for 15 printed brackets without a cap). |
| Standard adhesive (wood/tacky glue, shared) | n/a | Joints cure ≥ 24 h before test day. |
| Interface template + envelope card | 1 | Mandatory mounting pattern and load-point geometry; out-of-envelope builds are tested last and not scored. |

### Class-level equipment (test day)

| Item | Qty | Notes |
|---|---:|---|
| Pre-mounted loading fixture: screw-loaded frame with load cell **or** calibrated weights + hanging platform | 1 | \$150 to \$350 one-time; borrow a load cell where possible. |
| Dial indicator or fiducial-scale rig for stiffness reading | 1 | \$30 to \$60; measures load-point deflection at a standard sub-critical load before each run to failure. |
| Polycarbonate shield | 1 | Stays between the specimen and the audience; fragments at failure. |
| Projector: live force-displacement plot + leaderboard; phone on tripod for slow-motion | 1 | The whole-room spectacle mechanism. |

### Safety

- Only the instructor or TA operates the fixture and adds load; the polycarbonate shield stays between the specimen and the audience, because failure launches fragments.
- Printed-part variant: sweep PLA shards between tests; they are sharper than balsa.

---

## 5 · Procedure: Test Day (50 min)

1. **(0-5 min) Prediction polling.** All committed CP-4 predictions are already on the projected leaderboard. Quick class poll: for the first three specimens, everyone (not just the owning team) votes on the failure mode by show of hands, spectators become predictors.
2. **(5-35 min) Testing, ~10-15 teams on the pre-mounted fixture.** For each team (~2 min): mount against the standard interface → record deflection at the standard sub-critical load (stiffness point) → load smoothly to failure while the force-displacement trace draws live on the projector → record F_fail, location, mode; slow-motion replay while the next team mounts.
3. **(35-45 min) Small-group failure diagnosis.** Teams examine their broken specimen and draft the skeleton of the individual discrepancy analysis: measured vs. predicted stiffness and failure load (percent errors), failure mode match/mismatch, and a first-cut ranked attribution (material properties / geometry & workmanship / joints / boundary conditions / mesh / failure-model choice).
4. **(45-50 min) Individual exit question** (Section 8), then awards: best prediction, best strength-to-weight, best failure diagnosis (announced next class, after the one-pagers are graded).

---

## 6 · Data Tables

### Predictions on file (committed before test day)

| Quantity | Hand (CP-2) | FEA (CP-3) | Units |
|---|---:|---:|---|
| Stiffness at load point | | | N/mm |
| First-failure load | | | N |
| Failure mode / location | | |  |

### Test result

| Quantity | Value |
|---|---|
| Specimen mass (g) | |
| Measured stiffness (N/mm) | |
| F_fail,meas (N) | |
| Failure location / mode | |
| Strength-to-weight (N/g) | |

### Errors

| Comparison | % error |
|---|---:|
| Stiffness: hand vs. measured | |
| Stiffness: FEA vs. measured | |
| Failure load: CP-2 vs. measured | |
| Failure load: best individual CP-4 vs. measured | |

---

## 7 · Analysis → the individual discrepancy one-pager

Due before the next class, **one page, individual** (this is the core graded artifact):

**D-1.** Percent errors for stiffness and failure load (hand and FEA vs. measured), stated plainly.

**D-2.** Failure-mode verdict: did the structure fail by the predicted mode at the predicted location? If not, state precisely which modeling assumption the physical evidence contradicts (photograph or sketch of the fracture/joint/buckle required).

**D-3.** Ranked attribution of the dominant error among: material properties, geometry/workmanship, joints, boundary conditions, mesh/discretization, failure-model choice. Top-ranked cause defended with evidence; one sentence on each rejected candidate.

**D-4.** The fix: the single change to your *analysis* (not your build) that would most improve next iteration's prediction, and the specific test or measurement that would confirm it.

---

## 8 · Deliverables

Each **team**: CP-3, the test-day data tables, and the labeled broken specimen.

Each **student** (individually): CP-1, CP-2, the committed CP-4, the discrepancy one-pager (D-1 to D-4), and the exit question below.

- **Exit question (test day, last 5 minutes, alone, no discussion):** *Your specimen's measured stiffness was within 10% of FEA, but its failure load was 35% below prediction. In two sentences: what class of error explains agreement in stiffness but not strength, and which checkpoint should have caught it?*

---

## 9 · Wrap-up / Debrief Prompts (instructor-led, next class after grading)

- Leaderboard post-mortem: distribution of prediction errors across ~15 teams; was the class bias in stiffness, strength, or both, and what does that split diagnose (boundary conditions vs. strength model)?
- Best-diagnosis award walkthrough: read the winning one-pager's D-3 aloud; what made its attribution defensible where others hand-waved?
- Truss teams vs. bracket teams (if both options ran): which learning outcomes did each build actually exercise, and what did each *miss*? (A balsa truss under-serves beam deflection and multiaxial failure theory.)
- Individual CP-4s inside one team often spanned ±50%. What does that spread say about the difference between a team artifact and individual mastery?
- Where does this exact ritual exist professionally? (Wing static tests, pressure-vessel burst tests, crash-test correlation.)

---

