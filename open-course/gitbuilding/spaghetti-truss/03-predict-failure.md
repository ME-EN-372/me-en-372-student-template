[12-inch ruler]:Parts.yaml#Ruler12in

# Predict the failure (5 min)

While the last joints cool, commit to a quantitative prediction. **Written
predictions are the price of admission to the load test.**

## 1. Find the critical member

The critical member is the one that runs out of capacity first, and that
is a race between how weak it is and how hard it is worked. So it is
**not** simply the member with the largest *L*² / *n* (length squared over
strand count): a long slender member carrying almost nothing will survive
a short stubby one that carries the whole load.

Rank your compression members by

> *P*<sub>cr,i</sub> ÷ (*F*<sub>i</sub> / *P*)

and the smallest ratio wins, which is the same as maximizing
(*F*<sub>i</sub>/*P*) · *L*<sub>i</sub>² / *n*<sub>i</sub>. You need the
force estimate from part 3 below to do it, so sketch two or three
candidates now, come back after part 3, and rank them then. In practice
the longest thin member near the load usually does win, but check rather
than assume.

Measure each candidate's actual as-built length between joint centers with
the [12-inch ruler]{Qty: 1, Cat: tool}.

## 2. Compute its buckling load

*P*<sub>cr</sub> = *n* · π² *E I* / *L*², with *E* ≈ 0.5 × 10⁶ psi,
*I* ≈ 1.2 × 10⁻⁶ in⁴ per strand, *K* = 1 (glued joints ≈ pins).
Convert to grams (1 lb = 454 g).

## 3. Estimate the member force per unit of applied load

You do not have time for a full method-of-joints solution. Use a one-line
estimate and state it. Two workhorses:

- **A-frame / king-post style:** each inclined leg carries
  *F* ≈ *P* / (2 cos θ), where θ is the leg's angle from vertical. So the
  collapse load is *P*<sub>pred</sub> ≈ 2 cos θ · *P*<sub>cr</sub>.
- **Parallel-chord truss (Warren/Pratt) of depth *h* and span *s*, center
  load *P*:** the mid-span top-chord force is roughly the mid-span moment
  over the depth, *F* ≈ (*P s* / 4) / *h*. So
  *P*<sub>pred</sub> ≈ 4 *h* *P*<sub>cr</sub> / *s*.

(Teams who finish early: do the real method-of-joints for the two or three
most-loaded members and use the largest *F*/*P*.)

## 4. Record the prediction

| Item | Team answer |
|---|---|
| Critical member (label from sketch) | |
| As-built length *L* | ______ in |
| Strand count *n* | |
| Member *P*<sub>cr</sub> = *n* π² *E I* / *L*² | ______ lb = ______ g |
| Force estimate used (*F* / *P* ratio) | |
| **Predicted collapse load *P*<sub>pred</sub>** | ______ g |
| Predicted failure mode (member buckling / joint failure / support slip) | |

Hand this row to the instructor **before** loading begins.

## What this shows

This is the whole buckling workflow in miniature: idealize the structure, find
the internal compressive force per unit load, compare it to the Euler
critical load of the member, and the *smallest* ratio
*P*<sub>cr,member</sub> / (*F*/*P*) sets the capacity of the entire
structure. One slender member is the ceiling on everything, exactly the
logic of the Quebec Bridge chord failure discussed in the ruler-buckling
lab's pre-reading.
