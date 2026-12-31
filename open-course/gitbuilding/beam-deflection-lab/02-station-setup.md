[base board]:Parts.yaml#BaseBoard
[support blocks]:Parts.yaml#SupportBlocks
[dial indicator]:Parts.yaml#DialIndicator
[indicator stand]:Parts.yaml#IndicatorStand
[basswood plank]:Parts.yaml#BasswoodPlank
[digital caliper]:Parts.yaml#Caliper
[12-inch ruler]:Parts.yaml#Ruler12in
[worksheet]:Parts.yaml#Worksheet

# Station setup and specimen measurement (5 min)

1. Place the [base board]{Qty: 1, Cat: part} on the table and set the two
   [support blocks]{Qty: 1, Cat: part} on it at the **24 in** bearing-line
   marks. The knife edges must be parallel and level, a beam that rocks corner
   to corner will scatter your data. Seat the beam against the registration
   lip on the **left-hand block only**, and leave the right-hand end free to
   slide, so the pair behaves as closely as it can to the pin-and-roller pair
   in the textbook model.
2. Lay a [basswood plank]{Qty: 1, Cat: part} **flat** (1/2 in face up)
   across the knife edges, centered so equal lengths overhang each end.
   Check with the [12-inch ruler]{Qty: 1, Cat: tool} that the load point
   (midspan) is at 12.0 in from each support.
3. Mount the [dial indicator]{Qty: 1, Cat: tool} on the
   [indicator stand]{Qty: 1, Cat: tool} over midspan, plunger vertical, tip
   resting on the **top face** of the beam. Fix the stand to the base board at
   the board's center line: all three spans in Experiment 2 share that
   midpoint, so the stand does not move again for the rest of the lab.
   **Pre-compress the plunger at least 0.45 in** (about half its 1 in
   travel), then rotate the bezel to **zero**.

> **Why 0.45 in and not "a bit".** A top-mounted plunger can only follow the
> beam down as far as it was pushed in to begin with. Past that it lifts off
> the surface and the needle simply stops, still showing a number, which is
> the failure mode worth knowing because it does not look like a failure.
>
> Work out the requirement before you set it: the largest deflection in any
> run in this lab is the flat basswood plank at 500 g, about **0.33 in**. So
> the preload has to exceed 0.33 in with margin, and it also has to leave
> room inside the indicator's 1 in total travel. Half travel satisfies both
> comfortably. 0.1 in is not enough: it runs out partway through the first
> specimen.
>
> Check it rather than trusting it: with the plunger preloaded and zeroed,
> press the beam down by hand roughly 0.4 in and confirm the needle is still
> moving and the tip is still touching. If it is not, you have less preload
> than you think.
4. Measure the specimen with the [digital caliper]{Qty: 1, Cat: tool}:
   width *b* and thickness *h*, each at **three stations** along the length.
   Record the averages on the [worksheet]{Qty: 1, Cat: part}, wooden
   specimens vary by several mils, and *h* enters the prediction **cubed**.

## Record: specimen geometry

| Specimen | *b* (in), avg of 3 | *h* (in), avg of 3 | *I* = *b h*³/12 (in⁴) | *E* (psi, handbook) |
|---|---|---|---|---|
| Basswood plank, flat | ______ | ______ | ______ | ~1.5 × 10⁶ |
| Basswood plank, on edge | ______ | ______ | ______ | ~1.5 × 10⁶ |
| Basswood I-beam, flanges horizontal | see below | see below | ______ | ~1.5 × 10⁶ |
| Aluminum plank, flat | ______ | ______ | ______ | 10.4 × 10⁶ |
| Steel plank, flat | ______ | ______ | ______ | 30 × 10⁶ |

**The I-beam takes more than two numbers.** It is not a rectangle, so
*b h*³/12 does not apply. Measure the flange width and thickness, the web
thickness, and the total depth, then build *I* from three rectangles with the
parallel-axis theorem: the web about its own centroid, plus each flange about
its own centroid plus its area times the square of its distance from the
neutral axis. The nominal section is two 1/2 × 1/4 in flanges with a
1/4 × 1/2 in web between them, giving 1.0 in total depth. Measure the beam in
front of you rather than using those numbers, and record what you measured:

| I-beam dimension | Measured (in) |
|---|---|
| Flange width | ______ |
| Flange thickness | ______ |
| Web thickness | ______ |
| Total depth | ______ |
| *I* (in⁴, from the parallel-axis calculation) | ______ |

5. **Repeatability check before any data:** tap the table, watch the needle
   return to zero, then touch the beam down ~0.05 in and release. If the
   needle does not come back to within ±0.002 in of zero, re-seat the beam
   on the knife edges and re-zero. If it still will not hold zero, the
   indicator stand is flexing rather than the beam settling, and every
   reading you take after that includes the stand's deflection.

> **What this shows:** experimental mechanics is mostly *metrology*. The dial
> gauge resolves 0.001 in, but that resolution is wasted unless the boundary
> conditions are clean and the inputs are honest.
>
> On the boundary conditions: a rounded knife edge is a good **approximation**
> to a simple support (*y* = 0, free rotation), not the thing itself. Friction
> at the contact resists the axial motion the model allows, and under load the
> edge indents a wood beam slightly, which reads as extra deflection. Both are
> small here and both are on your list of suspects in A-3.
>
> On the inputs: *h* enters *I* = *b h*³/12 as the cube, so a 5 % error in
> measured *h* is roughly a 15 % error in *I*. Roughly, because the cube is
> not linear: +5 % in *h* gives +15.8 % in *I* and −13.6 % in predicted δ,
> while −5 % gives −14.3 % in *I* and +16.6 % in δ. Whichever way it goes,
> this is usually the largest error term in the lab, which is why you measured
> *h* three times.
