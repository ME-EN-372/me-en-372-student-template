[polymer beam set]:Parts.yaml#PolymerBeams
[configurable supports]:Parts.yaml#ConfigSupports
[dial indicator]:Parts.yaml#DialIndicator
[weights and hanger]:Parts.yaml#WeightsHangers
[digital caliper]:Parts.yaml#Caliper

# Series 2: Same three configurations, flexible beam (12 min)

Swap in the **FLEX** beam (HDPE) from the [polymer beam set]{Qty: 1,
Cat: part} and repeat the three configurations of Series 1 with the
[configurable supports]{Qty: 1, Cat: part}, both gauges from the
[dial indicator]{Qty: 2, Cat: tool} pair at the **same marked positions** as
Series 1, and loads from the [weights and hanger]{Qty: 1, Cat: tool} set.
If you have not yet measured the FLEX beam's *b* and *h* with the
[digital caliper]{Qty: 1, Cat: tool}, do it before clamping it in.

HDPE is roughly 4× more flexible than acrylic, so the load schedule drops.
Compute each expected deflection **before** you hang the mass, from the
Series-1 reading $\times (E_{\mathrm{acrylic}} / E_{\mathrm{HDPE}}) \times (P_{\mathrm{new}} / P_{\mathrm{old}})$,
and write it in the Predicted column first.

> **The 0.8 in working limit, and why the schedule below is not enough on its
> own.** The gauges have 1.0 in of travel. The nominal Run 2a deflection is
> 0.848 in at 200 g, which already leaves almost nothing, and the margin
> disappears entirely under ordinary variation: at the low end of the quoted
> HDPE modulus range the same run computes to about 1.0 in, and a beam 4 %
> thinner than nominal takes it past 1.1 in. A gauge that runs out of travel
> keeps showing a number, so this failure does not announce itself.
>
> **So the rule is the calculation, not the schedule.** For every run below,
> compute δ from *your* measured *b* and *h* and *your* beam's modulus first.
> If it exceeds **0.8 in**, halve the load and recompute. The masses below are
> a starting point that works for a nominal beam, not a guarantee.

Loads convert to pounds-force with the table on the Series 1 page.

1. **Run 2a, Simply supported** ($L = 24\,\mathrm{in}$, load and Gauge 1 at 12 in,
   Gauge 2 at 6 in): start from **150 g (0.331 lbf)**, which computes to
   about 0.64 in on a nominal beam and holds its margin across the modulus
   and thickness range above. Check your own number before loading; if it
   comes out under 0.5 in you may step up to 200 g.
2. **Run 2b, Cantilever** ($L = 12\,\mathrm{in}$, Gauge 1 at tip, Gauge 2 at 6 in):
   load **50 g (0.110 lbf)**. HDPE creeps visibly. Take the reading at a
   consistent ~5 s after loading, and note whether the needle is still
   moving.
3. **Run 2c, Propped cantilever** (clamp at 0, roller at 24 in, load and
   Gauge 1 at 12 in, Gauge 2 at 18 in): load **300 g (0.661 lbf)**. The
   propped case is the stiffest of the three, so this is the run with the
   most headroom.

## Record: Series 2 (flexible beam)

| Run | Configuration | Load *P* | Predicted δ at Gauge 1 | Gauge 1 reading | Gauge 2 reading |
|---|---|---|---|---|---|
| 2a | Simply supported, $L = 24\,\mathrm{in}$ | ______ lb | ______ in | ______ in | ______ in |
| 2b | Cantilever, $L = 12\,\mathrm{in}$ | ______ lb | ______ in | ______ in | ______ in |
| 2c | Propped cantilever, $L = 24\,\mathrm{in}$ | ______ lb | ______ in | ______ in | ______ in |

**Check as you go:** the same two shape ratios as Series 1 must hold, 
Gauge 2 ≈ 11/16 of Gauge 1 in run 2a, and ≈ 5/16 in run 2b. The ratios are
**independent of *E***: a floppier beam sags more, but into the *same shape*.
If a ratio is off, work down the same list of causes as on the Series 1 page
before blaming a support, and add one more that is specific to this beam: a
gauge tip can indent HDPE noticeably more than acrylic.

> **What this shows:** *E* is a pure scale factor. In
> $\delta = \frac{P L^3}{C E I}$ the boundary conditions set the coefficient *C*
> and the deflected shape, while *E* only stretches the amplitude, which is
> why the gauge-ratio checks pass for both beams while the absolute readings
> differ by the modulus ratio (~4× between acrylic and HDPE). You are also
> meeting a real polymer-engineering complication: **creep**. HDPE keeps
> deflecting slowly under constant load, so "the" deflection depends on when
> you read it, a reminder that the elastic formulas assume a material with
> a single, time-independent *E*, and polymers only approximate that over
> short times.
