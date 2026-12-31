# Lab 11: Pressure-Vessel Shell Model & Press-Fit Interference Model

**Lab:** 11 of 14 (Th Nov 12)  
**Duration:** 50 min, in two stages: 15 min modeling Wednesday's class demo, 31 min on the two graded models  
**Format:** computer lab; pairs at adjacent stations, one writeup per pair  
**What this lab certifies:** you can analyze pressure vessels, press fits, and bolted joints; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to compute the stresses in a part and its life under static and fatigue loads; and take the analysis to a real product and write it up.  
**Shigley:** [§3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4) (pressurized cylinders, Lamé equations); [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4) (press & shrink fits)  
**Deliverable:** **Lab 11 writeup**, written with your partner and committed by each of you in your own repository (`labs/lab-11/`), link submitted on the Canvas lab writeup submission, due Wed Nov 18, 5:00 pm Mountain Time

> *Two quick models in one session, each after its lecture: L28 (Fri Nov 6) gave you the Lamé thick-wall equations, L29 (Mon Nov 9) gave you interference-fit pressure, and in this session you check both against finite element analysis. The pace is deliberate: start geometries are pre-built, so your time goes to boundary conditions, meshing, and reconciliation, not sketching.*

Read this page before your section meets. Nothing is due before the session.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/PeBIKPP1KCs" title="ME EN 372 Lab 11 (Stage A) - The Arbor Press: 0.015 mm, and 16 kN" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 11 (Stage A) - The Arbor Press: 0.015 mm, and 16 kN](https://www.youtube.com/watch?v=PeBIKPP1KCs). BYU Machine Design.* Stage A, every click, and the one lab with no start file: you sketch both bodies, and they OVERLAP by 0.015 mm on the radius. That overlap is not a mistake to clean up, it is the interference, and the contact solver resolving it is what makes the pressure. Read step 1 twice: both parts are 15 mm long and SHARE an axial extent, not a short hub part-way along a long shaft. That detail changes no pressure and every force, and it is why this model has no end spike - the peak is the mid-length value and the profile dips at the supported end. Three settings decide whether the answer means anything - Analysis Type set to 2D on the Geometry cell BEFORE you draw, because it locks afterwards; 2D Behavior set to Axisymmetric rather than the default Plane Stress, which solves happily and hands back something wrong; and Nodal Forces switched on, or the contact force reaction comes back empty. Watch it before the session.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Materials & Safety

**Software / accounts:** Ansys Workbench Mechanical (computer-lab image; SolidWorks available); your course repository, where the start files are in `labs/geometry/` ([`lab11-cylinder-axisym.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab11-cylinder-axisym.step), [`lab11-pressfit-axisym.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab11-pressfit-axisym.step), plus [`lab11-cylinder-sector-3d.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab11-cylinder-sector-3d.step) for the 3D route); Canvas login for the completion-sentence submission.

![Interactive 3D preview of lab11-cylinder-axisym.step](models/lab11-cylinder-axisym.glb)

_Drag to rotate, scroll to zoom. The model really is this flat: the analysis is two-dimensional. For Ansys, use the STEP file linked above, not the preview mesh._

![Interactive 3D preview of lab11-pressfit-axisym.step](models/lab11-pressfit-axisym.glb)

_Drag to rotate, scroll to zoom. The model really is this flat: the analysis is two-dimensional. For Ansys, use the STEP file linked above, not the preview mesh._

**Computer-lab conduct:** food and drinks away from the workstations; save to your own cloud/GitHub space (lab machines wipe on logout); two models in one session, so save Model A's project before starting Model B.

**Everything in this lab is a simulation.** There is no rig, no pressure source and no press in this session. Nothing on this sheet, and nothing in the videos it links to, is an instruction to pressurize a real vessel or to assemble a real interference fit. Both of those are done under supervision with the right equipment, and the 40 MPa bore pressure and 150 MPa contact pressure modeled here are the reason why.

---

## Learning Objectives

By the end of this lab you should be able to:

1. Build a 2D **axisymmetric** finite element analysis (FEA) model and read its results correctly (which output component is hoop, which is radial, which is axial).
2. Validate an FEA hoop-stress distribution against the Lamé thick-wall solution, and show quantitatively where the thin-wall estimate breaks down (L27's thin-vs-thick boundary).
3. Model an interference fit with **contact**, extract the contact pressure, and validate it against the [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4) hand calculation.
4. Explain why a hand calc that assumes an infinitely long hub disagrees with an FEA that has free hub ends. And which number to trust for what purpose.

---

## Background

_Read **before** lab._

### 3.1 Model A: thick-walled cylinder (Lamé check)

| Item | Value |
|---|---|
| Geometry | Cylinder ID 100 mm (r_i = 50 mm), OD 160 mm (r_o = 80 mm); modeled axial length 50 mm |
| Load | Internal pressure p = 40 MPa on the bore |
| End condition | Open-ended (no axial pressure load); frictionless supports on the axial faces, plane cross-sections |
| Material | Structural steel, E = 200 GPa, ν = 0.3 |
| Element order | quadratic, 1 mm quadrilaterals |
| Model type | 2D axisymmetric (a 30 × 50 mm rectangle) |

A 5° 3D-sector start file, [`lab11-cylinder-sector-3d.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab11-cylinder-sector-3d.step), is also posted. It is an **after-lab extension, not an in-lab alternative**, because it needs things this session has no time to set up: frictionless symmetry conditions on both radial cut faces, the pressure applied to the bore face rather than an edge, and its own element sizing. A 5° sector without those symmetry faces is not the same problem and will not give you Lamé.

![Interactive 3D preview of lab11-cylinder-sector-3d.step](models/lab11-cylinder-sector-3d.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

Lamé (Shigley [§3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4)), internal pressure only:

> σ_t(r) = p r_i²/(r_o² − r_i²) · (1 + r_o²/r²) &nbsp;&nbsp;&nbsp; σ_r(r) = p r_i²/(r_o² − r_i²) · (1 − r_o²/r²)

Hand numbers your writeup will reproduce: σ_t = **91.3 MPa** at the bore, **51.3 MPa** at the OD; σ_r = −40 MPa at the bore, 0 at the OD. The thin-wall estimate σ_t ≈ p·r_m/t = 40(65)/30 ≈ **86.7 MPa**, numerically only ~5% below the true bore peak, yet qualitatively wrong: it predicts a *uniform* hoop stress and ignores the −40 MPa radial stress, while the real distribution drops 40 MPa across the wall. At t/r_i = 0.6 this is firmly thick-wall territory (L27's rule of thumb: thin-wall needs t/r ≲ 0.1).

### 3.2 Model B: press-fit interference (contact check)

| Item | Value |
|---|---|
| Shaft | Solid steel, Ø50 mm nominal (R = 25 mm), modeled length 60 mm |
| Hub | Steel, bore Ø50 mm, OD 100 mm (r_o = 50 mm), length 40 mm, centered on the shaft |
| Interference | **δ = 0.05 mm radial** (0.10 mm diametral): shaft drawn at radius 25.05 mm, hub bore at 25.00 mm |
| Contact | Frictional, μ = 0.2; Augmented Lagrange; the drawn overlap *is* the interference. Do not let the software "adjust to touch" |
| Material | Alloy steel, E = 200 GPa, ν = 0.3, S_y = 420 MPa (a stated classroom value for a quenched-and-tempered medium-carbon alloy steel, in the AISI 4140 range; not a certified grade) |
| Element order | quadratic; 1 mm quadrilaterals, refined to 0.25 mm on the contact faces |
| Model type | 2D axisymmetric (two rectangles) |

Hand calc (Shigley eq. 3-61, same material, solid shaft, δ = radial interference):

> p = E δ (r_o² − R²) / (2 R r_o²) = 200 000 (0.05)(50² − 25²) / (2·25·50²) = **150 MPa**

Hub bore hoop stress σ_t = p(r_o² + R²)/(r_o² − R²) = **250 MPa** (tension); shaft σ_t = σ_r = −p = −150 MPa throughout. Note the design check you can now do: at the hub bore, σ' = √(250² − 250(−150) + 150²) = **350 MPa** von Mises. This heavy fit genuinely needs the alloy steel (n = 420/350 = 1.2). The hand calc assumes a *long* hub with uniform pressure; your FEA hub has free ends, so expect elevated contact pressure at the hub edges and the hand-calc value only near mid-length.

**The end spike is real, and its peak value is still not a number you can report.** Where the hub's free end face meets the contact surface there is a sharp corner between a loaded region and an unloaded one. That is a geometric discontinuity of zero radius, so the elasticity solution has no finite peak there: refine the mesh and the number rises, refine again and it rises again. It is *not* a software artifact, and unlike the "Adjust to Touch" trap it does not go away when you fix a setting. It is a consequence of drawing a perfectly sharp corner where a real hub has a chamfer, a radius, or at minimum a slightly eased edge.

So you measure the end effect with three quantities that do settle, and you record the peak separately to watch it not settle:

| What you report | Why it converges |
|---|---|
| Contact pressure at hub mid-length | Far from both ends, and it is what the hand calc predicts |
| Contact pressure **2 mm in from the hub end face** | A defined station away from the corner, so it has a finite value |
| **Total normal contact force** on the interface | An integral over the whole contact. Integrals are insensitive to a local spike of vanishing area, which is exactly why engineers reach for them |

Reporting the peak contact pressure as "the pressure at the hub end" is the mistake this lab is built to stop.

### 3.3 Sequencing and video support

Both models follow their lectures by 3 to 8 days (L27 thin-walled → L28 Lamé → L29 press/shrink fits → this lab), so nothing here is ahead of the classroom. **Optional video support** (legacy BYU ME 372 channels): [R20 Cylinder Total](https://www.youtube.com/watch?v=hE3GhtFOgGo) (14 min) on the newer channel; *pressure vessel shell model* (17 min) and *contact setup and analysis* (12 min) on the legacy channel (<https://www.youtube.com/@me372byu6/videos>).

---

## Hand calculations

_Worked in your writeup; nothing is due before the session._

There is no pre-session assignment. These are the hand values your writeup compares the FEA against, and you work them in the writeup, due the Wednesday after the lab. The items marked **committed** are quick predictions: type them into `labs/lab-11/prediction-<netid>.md` in your own repository in the session's opening minutes, before you solve, so the commit time shows they came first. Committed predictions are never revised after the model runs; Section 7 asks you to reconcile them instead.

**P-1.** Model A: compute σ_t at the bore and at the OD, and σ_r at the bore, from the Lamé equations. Show the substitution once.

**P-2.** Model A: compute the thin-wall estimate p·r_m/t and the % difference from your bore σ_t. One sentence: is thin-wall theory *valid* here, independent of how close the number happens to land?

**P-3.** Model B: compute the interference pressure p from eq. 3-61 and the hub-bore hoop stress σ_t. **Committed**, before you solve: these two values and your P-1 bore stress go into `labs/lab-11/prediction-<netid>.md` in your own repository at the start of the session.

**P-4.** Model B: one sentence, will the FEA contact pressure near the hub *ends* be higher or lower than your p, and why? Then one more: the sheet asks you to report the pressure 2 mm in from the end face rather than the peak value at the face itself. Say why, in your own words, before you have seen the plot.

**P-5.** In an axisymmetric model (Y = axis of rotation), state which stress component (X / Y / Z normal stress) is radial, which is axial, and which is hoop.

**P-6.** Wednesday's arbor-press fit (Sec. 5, stage A) is a solid steel shaft of Ø25.03 mm pressed into a steel hub of Ø25.00 mm bore and Ø50 mm outside diameter, over an engagement length of 15 mm, with μ = 0.15. Compute the interface pressure p from eq. 3-61 (Shigley §3-16, p. 144, the same-material form): that is the number stage A grades. Then estimate the axial force needed to press it together, F = μ·p·(2πRL), which treats the pressure as uniform over the whole 15 mm. Shigley says on p. 145 that a hub pressed onto a shaft carries an increased pressure at each end, and on a hub this short the two end regions are a third of the length, so the model's total force comes out well above this estimate (about 1.7 times in the reference run). Report the force estimate with units; it is compared, not graded.

---

## Steps in this lab

1. [.](01-stage-a-model-wednesday-s-demo.md){step}
2. [.](02-stage-b-part-1-the-two-graded-models.md){step}
3. [.](03-stage-b-part-2-take-the-principle-somewhere-real.md){step}
4. [.](04-individual-exit-question.md){step}
5. [.](05-record-your-data.md){step}
6. [.](06-what-to-hand-in.md){step}

