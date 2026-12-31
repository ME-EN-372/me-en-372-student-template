[pool noodle]:Parts.yaml#PoolNoodle
[masking tape]:Parts.yaml#MaskingTape
[known weight]:Parts.yaml#KnownWeight
[binder clip]:Parts.yaml#BinderClip
[12-inch ruler]:Parts.yaml#Ruler12in

# Demo 1: Cantilever with end load (3 min)

1. **Build the fixed end.** Lay 8 in of a full-length [pool noodle]{Qty: 1,
   Cat: part} flat on the desk and clamp it down with several tight wraps of
   [masking tape]{Qty: 1, Cat: tool} (or tape plus a heavy textbook on top).
   The clamped length must not rotate, press on it and confirm the noodle
   leaves the desk edge *horizontally*. The overhanging length is the beam:
   it is **40 in** of clear span, measured, not assumed.
2. **Record the zero.** Before any load goes on, read the tip height against
   the [12-inch ruler]{Qty: 1, Cat: tool} taped to its fixed reference. The
   noodle already sags under its own weight, and self-weight sag grows as
   $L^4$ rather than $L^3$, so it does not cancel out of the length check.
   Every deflection below is the difference between the loaded reading and
   this one.
3. **Load it.** Clip a [binder clip]{Qty: 1, Cat: tool} at the free tip and
   hang one water bottle ([known weight]{Qty: 2, Cat: part}) from it. Wait a
   fixed **30 seconds** before reading, and use the same 30 seconds on every
   trial: foam creeps, so letting the dwell vary puts the creep into your
   ratios.
4. **Observe against predictions.** Walk the class through the three features
   they sketched: the noodle leaves the tape **horizontal** (zero slope at the
   fixed end), the **slope is largest at the free tip**, and the *change in
   tilt from one tape ring to the next* is largest **near the wall**, where
   the bending moment $M = P \cdot x$ (measured from the tip) is largest. Compare
   adjacent rings, not the absolute tilt of any one ring: curvature is the
   rate at which slope changes.
5. **Linearity check (PQ-1).** Read the tip height, subtract the zero from
   step 2, and record it below. Then hang the **second identical bottle** on
   the same clip, wait the same 30 seconds, and read again.
6. **Length check (PQ-2).** Swap in the **half-length noodle**, same taped
   fixed end, **20 in** of clear span, one bottle at the tip. Take a fresh
   zero, then load and read.

## Record

| Trial | Clear span *L* | Load *P* | Zero reading | Loaded reading | δ = difference | Predicted ratio | Observed ratio |
|---|---|---|---|---|---|---|---|
| 1 (baseline) | 40 in | 1 bottle | ______ | ______ | ______ in | 1.0 | 1.0 |
| 2 (double load) | 40 in | 2 bottles | ______ | ______ | ______ in | 2× trial 1 | ______ |
| 3 (half span) | 20 in | 1 bottle | ______ | ______ | ______ in | 1/8 × trial 1 | ______ |

*(Foam creeps, the section flattens a little where the clip grips, and the
clamp is never perfectly rigid, so the observed ratios will not be exact.
What this apparatus can show is the direction and the rough size of each
effect. How close it gets is not something anyone has measured on this
setup, so record what you see rather than checking it against a tolerance.)*

> **What this shows:** the cantilever tip deflection is
> $\delta = \dfrac{P L^3}{3 E I}$ (Shigley Table A-9, case 1). Deflection is **linear
> in *P***, doubling the bottles doubles δ, which is exactly the property
> that makes **superposition** legal later. And it is **cubic in *L***, 
> halving the span cuts δ by 8×, which is why span is almost always the
> dominant design variable for stiffness.
>
> **\$0 repeat-at-your-seat version:** every student can slide a flexible
> steel [12-inch ruler] flat on the desk so ~8 in overhangs, press the desk
> end down with a hand (that hand is the fixed support), and flick the tip, 
> same boundary conditions, pocket scale.
