# Lab 13: Buckling Finite Element Analysis: Eigenvalue and Nonlinear Analysis

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 13 of 14 (Th Dec 3) &nbsp;|&nbsp; **Version:** 1.1 (2026-12-02: the column is an I-beam)
**What this lab certifies:** you can predict when a compression member buckles; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.
**Shigley sections:** [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4) (Euler columns, end conditions, intermediate columns, eccentric loading)
**Duration:** 50 min, in two stages: 12 min modeling Wednesday's class demo, 34 min on the column &nbsp;|&nbsp; **Format:** computer lab; pairs at adjacent stations, one writeup per pair
**Deliverable:** **Lab 13 writeup**, written with your partner and committed by each of you in your own repository (`labs/lab-13/`), link submitted on the Canvas lab writeup submission, due **Tue Dec 8, 5:00 pm Mountain Time** (pulled forward one day because Wed Dec 9 already carries HW 13 and P4a)

> *Final FEA-instruction session of the Thursday track. Builds on L36 (Euler columns and end conditions, with the Quebec Bridge case) and on L37 (Wed Dec 2: Johnson/intermediate columns and eccentric loading, with the Hartford Civic Center case). L38 (Fri Dec 4: buckling design) will use the numbers you produce here. You run the two standard FEA buckling analyses, linear eigenvalue and nonlinear large-deflection. And discover why the eigenvalue answer is an upper bound no real column reaches.*

---

## 1 · Materials & Safety

**Software / accounts (per station):** Ansys Workbench Mechanical (lab image; SolidWorks available as a backup for geometry edits), your course repository, which carries the two start files, and your Canvas login for the lab writeup submission.

**Computer-lab conduct:** save work to your network/cloud space (local drives are wiped); no food or drink at the stations; do not unplug or swap peripherals; log off before leaving so the next section gets a clean seat.

---

## 2 · Learning Objectives

By the end of this lab you should be able to:

1. Run an **eigenvalue (linear) buckling analysis** in Ansys Workbench and interpret the load multiplier λ as a critical-load prediction P_cr = λ × applied load.
2. Validate the FEA eigenvalue against the **Euler hand calculation** P_cr = π²EI/(KL)² for two end conditions, with I taken about the I-beam's **weak axis**, including the exact factor-of-4 check between pinned-pinned and fixed-free.
3. Read the **mode shapes of a section with a weak axis**: mode 1 bends the I-beam about its weak axis, and mode 2 is the same bend about the strong axis at I_x/I_y times the load, where a round rod would give the same load twice.
4. Run a **nonlinear large-deflection analysis** of the same column with a small geometric imperfection, and extract a practical buckling load from the load, lateral-deflection curve.
5. Quantify the **knockdown** of the nonlinear result relative to the eigenvalue prediction, and connect it to the eccentric-loading and secant discussion from L37 (an imperfect column is an eccentric column).
6. State when eigenvalue buckling is a trustworthy design number and when it is dangerously optimistic. The model-validity lesson of the Quebec Bridge and Hartford Civic Center cases.

---

## 3 · Background (read **before** lab)

An **eigenvalue buckling analysis** asks a purely mathematical question: at what load multiple does the *perfectly straight, perfectly elastic* structure's stiffness matrix become singular? It is the FEA counterpart of Euler's formula and inherits Euler's idealizations. A **nonlinear large-deflection analysis** instead marches the load up on a column with a real (small) crookedness and watches equilibrium evolve; lateral deflection grows hyperbolically as the load approaches the critical value, so the practical capacity lands *below* the eigenvalue number. Every real column is imperfect, which is why design curves carry knockdowns. And why the eccentric-column secant formula from L37 is the hand-calc twin of the nonlinear run in this lab.

**The lab column (start files in your course repository: [`labs/geometry/lab13-ibeam-straight.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-ibeam-straight.step) and [`labs/geometry/lab13-ibeam-bowed.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-ibeam-bowed.step)):**

- Steel **wide-flange I-beam, 20 mm deep and 20 mm wide, with 2 mm flanges and a 2 mm web, length L = 1.0 m**, AISI 1018 CD, E = 200 GPa, S_y = 370 MPa. The web lies in the YZ plane and the flanges are parallel to X; the column runs along Z.
- Properties you will need: A = 112 mm², the same amount of steel as a 12 mm round rod (113 mm²). Weak axis (Y, through the web): I_y = 2 677 mm⁴. Strong axis (X): I_x = 7 189 mm⁴, so I_x/I_y = 2.69. r_y = √(I_y/A) = 4.89 mm, so **L/r ≈ 204** about the weak axis.
- Case 1: **pinned-pinned** (K = 1). Case 2: **fixed-free** (K = 2).
- [`labs/geometry/lab13-ibeam-straight.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-ibeam-straight.step): perfectly straight geometry, Static Structural + linked Eigenvalue Buckling systems, reference axial load **1 000 N**.
- [`labs/geometry/lab13-ibeam-bowed.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-ibeam-bowed.step): same I-beam with a **2 mm midspan bow in X**, about the weak axis (≈ L/500, a typical straightness tolerance), as the geometric imperfection, Static Structural with **Large Deflection ON**, axial load ramped 0 → 5 000 N in 20 substeps, pinned-pinned.

First check the model-validity gate from L37: with S_y = 370 MPa the Euler-Johnson transition slenderness is (L/r)₁ = √(2π²E/S_y) ≈ 103. Our I-beam's L/r ≈ 204 about its weak axis is well beyond it, so Euler governs and yielding is not in play. The clean regime for this comparison. One-line callback: the Quebec Bridge chords and the Hartford roof members failed in part because they were *not* the ideal columns their designers' simple models assumed, and here you get to see exactly how much an "ideal column" answer overpredicts even for a nearly ideal steel column.

![The four standard Euler end conditions with K and P_cr ratios](../../activities/figures/euler-end-conditions.svg)

*Course drawing.*

**Prerequisite reading:** Shigley [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4); L36-L37 notes. **Optional video support** (legacy BYU ME 372 channel): [R20 Buckling Total](https://www.youtube.com/watch?v=eK_xiYzUYfQ) (18:40) covers the eigenvalue workflow; [Full Nonlinear Column Buckling](https://www.youtube.com/watch?v=h-T9u3COByA) (39:22) and [Nonlinear Buckling Total](https://www.youtube.com/watch?v=EzPtj275T0c) (42:54) walk the large-deflection run.

---

## 4 · Hand calculations (worked in your writeup; nothing is due before the session)

There is no pre-session assignment. These are the hand values your writeup compares the FEA against, and you work them in the writeup, due the Wednesday after the lab. The items marked **committed** are quick predictions: type them into `labs/lab-13/prediction-<netid>.md` in your own repository in the session's opening minutes, before you solve, so the commit time shows they came first. Committed predictions are never revised after the model runs; Section 7 asks you to reconcile them instead.

**P-1.** Hand-calculate I about both axes of the I-beam (treat it as three rectangles: two flanges and the web between them), then the Euler critical load for the pinned-pinned column, P_cr,pp = π²EI/L², with the I that governs. Say why that one governs. Then work the same formula with the other I: that is the load mode 2 should report.

**P-2.** Hand-calculate P_cr for the fixed-free case (K = 2) and write the ratio P_cr,ff/P_cr,pp as an exact fraction.

**P-3.** Verify the validity gate: compute (L/r)₁ = √(2π²E/S_y) and compare with the I-beam's L/r about its weak axis. State in one sentence why the Johnson formula from L37 is *not* needed for this column.

**P-4.** Sketch the expected first buckled mode shape for each end condition (half-sine vs. quarter-sine), mark where the maximum lateral deflection occurs, and say which way the I-beam moves, X or Y.

**P-5.** **Committed knockdown prediction:** the nonlinear run uses a 2 mm bow. Predict the ratio P_NL/P_cr,pp (where P_NL is the load at which the midspan lateral deflection added to the 2 mm bow reaches 10 mm) as a percentage, with a one-sentence rationale. There is no formula given for this, commit to an engineering estimate. **Committed**, before you solve: type it into `labs/lab-13/prediction-<netid>.md` in your own repository at the start of the session.

**P-6.** Wednesday's ruler (Sec. 5, stage A) is **250 mm** long, **25 mm** wide and **1.2 mm** thick, in a plastic with E = **3.0 GPa**. Compute I about the weak axis, then P_cr for pinned-pinned ends and for fixed-fixed ends, and write the ratio between them. Three numbers and a ratio.

*(Check: P-1 should land near 5.3 kN. If you get meganewtons or millinewtons, fix units before lab; if you get 14 kN, you used the strong axis.)*

---

## 5 · Procedure (50 min)

Work in **pairs at adjacent stations**. One station drives, the other keeps the data table and cross-checks every number. Swap roles between the stages.

### Stage A: model Wednesday's demo (0-12 min, 3 pts)

In class on Wed Dec 2 a ruler was pushed end-on until it bowed, first held loosely between fingertips and then clamped at both ends, and the clamped one took visibly more before it went. Nothing about the ruler changed except how its ends were held. Stage A is that ruler, rebuilt in Ansys, and it is the same eigenvalue solve stage B runs, on the one column in this course you can buckle with a finger.

1. New **Static Structural** system with an **Eigenvalue Buckling** system dragged onto its Solution cell. Create a line body **250 mm** long with a **25 × 1.2 mm** rectangular section, and a custom material with E = **3.0 GPa**, ν = **0.35**.
2. **Pinned-pinned:** a Remote Displacement at each end. At the **base**: all three translations fixed, the rotation *about the column axis* fixed, the two bending rotations free. At the **loaded end**: the two lateral translations fixed, the **axial translation free**, all rotations free. (Both halves of that were measured on the posted file. Holding all three translations at both ends locks the column against its own shortening, so it never loads: the pinned case then finds a zero-energy mode first and refuses to solve, and the fixed-free case returns a multiplier of about −7.8×10⁵. Leaving the axial rotation free at *both* ends is subtler and worse, because it can look right: the fixed-free case returns six eigenvalues of exactly zero, but the pinned case returns the correct buckling load to within a tenth of a percent (that one was measured on the 12 mm round rod this lab used before Dec 3, which is why the number quoted for it in earlier printings, λ₁ = 2.0074, is a thousand times this ruler’s 1.70536). And then modes 2 to 6 all come back at that same load instead of climbing 1 : 4 : 9. The load is right and the spectrum is rubbish, which is why step 5 asks you to check the ratios.) **1 N** compressive axial reference load. Request the first **6** modes and solve. A 25 × 1.2 mm rectangle has a very definite weak axis, so the six come back distinct and climbing, in the ratio 1 : 4 : 9 : 16 : 25 : 36. (Stage B’s I-beam has a weak axis too, but its strong axis is only 2.7 times stiffer, so there mode 2 is the strong-axis bend rather than the weak axis's second shape. A round rod has no weak axis at all, and its modes arrive in identical pairs.) Record the load multiplier λ₁ and P_cr = λ₁ × 1 N in Table 6-0. Check the mode shape bows about the **weak** axis: if it bows the wide way, your section orientation is wrong and every number today will be off by a factor of 434.
3. **Fixed-fixed:** clamp the **base** with a Fixed Support. At the **loaded end**, keep the Remote Displacement and change it: the two lateral translations fixed, **all three rotations now fixed**, and the **axial translation still free**. Re-solve and record λ₁ and P_cr again.

    Do **not** put a Fixed Support at both ends, however natural that reads. A Fixed Support holds all three translations, so a column with one at each end cannot shorten, never develops any compressive load, and the eigenvalue solve comes back with nothing at all: no λ₁, no modes, *Solve Required* still showing on the buckling branch. That is the same failure step 2 warns about, and it is the reason the axial translation is left free at the loaded end in both cases. Measured on the posted model, 2026-08-31: both ends fixed returns no solution; the version above returns 6.82021 N.
4. Form the FEA ratio P_cr,ff-ff / P_cr,pp and put it in Table 6-0 beside your P-6 ratio.
5. **Reconcile with the demo:** two sentences in your writeup. Does your ratio come out at the textbook 4, and is a factor of 4 what the two ruler tests looked like in class? Then: your answer is around a newton and a half, so say what that means for how carefully anyone needs to hold a ruler, and what it would take to make the same ruler carry a kilonewton. (Hand check, from P-6: I = 3.6 mm⁴, P_cr,pp ≈ 1.71 N, P_cr,ff-ff ≈ 6.82 N, ratio 4. The posted model gives 1.70536 N and 6.82021 N, a ratio of 3.99927.)

### Stage B, part 1: the engineering column (12-43 min)

**Eigenvalue analysis, pinned-pinned (14-22 min).** Same solve you just ran in stage A, now on a steel I-beam that buckles at about three thousand times the ruler's load.

1. Import [`labs/geometry/lab13-ibeam-straight.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-ibeam-straight.step) into a **Static Structural** system, then drag an **Eigenvalue Buckling** system onto its Solution cell so the two are linked. Set up the static run: **1 000 N** compressive axial force on the top face, pinned-pinned supports exactly as in Stage A step 2 (base: three translations plus the axial rotation fixed; loaded end: lateral translations fixed, axial free, rotations free). In the buckling system request the **first 6 modes** (on the I-beam each one is different; P_cr uses mode 1). The 1 000 N is a *reference* load. The eigenvalue solver returns a load multiplier, so P_cr = multiplier × 1 000 N, and any reference load would do.
2. Solve. Record **load multiplier λ₁**; compute P_cr,FEA = λ₁ × 1 000 N. Animate mode 1 and confirm it matches your P-4 sketch, including the direction: it should move in X. Note λ₂ and λ₃ and identify both shapes: which way each one moves, X or Y, and how many half-waves it has. Check λ₂/λ₁ against I_x/I_y and λ₃/λ₁ against 4.
3. Compute the percent difference between P_cr,FEA and your committed P-1 value. (It should be small. This is a *verification* of the FEA against a case with an exact solution.)

**Eigenvalue analysis, second end condition (22-28 min).**

4. Change the boundary conditions to **fixed-free**: replace the base support with a Fixed Support and delete the top lateral restraint (leave the axial load).
5. Re-solve. Record λ₁ and P_cr,FEA,ff. Form the FEA ratio P_cr,ff/P_cr,pp and compare with your P-2 exact fraction. This end-condition ratio is the cleanest single check that your BCs mean what you think they mean.

**Nonlinear large-deflection analysis (28-41 min).** This is the part stage A has no equivalent of, and it is where the afternoon's real lesson is.

6. Import [`labs/geometry/lab13-ibeam-bowed.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-ibeam-bowed.step) into a fresh Static Structural system (swap driver/recorder roles). The 2 mm midspan bow, in X about the weak axis, is already in the geometry. That is the only thing the file carries, and it is the thing you cannot easily draw in five minutes. Set the rest: pinned-pinned as before (same two Remote Displacements; check each one's *X/Y/Z Coordinate* reads the end-face centre, (0, 0, 0) and (0, 0, 1000) mm, because a remote point that is not on the axis loads the column along a tilted line and hides most of the bow), **Analysis Settings → Large Deflection ON**, axial load ramped 0 → 5 000 N in **20 substeps** (Initial, Minimum and Maximum Substeps 20, 20 and 1000), and a **Directional Deformation** probe in the bow direction (**X** for the posted file). The ramp stops at 95 percent of P_cr on purpose: the solver crawls near P_cr, and everything this run measures happens below it. Large Deflection OFF is the classic silent failure here: the run completes, the column never bends, and you conclude the imperfection did not matter.
7. Solve (expect about 5 minutes; solve before saving the project to a network drive, which is several times slower). While it runs, write your eigenvalue results into the Section 6 table.
8. Chart the probe: **midspan lateral deflection vs. applied load**. Record the lateral deflection at 1 000, 2 000, 3 000, 4 000 and 4 500 N, and the **last converged load** if the solver stops early.
9. Extract **P_NL = the load at which the midspan lateral deflection reaches 10 mm** (interpolate between substeps). Directional Deformation starts from the bowed shape, so this is 10 mm added to the 2 mm bow. Compute the knockdown ratio P_NL/P_cr,FEA,pp and compare with your committed P-5 prediction.

**Compare (41-43 min).**

10. Put your pair's **eigenvalue % error vs. Euler** and **knockdown ratio P_NL/P_cr** side by side. The first should be small (verification: you solved the same math Euler did); the second depends on modeling choices, which is the imperfection-sensitivity story. Discuss both with your partner.

### Stage B, part 2: take the principle somewhere real (43-46 min in lab, finish after)

11. Choose **one** of the two tasks below, set it up before you leave, and finish it in your writeup by Tue Dec 8. Doing the other one too is worth up to 2.5 points of extra credit. Both are graded for accuracy against the rubric in section 8, not for completion.
    - **Case study: the Hartford Civic Center roof, 1978.** The space-frame roof came down under snow, hours after a sold-out event had emptied it, and the compression members had been built as cruciform sections made of four angles. At home, take three sections of **equal cross-sectional area**: a cruciform of four angles, an I-section, and a square tube. Compute I, the radius of gyration r, the slenderness KL/r at a 6 m length, and the Euler load of each, as ratios to the cruciform. One paragraph: for the same weight of steel, how much more load does the tube carry, and what does that say about choosing a section by area? Source material: `outputs/case-studies/sources/10_hartford-civic-center-roof-1978-space-frame-buckling/`. Report the section properties you used and where they came from; do not attempt Hartford's own members, whose original geometry is not established.
    - **Your own everyday example.** Section 5 of the everyday-examples guide collects the slender compression members around you: a tent pole, a folding-chair leg, a bike spoke, a shelf standard, a soda can wall. Pick one, measure its length and section, estimate E, and compute P_cr for the end conditions it actually has. One paragraph: how does that compare with the load it really carries, what is the safety factor, and is the end condition you assumed the one the part actually gets?

### Individual exit question (46-50 min)

12. Answer the exit question in Section 8 **alone, no discussion**, on the Canvas lab writeup submission, before you leave. The submission is not complete without it.

---

## 6 · Data Tables

### Table 6-0: Stage A, the ruler-column demo modeled

| Quantity | Hand value (P-6) | FEA value | % difference |
|---|---:|---:|---:|
| Weak-axis I (mm⁴) | | n/a | arithmetic, not a model output |
| P_cr, pinned-pinned (N) | | | |
| P_cr, fixed-fixed (N) | | | |
| Ratio P_cr,ff-ff / P_cr,pp | | | should be 4 |

### Committed predictions (from the file you committed before solving: copy, do not revise)

| Quantity | Value | Units |
|---|---:|---|
| P_cr,pp Euler (P-1) | | N |
| P_cr,ff Euler (P-2) | | N |
| Exact ratio P_cr,ff/P_cr,pp (P-2) | | n/a |
| Predicted knockdown P_NL/P_cr (P-5, as committed) | | % |

### Table 6-1: Eigenvalue results

| Case | λ₁ | P_cr,FEA (N) | % diff vs. Euler hand calc |
|---|---:|---:|---:|
| Pinned-pinned, mode 1 (weak axis) | | | |
| Pinned-pinned, mode 2 (strong axis; hand value uses I_x) | | | |
| Fixed-free | | | |

FEA end-condition ratio P_cr,ff/P_cr,pp = ________ (exact fraction expected: ________)

### Table 6-2: Nonlinear run (2 mm bow, pinned-pinned)

| Applied load (N) | Midspan lateral deflection (mm) |
|---:|---:|
| 1 000 | |
| 2 000 | |
| 3 000 | |
| 4 000 | |
| 4 500 | |
| Last converged load: ________ N | |

**P_NL** (load at 10 mm lateral) = ________ N &nbsp;&nbsp; **Knockdown P_NL/P_cr,FEA,pp** = ________ %

---

## 7 · Analysis (feeds the writeup: answer all four)

**A-1.** *(Reconciliation.)* Report both eigenvalue percent differences vs. Euler and the knockdown ratio vs. your committed P-5 prediction. For the larger of the two eigenvalue errors, name the cause (mesh density, BC realization via remote points, shear deformation, pick one with a reason).

**A-2.** Verification vs. validation: the eigenvalue-vs-Euler check and the nonlinear-vs-eigenvalue comparison play different roles. Classify each and justify in one sentence apiece. (Hint: Euler *is* the same idealized math; the bowed column is a step toward the real world.)

**A-3.** Sketch (or export) the load-deflection curve from Table 6-2 and mark P_cr,FEA on the load axis. Why can the nonlinear curve approach but never cross that line, and what would change if the bow were 6 mm instead of 2 mm?

**A-4.** One-line model-validity callback: the Quebec Bridge chords were latticed built-up members and the Hartford roof was a space truss with unbraced-length surprises. In two sentences, explain why an eigenvalue analysis of an *idealized* member geometry could have looked reassuring for either structure while the real member was much weaker.

---

## 8 · Deliverables and scoring

**One writeup per pair**, ≤3 pages, written together; each partner commits it in their own repository under `labs/lab-13/`, with your model files beside it. Submit the **link to that folder** on the Canvas lab writeup submission. Due **Tue Dec 8, 5:00 pm Mountain Time** (pulled forward one day because Wed Dec 9 already carries HW 13 and P4a). It contains:

- **Stage A** (½ page): the two mode-shape images, Table 6-0, and the two-sentence reconciliation with the two ruler tests from class.
- **Stage B part 1**: model-summary table (geometry, element type, mesh, BCs, loads, material); annotated result figures; Tables 6-1 and 6-2; the load-deflection chart; the end-condition ratio check; P_NL extracted and reconciled against your committed P-5 knockdown (A-1 to A-4 content).
- **Stage B part 2** (≤1 page): your chosen task, the Hartford section comparison or your own slender member, per step 11. The optional second task goes in the same writeup under its own heading.
- **Hand calculations** P-1 to P-6 in the writeup, with both partners' committed P-5 predictions linked.
- **Exit question (last 4 minutes, alone, no discussion, on the Canvas lab writeup submission):** *Your eigenvalue analysis said about 5.3 kN, but the bowed column never carried it. In two sentences: why is the eigenvalue result an upper bound, and what feature of every real column does the eigenvalue analysis fundamentally ignore?* The submission is not complete without it.

### Scoring (10 points, graded for accuracy against the rubric, not completion)

| Item | Pts |
|---|---:|
| Stage A: ruler modeled for both end conditions, ratio of 4 recovered against the hand values worked in the writeup, and reconciled with the class demo | 4 |
| Stage B: eigenvalue verification and end-condition ratio correct, nonlinear knockdown extracted and reconciled against the committed prediction, and part 2 done accurately | 6 |
| **Extra credit:** the other part-2 task, same accuracy standard | +2.5 |

The instructor key carries the row-by-row rubric behind each line.

---

## 9 · Wrap-up / Debrief Prompts (instructor-led)

- Ask pairs for both numbers: why do the eigenvalue errors agree across the room while the knockdown ratios do not? What does each spread measure, the solver or the modeling choices?
- Where should tomorrow's L38 design factors come from: the eigenvalue number, the nonlinear number, or a code curve calibrated on thousands of imperfect columns?
- The 2 mm bow was an *assumed* imperfection. In practice, who tells you the imperfection amplitude. The FEA, the mill certificate, or a tolerance standard. And what do you do when you don't know it?
- Quebec Bridge / Hartford closing thought: both failures involved members whose *real* stiffness or bracing differed from the model. Which of today's two analyses would have been likelier to expose that, and why might even it have missed it?

---

