[chocolate bar]:Parts.yaml#ChocolateBar
[impact jig]:Parts.yaml#ImpactJig
[score sheet]:Parts.yaml#ScoreSheet

# Chocolate Fracture Competition: Pendulum Impact Testing

**Course:** ME EN 372, Machine Design  
**Activity:** 4.2 · Builds: failure-theory judgment · Shigley [§5-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/228[data-uuid-8c6e6ebdde694346b1e098d1b962b004]!/4) (fracture mechanics context) & [§4-17](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/198[data-uuid-0dd033ce83e84b1ca4af316b085881a8]!/4) (shock and impact)  
**Duration:** 25 min (single-jig competition) or 50 min (10-station standardized investigation)  
**Group size:** teams of 3

## Background

Some parts fail not because a slowly applied load exceeded a strength, but
because a **sudden** load arrived faster than the material could deform.
Impact testing quantifies this: a pendulum of known mass and length is
released from a known angle, breaks the specimen at the bottom of its
swing, and the height it *fails to regain* on the far side tells you how
much energy the specimen absorbed:

> **E<sub>abs</sub> = *m g L* (cos θ<sub>f</sub> − cos θ<sub>i</sub>)**
> where:
> - E<sub>abs</sub> = energy absorbed by the specimen (J)
> - *m* = pendulum (striker + arm) effective mass (kg)
> - *g* = 9.81 m/s²
> - *L* = pivot-to-striker-center-of-mass length (m)
> - θ<sub>i</sub> = release angle, measured from vertical (hanging = 0°)
> - θ<sub>f</sub> = follow-through angle after fracture, from vertical

Dividing E<sub>abs</sub> by the fractured **ligament area** gives an
approximate **impact strength** (energy per area, kJ/m²) that lets you
compare bars of different sizes. In this competition, teams impact-test
[chocolate bar]{Qty: '3+ per team', Cat: part} specimens, notched at a
molded segment groove, at up to three temperatures, and the prize goes to
the team with the **best prediction and uncertainty-supported
explanation**, not the biggest number.

> **Impact energy is NOT fracture toughness.** The jig measures **absorbed
> impact energy** (and, normalized by ligament area, an approximate impact
> strength). It does **not** measure **K<sub>IC</sub>**, the
> fracture-mechanics material property with units of MPa·√m. That requires
> a sharp fatigue pre-crack, specified specimen geometry, and validity
> checks that no chocolate bar in a classroom jig provides. Like Charpy
> results, your numbers depend on specimen, notch, striker, and machine
> geometry, so they compare specimens *on the same rig*. They are not
> transferable material constants. The exit question checks exactly this
> distinction.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/jJMSvgcZaGA" title="Basic fracture mechanics" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Basic fracture mechanics](https://www.youtube.com/watch?v=jJMSvgcZaGA). Scott Ramsay.* Crack tips, stress intensity, and why a flaw, not the bulk strength, sets the breaking load. Your scored chocolate bars are a controlled flaw-size experiment.

### More on this

- [Science of tempering chocolate](https://www.youtube.com/watch?v=JH5aoNrCKrA). Kitchen Matters: why crystal structure decides whether a bar snaps or bends.
- [Fracture Mechanics Concepts](https://www.youtube.com/watch?v=SD6qITe3-Xo). TheBom_PE: toughness vs ductility vs yield strength, disentangled.


## What you will build / measure

Each team characterizes one pendulum [impact jig]{Qty: '1 per station', Cat: tool}
(measure *m* and *L*, check friction), prepares notched chocolate
specimens at controlled temperatures, runs ≥ 3 replicate impact tests per
condition recording θ<sub>i</sub> and θ<sub>f</sub>, then computes
E<sub>abs</sub> and impact strength and pools results with the class.
Learning goal: **connect failure behavior to material class and loading
rate. And articulate what an impact test does and does not measure**
while practicing replication and uncertainty reasoning.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 3 of the [everyday-examples guide](../everyday-examples/#3-static-failure-theories-ductile-vs-brittle) collects the ones you already own: static failure theories, ductile against brittle. Photograph what you find and bring it to class.

The same physics turns up in the course's case studies. This one pairs with **the Liberty ship hulls**, steel that tested ductile and split in two in cold water. When we get to it, you will have already held the mechanism in your hands.


## Steps in this guide

1. [.](01-theory-and-predictions.md){step}
2. [.](02-characterize-the-jig.md){step}
3. [.](03-prepare-specimens.md){step}
4. [.](04-impact-testing.md){step}
5. [.](05-analysis-and-competition.md){step}
