# Variation 3: Boundary conditions (10 min)

**The question:** the load and the part stay the same, can supports alone
redraw the whole stress picture? (Yes. This is the variation that changes
answers by factors, not percent.)

The part has a **split face at mid-span** (x = 3.0 in from the wall, in the
small section) placed there by the instructor for exactly this exercise.

## 1. Move the load to mid-span (cantilever, load at *a* = 3 in)

1. **By hand:** the wall-section moment falls from
   *M* = 100 × 6 = 600 lb·in to *M* = 100 × 3 = **300 lb·in**; the fillet
   section moment falls from 400 to 100 × 1.0 = **100 lb·in**, so the fillet
   nominal stress is 100 × 0.5 / 0.0208 = 2.4 ksi and the chart peak is
   1.86 × 2.4 ≈ **4.5 ksi**, roughly a quarter of baseline. Tip deflection
   also drops, the outboard half of the beam is now an unloaded straight
   ride-along.
2. Right-click **Force-1 → Edit Definition**, clear the tip face, select the
   **mid-span split face**, keep 100 lbf in-plane. **Run.**
3. Record peak stress, its **location**, and max displacement. Check the
   fillet peak against the ≈ 4.5 ksi prediction, reading the normal-stress
   plot rather than von Mises so it is the same quantity the chart gives.

## 2. Prop the tip (propped cantilever)

1. **By hand, and label the result honestly:** for a **uniform** propped
   cantilever with the load at mid-span, statics plus one compatibility
   condition give a prop reaction *R* = 5*F*/16 ≈ **31 lbf** and a wall
   moment *M*<sub>wall</sub> = 300 − 31.25 × 6 ≈ **112 lb·in**, about 60 %
   less than the unpropped 300 lb·in.

   **Our bar is stepped, and that is not a small correction.** A propped
   cantilever is statically indeterminate, so the reaction is set by the
   *distribution of stiffness* along the beam, not by statics alone. The
   large section near the wall is 3.4 times as stiff as the small one, which
   stiffens the wall end relative to the prop and moves load off the prop
   and back into the wall. Expect the finite element analysis (FEA) reaction to come out **below**
   31 lbf and the wall moment **above** 112 lb·in, by tens of percent.

   The uniform formula is here as the idealization to compare against, and
   the size of the gap is the lesson. If you want the stepped answer to
   compare properly, work the compatibility condition with the two section
   stiffnesses using the reference sheet's stepped-beam derivation.
2. Add the prop: **Simulation tree → Fixtures → right-click → Advanced
   Fixtures → Use Reference Geometry** on the **tip face**, picking the
   reference plane whose normal is the load direction and restraining that
   direction only. Leave the axial and thickness directions free: this is a
   roller, not a clamp. Before running, check the restraint arrows point
   along the load direction only, and after running, check the tip
   displacement is zero in that direction and non-zero in the others. A
   *Roller/Slider* applied to a face restrains motion **normal to that
   face**, so it is the right tool only if the face you pick has its normal
   along the load; on this part the tip end face does not.
3. **Run.** Record: peak stress and location, max displacement, and, 
   important, **Results → List Result Force → Reaction force** on the new
   fixture. Compare that reaction to the ≈ 31 lbf uniform-beam value and say
   which direction it moved and why.

## 3. Reconcile

| Case | Wall/fillet moment (hand) | FEA peak stress | Max displacement | Prop reaction |
|---|---:|---:|---:|---:|
| Baseline: tip load, no prop | 600 / 400 lb·in | (baseline) | (baseline) | n/a |
| Load at mid-span, no prop | 300 / 100 lb·in | | | n/a |
| Load at mid-span + tip prop | ≈ 112 lb·in / small (uniform idealization) | | | ≈ 31 lbf (uniform idealization) |

**B-1.** One fixture turned a determinate cantilever into an
**indeterminate** structure, where did the "extra" equation come from in the
hand calc (compatibility: prop deflection = 0), and where does FEA get it
(it *always* solves compatibility, stiffness methods carry it for free)?

**B-2.** Restore the study to baseline (load back on the tip face, delete
the prop fixture) so the next step starts clean. Before you do: which single
click in this whole session changed the answer the most?

> **What this shows:** in Euler buckling you saw end conditions swing
> *P*<sub>cr</sub> by a factor of 16; here supports swing the moment diagram
> and peak stress by similar factors. Loads are usually known to ±10 %;
> boundary conditions are routinely idealized by ±100 % (is a bolted flange
> "fixed"? is a bearing a "roller"?). When an FEA disagrees with a test, the
> boundary conditions are the first suspects, a lesson the validation
> mini-project will make physical.
