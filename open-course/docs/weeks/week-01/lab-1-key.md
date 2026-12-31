# Lab 1 Key: FEA Onboarding (Th Sep 3)

**Student sheet:** [`../lab-01-fea-onboarding.md`](lab-1.md) (the merged sheet of 2026-09-03, PR 246: a GitHub-setup block, then a guided Ansys walkthrough on the supplied bracket; no committed prediction and no hand benchmark in this session).
**Deliverable:** two artifacts and no written writeup. (1) `labs/lab-01/results-<netid>.md` committed in the student's own repository during the session and carrying the Table 6-1 numbers by the end of it. (2) The Canvas "Week 1 Lab" writeup submission (quiz 644762, 10 points), which collects both blocks of Table 6-1, the two discussion answers A-1 and A-2, a one-sentence reflection, and the repository link.
**Grading rule, set by the instructor's announcement of Thu Sep 3 at 3:50 pm:** completion. Any student who saved the Workbench file (or the results file) anywhere in their repository and submitted the Canvas item has full credit. Where the file landed does not matter for Lab 1; a file at the repository root counts. Nothing in this lab is graded on whether a number is right.

---

## 1 · What "done" looks like

- The student's course repository exists, the organization invite is accepted, and `labs/lab-01/results-<netid>.md` (or the Workbench file, or both) is committed. The commit can be anywhere in the repository for this lab.
- The Canvas writeup submission is complete: three graded rows of Table 6-1 (two stress probes, one deflection), the diagnostic rows (global maximum, its region, the optional refined value), A-1 and A-2 in a sentence or two each, the reflection sentence, and a repository link that opens.
- A0 Part 2 (the first `@claude` ping) is its own item, due Fri Sep 11 at 5:00 pm; it is not part of the Lab 1 score. Claude only started answering at 3:10 pm on Sep 3, so section 001's pings from the session were re-run afterwards; a student whose ping "did nothing" in the room is not missing anything for Lab 1.

Absent students: no make-up session. They run the walkthrough on their own from the tutorial page, commit the results file, and submit the Canvas item; full credit if done within a week.

---

## 2 · Grading guide (10 pts; completion)

| Row | Item | Pts |
|---|---|---:|
| 1 | Results file committed in the repository, carrying the Table 6-1 numbers (anywhere in the repository counts for Lab 1) | 2 |
| 2 | Canvas lab writeup submission complete: both blocks of Table 6-1, A-1 and A-2, the reflection sentence, the repository link | 8 |

Do not deduct for a diagnostic row whose value looks odd: the global maximum has no right answer, which is the point of collecting it. Do not deduct for a probe outside the reference bands below; use the bands to answer "what should it read" and to spot a broken model while circulating, not to score.

---

## 3 · Reference numbers for the bracket

Bracket: 120 × 40 × 6 mm cantilever plate, Ø12 mm hole on the centerline 30 mm from the support, the 40 × 6 mm end face at the left end fixed in all three translations, 100 N out of plane distributed over the 40 × 6 mm end face at the right end, structural steel E = 200 GPa. Out-of-plane plate bending, so the bending section modulus applies, not P/A.

**Read this before the numbers.** The fixed end face is a zero-radius restraint and is singular: the local peak stress there has no converged value and rises with every refinement. Nothing below is a benchmark for that peak. The three graded rows are probes at points that do converge.

Hand values (worked):

- Gross section: I = b·t³/12 = 40 × 6³/12 = **720 mm⁴**, c = 3 mm.
- Support-section nominal stress (a section quantity, defined even though the local peak is not): M = 100 N × 120 mm = 12.0 N·m, σ = Mc/I = 12 000 × 3 / 720 = **50.0 MPa**. Quote this when a student asks what the climbing legend number "should" be: the section carries 50 MPa of nominal bending and the local peak is undefined.
- **Probe 2, plain section 75 mm from the support:** M = 100 × 45 = 4.50 N·m, σ = 4 500 × 3 / 720 = **18.8 MPa**. Reference band **17.5 to 20.0 MPa**. This is the row that exposes a mis-scaled load or a wrong unit system, because it is a clean Mc/I point with no concentration.
- Hole-section nominal (net): M = 100 × 90 = 9.0 N·m; I_net = (40 − 12) × 6³/12 = 504 mm⁴; σ_nom = 9 000 × 3 / 504 = **53.6 MPa**.
- **Probe 1, hole edge (region B):** plate-bending stress concentration at the hole. With d/t = 12/6 = 2 the transverse-bending Kt is well below the in-plane 3, chart value about **1.7 to 1.9** (Peterson, bending of a plate with a transverse hole), so expect about 1.8 × 53.6 ≈ **90 to 100 MPa**. Reference band **80 to 110 MPa**. This one converges: a hole is a real radius.
- **Probe 3, end deflection:** δ = FL³/(3EI) = 100 × 120³ / (3 × 200 000 × 720) = **0.400 mm** (Euler-Bernoulli). The solid model reads a little higher, **0.40 to 0.43 mm**; the excess is the compliance the hole adds plus how the fixed face is represented. Transverse shear is not the explanation: δ_shear = FL/(κGA) = 0.00078 mm, 0.2 percent of 0.400 mm.
- Ratio probe 1 over probe 2 ≈ **4.5 to 5.5**, the product of three things: the moment gradient from the 75 mm station to the 30 mm station (×2.00), the net-section loss at the hole (×1.43), and the stress concentration itself (×1.8). Only the last is a Kt.

The optional step 18 refinement (element size halved, or a 1 mm body sizing at the support end): the legend maximum rises by tens of percent and keeps rising with every further refinement; the hole-edge probe and the end deflection move by a few percent and then stop. Have both copies solved on the instructor machine and the four numbers on a card.

Reference run status: these are hand values plus the bands the sheet's prep checklist quotes (probe 1 ≈ 90 to 100 MPa, probe 2 ≈ 19 MPa, probe 3 ≈ 0.40 mm). No committed reference run exists in this repository for this bracket; the solved archive is in the sibling repository, [a private course repository: ansys/course-labs/lab01_reference.wbpz](https://github.com/a private course repository/blob/main/ansys/course-labs/lab01_reference.wbpz), to check against before class.

---

## 4 · Discussion prompts, good answers

- **A-1** (where the highest trustworthy stress sits): at the hole edge, region B. Two effects compete: the bending moment grows toward the support, and the hole both removes section and concentrates stress. The legend maximum at the fixed face is not the answer because it sits on a singular restraint.
- **A-2** (the animation): the display scale factor (often 50 to 500) is a viewing aid so that a movement of a fraction of a millimeter is visible on screen; the probe-3 deflection, about 0.4 mm, is the real movement. Both numbers written down, with one sentence saying what the factor is for.
- **Reflection:** unscored and read. Anything is fair.

---

## 5 · Setup gotchas and common student errors

| Symptom | Cause | Fix |
|---|---|---|
| "My file is gone" next login | Saved to `C:\` (wiped) | Network home directory; say it again at step 6 |
| License error storm at minute 15 | 40 simultaneous launches | Stagger by row; know the license-queue behavior |
| Geometry will not import | The browser saved the STEP as `.txt`, or a download failed | Re-download; the file must start with `ISO-10303-21;` |
| Table 6-1 stress about 0.05 MPa or about 50 000 MPa | Unit system changed (N versus mN, m versus mm) | Home → Units = Metric (mm, N, MPa) |
| Probe 2 far off 18.8 MPa, and a bright line in the plot | Load or support applied to a geometric edge, not the 40 × 6 mm end face | Re-scope both to the end faces; the deflection lands off 0.400 mm at the same time |
| Legend maximum reported in the graded rows | Read the Max annotation instead of Probe at the drawn points | The graded rows are probes at named points; the legend maximum belongs only in the diagnostic block |
| "The maximum keeps changing, which one is right" | The restraint is singular; working as designed | The lesson, not a fault; answer with the refinement contrast |
| Organization invite "not received" | Typed username wrong on A0 Part 1, or checked the wrong mailbox | <https://github.com/settings/organizations> is the reliable route; one TA owns invite troubleshooting and can invite and create a repository on the spot |
| `@claude` comment did nothing in the room | The workflow credential was not in place until 3:10 pm on Sep 3 | Every failed ping was re-run afterwards; a new comment starting with `@claude` gets an answer |

---

## 6 · Timing plan (50 min)

| Time | Phase | TA focus |
|---|---|---|
| −10 | Station prep | Start file on the lab share; Canvas writeup submission open |
| 0-3 | Lab policies | Writeup cadence, pairs, how writeups are graded |
| 3-15 | GitHub setup for everyone | One TA on invite problems; every student leaves with the repository open, the results file committed, the start file downloaded |
| 15-18 | Software launch and license check | Stagger by row |
| 18-30 | Build the bracket model in pairs | STEP import help; watch for edge picks |
| 30-43 | Solve, read, animate | Watch for legend-max quoting |
| 43-47 | Teardown teams and the criteria sheet | Pre-seed groupings for stragglers |
| 47-50 | Canvas writeup submission | Never skip |

If running late, cut the step 18 refinement first, then shorten the team-formation talk; never cut the results-file commit or the Canvas submission.

---

## 7 · Model submission

Lab 1 has no written writeup, so the model of "what is expected" is a model results file plus model Canvas answers: [`lab-01-model-writeup.md`](lab-1-model-writeup.md).
