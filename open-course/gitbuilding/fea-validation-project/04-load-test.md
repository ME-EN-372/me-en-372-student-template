[digital caliper]:Parts.yaml#DigitalCaliper
[dial indicator]:Parts.yaml#DialIndicator
[luggage scale]:Parts.yaml#LuggageScale
[C-clamp]:Parts.yaml#CClamp
[hanging mass]:Parts.yaml#HangingMass
[S-hook and string]:Parts.yaml#SHookString

# Session 2a: Load test (≈ 30 min)

## 1. Measure the part you actually got (5 min)

With the [digital caliper]{Qty: 1, Cat: tool}, measure and record: arm width,
arm thickness (three places, FDM thickness wanders), hole diameter, and
hole-to-tab distance. Recompute your hand *y* and σ with the **as-printed**
dimensions; note thickness enters *I* as *h*³, so a 0.2 mm thin print on a
6 mm arm is already a ~10 % stiffness error. This corrected hand value rides
next to the committed one, the commitment does not get edited.

## 2. Mount (5 min)

1. Clamp the tab flat to the bench edge with two
   [C-clamp]{Qty: 2, Cat: tool}s, sandwiching the tab between two flat
   scraps so the clamp feet don't dig point loads into the plastic. The
   clamp line must sit at the tab's inner edge, the same line your FEA
   fixture used. Arm cantilevers horizontally over the floor.
2. Thread the [S-hook and string]{Qty: 1, Cat: tool} through the loading
   hole.
3. Set up the [dial indicator]{Qty: 1, Cat: tool} (on a magnetic base or
   book stack) with the plunger vertical on top of the arm at the
   loading-hole station; zero it, no indicator? Fix the caliper depth rod
   or a mm-grid card behind the tip and sight it. Record ±0.2 mm.

## 3. Service-load deflection (10 min)

1. Hang the first [hanging mass]{Qty: 2, Cat: tool} (1 kg) gently, no
   drop-loading; a dropped mass more than doubles the instantaneous force.
   Read and record deflection.
2. Add the second 1 kg (total 2 kg = the committed service case). Record
   deflection. Expect the order of **~1 mm** for designs near the nominal
   example.
3. Unload fully and confirm the indicator returns to about zero. **If a
   permanent offset remains, record it, and then find out what it is
   before you call it yield.** A residual reading has at least five
   plausible causes here, and yielding is only one of them:
    - the **clamp slipped**, or the bracket seated further into the jaws;
    - the **hole or the hook bedded in**, which is local crushing at the
      contact rather than yielding of the arm;
    - **PLA crept** under load and has not fully recovered yet, the same
      effect item 4 below tells you to watch for, and it recovers over
      minutes;
    - the **indicator stand moved** between readings;
    - the arm genuinely **yielded below the service load**.

   Check them in that order: re-zero and reload, watch the reading over a
   minute to see whether it recovers, look at the clamp and the hole under
   good light. Only if the offset is repeatable, does not recover, and the
   fixture is unmoved is it yield. Either way it is a result worth writing
   down, but the diagnosis in step 5 depends on which one it was.

   Then repeat for a total of **3 load cycles** and report mean ± spread.
4. Watch for **creep**: PLA at room temperature visibly relaxes in tens of
   seconds. Read the indicator ~5 s after loading, consistently, and note
   any drift over 30 s, one more thing linear elastic FEA does not model.

## 4. Load to failure (10 min)

1. Remove the indicator and masses. Hook the
   [luggage scale]{Qty: 1, Cat: tool} into the string. **Set a second
   student filming the display**, close enough to read the digits.
2. Pull **straight down, slowly and smoothly** (~10 s ramp), a jerk adds
   dynamic load your prediction never claimed to cover. Your hand drops
   when the part lets go, so keep the floor under the pull clear.
3. At fracture: photograph the broken part **before moving it**, and note
   the failure surface location and its angle to the layer lines.
4. Scrub back through the video and read **the largest value displayed
   before the part let go**. That is your failure load.
5. Sweep fragments; keep the two largest pieces for the diagnosis step.

> **Why film it instead of reading the scale afterwards.** This scale has no
> true peak capture, whatever the packaging says. Its display lock waits for
> the reading to *stabilise*, which is exactly what a brittle fracture never
> lets it do: the load vanishes in a fraction of a second, so the number left
> on the screen comes from after the part broke. A phone at 30 frames per
> second catches the last frame before failure, which is the number you
> want. If your lab has a force gauge with genuine peak capture, use that
> instead and say so in the memo.
>
> A slow ramp matters for the same reason: the slower you load, the smaller
> the gap between the last frame and the true peak.

## Data table

| Quantity | Committed | Corrected hand (as-printed dims) | Measured |
|---|---:|---:|---:|
| Deflection at 1 kg (mm) | n/a | | |
| Deflection at 2 kg (mm) | | | mean ± spread |
| Failure load (N) | | | last frame before fracture |
| Failure location | (words) | | photo # |

> **What this shows:** the fixture *is* a boundary condition made of steel
> and plywood. If the clamps allow the tab to lift even slightly, your
> "fixed" support is partially pinned and measured deflection runs high, 
> the same end-condition (*C*) lesson as the ruler-buckling lab, now in the FEA
> validation context. And the three-cycle repeat with mean ± spread is the
> difference between a measurement and an anecdote: you cannot diagnose a
> 15 % model error with a ±30 % measurement.
