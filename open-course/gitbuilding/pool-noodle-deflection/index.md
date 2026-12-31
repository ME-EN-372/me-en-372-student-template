# Pool Noodle Deflection Shapes: Boundary Conditions You Can See

**Course:** ME EN 372, Machine Design  
**Activity:** 3.1 · Builds: deflection estimates · Shigley [§4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4) to [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), Table A-9  
**Duration:** 15 min (whole-lecture demonstration)  
**Group size:** whole class (instructor demonstrates; every student commits a prediction first)

## Background: why sketch the deflected shape?

Before you can *calculate* a beam deflection you have to know what the
deflected shape *looks like*, where the beam curves, where it stays straight,
and what the **boundary conditions** force it to do at each support. Every
formula in Shigley's Table A-9 is just the integral of

$$E I \frac{d^2 y}{dx^2} = M(x)$$

with the constants of integration pinned down by the support conditions:

- a **simple (pinned/roller) support** forces $y = 0$ and leaves rotation
  free. The slope there is whatever the rest of the problem makes it, and in
  a symmetric center-loaded span it is nonzero at both ends;
- a **fixed (clamped) support** forces $y = 0$ **and** $dy/dx = 0$;
- a **free end** puts no condition on *y* at all. Instead the internal moment
  and shear at that end must match whatever is applied there. On an
  **unloaded** free end both are zero; on the **tip-loaded** cantilever below,
  the moment is still zero but the shear equals the applied load *P*, because
  the beam has to carry that load back to the wall. "Free end" is not the
  same as "nothing happens there": the equations you write down change
  depending on whether a load is hanging on it.

Those formulas also come with conditions: small rotations and small
deflections, linear elastic material, a prismatic member with constant *E*
and *I*, plane sections staying plane, and shear deformation neglected. The
demonstration below sits close to the edge of several of them.

A pool noodle is a beam with such a low *E I* that a single water bottle
produces deflections you can see from the back row. In this demonstration the
instructor builds a cantilever, a simply-supported beam, and a fixed-fixed
beam out of pool noodles, and **you sketch your predicted deflected shape
before each one is loaded**. The goal is the physical intuition, end slopes,
curvature, inflection points. That makes the Table A-9 formulas (and
superposition of them) feel obvious instead of memorized.

**Treat the numbers as a demonstration of the trend, not as data.** Foam
creeps, a soft cylinder flattens where the clip grips it, which changes *I*
locally, and a noodle sags under its own weight before any bottle is hung on
it. The shapes are the point; the ratios come out in the right direction and
in roughly the right size, which is all this apparatus can honestly claim.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/MvBqCeZllpQ?end=480" title="Understanding the Deflection of Beams" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Understanding the Deflection of Beams](https://www.youtube.com/watch?v=MvBqCeZllpQ). The Efficient Engineer.* Watch the first eight minutes: it walks the same support-condition-changes-the-shape story you are about to produce by hand, including why the boundary conditions set the curve, not just the magnitude. *(The embed stops at 8:00.)*

### More on this

- [Deflection of Beams and Cantilevers Kit (ES4)](https://www.youtube.com/watch?v=-vyxolj-pCU). TecQuipment: the instrumented version of the same experiment.


## What you will build / measure

The instructor will set up three classic support conditions on pool noodles, 
**cantilever with an end load**, **simply supported with a center load**, and
**fixed-fixed with an offset load**, plus a quick superposition finale.
Students commit to a predicted shape sketch before each demo, then compare
against the real deflected noodle. Two quick ruler measurements (doubling the
load; halving the clear span) verify the two headline scalings of beam theory:
$\delta \propto P$ and $\delta \propto L^3$.

**Learning goal:** given any support condition and load, sketch a correct
deflected shape (correct end slopes, curvature direction, and inflection
points) and state how deflection scales with *P*, *L*, *E*, and *I*.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 2 of the [everyday-examples guide](../everyday-examples/#2-stress-strain-and-deflection) collects the ones you already own: stress, strain and deflection. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-prep-and-predictions.md){step}
2. [.](02-demo-cantilever.md){step}
3. [.](03-demo-simply-supported.md){step}
4. [.](04-demo-fixed-fixed-superposition.md){step}
