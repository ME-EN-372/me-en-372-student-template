# Lab 8: Shaft with Keyway: Extracting Kt from Finite Element Analysis vs. Charts

**Lab:** 8 of 14 (Th Oct 22)  
**Duration:** 50 min, in two stages: 12 min modeling Wednesday's class demo, 34 min on the keyseat  
**Format:** computer lab; pairs at adjacent stations, one writeup per pair  
**What this lab certifies:** you can compute the stresses in a part and its life under static and fatigue loads; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.  
**Shigley:** [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) (stress concentration); [§7-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/292[data-uuid-78f572c089ae481db53414e8770087c4]!/4) & Shigley Table 7-1 (keys and keyseats); [§6-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4) (notch sensitivity, q → Kf)  
**Deliverable:** **Lab 8 writeup**, written with your partner and committed by each of you in your own repository (`labs/lab-08/`), link submitted on the Canvas lab writeup submission, due Wed Oct 28, 5:00 pm Mountain Time

> *L21 (Wed Oct 21) gave you notch sensitivity q and Kf = 1 + q(Kt − 1). In this session you generate your own Kt, not from a chart, but from a converged FEA of a keyseat fillet. Check it against the published chart value, and then turn it into a fatigue Kf. Teams with usable teardown-shaft dimensions are encouraged to substitute their real shaft (see §3.3).*

Read this page before your section meets. Nothing is due before the session.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/Gvxx0r0jnSA" title="ME EN 372 Lab 8 (Stage A) - Two Paper Clips, and What a Notch Multiplies" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 8 (Stage A) - Two Paper Clips, and What a Notch Multiplies](https://www.youtube.com/watch?v=Gvxx0r0jnSA). BYU Machine Design.* Stage A, every click, both bars built and solved on camera: a plain bar and a notched one, both plane stress, so the stress concentration is measured rather than looked up. The plain bar is the gate - it has to return 50.0000 MPa across a far-field grid before the notched number means anything. The part worth the ten minutes is scoping. Read the peak off a whole-model legend and you get a number set by the loaded edge; scope it to the notch arcs and the number changes, and only the scoped one means anything. Then the mesh ladder: without local sizing the notch reads 16 % below the converged value, and the ladder only settles once the elements are small against the radius. One number to be careful with: Total Deformation reads 0.025016 mm where the hand FL/AE is 0.025000, because it carries Poisson contraction off a corner datum; Directional Deformation in X is the elongation. Watch it before the session.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Materials & Safety

**Software / accounts:** Ansys Workbench Mechanical (computer-lab image; SolidWorks available for geometry edits); the start file [`labs/geometry/lab08-keyseat-shaft.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-keyseat-shaft.step) from your course repository; your Canvas login for the completion-sentence submission.

**Computer-lab conduct:** food and drinks away from the workstations; save to your own cloud/GitHub space, not the local drive (lab machines wipe on logout); do not close your partner's session when rotating driver/navigator roles.

---

## Learning Objectives

By the end of this lab you should be able to:

1. Extract a stress-concentration factor from an FEA result: identify the correct peak stress, divide by the correct **nominal** stress, and defend both choices.
2. Demonstrate that a Kt from an unconverged mesh is meaningless, using a fillet-refinement convergence table.
3. Compare an FEA-extracted Kt for an end-milled keyseat in torsion to the handbook value (Shigley Table 7-1 / Peterson-style charts) and explain the % difference.
4. Convert the extracted Kt into a fatigue stress-concentration factor Kf using notch sensitivity q (L21 material), and state when Kt vs. Kf is the right factor to use.

---

## Background

_Read **before** lab._

### 3.1 Why keyseats

A keyseat is one of the most common, and most-missed, stress raisers in machine design: the sharp fillet at the bottom of the slot sits exactly where the shaft carries its full torque. Shigley Table 7-1 gives the standard values for an **end-milled keyseat with r/d = 0.02**: Kt = 2.14 in bending and **Kts = 3.0 in torsion**. Those numbers came from photoelastic experiments on one specific geometry; your FEA models a slightly different (fully 3D, semicircular-ended) keyseat, so expect agreement within roughly 10-20%, not to three digits.

The chart convention matters: keyseat Kt values are defined against the **gross-section** nominal stress of the *unnotched* shaft,

> τ_nom = 16 T / (π d³)  (torsion) &nbsp;&nbsp;&nbsp; σ_nom = 32 M / (π d³)  (bending)

so you must use the same convention when you extract Kt from FEA: **Kts,FEA = τ_max,FEA / τ_nom**, with τ_max taken from the *maximum shear stress* result (not von Mises, von Mises in pure shear is √3·τ, and mixing conventions is the classic way to "measure" a wrong Kt).

### 3.2 Default model (start file [`labs/geometry/lab08-keyseat-shaft.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-keyseat-shaft.step))

![Interactive 3D preview of lab08-keyseat-shaft.step](models/lab08-keyseat-shaft.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

| Item | Value |
|---|---|
| Shaft | Stepped: Ø32 mm × 50 mm (fixed end) → Ø25 mm × 100 mm; overall length 150 mm |
| Shoulder fillet | r = 2 mm (a second, milder stress raiser, Kts ≈ 1.3; the keyseat governs) |
| Keyseat (end-milled, DIN 6885 proportions for a 25 mm shaft, 8 × 7 key) | width 8 mm, depth 4.0 mm, length 32 mm with semicircular ends; centered 50 mm from the free end |
| Keyseat bottom-corner fillet | **r = 0.5 mm** (r/d = 0.02, matches the Shigley Table 7-1 row) |
| Load | T = 60 N·m applied as a Moment to the free-end face |
| Support | Fixed Support on the Ø32 end face (≥ 1 diameter from any raiser, St. Venant is satisfied) |
| Material | Structural steel, E = 200 GPa, ν = 0.3; take S_ut = 600 MPa for the q lookup |

Hand numbers your writeup should reproduce: τ_nom = 16(60)/(π·0.025³) ≈ **19.6 MPa**, so the chart prediction is τ_max ≈ 3.0 × 19.6 ≈ 59 MPa at the keyseat fillet.

### 3.3 Teardown-shaft option (encouraged)

If your teardown product (Lab 1 teams) has a keyed or keyseated shaft, substitute it for the default model. Minimum requirements, confirm with a teaching assistant (TA) in the first 10 minutes:

- Measured shaft diameter and keyseat width/depth (calipers), and a **stated** fillet radius (measure with a radius gauge if available; otherwise assume r/d = 0.02 and say so, the assumption becomes a reconciliation item);
- A defensible torque estimate with its source (motor nameplate, hand calc from P3 work, or a stated bound);
- Both partners' hand calcs redone for the real dimensions, and the chart lookup done at *your* r/d (Peterson-style chart or Shigley Table 7-1 if r/d ≈ 0.02).

**Optional video support** (legacy BYU ME 372 channels): *Shaft with Keyway Analysis* (23 min) and *Kt example* (26 min) on the legacy channel (<https://www.youtube.com/@me372byu6/videos>), and [Stress Concentrations](https://www.youtube.com/watch?v=LMSqG44XFyA) (38 min) on the newer channel.

---

## Hand calculations

_Worked in your writeup; nothing is due before the session._

There is no pre-session assignment. These are the hand values your writeup compares the FEA against, and you work them in the writeup, due the Wednesday after the lab. The items marked **committed** are quick predictions: type them into `labs/lab-08/prediction-<netid>.md` in your own repository in the session's opening minutes, before you solve, so the commit time shows they came first. Committed predictions are never revised after the model runs; Section 7 asks you to reconcile them instead.

**P-1.** Compute τ_nom = 16T/(πd³) for the default model (or your teardown shaft). Show units explicitly (N·mm and mm, or N·m and m, pick one and carry it through).

**P-2.** Look up Kts for an end-milled keyseat in torsion (Shigley Table 7-1; or a Peterson-style chart at your r/d if using a teardown shaft). Record the value **and** the source.

**P-3.** Committed prediction: τ_max,pred = Kts · τ_nom at the keyseat fillet. **Committed**, before you solve: type it into `labs/lab-08/prediction-<netid>.md` in your own repository at the start of the session.

**P-4.** One sentence: where exactly on the keyseat do you expect the peak stress to appear (bottom fillet mid-length? semicircular end? top edge?), and why?

**P-5.** From L21: for r = 0.5 mm and S_ut = 600 MPa, read the notch sensitivity from Shigley Fig. 6-26/6-27 (expect roughly q ≈ 0.65-0.75; record what *you* read) and precompute Kfs = 1 + q(Kts,chart − 1).

**P-6.** Wednesday's paper clip (Sec. 5, stage A) becomes a flat steel bar **100 mm long, 12 mm wide, 2 mm thick**, pulled in tension by **1200 N**. Compute the gross-section nominal stress F/(w·t), and the net-section nominal stress at a cross-section carrying two semicircular edge notches of radius **1.5 mm**. Then read Kt for that notched bar from Shigley Table A-15 and record the value **and** which figure you read it from. Three numbers and a source.

---

## Steps in this lab

1. [.](01-stage-a-model-wednesday-s-demo.md){step}
2. [.](02-stage-b-part-1-the-keyseat.md){step}
3. [.](03-stage-b-part-2-take-the-principle-somewhere-real.md){step}
4. [.](04-individual-exit-question.md){step}
5. [.](05-record-your-data.md){step}
6. [.](06-what-to-hand-in.md){step}

