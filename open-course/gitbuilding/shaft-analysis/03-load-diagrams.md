[worksheet]:Parts.yaml#Worksheet

# Shear, moment, and torque diagrams (10 min)

Your [worksheet]{Qty: 1, Cat: tool} scenario card specifies the loading. If
your card is the **default scenario**, it reads:

> The shaft rotates in bearings at journals **A** (left) and **B** (right),
> span **L** = your measured bearing-to-bearing distance. A gear at the
> keyway seat (position *x*<sub>g</sub>) applies a single transverse load
> **F = 100 lbf** (its direction is fixed in space while the shaft rotates)
> and delivers a steady torque **T = 150 lbf·in**, which exits through a
> coupling at the right end of the shaft. Neglect shaft weight.

Work as a team on one large diagram:

1. Draw the **free-body diagram**: bearing reactions *R*<sub>A</sub> and
   *R*<sub>B</sub>, gear load *F* at *x*<sub>g</sub>. Solve statics:
   *R*<sub>B</sub> = *F* · *x*<sub>g</sub> / *L* and
   *R*<sub>A</sub> = *F* − *R*<sub>B</sub>.
2. Draw the **shear diagram** *V*(*x*): constant *R*<sub>A</sub> from A to
   the gear, then step down by *F*.
3. Draw the **moment diagram** *M*(*x*): triangular, peaking at the gear
   with *M*<sub>max</sub> = *R*<sub>A</sub> · *x*<sub>g</sub>.
4. Draw the **torque diagram** *T*(*x*): zero from A to the gear, constant
   *T* from the gear to the coupling, zero after it leaves.
5. **Read off the local loads at each candidate section** from Step 2 and
   fill in the table, this is the input to the stress analysis:

| Quantity | Section 1 | Section 2 | Section 3 |
|---|---:|---:|---:|
| Position *x* (in) | | | |
| Local bending moment *M* (lbf·in) | | | |
| Local torque *T* (lbf·in) | | | |
| Is this the max-*M* location? (y/n) | | | |

6. Circle the section with the **largest moment**. Is it the same section
   anyone predicted in Step 1? Note it, Step 5 needs this.

> **What this shows:** the *V*, *M*, *T* diagrams are week-one machinery reused for
> machine elements. Because the shaft **rotates** under a fixed-direction
> load, every fiber sees the bending stress swing fully from tension to
> compression once per revolution, so the local *M* becomes the
> **alternating** moment *M*<sub>a</sub>, while the drive torque is steady:
> *T*<sub>m</sub> = *T*, *T*<sub>a</sub> = 0. That load classification is
> exactly what the DE-Goodman criterion in the next step consumes.
