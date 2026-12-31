[click pen]:Parts.yaml#ClickPen
[worksheet]:Parts.yaml#Worksheet
[parts tray]:Parts.yaml#PartsTray

# Pen-Spring Teardown & Rate Prediction

**Course:** ME EN 372, Machine Design  
**Activity:** ME.4 · Machine elements (helical compression springs) · Shigley [Ch. 10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/348[data-uuid-3700441852604268b3d4b5fa921ea077]!/4)  
**Status:** reference, not scheduled. This is **optional**. No lecture in ME EN 372 teaches spring design and no assessment certifies it, so nothing here is graded and no due date applies. It is here because springs turn up inside teardown products, and identifying one is part of the semester project. Read Shigley Table 10-1 (spring end conditions) before you start; nothing else in the course will have introduced it.  
**Duration:** 45 min if run in class. The five pages below total 35 min of student work; the other 10 min is caliper distribution and rotation, and collection at the end.  
**Group size:** individual, working in pairs at the bench so somebody is watching the pen come apart. A section of ~90 students is ~45 pairs.

## Background: the spring in your pocket

Every retractable ballpoint pen contains a **helical compression spring**, 
the same machine element Shigley Ch. 10 spends thirty pages designing. Its
stiffness is set entirely by four numbers you can measure at your seat: the
shear modulus *G* of the wire, the wire diameter *d*, the mean coil diameter
*D*, and the number of active coils *N*<sub>a</sub>:

> **Spring rate (Shigley Eq. 10-9):**  *k* = *G* *d*<sup>4</sup> / (8 *D*<sup>3</sup> *N*<sub>a</sub>)  
> where:
> - *k* = spring rate (force per unit deflection, N/mm or lb/in)
> - *G* = shear modulus of the wire material (music wire: 11.5 × 10⁶ psi ≈ 79 GPa)
> - *d* = wire diameter
> - *D* = mean coil diameter (measured to the wire centerline: outside diameter minus *d*)
> - *N*<sub>a</sub> = number of **active** coils (end coils that sit flat against the seat don't deflect)

Notice the exponents: *k* goes as the **fourth power** of *d* and the
**inverse third power** of *D*. A 10 % error in measuring the wire diameter
becomes a ~40 % error in *k*, which is exactly why this lab makes you
measure carefully and then check yourself against a physical deflection test.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/4xbWNPsaE2g" title="How its Made, Springs" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[How its Made, Springs](https://www.youtube.com/watch?v=4xbWNPsaE2g). How It's Made Show.* Shows how wire diameter, coil diameter, and free length get set during manufacture, the three numbers you are about to measure and feed into the spring-rate equation.

### More on this

- [How Springs Are Made, Coil Spring Manufacturing](https://www.youtube.com/watch?v=pt1TsiFFzQw). Coiling Technologies: one-minute version, closer on the coiling head.
- [Critical Frequency in Springs | Preventing Spring Surge](https://www.youtube.com/watch?v=ybj2w3ZbyKs). TheBom_PE: the failure mode Shigley Ch. 10 warns about.


## What you will build / measure

You will take apart your own [click pen]{Qty: 1, Cat: part}, extract the
spring, measure *d*, *D*, and *N*<sub>a</sub>, predict the spring rate with
Shigley Eq. 10-9, then **verify** it by loading the spring with a known
force and measuring the deflection. The finale is the smallest possible
reconstruct-and-verify exercise in the course: **reassemble the pen and prove
the click mechanism still works.** Record everything on the
[worksheet]{Qty: 1, Cat: tool}.

Learning goal: connect the Ch. 10 spring-rate equation to a real spring you
measured yourself, and see how measurement uncertainty in *d* and *D*
propagates through *d*⁴ / *D*³.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 11 of the [everyday-examples guide](../everyday-examples/#11-springs-helical-leaf-belleville) collects the ones you already own: springs. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-predict.md){step}
2. [.](02-teardown-and-measure.md){step}
3. [.](03-calculate-rate.md){step}
4. [.](04-verify-with-load.md){step}
5. [.](05-reassemble-and-reveal.md){step}
