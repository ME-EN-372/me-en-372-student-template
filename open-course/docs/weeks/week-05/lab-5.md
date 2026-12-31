# Lab 5: Mesh Convergence: the Notched Rod, and the Corner That Never Converges

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 5 of 14 (Th Oct 1) &nbsp;|&nbsp; **Version:** 2.1 (2026-09-26)
**What this lab certifies:** you can build a finite element model you can defend, and know when to trust it
**Shigley sections:** [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), p. 136 (stress concentration), and its Figure A-15-13, the grooved round bar in tension. Also [§19-4 Mesh Generation](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/628[data-uuid-654e61a9c91943fe89c43ff5335b1315]!/4), p. 982.
**Duration:** 50 min: about 35 min on the two convergence studies, then time to finish and commit &nbsp;|&nbsp; **Format:** computer lab; pairs at adjacent stations
**Deliverable:** **three screenshots and two sentences** in [`labs/lab-05/README.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/lab-05/README.md); each student commits their own, in their own repository, and pastes the link to that folder on the Canvas Lab 5 submission. Due Wed Oct 7, 5:00 pm Mountain Time

> *Refine the mesh, and does the peak stress settle down? On a notched rod it does, onto a number the Shigley chart predicts. On a sharp inside corner it never does, no matter how long Ansys runs.*

---

## 1 · Materials & Safety

- Computer-lab station with **Ansys Workbench**; course-account login working.
- Two start files, both already in your course repository: [`labs/geometry/lab05-notched-rod.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-notched-rod.step) and [`labs/geometry/lab05-perpendicular-beams.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-perpendicular-beams.step). Download both to the lab machine before you start.
- Shigley Figure A-15-13 (grooved round bar in tension), in the book or the posted chart excerpt.
- Computer-lab conduct: no food or drink at the stations; save to your own storage (local scratch drives are wiped); log out when done.

---

## 2 · Learning Objectives

By the end of this lab you should be able to:

1. Use the Ansys **Convergence** object to refine the mesh for you, and read the history it draws.
2. Compute a stress-concentration factor from a model, $K_t = \sigma_{max} / \sigma_{nom}$, using the net-section nominal stress, and compare it with the Shigley chart.
3. Recognize a stress singularity from a refinement history that never settles, and name the fix.

---

## 3 · Background (read before lab)

Refine a mesh and the peak stress changes, so a peak read from one mesh is not yet evidence of anything. At a **rounded** stress raiser, like the groove in a rod, the exact answer is a finite number: as the mesh is refined the peak climbs and then flattens onto it. At a **sharp inside corner** the exact answer is infinite: every refinement reports a higher peak, forever. Ansys will not warn you; it reports *Done* either way. Telling the two apart from the refinement history is the skill this lab is for.

**The notched rod:** Ø24 mm, 150 mm long, with a 2 mm radius groove cut to a Ø20 mm root at midlength, pulled with 10 kN. The nominal stress at the groove uses the **net section**, the Ø20 mm root:

$$\sigma_{nom} = \frac{F}{\pi d^2 / 4} = \frac{10\,000\ \text{N}}{\pi (20\ \text{mm})^2 / 4} = 31.8\ \text{MPa}$$

where $F$ is the applied tension and $d$ the groove root diameter. Figure A-15-13 at $r/d = 2/20 = 0.10$ and $D/d = 24/20 = 1.2$ (between the printed 1.15 and 1.5 curves) reads $K_t$ of about 2.2, where $r$ is the groove radius and $D$ the shank diameter.

**The perpendicular beams:** two 20 × 20 mm square beams meeting at 90°, with a sharp inside corner and no fillet.

---

## 4 · Hand calculations (worked in your README; nothing is due before the session)

**P-1.** The rod's net-section nominal stress, $\sigma_{nom}$ above: 31.8 MPa.

**P-2.** The chart value, $K_t$ from Figure A-15-13 at $r/d = 0.10$ and $D/d = 1.2$: about 2.2.

---

## 5 · Procedure

Work in pairs. [The video](https://www.youtube.com/watch?v=tsPnQYCChC4) (19 min) is the walkthrough, and these steps follow it; watch it before the session (required). Its last five minutes, after the tee's convergence history, are optional viewing.

### The notched rod: the stress settles (0-20 min)

1. Workbench, **Static Structural**. Right-click **Geometry → Import Geometry → Browse** and open [`lab05-notched-rod.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-notched-rod.step). Open **Model**, set the units to millimeters, and **Generate Mesh** at the default settings. It is coarse on purpose.
2. **Fixed Support** on one end face. **Force** on the other end face: 10 000 N of tension, along the rod's axis, away from the rod.
3. **Solution → Insert → Stress → Normal Stress**, oriented along the rod's axis. In its **Geometry** field, change *All Bodies* to the **groove face only** and **Apply**. **Solve**. The default mesh reads well below the true peak; do not trust it yet.
4. Right-click the Normal Stress → **Insert → Convergence**. Keep **Type = Maximum**, and set **Allowable Change = 2%**. On the **Solution** object set **Max Refinement Loops = 5**. **Solve**; Ansys now refines and re-solves on its own. This can take a few minutes.
5. Open the **Convergence** object. **Screenshot 1** (required): the Convergence History chart and the table under it. Then click the Normal Stress. **Screenshot 2** (required): the stress contour at the groove, whole rod in frame, legend readable.
6. Compute $K_t$ = converged peak / 31.8 MPa, and compare it with the chart's 2.2. The video's run gives 73.8 MPa and $K_t$ = 2.32.

### The perpendicular beams: the stress never settles (20-35 min)

7. In Workbench add a second **Static Structural** and import [`lab05-perpendicular-beams.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-perpendicular-beams.step). Units to millimeters, default mesh.
8. **Fixed Support** on the bottom face of the upright (Ctrl-click to pick more than one face, as the video does). **Force** on the free end face of the arm: **Define By = Components**, 1 000 N in the X component (either sign), which loads the arm in shear, as the video does at 09:39.
9. **Solution → Insert → Stress → Equivalent (von-Mises)**. Switch to edge selection (Ctrl+E), pick the **two edges of the sharp inside corner**, and **Apply**. Right-click it → **Insert → Convergence**, **Allowable Change = 2%**, **Max Refinement Loops = 4**. **Solve**.
10. The peak climbs at every loop and never meets 2%. That is the result, not a failed solve. **Screenshot 3** (required): the Convergence History chart and table.
11. **File → Save As** your project to your own storage, then **File → Archive** it.

### Upload and submit (35-38 min, or at home)

12. In your repository, open `labs/lab-05/` and **Add file → Upload files**: the three screenshots (required).
13. Edit [`labs/lab-05/README.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/lab-05/README.md) (required), in your own repository: show the three screenshots, and under them write two sentences: your $K_t$ against the chart's 2.2 with the percent difference, and why the corner's peak never settles and what a real part would have there instead. Each partner does this in their own repository.
14. **Canvas** (required): open the Lab 5 submission, paste the link to your `labs/lab-05/` folder, and submit.

### Finish and commit (38-50 min)

15. Use the rest of the session to finish whichever study is not done yet and to commit your screenshots and two sentences before you leave. The teaching assistants (TAs) keep circulating.

---

## 6 · Data Tables

Record these as you go; they are what the two sentences use.

| Quantity | Value |
|---|---:|
| Rod: converged peak stress at the groove (MPa) | |
| Rod: $K_t$ = peak / 31.8 MPa | |
| Chart $K_t$ (Figure A-15-13) | about 2.2 |
| Percent difference | |
| Beams: peak at the corner on the last loop (MPa), still climbing | |

---

## 7 · Analysis

**A-1.** *(Required, one sentence.)* Your $K_t$ against the chart's, with the percent difference.

**A-2.** *(Required, one sentence.)* Why the corner's peak never settles, and what a real part has there instead.

---

## 8 · Deliverables and scoring

[`labs/lab-05/README.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/lab-05/README.md) in your own repository, with the three screenshots shown in it and the two sentences under them. Each partner keeps their own copy. **Canvas:** paste the link to your `labs/lab-05/` folder and nothing else.

- **Screenshot 1** (required): the notched rod's Convergence History, chart and table.
- **Screenshot 2** (required): the notched rod's stress contour at the groove, legend readable.
- **Screenshot 3** (required): the perpendicular beams' Convergence History, still climbing.
- **Two sentences** (required): A-1 and A-2.

### Scoring (10 points, graded for accuracy)

| Item | Pts |
|---|---:|
| The rod: Screenshot 1 converged at 2%, and a $K_t$ within about 10% of the chart, stated with its percent difference | 5 |
| The rod: Screenshot 2, the peak at the groove with a readable legend | 2 |
| The beams: Screenshot 3 climbing at every loop, and a correct reason with the fix | 3 |

---

## 9 · Wrap-up / Debrief Prompts (instructor-led, before the finish-and-commit block)

- Where did your $K_t$ land against the chart's 2.2? For any pair well off it, diagnose live: the scoping, the load, or the nominal stress.
- Who was tempted to keep refining the corner until the number looked right? That instinct is the one this lab is built to break.
- Forward pointer: the singularity comes back at Lab 8 (the keyway) and in L39, the lecture on finite element analysis (FEA) credibility.

---

