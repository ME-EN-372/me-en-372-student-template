[scissor jack]:Parts.yaml#ScissorJack
[torque screwdriver]:Parts.yaml#TorqueScrewdriver
[known weight]:Parts.yaml#KnownWeight
[caliper]:Parts.yaml#Caliper

# Power Screw Efficiency Demo: Scissor Lab Jack

**Course:** ME EN 372, Machine Design  
**Activity:** ME.2 · Machine-element weeks (supports stress, failure-theory, joint and method skills) · Shigley [Ch. 8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/298[data-uuid-ef209e955267483f95e03c3031d470a9]!/4)  
**Duration:** 30 min (the four steps below total 20 min; the instrument-sizing check on the demonstration page and resetting the jack between runs take the other 10)  
**Group size:** whole class; predictions computed in teams of 3-4

## Background: the machine that throws away most of your work

A **power screw** converts torque into large axial force, it is the muscle
inside jacks, clamps, presses, and lead-screw drives. If you expect a
machine to be efficient, this one is a surprise. Put an Acme thread's usual
numbers into Shigley's efficiency equation, a lead angle of a few degrees
and a thread friction coefficient around 0.15, and the answer comes out in
the **20 % to 40 %** band. Where does the rest of the cranking effort go?
Friction on the sliding thread interface. That band is what the equations
predict for those inputs, not a measured property of the jack on the bench,
and one of the things this activity does is find out how close the jack
gets.

Here is the kicker this demo is built around: that *same* friction is a
feature. Release the handle of a loaded jack and **nothing moves**, the
jack is **self-locking** because the friction that killed the efficiency is
the friction that holds the load. One measurement, two Ch. 8 concepts.

The instructor raises a [known weight]{Qty: 1, Cat: part} on a
[scissor jack]{Qty: 1, Cat: tool} while measuring input torque with a
[torque screwdriver]{Qty: 1, Cat: tool} under the document camera. Your team
measures the screw with a [caliper]{Qty: 1, Cat: tool}, **predicts** the
raising torque and efficiency, hands the prediction in on a card, and then
compares it against what the jack does.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/hsbNusf2N8Y" title="Derivation of the Capstan Equation" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Derivation of the Capstan Equation](https://www.youtube.com/watch?v=hsbNusf2N8Y). Dot Physics.* Not a screw jack, but the same governing idea worked cleanly: friction on a wrapped/inclined surface is what decides whether a mechanism holds its load or runs backward. Map the friction angle here onto the lead angle in your jack and self-locking stops being a memorized rule.

### More on this

- [Fits and Tolerances: How to Design Stuff that Fits Together](https://www.youtube.com/watch?v=2429BVMrZ4A). tarkka: thread fit classes and why a jack screw is not a press fit.


## What you will build / measure

You will characterize a real power screw (lead *l*, mean diameter
*d*<sub>m</sub>, thread form), predict the torque to raise a known load and
the efficiency, then compare with the measured raising and lowering torques.
The learning goal: connect Shigley's raising/lowering torque equations, the
efficiency definition, and the self-locking condition to one physical
mechanism you can hold.

> **Key Ch. 8 relations (square thread; add sec α terms for Acme):**  
> Raising: *T*<sub>R</sub> = (*F* *d*<sub>m</sub> / 2) · (*l* + π *f* *d*<sub>m</sub>) / (π *d*<sub>m</sub> − *f* *l*)  (Shigley Eq. 8-1)  
> Lowering: *T*<sub>L</sub> = (*F* *d*<sub>m</sub> / 2) · (π *f* *d*<sub>m</sub> − *l*) / (π *d*<sub>m</sub> + *f* *l*)  (Eq. 8-2)  
> Efficiency: *e* = *F* *l* / (2π *T*<sub>R</sub>)  (Eq. 8-4)  
> Self-locking when π *f* *d*<sub>m</sub> > *l*, i.e. ***f* > tan λ** where tan λ = *l* / (π *d*<sub>m</sub>)  (Eq. 8-3)
> - *F* = axial load on the screw (lbf) · *l* = lead (in/rev) · *d*<sub>m</sub> = mean thread diameter (in) · *f* = thread friction coefficient · λ = lead angle
>
> **Those four are the square-thread forms.** Most jack screws are Acme, and
> an Acme thread carries its normal force on a face tilted by the thread
> half-angle α = 14.5°, which multiplies every friction term by
> sec α ≈ 1.033. So the self-locking test becomes ***f* sec α > tan λ**,
> and the raising and lowering torques pick up the same factor. The step
> pages use the Acme forms throughout; keep the two sets straight and say
> which one you used.

The scissor linkage is a moving X of steel links, so keep fingers out of
the scissor opening while the handle turns, keep hands and faces out from
under the raised load, and leave the jack instructor-operated while it is
loaded.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 9 of the [everyday-examples guide](../everyday-examples/#9-bolted-and-threaded-fasteners-preload) collects the ones you already own: bolted and threaded fasteners. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-screw-forensics.md){step}
2. [.](02-predict.md){step}
3. [.](03-demonstration.md){step}
4. [.](04-self-locking-reconciliation.md){step}
