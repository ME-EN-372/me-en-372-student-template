# Bending Beam Kit: Boundary Conditions with Spreadsheet Verification

**Course:** ME EN 372, Machine Design  
**Activity:** 3.3 · Builds: deflection estimates · Shigley [§4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4) to [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), Table A-9  
**Duration:** 50 min  
**Group size:** teams of 3-4, one kit per team

**If time runs short, protect the measurement runs.** The six runs need the
kit in front of you and cannot be shortened without dropping a configuration.
The analysis can leave the room with you, so finish A-1 to A-4 as homework if
you have to.

## Background: the boundary condition is half the answer

Two beams of identical material, section, span, and load can differ in
stiffness by **16×**. The entire difference lives in how the ends are
held. This lab gives you a purpose-built kit whose supports reconfigure in
seconds between three classic conditions:

| Configuration | End A | End B | Deflection at the load (center/tip load) |
|---|---|---|---|
| **Simply supported** | pinned | roller | $\delta = \frac{P L^3}{48 E I}$ |
| **Cantilever** | clamped | free | $\delta = \frac{P L^3}{3 E I}$ |
| **Propped cantilever** | clamped | roller | $\delta = \frac{7 P L^3}{768 E I}$ |

You will measure all three configurations twice, once with a **stiff**
polymer beam and once with a **flexible** one, reading deflection at **two
stations** each time, then feed every number into a matched spreadsheet that
implements the beam-theory formulas. The spreadsheet is the point: linking a
physical measurement to a live calculation is how practicing engineers
actually verify deflection models, and it exposes the whole chain
**load → shear → moment → curvature → slope → deflection** as columns you
can inspect.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/MvBqCeZllpQ" title="Understanding the Deflection of Beams" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Understanding the Deflection of Beams](https://www.youtube.com/watch?v=MvBqCeZllpQ). The Efficient Engineer.* Every closed-form case your spreadsheet hard-codes is derived here. Watch it once so you know where the formulas in column D come from.

### More on this

- [Understanding Shear Force and Bending Moment Diagrams](https://www.youtube.com/watch?v=C-FEVzI8oe8). The Efficient Engineer: the M(x) your integration starts from.


## What you will build / measure

One bench kit: an aluminum channel base, bolt-on supports (clamped, pinned,
roller), a polymer beam, two dial gauges, and a hanging weight. Six
measurement runs (3 configurations × 2 beams), two gauge readings each, 
twelve numbers total, then spreadsheet verification and error analysis.

**Learning goal:** predict the deflection of a beam under any of the three
support conditions within ~10-15 %, and explain every residual error with a
physical mechanism rather than "human error."

## Kit notes

- Compute the predicted deflection from your own measured *b* and *h* before
  every run, and halve the load if it comes out over the 0.8 in working
  limit. The gauges have 1.0 in of travel, and past it a gauge stops moving
  while still displaying a number.
- Unload before loosening a clamp or changing configuration, and lift the
  gauges clear first. A beam that springs up bends the gauge racks, and a
  bent rack reads wrong rather than looking broken.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 2 of the [everyday-examples guide](../everyday-examples/#2-stress-strain-and-deflection) collects the ones you already own: stress, strain and deflection. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-setup-first-configuration.md){step}
2. [.](02-series-1-stiff-beam.md){step}
3. [.](03-series-2-flexible-beam.md){step}
4. [.](04-spreadsheet-verification.md){step}
