[SolidWorks workstation]:Parts.yaml#SolidWorksWorkstation
[pre-built model]:Parts.yaml#PrebuiltModel
[guided worksheet]:Parts.yaml#GuidedWorksheet

# SolidWorks Pre-Built Model Exploration: Turning FEA Knobs

**Course:** ME EN 372, Machine Design  
**Activity:** 7.2 · Builds: defensible finite element analysis · Shigley [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), Fig. A-15-6, Table A-9, Ch. 19  
**Duration:** 50 min (5 intro · 10 load variation · 10 fillet variation · 10 boundary conditions · 10 mesh convergence · 5 discussion)  
**Group size:** teams of 2-3 at one [SolidWorks workstation]{Qty: 1, Cat: tool}

## Background

The steep part of the FEA learning curve is *building* models, sketching,
mating, meshing, debugging license errors. And none of that is the
engineering. In this activity the model is already built for you: a
[pre-built model]{Qty: 1, Cat: tool} of a stepped, filleted cantilever with a
**fully defined SolidWorks Simulation study** that runs on the first click.
Your job is the part that *is* engineering: change one thing at a time
(load, fillet radius, boundary conditions, mesh), **predict the effect by
hand before each run**, and reconcile prediction with result.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/CQ9Dff4TOfs" title="Introduction to Simulations (FEA)" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Introduction to Simulations (FEA)](https://www.youtube.com/watch?v=CQ9Dff4TOfs). SolidWorks With Aryan.* A guided run through the SolidWorks Simulation workflow, geometry, material, fixtures, loads, mesh, results, in the order this tutorial walks you through it.

### More on this

- [Understanding the Finite Element Method](https://www.youtube.com/watch?v=GHjopp47vvQ). The Efficient Engineer: the theory under the buttons.


## What you will build / measure

You will run four controlled experiments *on a simulation*: verify baseline
stress against σ = *M c* / *I*, confirm linear scaling with load, extract the
stress-concentration factor from three fillet radii and compare to Shigley
Fig. A-15-6, watch boundary conditions redistribute an entire moment
diagram, and demonstrate mesh convergence of a peak stress. The learning
goal: *use commercial FEA software … and demonstrate decision making
using FEA results*. Here, learning **which knob changed the answer and
whether the change is physics or artifact**.

Every variation uses the same predict-then-run ritual on the
[guided worksheet]{Qty: 1, Cat: tool}: write the predicted number, run, record,
explain the gap. No prediction, no click.

## Steps in this guide

1. [.](01-tour-and-baseline.md){step}
2. [.](02-vary-the-load.md){step}
3. [.](03-vary-the-fillet.md){step}
4. [.](04-vary-boundary-conditions.md){step}
5. [.](05-mesh-convergence-and-discussion.md){step}

---

**Optional extension:** the
<a href="/fea-validation-project/">3D-Printed FEA Validation
Mini-Project</a> prints this same bracket geometry so you can load it
physically and compare measured deflection to the FEA prediction.
