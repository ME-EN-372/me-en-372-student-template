[weld coupons]:Parts.yaml#WeldCoupons
[fillet gauge]:Parts.yaml#FilletGauge
[caliper]:Parts.yaml#Caliper
[worksheet]:Parts.yaml#Worksheet

# Weld Coupon Inspection & Allowable Load

**Course:** ME EN 372, Machine Design  
**Activity:** ME.3 · Machine-element weeks (supports stress, failure-theory, joint and method skills) · Shigley [Ch. 9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/326[data-uuid-79428ae2682d4fafa818bff8a88729e1]!/4)  
**Status:** reference and enrichment. Welds get their own course; here they are an element to recognize during the teardown project, so nothing here is graded and no ME EN 372 lecture teaches weld design. This is a reading-and-measuring exercise, not preparation for a welding qualification.  
**Duration:** 50 min (small-group stations). The station block alone needs 25 to 30 min: 3 to 5 stations times 3 coupons is 9 to 15 coupons, and a novice measuring two legs, a throat check, a length and the defects on one coupon does not do it in 60 seconds. Either allow the time or cut to 6 to 9 coupons and pool the results across teams.  
**Group size:** teams of 3-4 rotating through coupon stations

## Background: the throat, not the bead, carries the load

A fillet weld looks like a chunky triangular bead, but Shigley's Ch. 9
model says all of it hangs on one skinny plane. The standard analysis treats
the weld as failing in **shear across the throat**, the narrowest section
through the weld at 45° to the legs. For a fillet with equal legs of size
*h*, the throat is

> *t* = *h* cos 45° = **0.707 *h***

and the shear stress under a load *F* on a weld of length *L* is
$\tau = F / (0.707\, h\, L)$ (Shigley Eq. 9-3). Everything the eye finds
impressive about a weld, width, ripple, shine, is invisible to this
equation. Only the **leg size** (and the defects hiding in the bead) count.

That mismatch between *looks strong* and *is strong* is the point of today's
activity. Your team rotates through stations of real
[weld coupons]{Qty: 12, Cat: part}, including deliberately defective beads
(undercut, porosity, lack of fusion, insufficient leg), measures leg sizes
with a [fillet gauge]{Qty: 1, Cat: tool}, computes each coupon's **allowable
load per inch** by the Ch. 9 method, and ranks them from "meets the
specified leg" to "send it back."


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/p_0duihxmW4" title="The Problem with Welding" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[The Problem with Welding](https://www.youtube.com/watch?v=p_0duihxmW4). The Efficient Engineer.* Heat-affected zones, residual stress, and the defect types you are about to look for on your coupons, in the order an inspector checks them.

### More on this

- [Why WWII Liberty Ships Cracked: Welding vs. Brittle Steel](https://www.youtube.com/watch?v=PtgFKDVXmuE). The Weld Nugget: welded vs riveted crack arrest, the case that changed the code.
- [The Fatal Flaw of the Liberty Ships](https://www.youtube.com/watch?v=ZQqBeuMAi_s). The Engineering Hub: short version of the same story.


## What you will build / measure

You will measure fillet-weld legs, identify the throat, compute allowable
unit loads per Shigley's allowable-stress method (shear on the 0.707 *h*
throat), and reconcile a by-eye strength ranking against the measured one.
The learning goal: weld strength is *calculated from geometry you can
gauge*, not judged from appearance, and common defects each carry a
quantifiable load penalty.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 10 of the [everyday-examples guide](../everyday-examples/#10-welded-brazed-and-adhesive-joints) collects the ones you already own: welded, brazed and adhesive joints. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-prediction.md){step}
2. [.](02-gauge-instruction.md){step}
3. [.](03-measure-and-compute.md){step}
4. [.](04-defect-id.md){step}
5. [.](05-reconciliation.md){step}

Record everything on the [worksheet]{Qty: 1, Cat: tool}.
