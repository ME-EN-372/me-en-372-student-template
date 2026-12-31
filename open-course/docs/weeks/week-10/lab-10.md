# Lab 10: Finite Element Analysis Studio (Project Lab 3)

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 10 of 14 (Th Nov 5) &nbsp;|&nbsp; **Version:** 1.0 (2026-08)
**What this lab certifies:** you can build a finite element model you can defend, and know when to trust it; compute the stresses in a part and its life under static and fatigue loads; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.
**Shigley sections:** [Ch. 19, Finite-Element Analysis](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/620[data-uuid-c200e8902a4e40838387c8476957a02d]!/4); Ch. 3 [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) (stress concentration) as it appears in your model
**Duration:** 50 min (computer lab) &nbsp;|&nbsp; **Format:** teardown teams at workstations
**Deliverable:** a link on Canvas to your team's committed work (the convergence checkpoint log and first FEA-vs-hand-calc comparison), due Thu Nov 5, 5:00 pm → feeds **P3 (due Fri Nov 13, 5 pm)** and the P4 reconciliation

> *Project lab 3 of 4 for the Deseret Industries (DI) teardown project. You arrive with the component scope your team posted at Lab 9 and a started computer-aided design (CAD) model; you leave with a running Ansys model whose mesh you can defend. The same Lab 5 discipline, now on hardware you own. Bring your component (the physical part) for BC reality-checks.*

---

## 1 · Materials & Safety

### Per-team materials

| Item | Qty | Notes |
|---|---:|---|
| Ansys workstation + course network share | all | Same project directory as Labs 1-8; save there, not locally |
| Started CAD model from Lab 9 (+ the posted scope worksheet) | 1 | The scope worksheet is your model specification, have it out |
| Physical component + calipers | 1 | For BC reality-checks and any missing dimension |
| Checkpoint log (Section 6 tables) | 1 | Committed to your team repository before you leave |

### Safety

- Standard computer-lab session: no food/drink at workstations; parts on paper towels, sharp-edge awareness; nothing gets re-energized (nameplate data only).
- Save early and often to the network share. A model lost in this session costs you the weekend before P3.

---

## 2 · Learning Objectives

By the end of this session you should be able to:

1. Turn your posted component idealization into a working **Ansys model**: cleaned/defeatured geometry, material assignment, load application, and boundary conditions that match the scope contract.
2. Run a **mesh-sanity and convergence checkpoint** on a model you built yourself, refine at least twice, tabulate the result quantity vs. element count, and state whether it is converging (Lab 5 habits, unsupervised hardware).
3. Distinguish a **real stress concentration** from a **singularity** at an idealized corner or point constraint, and say which one your hot-spot is.
4. Make the first quantitative **FEA vs. hand-calc comparison** for your component and log it. The seed of the P4 reconciliation.

---

## 3 · Background (read before the session)

In Labs 3-8 the geometry was handed to you and the answer was known. In this lab neither is true: the geometry is your idealization of a real part, the loads are your justified estimates, and nobody knows the answer, which is exactly why the *credibility habits* matter more, not less. A converged mesh on the wrong BCs is still wrong; an unconverged mesh on the right BCs is not evidence of anything.

Three predictable traps for teardown-component models:

- **Singularities at idealized features.** A perfectly sharp re-entrant corner or a point load produces stress that grows without bound as the mesh refines. That is a modeling artifact, not physics. If your convergence table diverges at a sharp corner, the fix is geometric (add the real fillet, or evaluate stress a small distance away), not "more mesh."
- **Over-faithful geometry.** Every rib, boss, and draft angle you kept from the CAD scan costs mesh, run time, and clarity. Model the *idealization your team posted*, not the part's portrait. You can always add one feature back later and see if it matters. That's a modeling experiment, and a good P4 paragraph.
- **BCs that don't match the hand calc.** Your Lab 9 hand calc assumed something (cantilever fixed at the boss; pin in double shear). If the FEA constrains something different, the comparison in Section 6 is meaningless. Match first; explore alternatives second.

The deliverable logic: P3 (due Fri Nov 13) needs your analysis plan and hand calcs *plus evidence the FEA model exists and is sane*; P4 needs the full reconciliation. The checkpoint numbers you record here are the first row of that story.

**Prerequisite reading:** your team's Lab 9 scope worksheet; Lab 5 handout (mesh-convergence procedure); Shigley Ch. 19, Finite-Element Analysis. (There is no separate FEA appendix; Ch. 19 is the finite-element chapter and the appendices are tables.)

**Related web tutorial:** [3D-Printed FEA Validation Mini-Project](../../fea-validation-project/), free, public step-by-step version of the same build-a-credible-model workflow.

---

## 4 · Your hot-spot prediction (individual: committed in the first five minutes)

Nothing is due before the session. Do these three **individually** in the opening minutes and commit them to your team repository as `project/lab-10-hotspot-<netid>.md` before the model runs. These are committed predictions, no revising after the model runs; Section 7 reconciles them.

**P-1.** On an image of your team's component (a photograph, or a screenshot of the CAD), **mark the location where you predict the maximum von Mises stress** will appear in the FEA, and state the driving feature (fillet, hole, section change, load point). Commit the marked image beside your prediction file.

**P-2.** Predict the converged FEA maximum stress relative to your team's Lab 9 hand-calc value: circle one, *FEA higher by >25% / within ±25% / lower by >25%*. And give a one-sentence physical reason (e.g., "hand calc used Kt at the fillet but FEA geometry has no fillet, so FEA should read lower… unless it's singular").

**P-3.** Name the **one modeling choice** in your team's plan (a BC, a defeatured rib, a load distribution) that you personally think is most likely to be challenged in the P4 reconciliation, and why. Two sentences.

---

## 5 · Procedure (50 min of project work)

**What "done" means at :30, said plainly.** Eighteen minutes is enough to build a clean model from a prepared Lab 9 idealization, and it is not enough to repair CAD that was never started, invent a load case, and complete a three-run convergence study. The checkpoint is graded on the *evidence trail*, not on reaching convergence: a committed table reading "still moving, plan: local sizing 0.3 mm at the fillet" is a full pass, and an empty table is not. If you arrive without the Lab 9 CAD, tell a teaching assistant (TA) in the first two minutes and take the fast path (a primitive block or beam in the right dimensions, correct load and BCs) rather than spending the session modeling.

### Model build (0-18 min)

1. Open your team's Lab 9 scope worksheet (committed in your team repository) beside Ansys. It is the specification you are building to. (Hot-spot predictions are committed in the first five minutes, so nothing is collected.)
2. Import/finish the idealized geometry. **Defeature deliberately:** remove what the idealization says to remove; keep the feature your failure-mode hypothesis rides on. That fillet stays and gets a real radius, and no sharp-corner stand-in is acceptable at the critical section. If you cannot measure the radius (calipers cannot read a small internal concave radius, and a radius gauge can), model it as a stated estimate with a range and take the small end as the conservative case. Say in the log that it is estimated.
3. Assign material (course library value closest to your evidence; log **E, ν and S_y**). A 3D isotropic elastic model needs Poisson's ratio as well as the modulus, and if you switch gravity or inertia on it needs density too. Then apply the load case and BCs **exactly as your team wrote them down at Lab 9**, same magnitude, same supports, and:

    - **Do not apply a load or a support to a point or a single edge.** Both are singular by construction: the stress there rises with every refinement and never settles, and the region it spoils can swallow your critical feature. Load and restrain the faces the real part is loaded and held on. If the real contact is genuinely small, model a small face rather than a point.
    - A remote force with rigid behavior stiffens the face it attaches to. If you use one, say so in the log and know that the stiffening is yours, not the part's.

    Hold the physical part against the screen and ask: is this how it's actually held? If reality forces a change, log it as a scope deviation in the setup table and say so in the commit message.
4. First solve on the default mesh. Sanity sweep before believing anything: deformed shape animates the way the physical part would flex; reaction forces balance the applied load; displacement magnitude is plausible (a hand-loaded plastic bracket deflects millimeters, not nanometers or meters).

### Mesh-sanity / convergence checkpoint (18-30 min): the gate

5. Pick the **checkpoint quantity**: max von Mises stress at your predicted critical feature (or tip deflection if your hand calc was deflection-based). Record the default-mesh value and element count in the Section 6 table.
6. **Refine at least twice** (global size reduction and/or local sizing at the critical feature). Tabulate value vs. element count; compute the % change between the last two runs.
7. Classify the trend, Lab 5 style: **converging** (last change ≤ ~5%), **still moving** (refine again or add local sizing), or **diverging at a sharp feature** (singularity, fix the geometry or move the probe; "more mesh" is the wrong answer). Write the classification and your one-sentence justification in the log.
8. **Commit the checkpoint**: the table, the trend call, and where the hot-spot sits vs. your P-1 prediction, into your team repository. Then say the trend call out loud to a TA as they come past, which is a conversation rather than a queue. *Teams that don't reach the checkpoint by :30 get the TA anyway. A committed "still moving, plan: local sizing at fillet" is an acceptable outcome; an empty table is not.*

### Log the comparison (30-35 min)

9. Enter the first **FEA vs. hand-calc comparison** in the log. Before you compute anything, check that the two sides are the same quantity:

    - Same **component of stress or displacement** (a nominal beam stress, a Kt-corrected surface stress, an averaged nodal stress and a nodal maximum are four different numbers, not four estimates of one number).
    - Same **location**, a named section or point, not "the critical region".
    - Same **units**.
    - If your hand calc applied a Kt and your FEA resolves the feature with a real radius, the FEA value already contains the concentration. Do not apply Kt twice.

    Then compute

    $$\Delta_\% = 100 \times \frac{Q_{FEA} - Q_{hand}}{|Q_{hand}|}$$

    A **positive** Δ means the FEA magnitude is higher. If Q_hand is zero or near zero the percentage is undefined or meaningless: report the absolute difference with its units and say that is what you did. Name one candidate cause if |Δ| is more than about 25% (BC mismatch, Kt handled in both places or neither, load distribution, singularity, unit error). Pick the front-runner; do not resolve it in this session.
10. Log the same row in your team's checkpoint file: component, checkpoint quantity, converged? (Y/N/singular), Δ%. At about :31 the instructor asks around the room; say your Δ% and your front-runner cause aloud. (Full discussion waits for Lab 14. This is a snapshot.)
### Keep building toward P3 (35-50 min)

11. Use the rest of the session on the model: a fourth convergence run, local sizing at the critical feature, or the geometry fix your trend call asks for. Commit what you have before you leave.

---

## 6 · Data Tables

### Model setup log

| Field | Entry |
|---|---|
| Geometry deviations from the posted scope (defeatured items) | |
| Material used (name, E, ν, S_y; and density if gravity or inertia is on) | |
| Load applied (magnitude, distribution) / matches Lab 9? | / ☐ Y ☐ N (deviation logged) |
| BCs applied / matches Lab 9? | / ☐ Y ☐ N (deviation logged) |
| Sanity sweep: deformed shape ☐ &nbsp; reactions balance ☐ &nbsp; displacement plausible ☐ | |

### Convergence checkpoint (committed before you leave)

| Run | Elements | Checkpoint quantity (units) | % change vs. previous |
|---:|---:|---:|---:|
| 1 (default) | | | n/a |
| 2 | | | |
| 3 | | | |
| 4 (if needed) | | | |

Trend call: ☐ converging &nbsp; ☐ still moving (plan: ____________ ) &nbsp; ☐ singular at ____________ (fix: ____________ )
Hot-spot location vs. team's P-1 predictions: ______________________ &nbsp;&nbsp; **Committed at:** ______

### First reconciliation row

| Hand calc (Lab 9) | Best FEA value | % difference | Front-runner cause (if > ~25%) |
|---:|---:|---:|---|
| | | | |

---

## 7 · Analysis (finish as a team before you submit the link; feeds P3 directly)

**A-1.** *(Reconciliation, individual.)* Was your P-1 hot-spot prediction right? If the FEA maximum appeared somewhere else, state what feature you under-weighted. Was your P-2 bracket (higher/within/lower ±25%) correct. And does your one-sentence reason survive contact with the result?

**A-2.** *(Team.)* If your trend call was "singular": what geometry fix will you make before P3, and how will you show the fixed model converges? If "converging": state the mesh (element count + local sizing) you will freeze for the P4 production runs, and why it's enough.

**A-3.** *(Team.)* Write the one-paragraph "model description" for P3: idealized geometry (what was removed and why), material values used, load and BCs (traceable to the posted scope), and the convergence evidence. This paragraph should let a stranger rebuild your model.

---

## 8 · Deliverables

**On Canvas (required):** the Lab 10 submission asks for one thing, a link to your team's committed work (10 points), due Thu Nov 5 at 5:00 pm. It ends with a feedback box about the lab, which is optional and not graded.

**What the link should show:** each student's hot-spot prediction P-1 to P-3 and A-1, and the team's model setup log, convergence checkpoint, first reconciliation row, and A-2 and A-3.

**Where to commit it:** your team repository, in the `project/` folder beside [`p3-analysis.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/project/p3-analysis.md). Keep the archived Ansys project on the network share.

---

## 9 · Wrap-up / Debrief Prompts (instructor-led, at the :31 snapshot)

**This is a two-minute snapshot, from :31 to :33, taken by asking around the room.** It is not the debrief; that is Lab 14, with finished numbers. Pick **one** prompt and take it in a single pass. Three three-minute prompts is nine minutes and there are two.

- Around the room: how many first-try models landed within 25% of the hand calc? Is that good, and compared to what?
- Who found a singularity in this session? What made you *suspect* it before the table proved it?
- Which is doing more work in your model right now: the mesh or the BCs? (Callback to Lab 5 and the bracket lab.)

---

