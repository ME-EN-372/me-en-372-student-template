[608 bearing]:Parts.yaml#Bearing608New
[worksheet]:Parts.yaml#Worksheet

# Bearing Inspection & L<sub>10</sub> Life Selection

**Course:** ME EN 372, Machine Design  
**Activity:** ME.5 · Machine elements (rolling-contact bearings) · Shigley [Ch. 11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/382[data-uuid-cd03742325894a9f99a23465808ba031]!/4)  
**Duration:** 50 min  
**Group size:** small-group stations (3-4 students per station)

## Background: bearings die by fatigue, on a schedule you can compute

A rolling-element bearing is the rare machine element that is **selected, not
designed**: manufacturers publish a load rating, and Shigley Ch. 11 teaches
you to convert that rating into a life for *your* load. The core is the
load, life relation for ball bearings:

> **L<sub>10</sub> life (Shigley Eq. 11-1 / 11-3 form):**  *L*<sub>10</sub> = (*C* / *P*)<sup>3</sup> × 10⁶ revolutions  
> where:
> - *L*<sub>10</sub> = the life that **90 %** of a large group of identical bearings will meet or exceed (10 % will have failed by then, bearing life is statistical, not deterministic)
> - *C* = the catalog **basic dynamic load rating**: the load at which L<sub>10</sub> is exactly 10⁶ revolutions
> - *P* = the equivalent radial load actually applied
> - exponent 3 for ball bearings (10/3 for roller bearings)

The cube matters: **halving the load multiplies life by eight.** Rolling
bearings don't wear out the way a shoe sole does, they fail by
rolling-contact **fatigue**, spalling a race after some number of stress
cycles, which is why life is quoted in revolutions and as a percentile.

This session is a prediction, four stations, and a debrief. Do the prediction
at your seat before you pick up a tray. Your group then rotates through
Stations 1 to 3 with the hardware; Station 4, the catalog selection, needs
only its printed catalog page, so you do it at your seats and the class
reconciles selections in the closing debrief. Record everything on the group
[worksheet]{Qty: 1, Cat: tool}. The star specimen is the ordinary
[608 bearing]{Qty: 1, Cat: part} from a skateboard.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/RihQOUNsN9c" title="How do ball bearings work?" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[How do ball bearings work?](https://www.youtube.com/watch?v=RihQOUNsN9c). Design Squad.* Thirty seconds, and it names the four parts you will be pulling apart: inner race, outer race, balls, cage.

### More on this

- [How to 100% diagnose a bad wheel bearing](https://www.youtube.com/watch?v=vJYDGWEwhEk). Way of the Wrench: what a failed bearing sounds and feels like before teardown.


## What you will build / measure

You will (1) identify four bearing types by feel and geometry and match them
to catalog tables with calipers, (2) spin a new and a worn 608 back-to-back
and hear the difference, (3) compute the L<sub>10</sub> life of the 608 from
its printed catalog rating, after first committing to a signed guess of how
many *years* it lasts, and (4) select a bearing from a real catalog page for
a specified load, life, and bore, and defend the choice.

Learning goal: walk the full Ch. 11 arc, hardware → failure mode → life
equation → catalog selection, on bearings you can hold.

## Handling notes

- The worn comparator is salvaged from a bike shop or the course teardown
  supply, and it keeps its label so it cannot migrate back into new stock.
  Do not make one by denting a race in a bench vise: a hardened race can
  crack or let go of a ball.
- Loose balls, needle rollers, and tapered-roller cones roll. Keep bearings
  over the station tray and count the parts against the tray card before
  you rotate stations.
- Spin bearings with fingers, never with compressed air. An air line
  overspeeds an unloaded bearing until it flings a ball.
- Salvaged bearings carry old grease and grit; wipe your hands afterward.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 12 of the [everyday-examples guide](../everyday-examples/#12-rolling-element-and-journal-bearings) collects the ones you already own: rolling-element and journal bearings. Photograph what you find and bring it to class.

The same physics turns up in the course's case studies. This one pairs with **the ISS SARJ bearing**, a race that spalled in orbit because the contact stress was higher than anyone had modeled. When we get to it, you will have already held the mechanism in your hands.


## Steps in this guide

1. [.](01-predict-bearing-life.md){step}
2. [.](02-station-type-id.md){step}
3. [.](03-station-new-vs-worn.md){step}
4. [.](04-station-l10-calculation.md){step}
5. [.](05-station-catalog-selection.md){step}
