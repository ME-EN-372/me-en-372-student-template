[worksheet]:Parts.yaml#Worksheet

# Stress analysis and DE-Goodman safety factor (15 min)

Now run the Ch. 7 method at **each candidate section**, using the geometry
from Step 2 and the local *M* and *T* from Step 3. Record everything in the
[worksheet]{Qty: 1, Cat: tool} table below. Assume a salvaged steel shaft is
cold-drawn 1040-class steel unless your scenario card says otherwise:
*S*<sub>ut</sub> = 85 kpsi = **85,000 psi**, *S*<sub>y</sub> = 71 kpsi =
**71,000 psi**.

> **Units, before anything else.** Your moments are in lbf·in and your
> diameters in inches, so every stress that comes out of these equations is
> in **psi**, and every strength you divide by has to be in psi too. Typing
> 85 where 85,000 belongs makes *n* come out a thousand times too small, and
> the answer looks so wrong that people go hunting for an algebra error
> instead. Work the whole table in psi and convert to kpsi only when you
> write the answer down.

## 1: Fatigue stress-concentration factors

Convert the chart *K*<sub>t</sub> values to fatigue values with the notch
sensitivity *q* (Shigley Eq. 6-32):

> *K*<sub>f</sub> = 1 + *q* (*K*<sub>t</sub> − 1)  and  *K*<sub>fs</sub> = 1 + *q*<sub>s</sub> (*K*<sub>ts</sub> − 1)

Take *q* and *q*<sub>s</sub> from the worksheet's Fig. 6-26 and 6-27
excerpts (Fig. 6-26 for bending, Fig. 6-27 for torsion), **using the radius
you measured**. They are not the same number as each other and neither is a
constant: at *S*<sub>ut</sub> = 85 kpsi, a genuinely small *r* = 0.010 in
gives roughly *q* = 0.57 and *q*<sub>s</sub> = 0.63, while *q* reaches about
0.8 only near *r* = 0.10 in.

If time is short, the class may use *q* = *q*<sub>s</sub> = 0.8 as a **fixed
classroom assumption**, written down as one. Do not describe it as the
typical value for a small fillet, because for a small fillet it is not.

## 2: Endurance limit

Build the corrected endurance limit (Shigley Eqs. 6-10 to 6-19):

> *S*<sub>e</sub> = *k*<sub>a</sub> *k*<sub>b</sub> *S*'<sub>e</sub>,  with  *S*'<sub>e</sub> = 0.5 *S*<sub>ut</sub>

- *k*<sub>a</sub> (surface): machined/cold-drawn → *k*<sub>a</sub> = *a* *S*<sub>ut</sub><sup>*b*</sup> = 2.70 · (85)<sup>−0.265</sup> ≈ **0.83**
- *k*<sub>b</sub> (size): for *d* in 0.11-2 in, *k*<sub>b</sub> = (*d* / 0.3)<sup>−0.107</sup>, compute for **your** *d* at each section
- Take *k*<sub>c</sub>, *k*<sub>d</sub>, *k*<sub>e</sub> and *k*<sub>f</sub>
  = 1 for this exercise, and write that down as an assumption rather than
  leaving it silent. In particular *k*<sub>e</sub> = 1 means this is the
  **50 % reliability** endurance limit, the median estimate, not a design
  value for a shaft anyone would ship. *k*<sub>d</sub> = 1 assumes room
  temperature, and *k*<sub>f</sub> = 1 assumes nothing else is degrading a
  shaft that came out of a scrap bin.

## 3: DE-Goodman at each section

For a rotating shaft with steady torque (*M*<sub>a</sub> = *M*,
*T*<sub>m</sub> = *T*, *M*<sub>m</sub> = *T*<sub>a</sub> = 0), Shigley
Eq. 7-8 collapses to:

> 1/*n* = (16 / (π *d*³)) · [ 2 *K*<sub>f</sub> *M*<sub>a</sub> / *S*<sub>e</sub> + √3 · *K*<sub>fs</sub> *T*<sub>m</sub> / *S*<sub>ut</sub> ]

Sanity anchors as you go: the nominal stresses are
σ = 32 *M* / (π *d*³) and τ = 16 *T* / (π *d*³), for *d* = 0.5 in,
π *d*³ / 32 ≈ 0.0123 in³, so *M* = 50 lbf·in gives σ ≈ 4.1 kpsi *before*
the concentration factor.

| Quantity | Section 1 | Section 2 | Section 3 |
|---|---:|---:|---:|
| *d* (in) | | | |
| *M*<sub>a</sub> (lbf·in) | | | |
| *T*<sub>m</sub> (lbf·in) | | | |
| *K*<sub>f</sub> | | | |
| *K*<sub>fs</sub> | | | |
| *k*<sub>b</sub> = (*d*/0.3)<sup>−0.107</sup> | | | |
| *S*<sub>e</sub> (psi) | | | |
| 1/*n* (Eq. 7-8) | | | |
| ***n* (fatigue safety factor)** | | | |

4. Also spot-check **first-cycle yielding** at the worst section (the check
   behind Shigley Eq. 7-15), using the **theoretical** *K*<sub>t</sub> and
   *K*<sub>ts</sub> rather than the fatigue factors:
   σ'<sub>max</sub> =
   [ (32 *K*<sub>t</sub> *M* / π *d*³)² + 3 (16 *K*<sub>ts</sub> *T* / π *d*³)² ]<sup>1/2</sup>,
   and *n*<sub>y</sub> = *S*<sub>y</sub> / σ'<sub>max</sub>. Notch
   sensitivity is a fatigue idea: it describes how much of the theoretical
   concentration a material actually feels over many cycles. On the first
   cycle the elastic peak is the full *K*<sub>t</sub> value, so using
   *K*<sub>f</sub> here understates the peak stress and overstates
   *n*<sub>y</sub>.
5. **Circle the smallest *n*.** That section is the computed critical section
   **under the assumed properties**, which is not the same as the shaft's
   real weak link. You assumed the alloy, you assumed the surface condition,
   and you assumed 50 % reliability, on a part whose history nobody knows.
   Write the conclusion as "the critical section under assumed cold-drawn
   1040 properties", and if there is time, redo the worst section with
   *S*<sub>ut</sub> 20 % higher and 20 % lower to see how much the ranking
   moves.

> **What this shows:** in a **bending-dominated** section with the endurance
> limit held fixed, the safety factor scales as
> *n* ∝ *d*³ / *K*<sub>f</sub>*M*. That is a reading aid, not the ranking
> equation: the full Eq. 7-8 also carries the torsion term,
> *K*<sub>fs</sub>, *S*<sub>ut</sub>, and a *k*<sub>b</sub> that itself
> depends on *d*, so two sections can be ranked the wrong way round by the
> short version. Rank with the full equation and use the proportionality
> only to see *why* a section won.
> A section can win (fail first) by having a smaller *d*, a bigger local
> *M*, or a bigger *K*<sub>f</sub>. The *d*³ makes diameter powerful:
> stepping a shaft down 20 % cuts strength almost in half, which is why the
> small-diameter side of a shoulder is so often the loser even when its
> moment is modest.
