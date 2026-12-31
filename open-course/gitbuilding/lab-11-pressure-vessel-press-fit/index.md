# Lab 11: A thick-walled cylinder and a press fit, modeled against hand calculations

**Lab:** 11 of 14  
**Duration:** 50 min: about 15 min on the cylinder, 30 min on the press fit, then saving and uploading  
**Format:** computer lab; pairs at adjacent stations, one report per pair  
**Shigley:** [§3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4) (thick-walled cylinders, p. 138); [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4) (press and shrink fits, p. 144)  
**What to do, why, and what to hand in:** the [Lab 11 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-11/lab-11.html), with the hand calculations and the decision you make. This tutorial has the clicks.

Read the handout before your section meets.


## Watch first (optional)

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/PeBIKPP1KCs" title="ME EN 372 Lab 11 (Stage A): The Arbor Press, 0.015 mm and 16 kN" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 11 (Stage A): The Arbor Press, 0.015 mm and 16 kN](https://www.youtube.com/watch?v=PeBIKPP1KCs). BYU Machine Design.* Every click of a smaller press fit, recorded for an earlier version of this lab that modeled the arbor-press demonstration from class: a 25 mm shaft in a 15 mm long hub, drawn rather than imported. The settings it stresses are the ones the press fit below uses: the 2D analysis type set on the Geometry cell before the geometry is attached, Axisymmetric rather than Plane Stress, the drawn overlap kept, and Nodal Forces switched on so the contact force reaction is not empty.

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/4hFaWZGefxU" title="ME EN 372 Lab 11 (Stage B): Lame to Three Figures, and a Contact Force 8 % Over Hand" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 11 (Stage B): Lame to Three Figures, and a Contact Force 8 % Over Hand](https://www.youtube.com/watch?v=4hFaWZGefxU). BYU Machine Design.* The two models of this lab and their results, from the same earlier version, which held the shaft on both ends. This version holds one end, so your contact pressures near the hub ends will come out about 7 percent lower than the video's, and your total contact force about 4 percent over the hand value rather than 8.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Materials

**Software / accounts:** Ansys Workbench Mechanical (computer-lab image); your course repository, where the start files are in `labs/geometry/`: [`lab11-cylinder-axisym.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab11-cylinder-axisym.step) and [`lab11-pressfit-axisym.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab11-pressfit-axisym.step).

![Interactive 3D preview of lab11-cylinder-axisym.step](models/lab11-cylinder-axisym.glb)

_The cylinder's half-section. Drag to rotate, scroll to zoom. The model really is this flat: the analysis is two-dimensional. For Ansys, use the STEP file linked above, not the preview mesh._

![Interactive 3D preview of lab11-pressfit-axisym.step](models/lab11-pressfit-axisym.glb)

_The press fit's half-section, the shaft and the hub. Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

Save to your network home directory or a folder you can find again, not the desktop of a lab machine, and save the cylinder before starting the press fit.

---

## Steps in this lab

1. [.](01-the-thick-walled-cylinder.md){step}
2. [.](02-the-press-fit.md){step}
3. [.](03-upload-report-and-submit.md){step}
4. [.](04-record-your-data.md){step}
5. [.](05-what-to-hand-in.md){step}
