[soda can]:Parts.yaml#SodaCan
[strain gauge]:Parts.yaml#StrainGauge
[adhesive kit]:Parts.yaml#StrainAdhesive
[surface prep kit]:Parts.yaml#SurfacePrepKit
[tweezers]:Parts.yaml#Tweezers
[calipers]:Parts.yaml#Calipers
[DAQ]:Parts.yaml#DAQ

# Mount the gauges (15 min, or skip if cans are pre-bonded)

> **Time-limited sections:** the instructor may hand out cans with gauges
> already bonded and wired. If so, skim steps 2-6, do steps 1 and 7-8, and
> bank the saved time for the analysis page.

1. **Measure the geometry.** With [calipers]{Qty: 1, Cat: tool}, measure the
   can diameter at mid-height in two orientations and record the mean radius
   *r* = *D*/2. Record the nominal wall thickness *t* = 0.004 in for now (you
   will measure it directly from a cut coupon after the can is opened).

   | Quantity | Trial 1 | Trial 2 | Mean |
   |---|---:|---:|---:|
   | Diameter *D* (in) | | | |
   | Radius *r* = *D*/2 (in) | | | |
   | Wall *t* (in) | (nominal) 0.004 | | |

2. **Choose the gauge site.** Mid-height on the cylindrical sidewall, well
   away from the domed top and bottom (their geometry violates the thin-wall
   cylinder equations) and **at least 1 in from the tab**, never abrade near
   the scored opening.

3. **Prep the surface.** Using the [surface prep kit]{Qty: 1, Cat: part}:
   degrease a ~1 in square patch; abrade lightly with 400-grit through the
   printed lacquer until dull metal shows; apply conditioner and wipe in one
   direction with gauze; apply neutralizer and wipe dry. Do not touch the
   prepped patch with fingers afterward.

4. **Position the gauges.** You need one gauge grid aligned with the **hoop**
   direction (around the circumference) and one with the **axial** direction
   (along the can's height), either a single 0°/90° rosette or two
   single-element [strain gauge]{Qty: 2, Cat: part}s side by side. Handle each
   gauge only with [tweezers]{Qty: 1, Cat: tool}. Stick a piece of cellophane
   tape over the gauge top, use the tape to place it on the prepped patch,
   and check alignment by eye against the can's vertical seam printing, 
   misalignment of a few degrees is fine (cos²θ error < 1 %).

5. **Bond.** Lift the tape hinge, apply one drop from the
   [adhesive kit]{Qty: 1, Cat: part} catalyst-then-adhesive per the kit
   (it is cyanoacrylate and bonds skin in seconds, so handle the gauge by
   its tape hinge, not a fingertip)
   instructions, fold the gauge down, and press with a thumb through the tape
   for a full 60 s. Peel the tape back slowly after 2 min.

6. **Wire up.** Solder or clip leadwires to the gauge tabs and connect each
   gauge as a quarter bridge to the [DAQ]{Qty: 1, Cat: tool} (120 Ω
   completion). Tape the leadwires to the can a half-inch from the gauge so a
   tug on the wire cannot peel the grid.

7. **Zero and settle.** Balance/zero both channels. Watch the reading for
   ~30 s: it should hold within a few με. Drift usually means a marginal bond
   (re-bond) or the can warming in your hands (set it down; handle by the top
   rim from here on).

8. **Record the zeroed baseline** (both channels reading ≈ 0) in the table on
   the next page, the entire measurement is the *change* from this state.

## What this shows

A strain gauge only ever measures **change** relative to when it was zeroed.
Bonding to a can that is *already pressurized* means your zero is the loaded
state, opening the tab is an *unloading* experiment, and the strain change
you record is the negative of the loading strain. This "measure by
unloading" trick is exactly how residual-stress hole-drilling measurements
work in industry, and it is why the sign reasoning in warm-up P-5 matters.
