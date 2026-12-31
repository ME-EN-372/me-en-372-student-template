[arbor press]:Parts.yaml#ArborPress
[dowel pin]:Parts.yaml#DowelPins
[PVC hub]:Parts.yaml#PVCHub

# Press Fit Demonstration: Interference, Interface Pressure, and Assembly Force

**Course:** ME EN 372, Machine Design  
**Activity:** 5.3 · Builds: vessel, fit and bolt analysis · Shigley [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4), [§7-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4)  
**Duration:** 20 min (whole-lecture demonstration)  
**Group size:** whole class (instructor demonstrates; every student predicts)

## Background: joining parts with nothing but stress

A **press fit** (interference fit) joins a shaft and hub with no threads, no
keys, no adhesive. The pin is a thousandth or two *larger* than the hole,
and forcing them together generates an interface pressure that grips by
friction alone. Bearing races, gear hubs, bushings, and dowel-pinned
locating features all rely on it. The analysis is thick-walled pressure
vessel (Lamé) theory turned inside out: the "pressure" is created by the
misfit itself.

> **Interface pressure for a solid pin in a hub** (pin diameter *d*, hub
> outer diameter *d*<sub>o</sub>, diametral interference δ):
>
> *p* = δ / ( *d* [ (1/*E*<sub>h</sub>)((*d*<sub>o</sub>² + *d*²)/(*d*<sub>o</sub>² − *d*²) + ν<sub>h</sub>) + (1/*E*<sub>p</sub>)(1 − ν<sub>p</sub>) ] )
>
> **Axial press force** to assemble (or extract) over engagement length *L*
> with friction coefficient *f*:
>
> *F* = *f p* π *d L*
>
> where subscript *h* = hub material, *p* = pin material. For a steel pin in
> a soft hub, the pin term is negligible. The *hub* does almost all the
> stretching.

This is a **Predict-Observe-Reflect** demonstration: every student computes
the expected press force *before* the instructor presses a
[dowel pin]{Qty: 1, Cat: part} into a [PVC hub]{Qty: 1, Cat: part} on the
[arbor press]{Qty: 1, Cat: tool}, then the class compares the measured force
against the predictions.

**What the comparison establishes, and what it does not.** A press force that
lands near the prediction says the Lamé chain (interference to pressure to
friction force) describes this joint under a slow, room-temperature,
single-assembly push. It says nothing about whether the joint would hold in
service: it does not cover relaxation of the PVC over hours or days, thermal
expansion mismatch, repeated assembly wearing the bore, fatigue of the hub
under a cyclic torque, or the sensitivity of the whole thing to the two
caliper readings that produced δ. Those are the reasons real press fits get a
key, a shoulder, or an adhesive as a backup torque path.

- The Efficient Engineer, *"Stress Concentrations"* (context for fits and joints).
- Vishay Micro-Measurements, photoelasticity demonstrations (search the
  publisher name on YouTube) to *see* the hoop-stress field a fit like this
  creates.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/2429BVMrZ4A" title="Fits and Tolerances: How to Design Stuff that Fits Together" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Fits and Tolerances: How to Design Stuff that Fits Together](https://www.youtube.com/watch?v=2429BVMrZ4A). tarkka.* Where interference actually comes from: nominal size, tolerance class, and the few thousandths that separate a slip fit from the press fit you are about to push together.

### More on this

- [Shaft Tolerances & Fits](https://www.youtube.com/watch?v=V9NP5_TiU8U). MISUMI USA: reading a fit table the way industry writes it.
- [Heat shrink fitting](https://www.youtube.com/watch?v=0xvqM4bzIEg). MarineShaft: thermal assembly of a large interference fit.
- [Shrink-Fitting](https://www.youtube.com/watch?v=TL7GPJrplhU). Topeka Foundry and Iron Works: the same trick in a smaller shop.


## What you will build / measure

You (collectively) will measure pin and bore diameters to establish the
interference δ, predict the interface pressure and press force from
thick-wall theory, then measure the actual press-in and press-out forces via
the arbor-press handle and a spring scale. The learning goal: interference
fits are *designed by stress analysis*, the grip force is exquisitely
sensitive to δ (a difference of two nearly-equal measurements), and friction
enters only at the last step, separating what the fit *is* (pressure) from
what it *does* (transmit force).


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 7 of the [everyday-examples guide](../everyday-examples/#7-press-fits-and-interference-fits) collects the ones you already own: press fits and interference fits. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-measure-interference.md){step}
2. [.](02-predict-press-force.md){step}
3. [.](03-press-in.md){step}
4. [.](04-extract-and-discuss.md){step}
