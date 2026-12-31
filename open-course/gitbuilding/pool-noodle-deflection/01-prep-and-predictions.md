[pool noodle]:Parts.yaml#PoolNoodle
[masking tape]:Parts.yaml#MaskingTape
[known weight]:Parts.yaml#KnownWeight
[binder clip]:Parts.yaml#BinderClip
[12-inch ruler]:Parts.yaml#Ruler12in

# Prep and predictions (3 min)

## Instructor prep (before class)

1. Lay out four to six [pool noodle]{Qty: 6, Cat: part}s at the front desk,
   **all from the same pack** so the diameter and foam grade match. Cut one
   noodle to **half length** (~30 in) with scissors, you will use the
   long/short pair for the $L^3$ check in the cantilever demo. What matters
   for that check is the **clear span**, the overhanging length, not the
   noodle's overall length: with 8 in of noodle inside the clamp, a 60 in
   noodle gives a 52 in clear span and a 30 in one gives 22 in, and $(22/52)^3$
   is 0.076, nowhere near the 1/8 the demo is meant to show. So set the
   clear spans deliberately: at demo time, position the long noodle so
   exactly **40 in** overhangs and the short one so exactly **20 in**
   overhangs. Mark both clamp lines with tape and measure the overhangs
   rather than trusting the cut.
2. With [masking tape]{Qty: 1, Cat: tool}, wrap a ring around each noodle
   every ~6 in. The evenly spaced rings turn the noodle into a curvature
   visualizer. Curvature is the **rate of change of slope**, so what the
   audience should compare is the *difference in tilt between adjacent
   rings*, which is largest where the bending moment is largest.
3. Fill 2-3 identical water bottles ([known weight]{Qty: 3, Cat: part}) and
   weigh one textbook; write its weight on a piece of tape on the cover.
   Attach a [binder clip]{Qty: 3, Cat: tool} at each planned load point so a
   bottle can hang from the wire handles.
4. Have a [12-inch ruler]{Qty: 1, Cat: tool} ready to measure tip and midspan
   deflections. Tape it upright to a fixed reference (a chair back works) so
   every reading in a demo comes off the same datum, and keep a second desk
   available for the fixed-fixed demo span.

## Student predictions (in class, before any loading)

Everyone sketches, no exceptions, and no revising later. In your notes, draw
three boxes and in each one **sketch the deflected shape you predict**,
exaggerated, then commit a photo of the three sketches to
[`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in your course repository before anything is loaded,
for:

| # | Configuration | Load | Sketch must show |
|--:|---|---|---|
| 1 | Cantilever (one end fixed, other free) | Weight at the free tip | Slope at the wall, slope at the tip, where curvature is biggest |
| 2 | Simply supported (both ends on supports) | Weight at midspan | Slope at each support, location of max deflection |
| 3 | Fixed-fixed (both ends clamped) | Weight at ~1/3 span (offset) | End slopes, location of max deflection, any inflection points |

Also write one-line answers to these two prediction questions, you will
check both by measurement:

- **PQ-1.** If the tip load on the cantilever doubles, the tip deflection
  will be ______ × the original.
- **PQ-2.** If the cantilever's length is cut in half (same load), the tip
  deflection will be ______ × the original.

> **What this shows:** the deflected-shape sketch is the graphical form of
> the boundary conditions you will later impose as integration constants in
> $E I \, d^2 y/dx^2 = M(x)$: fixed end gives $y = 0$ and $dy/dx = 0$;
> simple support gives $y = 0$ only, with the rotation free; free end puts no
> condition on *y* and instead matches the internal moment and shear to
> whatever is applied there. For the tip-loaded cantilever in Demo 1 that
> means $M = 0$ but $V = P$ at the tip, not $V = 0$. Zero shear at a free
> end is the **unloaded** case.
