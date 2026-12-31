# Lab 11: Pressure-Vessel Shell Model & Press-Fit Interference Model

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 11 of 14 (Th Nov 12) &nbsp;|&nbsp; **Version:** 1.0 (2026-08)
**What this lab certifies:** you can analyze pressure vessels, press fits, and bolted joints; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to compute the stresses in a part and its life under static and fatigue loads; and take the analysis to a real product and write it up.
**Shigley sections:** [§3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4) (pressurized cylinders, Lamé equations); [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4) (press & shrink fits)
**Duration:** 50 min, in two stages: 15 min modeling Wednesday's class demo, 31 min on the two graded models &nbsp;|&nbsp; **Format:** computer lab; pairs at adjacent stations, one writeup per pair
**Deliverable:** **Lab 11 writeup**, written with your partner and committed by each of you in your own repository (`labs/lab-11/`), link submitted on the Canvas lab writeup submission, due Wed Nov 18, 5:00 pm Mountain Time

> *Two quick models in one session, each after its lecture: L28 (Fri Nov 6) gave you the Lamé thick-wall equations, L29 (Mon Nov 9) gave you interference-fit pressure, and in this session you check both against finite element analysis. The pace is deliberate: start geometries are pre-built, so your time goes to boundary conditions, meshing, and reconciliation, not sketching.*

---

## 1 · Materials & Safety

**Software / accounts:** Ansys Workbench Mechanical (computer-lab image; SolidWorks available); your course repository, where the start files are in `labs/geometry/` ([`lab11-cylinder-axisym.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab11-cylinder-axisym.step), [`lab11-pressfit-axisym.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab11-pressfit-axisym.step), plus [`lab11-cylinder-sector-3d.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab11-cylinder-sector-3d.step) for the 3D route); Canvas login for the completion-sentence submission.

**Computer-lab conduct:** food and drinks away from the workstations; save to your own cloud/GitHub space (lab machines wipe on logout); two models in one session, so save Model A's project before starting Model B.

**Everything in this lab is a simulation.** There is no rig, no pressure source and no press in this session. Nothing on this sheet, and nothing in the videos it links to, is an instruction to pressurize a real vessel or to assemble a real interference fit. Both of those are done under supervision with the right equipment, and the 40 MPa bore pressure and 150 MPa contact pressure modeled here are the reason why.

---

## 2 · Learning Objectives

By the end of this lab you should be able to:

1. Build a 2D **axisymmetric** finite element analysis (FEA) model and read its results correctly (which output component is hoop, which is radial, which is axial).
2. Validate an FEA hoop-stress distribution against the Lamé thick-wall solution, and show quantitatively where the thin-wall estimate breaks down (L27's thin-vs-thick boundary).
3. Model an interference fit with **contact**, extract the contact pressure, and validate it against the [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4) hand calculation.
4. Explain why a hand calc that assumes an infinitely long hub disagrees with an FEA that has free hub ends. And which number to trust for what purpose.

---

## 3 · Background (read **before** lab)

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

## 4 · Hand calculations (worked in your writeup; nothing is due before the session)

There is no pre-session assignment. These are the hand values your writeup compares the FEA against, and you work them in the writeup, due the Wednesday after the lab. The items marked **committed** are quick predictions: type them into `labs/lab-11/prediction-<netid>.md` in your own repository in the session's opening minutes, before you solve, so the commit time shows they came first. Committed predictions are never revised after the model runs; Section 7 asks you to reconcile them instead.

**P-1.** Model A: compute σ_t at the bore and at the OD, and σ_r at the bore, from the Lamé equations. Show the substitution once.

**P-2.** Model A: compute the thin-wall estimate p·r_m/t and the % difference from your bore σ_t. One sentence: is thin-wall theory *valid* here, independent of how close the number happens to land?

**P-3.** Model B: compute the interference pressure p from eq. 3-61 and the hub-bore hoop stress σ_t. **Committed**, before you solve: these two values and your P-1 bore stress go into `labs/lab-11/prediction-<netid>.md` in your own repository at the start of the session.

**P-4.** Model B: one sentence, will the FEA contact pressure near the hub *ends* be higher or lower than your p, and why? Then one more: the sheet asks you to report the pressure 2 mm in from the end face rather than the peak value at the face itself. Say why, in your own words, before you have seen the plot.

**P-5.** In an axisymmetric model (Y = axis of rotation), state which stress component (X / Y / Z normal stress) is radial, which is axial, and which is hoop.

**P-6.** Wednesday's arbor-press fit (Sec. 5, stage A) is a solid steel shaft of Ø25.03 mm pressed into a steel hub of Ø25.00 mm bore and Ø50 mm outside diameter, over an engagement length of 15 mm, with μ = 0.15. Compute the interface pressure p from eq. 3-61 (Shigley §3-16, p. 144, the same-material form): that is the number stage A grades. Then estimate the axial force needed to press it together, F = μ·p·(2πRL), which treats the pressure as uniform over the whole 15 mm. Shigley says on p. 145 that a hub pressed onto a shaft carries an increased pressure at each end, and on a hub this short the two end regions are a third of the length, so the model's total force comes out well above this estimate (about 1.7 times in the reference run). Report the force estimate with units; it is compared, not graded.

---

## 5 · Procedure (50 min: pairs; swap driver/navigator between models)

### Stage A: model Wednesday's demo (0-15 min, 3 pts)

In class on Wed Nov 11 a hub was pressed onto a shaft on the arbor press, and the handle took real effort for an interference you could not see. Stage A is that fit, rebuilt in Ansys, and it answers the question the demo raised: where does that force come from? It is also where you learn this lab's contact setup on a model with nothing else going on, before stage B asks you to trust one.

1. New Static Structural system, **2D**, and set Analysis Settings → 2D Behavior = **Axisymmetric**. Sketch the demo's two bodies in the half-plane, with Y as the axis of rotation: a shaft of radius **12.515 mm** and a hub running from radius **12.500 mm** to **25.000 mm**, both **15 mm** long, sharing the same axial extent. The 0.015 mm radial overlap you have just drawn *is* the interference; do not close it.
2. Set the shaft-to-hub contact to **Frictional, μ = 0.15**, formulation Augmented Lagrange, Interface Treatment = **Add Offset, No Ramping / offset 0**. Never select "Adjust to Touch": it silently deletes the interference and the contact pressure comes out ≈ 0. Structural steel on both bodies.
3. Restrain axial rigid-body motion only (u_y = 0 on one shaft end edge), switch **Weak Springs = On**, mesh at 0.5 mm quadratic quads, and solve.
4. From the Contact Tool record in Table 6-0: the contact **pressure at mid-length** and the **total normal contact force** on the interface. Then compute the press-in force as **F = μ × (total normal force)**. The mid-length pressure is the graded number, checked against eq. 3-61; the two force rows are reported and compared with the uniform-pressure estimate from P-6.
5. **Reconcile with the demo:** two sentences in your writeup. How does your mid-length pressure compare with the P-6 hand value, how far above the uniform-pressure estimate does the modeled press-in force sit, and what did the arbor press look like it was taking in class? Then: the interference is 30 micrometers on a 25 mm shaft, roughly one part in 800, so name the property of steel that turns a gap that small into a force that large. (Hand check, from P-6: p = 90 MPa; the uniform-pressure estimate is F ≈ 15.9 kN, about 1.6 tonnes, and the model should come out well above it because of the end peaks, about 27 kN in the reference run.)

### Stage B, part 1: the two graded models (15-43 min)

6. Each partner states their committed bore σ_t and interference p aloud; the navigator records both in the Section 6 tables. No revisions from here on.

**Model A: thick-walled cylinder (17-28 min).**

2. Open `lab11-cylinder-axisym`: confirm Analysis Settings → 2D Behavior = **Axisymmetric** (the No. 1 error in this lab. A plane-stress solve looks plausible and is wrong).
3. Apply p = 40 MPa to the inner edge; frictionless supports on both axial edges. Mesh at 1 mm quads with **element order set to quadratic**. (Holding *both* axial edges makes this plane strain: expect an axial stress ν(σ_r + σ_t) ≈ 15 MPa in the wall and a bore von Mises of 114 MPa rather than the 116.5 MPa of the open-ended Lamé calc; σ_r and σ_t themselves are unchanged. Measured: hoop 91.28 MPa at the bore and 51.28 at the OD against Lamé's 91.28 and 51.28.)
4. Solve. Insert Normal Stress **Z** (hoop) and Normal Stress **X** (radial); check against your P-5 answers. Map a **path** result across the wall from bore to OD **at the model's axial mid-length (y = 25 mm)**, not at an end. The frictionless end supports are a boundary condition, and Lamé describes the interior of a long cylinder, so a path taken along an end edge is comparing two different problems. Record σ_t at both walls and σ_r at the bore in Table 6-1.
5. Refine to 0.5 mm and confirm the bore σ_t moves < 2% (this smooth problem converges fast. Note that in your writeup). Compute % differences vs. Lamé and vs. thin-wall.

**Model B: press-fit interference (28-41 min).** The contact setup is the one you built in stage A, so this block is about what the *hub* does, not about getting contact to close.

6. Open `lab11-pressfit-axisym`: two bodies with a drawn 0.05 mm radial overlap. Set the shaft, hub contact to **Frictional (μ = 0.2)**, formulation Augmented Lagrange, Interface Treatment = **Add Offset, No Ramping / offset 0**. The drawn geometry carries the interference. *Never* select "Adjust to Touch": it silently deletes the interference and your contact pressure will come out ≈ 0.
7. Constrain axial rigid-body motion, but **leave both hub end faces free**, because the free hub end is the physics this model exists to show. Restrain **u_y = 0 on the shaft's two end edges** (the shaft is 60 mm long against the hub's 40 mm, so those edges sit 10 mm clear of the hub and do not touch the end region), and switch **Weak Springs = On** to steady the hub before contact closes. Do **not** put u_y = 0 along a whole axial edge of the hub: that pins the hub against the axial stretch the fit causes, which is the very effect the end-pressure question is about. Mesh at 1 mm quadratic quads with 0.25 mm refinement on the contact faces.
8. Solve. From the Contact Tool record three things (Table 6-2): the contact **pressure at hub mid-length**, the contact **pressure 2 mm in from the hub end face**, and the **total normal contact force** on the interface. Insert Normal Stress Z and record the hub-bore hoop stress at mid-length.
9. Now the diagnostic. Read the **peak** contact pressure at the hub end face and write it in Table 6-3. Re-solve with the contact-face refinement halved to 0.125 mm and read it again. Write both. This is the only number in this lab you are asked to record twice, and the reason is that you are being asked to watch it fail to settle.
10. Compute % differences vs. your P-3 hand values, and check your P-4 end-effect prediction. Compute von Mises at the hub bore and compare to S_y = 420 MPa. Also check the total contact force against p × 2πRL from your hand value: it is a global equilibrium check, and it should be close even though the pressure is far from uniform.

**Compare (41-43 min).**

11. Put your pair's two headline ratios, (FEA bore σ_t)/(Lamé bore σ_t) and (FEA mid-length contact p)/(hand-calc p), beside 1.0: the cylinder ratio should hug 1.0; the press-fit ratio usually sits further off. Discuss with your partner why the second model is the harder validation.

### Stage B, part 2: take the principle somewhere real (43-46 min in lab, finish after)

12. Choose **one** of the two tasks below, set it up before you leave, and finish it in your writeup by Wed Nov 18. Doing the other one too is worth up to 2.5 points of extra credit. Both are graded for accuracy against the rubric in section 8, not for completion.
    - **Case study: Aloha Airlines 243, 1988.** An 18-foot section of the upper fuselage tore away in flight, and the aeroplane landed. The fuselage is a thin-walled pressure vessel, and the failure ran along a riveted lap joint, a line of stress concentrations in the hoop direction. At home, take a cabin of radius **1.88 m** with a **1.0 mm** aluminum skin at a **0.055 MPa** pressure differential, and compute the hoop and longitudinal stresses from thin-wall theory. Then say what a row of Ø4 mm rivet holes at 25 mm pitch does to the hoop stress at the hole edge, using a Kt you source and cite. One paragraph: the hoop stress is twice the longitudinal, and the joint runs along the fuselage, so which of the two loads was the joint carrying, and why does that make a lap joint the place to look? Source material: `outputs/case-studies/sources/03_aloha-airlines-flight-243-fuselage-lap-joint-failure/`.
    - **Your own everyday example.** Section 6 of the everyday-examples guide collects the pressure vessels in your kitchen and garage, and section 7 the press fits around you: a bearing on a shaft, a bicycle headset cup, a gear on a motor spindle. Pick one, measure or estimate the geometry and the pressure or the interference, and run the hand calculation and a model of it. One paragraph: what is the safety factor, and which single dimension is the answer most sensitive to?

### Individual exit question (46-50 min)

13. Answer the exit question alone, on the Canvas lab writeup submission, before you leave. The submission is not complete without it.

---

## 6 · Data Tables

### Table 6-0: Stage A, the arbor-press demo modeled

| Quantity | Hand value (P-6) | FEA value | % difference |
|---|---:|---:|---:|
| Interface pressure at mid-length (MPa), graded | | | |
| Total normal contact force on the interface (N), reported | | | |
| Press-in force F = μ × normal force (N), reported | | | |

The pressure row is graded against eq. 3-61. The two force rows are reported: the hand column holds the uniform-pressure estimate, and the model's value sits well above it because the pressure peaks at both ends of a short hub (Shigley §3-16, p. 145).

### Table 6-1: Model A: thick-walled cylinder

| Quantity | Hand calc (committed) | FEA (1 mm) | FEA (0.5 mm) | % diff (FEA vs. hand) |
|---|---:|---:|---:|---:|
| σ_t at bore (MPa) | (P-1) | | | |
| σ_t at OD (MPa) | (P-1) | | | |
| σ_r at bore (MPa) | (P-1) | | | |
| Thin-wall σ_t = p·r_m/t (MPa) | (P-2) | n/a | n/a | (vs. Lamé bore) |

### Table 6-2: Model B: press fit (**the graded table**)

Every row here has a converged value.

| Quantity | Hand calc (committed) | FEA | % diff |
|---|---:|---:|---:|
| Contact pressure, hub mid-length (MPa) | (P-3) | | |
| Contact pressure, 2 mm in from the hub end face (MPa) | (P-4: higher or lower than mid-length?) | | n/a |
| Total normal contact force on the interface (kN) | p × 2πRL | | |
| Hub-bore σ_t, mid-length (MPa) | (P-3) | | |
| Hub-bore von Mises σ' (MPa) vs. S_y = 420 MPa | 350 | | |

### Table 6-3: The hub-end peak (diagnostic, not graded on value)

| Contact-face element size | Peak contact pressure at the hub end face (MPa) | Change from the previous row (%) |
|---|---:|---:|
| 0.25 mm | | n/a |
| 0.125 mm | | |

Committed predictions (as uploaded): bore σ_t __________ &nbsp; p __________ &nbsp; hub σ_t __________

---

## 7 · Analysis (answer in your writeup)

**A-1.** *(Reconciliation, required.)* For each model, compare your committed predictions to the FEA: % difference plus a one-paragraph cause. Model A should agree within a few percent (if not, hunt for the axisymmetric setting or a wrong stress component); Model B's discrepancy should be physical, name it.

**A-2.** Thin vs. thick: your thin-wall number landed within ~5% of the Lamé bore stress, yet t/r_i = 0.6. In two or three sentences, reconcile "numerically close" with "wrong model", what does thin-wall theory get qualitatively wrong here, and at what t/r would you stop caring?

**A-3.** Plot (or sketch from your path result) σ_t and σ_r across the wall. Where is the von Mises stress largest? Then state the yielding claim carefully: for *this* cylinder, homogeneous, at uniform temperature, loaded by internal pressure alone, yielding starts at the bore, and your plot shows why. Name one loading or condition that would move it (external pressure, a thermal gradient, residual stress from autofrettage, a significant axial load, a geometry transition). "A thick cylinder always yields at the bore" is a sentence that is true here and not in general.

**A-4.** Model B: the hand calc assumes an infinitely long hub. Using your mid-length pressure and your pressure 2 mm in from the end face, quantify the end effect. Then say which number you would use to (i) size the fit for torque capacity and (ii) check for local yielding or fretting at the hub face, and why the peak value in Table 6-3 is the answer to neither.

**A-5.** From Table 6-3: give the percent change in the hub-end peak between the two mesh sizes. Then answer the question that matters, which is not "what is the peak". It is: *what would you have to add to this model to get a peak that means something?* One sentence, and name the geometric feature.

**A-6.** Friction bonus: with your FEA mid-length pressure, estimate the torque this fit can transmit, T = μ·p·(2πRL)·R. Compare it (order of magnitude) to the 60 N·m the Lab 8 keyed shaft carried, what does that say about why heavy press fits sometimes replace keys?

---

## 8 · Deliverables and scoring

**One writeup per pair**, ≤3 pages, written together; each partner commits it in their own repository under `labs/lab-11/`, with your model files beside it. Submit the **link to that folder** on the Canvas lab writeup submission. Due **Wed Nov 18, 5:00 pm Mountain Time**. It contains:

- **Stage A** (½ page): the contact-pressure plot, Table 6-0, and the two-sentence reconciliation with the arbor press from class.
- **Stage B part 1**: model-summary rows for both models (geometry, element type, mesh, BCs, loads, material); annotated result figures; Tables 6-1 to 6-3; the reconciliation with % differences and physical causes, the yield check, and the end-effect conclusion (A-1 to A-6 content).
- **Stage B part 2** (≤1 page): your chosen task, Aloha 243 or your own vessel or fit, per step 12. The optional second task goes in the same writeup under its own heading.
- **Hand calculations** P-1 to P-6 in the writeup, with both partners' committed P-1 and P-3 values linked.
- **Exit question (last 4 minutes, alone, no discussion, on the Canvas lab writeup submission):** *Your press-fit FEA shows 150 MPa contact pressure at hub mid-length, a peak at the hub end that grew when you refined the mesh, and "Adjust to Touch" would have reported about 0. In two sentences: which of those three is an artifact of a setting, which is a real effect the hand calc cannot see, and what does the fact that the third one keeps growing tell you about the geometry you drew?* The submission is not complete without it.

### Scoring (10 points, graded for accuracy against the rubric, not completion)

| Item | Pts |
|---|---:|
| Stage A: demo press fit modeled, mid-length contact pressure within a few percent of the eq. 3-61 hand value, the force rows reported with their gap above the uniform-pressure estimate explained, and reconciled with the demo | 4 |
| Stage B: both models built and verified against Lamé, eq. 3-61 and the committed values, end-effect diagnostic recorded and concluded, and part 2 done accurately | 6 |
| **Extra credit:** the other part-2 task, same accuracy standard | +2.5 |

The instructor key carries the row-by-row rubric behind each line.

---

## 9 · Wrap-up / Debrief Prompts (instructor-led)

- Ask pairs for their two ratios: why does the cylinder ratio sit on 1.0 while the press-fit ratio wanders? (Closed-form exact solution vs. contact nonlinearity + end effects + settings traps.)
- Show of hands: who solved Model A in plane stress first? Who got ~0 contact pressure from "Adjust to Touch"? Both are settings errors that *look* like physics, how would you catch them without a hand calc to compare against?
- The Lamé check took 15 minutes and matched to ~1%. When is that kind of closed-form validation worth doing before trusting an FEA of a geometry that has *no* closed form? (Always. It validates your process, not the geometry.)
- Design thread: the hub bore sits at σ' ≈ 350 MPa from the fit alone, before any service load. Where does this show up in your teardown products (bearing seats, pressed gears)?

---

