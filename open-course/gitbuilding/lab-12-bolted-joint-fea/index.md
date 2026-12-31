# Lab 12: Bolted-Joint Finite Element Analysis: Pretension and Contact

**Lab:** 12 of 14 (Th Nov 19)  
**Duration:** 50 min, in two stages: 15 min modeling Wednesday's class demo, 31 min on the load-sharing sweep  
**Format:** computer lab; pairs at adjacent stations, one writeup per pair  
**What this lab certifies:** you can analyze pressure vessels, press fits, and bolted joints; build a finite element model you can defend, and know when to trust it; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.  
**Shigley:** [§8-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/306[data-uuid-1e41c714a81b48f8b511f205c8c0b2ec]!/4) to [§8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4) (joint stiffness constant, member stiffness, bolt strength, tension joints under external load)  
**Deliverable:** **Lab 12 writeup**, written with your partner and committed by each of you in your own repository (`labs/lab-12/`), link submitted on the Canvas lab writeup submission, due **Tue Nov 24, 5:00 pm Mountain Time** (pulled forward one day because Wed Nov 25 is a BYU no-class day)

> *Tenth FEA-instruction session of the Thursday lab track. Builds directly on L31 (Fri Nov 13: thread mechanics, preload, torque) and on L33 (Wed Nov 18: joint stiffness and external-load sharing, including the Hyatt Regency walkway case). In this session you test the Shigley C-factor story with a pretensioned, frictional-contact FEA model.*

Read this page before your section meets. Nothing is due before the session.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/SuXqtN2h3zs" title="ME EN 372 Lab 12 (Stage A) - The Instrumented Joint: 22.5 kN, Held By Nothing" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 12 (Stage A) - The Instrumented Joint: 22.5 kN, Held By Nothing](https://www.youtube.com/watch?v=SuXqtN2h3zs). BYU Machine Design.* Stage A, every click: the joint with a bolt pretension as its only load and Weak Springs as its only hold - no displacement support anywhere, which is what the sheet asks for. The tree with nothing in it but Analysis Settings, Bolt Pretension and Solution, and then an interface Force Reaction reading 22 500 N against a 22 500 N preload, is what self-equilibrating looks like as two pictures: the joint pulls against itself and nothing outside it has to hold anything. The springs carry 3e-6 N at worst. Two things that look like faults and are not: the Working Load field reads 0 N on the step that defines the load, and contact status runs from 3 down to 1, because the rim of the interface is genuinely open. Watch it before the session.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Materials & Safety

**Software / accounts (per station):** Ansys Workbench Mechanical (lab image; SolidWorks available as a backup for geometry edits), your course repository, which carries [`labs/geometry/lab12-bolted-joint.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab12-bolted-joint.step), and your Canvas login for the lab writeup submission.

**Computer-lab conduct:** save work to your network/cloud space (local drives are wiped); no food or drink at the stations; do not unplug or swap peripherals; log off before leaving so the next section gets a clean seat.

---

## Learning Objectives

By the end of this lab you should be able to:

1. Apply a **bolt-pretension load** and a **frictional contact** pair in Ansys Workbench Mechanical, and explain why the preload must be applied (then locked) in its own load step.
2. Extract the **bolt working load F_b as a function of external separating load P** from a multi-step solution.
3. Compare the FEA load-sharing slope dF_b/dP with the hand-calculated **joint stiffness constant C = k_b/(k_b + k_m)** from Shigley [Ch. 8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/298[data-uuid-ef209e955267483f95e03c3031d470a9]!/4), report the percent difference, and defend a physical cause for it.
4. Use contact-pressure plots to visualize the **member "pressure frustum"** that the Shigley conical-frustum member-stiffness model idealizes.
5. Identify where the model's idealizations (fully fixed lower face, bonded head/nut faces, no thread helix, guessed friction coefficient) stop matching a real joint.

---

## Background

_Read **before** lab._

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

![Interactive 3D preview of lab12-bolted-joint.step](models/lab12-bolted-joint.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

![Bolted-joint cross-section: torque, preload, and the clamped members](figures/bolted-joint-torque-tension.svg)

*Course drawing.*

**Prerequisite reading:** Shigley [§8-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/306[data-uuid-1e41c714a81b48f8b511f205c8c0b2ec]!/4) to [§8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4); L31 and L33 notes. **Optional video support** (legacy BYU ME 372 channel): [R20 Bolted Joint Total](https://www.youtube.com/watch?v=bJeQ7UiNCJk) (29:39) walks this exact class of model; [ContactTotal](https://www.youtube.com/watch?v=dv6Jgufj6hU) (39:27) covers contact setup and diagnostics in depth.

---

## Hand calculations

_Worked in your writeup; nothing is due before the session._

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

## Steps in this lab

1. [.](01-stage-a-model-wednesday-s-demo.md){step}
2. [.](02-stage-b-part-1-how-the-joint-shares-an-external-load.md){step}
3. [.](03-stage-b-part-2-take-the-principle-somewhere-real.md){step}
4. [.](04-individual-exit-question.md){step}
5. [.](05-record-your-data.md){step}
6. [.](06-what-to-hand-in.md){step}

