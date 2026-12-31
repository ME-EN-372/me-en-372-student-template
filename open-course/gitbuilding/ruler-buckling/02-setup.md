[12-inch ruler]:Parts.yaml#Ruler12in
[C-clamp]:Parts.yaml#CClamp2in
[V-groove block]:Parts.yaml#VGrooveBlock
[kitchen scale]:Parts.yaml#KitchenScale
[worksheet]:Parts.yaml#Worksheet
[masking tape]:Parts.yaml#MaskingTape
[calibration mass]:Parts.yaml#CalibrationMass
[push board]:Parts.yaml#PushBoard

# Setup

> **A setup walkthrough video is still to be filmed.** Until it exists, the
> photographs and the clamping notes below are the reference. Read them
> before you load anything.

## Roles

Work as a pair:

- **Loader**, applies axial force from the top, smoothly and slowly,
  pushing through a rigid flat aid (book / push board / second ruler) rather
  than a bare fingertip.
- **Observer**, watches the scale and the deflection gauge, and calls the
  **peak stable scale reading at the moment the column's midpoint reaches the
  5 mm (≈ 3/16 in) tick** on the deflection gauge.

Swap roles between tests so each partner does both jobs.

## How force is measured

You will measure axial load with a flat-platform digital
[kitchen scale]{Qty: 1, Cat: tool} (the same kind used to weigh food). The
scale's platform reads compressive force directly. Setup for every test:

1. Place the kitchen scale flat on a level, non-slipping surface. If the scale
   is light, use a small piece of [masking tape]{Qty: 1, Cat: tool} to tape
   its base to the desk so it cannot shift if the column buckles sideways.
2. **One-time calibration check (start of session).** Place a known
   [calibration mass]{Qty: 1, Cat: tool} (e.g., a 2 lb dumbbell or a labeled
   lab mass) on the scale and confirm the reading is within ±5 %. Set the
   display to **lb** while you are in the menu; if the scale only reads
   kg or g, record in those units and convert when you fill in the worksheet file
   (multiply kg by 2.205 to get lbf).
3. Put the **bottom fixture** for the test (the V-groove block or a C-clamp
   resting on its back) on the scale platform.
4. Press **Tare** so the scale reads zero with the fixture in place.
5. Stand the ruler vertically with its bottom seated in the fixture.
6. Apply load by pressing **straight down** on the top end through the
   appropriate top fixture (V-groove, second C-clamp, or, for Test 4, 
   the free top), always pushing through a **rigid flat aid** rather than
   with a bare fingertip (see *Applying the load* below).
7. Increase the force **slowly** over several seconds. Record the **peak
   stable reading** at the moment the deflection gauge (next section)
   reads 5 mm, *not* the value displayed during the wobble after buckling.

## Objective deflection criterion

"Visibly bowed" is subjective. To make readings comparable between groups, use
a **second 12-inch ruler taped horizontally to the desk** behind the test
column (with a strip of [masking tape]{Qty: 1, Cat: tool}) at mid-height of
the unsupported length, with its **0 mark aligned with the undeflected column
centerline** (mm-grid paper taped vertically behind the column works equally
well). The observer calls the reading the instant the column's midpoint
deflects sideways by **5 mm (≈ 3/16 in)**. Stop loading immediately
afterward to avoid permanently kinking the ruler.

In Test 4 (fixed-free), maximum deflection occurs at the **free top** rather
than at mid-height, so re-aim the deflection gauge at the top of the ruler for
that test only.

## Applying the load comfortably and consistently

In Dean's pilot runs, pressing on the thin ruler with a bare fingertip was
uncomfortable (it started to hurt over repeated trials) and made it hard to
keep the force centered and steady. For **every** test, push **through a rigid
flat aid** laid across the top fixture, the [push board]{Qty: 1, Cat: tool}, a
thick hardcover book, a small wood block, or a second
[12-inch ruler]{Qty: 1, Cat: tool} laid flat, and press with your **palm**, not
your fingertips. This:

- spreads the contact so your hand does not hurt over the three trials,
- keeps the load aligned with the column's centerline, and
- makes the slow, monotonic increase easy to control (steadier readings).

Let the aid **rest loosely** on the top fixture; do not grip or clamp it. In
Test 4 (fixed-free) especially, a gripped pad would restrain the free top from
translating sideways and bias the result toward a stiffer (fixed, guided)
condition, just let a small flat pad or the flat of a second ruler sit on the
free tip so it can drift sideways with the column.

## Physical realizations of each end condition

The figure below summarizes how you will construct each of the four boundary
conditions on the desk. The same [12-inch ruler]{Qty: 1, Cat: tool} is reused for every
test, only the fixturing changes.

![How to realize each end condition with a ruler](images/ruler-buckling-setup.svg)

*Course drawing.*

| End condition | Bottom fixture (on scale) | Top fixture (loader pushes down here) |
|---|---|---|
| Pinned-pinned | [V-groove block]{Qty: 1, Cat: tool} on scale | Integrated top-pin fixture: two pencils taped to underside of [push board]{Qty: 1, Cat: tool} (groove facing down), pressed straight down, pencils alone have no mounting surface at this height |
| Fixed-fixed | [C-clamp]{Qty: 1, Cat: tool} clamping the bottom 1 in of the ruler, resting on the scale | Second [C-clamp]{Qty: 1, Cat: tool} on the top 1 in (push down on it through a [push board]{Qty: 1, Cat: tool} or book) |
| Fixed-pinned | C-clamp at the bottom (on scale) | Integrated top-pin fixture (pencil pair taped to push board, groove facing down), same as Test 1 |
| Fixed-free | C-clamp at the bottom (on scale) | Top is free, press straight down through a small flat pad or the flat of a second ruler resting loosely on the free top |

> **Securing the base (Dean's tip).** The bottom C-clamp does **not** need to be
> attached to a bench, finding sturdy edges for ~90 students to clamp onto was
> the hardest part of the pilot. Instead, the C-clamp grips the bottom 1 in of
> the ruler and simply **rests on the scale platform, flat back down**. If the
> clamp tends to tip as the column bows, the loader **steadies the clamp body
> with the free hand**, no furniture-mounting point is required.

## Standard unsupported lengths *L*

Every group uses the **same nominal unsupported length** *L* per test, the
distance between the inside faces of the bottom and top fixtures (i.e., the
portion of the ruler that is actually free to buckle). With a 12.0 in ruler
and a 1.0 in grip in each C-clamp:

| Test | End conditions | Bottom grip | Top grip | **Unsupported *L*** |
|---|---|---:|---:|---:|
| 1 | Pinned-Pinned | V-groove (≈ 0 in) | V-groove (≈ 0 in) | **12.0 in** |
| 2 | Fixed-Fixed   | C-clamp on lowest 1.0 in | C-clamp on highest 1.0 in | **10.0 in** |
| 3 | Fixed-Pinned  | C-clamp on lowest 1.0 in | V-groove (≈ 0 in) | **11.0 in** |
| 4 | Fixed-Free    | C-clamp on lowest 1.0 in | Free | **11.0 in** |

Align the inside edge of the bottom C-clamp with the **1.0 in tick** on the
ruler so every pair clamps identically; use these *L* values in your Euler
calculation $P_{\mathrm{cr}} = \pi^2 E I / (K L)^2$.

## Measure the ruler

Record the geometry of your ruler in your [worksheet]{Qty: 1, Cat: tool}
([`scratch/ruler-buckling.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch), laid out like the PDF)
**before** loading anything:

- $L_{\mathrm{total}}$ = ruler total length (nominal 12 in)
- $L$ = unsupported length per test (from the table above:
  12.0, 10.0, 11.0, 11.0 in)
- $b$ = ruler width (in)
- $h$ = ruler thickness (in)
- $I = b h^3 / 12$ (about the thin axis)
- $E = 30 \times 10^6$ psi (stainless steel) or $10 \times 10^6$ psi (aluminum)
