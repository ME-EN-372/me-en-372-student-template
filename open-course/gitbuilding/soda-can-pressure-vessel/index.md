[soda can]:Parts.yaml#SodaCan
[strain gauge]:Parts.yaml#StrainGauge

# Soda Can Pressure Vessel: Strain-Gauge Verification of the 2:1 Hoop-to-Axial Ratio

**Course:** ME EN 372, Machine Design  
**Activity:** 5.1 · Builds: vessel, fit and bolt analysis · Shigley [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) to [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4), [§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4)  
**Duration:** 40 min  
**Group size:** teams of 3-4

## Background: a pressure vessel you can buy for 56 cents

An unopened [soda can]{Qty: 1, Cat: part} is a genuine thin-walled pressure
vessel: carbonation pressurizes it to roughly **30-45 psig**, and that internal
pressure is why a wall only ~0.004 in thick feels rigid. Thin-wall theory makes
a famously clean prediction about the stress state in the wall:

> **Thin-walled cylinder equations:**  
> σ<sub>h</sub> = *p r* / *t*  (hoop / circumferential stress)  
> σ<sub>a</sub> = *p r* / (2 *t*)  (axial / longitudinal stress)  
> where:
> - *p* = internal gauge pressure (psi)
> - *r* = mean radius of the cylinder (in); ≈ 1.3 in for a 12 oz can
> - *t* = wall thickness (in); ≈ 0.004 in for the sidewall
> - so **σ<sub>h</sub> / σ<sub>a</sub> = 2 exactly**, independent of *p*, *r*, and *t*

That 2:1 ratio is why cylindrical vessels split along their length (hoop
stress fails first), why sausages split lengthwise on the grill, and why the
can's sidewall is its thinnest section. In this activity you will bond a
[strain gauge]{Qty: 2, Cat: part} pair (or a 0°/90° rosette) to a can, open
the tab to release the pressure, and use the measured **strain change** to
back-calculate the internal pressure and verify the 2:1 stress ratio
experimentally.

- engineerguy, *"The Engineering of the Aluminum Beverage Can"* (why the can
  is shaped the way it is; a real-world thin-walled pressure vessel).
- The Efficient Engineer, *"Stress Concentrations"* (context for joint and vessel stress
  analysis).


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/FctNJMVfRKo" title="Hoop stress in a thin walled cylinder" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Hoop stress in a thin walled cylinder](https://www.youtube.com/watch?v=FctNJMVfRKo). Alex Glover.* Seventy-six seconds for the result you will verify with a can and a rule: hoop stress is twice longitudinal stress, which is why cylinders split along their length and not around their circumference.

### More on this

- [Stress Analysis of Thin Walled Pressure Vessel](https://www.youtube.com/watch?v=U0c9vzkW1to). Micro-Measurements: strain-gauged version of the same measurement.
- [What is the pressure inside of a soda can?](https://www.youtube.com/watch?v=Yn_aCIvjChE). Curious Scientist: an actual measurement of the internal pressure you assume.
- [Popping a Thin-Walled Cylindrical Pressure Vessel](https://www.youtube.com/watch?v=PiHdpIdFpuA). Julia Hsu: the failure, in one minute.


## What you will build / measure

You will instrument an unopened can with hoop- and axial-direction strain
gauges, record the gauge readings before and after opening the tab, and
convert the strain **change** into stress via plane-stress Hooke's law. From
the hoop reading you will back-calculate the can's internal pressure; from the
pair you will compute the measured hoop-to-axial **stress** ratio and compare
it to the theoretical 2:1. Along the way you will discover a common trap: the
**strain** ratio is *not* 2:1, Poisson coupling makes it ≈ 5:1. And sorting
that out is the heart of the learning goal.

Use the can exactly as it comes: room temperature and undented. A can that
has been warmed, shaken, or dropped goes in the recycling rather than on the
station, because it is outside the condition the pressure numbers assume.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 6 of the [everyday-examples guide](../everyday-examples/#6-pressure-vessels-thin-walled) collects the ones you already own: pressure vessels. Photograph what you find and bring it to class.

The same physics turns up in the course's case studies. This one pairs with **the de Havilland Comet**, fuselages that cracked from the corners of nearly square windows. When we get to it, you will have already held the mechanism in your hands.


## Steps in this guide

1. [.](01-warm-up.md){step}
2. [.](02-mount-gauges.md){step}
3. [.](03-release-and-record.md){step}
4. [.](04-analysis.md){step}
