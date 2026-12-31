[worm gearbox]:Parts.yaml#WormGearbox
[spring scale]:Parts.yaml#SpringScale
[worksheet]:Parts.yaml#Worksheet

# Station 3: Worm-gearbox efficiency and the self-locking check (12 min)

The [worm gearbox]{Qty: 1, Cat: part} has a lever arm fitted to each shaft;
the arm lengths *r*<sub>in</sub> and *r*<sub>out</sub> are labeled on the
arms. Torque is just force × arm, measured with a
[spring scale]{Qty: 2, Cat: tool} on each side.

**Write down the efficiency you expect, as a percentage, before you
measure.** Thirty seconds is enough. (If your group did the friction/power-screw
activity ME.2, use what the scissor jack taught you.)

1. Record the gearbox **ratio** from its nameplate (e.g., NMRV-030 40:1),
   or verify it by counting: turn the input 10 full turns and measure the
   output rotation; ratio = 10 / (output turns). Also note the number of
   **starts** (independent threads) on the worm if visible, ratio = wheel
   teeth / worm starts.
2. Hook one spring scale to the **output** arm so it resists rotation
   (this is the load). Hook the other to the **input** arm.
3. Pull the input scale to turn the gearbox **slowly and steadily**
   against the resisting output scale (a partner holds the output scale
   anchored, or it's tied to the bench). While motion is steady, read
   **both scales simultaneously**: call it out and freeze.
4. Compute both torques and the efficiency:

   > $T = F \times r$ (N·mm)  
   > $\eta = \dfrac{T_{out}}{T_{in} \times \text{ratio}}$

   The denominator *T*<sub>in</sub> × ratio is what an ideal (lossless)
   gearbox would deliver; η is the fraction that made it through.
5. Repeat at a lighter and a heavier output load, 3 rows total.

| Trial | *F*<sub>in</sub> (N) | *T*<sub>in</sub> = *F*<sub>in</sub>*r*<sub>in</sub> (N·mm) | *F*<sub>out</sub> (N) | *T*<sub>out</sub> (N·mm) | Ideal *T*<sub>out</sub> = *T*<sub>in</sub> × ratio | η (%) |
|---|---:|---:|---:|---:|---:|---:|
| Light | | | | | | |
| Medium | | | | | | |
| Heavy | | | | | | |

6. **Self-locking check.** Remove the input scale entirely and pull hard
   on the **output** arm: can the load back-drive the worm? Most
   single-start worm sets **cannot** be back-driven. They self-lock.
   Record yes/no.
7. Compare your measured η to your prediction. Typical worm sets at this
   ratio land at **30-60 %**, where did the rest of the power go?

> **What this shows:** worm drives trade efficiency for ratio density.
> Tooth contact is mostly **sliding** (a worm is a power screw wrapped
> around a shaft, Shigley [§13-17](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/478[data-uuid-f8f4b018320443cbbf57622e330f6913]!/4) and the screw analysis of Ch. 8), so
> friction eats a large, load-dependent fraction of the input.
> Self-locking is the same physics with the flow reversed: when the
> friction angle exceeds the worm's lead angle λ, the mesh cannot be
> back-driven, roughly, expect self-locking when η < 50 %. That's a
> feature, not a bug: it's the free brake in hoists, jacks, and tuning
> pegs, bought at the price you just measured.
