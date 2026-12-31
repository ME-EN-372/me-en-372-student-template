[drill gearbox]:Parts.yaml#DrillGearbox
[worm gearbox]:Parts.yaml#WormGearbox
[worksheet]:Parts.yaml#Worksheet
[safety glasses]:Parts.yaml#SafetyGlasses

# Gear Teardown, Ratio & AGMA Force Analysis

**Course:** ME EN 372, Machine Design  
**Activity:** ME.6 · Machine elements (gears) · Shigley [Ch. 13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/444[data-uuid-d6fe9f4dcbc44b2e83dbbd997235627b]!/4)-14  
**Duration:** 55 min, or 50 min with the reconciliation moved. See the
arithmetic below.  
**Group size:** small-group stations (3-4 students per station)

**Does it fit the period?** Not as four rotating stations, and the failure is
in two places at once:

- **The sum leaves no slack.** 5 + 8 + 12 + 12 + 13 = **50 min**, which is
  exactly the block, before any transition between stations, any setup, any
  cleanup, or any team that runs long. Four rotations means three transitions,
  and with trays of loose gears to count in and out those are a minute each at
  best.
- **Unequal stations cannot rotate.** A rotation slot has to be as long as the
  slowest station, so four slots of 13 min is **52 min** of station time on
  its own, before the 5 min prediction.

Run it this way instead:

- **The prediction (5 min) is done at seats** before anyone collects a tray.
- **Level the four stations onto a 10 min slot**, which is 40 min plus three
  1 min transitions, so 43 min. Stations 1 and 2 fit comfortably; Stations 3
  and 4 lose 2 to 3 min each, so their station cards carry a **required core**
  and a clearly marked optional part (the *K*<sub>v</sub> correction at
  Station 4 is the natural thing to cut).
- **The 5 min reconciliation is a whole-class debrief** at the end, not part
  of Station 4.

Total: 5 + 43 + 5 = **53 min**, which needs a 55 min block. To fit 50, assign
the Station 4 arithmetic as homework and debrief the ratios only.

**Where this sits in the course.** This activity is published as **unscheduled
reference and enrichment**: gears are not a scheduled ME EN 372 lecture topic,
and no lecture in
[the tutorial gallery, ordered by learning outcome](/)
assigns it. It is published on the hub because it supports the teardown
project and the follow-on elements courses, so run it as an optional session
or as support for a team whose teardown product contains a gearbox, rather
than as a class meeting the schedule owes time to.

## Background: gears are ratios you can count

Shigley spends two chapters on gears because they do two separable jobs.
**Chapter 13** is kinematics, tooth counts set speed ratios exactly, with
no slip, ever:

> **Train value (Shigley Eq. 13-30 form):**  *e* = product of driving tooth numbers / product of driven tooth numbers  
> so the output speed is *n*<sub>out</sub> = *e* × *n*<sub>in</sub>, and tooth size is set by the **module** *m* = *d* / *N* (mm per tooth; the inch-system equivalent is diametral pitch *P*<sub>d</sub> = *N* / *d* teeth per inch, two meshing gears must share the same *m* or *P*<sub>d</sub>).

**Chapter 14** is strength, whether a tooth root survives the force being
transmitted:

> **Transmitted (tangential) load:**  *W*<sup>t</sup> = 2 *T* / *d*, torque divided by the pitch radius  
> **Lewis bending stress (Shigley Eq. 14-2, metric form):**  σ = *W*<sup>t</sup> / (*F* *m* *Y*)  
> where *F* = face width, *m* = module, and *Y* = the Lewis form factor from Shigley Table 14-2 (a function of tooth count). The full AGMA equation (Shigley Eq. 14-15) multiplies this by correction factors, the dynamic factor *K*<sub>v</sub> chief among them, but the Lewis form is the physics: a gear tooth is a short cantilever beam loaded at its tip.

This session is four stations plus a prediction and a debrief, rotating
around a [drill gearbox]{Qty: 1, Cat: part}, a lever-armed
[worm gearbox]{Qty: 1, Cat: part}, and a tray of loose gears. Everything
goes on the group [worksheet]{Qty: 1, Cat: tool}.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/4ROtKKuSaBI" title="Gears Explained" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Gears Explained](https://www.youtube.com/watch?v=4ROtKKuSaBI). The Engineering Mindset.* Names every feature you are about to measure, module, pitch diameter, pressure angle, tooth count, and shows how a ratio follows from tooth counts alone.

### More on this

- [What makes planetary gearboxes so amazing?](https://www.youtube.com/watch?v=TzJkD87eQNI). 3D Printer Academy: the planetary set inside your drill.
- [How does a planetary gear work?](https://www.youtube.com/watch?v=oSFZvBm4HFA). tec-science: the ratio algebra for planetary stages.
- [NEVER be confused by GEAR RATIOS again](https://www.youtube.com/watch?v=txQs3x-UN34). driving 4 answers: ratios and torque multiplication, slowly.


## What you will build / measure

You will (1) identify spur, helical, bevel, and worm gears and state what
each trades for what; (2) count teeth through a salvaged multi-stage
gearbox to verify the overall ratio you first predicted from the nameplate
RPMs, and measure module with calipers; (3) measure input and output torque
on a worm gearbox with spring scales and compute its efficiency (typically
30-60 %) plus a self-locking check; and (4) compute the Lewis/AGMA bending
stress for a measured tooth at a specified transmitted load and compare it
to the material's allowable.

Learning goal: run the full Ch. 13 → Ch. 14 arc on real hardware, exact
kinematics by counting, then tooth strength by measuring.

A gearbox cover often holds a spring, and the shaft comes with it when the
cover lifts, so take the battery out first and lift covers away from your
face; the full energy-isolation procedure is in the project brief.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 13 of the [everyday-examples guide](../everyday-examples/#13-gears-and-gear-trains) collects the ones you already own: gears and gear trains. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-predict-the-ratio.md){step}
2. [.](02-station-gear-types.md){step}
3. [.](03-station-count-the-train.md){step}
4. [.](04-station-worm-efficiency.md){step}
5. [.](05-station-agma-bending.md){step}
