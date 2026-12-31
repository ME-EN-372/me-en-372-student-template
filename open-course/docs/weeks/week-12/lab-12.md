# Lab 12: Bolted-Joint Finite Element Analysis: Pretension and Contact

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 12 of 14 (Th Nov 19) &nbsp;|&nbsp; **Version:** 1.0 (2026-08)
**What this lab certifies:** you can analyze pressure vessels, press fits, and bolted joints; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.
**Shigley sections:** [§8-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/306[data-uuid-1e41c714a81b48f8b511f205c8c0b2ec]!/4) to [§8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4) (joint stiffness constant, member stiffness, bolt strength, tension joints under external load)
**Duration:** 50 min, in two stages: 15 min modeling Wednesday's class demo, 31 min on the load-sharing sweep &nbsp;|&nbsp; **Format:** computer lab; pairs at adjacent stations, one writeup per pair
**Deliverable:** **Lab 12 writeup**, written with your partner and committed by each of you in your own repository (`labs/lab-12/`), link submitted on the Canvas lab writeup submission, due **Tue Nov 24, 5:00 pm Mountain Time** (pulled forward one day because Wed Nov 25 is a BYU no-class day)

> *Tenth FEA-instruction session of the Thursday lab track. Builds directly on L31 (Fri Nov 13: thread mechanics, preload, torque) and on L33 (Wed Nov 18: joint stiffness and external-load sharing, including the Hyatt Regency walkway case). In this session you test the Shigley C-factor story with a pretensioned, frictional-contact FEA model.*

---

## 1 · Materials & Safety

**Software / accounts (per station):** Ansys Workbench Mechanical (lab image; SolidWorks available as a backup for geometry edits), your course repository, which carries [`labs/geometry/lab12-bolted-joint.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab12-bolted-joint.step), and your Canvas login for the lab writeup submission.

**Computer-lab conduct:** save work to your network/cloud space (local drives are wiped); no food or drink at the stations; do not unplug or swap peripherals; log off before leaving so the next section gets a clean seat.

---

## 2 · Learning Objectives

By the end of this lab you should be able to:

1. Apply a **bolt-pretension load** and a **frictional contact** pair in Ansys Workbench Mechanical, and explain why the preload must be applied (then locked) in its own load step.
2. Extract the **bolt working load F_b as a function of external separating load P** from a multi-step solution.
3. Compare the FEA load-sharing slope dF_b/dP with the hand-calculated **joint stiffness constant C = k_b/(k_b + k_m)** from Shigley [Ch. 8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/298[data-uuid-ef209e955267483f95e03c3031d470a9]!/4), report the percent difference, and defend a physical cause for it.
4. Use contact-pressure plots to visualize the **member "pressure frustum"** that the Shigley conical-frustum member-stiffness model idealizes.
5. Identify where the model's idealizations (fully fixed lower face, bonded head/nut faces, no thread helix, guessed friction coefficient) stop matching a real joint.

---

## 3 · Background (read **before** lab)

L33 (Wed Nov 18) derived the central, and initially surprising, result for a preloaded tension joint: the bolt does **not** feel the full external load. As long as the clamped members stay in contact, an external separating load P splits between bolt and members in proportion to their stiffnesses:

> F_b = F_i + C·P &nbsp;&nbsp;&nbsp; F_m = F_i − (1 − C)·P &nbsp;&nbsp;&nbsp; C = k_b / (k_b + k_m)

Because the clamped plates are much stiffer than the bolt, C is typically 0.1-0.3: the bolt sees only 10-30 % of P until the members separate at P₀ = F_i/(1 − C), after which the bolt takes everything. This is why preload is the joint's life insurance (and why it matters for bolt fatigue, the L34 topic on Fri Nov 20).

The hand calculation, however, leans on idealizations. A conical pressure frustum with a 30° half-apex angle for k_m, load introduced at the head and nut planes, symmetric plates. In this lab you build the joint in FEA with a **bolt-pretension element** and **frictional contact** between the plates and measure the load sharing directly, then reconcile the two.

**The lab model (start file [`labs/geometry/lab12-bolted-joint.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab12-bolted-joint.step) in your course repository):**

- Two steel plates, each **100 mm × 60 mm × 12 mm** (grip l = 24 mm), with an **11 mm clearance hole** at the center.
- One **M10 × 1.5, class 8.8** bolt, modeled as a Ø10 mm shank with simplified Ø16 mm × 8 mm cylindrical head and nut (no thread helix). Bolt length 35 mm; threaded length L_T = 26 mm, so l_d = 9 mm of unthreaded shank and l_t = 15 mm of threads lie in the grip.
- Structural steel throughout, E = 207 GPa, ν = 0.29.
- Preload **F_i = 0.75 F_p = 26.1 kN** (F_p = A_t S_p = 58.0 mm² × 600 MPa = 34.8 kN; A_t from Shigley Table 8-1, S_p from Shigley Table 8-11).
- **Frictional contact (μ = 0.2)** between the plates; head and nut faces **bonded** to the outer plate faces.
- External load P applied where the theory puts it: as pressure on the **bearing annulus around the bolt head and around the nut**. The Ø11 → Ø16 mm ring on each plate's outer face, pulling the two plates apart, ramped 0 → 12 kN. Both rings are loaded, so the model is self-equilibrated; switch **Weak Springs = On** to hold the rigid-body modes and use **no fixed support**.
- The start file has those rings imprinted for you. Each plate's outer face is three faces: the Ø11 → Ø16 head/nut footprint, a Ø16 → Ø30 ring (30 mm is where the 30° frustum reaches the interface), and the rest of the plate. Section 3.1 explains why the load goes on the first of them and not the whole face.

![Bolted-joint cross-section: torque, preload, and the clamped members](../../activities/figures/bolted-joint-torque-tension.svg)

*Course drawing.*

**Prerequisite reading:** Shigley [§8-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/306[data-uuid-1e41c714a81b48f8b511f205c8c0b2ec]!/4) to [§8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4); L31 and L33 notes. **Optional video support** (legacy BYU ME 372 channel): [R20 Bolted Joint Total](https://www.youtube.com/watch?v=bJeQ7UiNCJk) (29:39) walks this exact class of model; [ContactTotal](https://www.youtube.com/watch?v=dv6Jgufj6hU) (39:27) covers contact setup and diagnostics in depth.

---

## 4 · Hand calculations (worked in your writeup; nothing is due before the session)

There is no pre-session assignment. These are the hand values your writeup compares the FEA against, and you work them in the writeup, due the Wednesday after the lab. The items marked **committed** are quick predictions: type them into `labs/lab-12/prediction-<netid>.md` in your own repository in the session's opening minutes, before you solve, so the commit time shows they came first. Committed predictions are never revised after the model runs; Section 7 asks you to reconcile them instead.

### 3.1 Where the load enters, and why the sheet is fussy about it

Shigley's C is derived for an external load that enters the members **at the head and nut bearing planes**. That is not a detail: it is the whole model. Spread the same P over the whole 100 × 60 mm plate face instead and most of it never reaches the bolt. It travels down the plate outside the clamped column and pushes the interface apart from the rim inward. Measured on this exact model (Ansys 2024 R1):

| where P is applied | C_FEA |
|---|---|
| the whole 6 000 mm² outer face | **0.011** |
| the Ø16 → Ø30 ring | **0.058** |
| the Ø11 → Ø16 bearing annulus (this lab) | **0.205** |
| Shigley, Eq. 8-22 to 8-24 | 0.208 |

The hand calculation is right; a model that disagrees with it by twenty times is answering a different question. That is worth more than the number itself, and it is what question A-3 asks you to think about.

**P-1.** Compute the bolt stiffness k_b = A_d A_t E / (A_d l_t + A_t l_d), with A_d = 78.5 mm², A_t = 58.0 mm², l_d = 9 mm, l_t = 15 mm.

**P-2.** Compute the member stiffness k_m from the Shigley exponential fit (Eq. 8-23), k_m = E d A e^(B d/l), with steel constants A = 0.787 15, B = 0.628 73, d = 10 mm, l = 24 mm.

**P-3.** Compute the joint constant **C = k_b/(k_b + k_m)** and write it to three decimal places. **Committed**, before you solve: type it into `labs/lab-12/prediction-<netid>.md` in your own repository at the start of the session.

**P-4.** Predict the bolt force at P = 8 kN: F_b = F_i + C·P, with F_i = 26.1 kN. Also compute the member (clamp) force F_m at the same P.

**P-5.** Compute the separation load P₀ = F_i/(1 − C). Will the plates separate anywhere in the 0-12 kN load range of this lab's run?

**P-6.** Wednesday's instrumented joint (Sec. 5, stage A) was an M10 × 1.5 class 8.8 bolt tightened to **T = 45 N·m** with a nut factor of **K = 0.20**. Compute the preload it produced from T = K·F_i·d, then the resulting tensile stress in the bolt using A_t = 58.0 mm². Two numbers, with units. Then one sentence: class 8.8 has a proof strength of 600 MPa, and Shigley's recommendation (Eq. 8-31) for a joint that will be taken apart again is F_i = 0.75 F_p, which is 75% of proof, so was the wrench in class set about right?

*(Check: P-1 through P-3 should land near k_b ≈ 0.55 MN/mm, k_m ≈ 2.1 MN/mm, C ≈ 0.21. If you are far off, recheck units before lab.)*

---

## 5 · Procedure (50 min)

Work in **pairs at adjacent stations**. One station drives, the other keeps the data table and cross-checks each number before it is written down. Swap roles between the stages.

### Stage A: model Wednesday's demo (0-15 min, 3 pts)

In class on Wed Nov 18 a bolt was tightened on the instrumented joint and a load cell showed what the torque wrench had actually done, T = K·F_i·d turned into a number on a display. Stage A is that joint, rebuilt in Ansys, and it is the same preload feature stage B runs its whole sweep on, learned first on the case where the answer is a single number you already computed.

1. Import [`labs/geometry/lab12-bolted-joint.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab12-bolted-joint.step) into a Static Structural system (three bodies: two plates and the bolt). Set the plate-to-plate pair to **Frictional, μ = 0.2** and both head/nut-to-plate pairs to **Bonded**. Check Ansys found exactly three pairs; auto-detection defaults everything to Bonded, and a bonded plate-to-plate pair cannot separate.
2. Apply a **Bolt Pretension** of the P-6 preload to the shank, as the only load, in a single step. No external load at all. Solve.

   Stage B uses a different preload, 26.1 kN, and that is deliberate rather than a typo: stage A models the joint as it was tightened in class, and stage B models it as a designer would specify it. Keep the two runs in separate systems so you do not have to remember which is which.
3. Record in Table 6-0: the Bolt Pretension **Working Load** (this should return what you put in, so it is a check on you rather than on the model), the **total normal contact force** on the plate-to-plate interface, and the outer diameter of the contact-pressure patch on that interface.
4. **Reconcile with the demo:** two sentences in your writeup. The bolt is pulling and the plates are pushing back, so how close is the interface contact force to the preload, and what law of physics says it has to be? Then: the load cell in class read the clamping force, not the bolt tension, so which of your two numbers is the one it was reading? (Hand check, from P-6: F_i = 22.5 kN and σ_i = 388 MPa, which is 64.6% of the 600 MPa proof strength, a little under the 0.75 F_p that Shigley Eq. (8-31) recommends for a reusable joint. The contact force should come back at 22.5 kN too.)

### Stage B, part 1: how the joint shares an external load (15-43 min)

**Setup and preload-only solve (17-24 min).** The contact setup is the one you built in stage A, so this block is about the seven load steps.

1. Import [`labs/geometry/lab12-bolted-joint.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab12-bolted-joint.step) into a Static Structural system (three bodies: two plates and the bolt). In **Connections**, set the plate-to-plate pair to **Frictional, μ = 0.2** and both head/nut-to-plate pairs to **Bonded**. Ansys auto-detects these three pairs; your job is to check it found exactly three and to fix the types, because auto-detection defaults everything to Bonded. A bonded plate-to-plate pair cannot separate, which would silently delete the effect this lab exists to measure.
2. In Analysis Settings set **Number of Steps = 7**. Step 1: apply a **Bolt Pretension** of 26 100 N to the shank. Steps 2 to 7: set the pretension to **Lock** and step the pressure on the two bearing annuli (Ø11 → Ø16, one around the head and one around the nut, pulling outward) so the total separating load is P = 2, 4, 6, 8, 10, 12 kN. Each annulus is 106 mm², so P = 2 kN is 18.9 MPa. A big pressure on a small ring, which is the point. Switch **Weak Springs = On**; with both rings loaded the model is self-equilibrated and needs no fixed support. Locking the pretension after step 1 is what makes the bolt carry only its share. Leave it on Load and the bolt force will not change at all.
3. Solve **Step 1 only** first (solve the full run later if time is tight. The solver completes all steps in one pass). Probe the Bolt Pretension result: the **Working Load** should read ≈ 26.1 kN. Record it.
4. Plot **contact pressure** on the plate interface for Step 1. Sketch (or screenshot) the pressure zone: this annular patch *is* the physical footprint the conical-frustum k_m model idealizes. Estimate its outer diameter and record it.

**External-load sweep (24-36 min).**

5. Solve all steps. For each of Steps 2-7, probe the Bolt Pretension **Working Load** F_b and record it in Table 6-1 alongside the applied P. Swap driver/recorder roles here.
6. For Step 7 (P = 12 kN), re-plot interface **contact status**. Is any of the interface "Near" or "Far" (i.e., locally separated)? Record yes/no and where.
7. Compute the FEA load-sharing slope **C_FEA = ΔF_b/ΔP** by fitting a line through your six (P, F_b) points (a spreadsheet linear fit is fine; so is (F_b,12 − F_b,2)/(12 − 2)).

**Reconciliation (36-41 min).**

8. Compute the percent difference between C_FEA and your committed hand-calc C (P-3), and between F_b at 8 kN (FEA) and your P-4 prediction. Agree, as a pair, on the **single most likely physical cause** of the difference and one sentence of evidence from your plots (e.g., measured frustum diameter vs. the 30° cone, load introduced at the top face rather than the head plane, fixed bottom face stiffening the members).
9. **Stretch goal (if ahead of schedule):** duplicate the last load step and push P to 40 kN. Watch F_b vs. P turn upward and the contact status open as P passes your predicted P₀ ≈ 33 kN. The bolt now carries everything.

**Compare (41-43 min).**

10. Put your pair's **C_FEA** (three decimals) beside the hand-calc C, with your frustum outer diameter noted. Discuss with your partner: which side of the Shigley line did you land on, and which cause in Section 7 explains that direction?

### Stage B, part 2: take the principle somewhere real (43-46 min in lab, finish after)

11. Choose **one** of the two tasks below, set it up before you leave, and finish it in your writeup by Tue Nov 24. Doing the other one too is worth up to 2.5 points of extra credit. Both are graded for accuracy against the rubric in section 8, not for completion.
    - **Case study: the Hyatt Regency walkways, 1981.** The L33 lecture worked the connection. A single rod originally carried both walkways; the built detail put the upper walkway's box beam between two nuts and doubled the load that one connection had to carry. At home, take this lab's joint model and run the same load-sharing sweep with the joint length `l` doubled to 48 mm, recomputing k_m from Eq. 8-23 and k_b from Eq. 8-17 for the longer bolt. Report C for both lengths (Shigley §8-7, p. 459: C = k_b/(k_b + k_m) "is called the stiffness constant of the joint", and the bolt carries CP + F_i, Eq. 8-24). One paragraph on what the numbers say: with both stiffnesses recomputed, C falls from about 0.208 to 0.141, because the longer bolt loses stiffness faster than the members do; the bolt's share rises only if the bolt stiffness is held fixed while the members soften. Either way, what does a change of a third in C say about a connection detail changed on a shop drawing without redoing the arithmetic? Source material: `outputs/case-studies/sources/02_hyatt-regency-walkway-collapse-hanger-rod-connection/`.
    - **Your own everyday example.** Section 9 of the everyday-examples guide collects the preloaded joints around you: a wheel nut, a bicycle stem bolt, a cylinder-head stud, a furniture cam bolt. Pick one, find the manufacturer's torque specification, and compute the preload and bolt stress it implies. One paragraph: what fraction of proof strength is that, and what would happen to the joint if someone tightened it by feel instead?

### Individual exit question (46-50 min)

12. Answer the exit question in Section 8 **alone, no discussion**, on the Canvas lab writeup submission, before you leave. The submission is not complete without it.

---

## 6 · Data Tables

### Table 6-0: Stage A, the instrumented-joint demo modeled

| Quantity | Hand value (P-6) | FEA value | Note |
|---|---:|---:|---|
| Bolt preload F_i (kN) | | | you applied it, so it must come back |
| Bolt tensile stress σ_i (MPa) | | n/a | arithmetic on A_t |
| Total normal contact force on the plate interface (kN) | | | equilibrium check against F_i |
| Contact-pressure patch outer diameter (mm) | n/a | | this is the frustum, measured |

### Committed predictions (from the file you committed before solving: copy, do not revise)

| Quantity | Value | Units |
|---|---:|---|
| k_b (P-1) | | kN/mm |
| k_m (P-2) | | kN/mm |
| C, hand calc (P-3, as committed) | | n/a |
| F_b at P = 8 kN (P-4) | | kN |
| P₀ separation load (P-5) | | kN |

### Table 6-1: FEA bolt working load vs. external load

| Step | P (kN) | F_b, FEA (kN) |
|---:|---:|---:|
| 1 | 0 | |
| 2 | 2 | |
| 3 | 4 | |
| 4 | 6 | |
| 5 | 8 | |
| 6 | 10 | |
| 7 | 12 | |

Frustum outer diameter at Step 1 (from contact-pressure plot): ________ mm &nbsp;&nbsp; Any local separation at 12 kN? ________

### Reconciliation

| Comparison | Hand calc | FEA | % difference |
|---|---:|---:|---:|
| Load-sharing constant C | | | |
| F_b at P = 8 kN | | | |

Most likely cause + one plot-based piece of evidence: ______________________________________________

---

## 7 · Analysis (feeds the writeup: answer all four)

**A-1.** *(Reconciliation.)* Report C_FEA vs. your committed C with percent difference, and defend one physical cause with evidence from your contact plots. Which idealization differs between the two models: the bolt stiffness k_b, or the member stiffness k_m and load-introduction plane? Justify.

**A-2.** Between P = 0 and 12 kN, roughly what fraction of each added kilonewton went into the bolt, and where did the rest go? Tie your answer to the contact-pressure change between Step 1 and Step 7.

**A-3.** This model introduces P at the bearing annuli, which is where Shigley's derivation puts it. A real joint rarely does: a bracket bolted to a machine frame is loaded somewhere out in the bracket, not in a ring around the bolt head. Using the table in Section 3.1, state which way that pushes C_FEA and by roughly how much, and say what a designer should therefore do with the value of C from a hand calculation, treat it as exact, as an upper bound, or as a lower bound? Defend the choice in one sentence. 

**A-4.** L34 (Fri Nov 20) covers bolt fatigue. Using F_b = F_i + C·P with your C_FEA: if P cycles 0 → 8 kN → 0, what alternating force does the bolt actually see? In one sentence, why does a small C protect the bolt from fatigue?

---

## 8 · Deliverables and scoring

**One writeup per pair**, ≤3 pages, written together; each partner commits it in their own repository under `labs/lab-12/`, with your model files beside it. Submit the **link to that folder** on the Canvas lab writeup submission. Due **Tue Nov 24, 5:00 pm Mountain Time** (pulled forward one day because Wed Nov 25 is a BYU no-class day). It contains:

- **Stage A** (½ page): the interface contact-pressure plot, Table 6-0, and the two-sentence reconciliation with the instrumented joint from class.
- **Stage B part 1**: model-summary table (geometry, element type, mesh, contacts, loads, material); annotated result figure; Table 6-1 with all six load steps; the C_FEA slope; the reconciliation paragraph with one defensible cause and one piece of plot evidence (A-1 to A-4 content).
- **Stage B part 2** (≤1 page): your chosen task, the Hyatt grip-length study or your own preloaded joint, per step 11. The optional second task goes in the same writeup under its own heading.
- **Hand calculations** P-1 to P-6 in the writeup, with both partners' committed P-3 values linked.
- **Exit question (last 4 minutes, alone, no discussion, on the Canvas lab writeup submission):** *Your FEA showed the bolt force rising only about 0.2 kN for every 1 kN of external load. In two sentences: where does the other ~0.8 kN go, and what changes at the moment the plates separate?* The submission is not complete without it.

### Scoring (10 points, graded for accuracy against the rubric, not completion)

| Item | Pts |
|---|---:|
| Stage A: preload applied and returned, interface contact force equal to it, frustum measured against the hand values worked in the writeup, and reconciled with the class demo | 4 |
| Stage B: six-step sweep tabulated, C_FEA fitted and reconciled against the committed hand C with one defensible cause, and part 2 done accurately | 6 |
| **Extra credit:** the other part-2 task, same accuracy standard | +2.5 |

The instructor key carries the row-by-row rubric behind each line.

---

## 9 · Wrap-up / Debrief Prompts (instructor-led)

- Ask pairs which side of the Shigley frustum line their C_FEA landed on. If most say the same side, what does that say that one pair's number cannot?
- Hyatt Regency callback (L33): the walkway failure was a *load-path/connection* failure, not "the bolts broke." Where in today's model would a doubled load path show up, in C, in F_i, or in the member geometry?
- The FEA had no threads, no thread friction, and a perfect F_i. In practice, what sets the real F_i, and how well do we know it? (Preview of torque scatter, K-factor from L31.)
- When would you *not* trust C = k_b/(k_b + k_m) at all? (Gasketed joints. See tomorrow's single worked example; prying action in flanges; short grip with stiff washers.)

---

