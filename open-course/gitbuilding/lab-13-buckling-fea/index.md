# Lab 13: Buckling of an I-beam, an Eigenvalue Model against Euler's Formula

**Lab:** 13 of 14  
**Duration:** 50 min  
**Format:** computer lab; pairs at adjacent stations, one report per pair  
**Shigley:** [§4-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4) (long columns with central loading, p. 218); [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4) (intermediate-length columns, p. 221)  
**What to hand in, and how it is scored:** the [Lab 13 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-13/lab-13.html), which also has the hand calculations and the reason for each step

> *A steel I-beam 1 m long, loaded end-on, first with both ends pinned and then with one end fixed and the other free. An eigenvalue buckling analysis finds the loads at which it bends sideways; you check the first against Euler's formula and see which way the beam goes.*

Read this page and the handout before your section meets.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/b6orsvT_oVQ" title="Lab 13 - Walkthrough" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Lab 13 - Walkthrough](https://www.youtube.com/watch?v=b6orsvT_oVQ). BYU Machine Design.* The eigenvalue runs in the order you will do them: the two linked systems, the geometry, millimeters and a 4 mm mesh, the two Remote Displacements and the 1 N force, 20 modes, the load multipliers (about 5280 N for mode 1 with both ends pinned), the mode shapes, and the fixed-free case. The steps on the next pages give the time of each in the video. Watch it before the session.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Materials & Safety

**Software / accounts:** Ansys Workbench, with Mechanical for the solve; a lab-machine login; GitHub access.

**Start files:** `lab13-ibeam-straight.step`, and for the optional last page `lab13-ibeam-bowed.step`, both in `labs/geometry/` of your course repository.

- No food or drink at the workstations; save to your network home directory or a folder you can find again, not the desktop of a lab machine.

---

## Learning Objectives

By the end of this session you should be able to:

1. Set up an eigenvalue buckling analysis in Ansys Mechanical, with Remote Displacements that act as pins, and read a buckling load from its load multiplier.
2. Check the first buckling load against Euler's formula for two pairs of supports, and use the ratio between them to check the supports.
3. Say which way an I-beam buckles, and why, from its two second moments of area.

---

## Background

_Read before lab._

The beam is 1000 mm long, 20 mm wide and 20 mm deep, with flanges and web 2 mm thick. Its length runs along Z; the web lies in the YZ plane, so the flanges run along X.

![Interactive 3D preview of lab13-ibeam-straight.step](models/lab13-ibeam-straight.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file, not the preview mesh._

---

## Steps in this lab

1. [.](01-pinned-at-both-ends.md){step}
2. [.](02-fixed-free-and-the-mesh-check.md){step}
3. [.](03-optional-the-beam-with-a-bow.md){step}
4. [.](04-upload-report-and-submit.md){step}
5. [.](05-record-your-data.md){step}
6. [.](06-what-to-hand-in.md){step}
