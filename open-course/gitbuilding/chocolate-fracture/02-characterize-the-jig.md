[impact jig]:Parts.yaml#ImpactJig
[kitchen scale]:Parts.yaml#KitchenScale
[12-inch ruler]:Parts.yaml#Ruler12in
[protractor]:Parts.yaml#Protractor
[masking tape]:Parts.yaml#MaskingTape
[catch shield]:Parts.yaml#CatchShield
[score sheet]:Parts.yaml#ScoreSheet

# Characterize the jig (5 min)

Your energy numbers are only as good as the rig constants. Measure them, 
do not trust labels from a previous section.

1. **Angle scale.** If your [impact jig]{Qty: '1 per station', Cat: tool}
   has no engraved scale, center a [protractor]{Qty: 1, Cat: tool} on the
   pivot axis with [masking tape]{Qty: '1 roll per class', Cat: tool} so
   that the hanging-at-rest arm reads **0°**. All angles in this lab are
   measured **from vertical**.
2. **Mass *m*.** Weigh the striker on the [kitchen scale]{Qty: '1 per 2-3 stations', Cat: tool}.
   If the arm is not light relative to the striker (arm mass > ~20 % of
   striker mass), weigh the whole swinging assembly and note on the
   [score sheet]{Qty: '1 per team', Cat: tool} that *m L* then
   overestimates the true *m*·*L*<sub>c.g.</sub>, a systematic error every
   station shares, which is fine for *comparisons on the same rig* (and a
   good discussion point in Step 5).
3. **Length *L*.** With the [12-inch ruler]{Qty: '1 per station', Cat: tool},
   measure from the pivot **axis** to the **center of the striker mass**
   (not to the arm tip). Record to the nearest mm.
4. **Friction check (empty swing).** With no specimen loaded, release the
   arm from θ<sub>i</sub> = 90° and read the far-side rise angle. Repeat
   twice. A healthy rig returns to **85° or better**. Compute the friction
   offset E<sub>fric</sub> = *m g L* (cos θ<sub>empty</sub> − cos 90°) and
   record it. **You will subtract it from every trial**, not only from the
   ones where it happens to be large, so that all three temperature conditions
   are treated the same way.

   Put a number on what it costs you. On the worked geometry (*m* = 0.20 kg,
   *L* = 0.25 m), an 85° return means
   E<sub>fric</sub> = 0.20 × 9.81 × 0.25 × cos 85° ≈ 0.043 J, which is a third
   of the 0.13 J worked example on the analysis page. That is not a rounding
   error, which is why it gets subtracted every time rather than when
   convenient. If your rig returns much below 85°, fix the pivot before
   testing rather than correcting for it.
5. **Catch shield.** Tape the [catch shield]{Qty: '1 per station', Cat: tool}
   behind and beside the specimen clamp before the first real test.

## Record: rig constants

| Quantity | Symbol | Value | Units |
|---|---|---:|---|
| Striker (or assembly) mass | *m* | | kg |
| Pivot-to-striker c.g. length | *L* | | m |
| Empty-swing rise from 90° (trial 1 / 2 / 3) | θ<sub>empty</sub> | / / | ° |
| Friction offset | E<sub>fric</sub> | | J |
| Standard release angle (choose once, keep for all tests) | θ<sub>i</sub> | | ° |

Choose one **standard release angle** (90° recommended) and use it for
every test, comparisons are only valid at a common θ<sub>i</sub>.

> **What this shows:** every measurement chain has instrument constants and
> a zero-offset. The empty swing is this rig's "tare": it converts the
> unavoidable pivot friction and drag from an unknown bias into a
> quantified correction. Commercial Charpy machines do exactly this, a
> periodic friction/windage check is written into the test standard, and
> it is the difference between a number and a *defensible* number.
