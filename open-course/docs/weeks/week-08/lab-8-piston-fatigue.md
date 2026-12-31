# Lab 8: Fatigue of a Car-Engine Piston: Where It Cracks and How Long It Lasts

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 8 of 14 (Th Oct 22) &nbsp;|&nbsp; **Version:** 2.0 (2026-10, draft)
**What this lab certifies:** you can compute the stresses in a part and its life under static and fatigue loads; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.
**Shigley sections:** §6-7 (the stress-life method and the S-N diagram); §6-9 (Marin factors); [§6-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4) (notch sensitivity, q → Kf); §6-11 to §6-13 (fluctuating stresses and the Goodman line, taught at L22 on Fri Oct 23)
**Duration:** 50 min, in two stages: 12 min modeling Wednesday's class demo, 34 min on the piston &nbsp;|&nbsp; **Format:** computer lab; pairs at adjacent stations, one writeup per pair
**Deliverable:** **Lab 8 writeup**, written with your partner and committed by each of you in your own repository (`labs/lab-08/`), link submitted on the Canvas lab writeup submission, due Wed Oct 28, 5:00 pm Mountain Time

> *L20 (Mon Oct 19) gave you the S-N curve and the fact that aluminum has no endurance limit. L21 (Wed Oct 21) gave you the Marin factors and q → Kf. In this session you put both on a real part: the piston of a 2.0 L turbocharged car engine, which takes a combustion stroke every second revolution for the life of the car. You find where its largest tensile stress sits, check that the model is right, and work out how much margin the crown has against fatigue.*

---

## 1 · Materials & Safety

**Software / accounts:** Ansys Workbench Mechanical (computer-lab image; SolidWorks available for geometry edits); the start file [`labs/geometry/lab08-piston-quarter.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-piston-quarter.step) from your course repository; your Canvas login for the lab writeup submission.

**Computer-lab conduct:** food and drinks away from the workstations; save to your own cloud/GitHub space, not the local drive (lab machines wipe on logout); do not close your partner's session when rotating driver/navigator roles.

---

## 2 · Learning Objectives

By the end of this lab you should be able to:

1. Turn an engine's duty cycle into a cycle count and a stress cycle ($\sigma_{min}$, $\sigma_{max}$, then $\sigma_a$ and $\sigma_m$) for one point on a real part.
2. Model a part with two planes of symmetry and a pin that can push but not pull, and verify the model against a force balance and a hand bracket before reading any stress from it.
3. Find the fatigue-critical point with the maximum principal stress, show that it has converged, and explain why the von Mises peak is somewhere else.
4. Estimate the fatigue strength of an aluminum alloy with no endurance limit using the Marin factors, then (after L22) the Goodman safety factor, and judge how much the operating temperature takes away from it.
5. Run Ansys's Fatigue Tool on your own alloy's S-N curve with the load condition set to match the part (zero-based here, not the tool's fully reversed default), and check its safety factor against your hand Goodman number before trusting it anywhere else.

---

## 3 · Background (read **before** lab)

### 3.1 Why a piston is a fatigue problem

At full load, the gas in a cylinder of a turbocharged gasoline engine peaks at roughly 100 bar (10 MPa) just after the spark, and falls back to nearly nothing for the rest of the four-stroke cycle. The crown, the pin bosses and the pin take that load once every two revolutions. No single stroke comes close to breaking it: the peak stress is below the alloy's room-temperature yield strength. What breaks pistons is the number of strokes.

The load goes from zero to a maximum and back to zero, so the stress at every point in the piston does the same. In Shigley's terms (§6-11, L22) that is a **zero-based** (or "repeated") stress, with stress ratio $R = \sigma_{min}/\sigma_{max} = 0$:

$$\sigma_a = \sigma_m = \frac{\sigma_{max}}{2}$$

That nonzero mean stress is why this lab cannot stop at an S-N curve. The curve you saw at L20 is for fully reversed loading ($\sigma_m = 0$). L22 (Fri Oct 23) gives you the Goodman line that accounts for $\sigma_m$, and your writeup uses it.

Pistons are cast or forged aluminum, and aluminum has **no endurance limit** (L20): its S-N curve keeps falling. Published fatigue strengths for aluminum are therefore quoted at a stated life, usually $5\times10^8$ cycles, and that is the number you design to.

**Which stress.** A fatigue crack grows when the material at its tip is pulled open, so the stress that matters at a candidate crack site is the largest **tensile** normal stress there, the maximum principal stress $\sigma_1$. Von Mises stress has no sign: a region squeezed hard in compression shows a large von Mises stress and still cannot open a crack. You will see this happen in the model.

### 3.2 Default model (start file [`labs/geometry/lab08-piston-quarter.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-piston-quarter.step))

| Item | Value |
|---|---|
| Engine | 2.0 L turbocharged four-cylinder, bore 86 mm, stroke 86 mm |
| Piston | Flat crown 7 mm thick; wall 4 mm; overall height 57 mm; pin bore Ø21 mm whose axis sits 30 mm below the crown top (the compression height); pin bosses with inner faces 26 mm apart; 3 mm fillets on every inside corner. Ring grooves, valve pockets and the skirt's oval profile are left out |
| Start file | **One quarter** of the piston: the part with $x \ge 0$ and $z \ge 0$. $Y$ points up through the crown, the pin axis is $X$ |
| Material | 4032-T6 forged aluminum (properties in §3.3). In Ansys you **add it as a new material** in Engineering Data, with its S-N curve (§5, step 3) |
| Symmetry | **Frictionless Support** on the $x = 0$ cut face, and on the **two** $z = 0$ cut faces |
| Pin | **Compression Only Support** on the pin bore face |
| Load | **Pressure, 10 MPa**, on the crown top face |
| Mesh | Quadratic elements; global element size 4.5, 3.0 and 2.0 mm |

**Why a quarter, and why those supports.** The piston is symmetric about the plane through the pin axis and about the plane across it, so one quarter carries all the information at a quarter of the cost. A point on a symmetry plane cannot move through the plane, because its mirror image would have to move through it the opposite way at the same time, but it can slide along the plane. That is exactly what a Frictionless Support enforces. The pin is modeled as rigid and frictionless, and it can push on the bore but cannot pull on it, which is what a Compression Only Support does. A frictionless pin on its own would let the piston slide along the pin axis and spin about it; the two symmetry supports are what stop both.

**Why stiffness does not matter here.** With loads given as forces and supports that do not move, the stress in a single-material part depends on Poisson's ratio but not on Young's modulus. Ansys's library Aluminum Alloy has $\nu = 0.33$, the same as 4032-T6, so the two give the same stresses (measured: 71.002 MPa at the crown centre with either). What differs is the strength side: the library alloy carries a generic S-N curve, so the fatigue numbers need 4032-T6's own.

### 3.3 Material data: 4032-T6 forged piston alloy, room temperature

| Property | Value |
|---|---:|
| Ultimate tensile strength $S_{ut}$ | 380 MPa |
| Yield strength $S_y$ | 315 MPa |
| Fatigue strength $S_f'$, fully reversed, $5\times10^8$ cycles (rotating-beam specimen) | 110 MPa |
| Young's modulus, Poisson's ratio | 79 GPa, 0.33 |
| S-N line for Ansys, fully reversed (two points, straight on log-log axes) | 342 MPa ($0.9\,S_{ut}$) at $10^3$ cycles; 110 MPa at $5\times10^8$ cycles |

Source: typical properties for 4032-T6 (Aluminum Association and ASM data, as listed on supplier sheets such as [this one](https://www.smithshp.com/pdf/4032-aluminium.pdf)); aluminum fatigue strengths in those tables are for $5\times10^8$ cycles of completely reversed stress on an R. R. Moore rotating-beam specimen. The $10^3$-cycle point is the usual $0.9\,S_{ut}$ anchor of the S-N line from L20. The crown of a running gasoline engine is much hotter than room temperature, which section 7 asks you to deal with.

**Why you enter the alloy yourself.** Engineering Data's General Materials library holds twelve materials. Engineering Data Sources lists fourteen more libraries, among them a Granta sample with thirty-nine named alloys (6061-T6, 4140 steel, Ti-6Al-4V, and so on) that have density, stiffness, yield and ultimate strength. Across all fifteen libraries on the lab image (644 materials), **only Structural Steel and Aluminum Alloy carry an S-N curve**. A fatigue analysis of any other alloy starts with a new material, typed in from a data sheet, which is what step 3 does.

### 3.4 Ansys's Fatigue Tool: the load condition is yours to set

The Fatigue Tool (Solution > Insert > Fatigue > Fatigue Tool) reads the static stresses you already solved; it does not solve again, so changing a setting and re-evaluating takes seconds. It needs four decisions from you, and **its defaults are wrong for the piston**:

| Setting | Default | For the crown | Why |
|---|---|---|---|
| Loading Type | Fully Reversed ($R = -1$, the rotating-beam test) | **Zero-Based** ($R = 0$) | The firing pressure goes from zero to its peak and back. **Ratio** takes any other $R = \sigma_{min}/\sigma_{max}$; **History Data** takes a file of load factors (a measured record), counts its cycles with rainflow counting and sums the damage with Miner's rule |
| Mean Stress Theory | None | **Goodman** | A zero-based cycle has $\sigma_m = \sigma_a$, and the S-N curve was measured at $\sigma_m = 0$. Goodman uses the Tensile Ultimate Strength you entered |
| Stress Component | Equivalent (von Mises) | **Max Principal** | A crack opens under tension (section 3.1) |
| Fatigue Strength Factor (Kf) | 1 | **Your P-5 Marin product**, $k_ak_bk_ck_dk_e$ | Despite the name, this is not L21's notch $K_f$ (which is above 1): Ansys multiplies the whole S-N curve by it, so the right value is at most 1. The notch is already in the model's stress |

The worksheet the tool opens with draws the cycle it assumes, so you can see the load type change as you set it.

**Optional video support:** the Stage A walkthrough on the Lab 8 page. For the piston, [Inside a Piston](https://youtu.be/WOom8kqXRfE) (2 min), a narrated animation that takes a car engine apart down to the quarter model you will use, and [Build the Quarter-Piston Model](https://youtu.be/coPuzKKOWtE) (4 min), a walkthrough of the model build that stops at the pin-reaction check: the stresses are yours to find. Two more show the whole pass with every stress result, so watch them only **after** you have committed P-4: [the whole Ansys session, built by hand in real time](https://youtu.be/XpIepsIp9rQ) (16 min, every click from the Start menu on, including the Workbench project page, nothing cut) and [the same session, trimmed](https://youtu.be/xQGfSOxpyCc) (5 min, the waits cut). Part two puts the result through **Ansys's Fatigue Tool**: typing 4032-T6 in with its S-N curve, the load types (Fully Reversed, Ratio, Zero-Based, History Data), Goodman, and the crown-center check against the hand number, [in real time](https://youtu.be/-VfIesEiE3c) (16 min) or [trimmed](https://youtu.be/IHQzj-31N5c) (4 min). It also shows results, so watch it after P-4 too.

---

## 4 · Hand calculations (worked in your writeup; nothing is due before the session)

There is no pre-session assignment. These are the hand values your writeup compares the finite element analysis (FEA) against, and you work them in the writeup, due the Wednesday after the lab. The item marked **committed** is a quick prediction: type it into `labs/lab-08/prediction-<netid>.md` in your own repository in the session's opening minutes, before you solve, so the commit time shows it came first. Committed predictions are never revised after the model runs; Section 7 asks you to reconcile them instead.

**P-1.** Gas force on the whole crown at 10 MPa, $F = p\,\pi D^2/4$, and the share of it the quarter model's pin must carry, $F/4$. That second number is the **check on you**: the pin reaction in your model has to equal it.

**P-2.** Cycles in a 200,000-mile life, if the car averages 40 mph and the engine averages 2,000 revolutions per minute (rpm). A four-stroke engine fires each cylinder once every **two** revolutions. Compare your answer with $10^6$ cycles (where a steel's endurance limit begins) and with $5\times10^8$ cycles (where the aluminum data in §3.3 is quoted).

**P-3.** A bracket for the crown stress. Treat a 1 mm wide strip of the crown, $t = 7$ mm thick, as a beam spanning the $L = 26$ mm between the inner faces of the pin bosses, under the 10 MPa pressure. Work the bending stress at the underside of the strip's center for a **simply supported** strip and for a **fixed-fixed** strip. The real crown is neither, so the FEA value at the crown-underside center should land between your two numbers.

**P-4.** **Committed**, before you solve: (a) where in the piston will the largest **tensile** stress be: crown underside center, crown top above the bosses, top of the pin bore, bottom of the pin bore, or the skirt? (b) Your estimate of its value at 10 MPa. Type both into `labs/lab-08/prediction-<netid>.md` in your own repository at the start of the session.

**P-5.** From L21: the corrected fatigue strength $S_f = k_a k_b k_c k_d k_e\,S_f'$ at the crown. Use a machined surface (Shigley Table 6-2) at $S_{ut} = 380$ MPa; the size factor from the equivalent diameter of a rectangular section in bending, $d_e = 0.808\sqrt{h\,b}$ with $h = 7$ mm (the crown) and $b = 26$ mm (the strip between the bosses); $k_c$ for bending; $k_d = 1$ for now (section 7 returns to temperature); and 99 % reliability (Shigley Table 6-4). Record each factor and $S_f$.

**P-6.** Wednesday's paper clip (Sec. 5, stage A) becomes a flat steel bar **100 mm long, 12 mm wide, 2 mm thick**, pulled in tension by **1200 N**. Compute the gross-section nominal stress F/(w·t), and the net-section nominal stress at a cross-section carrying two semicircular edge notches of radius **1.5 mm**. Then read Kt for that notched bar from Shigley Table A-15 and record the value **and** which figure you read it from. Three numbers and a source.

---

## 5 · Procedure (50 min: pairs; swap driver/navigator between stages)

### Stage A: model Wednesday's demo (0-12 min, 4 pts)

In class on Wed Oct 21 two paper clips were flexed to failure, one plain and one nicked first, and the nicked one went in a small fraction of the cycles. L21 gave you the machinery for that (notch sensitivity q, and Kf = 1 + q(Kt − 1)); stage A gives you the stress that machinery multiplies. You model both bars, plain and notched, and read the peak in each.

1. New Static Structural system, **2D**, plane stress. Sketch a **100 × 12 mm** rectangle, make it a surface body, thickness **2 mm**, structural steel.
2. **Plain bar:** u_x = 0 on the whole left end edge, u_y = 0 at the midpoint vertex of that edge, **1200 N in +x** on the right end edge. Solve with quadratic elements. Insert **Normal Stress (X axis)** and read the value away from both ends. Record it in Table 6-0.

   This one is a check on you, not on the mesh: a plain bar in uniform tension has no concentration anywhere, so the model has to return the P-6 gross nominal stress almost exactly. If it does not, something in your loads or supports is wrong and stage B would have inherited it.
3. **Notched bar:** edit the same sketch, cut **two semicircular notches of radius 1.5 mm**, one from each long edge, facing each other at mid-length. Regenerate, add local sizing on the two notch arcs (~0.2 mm), re-solve, and record the peak σ_x at the notch root, scoped to the notch edges rather than read off the legend.
4. Compute the measured ratio **Kt,FEA = σ_max / σ_net,nom** using your P-6 net-section nominal, and the **peak-to-plain ratio** σ_max / 50 MPa. Record both in Table 6-0.
5. **Reconcile with the demo:** two sentences in your writeup. The two clips carried the same load; by what factor did the notch raise the local stress, and how does that compare to the factor by which it cut the life? Name which of the two factors is larger and say why that is what fatigue does. (Hand check, from P-6: 50.0 MPa gross, 66.7 MPa net; the chart Kt is the one you sourced, and your Kt,FEA should land near it.)

### Stage B, part 1: the piston (12-43 min)

**Setup and first solve (12-24 min).**

1. Each partner commits their P-4 prediction to their prediction file, then states it aloud; the navigator writes both under Table 6-2, no revisions from here on.
2. New **Static Structural** system. Geometry: import [`labs/geometry/lab08-piston-quarter.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-piston-quarter.step). You should see one quarter of a piston standing crown-up, with two flat cut faces.
3. **Material: 4032-T6, typed in.** Open Engineering Data and click *Click here to add a new material*; name it `Aluminum 4032-T6`. From the Toolbox, double-click **Isotropic Elasticity** (Linear Elastic), **Tensile Ultimate Strength** (Strength) and **S-N Curve** (Life), then fill the yellow cells from §3.3: $E$ = 79,000 MPa, $\nu$ = 0.33, $S_{ut}$ = 380 MPa, and the S-N table's two rows, 1000 cycles at 342 MPa and 5E+08 cycles at 110 MPa. (Read the Toolbox before each click: its list shifts as categories open.) Return to the project, open Mechanical, set Units to millimetres, and set the body's **Assignment** to Aluminum 4032-T6.
4. **Supports and load** (Environment toolbar):
    - **Frictionless Support** on the $x = 0$ cut face: the flat face that cuts across the crown between the two bosses.
    - **Frictionless Support** on the $z = 0$ cut faces: the flat faces that contain the pin axis. The bore splits that plane into **two** faces; select both (Ctrl + click).
    - **Compression Only Support** on the pin bore face, the half-cylinder. Leave its settings at their defaults.
    - **Pressure, 10 MPa**, on the crown top face. A positive pressure pushes into the face, which here is downward.
5. **Mesh:** set Element Order to **Quadratic** and the global Element Size to **4.5 mm**, then solve. The Compression Only Support makes the solve iterate (the solver is finding where the pin touches), so it takes longer than the earlier labs' models. That is expected.

**Check the model before reading any stress (24-27 min).**

6. Insert a **Force Reaction** with its Boundary Condition set to the Compression Only Support. On the 4.5 mm mesh its $Y$ component must equal your P-1 quarter force, 14,522 N, to within about 1 %. If it does not, a load or support is wrong, and every stress in the model is wrong with it. (Its $Z$ component is not zero, and should not be: the pin pushes the bore outward as well as up, and the $z = 0$ symmetry support balances that.) Record it in Table 6-1.
7. Insert a **Maximum Principal Stress** result scoped to the **crown-underside center**: the edge where the two cut faces meet runs down through the crown, and its lower end is that point. Select that vertex and set it as the result's Geometry. Record the value in Table 6-1 and check it against your P-3 bracket.

**Find the hot spot and converge it (27-34 min).**

8. Insert a **Maximum Principal Stress** result for the whole body and an **Equivalent (von Mises) Stress** result for the whole body. For each, record the maximum and **where** it sits (Table 6-2). Look at the crown from underneath. The two peaks are not in the same place; note where each one is, and what the maximum principal stress is at the von Mises peak.
9. Re-solve with the global Element Size at **3.0 mm** and then **2.0 mm**, a constant refinement ratio of 1.5. Record the crown-center value and the two whole-body peaks at each size. The crown-center value is converged when the last change is under 2 %.

**Fatigue at the crown center, by hand and with the Fatigue Tool (34-41 min).**

10. The crown center goes from 0 to your converged $\sigma_1$ once per firing stroke. Compute $\sigma_a$ and $\sigma_m$, and the ratio $S_f/\sigma_a$ using your P-5 $S_f$. That ratio ignores the mean stress, so it overstates the margin. Record it in Table 6-3.
11. **The Fatigue Tool**, on your finest mesh. Right-click Solution > Insert > Fatigue > **Fatigue Tool**, and set the four rows of §3.4: Loading Type **Zero-Based**, Mean Stress Theory **Goodman**, Stress Component **Max Principal**, Fatigue Strength Factor (Kf) = your P-5 Marin product. From the Fatigue Tool tab insert a **Safety Factor** with Design Life = your P-2 cycles (type `3e8`) and a **Life**, then evaluate. Record the whole-body minimum safety factor and where it sits. Then select the crown-underside center vertex as in step 7 and insert a second Safety Factor scoped to it, same design life: that number is the Goodman safety factor A-3 asks you to reproduce by hand after L22.
12. Change Loading Type to **Fully Reversed**, evaluate, record the crown-center safety factor, and set it back to Zero-Based. Nothing about the part changed. Record both in Table 6-3.

**Compare (41-43 min).**

13. Put your crown-center $\sigma_1$ and your Fatigue Tool safety factor beside the pair next to you. If they differ by more than a couple of percent, find out which support, load, mesh or Fatigue Tool setting differs.

### Stage B, part 2: take the principle somewhere real (43-46 min in lab, finish after)

14. Choose **one** of the two tasks below, set it up before you leave, and finish it in your writeup by Wed Oct 28. Doing the other one too is worth up to 2.5 points of extra credit. Both are graded for accuracy against the rubric in section 8, not for completion.
    - **Case study: the de Havilland Comet, the other half.** A pressurized cabin is loaded the way the piston crown is: zero to a maximum and back once per flight, a zero-based cycle. L7 set up the Comet's square windows and L21 supplied what was missing then: q, and Kf = 1 + q(Kt − 1). At home, build a 100 × 40 × 5 mm aluminum plate with a 10 × 10 mm square hole with 1 mm corner radii, find its Kt with a converged mesh, and carry it through to Kf for an aluminum skin at $S_{ut}$ = 470 MPa. Report Kt, q, Kf, and the alternating and mean stress that a 50 MPa nominal cabin cycle actually applies at that corner. One paragraph: the aircraft was proof-tested to well above its service pressure and still failed in service, so what did the static test not measure? Source material: `outputs/case-studies/sources/01_de-havilland-comet-pressurization-fatigue-failures/`.
    - **Your own everyday example.** Section 4 of the everyday-examples guide collects the notches around you that see repeated load: a keyway, a first engaged thread, a snap-fit root, a spoke bend. Photograph one, measure or estimate r and d, read Kt from the chart and q from the notch-sensitivity charts (Shigley Figures 6-26 and 6-27), and report Kf. Estimate how many load cycles it sees in its life, the way P-2 did for the piston. One paragraph: where would the crack start, and what single geometry change would you make first, and by what factor would it move Kf?
    - **Extra credit only: fatigue meets topology optimization, the connecting rod.** Ansys's topology optimization has no fatigue constraint: on the lab image (2024 R1) its response constraints are mass, volume, compliance, global and local von Mises stress, displacement, reaction force, natural frequency, center of gravity, moment of inertia, temperature and manufacturing rules. A fatigue requirement therefore has to enter as a stress limit. For the crown's zero-based cycle, Goodman at a design factor $n$ gives $\sigma_{max} \le 2/[n(1/S_f + 1/S_{ut})]$. The connecting rod under the pin sees a different cycle: 58 kN of compression at firing and about 18 kN of tension from inertia at the top of the exhaust stroke. Write that cycle's $\sigma_a$ and $\sigma_m$ as fractions of the stress the firing load alone produces, apply Goodman (a compressive mean earns no credit), and solve for the stress limit to give the optimizer. Then run the connecting-rod study with Minimize Mass and a Global von Mises Stress constraint at your limit ([walkthrough video](https://youtu.be/9k6wuWd_2K0)), and report the mass it kept and where on the result a fatigue crack would start.

### Individual exit question (46-50 min)

15. Answer the exit question alone, on the Canvas lab writeup submission, no discussion, before you leave. The submission is not complete without it.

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

### Table 6-1: The piston model checked (4.5 mm mesh)

| Check | Hand value | FEA value | Pass? |
|---|---:|---:|---|
| Pin reaction, $Y$ component (N) | (P-1) | | must match to about 1 % |
| Crown-underside center, $\sigma_1$ (MPa) | between ____ and ____ (P-3) | | inside the bracket? |

### Table 6-2: Hot spot and convergence (global element size, quadratic, ratio 1.5)

| Element size (mm) | Elements | $\sigma_1$ at crown center (MPa) | Change (%) | $\sigma_1$ max anywhere (MPa) and where | von Mises max (MPa) and where | $\sigma_1$ at the von Mises peak (MPa) |
|---:|---:|---:|---:|---|---|---:|
| 4.5 | | | n/a | | | |
| 3.0 | | | | | | |
| 2.0 | | | | | | |

Committed prediction (P-4, as committed): location __________ value __________ &nbsp;&nbsp; Converged FEA: location __________ value __________

### Table 6-3: Fatigue at the crown center

| Quantity | Value |
|---|---:|
| $\sigma_{max}$ (converged $\sigma_1$, MPa) and $\sigma_{min}$ (MPa) | |
| $\sigma_a$ and $\sigma_m$ (MPa) | |
| $k_a$, $k_b$, $k_c$, $k_d$, $k_e$ and $S_f$ (P-5, MPa) | |
| $S_f/\sigma_a$, ignoring the mean stress | |
| Fatigue Tool safety factor at the crown center: zero-based, Goodman, P-2 life (step 11) | |
| The same, Fully Reversed (step 12) | |
| Fatigue Tool whole-body minimum safety factor, and where (step 11) | |
| Goodman $n_f$ by hand (A-3, after L22) | |
| $k_d$ at which $n_f = 1$ (A-4) | |

---

## 7 · Analysis (answer in your writeup)

**A-1.** *(Reconciliation, required.)* Compare your committed P-4 prediction (location and value) with the converged FEA: % difference plus a one-paragraph cause. If you predicted the wrong location, say what you missed about how the load gets from the crown to the pin.

**A-2.** The von Mises peak and the maximum principal peak are in different places. Where is each, and is the stress at the von Mises peak mainly tension or compression? Then work the zero-based Goodman check of A-3 twice, once with the converged crown-center $\sigma_1$ and once with the von Mises peak treated as if it were a tensile stress, and explain in two or three sentences why the second one gives a misleading answer for crack growth. Then look at where the Fatigue Tool puts its whole-body minimum (step 11). What is the stress cycle at that point (check the minimum principal stress there), and why does Goodman, in Ansys and on Shigley's diagram, still count it?

**A-3.** *(After L22, Fri Oct 23.)* The modified Goodman safety factor at the crown center, using your P-5 $S_f$ and $S_{ut}$ = 380 MPa:

$$\frac{1}{n_f} = \frac{\sigma_a}{S_f} + \frac{\sigma_m}{S_{ut}}$$

Compare it with the step-10 ratio $S_f/\sigma_a$, and say in one sentence what the mean stress cost. Then compare it with your step-11 Fatigue Tool number. If they differ by a few percent, say why: at what life does each read the S-N line? (Set the tool's Design Life to `5e8` and evaluate again if you want to check.)

**A-4.** The crown center of a running gasoline engine sits at roughly 270 to 310 °C, and aluminum piston alloys lose a large part of their fatigue strength at those temperatures, as much as 80 % in some alloys ([DieselNet, *Piston Cooling*](https://dieselnet.com/tech/combustion_piston-cool.php)). Find the temperature factor $k_d$ at which your Goodman $n_f$ falls to 1. Say whether you think the crown would survive at temperature, and name one change a piston designer could make if it would not.

**A-5.** Name two things this model leaves out that would change the stress at the crown center (for example the temperature difference through the crown, the ring grooves, the reciprocating mass's inertia at high rpm, a pin that bends), and for each say whether it would raise or lower $n_f$, and why.

**A-6.** *(The load condition.)* Step 12 changed one setting and nothing about the part. Report both crown-center safety factors, say which one describes the piston and why, and name one part of a car whose critical stress really is fully reversed. If you had the cylinder-pressure trace through all four strokes instead of a single peak, which Loading Type would take it, and what would Ansys do with it?

---

## 8 · Deliverables and scoring

**One writeup per pair**, ≤3 pages, written together; each partner commits it in their own repository under `labs/lab-08/`, with your model files beside it. Submit the **link to that folder** on the Canvas lab writeup submission. Due **Wed Oct 28, 5:00 pm Mountain Time**. It contains:

- **Stage A** (½ page): the two stress plots, plain and notched, Table 6-0, and the two-sentence reconciliation with the two paper clips from class.
- **Stage B part 1**: model-summary table (geometry, element type and order, mesh, supports, loads, material); one annotated figure of the maximum principal stress seen from under the crown, with the von Mises peak marked; Tables 6-1 to 6-3; A-1 to A-5. Any stress you quote must say where it was read, from which scoped result, and at which mesh size.
- **Stage B part 2** (≤1 page): your chosen task, the Comet's fatigue half or your own notch, per step 14. The optional second task goes in the same writeup under its own heading.
- **Hand calculations** P-1 to P-6 in the writeup, with both partners' committed P-4 predictions linked.
- **Exit question (last 4 minutes, alone, no discussion, on the Canvas lab writeup submission):** *Your piston model's largest von Mises stress and its largest maximum principal stress are in different places. In two sentences: at which of the two would you expect a fatigue crack to start, and why does the sign of the stress matter for fatigue when it does not for a first-cycle yield check?* The submission is not complete without it.

### Scoring (10 points, graded for accuracy against the rubric, not completion)

| Item | Pts |
|---|---:|
| Stage A: plain bar returns the nominal, notched peak extracted correctly, both ratios computed against the hand values worked in the writeup, and reconciled with the class demo | 4 |
| Stage B: model passes both checks, crown center converged and reconciled with the committed prediction, the fatigue chain (cycles, $\sigma_a$ and $\sigma_m$, Marin, Goodman) done correctly, and part 2 done accurately | 6 |
| **Extra credit:** the other part-2 task, same accuracy standard | +2.5 |
| **Extra credit:** the connecting-rod topology task, same accuracy standard | +2.5 |

The instructor key carries the row-by-row rubric behind each line.

---

## 9 · Wrap-up / Debrief Prompts (instructor-led)

- Show of hands: who predicted the pin bore for the largest tensile stress? Why is that a reasonable guess, and what does the crown do that the guess missed?
- What does the 4.5 mm mesh get wrong at the crown center, and by how much? Compare with the Lab 5 and Stage A notches: why does this hot spot converge so much faster?
- The model passes its force check exactly and lands inside the strip bracket. What would it take to convince you the crown-center number is right, rather than just consistent?
- Look ahead: L22 (Fri Oct 23) gives you Goodman for A-3, and L23 (Mon Oct 26) gives you the von Mises form of it for combined loading. Keep your numbers.

---

