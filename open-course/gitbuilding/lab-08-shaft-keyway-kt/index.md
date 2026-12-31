# Lab 8: A shaft keyseat, its stress-concentration factor from a model and from a table

**Lab:** 8 of 14  
**Duration:** 50 min  
**Format:** computer lab; pairs at adjacent stations, one report per pair  
**Shigley:** [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) (stress concentration, p. 136); [§7-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4) (shaft design for stress, p. 392); [§7-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/292[data-uuid-78f572c089ae481db53414e8770087c4]!/4) (keys, p. 412); [§6-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4) (notch sensitivity, p. 332)  
**Handout:** the hand calculations to work before the session, the decision you make and what to hand in are in the [Lab 8 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-08/lab-8.html). This tutorial has the clicks.


## Watch (optional)

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/2GMW66gFWfc" title="ME EN 372 Lab 8 (Stage B): A Keyseat Kt, and the Rung That Says You Are Converged" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 8 (Stage B): A Keyseat Kt, and the Rung That Says You Are Converged](https://www.youtube.com/watch?v=2GMW66gFWfc). BYU Machine Design.* This model's fillet refined on screen, from a 3 mm mesh to 0.30 and 0.20 mm, with $K_{ts}$ read at each size and set beside the chart's value, and the stress away from the keyseat checked against the hand value. It was recorded when the keyseat was the second stage of the lab.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## The model

Ansys Workbench (Mechanical), with the start file
[`lab08-keyseat-shaft.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-keyseat-shaft.step),
which is also in `labs/geometry/` of your course repository.

![Interactive 3D preview of lab08-keyseat-shaft.step](models/lab08-keyseat-shaft.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

| Item | Value |
|---|---|
| Shaft | 32 mm diameter for 50 mm (the fixed end), then 25 mm diameter for 100 mm; 150 mm long |
| The step | a 2 mm round on its outside edge; the inside corner, where the step meets the 25 mm section, is sharp |
| Keyseat (end-milled) | 8 mm wide, 4 mm deep and 32 mm long with rounded ends, centered 50 mm from the free end |
| Fillets in the keyseat's floor | $r = 0.5$ mm, so $r/d = 0.02$ |
| Load | $T = 60$ N m, a Moment on the 25 mm end face |
| Support | Fixed Support on the 32 mm end face, 84 mm from the keyseat |
| Material | Structural Steel, $E = 200$ GPa, $\nu = 0.3$; $S_{ut} = 600$ MPa for the notch sensitivity |

---

## Steps in this lab

1. [.](01-build-the-keyseat-model.md){step}
2. [.](02-refine-the-fillet-and-read-the-peak.md){step}
3. [.](03-upload-report-and-submit.md){step}
4. [.](04-record-your-data.md){step}
5. [.](05-what-to-hand-in.md){step}
