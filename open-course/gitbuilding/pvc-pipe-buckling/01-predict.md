# Predict the buckling load (3 min, every student)

Before anything is loaded, every student writes a numerical prediction. The
point of this demo is that Euler's formula is **falsifiable**, commit to a
number first, then watch.

## Known geometry (write on the board)

| Quantity | Value | Source |
|---|---:|---|
| Pipe | ¾-in schedule 40 PVC | label on the stick |
| Outer diameter *OD* | 1.050 in | standard sch 40 dimension |
| Inner diameter *ID* | 0.804 in | manufacturer average per ASTM D1785 charts. Walls vary between production runs, so **measure the pipe you cut** and recompute if it differs. |
| *I* = π (*OD*⁴ − *ID*⁴) / 64 | **0.0392 in⁴** | computed from *OD*, *ID* |
| *E* (rigid PVC) | ≈ 400 × 10³ psi | ASTM D1784 cell class 12454 minimum |
| End conditions | pinned-pinned, *K* = 1.0 | hand-steadied round ends can rotate |

1. Have each student compute *P*<sub>cr</sub> = π² *E I* / (*K L*)² for the
   main test pipe (*L* = 48 in, *K* = 1.0) and **write the number down**
   before the demo. Collect a quick show of hands by bins
   (&lt; 25 lb / 25-50 / 50-100 / &gt; 100 lb).
2. Fast groups also predict the 42-in, 36-in and 24-in pipes.

## Prediction table (students copy and fill the first column)

| Pipe length *L* | Predicted *P*<sub>cr</sub> (student) | Euler value (reveal after demo) | Tested? |
|---:|---:|---:|---|
| 48 in | ______ lb | ≈ 67 lb | yes, 61% of scale |
| 42 in | ______ lb | ≈ 88 lb | yes, 80% of scale |
| 36 in | ______ lb | ≈ 119 lb | **no, over the scale's 110 lb rating** |
| 24 in | ______ lb | ≈ 269 lb | **no, far over rating** |

*(Euler values use E = 400 × 10³ psi, I = 0.0392 in⁴, K = 1.0. Keep the
right-hand column hidden until Step 3.)*

3. Ask one more prediction question before moving on: **"If I halve the
   length, what happens to the buckling load?"** (Answer: ×4, the 1/*L*²
   dependence is the punchline of the length series.)

## Why only two of the four lengths get tested

The last column is not a scheduling detail, it is the first design decision
of the day, and it is made *from the prediction*. The scale in the rig reads
to 110 lb. The 36-in pipe is predicted to buckle at ≈ 119 lb and the 24-in
at ≈ 269 lb, so testing either one means loading the instrument past its
rating: at best the reading is meaningless, at worst the scale is damaged
and every later measurement is quietly wrong.

So the prediction chooses the experiment, not the other way round. Say this
out loud, because it is the habit the course is trying to build: **you size
the instrument from the number you expect before you touch the hardware.**
The 36-in and 24-in rows still get predicted, and they are still checked,
just not with this scale. The check is that the short pipe visibly refuses
to buckle under the hardest pull anyone can manage.

## What this shows

*P*<sub>cr</sub> depends on *stiffness* (*E I*), not strength, nothing about
PVC's yield stress enters the calculation. The 24-in pipe's ≈ 269 lb
prediction already exceeds what the demonstrator can pull (and what the
110 lb scale can read), which is itself a testable prediction: *the short
pipe should refuse to buckle in this demo*, purely because
*P*<sub>cr</sub> ∝ 1 / *L*².
