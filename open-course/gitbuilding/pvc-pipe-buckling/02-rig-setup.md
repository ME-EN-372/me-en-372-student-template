[PVC pipe]:Parts.yaml#PVCPipe
[PVC cutter]:Parts.yaml#PVCCutter
[calipers]:Parts.yaml#Calipers
[PVC cap]:Parts.yaml#PVCCap
[eye bolt]:Parts.yaml#EyeBolt
[luggage scale]:Parts.yaml#LuggageScale
[duct tape]:Parts.yaml#DuctTape

# Build the loading rig (before class, ~10 min once)

The trick of this rig: a luggage scale measures **tension** in its strap, but
if the strap pulls the *top of the pipe straight down*, that tension equals
the **compression** in the pipe. So the demonstrator simply pulls down on the
scale handle and reads the axial load directly.

## One-time preparation

1. Cut two [PVC pipe]{Qty: 2, Cat: part} sticks into **48 in, 42 in, 36 in,
   and 24 in** test lengths with the [PVC cutter]{Qty: 1, Cat: tool}. One
   10 ft stick is not enough: the four lengths total 150 in, so cut 48, 42,
   and 24 from the first stick and 36 from the second (the second stick's
   remainder makes spare 48 in and 36 in pipes). Deburr the cut ends so they
   sit flat. Label each pipe with its length in marker.

   Then **measure what you cut**: the outside diameter and the wall
   thickness with [calipers]{Qty: 1, Cat: tool}, at three places on each
   pipe. The prediction table's 0.804 in ID is a manufacturer average,
   walls vary between production runs, and *I* goes as the fourth power of
   diameter, so a wall that runs thick or thin moves every prediction on
   the next page. Use your measured numbers if they differ.
2. Drill a 1/4 in hole through the center of the flat top of the
   [PVC cap]{Qty: 1, Cat: part} and bolt the [eye bolt]{Qty: 1, Cat: part}
   through it (washer each side, nut inside). The eye now sits exactly on
   the pipe centerline, this keeps the pull **axial**, which is what the
   Euler model assumes.
3. Press the cap (do not glue it) onto the top of the test pipe and clip the
   [luggage scale]{Qty: 1, Cat: tool} hook or strap into the eye.
4. **Scale check:** hang a known weight (a backpack you have weighed, or a
   gallon jug of water ≈ 8.3 lb) from the scale and confirm the reading is
   within ±5 %. Set the scale to **lb** and enable **peak-hold / data lock**
   if it has one.
5. Stand the pipe vertically on the floor on a tab of
   [duct tape]{Qty: 1, Cat: tool} (sticky side up under the pipe end on hard
   floors) so the bottom cannot skate. Carpet needs no tape.

## How the load path works

| Element | Role | Idealized end condition |
|---|---|---|
| Floor + tape tab | bottom end: can rotate, cannot translate | **pinned** |
| Cap + eye bolt + strap | top end: pulled down along axis, steadied by hand, free to rotate | **pinned** |
| Luggage scale in the strap line | reads strap tension = pipe compression |  |

Steady the pipe near the top with your free hand, fingertips only, just
enough to keep it vertical before loading. Do not grip it; a firm grip adds
restraint and raises the apparent *P*<sub>cr</sub> above the pinned-pinned
prediction.

## What this shows

End conditions are not a textbook abstraction, they are *choices you build
into the fixture*. The rounded cap and the flat floor both allow end
rotation, which is exactly the *K* = 1.0 pinned-pinned idealization the
class just used in its predictions. In Step 4 you will deliberately change
the fixturing (clamp one end) and watch *K* change the answer.
