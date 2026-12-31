# Lab 8: Shaft with Keyway: Extracting Kt from Finite Element Analysis vs. Charts

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 8 of 14 (Th Oct 22) &nbsp;|&nbsp; **Version:** 1.0 (2026-08)
**What this lab certifies:** you can compute the stresses in a part and its life under static and fatigue loads; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.
**Shigley sections:** [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) (stress concentration); [§7-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/292[data-uuid-78f572c089ae481db53414e8770087c4]!/4) & Shigley Table 7-1 (keys and keyseats); [§6-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4) (notch sensitivity, q → Kf)
**Duration:** 50 min, in two stages: 12 min modeling Wednesday's class demo, 34 min on the keyseat &nbsp;|&nbsp; **Format:** computer lab; pairs at adjacent stations, one writeup per pair
**Deliverable:** **Lab 8 writeup**, written with your partner and committed by each of you in your own repository (`labs/lab-08/`), link submitted on the Canvas lab writeup submission, due Wed Oct 28, 5:00 pm Mountain Time

> *L21 (Wed Oct 21) gave you notch sensitivity q and Kf = 1 + q(Kt − 1). In this session you generate your own Kt, not from a chart, but from a converged FEA of a keyseat fillet. Check it against the published chart value, and then turn it into a fatigue Kf. Teams with usable teardown-shaft dimensions are encouraged to substitute their real shaft (see §3.3).*

---

## 1 · Materials & Safety

**Software / accounts:** Ansys Workbench Mechanical (computer-lab image; SolidWorks available for geometry edits); the start file [`labs/geometry/lab08-keyseat-shaft.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-keyseat-shaft.step) from your course repository; your Canvas login for the completion-sentence submission.

**Computer-lab conduct:** food and drinks away from the workstations; save to your own cloud/GitHub space, not the local drive (lab machines wipe on logout); do not close your partner's session when rotating driver/navigator roles.

---

## 2 · Learning Objectives

By the end of this lab you should be able to:

1. Extract a stress-concentration factor from an FEA result: identify the correct peak stress, divide by the correct **nominal** stress, and defend both choices.
2. Demonstrate that a Kt from an unconverged mesh is meaningless, using a fillet-refinement convergence table.
3. Compare an FEA-extracted Kt for an end-milled keyseat in torsion to the handbook value (Shigley Table 7-1 / Peterson-style charts) and explain the % difference.
4. Convert the extracted Kt into a fatigue stress-concentration factor Kf using notch sensitivity q (L21 material), and state when Kt vs. Kf is the right factor to use.

---

## 3 · Background (read **before** lab)

### 3.1 Why keyseats

A keyseat is one of the most common, and most-missed, stress raisers in machine design: the sharp fillet at the bottom of the slot sits exactly where the shaft carries its full torque. Shigley Table 7-1 gives the standard values for an **end-milled keyseat with r/d = 0.02**: Kt = 2.14 in bending and **Kts = 3.0 in torsion**. Those numbers came from photoelastic experiments on one specific geometry; your FEA models a slightly different (fully 3D, semicircular-ended) keyseat, so expect agreement within roughly 10-20%, not to three digits.

The chart convention matters: keyseat Kt values are defined against the **gross-section** nominal stress of the *unnotched* shaft,

> τ_nom = 16 T / (π d³)  (torsion) &nbsp;&nbsp;&nbsp; σ_nom = 32 M / (π d³)  (bending)

so you must use the same convention when you extract Kt from FEA: **Kts,FEA = τ_max,FEA / τ_nom**, with τ_max taken from the *maximum shear stress* result (not von Mises, von Mises in pure shear is √3·τ, and mixing conventions is the classic way to "measure" a wrong Kt).

### 3.2 Default model (start file [`labs/geometry/lab08-keyseat-shaft.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-keyseat-shaft.step))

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

## 4 · Hand calculations (worked in your writeup; nothing is due before the session)

There is no pre-session assignment. These are the hand values your writeup compares the FEA against, and you work them in the writeup, due the Wednesday after the lab. The items marked **committed** are quick predictions: type them into `labs/lab-08/prediction-<netid>.md` in your own repository in the session's opening minutes, before you solve, so the commit time shows they came first. Committed predictions are never revised after the model runs; Section 7 asks you to reconcile them instead.

**P-1.** Compute τ_nom = 16T/(πd³) for the default model (or your teardown shaft). Show units explicitly (N·mm and mm, or N·m and m, pick one and carry it through).

**P-2.** Look up Kts for an end-milled keyseat in torsion (Shigley Table 7-1; or a Peterson-style chart at your r/d if using a teardown shaft). Record the value **and** the source.

**P-3.** Committed prediction: τ_max,pred = Kts · τ_nom at the keyseat fillet. **Committed**, before you solve: type it into `labs/lab-08/prediction-<netid>.md` in your own repository at the start of the session.

**P-4.** One sentence: where exactly on the keyseat do you expect the peak stress to appear (bottom fillet mid-length? semicircular end? top edge?), and why?

**P-5.** From L21: for r = 0.5 mm and S_ut = 600 MPa, read the notch sensitivity from Shigley Fig. 6-26/6-27 (expect roughly q ≈ 0.65-0.75; record what *you* read) and precompute Kfs = 1 + q(Kts,chart − 1).

**P-6.** Wednesday's paper clip (Sec. 5, stage A) becomes a flat steel bar **100 mm long, 12 mm wide, 2 mm thick**, pulled in tension by **1200 N**. Compute the gross-section nominal stress F/(w·t), and the net-section nominal stress at a cross-section carrying two semicircular edge notches of radius **1.5 mm**. Then read Kt for that notched bar from Shigley Table A-15 and record the value **and** which figure you read it from. Three numbers and a source.

---

## 5 · Procedure (50 min: pairs; swap driver/navigator between stages)

### Stage A: model Wednesday's demo (0-12 min, 3 pts)

In class on Wed Oct 21 two paper clips were flexed to failure, one plain and one nicked first, and the nicked one went in a small fraction of the cycles. L21 gave you the machinery for that (notch sensitivity q, and Kf = 1 + q(Kt − 1)); stage A gives you the stress that machinery multiplies. You model both bars, plain and notched, and read the peak in each.

1. New Static Structural system, **2D**, plane stress. Sketch a **100 × 12 mm** rectangle, make it a surface body, thickness **2 mm**, structural steel.
2. **Plain bar:** u_x = 0 on the whole left end edge, u_y = 0 at the midpoint vertex of that edge, **1200 N in +x** on the right end edge. Solve with quadratic elements. Insert **Normal Stress (X axis)** and read the value away from both ends. Record it in Table 6-0.

   This one is a check on you, not on the mesh: a plain bar in uniform tension has no concentration anywhere, so the model has to return the P-6 gross nominal stress almost exactly. If it does not, something in your loads or supports is wrong and stage B would have inherited it.
3. **Notched bar:** edit the same sketch, cut **two semicircular notches of radius 1.5 mm**, one from each long edge, facing each other at mid-length. Regenerate, add local sizing on the two notch arcs (~0.2 mm), re-solve, and record the peak σ_x at the notch root, scoped to the notch edges rather than read off the legend.
4. Compute the measured ratio **Kt,FEA = σ_max / σ_net,nom** using your P-6 net-section nominal, and the **peak-to-plain ratio** σ_max / 50 MPa. Record both in Table 6-0.
5. **Reconcile with the demo:** two sentences in your writeup. The two clips carried the same load; by what factor did the notch raise the local stress, and how does that compare to the factor by which it cut the life? Name which of the two factors is larger and say why that is what fatigue does. (Hand check, from P-6: 50.0 MPa gross, 66.7 MPa net; the chart Kt is the one you sourced, and your Kt,FEA should land near it.)

### Stage B, part 1: the keyseat (12-43 min)

**Setup and first solve (12-20 min).**

1. Each partner commits their P-3 τ_max to their prediction file, then states it aloud; the navigator writes both in the Section 6 table, no revisions from here on.
2. Open the start file, [`labs/geometry/lab08-keyseat-shaft.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-keyseat-shaft.step), assign structural steel, and apply the boundary conditions (BCs) from §3.2:
    - **Fixed Support** on the Ø32 face. It is remote from the keyseat, which is the only reason it is acceptable, and stresses on and near that face are boundary artifacts that must never be read as results.
    - **Moment T = 60 N·m** on the free end face, applied with **Deformable** behavior, not Rigid. A rigid remote coupling welds that face into a plane and stiffens it, and a nodal force couple instead produces local spikes. Neither changes the keyseat much, being far away, but both put a large meaningless number in the plot for someone to quote.
    - Teardown-shaft teams: get TA scope approval now, then modify the geometry.
3. Set **Element Order = Quadratic** and mesh with a default body sizing of 3 mm, **no local refinement yet**, then solve. Quadratic matters here more than anywhere else this semester: linear tetrahedra are too stiff and resolve a curved 0.5 mm fillet badly, so a nominal element size means nothing unless the order is stated, and the writeup asks you to report element type. Insert a *Maximum Shear Stress* result and record τ_max and its location, is it even at the keyseat fillet? (Often it is not, that is the point of this step.)

**Fillet refinement and Kt extraction (20-33 min).**

4. Add local sizing on the keyseat fillet faces (edge/face sizing or sphere of influence): solve at element sizes **0.30 mm, 0.20 mm and 0.133 mm**, a constant refinement ratio of 1.5 at each step. Constant ratios are what make the successive changes comparable: the old 0.25 / 0.15 / 0.10 ladder refines by 1.67 then 1.50, so a shrinking change could be the solution settling or just a gentler refinement. For each, record τ_max **from a result scoped to the keyseat fillet faces** and the element count in Table 6-1.

    Scope the result rather than reading the legend maximum. Select the Maximum Shear Stress result, set its Geometry to the keyseat fillet faces, and Apply. Everything outside that scope, and in particular the fixed face and the loaded face, is excluded from the number you report. Keep the unscoped maximum in Table 6-3 as a diagnostic.
5. Declare convergence when the **last two** successive τ_max values *both* change by less than ~3%, and the peak has stayed in the same place. One step under a threshold can happen by luck; two in a row at a constant refinement ratio is evidence. Then compute **Kts,FEA = τ_max,conv / τ_nom** using your P-1 τ_nom (gross section, do *not* recompute a "net section" nominal).
6. Note *where* the converged peak sits (compare to your P-4 guess). Probe the shoulder fillet too: confirm the keyseat, not the step, governs.

**Reconciliation and q → Kf (33-39 min).**

7. Compute the % difference between Kts,FEA and the chart value (P-2), and write a one-sentence cause from the candidate list: (a) chart geometry ≠ modeled geometry (semicircular end, exact fillet shape), (b) residual mesh error, (c) nominal-stress convention mismatch, (d) probing the wrong result quantity or location.
8. **Fatigue closing step (L21 tie-in):** using your P-5 notch sensitivity, compute **Kfs,FEA = 1 + q(Kts,FEA − 1)**. Record both Kfs values (chart-based from P-5 and FEA-based) in Table 6-2, this Kf is exactly what the fatigue design examples at L24 (Wed Oct 28) will multiply into the alternating stress.

**Compare (39-43 min).**

9. Put your pair's Kts,FEA beside the chart value 3.0 (note your r/d, and flag a teardown shaft), and decide which of the Step 7 candidate causes explains the direction of your offset.

### Stage B, part 2: take the principle somewhere real (43-46 min in lab, finish after)

10. Choose **one** of the two tasks below, set it up before you leave, and finish it in your writeup by Wed Oct 28. Doing the other one too is worth up to 2.5 points of extra credit. Both are graded for accuracy against the rubric in section 8, not for completion.
    - **Case study: the de Havilland Comet, the other half.** L7 put a number on the stress at a Comet cutout corner, and L21 supplied what was missing then: q, and Kf = 1 + q(Kt − 1). At home, build a square-hole model (a 10 × 10 mm hole with 1 mm corner radii, centered in a 100 × 40 × 5 mm plate pulled along its length), converge the peak at the corners the way you converged the keyseat fillet, and carry its Kt, on the net section, through to Kf for an aluminum skin at S_ut = 470 MPa. Report Kt, q, Kf, and the alternating stress a 50 MPa nominal cabin cycle actually applies at that corner. One paragraph: the aircraft was proof-tested to well above its service pressure and still failed in service, so what did the static test not measure? Source material: `outputs/case-studies/sources/01_de-havilland-comet-pressurization-fatigue-failures/`.
    - **Your own everyday example.** Section 4 of the everyday-examples guide collects the notches around you that see repeated load: a keyway, a first engaged thread, a snap-fit root, a spoke bend. Photograph one, measure or estimate r and d, read Kt from the chart and q from Fig. 6-26/6-27, and report Kf. One paragraph: where would the crack start, and what single geometry change would you make first, and by what factor would it move Kf?

### Individual exit question (46-50 min)

11. Answer the exit question alone, on the Canvas lab writeup submission, no discussion, before you leave. The submission is not complete without it.

---

## 6 · Data Tables

### Table 6-0: Stage A, the paper-clip demo modeled

| Quantity | Hand value (P-6) | FEA value | Note |
|---|---:|---:|---|
| Plain bar, σ_x away from the ends (MPa) | 50.0 | | must match, or the model is wrong |
| Net-section nominal at the notched section (MPa) | 66.7 | | arithmetic, not a model output |
| Notched bar, peak σ_x at the notch root (MPa) | | | scoped to the notch arcs |
| Kt,FEA = peak / net-section nominal | chart value from P-6: | | |
| Peak-to-plain ratio = peak / 50.0 MPa | | | this is the number the demo was about |

### Table 6-1: Fillet convergence (default: T = 60 N·m, τ_nom from P-1)

Every τ_max in this table comes from a Maximum Shear Stress result **scoped to the keyseat fillet faces**, with quadratic elements, and a constant refinement ratio of 1.5 between rows.

| Fillet element size (mm) | Elements (total) | τ_max at the keyseat fillet (MPa) | Kts = τ_max/τ_nom | Δ from previous (%) |
|---:|---:|---:|---:|---:|
| 3 (global only) | | | | n/a |
| 0.30 | | | | |
| 0.20 | | | | |
| 0.133 | | | | |

Convergence is declared when the **last two** Δ values are both under ~3% and the peak has not moved.

### Table 6-3: The unscoped maximum (diagnostic, not graded on value)

| Fillet element size (mm) | Global max shear stress anywhere in the model (MPa) | Where it sits |
|---:|---:|---|
| 0.30 | | |
| 0.133 | | |

If the global maximum sits on the fixed face or the loaded face, it is a boundary artifact and it does not converge. That is what the scoping in step 4 is for.

### Table 6-2: Kt and Kf summary

| Quantity | Chart-based | FEA-based | % difference |
|---|---:|---:|---:|
| Kts (torsion, keyseat fillet) | (P-2) | (Step 5) | |
| q (Fig. 6-26/6-27, r = ___ mm, S_ut = ___ MPa) | (P-5) | same | n/a |
| Kfs = 1 + q(Kts − 1) | (P-5) | (Step 8) | |

Committed prediction τ_max,pred (P-3, as committed): __________ &nbsp;&nbsp; Converged τ_max,FEA: __________ &nbsp;&nbsp; % difference: __________

Peak-stress location (predicted vs. found): ______________________________________________

---

## 7 · Analysis (answer in your writeup)

**A-1.** *(Reconciliation, required.)* Compare your committed P-3 prediction to the converged FEA τ_max: % difference plus a one-paragraph cause, drawing on the Step 7 candidate list and your convergence table.

**A-2.** From Table 6-1: how far off was the coarse-mesh Kts? Write the one-sentence answer you would give a colleague who reports a single-mesh "FEA Kt".

**A-3.** Why is Kts defined on the *gross* section here, and what would using a net-section nominal have done to your Kts?

Work it with the course's stated approximation, because "the net section" of a keyed shaft is not one thing: subtracting the keyseat from J, taking an effective diameter, or solving Saint-Venant torsion for the actual keyed profile all give different answers. **Use the effective diameter $d_{eff} = d - t$**, where t is the keyseat depth from your §3 table, and say in your writeup that this is a deliberately simple approximation and not the true keyed-section torsion solution.

Then: compute $\tau_{nom,net} = 16T/(\pi d_{eff}^3)$, divide your converged τ_max by it, and give both the **sign** and the **magnitude** of the change from your gross-section Kts. Get the sign from the algebra before you compute anything: a smaller section carries a larger nominal stress, and dividing the same peak by a larger number gives a *smaller* Kts. So a net-section convention does not let you beat the chart, it makes your Kts look further below it.

**A-4.** Your Kfs,FEA vs. Kfs,chart (Table 6-2): the q multiplication compressed the disagreement between the two Kt values. Explain why in one or two sentences (hint: Kf = 1 + q(Kt − 1) with q < 1).

**A-5.** *(Teardown teams only; others answer for the default model.)* State the single largest uncertainty in applying today's Kfs to a real fatigue-life prediction for this shaft, and how you would reduce it.

---

## 8 · Deliverables and scoring

**One writeup per pair**, ≤3 pages, written together; each partner commits it in their own repository under `labs/lab-08/`, with your model files beside it. Submit the **link to that folder** on the Canvas lab writeup submission. Due **Wed Oct 28, 5:00 pm Mountain Time**. It contains:

- **Stage A** (½ page): the two stress plots, plain and notched, Table 6-0, and the two-sentence reconciliation with the two paper clips from class.
- **Stage B part 1**: model-summary table (geometry, element type and order, mesh, BCs, loads, material); annotated result figure; Tables 6-1 to 6-3; the chart reconciliation and the q → Kf closing step (A-1 to A-5 content). Any stress you quote must say where it was measured, from which scoped result, and at which mesh level.
- **Stage B part 2** (≤1 page): your chosen task, the Comet's fatigue half or your own notch, per step 10. The optional second task goes in the same writeup under its own heading.
- **Hand calculations** P-1 to P-6 in the writeup, with both partners' committed P-3 predictions linked.
- **Exit question (last 4 minutes, alone, no discussion, on the Canvas lab writeup submission):** *Your FEA gave Kts = 2.8 at the keyseat fillet, and yesterday's lecture gave q ≈ 0.7 for this radius. In two sentences: which factor, Kts or Kfs, belongs in a static-yield check of this ductile shaft, which belongs in a fatigue-life check, and why do the two checks treat the same fillet differently?* The submission is not complete without it.

### Scoring (10 points, graded for accuracy against the rubric, not completion)

| Item | Pts |
|---|---:|
| Stage A: plain bar returns the nominal, notched peak extracted correctly, both ratios computed against the hand values worked in the writeup, and reconciled with the class demo | 4 |
| Stage B: fillet convergence run and read correctly, Kts reconciled against the chart and the committed prediction, the q → Kf step done, and part 2 done accurately | 6 |
| **Extra credit:** the other part-2 task, same accuracy standard | +2.5 |

The instructor key carries the row-by-row rubric behind each line.

---

## 9 · Wrap-up / Debrief Prompts (instructor-led)

- Ask pairs which side of Kts = 3.0 they landed on. If most are offset the same way, which Step 7 cause survives that?
- Show of hands: whose coarse-mesh Kts was within 10% of converged? (Usually almost nobody, the fillet needs ~3+ elements across the radius.)
- The chart took a photoelastic lab weeks to produce one curve; you produced one point in 30 minutes, what does FEA *not* replace about the chart? (Parametric coverage, validated pedigree.)
- Teardown teams: how did measuring a real fillet radius (or failing to) change your confidence in the answer?
- Look ahead: L24 puts today's Kf into a full Goodman shaft-design problem. Keep your numbers.

---

