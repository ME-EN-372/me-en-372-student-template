[gear set]:Parts.yaml#GearIdSet
[calipers]:Parts.yaml#Calipers
[worksheet]:Parts.yaml#Worksheet

# Station 4: Lewis/AGMA bending stress on a measured tooth, then reconcile (13 min)

## Bending stress from your own measurements (8 min)

A gear tooth is a short cantilever loaded at its tip. You will compute the
root bending stress for a real tooth using dimensions you measure yourself.

1. Take the designated spur gear from the [gear set]{Qty: 1, Cat: part}
   (or the sun gear you measured at Station 2). With the
   [calipers]{Qty: 1, Cat: tool}, record:
   - tooth count *N* (count it),
   - outside diameter *d*<sub>o</sub> → module *m* ≈ *d*<sub>o</sub> / (*N* + 2),
     pitch diameter *d* = *m* *N*,
   - **face width** *F* (the tooth's length along the axis).
2. Take the duty case from the station card (or use this default): the
   gear transmits torque ***T* = 2.0 N·m**. Convert to the transmitted
   (tangential) load at the pitch circle:

   > *W*<sup>t</sup> = 2 *T* / *d*

   Example numbers (use *yours*): *m* = 1.0 mm, *N* = 20 →
   *d* = 20 mm, so *W*<sup>t</sup> = 2 × 2000 N·mm / 20 mm = **200 N**.
3. Look up the **Lewis form factor** *Y* for your tooth count in the Shigley
   Table 14-2 excerpt on the [worksheet]{Qty: 1, Cat: tool}. For 20°
   full-depth teeth:

   | *N* | *Y* |
   |---:|---:|
   | 20 | 0.322 |
   | 24 | 0.337 |
   | 25 | 0.342 (interpolated between 24 and 26) |
   | 26 | 0.346 |
   | 28 | 0.353 |
   | 30 | 0.359 |

   Read your own tooth count off the table, and interpolate if it falls
   between rows rather than rounding to the nearest listed one. *Y* grows
   with *N*, more teeth means a wider-rooted, stronger tooth form, but it
   grows slowly: going from 20 to 30 teeth buys about 11%.

   If a printed copy of the table disagrees with these values, the
   worksheet is the version of record for your section and you should tell
   the instructor about the discrepancy. Watch for 0.359 at *N* = 25 or
   0.371 at *N* = 28 on older printouts: those are the values for
   substantially higher tooth counts and under-predict the bending
   stress by about 5%.
4. Compute the Lewis bending stress (Shigley Eq. 14-2, metric form):

   > $\sigma = \dfrac{W^t}{F\, m\, Y}$

   Example: σ = 200 / (8 mm × 1.0 mm × 0.322) ≈ **78 MPa**.
5. **Compare to the allowable.** For an ordinary hardened-steel gear, take
   the AGMA allowable bending-stress number as roughly
   σ<sub>all</sub> ≈ 200 to 300 MPa (Shigley Table 14-3 territory; the
   station card gives the value to use). Compute the ratio
   σ<sub>all</sub>/σ.

   > **That ratio establishes the nominal margin for the case you modeled;
   > it does not qualify the gear.** You assumed a torque from the station
   > card, took an allowable from a range spanning 50%, used the Lewis form
   > rather than AGMA's full Eq. 14-15, and assumed the material and its
   > heat treatment because nothing on a salvaged gear tells you either. It
   > also covers exactly one limit state: **bending fatigue at the tooth
   > root**. It says nothing about surface durability (pitting), which is
   > what actually limits a great many gear sets, nor about scuffing, wear,
   > bearing life, or shaft deflection throwing the mesh out of line.
6. **One AGMA correction, to see why the full Eq. 14-15 exists:** at speed,
   tooth impacts amplify the load by the dynamic factor *K*<sub>v</sub>.
   For cut gears at pitch-line velocity *V* (m/s),
   *K*<sub>v</sub> ≈ (6.1 + *V*) / 6.1 (Shigley Eq. 14-27 form). Compute
   *V* = π *d* *n* / 60 000 (mm, rpm → m/s) at *n* = 3000 rpm, and
   recompute σ × *K*<sub>v</sub>. How much margin did speed cost?

| Line | Value (with units) |
|---|---|
| *N*, *d*<sub>o</sub>, *m*, *d*, *F* | |
| Torque *T* (duty case) | |
| *W*<sup>t</sup> = 2*T*/*d* | |
| Lewis factor *Y* (Table 14-2) | |
| σ = *W*<sup>t</sup>/(*F* *m* *Y*) | |
| σ<sub>all</sub> and the ratio σ<sub>all</sub>/σ | |
| *K*<sub>v</sub> at 3000 rpm and corrected σ | |

## Reconciliation debrief: whole class (5 min)

7. Class tally: each team reports predicted vs. counted overall drill
   ratio from Stations 0/2, where did compounding go wrong for the teams
   that missed, a miscounted stage, the high-gear nameplate rpm, or
   arithmetic in the product?
8. One sentence each on the worksheet:
   - **R-1.** Why do the drill's *first*-stage gears (motor end) get away
     with being tiny, while the last stage is the beefy one? Answer with
     *W*<sup>t</sup> = 2*T*/*d* and where in the train torque is largest.
   - **R-2.** Your Station 3 worm gearbox and your Station 2 planetary
     both achieve ~40:1. Name the trade that decides which one a designer
     picks.
   - **R-3.** In Eq. 14-2, which single measured quantity would you grow
     to cut root stress the most cheaply, *F*, *m*, or *N* (via *Y*), 
     and what does each cost in package size?

> **What this shows:** the Lewis equation is a beam formula wearing gear
> clothing, *W*<sup>t</sup> at the tip, root thickness set by *m* and the
> tooth form via *Y*. Everything AGMA adds in Eq. 14-15
> (*K*<sub>v</sub>, overload, size, load-distribution factors) is a
> correction to that cantilever for how real gears are driven, mounted,
> and machined. And R-1 is the deep pattern of every transmission: torque
>, and with it tooth size, grows stage by stage toward the output,
> which is exactly why the ratio lives up front and the strength lives at
> the back.
