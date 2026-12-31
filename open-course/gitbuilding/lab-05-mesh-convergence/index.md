# Lab 5: Mesh Convergence: the Notched Rod, and the Corner That Never Converges

**Lab:** 5 of 14  
**Duration:** 50 min: about 35 min on the two convergence studies, then time to finish and commit  
**Format:** computer lab; pairs at adjacent stations  
**Shigley:** [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), p. 136 (stress concentration), and the charts of stress-concentration factors in [Table A-15](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]), p. 1060, among them Figure A-15-13, the grooved round bar in tension. Also [§19-4 Mesh Generation](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/628[data-uuid-654e61a9c91943fe89c43ff5335b1315]!/4), p. 982.  
**What you hand in, the hand calculations and the decision you make:** the [Lab 5 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-05/lab-5.html). This tutorial holds the clicks.

> *Refine the mesh, and does the peak stress settle down? On a notched rod it does, onto a number the Shigley chart predicts. On a sharp inside corner it never does, no matter how long Ansys runs.*

Read this page before your section meets. Nothing is handed in before the session; watch the walkthrough video and work the hand calculations in the handout first.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/cFa10VvEJyw" title="Lab05 Walkthrough" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Lab05 Walkthrough](https://www.youtube.com/watch?v=cFa10VvEJyw). BYU Machine Design.* The walkthrough the Fall 2026 lab followed, alongside the steps on these pages. The optional extra credit starts at 16:41.

A teaching assistant also [recorded an earlier run of the same steps](https://www.youtube.com/watch?v=tsPnQYCChC4).

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Materials

- Computer-lab station with **Ansys Workbench**; save your project to your own storage, because local scratch drives are wiped.
- Two start files, both already in your course repository: [`labs/geometry/lab05-notched-rod.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-notched-rod.step) and [`labs/geometry/lab05-perpendicular-beams.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-perpendicular-beams.step). Download both to the lab machine before you start.
- Shigley's Figure A-15-13 (grooved round bar in tension), for your chart reading.

![Interactive 3D preview of lab05-notched-rod.step](models/lab05-notched-rod.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

![Interactive 3D preview of lab05-perpendicular-beams.step](models/lab05-perpendicular-beams.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

---

## Learning Objectives

By the end of this lab you should be able to:

1. Use the Ansys **Convergence** object to refine the mesh for you, and read the history it draws.
2. Compute a stress-concentration factor from a model, $K_t = \sigma_{\max} / \sigma_0$, using the net-section nominal stress $\sigma_0$, and compare it with the Shigley chart.
3. Recognize a stress singularity from a refinement history that never settles, and name the fix.

The hand calculations are in the [Lab 5 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-05/lab-5.html).

---

## Steps in this lab

1. [.](01-the-notched-rod-the-stress-settles.md){step}
2. [.](02-the-perpendicular-beams-the-stress-never-settles.md){step}
3. [.](03-optional-extra-credit.md){step}
4. [.](04-upload-and-submit.md){step}
5. [.](05-record-your-data.md){step}
6. [.](06-what-to-hand-in.md){step}
