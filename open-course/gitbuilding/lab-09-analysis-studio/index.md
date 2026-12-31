# Lab 9: Analysis Studio (Project Lab 2)

**Lab:** 9 of 14 (Th Oct 29)  
**Duration:** 50 min (computer lab)  
**Format:** teardown teams at adjacent workstations; teams pre-paired for the critique  
**What this lab certifies:** you can draw the free body and the shear-moment diagrams of a real part; compute the stresses in a part and its life under static and fatigue loads; choose a static failure theory and defend the safety factor it gives; work a problem with the structured method this course grades; take the analysis to a real product and write it up; and build a finite element model you can defend, and know when to trust it.  
**Shigley:** [Ch. 3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/120[data-uuid-14a05948c766434991e806e48c21f5e5]!/4) (stress, combined loading, Kt), Ch. 5 (static failure), Ch. 6 (fatigue, incl. [§6-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/262[data-uuid-416f3b4bb7894e4e93d598368f83a8ad]!/4) combined loading), whichever apply to your component  
**Deliverable:** idealization worksheet with the scope check answered, posted to your team repository → feeds **P3, component analysis plan + hand calcs (due Fri Nov 13, 5 pm)**

> *Project lab 2 of 4 for the Deseret Industries (DI) teardown project. The gate for this session: **no team leaves without a posted component scope**. The analysis your P3/P4 grade rides on. Bring your candidate components (the physical parts, from the team bin) and calipers if you have them.*

Read this page before your section meets. Nothing is due before the session.


## Materials & Safety

### Per-team materials

| Item | Qty | Notes |
|---|---:|---|
| Candidate components (physical parts from the team bin) | 2-3 | Bring only candidates, not the whole bin |
| Digital calipers | 1 | Team-owned or checked out from the teaching assistant (TA) cart (return at :50) |
| Idealization worksheet | 1 | This handout's Section 6 tables |
| Ansys + SolidWorks workstation logins | all | Same accounts as Labs 1-8 |
| Shigley (tables A-15, 6-1/6-2) | 1 | Text or course formula packet |

### Safety

- Disassembled parts have sharp edges and residual grease, handle deliberately, keep parts on paper towels, not on keyboards.
- **No re-energizing, ever**, measuring a motor component does not mean powering it. Nameplate data only.
- Standard computer-lab rules: no food/drink at workstations; save Ansys and computer-aided design (CAD) work to your course network directory, not the local drive.

---

## Learning Objectives

By the end of this session you should be able to:

1. Select **one load-bearing component** from your teardown that is worth analyzing: it carries a definable load, its geometry can be idealized (beam, shaft, bracket, lever, column, pin), and its failure would matter.
2. **Idealize** real hardware into an analyzable model: simplified geometry, an explicit load case with a defensible magnitude, and stated boundary conditions, writing down every assumption you make.
3. Execute first-pass **hand calculations**: critical section, stress state (with Kt/Kf where a feature demands it), and a failure-mode hypothesis using the static and fatigue toolkit through combined-loading fatigue (L1-L23).
4. Give and take a structured **peer critique** of an idealization, loads and boundary conditions especially. And revise before committing.
5. Start the CAD and finite element analysis (FEA) model of the idealized (not the as-scanned) geometry, ready for the Lab 10 FEA studio.

---

## Background

_Read before the session._

The project analyzes **one idealized component, not the whole product**. Real consumer products hide their loads (who knows the torque a blender lid sees?) and defeat closed-form checks; a well-chosen single component. A bracket, lever, shaft, handle, or pin, admits both a hand calculation and an FEA model, and the comparison between them is the heart of P4.

A good component choice satisfies four tests:

1. **Definable load case**. You can bound the force or torque it sees from physics (measured weights, motor stall specs on the nameplate, spring rates you can measure, or a human-effort bound from the table below) rather than pure guesswork.
2. **Idealizable geometry**. It maps onto something you can hand-calc: prismatic-ish beam, stepped shaft, plate with holes, short column, pin in shear. Ribs, drafts, and fillets can be simplified *and you can say why that's acceptable*.
3. **Interesting stress state**, at least one of: combined loading, a stress concentration, a fatigue-relevant duty cycle. A component that only sees mild uniform tension will bore you for six weeks.
4. **Measurable**, calipers reach the critical dimensions.

### Human-effort figures, and how to use them

You will often need a human force, and you cannot measure the population you are designing for. So the course supplies these **stated classroom values**, not published percentiles:

| Effort | Classroom value | What it is for |
|---|---:|---|
| One-hand power grip, sustained | 150 N | An upper bound on a squeeze a product is designed to be held with |
| One-finger push on a button or lever | 10 to 50 N | Sizing a small actuating member |
| Wrist torque, one hand on a handle | 10 N·m | A bound on twisting a hand-held product |
| Body weight leaned on a component | 700 N | A misuse case (someone stands or sits on it) |

Three things to be honest about when you use them:

- **They are teaching bounds, not data.** Real grip and torque capability vary enormously with hand size, posture, grip span, direction, whether the effort is a brief maximum or sustained, and with the person. Published human-factors data give distributions and percentiles, and a real product specification would name the percentile it designs to.
- **So say where the number came from.** "Grip force 150 N, the ME EN 372 stated classroom bound for a sustained one-hand power grip" is an acceptable and auditable input. "Grip force 150 N" on its own is not, because a reader cannot tell whether you measured it, looked it up, or guessed.
- **Prefer a measurement or a nameplate when one exists.** A weighed product, a motor nameplate, a measured spring rate and a measured drop height all beat any figure in this table, because they are about *your* product.

The wrist-torque figure is the one most often misused. It is a bound on what one hand can twist a hand-held object with, at a comfortable grip, and it is not a universal limit on human torque: two hands on a long lever produce far more, and a torque wrench produces whatever it is set to.

The failure-mode hypothesis matters as much as the numbers: is the governing mode static yield (distortion energy), brittle fracture, or fatigue at a notch? By now you have the full static toolkit plus fatigue through combined-loading fatigue (L20-L23), so make the hypothesis with the theory that fits your material and duty cycle. And let it tell you *which* calculation to run.

### The inputs a first factor of safety needs

A stress is arithmetic on your load and your geometry, and you can get one from measurements alone. A **factor of safety needs a strength**, and a strength has to come from somewhere. Before the critique, your worksheet must carry each of these, in this order of preference:

| Input | 1. Measure it | 2. Take it from a named source | 3. Course default |
|---|---|---|---|
| Critical dimensions | Calipers, on a dimensioned sketch | Nameplate or a drawing | none: measure it |
| Load magnitude | Weigh, or measure a spring rate | Motor or product nameplate | The human-effort table above, cited as such |
| Material identity | Magnet, density, a file, a stamped resin code | Product literature | Stated best guess, ★-flagged |
| Yield or ultimate strength | Not measurable here | Shigley Table A-20 to A-24 for a named alloy; a resin datasheet for a named polymer | If the material is a guess, take the **lowest** plausible strength in the family and say you did |
| Fatigue properties (only if your hypothesis is fatigue) | Not measurable here | Shigley Ch. 6 estimate from S_ut, with the Marin factors you can justify | If you cannot justify a duty cycle, your hypothesis is not fatigue. Say so and do the static check |

Every entry that came from column 2 or 3 gets a **★** and a one-line source. An unsourced strength is the single commonest reason a worksheet fails the scope check, because a factor of safety computed from an invented strength looks exactly like one computed from a real one.

**Why the pair critique:** loads and boundary conditions, not algebra, are where analyses go wrong, and scope mistakes are cheapest to fix *now*, before you have built a model on them. Ten structured minutes of another team poking at your assumptions catches over-optimistic load estimates and impossible BCs while they still cost nothing.

**Prerequisite reading:** Shigley [Ch. 5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/204[data-uuid-7394f3027cab4fec84ec887bfdff6d2e]!/4) summary, [§6-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4), [§6-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/262[data-uuid-416f3b4bb7894e4e93d598368f83a8ad]!/4); your team's P2 package (element inventory, load-path free-body diagrams); L24's analysis-studio prep notes.

**Related web tutorial:** [3D-Printed FEA Validation Mini-Project](/fea-validation-project/), free, public step-by-step version of the hand-calc-vs-FEA validation workflow this studio scopes.

---

## Your nomination

_Individual: committed in the first eight minutes, before the huddle._

Nothing is due before the session. Do these three **individually** in the opening minutes and commit them to `labs/lab-09/nomination-<netid>.md` in your own repository before the team huddle starts. Team scope discussion starts *from* these nominations. Do not coordinate them; three near-identical nominations tell the team something, and so do three different ones.

**P-1.** Nominate **one component** from your team's product for the project analysis. State: component name, material (best guess + evidence), and how it scores on the four tests in Section 3 (one line each).

**P-2.** **Sketch your nominated component's load case**: a free-body diagram (FBD) of the component alone, where load enters, magnitude estimate **with the physical reasoning** (not "assume 100 N"), reactions/supports, and the loading type at the likely critical section (axial / bending / torsion / shear / combined). A photograph of a whiteboard sketch, committed beside your nomination, is fine.

**P-3.** State a failure-mode hypothesis for your nominee: which failure theory or fatigue criterion governs, and the one geometric feature (fillet, hole, thread, shoulder) you'd watch. Two sentences.

---

## Steps in this lab

1. [.](01-scope-huddle-pick-the-component.md){step}
2. [.](02-first-pass-hand-calc.md){step}
3. [.](03-pair-critique-10-minutes-structured.md){step}
4. [.](04-post-your-scope-the-gate.md){step}
5. [.](05-class-reveal-exit-question.md){step}
6. [.](06-record-your-data.md){step}
7. [.](07-what-to-hand-in.md){step}

