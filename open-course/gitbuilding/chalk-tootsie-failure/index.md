[chalk]:Parts.yaml#Chalk
[Tootsie Rolls]:Parts.yaml#TootsieRolls
[marker]:Parts.yaml#Markers

# Chalk & Tootsie Roll: Brittle vs. Ductile Failure

**Course:** ME EN 372, Machine Design  
**Activity:** 2.2 · Builds: stress and fatigue-life analysis · Shigley [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4), p. 126 (torsion), [§5-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/208[data-uuid-fad1c3aa5578477d8370913b02ff3857]!/4), p. 257 to [§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4), p. 261 and [§5-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/220[data-uuid-9d503cb763314b82989f68b3fc9b0e5c]!/4), p. 274 (ductile and brittle static failure)  
**Duration:** 20 min (whole-lecture demonstration with individual hands-on)  
**Group size:** individual specimens, discuss in pairs

**Does it fit the period?** Budget 5 minutes for each test block, not 3.
In 3 minutes a class of 90 has to receive specimens, grip and fracture two of
them, unwrap a wrapper, inspect and measure a fracture angle, sketch it, and
record it, and some fractures need a second attempt. The step pages budget
4 + 5 + 5 + 5 = 19 min, so call the activity 20 min. If it has to fit 15 min,
run the **torsion test only** and demonstrate bending from the front, rather
than keeping all four blocks and hoping.

## Background: why the failure plane tells a story

Twist a round bar and every point on its surface feels **pure shear**: shear
stress τ on the transverse and longitudinal planes, and, rotate your
viewpoint 45°, principal normal stresses $\sigma_1 = +\tau$ (tension) and
$\sigma_3 = -\tau$ (compression) on the diagonal planes. So one stress state
offers **two candidate planes at once**, a maximum-shear one and a
maximum-tension one. The loading is what puts those two candidates on the
table; **which of them the specimen actually breaks on is decided by the
material**:

- **Brittle** materials (chalk, cast iron, glass) are weakest in **tension**.
  In torsion they fracture along the plane of maximum normal stress. A
  **45° helical surface** spiraling around the stick.
- **Ductile** materials (Tootsie Rolls at room temperature, mild steel) yield
  and fail by **shear**. In torsion they fail on the plane of maximum shear
  stress. A **flat break perpendicular to the axis**.

This is why a cast-iron shaft and a steel shaft that both "failed in torsion"
leave completely different-looking fracture surfaces, and why the surface is
worth reading when you find a broken part.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/6IcgO29wcUk" title="Breaking chalk under tension and torsion" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Breaking chalk under tension and torsion](https://www.youtube.com/watch?v=6IcgO29wcUk). BYU Machine Design.* The exact demo this page walks through, in 21 seconds of our own footage: pulled apart, chalk breaks flat across; twisted, it breaks on a 45° spiral. Both surfaces sit perpendicular to the maximum normal stress.

### More on this

- [A Mamba Taffy breaks flat whether in tension or in torsion](https://www.youtube.com/watch?v=JV3UbXFfEoI). BYU Machine Design: the ductile companion, also our own footage: pulled or twisted, taffy tears flat across, because ductile failure follows maximum shear rather than maximum tension.
- [Understanding Torsion](https://www.youtube.com/watch?v=1YTKedLQOa0). The Efficient Engineer: why a twisted bar carries its maximum tension on a 45° helix, ending at the Mohr's circle argument.
- [Understanding Stress Transformation and Mohr's Circle](https://www.youtube.com/watch?v=_DH3546mSCM). The Efficient Engineer: the transformation that puts the principal stress on the 45° plane.
- [Brittle Failure Demo](https://www.youtube.com/watch?v=NwLUCwd7I04). Mark McGuire: 72-second chalk-style helical fracture, close up.
- [Cast iron torsion, video lab](https://www.youtube.com/watch?v=E1RY7uMI_jE). iSopromat: the same helical break in a real engineering alloy.
- [Principal stresses explained using an experiment (No Math)](https://www.youtube.com/watch?v=s4LfFwCidBc). Solid Mechanics Classroom: principal directions shown physically, no algebra.


## What you will build / measure

Each student marks a stress element on two sticks of [chalk]{Qty: '2 per student', Cat: part}
and two [Tootsie Rolls]{Qty: '2 per student', Cat: part} with a [marker]{Qty: 1, Cat: tool}
(one of each for torsion, one of each for bending),
**predicts** the failure-plane orientation for torsion and for bending, then
twists and bends the specimens and compares the actual fracture surfaces to
the predictions. The learning goal: connect fracture-plane orientation to
**principal-stress-driven** (brittle) vs. **maximum-shear-driven** (ductile)
failure. The physical intuition behind Shigley's [Chapter 5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/204[data-uuid-7394f3027cab4fec84ec887bfdff6d2e]!/4) failure theories.

> **Pure torsion of a round bar:**
>
> $$\tau_{\max} = \frac{T r}{J}$$
>
> where:
>
> - $\tau_{\max}$ = shear stress at the surface (psi)
> - $T$ = applied torque (lb·in)
> - $r$ = outer radius (in)
> - $J$ = polar second moment of area, $\pi d^4 / 32$ for a solid round (in⁴)
>
> On the surface element this pure-shear state gives principal stresses
> $\sigma_1 = +\tau_{\max}$ and $\sigma_3 = -\tau_{\max}$ acting at **45°** to the axis:
> the key geometric fact this whole demo turns on.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 3 of the [everyday-examples guide](../everyday-examples/#3-static-failure-theories-ductile-vs-brittle) collects the ones you already own: static failure theories, ductile against brittle. Photograph what you find and bring it to class.

The same physics turns up in the course's case studies. This one pairs with **the Liberty ship hulls**, steel that tested ductile and split in two in cold water. When we get to it, you will have already held the mechanism in your hands.


## Steps in this guide

1. [.](01-mark-and-predict.md){step}
2. [.](02-torsion-test.md){step}
3. [.](03-bending-test.md){step}
4. [.](04-debrief.md){step}
