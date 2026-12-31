[Grade 8 bolts]:Parts.yaml#Grade8Bolts
[Grade 5 bolts]:Parts.yaml#Grade5Bolts
[thread pitch gauge]:Parts.yaml#ThreadPitchGauge
[grade chart]:Parts.yaml#GradeChart
[calipers]:Parts.yaml#Calipers

# Bolt identification and thread verification (5 min)

Each station has a mixed handful of 1/4-20 fasteners:
[Grade 8 bolts]{Qty: 9, Cat: part}, [Grade 5 bolts]{Qty: 3, Cat: part}, one
**stainless** bolt, and the sacrificial **brass** bolt for the finale. Sort
them before you torque anything: **in the shop, the head marking is the only
spec sheet a loose bolt carries.**

> **Stainless is not a grade.** The stainless bolt in the pile is usually
> A2-70 or A4-80 to ISO 3506, or it carries "18-8" or "304", and none of
> those are SAE J429 grades. It is in the pile precisely because it does not
> fit the Grade 5 and Grade 8 scheme: an unmarked or differently marked
> fastener is the one you cannot look up, which is the point of the station.
> Do not record it as Grade 5.

1. **Read the heads.** Using the [grade chart]{Qty: 1, Cat: tool}, sort your
   pile by head marking and fill in the table:

   | Head marking | SAE grade | Proof strength *S*<sub>p</sub> (psi) | How many in your pile |
   |---|---|---:|---:|
   | 3 radial dashes | Grade 5 | | |
   | 6 radial dashes | Grade 8 | | |
   | Yellowish metal, unmarked | Brass, not an SAE grade | not published as *S*<sub>p</sub> | |
   | Gray, marked "18-8", "304", "A2-70" or unmarked | Stainless, not an SAE grade | not on the SAE chart | |

2. **Verify the diameter.** With [calipers]{Qty: 1, Cat: tool}, measure the
   outside (major) diameter of the threads on one bolt. It should read
   slightly *under* the nominal 0.250 in (thread manufacturing allowance).
   Record: *d*<sub>measured</sub> = ______ in.

3. **Verify the pitch.** Match leaves from the
   [thread pitch gauge]{Qty: 1, Cat: tool} against the threads until one
   nests perfectly: ______ threads per inch. Confirm it agrees with the
   "-20" in 1/4-20. (No gauge? Count crests against a rule across 1 in.)

4. **Find the two that are not graded.** Set the brass bolt aside for the
   instructor's failure demo, and set the stainless one aside too. Then, one
   sentence in your notes: **what would you do in a shop with a bolt you
   cannot identify?**

   That is the honest version of this step. Color identifies the brass one
   instantly and there is no reason to pretend otherwise. The tells sometimes
   offered instead do not work: hefting is not a test, because common brasses
   are only about 8% denser than steel and you cannot feel that in a 1/4-20
   bolt; "no grade marks" does not single it out, because the stainless bolt
   may be unmarked too; and "softer thread edges" is a judgment you would
   have to already know the answer to make. What a shop actually does with an
   unidentifiable fastener is not use it, and that is the answer worth
   writing down.

## What this shows

The grade-marking system (Shigley Table 8-9) exists because bolts of
identical geometry can differ substantially in strength. Put a number on it
from the table rather than guessing: **Grade 5 has a proof strength of 85 ksi
and Grade 8 has 120 ksi**, so the ratio across the two graded bolts in your
pile is **1.41**, not a factor of three. Across the full pile the spread is
wider, since brass and stainless are weaker again, but there is no common
basis on which to quote a single figure for that, which is itself worth
noticing.

Mixed and misidentified hardware is a genuine field failure mode, and
counterfeit fastener supply is a documented problem in aerospace and
infrastructure procurement. Be careful which examples get attached to it,
though: the 1986 Chinook accident off Sumburgh is often cited here, and the
official finding does not support it. AAIB Report 2/1988 attributes that loss
to a catastrophic failure of the forward transmission, not to a substituted
fastener.

Thread designation (1/4-20 UNC) plus grade marking together fix
*A*<sub>t</sub> and *S*<sub>p</sub>, the only two numbers your warm-up
predictions needed, and the two bolts you set aside have neither.
