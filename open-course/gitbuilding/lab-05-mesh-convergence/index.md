# Lab 5: Mesh Convergence: the Notched Rod, and the Corner That Never Converges

**Lab:** 5 of 14 (Th Oct 1)  
**Duration:** 50 min: about 35 min on the two convergence studies, then time to finish and commit  
**Format:** computer lab; pairs at adjacent stations  
**What this lab certifies:** you can build a finite element model you can defend, and know when to trust it  
**Shigley:** [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), p. 136 (stress concentration), and its Figure A-15-13, the grooved round bar in tension. Also [§19-4 Mesh Generation](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/628[data-uuid-654e61a9c91943fe89c43ff5335b1315]!/4), p. 982.  
**Deliverable:** **three screenshots and two sentences** in [`labs/lab-05/README.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/lab-05/README.md); each student commits their own, in their own repository, and pastes the link to that folder on the Canvas Lab 5 submission. Due Wed Oct 7, 5:00 pm Mountain Time

> *Refine the mesh, and does the peak stress settle down? On a notched rod it does, onto a number the Shigley chart predicts. On a sharp inside corner it never does, no matter how long Ansys runs.*

Read this page before your section meets. Nothing is due before the session.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/tsPnQYCChC4" title="Lab 5 (Craig Test)" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Lab 5 (Craig Test)](https://www.youtube.com/watch?v=tsPnQYCChC4). BYU Machine Design.* The whole lab, done live by Holden, one of the teaching assistants: the notched rod with a Normal Stress scoped to the groove and Ansys's Convergence object at 2 %, landing on Kt = 2.32 against a chart read of about 2.2; then the perpendicular beams, where the same loop never settles at the sharp corner. The three screenshots you hand in are the ones he asks for. Everything after the beams' convergence history is optional viewing.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Materials & Safety

- Computer-lab station with **Ansys Workbench**; course-account login working.
- Two start files, both already in your course repository: [`labs/geometry/lab05-notched-rod.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-notched-rod.step) and [`labs/geometry/lab05-perpendicular-beams.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-perpendicular-beams.step). Download both to the lab machine before you start.
- Shigley Figure A-15-13 (grooved round bar in tension), in the book or the posted chart excerpt.
- Computer-lab conduct: no food or drink at the stations; save to your own storage (local scratch drives are wiped); log out when done.

![Interactive 3D preview of lab05-notched-rod.step](models/lab05-notched-rod.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

![Interactive 3D preview of lab05-perpendicular-beams.step](models/lab05-perpendicular-beams.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

---

## Learning Objectives

By the end of this lab you should be able to:

1. Use the Ansys **Convergence** object to refine the mesh for you, and read the history it draws.
2. Compute a stress-concentration factor from a model, $K_t = \sigma_{max} / \sigma_{nom}$, using the net-section nominal stress, and compare it with the Shigley chart.
3. Recognize a stress singularity from a refinement history that never settles, and name the fix.

---

## Background

_Read before lab._

Refine a mesh and the peak stress changes, so a peak read from one mesh is not yet evidence of anything. At a **rounded** stress raiser, like the groove in a rod, the exact answer is a finite number: as the mesh is refined the peak climbs and then flattens onto it. At a **sharp inside corner** the exact answer is infinite: every refinement reports a higher peak, forever. Ansys will not warn you; it reports *Done* either way. Telling the two apart from the refinement history is the skill this lab is for.

**The notched rod:** Ø24 mm, 150 mm long, with a 2 mm radius groove cut to a Ø20 mm root at midlength, pulled with 10 kN. The nominal stress at the groove uses the **net section**, the Ø20 mm root:

$$\sigma_{nom} = \frac{F}{\pi d^2 / 4} = \frac{10\,000\ \text{N}}{\pi (20\ \text{mm})^2 / 4} = 31.8\ \text{MPa}$$

where $F$ is the applied tension and $d$ the groove root diameter. Figure A-15-13 at $r/d = 2/20 = 0.10$ and $D/d = 24/20 = 1.2$ (between the printed 1.15 and 1.5 curves) reads $K_t$ of about 2.2, where $r$ is the groove radius and $D$ the shank diameter.

**The perpendicular beams:** two 20 × 20 mm square beams meeting at 90°, with a sharp inside corner and no fillet.

---

## Hand calculations

_Worked in your README; nothing is due before the session._

**P-1.** The rod's net-section nominal stress, $\sigma_{nom}$ above: 31.8 MPa.

**P-2.** The chart value, $K_t$ from Figure A-15-13 at $r/d = 0.10$ and $D/d = 1.2$: about 2.2.

---

## Steps in this lab

1. [.](01-the-notched-rod-the-stress-settles.md){step}
2. [.](02-the-perpendicular-beams-the-stress-never-settles.md){step}
3. [.](03-upload-and-submit.md){step}
4. [.](04-finish-and-commit.md){step}
5. [.](05-record-your-data.md){step}
6. [.](06-what-to-hand-in.md){step}

