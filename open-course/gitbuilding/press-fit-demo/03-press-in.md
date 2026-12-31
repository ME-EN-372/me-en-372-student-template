[arbor press]:Parts.yaml#ArborPress
[dowel pin]:Parts.yaml#DowelPins
[PVC hub]:Parts.yaml#PVCHub
[spring scale]:Parts.yaml#SpringScale
[C-clamp]:Parts.yaml#CClamp

# Press it in and measure the force (5 min, instructor at the press)

The pin leaves the hub along the ram axis, so stand beside the press rather than in line with it.

Share what you see as it happens; one of you is the designated **scale
reader**, one the **recorder**.

> **Force measurement via the handle.** The [arbor press]{Qty: 1, Cat: tool}
> multiplies handle force by its mechanical advantage
> *MA* ≈ *L*<sub>handle</sub> / *r*<sub>pinion</sub>. The demonstrator pulls
> the handle **through** the [spring scale]{Qty: 1, Cat: tool} hooked at a
> marked grip point, so **ram force = MA × scale reading**.
>
> **That geometric ratio is an estimate, not the number to use.** Harbor
> Freight publishes **20:1** for its bench presses, so treat the lever
> geometry as a starting guess and nothing more. Friction in the rack and
> pinion, handle flex, and where the hand actually grips all move the real
> ratio, and they move it in the direction that makes your ram force an
> overestimate. Before class the instructor **calibrates** *MA* by pressing
> the bare ram onto a known scale at three or four points across the working
> range, then writes the measured value on the press: *MA* = ______.
>
> Calibrating at several loads rather than one is the point: if the ratio
> drifts with load, a single-point calibration hides it, and every ram force
> in the table inherits the error.

1. **Stage the parts.** Seat the [PVC hub]{Qty: 1, Cat: part} on the press
   table over the through-hole (so the pin has somewhere to go), and start
   the [dowel pin]{Qty: 1, Cat: part} square in the bore chamfer by hand.
   Check squareness by eye from two directions, a cocked pin scores the
   bore and wrecks the force reading.

2. **Class watches the zero.** Lower the ram to just touch the pin; scale
   reads ≈ 0. Recorder notes the marked grip point being used.

3. **Press, slowly, and record force against engagement.** The demonstrator
   pulls smoothly through the scale. If the force runs far past the
   prediction, stop and re-measure the pin and bore: the interference is
   wrong, not the press. The reader calls the reading; the recorder logs it
   against how far the pin has entered the hub, because that is what makes
   the table a test of the model rather than a set of numbers. Mark the pin
   at 1/4, 1/2 and 3/4 of the hub length beforehand so the engagement is
   readable.

   | Event | Engaged length (in) | Scale reading (lbf) | × MA = ram force (lbf) |
   |---|---:|---:|---:|
   | Breakaway / first motion (peak) | ~0 | | |
   | Quarter engaged | 0.19 | | |
   | Half engaged | 0.38 | | |
   | Fully engaged | 0.75 | | |
   | Pin translating through (past full engagement) | 0.75 | | |
   | Class median prediction at full engagement (from step 2 page) | 0.75 | n/a | |

4. **Listen and look.** Expected observations to call out: a slight creak at
   first motion; steady force during travel (unlike buckling, nothing about
   this is unstable); the hub visibly *swelling* is too small to see on PVC
, but a clear FDM-printed hub (Prototyping Lab option) shows whitening /
   strain rings around the bore.

5. **Compare on the spot.** Measured full-engagement force against the class
   median prediction. Do not check it against a tolerance: nobody has
   measured what this apparatus can hold, and the two inputs it depends on,
   δ and *f*, are a difference of two caliper readings and a handbook range
   respectively. Say instead which direction the miss went, and which of
   those two inputs more plausibly explains it.

6. **No-press fallback.** If using the [C-clamp]{Qty: 1, Cat: tool} variant
   (small δ only): the comparison becomes qualitative, students rank
   predicted forces for two different hubs, then feel/observe which one
   takes visibly more clamp effort. The theory chain is identical.

## What this shows

*F* = *f p* π *d L*<sub>engaged</sub> says the force is **proportional to
engaged length**, so while the pin is entering, the force should climb in a
straight line, not sit on a plateau. For the worked example that is about
60 lbf at a quarter engaged, 120 lbf at half, and 240 lbf at full
engagement. Only after the whole hub length is engaged, with the 1 in pin
still translating through the 0.75 in hub, does the engaged length stop
growing and the force level off.

That ramp is the thing to look for in your table, and the slope is the
quantitative check: d*F*/d*L* should come out near *f p* π *d*. Compare the
slope you measured with the one your predicted *p* gives.

The breakaway peak riding above the sliding value is static against kinetic
friction. That difference, plus the fact that *f* for a steel pin in PVC is
a handbook range rather than a measured number, is why press-force
predictions carry error bars of tens of percent even when the geometry is
known exactly.
