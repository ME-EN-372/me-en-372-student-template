[salvaged shaft]:Parts.yaml#SalvagedShaft
[caliper]:Parts.yaml#Caliper
[steel rule]:Parts.yaml#SteelRule
[radius gauge set]:Parts.yaml#RadiusGauges
[worksheet]:Parts.yaml#Worksheet

# Measure the geometry (10 min)

Now put numbers on the [salvaged shaft]{Qty: 1, Cat: part}. Pick the **two or
three most suspicious features** (from your team's predictions plus anything
obviously sharp) as your **candidate critical sections**, call them
**Section 1, 2, 3**: and measure each with the [caliper]{Qty: 1, Cat: tool}.

1. Measure the **overall length** with the [steel rule]{Qty: 1, Cat: tool}
   (the calipers stop at 6 in and most shafts do not), then the axial
   position *x* of every bearing and every candidate section. **Measure all
   of them from bearing A**, the same origin Step 3's reaction equations
   use. Measuring from the shaft's left end instead is the classic way to
   get the reactions wrong on an overhung shaft, because the two origins are
   not the same point. Record on the [worksheet]{Qty: 1, Cat: tool}.
2. At each **shoulder**: measure the small diameter *d* and the large
   diameter *D* with the [caliper]{Qty: 1, Cat: tool}, and the **fillet
   radius** *r* with the [radius gauge set]{Qty: 1, Cat: tool}. A caliper
   cannot reach into a fillet, and a caliper jaw corner or a drill-bit shank
   is not a calibrated radius reference, so use the gauge leaves: find the
   one that sits in the fillet with no light either side, and record its
   size.
3. At each **keyway**: measure the local shaft diameter *d*, the keyway
   width *w*, and depth *t* (depth rod of the caliper works well). Note
   whether it is an **end-milled (profile)** keyway or a **sled-runner**
   keyway, the profile type is the more severe concentration.
4. At each **groove** (snap-ring): measure the outer diameter *D*, the
   groove root diameter *d*, the groove width, and the **groove root
   radius** with the radius gauges: the root radius is the number the next
   step's *r*/*d* lookup needs.
5. Compute the ratios the *K*<sub>t</sub> charts need: ***r*/*d*** **and**
   ***D*/*d*** for each shoulder and groove. Both matter: *K*<sub>t</sub> is
   a function of the pair, not of *r*/*d* alone, so the section with the
   smallest *r*/*d* is not automatically the one with the largest
   *K*<sub>t</sub>.
6. **If a candidate feature is a type your worksheet has no chart for**, a
   cross-hole or a thread relief for instance, say so and drop it. There is
   no defensible *K*<sub>t</sub> without the matching chart, and guessing
   one is worse than analyzing the features you can.

| Quantity | Section 1 | Section 2 | Section 3 |
|---|---:|---:|---:|
| Feature type (shoulder / keyway / groove) | | | |
| Position *x* from bearing A (in) | | | |
| Small (local) diameter *d* (in) | | | |
| Large diameter *D* (in) | | | |
| Fillet / root radius *r* (in, from gauge) | | | |
| *r* / *d* | | | |
| *D* / *d* | | | |
| *K*<sub>t</sub> (bending, from chart) | | | |
| *K*<sub>ts</sub> (torsion, from chart) | | | |

7. Look up *K*<sub>t</sub> (bending) and *K*<sub>ts</sub> (torsion) for each
   section from the worksheet's chart excerpt (Shigley Fig. A-15-8 / A-15-9
   for shoulders; **Table 7-1** gives first-iteration values, e.g. a
   sharp-fillet shoulder: *K*<sub>t</sub> ≈ 2.7 bending, 2.2 torsion; an
   end-milled keyseat: *K*<sub>t</sub> ≈ 2.14 bending, 3.0 torsion).

> **What this shows:** the concentration factor is driven by ***r*/*d*, not
> by absolute size**. A tiny fillet on a small shaft can be far more severe
> than a generous fillet on a big one. Notice while measuring that the
> sharpest-looking feature is usually the one with the smallest *r*/*d*, the
> chart will reward your suspicion with the biggest *K*<sub>t</sub>.
