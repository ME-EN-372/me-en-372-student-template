# Lab 12: A bolted joint under preload, and the share of an external load the bolt carries

**Lab:** 12 of 14  
**Duration:** 50 min  
**Format:** computer lab; pairs at adjacent stations, one report per pair  
**Shigley:** [§8-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/306[data-uuid-1e41c714a81b48f8b511f205c8c0b2ec]!/4) (bolt stiffness, p. 448), [§8-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/308[data-uuid-1e98eb2c914445f79c3cdf6b5b4e26bd]!/4) (member stiffness, p. 451) and [§8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4) (the external load, p. 459)  
**Deliverable:** the purpose, the hand calculations, the decision you make and what to hand in are in the [Lab 12 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-12/lab-12.html); this tutorial has the clicks.

> *A preloaded bolt does not feel the whole of a load that pulls its joint apart. This lab builds the joint in Ansys, applies the preload, pulls the plates apart in steps, and reads how much of the load reaches the bolt.*

Read this page and watch the video before your section meets.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/JA4tHRAp6wg" title="Lab 12 Walkthrough" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Lab 12 walkthrough](https://youtu.be/JA4tHRAp6wg) (4 min). BYU Machine Design.* A teaching assistant imports this start file, puts a 10 kN Bolt Pretension on the shank, meshes at Resolution 5, holds the model with a fixed support, solves, and cuts a section plane through the middle of the bolt to show the stress inside it. This lab uses the same steps with a 26.1 kN preload, frictional contact between the plates and no fixed support, then pulls the plates apart in steps.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Software and start file

**Software:** Ansys Workbench, with Mechanical for the setup and the solve; GitHub access for the upload.

**Start file:** [`labs/geometry/lab12-bolted-joint.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab12-bolted-joint.step), already in your course repository: two steel plates 100 by 60 by 12 mm with 11 mm clearance holes, and an M10 bolt drawn as a plain 10 mm rod with a cylindrical head and nut 16 mm across and 8 mm thick (no threads). Each plate's outer face and its face at the interface are split into three faces at diameters of 16 mm and 30 mm, so the external load can be put on any of them and the contact pressure can be read against the two circles.

![Interactive 3D preview of lab12-bolted-joint.step](models/lab12-bolted-joint.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

![Bolted-joint cross-section: torque, preload, and the clamped members](figures/bolted-joint-torque-tension.svg)

*Course drawing.*

---

## Background

_Read before lab._

While the plates stay in contact, an external load $P$ that pulls them apart splits between the bolt and the plates in proportion to their stiffnesses. The bolt's force rises from the preload $F_i$ by $C P$, and the plates' clamping force falls by $(1 - C) P$, with the joint constant $C = k_b/(k_b + k_m)$ ([Shigley §8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4), p. 459). The plates are much stiffer than the bolt, so the bolt feels only a fraction of $P$ until the plates separate. The hand calculations, and the decision about where the external load goes, are in the [Lab 12 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-12/lab-12.html).

---

## Steps in this lab

1. [.](01-build-the-joint-and-apply-the-preload.md){step}
2. [.](02-pull-the-plates-apart-in-steps.md){step}
3. [.](03-upload-report-and-submit.md){step}
4. [.](04-record-your-data.md){step}
5. [.](05-what-to-hand-in.md){step}
