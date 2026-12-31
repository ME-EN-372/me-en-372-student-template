[torque wrench]:Parts.yaml#TorqueWrench
[instrumented bushing]:Parts.yaml#InstrumentedBushing
[DAQ]:Parts.yaml#DAQ
[Grade 8 bolts]:Parts.yaml#Grade8Bolts
[Grade 8 bolt]:Parts.yaml#Grade8Bolts
[Grade 5 bolts]:Parts.yaml#Grade5Bolts
[Grade 5 bolt]:Parts.yaml#Grade5Bolts
[sockets]:Parts.yaml#Sockets

# Dry torque: tension tests (10 min)

Assign roles: **wrench** (pulls,
slowly), **reader** (watches the force display), **recorder**.

> **Simplified variant (no instrumented bushing):** if your section runs the
> non-instrumented version, perform the same torquing sequence but *predict*
> each force with *K* = 0.20 instead of measuring, and jump to the analysis
> page, the lubrication comparison then becomes a feel test (count the extra
> turn angle after lubrication at the same click).

1. **Assemble the joint stack.** Thread a dry, as-received
   [Grade 5 bolt]{Qty: 1, Cat: part} through the
   [instrumented bushing]{Qty: 1, Cat: tool} with a washer under the head
   and under the nut. Hold the nut with the fixed wrench from the
   [sockets]{Qty: 1, Cat: tool} set; the [torque wrench]{Qty: 1, Cat: tool}
   drives the **head** (under-head friction is part of what *K* models. Keep
   this consistent for every test).

2. **Zero the [DAQ]{Qty: 1, Cat: tool}** with the bolt snug but slack
   (finger-tight minus a hair). This is the *F* = 0 reference.

3. **Torque to 6 ft·lb.** Set the wrench, pull slowly and smoothly through
   the click, stop immediately. Record the settled force reading. Then reset
   the wrench to **8 ft·lb**, pull to the click again, and record the second
   reading.

4. **Back out, replace, repeat, three times.** Fully loosen, swap in a
   **fresh** [Grade 8 bolt]{Qty: 3, Cat: part} and a fresh nut, and repeat
   steps 2 and 3. Do that for three Grade 8 bolts.

   Three, not one, because the next page compares the **scatter** of dry
   against lubricated tightening, and a single trial has no scatter. Fresh
   hardware each time, because a bolt that has been pulled up once has
   burnished threads and a different *K*, so re-using it measures the
   burnishing rather than the condition.

   If time allows, also run the stainless bolt at 6 ft·lb only. Stainless
   galls (see next page), and its dry *K* runs high and erratic.

   | Bolt (dry) | *T* = 6 ft·lb → *F* (lbf) | *T* = 8 ft·lb → *F* (lbf) | *K* = *T* / (*F d*) at 8 ft·lb |
   |---|---:|---:|---:|
   | Grade 5 | | | |
   | Grade 8, trial 1 | | | |
   | Grade 8, trial 2 | | | |
   | Grade 8, trial 3 | | | |
   | **Grade 8 mean / SD / coefficient of variation** | | | |
   | Stainless (optional) | | (skip) | (from 6 ft·lb) |

   For the *K* column: use *T* in **lb·in** (96 lb·in at 8 ft·lb) and
   *d* = 0.25 in.

5. **Sanity checks before moving on.** (a) Did Grade 5 and Grade 8 deliver
   roughly the *same* force at the same torque, as warm-up P-3 predicted?
   (b) Is your back-calculated *K* in the 0.15-0.30 neighborhood? A *K* far
   above 0.3 usually means damaged threads or the nut bottoming out; far
   below 0.1 means a zero offset, re-zero and rerun that point.

## What this shows

You just took two points off the calibration of the world's most common force
"instrument": a wrench. Two things come out of the table, and it is worth
being careful about how strong each claim is.

**First, the two points are consistent with *F* rising in proportion to *T*.**
At fixed *K*, *T* = *K F*<sub>i</sub> *d* says your 8 ft·lb force should be
about 4/3 of your 6 ft·lb force. Check whether it is. But two points do not
establish a calibration curve, and there are real reasons *K* need not hold
still between them: the joint is still seating at the lower torque, the thread
and head surfaces burnish as they slide, and near proof load the bolt itself
begins to yield. All three make *K* drift, and all three would be invisible in
a two-point test. If you want to know whether the line is straight, you need
points across the range, which is what a torque-tension machine does.

**Second, bolt grade left the delivered force roughly unchanged.** Friction,
not strength, sets the torque-to-tension slope. Grade sets where on that line
the bolt yields, not how fast you climb it. This is the more robust of the two
results, because it is a comparison at a single torque rather than an
inference about a curve.
