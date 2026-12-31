# Session 2b: Three-way comparison & diagnosis (≈ 20 min)

The deliverable of the whole project is not the bracket, it is this page
of the worksheet.

## 1. The three-way table

| Quantity | Hand calc | FEA | Measured | % error (hand vs. meas.) | % error (FEA vs. meas.) |
|---|---:|---:|---:|---:|---:|
| Deflection at 2 kg (mm) | | | | | |
| Failure load (N) | | | | | |
| Failure location | | | | match? | match? |

Percent error convention: (predicted − measured)/measured × 100 %. Sign
matters: over-predicting strength is a different error from
under-predicting it.

**Convert your force to newtons before anything goes in this table.** The
hanging scale displays kg or lb depending on how it is set, and neither is
a force. A reading of 10.0 kg is 10.0 × 9.81 = **98.1 N**, and a reading
of 22.0 lb is 22.0 × 4.448 = **97.9 N**. Entering 10.0 where 98.1 belongs
makes the failure-load row wrong by a factor of about ten, which is the
single most common way this table comes out nonsense. Write the raw
reading and its unit next to the converted value so a reader can check
you.

## 2. Diagnose (structured, not vibes)

For your **largest** percent error, work the structured chain, each link
is a hypothesis with an order-of-magnitude estimate attached, not a guess:

1. **Geometry:** did the caliper-corrected hand calc close part of the
   gap? (*h*³ sensitivity: quantify it.)
2. **Material:** what *E* / strength did you commit, and what fraction of
   bulk does the measurement imply? (Deflection error ∝ 1/*E* directly, 
   your measured *y* is, in effect, a *modulus measurement* of your print.)
3. **Boundary conditions:** compare the measured gap against the BC
   uncertainty band you recorded in the prediction step (full-tab vs.
   clamp-line fixture). Did reality fall inside your band?
4. **Load path:** string angle, hole bearing deformation, dynamic
   overshoot in the pull.
5. **Failure physics:** did the crack follow your predicted max-stress
   location, or a layer line? A part that broke *at* the FEA hot spot but
   at 70 % of the predicted load says "right physics, wrong strength
   number", a completely different diagnosis from a part that broke
   somewhere the FEA showed cool.

Write the team's verdict as one sentence naming the **dominant** error
source and its estimated share of the discrepancy.

## 3. The one-change revision

Propose exactly **one** change, a dimension, the material constant, the
fixture model, or the print orientation, and recompute the prediction it
implies (two-click change if you named your CAD dimensions). State the new
predicted number and what result would confirm your diagnosis. Teams with
remaining print budget test it; everyone else submits the falsifiable
prediction. One variable at a time is the discipline: change three things
and learn nothing.

## 4. Class-pooled plot (instructor-led, last 5 min)

Each team adds two points to the shared plot (board or spreadsheet):
**predicted vs. measured** deflection, and predicted vs. measured failure
load. The 45° line is truth. Read the pattern, not the points:

- Scatter *along* the line → good modeling, honest measurement noise.
- Class-wide offset (e.g., everyone measured more deflection than
  predicted) → a **shared systematic**: the committed *E* was too high, or
  every "fixed" clamp leaks rotation the same way.
- One team far off the trend → a private blunder; their diagnosis section
  finds it.

## Deliverables

- **Per team:** completed worksheet, signed committed predictions (sealed
  copy), as-printed dimensions, test data with mean ± spread, three-way
  table, diagnosis verdict, one-change revision, failure photos.
- **Per student:** one-paragraph individual reflection: *when is FEA worth
  it?*, name a situation from this project where the hand calc alone
  would have been sufficient, and one where it would have misled you.
- **Due:** start of the next class.

## Going further

- **Shigley [Ch. 19](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/620[data-uuid-c200e8902a4e40838387c8476957a02d]!/4)**, FEA in the design process; §5 (static failure
  theories) for choosing the failure criterion your prediction implied.
- Bailey (2015) and Paudel et al. (2015), the evidence that this
  build-and-break loop measurably improves FEA judgment.
- Iterations for the semester-project version: second print cycle on the
  one-change revision; FDM vs. SLA comparison; a CNC-machined aluminum
  bracket as the class's material-effects demo (BYU Prototyping Lab).

## Cross-references

- Activity 7.3 and Cross-Cutting Activity 3 in `hands-on-activities.md`.
- Activity 7.3 cost lines in
  `hands-on-activities-bill-of-materials.md` (Overture PLA ~\$40/semester;
  caliper and luggage scale shared from Tier 2).
- Companion activity: <a href="/solidworks-model-exploration/">
  SolidWorks Model Exploration</a> (7.2).
- The fixture-as-boundary-condition lesson echoes the
  <a href="/ruler-buckling/">Ruler Column Buckling</a> lab's *K*-factor
  measurements.
