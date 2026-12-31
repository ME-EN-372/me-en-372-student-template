# Four-Part Beam Deflection Lab: Load, Span, Section, Material

**Course:** ME EN 372, Machine Design  
**Activity:** 3.2 · Builds: deflection estimates · Shigley [§4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4) to [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), Table A-9  
**Duration:** 55 min  
**Group size:** teams of 3-4 (4-8 stations)

**Do step 1 before you come.** The predictions are made alone at a desk and
need no hardware, and the session assumes they are done when you arrive. If
time runs short at the bench, finish part A of step 5 as homework; the team
debrief at the end of step 5 happens in the room, together.

**Where this sits in the course.** The theory here is the deflection unit, taught in
Lectures 11 to 15 and certified on Exam 1. If you do this lab before those
lectures, take δ = *P L*³/(48 *E I*) as given: it is handed to you ready to
use, and the derivation comes later in the course.

## Background: one formula, four knobs

For a simply supported beam with a concentrated load *P* at midspan, beam
theory gives the midspan deflection

$$\delta = \frac{P L^3}{48 E I}$$

> where:
> - *P* = applied center load (lb)
> - *L* = span between supports (in)
> - *E* = Young's modulus of the beam material (psi)
> - *I* = second moment of area of the cross-section about the bending axis
>   (in⁴); for a rectangle of width *b* and depth *h*, *I* = *b h*³ / 12

That formula has four inputs you can change: load, span, section geometry, and
material. This lab changes them one at a time, in four sequential experiments
on the same station, so you can *measure* the exponents instead of taking them
on faith:

1. **Experiment 1, Load:** vary *P*, hold everything else. (Expect linear.)
2. **Experiment 2, Span:** vary *L*. (Expect cubic.)
3. **Experiment 3, Section:** same basswood, flat vs. on-edge vs. I-beam.
   (Almost all the change is in *I*.)
4. **Experiment 4, Material:** basswood vs. aluminum vs. steel. (Mostly *E*,
   but check *I* rather than assuming it.)

Two cautions about reading the results, both of which the experiments will
show you if you look:

- **The inputs are not as independent as the formula makes them look.** *I*
  and the section geometry are the same thing. Changing the span changes what
  boundary condition is realistic and how much load the beam will take. And
  in Experiment 4 the aluminum and steel bars are only *nominally* the same
  section: their thicknesses differ by a mil or two, and *h* enters *I* cubed,
  so a small geometry difference contaminates what looks like a pure
  material comparison. That is why you measure every specimen rather than
  reading its dimensions off the label.
- **What you are measuring is local scaling**, valid while the beam stays
  linear-elastic and the deflections stay small. Ranking the four inputs by
  "leverage" is only meaningful once you also say what range each one can
  realistically move over in a real design. Doubling *E* means changing
  material and cost; doubling *h* may be free.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/MvBqCeZllpQ" title="Understanding the Deflection of Beams" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Understanding the Deflection of Beams](https://www.youtube.com/watch?v=MvBqCeZllpQ). The Efficient Engineer.* The superposition and boundary-condition reasoning here is the analytical half of this lab. Watch it before you take the first dial indicator reading so your prediction is genuinely a prediction.

### More on this

- [Deflection of Beams and Cantilevers Kit (ES4)](https://www.youtube.com/watch?v=-vyxolj-pCU). TecQuipment: commercial rig running the four cases you will test.


## What you will build / measure

Each team sets up one bench station: a base board, two knife-edge support
blocks, a rigid stand carrying a dial gauge that reads midspan deflection to
0.001 in, and a hanger for calibrated weights. You will take **11 new
readings** across the four experiments and analyze **13 configurations**, the
difference being that Experiment 2 and Experiment 3 each reuse the 24 in flat
basswood value you already recorded in Experiment 1 rather than repeating it.
You then compare every one to δ = *P L*³/(48 *E I*).

**Learning goal:** predict beam deflection to within the accuracy your own
inputs allow, and say which of *P*, *L*, *E* and *I* gives the most stiffness
per unit of change, citing a measured ratio from your own tables for each.

**On that accuracy.** Do not expect the textbook 10 %. Two error sources here
are larger than that and are worth naming before you start:

- **Handbook *E* for basswood is not your stick's *E*.** Natural material
  varies with grain and moisture, and ±20 % is ordinary. This is why A-4 asks
  you to back out *E* from your own data instead of trusting the handbook.
- **The dial gauge pushes back.** Its plunger spring applies roughly 0.2 lb,
  which is about 18 % of the 500 g load and most of a 100 g one. Zeroing
  removes the constant part of that, but the spring force still changes as the
  plunger extends, so the residual is a systematic error you cannot zero out.
  It matters most for the lightest loads on the most flexible specimens.
  Experiment 1's lowest one or two points are the least trustworthy in the
  lab, which is exactly the sort of thing worth knowing about your own
  instrument.

## Kit notes

- Add and remove masses gently, and take the hanger and masses off before
  moving a support; Experiment 2 changes the span three times, and each
  change starts with an empty beam.
- Never let a beam spring up into the dial-gauge plunger. Unload gently and
  lift the gauge clear before you move a specimen; a bent rack reads wrong
  without looking broken.
- Do not steady an on-edge beam with a fingertip. The guide slots in the
  printed blocks provide the lateral restraint Experiment 3 needs, and a
  finger on the beam is a load you cannot measure.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 2 of the [everyday-examples guide](../everyday-examples/#2-stress-strain-and-deflection) collects the ones you already own: stress, strain and deflection. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-warm-up-predictions.md){step}
2. [.](02-station-setup.md){step}
3. [.](03-experiments-1-2-load-span.md){step}
4. [.](04-experiments-3-4-section-material.md){step}
5. [.](05-analysis-debrief.md){step}
