[weld coupons]:Parts.yaml#WeldCoupons
[fillet gauge]:Parts.yaml#FilletGauge
[caliper]:Parts.yaml#Caliper
[worksheet]:Parts.yaml#Worksheet

# Stations: measure legs, compute allowable load (25 to 30 min)

Rotate through the stations (6 to 8 min each). At each station your team
measures every [weld coupons]{Qty: 3, Cat: part} coupon present and computes
its allowable load per inch. Divide the labor: one member gauges, one runs
the [caliper]{Qty: 1, Cat: tool}, one computes, all record on the
[worksheet]{Qty: 1, Cat: tool}.

## Measure

1. Read **both legs** with the [fillet gauge]{Qty: 1, Cat: tool}
   (Step 2 technique); record the **smaller** as the design leg *h*.
   Round down to the nearest gauge blade.
2. Check the **concave-throat** blade; flag any coupon whose face fails
   the tab check.
3. Measure the **weld length** *L* with the caliper. If the bead ends in
   ragged craters, measure only the full-size length.
4. Note visible defects (undercut notch at the toe? surface porosity?
   suspiciously smooth cold lap?), full defect naming comes in Step 4.

## Compute

Per Shigley's allowable-stress method, with E70XX-class weld metal
(*S*<sub>ut</sub> = 70 kpsi) and the AISC/AWS allowable for fillet welds in
shear (Shigley Table 9-3 / 9-6):

> τ<sub>allow</sub> = 0.30 *S*<sub>ut,electrode</sub> = 0.30 × 70 = **21 kpsi**  
> Allowable load per unit length:  *F*'<sub>allow</sub> = τ<sub>allow</sub> · 0.707 *h* = 21 000 × 0.707 *h*  (lbf per inch of weld)  
> Whole-coupon allowable load:  *F*<sub>allow</sub> = *F*'<sub>allow</sub> · *L*

Anchor values (also printed on the worksheet):

| Leg *h* (in) | Throat 0.707 *h* (in) | *F*'<sub>allow</sub> (lbf/in) |
|---:|---:|---:|
| 1/8 | 0.088 | ≈ 1 860 |
| 3/16 | 0.133 | ≈ 2 780 |
| 1/4 | 0.177 | ≈ 3 710 |
| 5/16 | 0.221 | ≈ 4 640 |
| 3/8 | 0.265 | ≈ 5 570 |

Coupon data table (one row per coupon; extend on the worksheet):

| Coupon no. | Leg 1 (in) | Leg 2 (in) | Design *h* = min (in) | Throat 0.707 *h* (in) | *L* (in) | *F*'<sub>allow</sub> (lbf/in) | *F*<sub>allow</sub> (lbf) | Defects seen |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |

5. When all stations are done, **rank every coupon** by
   *F*'<sub>allow</sub> (per-inch basis, so length differences don't hide
   a skinny bead). Keep the ranking for Step 5.

> **What this shows:** allowable load scales **linearly with the leg**, 
> *F*' ∝ *h*, so a 3/16 bead carries only 75 % of a 1/4 bead per inch, no
> matter how good it looks. And under this course's smaller-leg rule a
> lopsided 1/4 × 1/8 fillet computes as a 1/8 fillet, so the extra metal
> buys nothing in the rating. Be careful how you say that: the true throat
> of that section is 0.112 in rather than 0.088 in (Step 2's unequal-leg
> formula), so the extra metal is not doing *nothing*, it is doing
> something the conservative rule declines to count.
>
> The 0.30 *S*<sub>ut</sub> allowable also quietly carries the safety
> factor. The nominal code shear strength is 0.60 *S*<sub>ut</sub>, and
> dividing by the allowable-stress-design factor of 2 gives the 0.30 you
> used. So the **nominal** strength before the factor is about double the
> allowable. That is not a measurement of what this weld metal would
> actually take, which nobody here has tested.
