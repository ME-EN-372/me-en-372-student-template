# Lab 14 model deliverable: Showcase Part 2 and FEA Validation Wrap, Project Lab 4 (Th Dec 10)

Instructor and TA key, the deliverable half. The facilitation key is [`lab-14-key.md`](lab-14-key.md). Lab 14 has no common model and no benchmark, by design. The deliverable is each student's committed stance (`labs/lab-14/stance-<netid>.md`), the 15-second stand-and-state at the screening, the team's pooled-findings row, the ballot on the Canvas submission, and the exit and course-close question; A-1 goes inside the student's P4 contribution statement and A-2 and A-3 inside P4, due Fri Dec 11, 5:00 pm. This file shows what a complete set looks like, continuing the mixer crank-shaft illustration from Labs 9 and 10. The numbers are illustrative; the shape of the entries is what a TA checks.

## What a TA looks for

| Rubric row (10 pts, completion) | Full marks | Partial | Zero |
|---|---|---|---|
| 1. Stance P-1 to P-3, committed before the team finalizes (3) | the two headline numbers with units and the percent difference, a personal ranking of two causes with one line of evidence for the first, and a committed stake (hand, FEA, or neither without a test) with a reason that is not "FEA because it is more detailed" | ranking without evidence, or a stake without a reason | committed after the huddle, or missing |
| 2. Stand-and-state at the screening (1) | any team member says the one sentence: hand calc said X, FEA said Y, that is Z percent | | the team's slot passes without it |
| 3. Pooled-findings row complete (3) | quantity with units, both numbers, the signed percent difference (+ = FEA higher), the top-ranked cause from the list with one line of evidence, the stake line | sign dropped, or the cause given without evidence | no row |
| 4. Ballot on Canvas (1) | both peer-award votes and one "why it landed" line | votes without the line | not cast |
| 5. Exit and course-close question on Canvas (2) | two sentences on why the two numbers disagreed and which one to stake a decision on; one sentence naming a habit | | not answered |

**Exit-question model answer:** "Our FEA read 26 percent under the hand calc because the hand value was a nominal stress at the bearing station and the FEA peak sat at the shoulder 4 mm away, so they were different quantities until we moved the hand calc to the shoulder and applied Kt; after that they agreed to 8 percent, and I would stake the decision on the hand calc with Kt, cross-checked by the converged FEA, because the fillet radius is a guess and both numbers inherit it. Habit: committing the prediction before running the model." The two common weak answers: "FEA, because it is the computer" (the answer the sheet disallows) and a cause with no number behind it.

**On reading the pooled table live:** agreement is not an error bound; two models that inherit the same wrong boundary condition agree and are wrong together. A team claiming more than 50 percent difference with cause (f), mesh error, should be challenged: past 50 percent the two models answered different questions. Hand calc against FEA is verification; nobody measured the part, so "validated" in a P4 sentence gets corrected here.

---

# Stance, committed before the team finalizes: `labs/lab-14/stance-studenta.md`

Committed 2:03 pm, Thu Dec 10.

**P-1.** Hand calc, von Mises at the shoulder of the crank shaft with Kt from Table A-15-9 applied to the moment at the shoulder station: 378 MPa. Converged FEA at the shoulder fillet, 0.25 mm mesh: 349 MPa. Percent difference: (349 − 378)/378 = −7.7 percent (FEA lower).

**P-2.** No. 1: (b) Kt handled differently: the chart Kt is for a step with D/d = 1.33 and r/d = 0.083 read to about ±0.1, and our fillet is a clay-impression guess of 0.4 to 0.6 mm, so the chart and the model are not the same fillet; evidence: rerunning the FEA with a 0.4 mm fillet moved the peak to 361 MPa, halving the gap. No. 2: (a) boundary-condition mismatch at the inboard bearing, a cylindrical support against a clearance fit.

**P-3.** Neither without a test, then the hand calc with Kt as the design number: the hand value is the more conservative of the two and both rest on a fillet nobody has measured; a hardness test and a fillet gauge would settle more than another mesh.

# Pooled-findings row (team 6), handed in at :35

| Field | Entry |
|---|---|
| Team / component | Team 6, hand-crank mixer crank shaft, shoulder to the worm stub |
| Hand-calc value (quantity + units) | von Mises at the shoulder, with Kt, 378 MPa |
| Converged FEA value | von Mises at the shoulder fillet, scoped, 349 MPa |
| % difference (sign matters: + = FEA higher) | −7.7 percent |
| Top-ranked cause + evidence, one line | (b) Kt handling: the chart fillet and the modeled fillet differ; a 0.4 mm fillet moves the FEA to 361 MPa, half the gap |
| Which number we'd stake a design decision on, and why | The hand calc with Kt, as the more conservative number resting on the same fillet guess, until the fillet is measured and the steel's yield tested |

# Screening ballot (Student A)

| Item | Entry |
|---|---|
| One video where the technical result landed, and why | Team 3's screwdriver output shaft: they showed the bearing reaction balancing the applied load on screen before showing any stress, so the number that followed was believable. |
| Vote, Best Explanation of a Discrepancy | Team 9 (bar clamp): they found their 40 percent gap was a lead-screw thread modeled as a smooth cylinder, and said so. |
| Vote, Best Everyday Example | Team 3. |

**A-1 (Student A, inside the contribution statement).** The team's final top-ranked cause matched my P-2 ranking; Student B had ranked the bearing boundary condition first, and what changed the team's mind was the 0.4 mm fillet rerun, which moved the number and the bearing rerun, which did not. **A-2 (team, inside P4).** The two numbers, 378 and 349 MPa; the ranked causes with the fillet rerun and the bearing rerun as evidence, citing the Lab 10 convergence table (2.3 percent last change) and the Lab 9 scope; the stake, the hand calc with Kt; the one test, a hardness test on the shaft and a fillet gauge on the shoulder, which together would fix both inputs the two models share. **A-3 (team, inside P4).** Re-running the project, we would measure the fillet on day one and model the bearing as a clearance contact from the start; the hand calc and the FEA would then land closer, and the daylight left between them, the chart's own ±0.1 in Kt, is irreducible and fine.
