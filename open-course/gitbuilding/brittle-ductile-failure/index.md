[chalk stick]:Parts.yaml#Chalk
[Tootsie Roll]:Parts.yaml#TootsieRoll
[worksheet]:Parts.yaml#Worksheet

# Brittle vs. Ductile Failure: Chalk & Tootsie Roll Theory Demonstration

**Course:** ME EN 372, Machine Design  
**Activity:** 4.1 · Builds: failure-theory judgment · Shigley [§5-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/210[data-uuid-157c0bf43d7d4b0aa6468fd8ec9f1008]!/4) to [§5-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/224[data-uuid-b23f1b20c2714e8b888c9212265a085b]!/4)  
**Duration:** 20 min (whole-lecture demonstration with individual hands-on)  
**Group size:** individual specimens; discuss in pairs

**Where this sits in the course.** Static failure theories are taught in
Lectures 16 to 19, and this activity runs inside that block, in Lecture 17.
It assumes you can already name the maximum-shear-stress, distortion-energy
and maximum-normal-stress criteria and say which class of material each
governs, because Step 1 asks you to pick between them before anything breaks.

## Background

Static failure theories answer one question: *given a multiaxial stress
state, when does the part fail?* The answer depends on the **class** of
material:

- **Ductile materials** (most metals) yield before they break. Yielding is
  driven by **shear**, so the governing theories are the
  **maximum-shear-stress (Tresca)** and **distortion-energy (von Mises)**
  criteria, and the failure surface tends to align with the plane of
  **maximum shear stress**.
- **Brittle materials** (chalk, cast iron, ceramics, glass) cannot yield
  appreciably. Fracture is driven by **normal stress**, so the governing
  theories are the **maximum-normal-stress** and **Coulomb-Mohr / modified
  Mohr** criteria, and the fracture surface aligns with the plane of
  **maximum tensile normal stress**.

In this demonstration you will *predict* which class of theory governs a
[chalk stick]{Qty: '1-2 per student', Cat: part} (brittle) and a
[Tootsie Roll]{Qty: '2 per student', Cat: part} (ductile), then break both
in torsion and bending and check the **orientation of the failure plane**
against your prediction. Under pure torsion the two answers differ by 45°, 
a difference you can see and photograph.

> **What the fracture angle can and cannot show.** The observed fracture
> angle distinguishes *normal-stress-driven* (brittle) from *shear-driven*
> (ductile) behavior. It **cannot** distinguish von Mises from Tresca:
> both are ductile **yield** criteria, not fracture-plane criteria, and
> under pure torsion they differ mainly in the predicted yield *magnitude*
> (τ<sub>y</sub> = 0.577 · S<sub>y</sub> vs. τ<sub>y</sub> = 0.5 · S<sub>y</sub>).
> Keep the candy strictly as a qualitative contrast. The exit question at
> the end checks exactly this distinction.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/tpGhqQvftAo" title="Charpy Impact Test" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Charpy Impact Test](https://www.youtube.com/watch?v=tpGhqQvftAo). MaterialsScience2000.* The standard test that puts a number on "brittle." Watch the fracture surfaces at the end, shiny and flat is brittle, dull and fibrous is ductile. You will classify your own specimens the same way.

### More on this

- [Tensile Test](https://www.youtube.com/watch?v=D8U4G5kcpcM). MaterialsScience2000: the same two behaviors seen on a stress-strain curve.
- [Impact Testing: Charpy Test and the ductile-brittle transition](https://www.youtube.com/watch?v=kAuwFJiROqU). Mechanical Engineering: the temperature transition that sank the Liberty ships.
- [How the Liberty Ship Actually Worked](https://www.youtube.com/watch?v=-Nt17NRanG0). Deconstructed: what the transition temperature cost in 1943.


## What you will measure

Each student breaks one chalk stick and one Tootsie Roll in **torsion**,
then a second specimen of each in **bending**, records the fracture-plane
angle relative to the specimen axis on the [worksheet]{Qty: '1 per student', Cat: tool},
and compares it to the angle each theory class predicts. You will finish
with a quick factor-of-safety calculation for the chalk using
τ<sub>ult</sub> ≈ 2 MPa. Learning goal: **select the appropriate class of
static failure theory for a given material and use it to predict failure
load and safety factor**.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 3 of the [everyday-examples guide](../everyday-examples/#3-static-failure-theories-ductile-vs-brittle) collects the ones you already own: static failure theories, ductile against brittle. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-theory-and-predictions.md){step}
2. [.](02-test-chalk.md){step}
3. [.](03-test-tootsie-roll.md){step}
4. [.](04-analysis-safety-factor.md){step}
