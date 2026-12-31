[pegboard panel]:Parts.yaml#PegboardPanel
[shock cord]:Parts.yaml#ShockCord
[printed support set]:Parts.yaml#PrintedSupports

# Statics Modeling Kit (3D-Printed): Building Free-Body Diagrams You Can Touch

**Course:** ME EN 372, Machine Design  
**Activity:** 1.3 · Builds: free-body and shear-moment skills · Shigley [§3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4) to [§3-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/128[data-uuid-f35a675932634df49c4b9921201b31d8]!/4), [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4)  
**Duration:** 50 min  
**Group size:** teams of 3-4

## Background

The hardest part of a free-body diagram isn't the algebra. It's deciding
**what each support can and cannot do**. A pin resists translation but not
rotation; a roller resists only one direction; a ball-and-socket kills three
translations but no rotations. In a textbook these are memorized symbol rules. In
this kit they are *physical objects*: 3D-printed supports you can wiggle to
feel exactly which motions are blocked, on a wall of
[pegboard panel]{Qty: 3, Cat: part}s where stretched [shock cord]{Qty: 1, Cat: part}
segments *are* the force vectors, direction along the cord, magnitude in
the stretch you feel between your fingers.

Classroom studies of this kit (Davishahl et al., 2018 & 2020) found gains on
concept-driven FBD sub-metrics. One pin-reaction sub-metric improved from
43 % to 79 %. And strongly positive student feedback, especially crediting
the manipulatives for 3D support reactions. (Overall FBD error-rate changes
were not statistically significant across the small cohorts, so treat the
kit as intuition-building alongside, not instead of, worked problems.)


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/C-FEVzI8oe8?end=400" title="Understanding Shear Force and Bending Moment Diagrams" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Understanding Shear Force and Bending Moment Diagrams](https://www.youtube.com/watch?v=C-FEVzI8oe8). The Efficient Engineer.* The reaction-then-cut sequence in the first six minutes is exactly the workflow the printed kit is meant to make physical. *(The embed stops at 6:40.)*

### More on this

- [How to Draw Shear Force and Moment Diagrams](https://www.youtube.com/watch?v=nkynrDINPic). Question Solutions: worked examples with every step written out.


## What you will build / measure

Working through three escalating problems, your team will build each loading
scenario physically with the [printed support set]{Qty: 1, Cat: part} and
shock-cord force vectors, *feel* which motions each support constrains, draw
the corresponding FBD in dry-erase marker directly beside the model, and
solve for the reactions, checking every computed reaction against the
direction and relative stretch of the cords holding the model in
equilibrium. The learning goal: **choose the right reaction set for any
support, in 2D and 3D, because you have felt what each one constrains.**

> **The bookkeeping you are practicing:** equilibrium gives
> Σ*F*<sub>x</sub> = Σ*F*<sub>y</sub> = Σ*F*<sub>z</sub> = 0 and
> Σ*M*<sub>x</sub> = Σ*M*<sub>y</sub> = Σ*M*<sub>z</sub> = 0, 
> up to six equations. Each support contributes unknowns equal to the
> motions it blocks. Count unknowns vs. equations *before* solving:
> matched → statically determinate; too many → indeterminate; too few →
> a mechanism that will sag when you let go (the kit shows you this one
> instantly).


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 1 of the [everyday-examples guide](../everyday-examples/#1-free-body-and-shear-moment-diagrams) collects the ones you already own: free-body and shear-moment diagrams. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-kit-orientation.md){step}
2. [.](02-problem-1-2d-beam.md){step}
3. [.](03-problem-2-3d-ball-socket.md){step}
4. [.](04-problem-3-two-three-force.md){step}
5. [.](05-wrap-up.md){step}
