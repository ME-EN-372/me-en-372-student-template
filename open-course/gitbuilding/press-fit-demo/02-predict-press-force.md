# Predict the press force (4 min, every student)

No hardware for this step, calculator out. Use your measured *d*,
*d*<sub>o</sub>, *L*, and δ from the previous page. Material properties:

| Property | Steel pin | PVC hub | Aluminum hub (if used) |
|---|---:|---:|---:|
| *E* (psi) | 30 × 10⁶ | 4 × 10⁵ | 10 × 10⁶ |
| ν | 0.29 | 0.38 | 0.33 |

1. **Geometry factor.** Compute
   *C* = (*d*<sub>o</sub>² + *d*²) / (*d*<sub>o</sub>² − *d*²) = ______.
   (This is the thick-wall Lamé ratio, it grows without bound as the hub
   wall gets thin.)

2. **Interface pressure.** With hub subscript *h* and pin subscript *p*:

   > *p* = δ / ( *d* [ (1/*E*<sub>h</sub>)(*C* + ν<sub>h</sub>) + (1/*E*<sub>p</sub>)(1 − ν<sub>p</sub>) ] )

   Note the pin term (1 − ν<sub>p</sub>)/*E*<sub>p</sub> is about **170×
   smaller** than the hub term for a steel pin in PVC, so the pin contributes
   under 1 % of the total compliance and the soft hub does essentially all of
   the stretching. *p* = ______ psi.

3. **Hub stress check.** The largest stress is the hoop (tangential) stress
   at the hub bore: σ<sub>t,max</sub> = *p C* = ______ psi. Compare with
   PVC's yield of roughly 7 000-8 000 psi. Is the hub still elastic, i.e.,
   is the prediction even valid?

4. **Press force.** Take a dry steel-on-PVC friction coefficient
   *f* ≈ 0.2 (with your instructor's blessing, this is the least-known
   number in the room):

   > *F* = *f p* π *d L* = ______ lbf

5. **Fill in the class prediction table** (also run the low and high ends of
   your δ ± 0.001 in range through steps 2-4):

   | Quantity | δ low | δ nominal | δ high |
   |---|---:|---:|---:|
   | *p* (psi) | | | |
   | *F* predicted (lbf) | | | |

   **Commit before the demo:** write your nominal *F* on the board or poll
   slide. Nobody adjusts a prediction after the press moves.

> **Worked example** (instructor's reference numbers. Check your arithmetic
> against these *scaled to your δ*): for *d* = 0.250 in,
> *d*<sub>o</sub> = 0.84 in, *L* = 0.75 in, δ = 0.002 in:
> *C* ≈ 1.19, *p* ≈ 2 000 psi, σ<sub>t,max</sub> ≈ 2 400 psi (elastic ✓),
> *F* ≈ 0.2 × 2 000 × π × 0.25 × 0.75 ≈ **240 lbf**.

## What this shows

The chain δ → *p* → *F* is Shigley [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4) in one pass: the misfit δ acts like
an internal "pressure source," thick-wall (Lamé) elasticity converts it to an
interface pressure, and friction converts pressure to axial grip. Two design
sensitivities are worth staring at: *F* is **linear in δ** (hence the huge
error bars from ±0.001 in metrology) and **linear in *E*<sub>h</sub>** for a
soft hub.

That second sensitivity is worth following to its conclusion rather than
admiring. Swapping the PVC hub for aluminum at the *same* δ scales the
elastic prediction by the modulus ratio, and the numbers it produces are a
bore hoop stress around 54 ksi, a von Mises stress around 86 ksi, and a
press force above 5000 lbf. The first two are past 6061's yield strength,
so the elastic equation that produced them has stopped applying, and the
third is about five times what the bench press is actually rated for
(0.5 ton, see the arbor press entry). Linear in *E*<sub>h</sub> is true of
the equation and not of the hub.

The design move is to run it backwards: pick the hub stress you are willing
to reach, solve for the δ that produces it, and check the resulting force
against the press rating.
