# Lab 10: Finite Element Analysis Studio (Project Lab 3)

**Lab:** 10 of 14 (Th Nov 5)  
**Duration:** 50 min (computer lab)  
**Format:** teardown teams at workstations  
**What this lab certifies:** you can build a finite element model you can defend, and know when to trust it; compute the stresses in a part and its life under static and fatigue loads; and work a problem with the structured method this course grades. It also builds the ability to take the analysis to a real product and write it up.  
**Shigley:** [Ch. 19, Finite-Element Analysis](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/620[data-uuid-c200e8902a4e40838387c8476957a02d]!/4); Ch. 3 [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) (stress concentration) as it appears in your model  
**Deliverable:** convergence checkpoint log + first FEA-vs-hand-calc comparison → feeds **P3 (due Fri Nov 13, 5 pm)** and the P4 reconciliation

> *Project lab 3 of 4 for the Deseret Industries (DI) teardown project. You arrive with the component scope your team posted at Lab 9 and a started computer-aided design (CAD) model; you leave with a running Ansys model whose mesh you can defend. The same Lab 5 discipline, now on hardware you own. Bring your component (the physical part) for BC reality-checks.*

Read this page before your section meets. Nothing is due before the session.


## Materials & Safety

### Per-team materials

| Item | Qty | Notes |
|---|---:|---|
| Ansys workstation + course network share | all | Same project directory as Labs 1-8; save there, not locally |
| Started CAD model from Lab 9 (+ the posted scope worksheet) | 1 | The scope worksheet is your model specification, have it out |
| Physical component + calipers | 1 | For BC reality-checks and any missing dimension |
| Checkpoint log (Section 6 tables) | 1 | Committed to the repository before you leave |

### Safety

- Standard computer-lab session: no food/drink at workstations; parts on paper towels, sharp-edge awareness; nothing gets re-energized (nameplate data only).
- Save early and often to the network share. A model lost in this session costs you the weekend before P3.

---

## Learning Objectives

By the end of this session you should be able to:

1. Turn your posted component idealization into a working **Ansys model**: cleaned/defeatured geometry, material assignment, load application, and boundary conditions that match the scope contract.
2. Run a **mesh-sanity and convergence checkpoint** on a model you built yourself, refine at least twice, tabulate the result quantity vs. element count, and state whether it is converging (Lab 5 habits, unsupervised hardware).
3. Distinguish a **real stress concentration** from a **singularity** at an idealized corner or point constraint, and say which one your hot-spot is.
4. Make the first quantitative **FEA vs. hand-calc comparison** for your component and log it. The seed of the P4 reconciliation.

---

## Background

_Read before the session._

In Labs 3-8 the geometry was handed to you and the answer was known. In this lab neither is true: the geometry is your idealization of a real part, the loads are your justified estimates, and nobody knows the answer, which is exactly why the *credibility habits* matter more, not less. A converged mesh on the wrong BCs is still wrong; an unconverged mesh on the right BCs is not evidence of anything.

Three predictable traps for teardown-component models:

- **Singularities at idealized features.** A perfectly sharp re-entrant corner or a point load produces stress that grows without bound as the mesh refines. That is a modeling artifact, not physics. If your convergence table diverges at a sharp corner, the fix is geometric (add the real fillet, or evaluate stress a small distance away), not "more mesh."
- **Over-faithful geometry.** Every rib, boss, and draft angle you kept from the CAD scan costs mesh, run time, and clarity. Model the *idealization your team posted*, not the part's portrait. You can always add one feature back later and see if it matters. That's a modeling experiment, and a good P4 paragraph.
- **BCs that don't match the hand calc.** Your Lab 9 hand calc assumed something (cantilever fixed at the boss; pin in double shear). If the FEA constrains something different, the comparison in Section 6 is meaningless. Match first; explore alternatives second.

The deliverable logic: P3 (due Fri Nov 13) needs your analysis plan and hand calcs *plus evidence the FEA model exists and is sane*; P4 needs the full reconciliation. The checkpoint numbers you record here are the first row of that story.

**Prerequisite reading:** your team's Lab 9 scope worksheet; Lab 5 handout (mesh-convergence procedure); Shigley Ch. 19, Finite-Element Analysis. (There is no separate FEA appendix; Ch. 19 is the finite-element chapter and the appendices are tables.)

**Related web tutorial:** [3D-Printed FEA Validation Mini-Project](/fea-validation-project/), free, public step-by-step version of the same build-a-credible-model workflow.

---

## Your hot-spot prediction

_Individual: committed in the first five minutes._

Nothing is due before the session. Do these three **individually** in the opening minutes and commit them to `labs/lab-10/hotspot-<netid>.md` in your own repository before the model runs. These are committed predictions, no revising after the model runs; Section 7 reconciles them.

**P-1.** On an image of your team's component (a photograph, or a screenshot of the CAD), **mark the location where you predict the maximum von Mises stress** will appear in the FEA, and state the driving feature (fillet, hole, section change, load point). Commit the marked image beside your prediction file.

**P-2.** Predict the converged FEA maximum stress relative to your team's Lab 9 hand-calc value: circle one, *FEA higher by >25% / within ±25% / lower by >25%*. And give a one-sentence physical reason (e.g., "hand calc used Kt at the fillet but FEA geometry has no fillet, so FEA should read lower… unless it's singular").

**P-3.** Name the **one modeling choice** in your team's plan (a BC, a defeatured rib, a load distribution) that you personally think is most likely to be challenged in the P4 reconciliation, and why. Two sentences.

---

## Steps in this lab

1. [.](01-model-build.md){step}
2. [.](02-mesh-sanity-convergence-checkpoint-18-30-min-the-gate.md){step}
3. [.](03-log-the-comparison.md){step}
4. [.](04-keep-building.md){step}
5. [.](05-record-your-data.md){step}
6. [.](06-what-to-hand-in.md){step}

