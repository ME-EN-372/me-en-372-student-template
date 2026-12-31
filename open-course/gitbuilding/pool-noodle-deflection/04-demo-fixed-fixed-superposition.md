[pool noodle]:Parts.yaml#PoolNoodle
[masking tape]:Parts.yaml#MaskingTape
[known weight]:Parts.yaml#KnownWeight
[binder clip]:Parts.yaml#BinderClip
[12-inch ruler]:Parts.yaml#Ruler12in

# Demo 3: Fixed-fixed with offset load, then superposition (6 min)

## Fixed-fixed with an offset load (3 min)

1. **Build both fixed ends.** Span the gap between two desks with a
   full-length [pool noodle]{Qty: 1, Cat: part} and clamp **both** ends flat
   to the desktops with tight wraps of [masking tape]{Qty: 1, Cat: tool}
   (add a textbook on top of each taped end). Both ends must leave the desks
   horizontally. Set the clear span to **40 in** again, and measure it.
2. **Load it off-center.** Clip a [binder clip]{Qty: 2, Cat: tool} at
   exactly **1/3 of the span**, measured from one clamp (13.3 in on a 40 in
   span), and hang the pre-weighed textbook or a water bottle
   ([known weight]{Qty: 2, Cat: part}). The inflection-point stations below
   assume the load really is at $L/3$, so measure, do not eyeball.
3. **Observe against predictions.** Three things to point at:
   - Both ends leave the tape **horizontal**, zero end slope, even though
     the beam between them is clearly bent.
   - The sag is **shifted toward the load**, but less than students usually
     predict, the far fixed end "reaches across" the span and carries moment.
   - Most sketches miss this one: there are **two inflection points**, where
     the curvature flips from hogging near each clamped end to sagging under
     the load. An inflection point is where $M = 0$. For a load at $L/3$
     they sit at $x = L/5$ and $x = 5L/7$, measured from the clamp
     nearer the load, which on a 40 in span is **8 in and 28.6 in**. Mark
     those two stations with tape *before* loading, then check whether the
     curvature really does change sign there. Do not expect to see the flip
     by eye alone on a thick foam cylinder: hold a straightedge against the
     noodle at each mark and look at which side the gap opens.
4. Measure the maximum sag against the [12-inch ruler]{Qty: 1, Cat: tool} on
   its fixed reference, zero first and then loaded, and compare it with the
   simply supported sag from Demo 2. Same noodle, same 40 in span, same one
   bottle.

| Configuration | Load position | Zero | Loaded | Max deflection δ | End slopes zero? | Curvature flips at the marks? |
|---|---|---|---|---|---|---|
| Simply supported (Demo 2) | midspan | ______ | ______ | ______ in | no | no, single sag |
| Fixed-fixed | 1/3 span | ______ | ______ | ______ in | ______ | ______ |

> **What this shows:** clamping the ends adds moment restraint at both
> supports, and that restraint is what removes the end rotation and puts the
> two inflection points into the shape.
>
> **Be careful comparing the two numbers you just measured**, because they
> are not the textbook pair. The familiar "fixed-fixed is 4× stiffer" comes
> from $\delta_{\max} = \dfrac{P L^3}{192 E I}$ against $\dfrac{P L^3}{48 E I}$,
> and both of those are **centered** loads. Yours is at $L/3$, for which the
> fixed-fixed result is $\delta_{\max} = \dfrac{16 P L^3}{3969 E I}$ at
> $x = 3L/7$ from the clamp nearer the load. Against the center-loaded
> simple span that is **5.17× stiffer**, not 4×. If you want the clean 4×,
> move the load to midspan and repeat.
>
> The general lesson is that for these particular cases a support change
> bought more than a material change would have. That is a statement about
> these geometries and these load positions, not a rule: doubling *E* or *I*
> always doubles stiffness, and a different case can give a support change
> any factor at all.

## Superposition finale (3 min)

5. Keep the fixed-fixed beam in place, and take every reading at midspan
   against the same ruler datum (taped to a chair back, as before). Foam
   recovers slowly, so the order of the three cases can leak into the
   result: **fully unload and re-read the zero before each case**, and give
   every case the same 30 second dwell before reading. If the zero has not
   come back to where it started, wait until it does rather than pressing
   on.
6. Hang bottle **A** at 1/3 span and read midspan. Unload, re-zero. Hang
   bottle **B** at 2/3 span and read midspan. Unload, re-zero. Hang **both**
   and read midspan a third time. If there is time, run the three cases
   again in a different order; if superposition is what you are seeing, the
   order should not matter.

| Load case | Zero | Loaded | Midspan deflection |
|---|---|---|---|
| A alone (at 1/3 span) | ______ | ______ | $\delta_A$ = ______ in |
| B alone (at 2/3 span) | ______ | ______ | $\delta_B$ = ______ in |
| A + B together | ______ | ______ | $\delta_{AB}$ = ______ in |
| Check: $\delta_A + \delta_B$ | | | ______ in |
| Closure error: $\lvert \delta_{AB} - (\delta_A + \delta_B) \rvert / \delta_{AB}$ | | | ______ % |

> **What this shows:** $\delta_{AB} \approx \delta_A + \delta_B$, which
> is **superposition**. Because deflection is linear in load (Demo 1), the
> response to several loads is the sum of the responses to each load alone.
> That is exactly how you will handle several transverse loads on one beam:
> decompose the load set into Table A-9 cases, look each one up, and add the
> deflections. (Combining *different kinds* of loading, bending with axial
> or torsion, is a separate problem with its own tools.) Superposition holds
> only while the material stays linear and the deflections stay small. A
> foam noodle is at the edge of both, and its creep means the closure error
> you just computed contains time as well as nonlinearity, which is why the
> check is approximate here and much tighter in the follow-on
> beam-deflection lab.

**Wrap-up question for the class:** for the **same center load on the same
span**, rank these three changes by how much stiffness each buys: halving
*L*, replacing simple supports with fixed ends, or doubling *E I*. Work the
ranking from the formulas first. (Answer: halving *L* wins at 8×, fixing
both ends is 4×, doubling *E I* is 2×. The ranking depends on naming the
starting case: from a cantilever to a center-loaded fixed-fixed beam the
support change would be 64×, and the load position has moved as well.)
