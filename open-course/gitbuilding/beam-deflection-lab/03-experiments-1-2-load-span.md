[hooked weight set]:Parts.yaml#HookedWeights
[fish scale]:Parts.yaml#FishScale
[basswood plank]:Parts.yaml#BasswoodPlank
[support blocks]:Parts.yaml#SupportBlocks
[dial indicator]:Parts.yaml#DialIndicator

# Experiments 1 & 2: Load and span (15 min)

## Experiment 1: Vary the load (span fixed at 24 in)

Keep the flat [basswood plank]{Qty: 1, Cat: part} from Setup on the 24 in
span, [dial indicator]{Qty: 1, Cat: tool} zeroed.

1. Hang the empty hanger from the [hooked weight set]{Qty: 1, Cat: tool} at
   midspan. **Seat it in the hanger saddle rather than looping it over the
   top face**, and check the gauge tip is on bare beam with the hanger clear
   of it. A loop thrown over the top can sit under the plunger, in which case
   the gauge reads the loop rather than the beam, and it can pull the load
   line off center. If your station has no saddle, hook the hanger from below
   and keep the top face clear.

   Then re-zero with the empty hanger in place, so the hanger's own weight
   drops out and *P* means the added masses only.
2. Add masses in **100 g increments up to 500 g**. At each step wait ~3 s
   for the wood to settle, then record the dial reading.
3. Remove all masses and confirm the needle returns to within ±0.003 in of
   zero (wood creeps a little; note the residual).
4. If you doubt a mass marking, weigh the **whole 500 g stack at once** on the
   [fish scale]{Qty: 1, Cat: tool} and record it. Do not try to weigh the
   masses individually: the scale reads to 0.1 lb, about 50 g, so it cannot
   resolve a 100 g increment to better than half of it. The calibrated set is
   your datum for the individual masses. What the scale is good for here is
   catching a gross error, such as a missing or mislabelled mass in the stack.

| Load *P* | (lb) | Measured δ (in) | δ/P (in/lb) |
|---|---|---|---|
| 100 g | 0.220 | ______ | ______ |
| 200 g | 0.441 | ______ | ______ |
| 300 g | 0.661 | ______ | ______ |
| 400 g | 0.882 | ______ | ______ |
| 500 g | 1.102 | ______ | ______ |

**Check as you go:** the right-hand column should be **constant**, that
constant is your beam's compliance 1/*k* = *L*³/(48 *E I*).

## Experiment 2: Vary the span (load fixed at 500 g)

You already have the 24 in reading from Experiment 1. Repeat it at 18 in and
at 12 in, which is **2 new readings**, not 3.

**Never move a support with load on the beam.** A loaded beam is storing
strain energy, the blocks are what is holding it, and sliding one out from
under it drops the beam, pinches whatever is between it and the board, and
releases the stored energy all at once. Take it apart and rebuild it, in this
order, for each new span:

5. **Unload completely.** Lift the mass stack off and set it on the bench,
   then take the empty hanger off the beam.
6. **Move both [support blocks]{Qty: 1, Cat: part}** to the next pair of
   bearing-line marks on the base board, 18 in and then 12 in. The marks are
   symmetric about the board's center, so midspan does not move and the
   indicator stand stays where it is.
7. **Re-center the unloaded beam** on the knife edges, equal overhang at each
   end, and check it does not rock corner to corner.
8. **Rehang the empty hanger**, confirm the gauge tip is still on the beam and
   still preloaded, then **zero the bezel**. Zeroing with the empty hanger on
   is the same convention as Experiment 1, so the two sets of readings mean
   the same thing.
9. **Add the 500 g gently**, in the same increments, and record δ.

| Span *L* (in) | Measured δ (in) | δ / L³ (× 10⁻⁶ in⁻²) |
|---|---|---|
| 24 | ______ | ______ |
| 18 | ______ | ______ |
| 12 | ______ | ______ |

**Check as you go:** going 24 → 12 in halves the span, so δ should drop by
a factor of ≈ 8, and the δ/*L*³ column should be constant.

> **What this shows:** Experiment 1 demonstrates **linearity**, δ ∝ *P*, 
> which is what lets you treat a beam as a linear spring (*P* = *k* δ) and
> lets **superposition** work for combined loads. Experiment 2 demonstrates
> the **cubic span law**, δ ∝ *L*³, which is the most consequential exponent
> in stiffness design.
>
> Put a number on it, and be careful which way round you do the arithmetic.
> Since *k* ∝ 1/*L*³, doubling stiffness needs *L* to fall to 2<sup>−1/3</sup>
> = 0.794 of its original value, which is a **20.6 % span reduction**. A tempting
> round number like 26 % overshoots: cutting the span by 26 %
> multiplies stiffness by 1/0.74³ = **2.47**, rather more than doubling it.
> Both facts fall straight out of integrating *E I* d²*y*/d*x*² = *M*(*x*)
> for the simply supported case (Shigley Table A-9, case 5).
