# Lab 2: Chalk in Torsion: Why It Breaks on a 45 Degree Spiral

**Lab:** 2 of 14 (Th Sep 10)  
**Duration:** 50 min  
**Format:** computer lab; pairs at adjacent stations, one report per pair  
**What this lab certifies:** you can build a finite element model and work a problem based on it  
**Shigley:** [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4) (torsion, p. 126); [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4) (Mohr's circle, p. 102)  
**Deliverable:** **Lab 2 report**, written with your partner in the [example format](https://me-en-372.github.io/me-en-372-student-template/labs/figures/lab02-report-example-format.pdf). Each partner uploads the report as a PDF, with their own Workbench archive beside it, to `labs/lab-02/` in their own repository, and pastes that folder's link on the Canvas Lab 2 submission, due Wed Sep 16, 5:00 pm Mountain Time

> *You twisted a crayon on Wed Sep 2 and it broke on a spiral. We discussed why in Lecture 2, pure shear on the cross-section is pure tension on the plane 45 degrees away, and chalk is weak in tension. This lab builds that chalk stick in Ansys, checks the shear stress against the hand equation, and then makes the software draw the 45 degree direction the chalk found on its own.*

Read this page before your section meets. Before the session, watch the video below and work the hand calculations H-1 and H-2 in the [Lab 2 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-02/lab-2.html).


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/HzHSXQVIxHg" title="ME EN 372 Lab 2 (Chalk in Torsion): Ansys Walkthrough, Report, and Submission" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 2 (Chalk in Torsion): Ansys Walkthrough, Report, and Submission](https://www.youtube.com/watch?v=HzHSXQVIxHg). BYU Machine Design.* One of the course's teaching assistants does the whole lab in the order you will: the bar in SpaceClaim, the material, the mesh, the support and the moment, maximum shear against 16T/(pi d^3), the vector principal plot zoomed until the 45 degree arrows show (your report screenshot), the twist, Save As and Archive, the archive uploaded to the lab folder on GitHub (the video calls it lab_2; yours is labs/lab-02), the report, and the Canvas submission. Recorded 2026-09-08. Watch it before the session.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Materials & Safety

**Software / accounts:** Ansys Workbench, with SpaceClaim for the geometry and Mechanical for the solve; a computer-lab login; GitHub access. If you would rather sketch in SOLIDWORKS, you may: make the same bar there and import it (right-click **Geometry → Import Geometry**).

**No start file.** The video includes instructions on how to create the necessary shapes.

**The report format:** the [lab report format](https://me-en-372.github.io/me-en-372-student-template/labs/lab-writeup-rubric.html), with an [example layout](https://me-en-372.github.io/me-en-372-student-template/labs/figures/lab02-report-example-format.pdf); the video opens with an older example. Write yours in whatever editor you like (the video uses Google Docs, which has an equation editor under Insert → Equation) and export it as a PDF.

- No food or drink at the workstations; save to your network home directory or a folder you can find again, not the desktop of a lab machine.

---

## Learning Objectives

By the end of this session you should be able to:

1. Sketch and pull a solid round bar in SpaceClaim (or import one), mesh it, and apply a fixed support and a moment in Mechanical.
2. Read the maximum shear stress from the solved model and compare it with $\tau_{\max} = 16T/(\pi d^3)$.
3. Read the maximum principal stress and its direction, and explain why a brittle bar in torsion breaks on a 45 degree helix while a ductile one tears straight across.

---

## Background

_Read before lab._

At the surface of a round bar in torsion the stress is pure shear, $\tau_{\max} = 16T/(\pi d^3)$ for a solid bar. Rotate the stress element 45 degrees and the same state reads as tension of size $\tau$ along one diagonal and compression along the other: Mohr's circle for pure shear is centered on the origin, so the principal stresses are $\pm\tau$ at $\pm 45$ degrees.

| Direction | Stress there | Fails first in |
|---|---|---|
| Straight across (the cross-section) | maximum shear | ductile materials |
| The 45 degree helix | maximum tension | brittle materials |

Chalk is brittle, far weaker in tension than in shear, so it opens on the plane perpendicular to the maximum tension. That plane is at 45 degrees to the axis, and wrapped around a round bar it traces a helix. A Tootsie Roll is ductile, it yields in shear first and tears straight across.

**Both breaks shown on a testing machine.** The two clips below are from iSopromat's materials-lab series. The first twists a cast iron specimen, brittle like chalk: it fails after a few degrees of twist, and the break face runs at 45 degrees to the axis. The second twists a steel specimen, ductile like the Tootsie Roll: it turns through many revolutions, yields in shear, and tears straight across.

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/E1RY7uMI_jE" title="Torsion of a cast iron specimen (iSopromat, video lab 7)" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Torsion of a cast iron specimen](https://www.youtube.com/watch?v=E1RY7uMI_jE) (0:47). iSopromat.* Brittle: a few degrees of twist, then a clean break on the 45 degree helix.

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/c1pdKquxLo8" title="Torsion of a steel specimen (iSopromat, video lab 8)" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Torsion of a steel specimen](https://www.youtube.com/watch?v=c1pdKquxLo8) (3:17). iSopromat.* Ductile: many turns of twist, then a flat tear across the section.

**The model:** $d = 10$ mm, length 80 mm, $T = 1$ N·m about the axis (1000 N·mm), chalk-like $E = 10$ GPa and $\nu = 0.24$. Targets: $\tau_{\max} = 5.09$ MPa, maximum principal stress 5.09 MPa at 45 degrees, twist 1.16 degrees. The stresses do not depend on $E$ or $\nu$; those change only the twist.

---

## Hand calculations

_Worked in your report._

**H-1.** For $d = 10$ mm and $T = 1$ N·m, $\tau_{\max} = 16T/(\pi d^3)$ in MPa. This is $\tau = Tr/J$ with $r = d/2$ measured from the centroid and $J = \pi d^4/32$ for a solid round section. A diameter left in millimeters cubed puts the answer off by a factor of one thousand. Two different lengths are in play: the torque is a force times the lever arm it acts on (in Lecture 2, the pedal force times the 170 mm crank), while the stress formula uses the bar's own outer radius, $r = d/2$: Shigley §3-12 writes it as $\tau_{\max} = Tr/J$ with $J = \pi d^4/32$ (Eq. 3-37 and 3-38, p. 127), and $16T/(\pi d^3)$ is the same thing with $r = d/2$ substituted. Here the torque is given, $r = 5$ mm.

**H-2.** For pure shear of size $\tau$: the two principal stresses, and the angle of the principal planes to the axis.

---

## Steps in this lab

1. [.](01-stage-a-build-the-chalk-stick-and-read-its-shear-stress.md){step}
2. [.](02-stage-b-the-45-degree-direction.md){step}
3. [.](03-upload-report-and-submit.md){step}
4. [.](04-record-your-data.md){step}
5. [.](05-what-to-hand-in.md){step}

