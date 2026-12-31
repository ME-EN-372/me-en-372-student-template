[PVC pipe]:Parts.yaml#PVCPipe
[luggage scale]:Parts.yaml#LuggageScale

# PVC Pipe Buckling with a Luggage Scale

**Course:** ME EN 372, Machine Design  
**Activity:** 6.1 · Builds: buckling prediction · Shigley [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4)  
**Duration:** 15 min (whole-lecture demonstration)  
**Group size:** whole class (instructor demonstrates; every student predicts first)

## Background

**Buckling** is a stability failure: a slender member loaded in compression
stays straight until the load reaches a **critical load** *P*<sub>cr</sub>,
then suddenly bows sideways, long before the material itself would crush.
Euler's formula predicts that load from nothing but the member's stiffness,
geometry, and end conditions:

> **Euler's formula:**  *P*<sub>cr</sub> = π² *E I* / (*K L*)²  
> where:
> - *P*<sub>cr</sub> = critical (Euler) buckling load (lb)
> - *E* = Young's modulus (≈ 400 × 10³ psi for rigid PVC)
> - *I* = second moment of area of the cross-section (in⁴); for a pipe,
>   *I* = π (*OD*⁴ − *ID*⁴) / 64 = **0.0392 in⁴** for ¾-in schedule 40
> - *K* = effective-length factor (1.0 pinned-pinned, 2.0 fixed-free, …)
> - *L* = unsupported length of the column (in)

This demo makes the formula falsifiable in front of the whole class: students
**commit to a numerical prediction**, then the instructor loads a length of
¾-inch schedule 40 [PVC pipe]{Qty: 1, Cat: part} axially with a consumer
[luggage scale]{Qty: 1, Cat: tool} until it visibly buckles, and the class
compares the measured peak force to the prediction. Diller (2016) documented
this demonstration as having high student satisfaction and effectiveness, 
it provides both visual displacement and tactile force feedback in a
standard classroom, no lab equipment needed.

- The Efficient Engineer, *"Understanding Column Buckling"*
- Practical Engineering, *"Why Do Columns Buckle?"*

A quantitative small-group companion to this demo is the sibling tutorial
<a href="/ruler-buckling/">Ruler Column Buckling, Four Euler End Conditions</a>, which
measures all four standard end conditions at desk scale.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/21G7LA2DcGQ?end=759" title="Understanding Buckling" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Understanding Buckling](https://www.youtube.com/watch?v=21G7LA2DcGQ). The Efficient Engineer.* Stops at 12:39, everything after that is outside this course. Covers Euler's critical load, the effective-length factor K, and why a column can fail far below its yield strength. *(The embed stops at 12:39.)*

### More on this

- [Buckling of a Thin Column](https://www.youtube.com/watch?v=wrdO8hPJGyg). purdueMET: a lab column buckling in real time.
- [BUCKLING, Column Stability in UNDER 10 Minutes](https://www.youtube.com/watch?v=3FNEV6yNUFY). Less Boring Lectures: compact review the night before the quiz.
- [Mechanics of Materials Lesson 66, Intro to Column Buckling](https://www.youtube.com/watch?v=ai4nS1t7LeY). Jeff Hanson: full worked derivation if you want the algebra.


## What you will build / measure

You (the instructor, with the class predicting first) will load 48-, 36-, and
24-inch PVC pipes to their buckling loads with a strap-and-luggage-scale rig,
record the peak force at buckling, and compare against the Euler prediction.
Two extensions show *why K matters*: a desk-edge cantilever (fixed-free,
*K* = 2) buckles at a fraction of the load, and a rigid mid-span brace
suppresses the first mode. The second-mode critical load is 4× higher, which
on this pipe is about 269 lb, so what the class sees is the pipe refusing to
buckle rather than a second-mode measurement: that load is beyond both the
scale and the demonstrator.

**Learning goal:** compute *P*<sub>cr</sub> for a real
compression member, defend the numbers going into it (*E*, *I*, *K*, *L*),
and explain why measurement and prediction differ.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 5 of the [everyday-examples guide](../everyday-examples/#5-buckling-of-slender-compression-members) collects the ones you already own: buckling of slender compression members. Photograph what you find and bring it to class.

The same physics turns up in more than one of the course's case studies: **the Quebec Bridge**, a compression chord that failed under a dead load nobody rechecked; **the I-35W gusset plates**, plates that were half the thickness the drawings should have called for. When we get to them, you will have already held the mechanism in your hands.


## Steps in this guide

1. [.](01-predict.md){step}
2. [.](02-rig-setup.md){step}
3. [.](03-buckle-demo.md){step}
4. [.](04-end-conditions-and-modes.md){step}
