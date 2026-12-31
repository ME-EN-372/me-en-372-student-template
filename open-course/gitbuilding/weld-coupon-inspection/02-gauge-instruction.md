[weld coupons]:Parts.yaml#WeldCoupons
[fillet gauge]:Parts.yaml#FilletGauge

# How to read a fillet gauge: throat vs. leg (4 min)

Instructor-led at the front, with one practice coupon per team.

## Vocabulary first

- **Leg (*h*):** the distance from the joint root along *each plate face*
  to the toe of the weld. An "equal-leg 1/4-in fillet" has *h* = 1/4 in on
  both faces.
- **Throat (*t*):** the shortest distance from the root through the weld
  face, for an equal-leg fillet, *t* = 0.707 *h* (the 45° plane).
- **Convex vs. concave:** a convex bead bulges past the 45° line (extra
  metal that does *not* increase the design throat); a concave bead dips
  below it (the *actual* throat can be **less** than 0.707 *h*, which is
  why gauges have concave blades).

## Using the 7-piece gauge

1. Pick a blade from the [fillet gauge]{Qty: 1, Cat: tool} set near your
   eyeballed size. Each blade is marked with its nominal size and has a
   **convex side** (measures leg) and a **concave side** (checks throat).
2. **Leg check:** seat the blade's square corner into the joint corner,
   flush against both plates. The blade whose tip just touches the weld
   **toe** is the leg size. If the weld falls between blades, record the
   **smaller** blade (round down, design conservatively).
3. **Throat check (concave welds):** flip to the concave profile; the
   center tab must touch the weld face while the ends touch the plates.
   If the tab can't reach the face, the throat is undersized regardless
   of leg length.
4. **Measure both legs**, welds are often unequal. This course takes the
   controlling size as the **smaller leg**, which lets you use the
   equal-leg table straight off. Know that it is a **conservative
   simplification, not the geometry**: the throat of an ideal unequal-leg
   fillet with legs *a* and *b* is $t = ab / \sqrt{a^2 + b^2}$, so a
   1/4 × 1/8 in fillet has a throat of 0.112 in rather than the 0.088 in
   the smaller-leg rule gives. The rule under-reports the throat by about
   21 % here, which is the safe direction, and that is why it is allowed.
5. Practice on your team's practice [weld coupons]{Qty: 1, Cat: part}
   until all members can reproduce the same leg reading within one gauge
   step.

> **What this shows:** the gauge is a physical embodiment of the Ch. 9
> model. It doesn't measure bead volume or width, it measures the one
> dimension the equation τ = *F* / (0.707 *h* *L*) cares about. The concave
> blade exists precisely because *t* = 0.707 *h* is only guaranteed when
> the weld face is flat or convex.
