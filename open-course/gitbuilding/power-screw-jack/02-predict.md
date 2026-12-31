[known weight]:Parts.yaml#KnownWeight

# Predict the torque and efficiency (5 min)

Each team now computes a prediction and **commits it on a card** (team name,
predicted *T*<sub>R</sub>, predicted *e*) handed to the instructor *before*
the demo. The [known weight]{Qty: 1, Cat: part} *W* is announced (written on
the plate).

1. **Load on the screw.** Because the scissor linkage trades force for
   travel, the screw does not simply feel *W*. You don't need the linkage
   geometry, energy bookkeeping does it for you. Work in one turn:
   input = 2π *T*; useful output = *W* · *l*<sub>eff</sub>. So predict
   torque directly at the *load* using the effective lead. Equivalently,
   the screw's axial force is *F* ≈ *W* · (*l*<sub>eff</sub> / *l*) at
   your measured height (ideal linkage).
2. **Predicted raising torque.** Assume steel on steel, lubricated:
   *f* ≈ 0.15, which sits in the middle of Shigley Table 8-5's 0.11 to 0.17
   band for a steel screw in a steel nut. Write the assumption down, because
   it is an assumption: nobody has measured the friction on this jack, and
   whether its thread is greased, dry, or dirty is not something the
   prediction can know. It also decides your answer, so note how much a
   move to 0.11 or to 0.17 would change *T*<sub>R</sub>.
   For an Acme thread include sec α, α = 14.5° (sec α ≈ 1.033):

   > *T*<sub>R</sub> = (*F* *d*<sub>m</sub> / 2) · (*l* + π *f* *d*<sub>m</sub> sec α) / (π *d*<sub>m</sub> − *f* *l* sec α)  (Shigley Eq. 8-5 form)

   with *F* from item 1. If the jack drive has a thrust collar or pivot
   cup, add *T*<sub>c</sub> = *F* *f*<sub>c</sub> *d*<sub>c</sub> / 2
   (Eq. 8-6), for most scissor jacks the trunnion nut pivots and this
   term is small; note whether you included it.
3. **Predicted efficiency.** Compute it at the load, where it is
   measurable:

   > *e* = *W* · *l*<sub>eff</sub> / (2π *T*<sub>R</sub>)  (Eq. 8-4 with the load-side lead)

   Also compute the no-collar screw-only ceiling
   *e*<sub>screw</sub> = tan λ (1 − *f* tan λ sec α) / (tan λ + *f* sec α)
   for comparison.
4. **Predicted lowering torque** (Eq. 8-2 with sec α): is it positive
   (torque still required to lower) or negative (the load would run away)?
5. **Self-locking check.** Compare *f* sec α to tan λ. Predict: when the
   instructor lets go of the loaded handle, does the platform hold?

| Prediction | Value |
|---|---:|
| Assumed friction coefficient *f* | |
| Screw axial force *F* ≈ *W* · *l*<sub>eff</sub>/*l* (lbf) | |
| Predicted raising torque *T*<sub>R</sub> (in·lb) | |
| Predicted lowering torque *T*<sub>L</sub> (in·lb) | |
| Predicted efficiency *e* = *W* *l*<sub>eff</sub> / (2π *T*<sub>R</sub>) | |
| Self-locking? (*f* sec α vs. tan λ) | |

> **What this shows:** the efficiency formula *e* = *F* *l* / (2π *T*) is
> nothing but useful work out divided by crank work in, for one revolution.
> Before the demonstration, look at what your inputs produced. With a lead
> angle of a few degrees and *f* around 0.15, the equation gives something
> in the 20 % to 40 % range, which is the paper version of the claim that a
> jack throws away most of your effort.
>
> That band is an output of your assumptions, not a target. If your number
> lands outside it, the useful move is to check the lead and the mean
> diameter you measured, not to adjust *f* until the answer looks familiar.
> And the measured efficiency on the next page will come out **lower** than
> whatever you predict here, because your prediction covers a thread and the
> measurement covers a thread plus a linkage.
