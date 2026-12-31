[scissor jack]:Parts.yaml#ScissorJack
[caliper]:Parts.yaml#Caliper
[thread gauge]:Parts.yaml#ThreadGauge
[ruler]:Parts.yaml#Ruler

# Screw forensics (4 min)

Before any torque is applied, the class characterizes the screw. The
instructor measures the [scissor jack]{Qty: 1, Cat: tool} screw under the
document camera (or announces the values); each team copies the numbers and
sanity-checks the ones they can see.

1. **Thread form.** Look at the thread profile straight-on (or check with a
   [thread gauge]{Qty: 1, Cat: tool}): is it **Acme** (trapezoidal, 29°
   included angle, most jacks), **square**, or a **V-thread**? Record it, 
   Acme adds sec α factors (α = 14.5°) to the torque equations.
2. **Lead *l*.** With the [caliper]{Qty: 1, Cat: tool}, measure the axial
   distance the traveling nut advances for **one full handle revolution**
   (or measure the pitch *p* thread-to-thread and count starts:
   *l* = *p* for a single-start thread, 2*p* for double-start, jack screws
   are often multi-start, so *check*, don't assume).
3. **Mean diameter *d*<sub>m</sub>.** Measure the major diameter *d* and
   the root (minor) diameter *d*<sub>r</sub>; take
   *d*<sub>m</sub> = (*d* + *d*<sub>r</sub>) / 2 ≈ *d* − *p*/2.
4. **Effective lead at the load.** The scissor linkage means the *platform*
   does not rise one lead per turn. With the [ruler]{Qty: 1, Cat: tool},
   the instructor measures platform height, cranks **exactly 5 turns**, and
   measures again: *l*<sub>eff</sub> = Δ*h* / 5. Record both *l* (at the
   screw) and *l*<sub>eff</sub> (at the load), the prediction step uses
   *l*<sub>eff</sub>, and it **changes with jack height**, so note the
   starting height too.
5. **Lead angle.** Compute tan λ = *l* / (π *d*<sub>m</sub>) and λ in
   degrees.

| Quantity | Value |
|---|---:|
| Thread form (Acme / square / V) | |
| Pitch *p* (in) | |
| Number of starts | |
| Lead *l* = starts × *p* (in/rev) | |
| Major diameter *d* (in) | |
| Mean diameter *d*<sub>m</sub> (in) | |
| Effective lead at platform *l*<sub>eff</sub> = Δ*h*/5 turns (in/rev) | |
| tan λ = *l* / (π *d*<sub>m</sub>) | |
| Lead angle λ (deg) | |

> **What this shows:** every quantity in the Ch. 8 torque equations is a
> *measurable* property of a \$30 hardware-store mechanism. The lead angle λ
> is the whole story of a power screw: unwrap one thread turn and you get an
> inclined plane of slope λ with the load *F* sliding up it, Shigley Eq. 8-1
> is literally the block-on-incline friction problem rolled into a cylinder.
