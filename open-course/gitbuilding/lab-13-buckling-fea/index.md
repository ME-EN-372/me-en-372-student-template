# Lab 13: Buckling Finite Element Analysis: Eigenvalue and Nonlinear Analysis

**Lab:** 13 of 14 (Th Dec 3)  
**Duration:** 50 min, in two stages: 12 min modeling Wednesday's class demo, 34 min on the column  
**Format:** computer lab; pairs at adjacent stations, one writeup per pair  
**What this lab certifies:** you can predict when a compression member buckles; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.  
**Shigley:** [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4) (Euler columns, end conditions, intermediate columns, eccentric loading)  
**Deliverable:** **Lab 13 writeup**, written with your partner and committed by each of you in your own repository (`labs/lab-13/`), link submitted on the Canvas lab writeup submission, due **Tue Dec 8, 5:00 pm Mountain Time** (pulled forward one day because Wed Dec 9 already carries HW 13 and P4a)

> *Final FEA-instruction session of the Thursday track. Builds on L36 (Euler columns and end conditions, with the Quebec Bridge case) and on L37 (Wed Dec 2: Johnson/intermediate columns and eccentric loading, with the Hartford Civic Center case). L38 (Fri Dec 4: buckling design) will use the numbers you produce here. You run the two standard FEA buckling analyses, linear eigenvalue and nonlinear large-deflection. And discover why the eigenvalue answer is an upper bound no real column reaches.*

Read this page before your section meets. Nothing is due before the session.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/2alR3RK6IZw" title="ME EN 372 Lab 13 (Stage A) - Buckling a Ruler, and a Step That Cannot Solve" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 13 (Stage A) - Buckling a Ruler, and a Step That Cannot Solve](https://www.youtube.com/watch?v=2alR3RK6IZw). BYU Machine Design.* Stage A, every click: the 250 mm ruler buckled as an eigenvalue problem off a 1 N reference load. Pinned-pinned comes back at 1.70536 N against Euler's 1.7055, fixed-fixed at 6.82021 against 6.8219, a ratio of 3.99927 against the textbook 4 - and the ratio is the number to trust, because it contains no E at all. Worth watching for one step in particular: "change both ends to Fixed Support" cannot solve, and does not fail loudly. Two Fixed Supports hold the axial translation at both ends, the column never loads, and the buckling branch returns no modes at all. The sheet has been corrected; the video shows what to do instead, and all six mode shapes for the step 5 spectrum check.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Materials & Safety

**Software / accounts (per station):** Ansys Workbench Mechanical (lab image; SolidWorks available as a backup for geometry edits), your course repository, which carries the two start files, and your Canvas login for the lab writeup submission.

**Computer-lab conduct:** save work to your network/cloud space (local drives are wiped); no food or drink at the stations; do not unplug or swap peripherals; log off before leaving so the next section gets a clean seat.

---

## Learning Objectives

By the end of this lab you should be able to:

1. Run an **eigenvalue (linear) buckling analysis** in Ansys Workbench and interpret the load multiplier λ as a critical-load prediction P_cr = λ × applied load.
2. Validate the FEA eigenvalue against the **Euler hand calculation** P_cr = π²EI/(KL)² for two end conditions, including the exact factor-of-4 check between pinned-pinned and fixed-free.
3. Run a **nonlinear large-deflection analysis** of the same column with a small geometric imperfection, and extract a practical buckling load from the load, lateral-deflection curve.
4. Quantify the **knockdown** of the nonlinear result relative to the eigenvalue prediction, and connect it to the eccentric-loading and secant discussion from L37 (an imperfect column is an eccentric column).
5. State when eigenvalue buckling is a trustworthy design number and when it is dangerously optimistic. The model-validity lesson of the Quebec Bridge and Hartford Civic Center cases.

---

## Background

_Read **before** lab._

An **eigenvalue buckling analysis** asks a purely mathematical question: at what load multiple does the *perfectly straight, perfectly elastic* structure's stiffness matrix become singular? It is the FEA counterpart of Euler's formula and inherits Euler's idealizations. A **nonlinear large-deflection analysis** instead marches the load up on a column with a real (small) crookedness and watches equilibrium evolve; lateral deflection grows hyperbolically as the load approaches the critical value, so the practical capacity lands *below* the eigenvalue number. Every real column is imperfect, which is why design curves carry knockdowns. And why the eccentric-column secant formula from L37 is the hand-calc twin of the nonlinear run in this lab.

**The lab column (start files in your course repository: [`labs/geometry/lab13-column-straight.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-column-straight.step) and [`labs/geometry/lab13-column-bowed.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-column-bowed.step)):**

- Steel rod, **circular cross-section d = 12 mm, length L = 1.0 m**, AISI 1018 CD, E = 200 GPa, S_y = 370 MPa.
- Properties you will need: I = πd⁴/64 = 1 018 mm⁴, A = 113 mm², r = d/4 = 3 mm, so **L/r ≈ 333**.
- Case 1: **pinned-pinned** (K = 1). Case 2: **fixed-free** (K = 2).
- [`labs/geometry/lab13-column-straight.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-column-straight.step): perfectly straight geometry, Static Structural + linked Eigenvalue Buckling systems, reference axial load **1 000 N**.
- [`labs/geometry/lab13-column-bowed.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-column-bowed.step): same column with a **2 mm midspan bow** (≈ L/500, a typical straightness tolerance) as the geometric imperfection, Static Structural with **Large Deflection ON**, axial load ramped 0 → 2 200 N in ≥ 20 substeps, pinned-pinned.

![Interactive 3D preview of lab13-column-straight.step](models/lab13-column-straight.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

![Interactive 3D preview of lab13-column-bowed.step](models/lab13-column-bowed.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

First check the model-validity gate from L37: with S_y = 370 MPa the Euler-Johnson transition slenderness is (L/r)₁ = √(2π²E/S_y) ≈ 103. Our column's L/r ≈ 333 is far beyond it, so Euler governs and yielding is not in play. The clean regime for this comparison. One-line callback: the Quebec Bridge chords and the Hartford roof members failed in part because they were *not* the ideal columns their designers' simple models assumed, and here you get to see exactly how much an "ideal column" answer overpredicts even for a nearly ideal rod.

![The four standard Euler end conditions with K and P_cr ratios](figures/euler-end-conditions.svg)

*Course drawing.*

**Prerequisite reading:** Shigley [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4); L36-L37 notes. **Optional video support** (legacy BYU ME 372 channel): [R20 Buckling Total](https://www.youtube.com/watch?v=eK_xiYzUYfQ) (18:40) covers the eigenvalue workflow; [Full Nonlinear Column Buckling](https://www.youtube.com/watch?v=h-T9u3COByA) (39:22) and [Nonlinear Buckling Total](https://www.youtube.com/watch?v=EzPtj275T0c) (42:54) walk the large-deflection run.

---

## Hand calculations

_Worked in your writeup; nothing is due before the session._

There is no pre-session assignment. These are the hand values your writeup compares the FEA against, and you work them in the writeup, due the Wednesday after the lab. The items marked **committed** are quick predictions: type them into `labs/lab-13/prediction-<netid>.md` in your own repository in the session's opening minutes, before you solve, so the commit time shows they came first. Committed predictions are never revised after the model runs; Section 7 asks you to reconcile them instead.

**P-1.** Hand-calculate the Euler critical load for the pinned-pinned column: P_cr,pp = π²EI/L². Show I explicitly.

**P-2.** Hand-calculate P_cr for the fixed-free case (K = 2) and write the ratio P_cr,ff/P_cr,pp as an exact fraction.

**P-3.** Verify the validity gate: compute (L/r)₁ = √(2π²E/S_y) and compare with L/r = 333. State in one sentence why the Johnson formula from L37 is *not* needed for this column.

**P-4.** Sketch the expected first buckled mode shape for each end condition (half-sine vs. quarter-sine) and mark where the maximum lateral deflection occurs.

**P-5.** **Committed knockdown prediction:** the nonlinear run uses a 2 mm bow. Predict the ratio P_NL/P_cr,pp (where P_NL is the load at which midspan lateral deflection reaches 10 mm) as a percentage, with a one-sentence rationale. There is no formula given for this, commit to an engineering estimate. **Committed**, before you solve: type it into `labs/lab-13/prediction-<netid>.md` in your own repository at the start of the session.

**P-6.** Wednesday's ruler (Sec. 5, stage A) is **250 mm** long, **25 mm** wide and **1.2 mm** thick, in a plastic with E = **3.0 GPa**. Compute I about the weak axis, then P_cr for pinned-pinned ends and for fixed-fixed ends, and write the ratio between them. Three numbers and a ratio.

*(Check: P-1 should land near 2.0 kN. If you get meganewtons or millinewtons, fix units before lab.)*

---

## Steps in this lab

1. [.](01-stage-a-model-wednesday-s-demo.md){step}
2. [.](02-stage-b-part-1-the-engineering-column.md){step}
3. [.](03-stage-b-part-2-take-the-principle-somewhere-real.md){step}
4. [.](04-individual-exit-question.md){step}
5. [.](05-record-your-data.md){step}
6. [.](06-what-to-hand-in.md){step}

