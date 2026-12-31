# Lab Sheet: Design-Build-Test Mini Competition: Scaffolded Prediction-Build-Test-Explain Challenge

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** DBT-01 &nbsp;|&nbsp; **Version:** 1.0 (2026-07)
**What this lab certifies:** you can draw the free body and the shear-moment diagrams of a real part; choose a static failure theory and defend the safety factor it gives; build a finite element model you can defend, and know when to trust it; work a problem with the structured method this course grades; and take the analysis to a real product and write it up.
**Shigley sections:** [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4) to [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4) (bending); [§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4) to [§5-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/220[data-uuid-9d503cb763314b82989f68b3fc9b0e5c]!/4) (static failure theories); [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4) (buckling, if struts are used)
**Duration:** 2 × 50 min (Session 1: design + predictions; Session 2: test day) plus at-home fabrication &nbsp;|&nbsp; **Group size:** 3-4 students
**Per-group materials cost:** ≈ \$3, \$6 consumables; class-level fixtures ≈ \$150, \$300 one-time

> *Full handout for Activity 9.1 in `./hands-on-activities.md`. Built around a **standardized design envelope and material batch** for every team, **individual pre-test checkpoints**, a **required FEA mesh/boundary check**, a **signed failure prediction**, and a **post-test percent-error diagnosis**. See `./hands-on-activities-edison-round3-wow-factor.md`. For the semester-long version, see [`design-build-test-competition-lab.md`](design-build-test-competition-lab.md).*

A public web version of this activity lives at <../design-build-test/>.

---

## 1 · Learning Objectives

By the end of this two-session competition you should be able to:

1. Translate a physical structure you designed into a free-body diagram and load path, and identify its critical section.
2. Predict, in writing, before testing. The failure load, failure location, and failure mode (yield/fracture/buckling/joint) of your own structure using hand calculations.
3. Support the hand prediction with an FEA model that includes a documented mesh-refinement and boundary-condition check.
4. After testing, compute percent errors for both hand analysis and FEA, and produce a **ranked explanation** of the discrepancy (material variability, workmanship, joint behavior, boundary conditions, model idealization).
5. Explain why fabrication variability means a single test cannot fully separate model error from build error. And what replication would fix.

---

## 2 · Background (read **before** Session 1)

Every team builds a cantilever bracket from the **same standardized kit**, identical balsa/cardstock batch, identical glue, identical attachment pattern, identical load point, inside a fixed design envelope. Standardization is deliberate: when every team's structure attaches and loads the same way, differences in measured strength trace to *design choices* rather than to who bought stiffer balsa, and the class leaderboard becomes an honest comparison.

The competition metric is **prediction quality first, strength-to-weight second**: the top award goes to the team whose signed failure-load prediction lands closest to the measured value (with a defensible failure-mode call), not to the strongest bracket. A structure that fails at 3× your prediction is a *worse* engineering outcome than one that fails within 10% of it, machine design is the business of knowing, in advance, when things break.

Loads are applied at three parallel loading stations (screw-clamp frame with hanging bucket or force gauge), ~2-3 minutes per team, with a live projected leaderboard of predicted vs. measured failure load.

![Standardized bracket load-test setup](figures/bracket-load-test-setup.svg)

![The accountability cycle used in this lab](figures/predict-test-diagnose-cycle.svg)

**Prerequisite reading:** Shigley [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4) to [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4), [§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4) to [§5-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/220[data-uuid-9d503cb763314b82989f68b3fc9b0e5c]!/4); buckling review ([§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4)) if your design uses slender compression members.

---

## 3 · Pre-test checkpoints (individual + team; due before your specimen is accepted for testing)

Checkpoints C-1 and C-4 are **individual**. Every team member submits their own. C-2 and C-3 are one per team. **No specimen is tested until all checkpoints are turned in.** C-4 is sealed: it cannot be revised after submission.

**C-1.** *(Individual.)* Draw the FBD and load path of **your team's** bracket as designed. Mark the section you believe is critical and name the expected failure mode (tension fracture, crushing, glue-joint peel, strut buckling, …) with a one-sentence justification.

**C-2.** *(Team.)* Hand calculation: predicted stiffness (load per unit tip deflection) and predicted failure load P_fail,hand at the marked critical section. Show the failure criterion you used and why it applies to this material/mode.

**C-3.** *(Team.)* FEA check: a screenshot set showing (a) your mesh at two refinement levels with the peak-stress change between them, and (b) your boundary-condition choice at the attachment, with one sentence on how well it matches the real clamp.

**C-4.** *(Individual, sealed.)* Your personal signed prediction: failure load (N), failure location (mark on a sketch), and failure mode. Team members may disagree with each other. That disagreement is data for the debrief.

---

## 4 · Materials & Safety

### Per-team kit (distributed Session 1; identical for all teams)

| Item | Qty | Notes |
|---|---:|---|
| Balsa sticks, 1/8-in × 1/8-in × 12-in (single purchase batch) | 8 | Or cardstock sheets per instructor option. No outside material permitted. |
| Wood glue or tacky glue (shared bottles) | n/a | Same adhesive for all teams; joints must cure ≥ 12 h before test day. |
| Attachment plate template (printed) | 1 | Defines the mandatory clamp interface and load-point hook location. |
| Design envelope card | 1 | Max dimensions, max mass, mandatory load point. Structures outside the envelope are weighed but not scored. |

### Class-level equipment (test day)

| Item | Qty | Notes |
|---|---:|---|
| Screw-clamp loading frames with hanging bucket or ≤ 50 lb force gauge | 3 | ~\$50, \$100 each one-time; sand or water as ballast. |
| Kitchen scale (specimen mass) | 1-2 | For strength-to-weight scoring. |
| Polycarbonate shield | 3 | One per station, between specimen and spectators; balsa fragments fly at failure. |
| Projected leaderboard (spreadsheet) + phone on tripod for slow-motion replays | 1 | The reveal mechanism for the whole room. |

### Safety

- Only the station TA adds ballast or advances the screw; the shield stays between the specimen and spectators, because balsa failure launches fragments.
- Hot-glue variant (if used): glue guns burn fingers; keep them at a side table.

---

## 5 · Procedure

### Session 1 (50 min): design and predictions

1. (0-10 min) Instructor presents the envelope, interface, metric ("closest prediction wins"), and the checkpoint requirements.
2. (10-35 min) Teams sketch concepts, run quick hand numbers on 2-3 candidates, and freeze one design. Each member starts C-1 on the frozen design.
3. (35-50 min) Teams plan fabrication and divide C-2/C-3 work. Fabrication and remaining checkpoints are completed outside class; specimens cure overnight before test day.

### Session 2 (50 min): test day

4. (0-5 min) Checkpoints collected and verified; specimens weighed and inspected against the envelope. Individual C-4 predictions entered on the leaderboard, displayed *before* any test.
5. (5-30 min) **Testing at 3 parallel stations**, ~2-3 min per team: mount, load smoothly to failure, record P_fail,meas and failure location/mode; a phone captures each failure for slow-motion replay. ~24 teams clear in 20-25 min.
6. (30-40 min) Teams compute percent errors (hand and FEA vs. measured) and write their **ranked discrepancy explanation**, order the candidate causes (material batch variability, workmanship/joints, boundary condition at the clamp, model idealization, failure-criterion choice) and justify the top pick with physical evidence from the broken specimen.
7. (40-48 min) **Class-pooled reveal:** leaderboard sorted by |prediction error|; slow-motion replays of the most instructive failures (best-predicted, most-surprising); awards for (a) best prediction, (b) best strength-to-weight, (c) best failure diagnosis.
8. (48-50 min) Individual exit question (Section 8).

---

## 6 · Data Tables

### Pre-test (from checkpoints; no revision after C-4 is sealed)

| Quantity | Value | Units |
|---|---:|---|
| Specimen mass | | g |
| Predicted stiffness (C-2) | | N/mm |
| P_fail,hand (C-2) | | N |
| P_fail,FEA (C-3, converged mesh) | | N |
| Each member's sealed P_fail (C-4) | / / / | N |

### Test result

| Quantity | Value |
|---|---|
| P_fail,meas (N) | |
| Failure location (sketch/mark) | |
| Failure mode observed | |
| Strength-to-weight P_fail/m (N/g) | |

### Errors

| Comparison | % error |
|---|---:|
| Hand prediction vs. measured | |
| FEA vs. measured | |
| Best individual C-4 vs. measured | |

Ranked discrepancy causes (1 = most likely): ______________________________________________

---

## 7 · Analysis

**A-1.** *(Reconciliation.)* Did the structure fail where and how C-1 predicted? If the mode differed (e.g., a joint peeled before the member broke), what does that say about which part of the model was wrong. The stress analysis or the strength model?

**A-2.** Which was closer to the measurement, the hand calculation or the FEA? Given your C-3 boundary-condition note, is that ordering what you should have expected?

**A-3.** Within your team, the committed C-4 predictions probably disagreed. What information did the member with the best prediction weigh differently?

**A-4.** You got **one** test. Name the two confounded error sources a single test cannot separate, and state the minimum experiment (how many additional specimens, of what kind) that would separate them.

**A-5.** Looking at the leaderboard: were most teams' predictions high or low? Propose one physical explanation for the class-wide bias (joint efficiency, balsa strength scatter, clamp compliance, …) and one way next year's class could test it.

---

## 8 · Deliverables

Each **team** commits one worksheet file, [`scratch/design-build-test.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch) in one member's repository (tables, ranked discrepancy explanation, A-1 to A-5), with C-2 and C-3 beside it, and hands over the broken specimen (bagged and labeled).

Each **student** individually: C-1, the committed C-4, and the exit question below.

- **Exit question (last 2-3 minutes, alone, no discussion; typed under today's heading in [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) and committed before you leave):** *Your bracket failed at 40% above your prediction. In two sentences: why is this NOT simply good news, and which single checkpoint (C-1/C-2/C-3) would you redo first to find the modeling error?*

Due: **end of Session 2** (a short revised-analysis homework may follow at instructor's option).

---

## 9 · Wrap-up / Debrief Prompts (instructor-led)

- Leaderboard review: prediction-error distribution across ~24 teams, why does the class systematically over- or under-predict?
- Slow-motion replays: for 2-3 failures, freeze the first frame of failure and ask the room to call the mode before revealing the team's C-4.
- Why do we award "closest prediction" above "strongest bracket"? Connect to safety factors: a design that fails far above prediction carries hidden mass; one that fails below prediction carries hidden risk.
- Where does this loop exist in industry? (Test-correlation reports, flight-load certification, destructive lot testing.)

---

