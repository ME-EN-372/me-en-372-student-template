[torque wrench]:Parts.yaml#TorqueWrench
[instrumented bushing]:Parts.yaml#InstrumentedBushing
[safety glasses]:Parts.yaml#SafetyGlasses

# Bolted Joint Clamping Force Lab: Torque, Tension, and the K Factor

**Course:** ME EN 372, Machine Design  
**Activity:** 5.2 · Builds: vessel, fit and bolt analysis · Shigley [§8-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4) to [§8-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/304[data-uuid-fceb5f06e1a04d079af2188b30562545]!/4), [§8-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4) to [§8-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/318[data-uuid-b1a25e2ca1ae44ddbcbd8f52dd7f5bbd]!/4/2[data-uuid-31e273ce91b345a8a2d907be05e04a44]/10[data-uuid-d785c4641a4b42048aedc80426bf72a6]/2[data-uuid-f1044231a6fc4e6b95ca545ae43686b8])  
**Duration:** 45 min  
**Group size:** teams of 3-4

**Where this sits in the course.** Bolted joints are taught in Lecture 31
and Lectures 33 and 34. Run this activity inside that block: it assumes you can already write
*T* = *K F*<sub>i</sub> *d*, look up a proof strength in Table 8-9, and
compute the tensile stress area *A*<sub>t</sub>, all of which the warm-up
uses before anyone touches a wrench.

## Background: the most-used machine element you can't see working

Nearly every machine you will ever design is held together by preloaded
bolts, and the thing that actually does the work, the **clamping force**
squeezing the joint members together, is invisible. In practice we control
it indirectly through wrench torque, using the torque-tension relation:

> **Torque, tension relation:**  *T* = *K F*<sub>i</sub> *d*  
> where:
> - *T* = wrench torque (lb·in. Watch units; the wrench dial reads ft·lb)
> - *F*<sub>i</sub> = bolt preload / clamping force (lbf)
> - *d* = nominal bolt diameter (in)
> - *K* = torque coefficient. A friction-dominated fudge factor, ≈ 0.20 for
>   dry steel and as low as ≈ 0.12-0.16 lubricated (Shigley Table 8-15)

**Most of the work you do on the wrench goes into friction, not into the
bolt.** Roughly nine-tenths of the torque you apply is spent against
friction, at the thread flanks and under the rotating head and its washer
face; only about a tenth does the job you actually care about, which is
stretching the bolt. (Torque does not "become" stretch, so this is a
bookkeeping of where the work goes, not a conversion.) That is why *K*
swings so widely with lubrication, and why "just torque it to spec" can
silently deliver a substantially different preload from the one the drawing
intended.

In this lab you apply known torques with a [torque wrench]{Qty: 1, Cat: tool}
to bolts clamped through an [instrumented bushing]{Qty: 1, Cat: tool} that
reads the true clamping force, so you can measure *K* directly, dry, then
lubricated. And watch a sacrificial brass bolt fail by over-torque.

- The Efficient Engineer, *"Understanding Bolted Joints"*.
- Practical Engineering, *"What's the Difference Between a Bolt and a
  Screw?"* and *"How Strong Are Bolted Connections?"*.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/XLzTB4KLCxU" title="The Incredible Strength of Bolted Joints" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[The Incredible Strength of Bolted Joints](https://www.youtube.com/watch?v=XLzTB4KLCxU). The Efficient Engineer.* Preload, the joint-stiffness split between bolt and members, and why a properly preloaded bolt barely feels the external load. This is the model your clamped stack is about to demonstrate.

### More on this

- [Torque vs Clamp Force](https://www.youtube.com/watch?v=lsCyAvTqcNE). Ed Smith: why a torque wrench is a poor proxy for preload.
- [What happens when you over torque a bolt?](https://www.youtube.com/watch?v=bJ42_06DDrg). Donut: the failure end of the preload curve.
- [Pre Load in a Fastener explained in the simplest way possible](https://www.youtube.com/watch?v=aD54subok-I). WEDGE WASHER: two-minute mental model of preload.
- [Stress Analysis: Stiffness of Bolts & Members](https://www.youtube.com/watch?v=-ZS0PULp4bg). CPPMechEngTutorials: the full k_b / k_m derivation for the homework.


## What you will build / measure

You will identify bolt grades from head markings, verify thread pitch,
predict preload from *T* = *K F*<sub>i</sub> *d*, then torque Grade 5 and
Grade 8 bolts dry and lubricated while recording measured clamping force.
From the data you will back-calculate the actual *K* factor in each
condition, compare against the textbook values, and watch what happens when
torque keeps rising past yield. The learning goal: preload is a *designed*
quantity, friction is the gatekeeper, and lubrication changes the calibration
of your wrench without changing the click.

Every bolt in this lab is torqued near proof load and one is broken on
purpose behind the polycarbonate guard, so watch the fracture from behind
the guard and stop each torque run at the value you computed.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 9 of the [everyday-examples guide](../everyday-examples/#9-bolted-and-threaded-fasteners-preload) collects the ones you already own: bolted and threaded fasteners. Photograph what you find and bring it to class.

The same physics turns up in the course's case studies. This one pairs with **the Hyatt Regency walkway**, a change in how the walkways hung that doubled the force in one connection. When we get to it, you will have already held the mechanism in your hands.


## Steps in this guide

1. [.](01-warm-up.md){step}
2. [.](02-bolt-identification.md){step}
3. [.](03-dry-torque-tests.md){step}
4. [.](04-lubricated-tests.md){step}
5. [.](05-failure-demo-and-analysis.md){step}
