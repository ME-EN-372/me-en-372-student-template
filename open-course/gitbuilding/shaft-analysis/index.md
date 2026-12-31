[salvaged shaft]:Parts.yaml#SalvagedShaft
[caliper]:Parts.yaml#Caliper
[worksheet]:Parts.yaml#Worksheet

# Shaft Analysis Case Study: Find the Real Critical Section

**Course:** ME EN 372, Machine Design  
**Activity:** ME.1 · Machine-element weeks (supports stress, failure-theory, joint and method skills) · Shigley [Ch. 7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/234[data-uuid-679da4c52d0b4c5fbdbbf607afe27e8d]!/4)  
**Duration:** 50 min  
**Group size:** teams of 3-4 (one shaft per team)

## Background: where do shafts actually fail?

Many power-transmission shafts carry **bending and torsion at the same
time**, and almost every shaft carries them through **geometric features**, 
shoulders that locate bearings, keyways that drive gears, snap-ring grooves
that retain them. Each feature is a **stress concentration**: the nominal
stress is multiplied by a factor *K*<sub>t</sub> (static, theoretical) or
*K*<sub>f</sub> (fatigue) that can easily be 1.5-3.

So the question this case study asks is which section actually governs, and
the rule is that **the critical section is the one with the lowest combined
fatigue safety factor**, evaluated at every candidate with its own local
diameter, its own local moment and torque, its own endurance limit, and its
own concentration factors. Not the maximum-moment location by default, and
not a geometric feature by default either. A modest moment multiplied by
*K*<sub>f</sub> ≈ 2 at a sharp shoulder often beats the peak moment on a
smooth mid-span, and a large enough moment on a smooth section can win
anyway. Compute all of them and compare.

Your team gets a real [salvaged shaft]{Qty: 1, Cat: part} from a
teardown product, a specified loading scenario, a [caliper]{Qty: 1, Cat: tool},
and a [worksheet]{Qty: 1, Cat: tool} with the *K*<sub>t</sub> chart excerpts.
You will predict, measure, draw the load diagrams, run the numbers, and find
out whether the shaft agrees with you.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/rHcrcP1rI3g" title="Shaft with Keyway Analysis" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Shaft with Keyway Analysis](https://www.youtube.com/watch?v=rHcrcP1rI3g). ME 372 BYU.* A previous run of this course working the exact analysis you are doing: a stepped shaft with a keyway, combined bending and torsion, stress concentration at the step. Same notation, same expectations.

### More on this

- [Key coupling failure between shaft and hub](https://www.youtube.com/watch?v=2ra-CapAQeg). jacques maurel: what a failed key actually looks like.
- [Mechanics of Materials Lesson 22, Stress Concentration](https://www.youtube.com/watch?v=G1Zbzvn7eyg). Jeff Hanson: reading K_t off the charts for steps and grooves.


## What you will build / measure

You will identify the two or three **candidate critical sections** on your
shaft, measure their geometry with calipers, draw the shear (*V*), moment
(*M*), and torque (*T*) diagrams for the given loading, compute the combined
bending, torsion stresses at each candidate section including the fatigue
stress-concentration factor *K*<sub>f</sub>, and estimate the **fatigue
factor of safety** with the **DE-Goodman criterion** (Shigley Eq. 7-8). The
learning goal: internalize that shaft design is a *search over sections*, and
that the search is driven by geometry as much as by the moment diagram.

> **DE-Goodman for a rotating shaft** (Shigley Eq. 7-8, with
> *M*<sub>m</sub> = *T*<sub>a</sub> = 0, steady torque, fully reversed
> bending):  
> 1/*n* = (16 / (π *d*³)) · [ 2 *K*<sub>f</sub> *M*<sub>a</sub> / *S*<sub>e</sub> + √3 · *K*<sub>fs</sub> *T*<sub>m</sub> / *S*<sub>ut</sub> ]  
> where:
> - *n* = fatigue factor of safety at the section
> - *d* = shaft diameter **at that section** (in)
> - *M*<sub>a</sub> = alternating bending moment there (lbf·in), for a rotating shaft under a fixed-direction load, the full local *M*
> - *T*<sub>m</sub> = steady (mean) torque there (lbf·in)
> - *K*<sub>f</sub>, *K*<sub>fs</sub> = fatigue stress-concentration factors in bending and torsion
> - *S*<sub>e</sub> = fully corrected endurance limit; *S*<sub>ut</sub> = ultimate tensile strength


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 8 of the [everyday-examples guide](../everyday-examples/#8-shafts-keys-and-keyways) collects the ones you already own: shafts, keys and keyways. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-prediction.md){step}
2. [.](02-measure-geometry.md){step}
3. [.](03-load-diagrams.md){step}
4. [.](04-stress-and-fatigue.md){step}
5. [.](05-reconciliation.md){step}
