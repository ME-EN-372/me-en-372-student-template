[nickels]:Parts.yaml#Nickels
[mini scale]:Parts.yaml#MiniScale
[mm-grid card]:Parts.yaml#MmGridCard
[calipers]:Parts.yaml#Calipers
[worksheet]:Parts.yaml#Worksheet

# Verify: deflection under a known load (8 min)

Theory says *k* = *F* / δ. Apply a known *F*, measure δ, and see how close
your Eq. 10-9 number was. Two methods. Use whichever is at your seat.

## First: check that your instrument can see the answer

Before either method, use the *k* you just calculated in Step 3 to work out
what you are about to ask the instrument for. Do this in writing:

- **How far will it move?** Five nickels weigh 25 g, which is 0.245 N. At a
  typical pen-spring rate of *k* ≈ 0.33 N/mm that is **δ ≈ 0.75 mm total**,
  and the first three points are under half a millimeter.
- **How hard will it push?** Compressing the same spring 3 mm needs about
  **101 g**, and 4 mm needs about **134 g**.

Both numbers matter, because both instruments have a limit:

| Instrument | Limit | What the numbers above do to it |
|---|---|---|
| mm-grid card | reads to about ±0.5 mm | 0.75 mm of travel is **the same size as the reading error**. Useless. |
| mini pocket scale | 100 g capacity | 3 mm already overloads it, 4 mm badly. **Overload damages the scale.** |

So the grid card comes out of the measuring chain, and the scale test gets
capped. Work out the cap yourself: **δ<sub>max</sub> = (80 g × 0.00981) /
*k***, which keeps you at 80 % of capacity. For *k* ≈ 0.33 N/mm that is
about 2.4 mm.

This is the habit worth taking away from the whole activity. **Size the
instrument from the prediction, before you touch the hardware.** An
experiment you cannot read is not a failed experiment, it is one nobody
checked in advance.

## Method A: nickel stack, read with calipers

A US nickel is minted at **5.00 g**, so each nickel adds
*F* = 0.00500 kg × 9.81 m/s² = **0.0491 N**.

Read the height with the [calipers]{Qty: 1, Cat: tool} used as a depth
gauge, **not** against the grid card. The calipers resolve 0.01 mm, so a
0.75 mm deflection is about 75 counts instead of one grid line.

1. Stand the spring vertically on a flat, hard surface. Close the caliper
   jaws down onto the top coil, just touching, and record the free height
   *L*<sub>0</sub> (it should match Step 2).
2. Balance one [nickels]{Qty: 5, Cat: tool} nickel centered on top of the
   spring. Steady it with the tip of a pen if it wobbles, touch the coin
   edge only, don't push down. Re-measure the height with the calipers;
   deflection δ = *L*<sub>0</sub> − height.
3. Add nickels one at a time, recording total load and height each time.
   Stop when you have 4-5 points **or** when the coils are about to touch
   (don't measure at solid height, the rate is meaningless there).
4. Compute δ for each load and fill in the table.

| Nickels *n* | Force *F* = 0.0491 *n* (N) | Height (mm) | Deflection δ (mm) | *k* = *F*/δ (N/mm) |
|---:|---:|---:|---:|---:|
| 1 | 0.049 | | | |
| 2 | 0.098 | | | |
| 3 | 0.147 | | | |
| 4 | 0.196 | | | |
| 5 | 0.245 | | | |

5. Your measured rate is the slope of *F* vs. δ, either average the last
   column (ignoring the first point, which carries the biggest reading
   error) or sketch the points and fit a line by eye.

## Method B: mini scale (when one reaches your row)

1. Zero the [mini scale]{Qty: 1, Cat: tool} and stand the spring on the
   platform.
2. Press the spring down with a pen tip through a **measured** deflection,
   using the calipers to set the travel, and compress a clean **1.0 mm**.
3. Read the scale in grams and convert:
   *F* (N) = reading (g) × 0.00981. Then *k* = *F* / 1.0 mm.
4. Repeat at **1.5 mm and 2.0 mm**, and average the three *k* values.

> **Stop at your calculated δ<sub>max</sub>, and watch the display.** The
> old version of this page asked for 3.0 and 4.0 mm, which is 101 g and
> 134 g on a scale rated for 100 g. If the display shows `EEE`, `O-Ld` or
> freezes, you have already overloaded it: release immediately and tell the
> instructor, because the next group inherits whatever you did to it.

## Compare

| Quantity | Value |
|---|---|
| *k* measured (N/mm) | |
| *k* calculated, Step 3 (N/mm) | |
| Percent error = (measured − calculated)/calculated × 100 % | |

> **What this shows:** *F* = *k* δ is the definition of a **linear** spring,
> and Eq. 10-9 predicts *k* from geometry alone, no fitting. The usual
> culprits when measured and calculated disagree are wire-diameter error
> (that *d*<sup>4</sup> again), a miscounted *N*<sub>a</sub>, and measuring
> too close to solid height where inactive coils start carrying load. This
> closes the Predict → Measure → Reconcile loop that every design equation
> in this course should survive.

> **Before you call your agreement good or bad, work out what you can
> expect.** *k* goes as *d*<sup>4</sup>, so a single 0.01 mm caliper step at
> *d* = 0.40 mm moves calculated *k* by about **10 %** on its own. Add the
> deflection reading and one 0.01 mm step is easily 20 % of the total. So a
> band like "within 20 %" is not a pass mark handed down from anywhere, it
> is roughly what *this* measurement chain can do at best.
>
> Estimate your own band: take your caliper resolution on *d*, multiply the
> resulting fractional error by 4, and add the fractional error in your
> deflection reading. Compare your disagreement against *that* number.
> Beating a tolerance you never calculated is not evidence of anything.
>
> The same caution applies to the class histogram on the next page. It
> mixes real pen-to-pen manufacturing variation with instrument error and
> operator technique, and it cannot separate them. It shows the spread is
> real, not where the spread comes from.
