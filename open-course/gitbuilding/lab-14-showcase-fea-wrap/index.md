# Lab 14: Showcase Part 2 & Finite Element Analysis Validation Wrap (Project Lab 4)

**Lab:** 14 of 14 (Th Dec 10, final course meeting)  
**Duration:** 50 min (computer lab, projector)  
**Format:** teardown teams; whole-section screening + debrief  
**What this lab certifies:** you can build a finite element model you can defend, and know when to trust it; work a problem with the structured method this course grades; take the analysis to a real product and write it up; compute the stresses in a part and its life under static and fatigue loads; and choose a static failure theory and defend the safety factor it gives.  
**Shigley:** :  
**Deliverable:** finalized FEA-vs-hand-calc reconciliation + findings row → **P4, final analysis package (due Fri Dec 11, 5 pm)**

> *Project lab 4 of 4, and the last meeting of ME EN 372. Showcase part 1 (live lightning talks, products in hand) happened at L35 on Mon Nov 23. This session (Th Dec 10) is part 2: your pre-recorded showcase videos (P4a, submitted Wed Dec 9) on the big screen, your reconciliation numbers finalized, and one question for the whole class, where did FEA and hand calcs disagree, and why?*

Read this page before your section meets. Nothing is due before the session.


## Materials & Safety

### Per-team materials

| Item | Qty | Notes |
|---|---:|---|
| P4 reconciliation draft (editable, on the network share) | 1 | Edits made here go straight into the Fri Dec 11 submission |
| Lab 10 checkpoint log + Lab 9 scope worksheet | 1 | Your evidence trail |
| Workstation with Ansys + the frozen production model | 1 | For last spot-checks only, no new modeling campaigns in this session |
| Findings row (Section 6) | 1 per team | Filled in on your P4 reconciliation draft by :35 |
| Screening ballot | 1/student | Two questions on the Canvas lab writeup submission, answered during the screening |
| Exit/course-close question | 1/student | On the Canvas lab writeup submission |

### Safety

- Standard computer-lab session; products stay in their bins (bring nothing sharp, the hardware's work is done).
- Course wrap logistics, not safety, is the hazard: **P4 is due Fri Dec 11 at 5 pm**, save every edit to the network share and push to GitHub before you leave.

---

## Learning Objectives

By the end of this session you should be able to:

1. State, with numbers, how your component's **hand calculation and converged FEA compare**, and defend a ranked explanation for the difference (BC idealization, Kt handling, load-path simplification, material uncertainty, geometry defeaturing).
2. Decide, and justify, **which number you would stake a design decision on**, recognizing that "the FEA, because it's the computer" is not a justification.
3. Read a **class-wide pattern** from ten-plus independent reconciliations: are the disagreements random scatter, or does one cause (usually boundary conditions) dominate, and what does that imply about where analysis effort belongs?
4. Communicate a semester of teardown-to-analysis work in a tight recorded format, and critique how well a video makes a technical result land.
5. Name the habits from this course you will carry into capstone and practice, the course-close reflection.

---

## Background

_Read before the session._

Fifteen weeks ago your product was on a thrift-store shelf. Since then your team selected it against a criteria sheet, tore it down on your own time, presented it at the bazaar, chose one load-bearing component, got the idealization signed, hand-calculated its stresses, and built a converged FEA model. P4, due **Fri Dec 11 at 5 pm**, asks for the last intellectual step: the **reconciliation**. Not "which number is right," but *why a careful hand calculation and a careful FEA of the same part disagree*, and what that teaches you about both.

Recall the vocabulary from the FEA-validation bracket lab and L39: **verification** asks "did I solve the equations right?" (convergence, sanity checks); **validation** asks "does the model represent reality?" (boundary conditions, loads, material, against a measurement). A hand calc and an FEA are *two different idealizations of the same reality*, and when they disagree the difference is a map of which assumptions diverged.

**Be honest about what this session is.** Comparing a hand calc against an FEA is cross-model reconciliation. It is a strong form of verification and it is genuinely worth doing, but it is not validation, because nobody in this room measured the part. Two models can agree beautifully and both be wrong about the same thing, which happens whenever they inherit the same bad assumption about how the component is held. Validation would need a load test on your actual component. That is the honest limit of what P4 can claim, and saying so in the writeup is a strength, not a hedge.

**Reporting the difference.** Everyone uses the same definition, so the rows can be compared across teams:

$$\Delta_\% = 100 \times \frac{Q_{FEA} - Q_{hand}}{|Q_{hand}|}$$

A **positive** Δ means the FEA magnitude is higher. Use the same quantity, the same location and the same units on both sides. If your hand value is zero or near zero, the percentage is undefined or meaningless: report the absolute difference and its units instead, and say that is what you did.

**Three conversation bands, and what they are not.** A gap under about 5% is small enough that arguing about it is usually not worth the afternoon; a gap of roughly 5 to 25% is ordinary between two careful idealizations; a gap over about 50% almost always means the two models are answering different questions (different boundary conditions, a Kt applied in one and resolved by the mesh in the other, a load path one of them ignores). Those are triage bands for deciding what to talk about first. They are **not** an error estimate. A 3% agreement does not tell you your discretization error is 3%, because agreement between two models is not a measurement of either one's error, and two models built on the same wrong assumption will agree closely and confidently. Your convergence study from Lab 10, not this table, is what bounds your discretization error.

Hearing a dozen findings rows in a row is the payoff of a standardized process applied to 10 to 12 *different* components per section: if most teams' FEA reads higher than their hand calc, or most top-ranked causes are BCs, that is a class-scale lesson no single project could teach.

**Video screening logistics.** Every team's P4a video (3-5 min) was submitted Wed Dec 9 with a **highlight timestamp**. We screen the highlight segments in class; the full videos are posted on Canvas and the course GitHub for everyone to watch asynchronously (they are worth it, and peer-award voting stays open until Friday noon).

The screening block is **22 minutes**, from :03 to :25, and the highlight length is set by arithmetic rather than by habit. Each team's slot is a **90-second highlight plus a 15-second stand-and-state**, with a **5-second transition** between teams:

> 12 teams × (90 s + 15 s) + 12 × 5 s = 12 × 105 s + 60 s = 1 320 s = **22:00 exactly**

A two-minute highlight does not fit: 120 s With the 15-second statement that is 135 s per team, and 12 × 135 s = **27 minutes** in a 22-minute block. It does not fit, and the way it fails in the room is that the last two teams get cut and the course close gets skipped.

Your section may not have 12 teams, so the cap moves with the roster:

| Teams in your section | Highlight cap | Check: N × (cap + 15 s) + N × 5 s |
|---:|---:|---|
| 10 | 110 s | 10 × 130 = 1 300 s (21:40) |
| 11 | 100 s | 11 × 120 = 1 320 s (22:00) |
| 12 | 90 s | 12 × 110 = 1 320 s (22:00) |
| 13 | 80 s | 13 × 100 = 1 300 s (21:40) |
| 14 | 74 s | 14 × 94 = 1 316 s (21:56) |

In general, for N teams in a 1 320-second block: **highlight cap = 1 320/N − 20 seconds**. Your section's number is announced on Canvas the Monday before, and the segment is cut to that length in advance. A timer runs in the room and cuts at the cap even mid-sentence, so cut your own segment rather than letting the timer choose for you.

**Prerequisite reading:** your team's near-final P4 draft (bring the reconciliation section, even if rough); the Lab 10 checkpoint log; the FEA-validation bracket lab's Section 7 (the diagnosis discipline applies verbatim).

**Related web tutorial:** [Independent Learning Portfolio](/learning-portfolio/), a free, public wrap-up reflection activity if you want a structured way to consolidate what this semester taught you.

---

## Your stance

_Individual: committed in the first five minutes, before the team finalizes._

Nothing is due before the session. Do these three **individually** in the opening minutes and commit them to `labs/lab-14/stance-<netid>.md` in your own repository *before* your team finalizes the reconciliation. This is your committed personal stance, Section 7 reconciles it against the team's final position.

**P-1.** Write down your component's two headline numbers as they currently stand: hand-calc stress (or deflection) at the critical section, and converged FEA value. Compute the % difference.

**P-2.** **Your personal ranking** of the top two causes of that difference, from: (a) BC idealization mismatch, (b) Kt/Kf handled differently in the two models, (c) load magnitude/distribution differences, (d) geometry defeaturing, (e) material-property uncertainty, (f) residual mesh/discretization error. One sentence of evidence for your No. 1.

**P-3.** **Commit: which number would you stake a design decision on**, hand calc, FEA, or neither-without-a-test, and one sentence why. (There is a defensible case for each; "the FEA because it's more detailed" is not one.)

---

## Steps in this lab

1. [.](01-opening.md){step}
2. [.](02-showcase-part-2-highlight-screening.md){step}
3. [.](03-reconciliation-finalize.md){step}
4. [.](04-findings-one-row-per-team.md){step}
5. [.](05-course-close-individual-exit.md){step}
6. [.](06-record-your-data.md){step}
7. [.](07-what-to-hand-in.md){step}

