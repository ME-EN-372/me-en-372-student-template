# Self-locking reveal & reconciliation (6 min)

## The reveal (2 min)

1. With the load raised, the instructor **lets go of the handle** and steps
   back. Watch the platform.
2. Nothing moves. The jack is **self-locking**: the load cannot back-drive
   the screw, because the lowering torque stays positive. For a square
   thread that condition is

   > π *f* *d*<sub>m</sub> > *l*  ⟺  *f* > tan λ  (Shigley Eq. 8-3)

   and for the **Acme** thread the jack almost certainly has, every
   friction term picks up sec α, so it becomes

   > π *f* *d*<sub>m</sub> sec α > *l*  ⟺  *f* sec α > tan λ,
   > equivalently *f* > tan λ cos α

   with α = 14.5° and sec α ≈ 1.033. Use the Acme form, the same one you
   used in the prediction step; the square-thread version is here so you
   can see what the sec α is doing.

   Check it with your numbers: compare *f*<sub>eff</sub> sec α from the
   demonstration page against your measured
   tan λ = *l* / (π *d*<sub>m</sub>). Then say **how much** margin there
   is, as the ratio *f*<sub>eff</sub> sec α / tan λ, and note that this
   margin includes all the linkage friction that got lumped into
   *f*<sub>eff</sub>: the thread on its own holds with less margin than
   your number suggests.

## Reconciliation (4 min)

3. The instructor tallies the prediction cards against the measured values.
   Fill in your team's row:

| Quantity | Predicted (thread only) | Measured (whole mechanism) | % difference |
|---|---:|---:|---:|
| Raising torque *T*<sub>R</sub> (in·lb) | | | |
| Lowering torque *T*<sub>L</sub> (in·lb) | | | |
| Efficiency *e* | | | |
| Self-locking? (y/n) | | | |

The column headings are the point of the table. Your prediction was for a
thread; your measurement was of a thread plus a linkage plus a thrust face,
so a measured torque **higher** than predicted is the expected result rather
than an error. Do not adjust *f* until the two agree and call that a
measured friction coefficient.

4. Team discussion. Write short answers:

**R-1. Where did the energy go?** For one handle revolution, compute input
work 2π *T̄*<sub>R</sub> and useful work *W* · *l*<sub>eff</sub>. The
difference is heat at the thread (and linkage pins). Express it as a
percentage of the input.

**R-2. Efficiency and self-locking pull against each other.** Start from
the small-angle efficiency *e* ≈ tan λ / (tan λ + *f*) and substitute the
self-locking condition *f* > tan λ. Show that self-locking therefore forces
*e* < 1/2: **a self-locking screw cannot be more than about 50 % efficient**,
and a real one with friction well above tan λ lands far below that. Then
answer: why do jack designers accept roughly 25 % on purpose, and what
extra part would a **ball screw** jack need, given that a ball screw runs
near 90 % and is nowhere close to self-locking?

**R-3.** Your back-solved *f*<sub>eff</sub> against the assumed 0.15: if
they differ, list two physical reasons. Candidates: lubrication state,
thread surface finish, trunnion and thrust-face friction lumped into the
thread term, and linkage-pin losses attributed to the screw. Say which
direction each one pushes the number.

**R-4. The C-clamp.** A C-clamp is a power screw with a swivel pad, and it
is the cheap version of this whole activity. Take a 3/8-12 single-start
Acme screw, so *p* = *l* = 0.0833 in and
*d*<sub>m</sub> = *d* − *p*/2 = 0.375 − 0.042 = 0.333 in, a hand torque of
2 lbf·ft = 24 in·lb, and *f* = 0.15 with sec α = 1.033.

- **(a)** Estimate the clamping force from the thread alone, using Eq. 8-5.
  *(You should land near 600 lbf. The flip side of low efficiency is a
  large force amplification.)*
- **(b)** Now add the swivel pad, which is a collar:
  *T*<sub>c</sub> = *F* *f*<sub>c</sub> *d*<sub>c</sub> / 2 (Eq. 8-6). Take
  *d*<sub>c</sub> = 0.5 in and *f*<sub>c</sub> = 0.15. Your 24 in·lb now
  has to cover both terms, so solve *T* = *T*<sub>R</sub> + *T*<sub>c</sub>
  for *F*. *(Near 310 lbf.)*
- **(c)** The pad roughly halved the answer. Say in one sentence what that
  means for part (a) as an engineering estimate, and which of the two you
  would quote if someone asked how hard their C-clamp squeezes.

## Deliverables

- **Per team:** the prediction card (turned in before the demo) plus the
  completed measurement/reconciliation tables and R-1 to R-4.
- **Due:** end of class.

## Going further

- **Primary text:** Shigley's *Mechanical Engineering Design* (11th ed.), 
  **[§8-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4) to [§8-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/302[data-uuid-17535baa46cb4f91acd7a52c3e5defd1]!/4)** (thread standards, mechanics of power screws),
  **Eqs. 8-1 to 8-6** (raising/lowering torque, self-locking, efficiency,
  Acme and collar corrections), **Table 8-5** (friction coefficients).

## Cross-references

- Activity ME.2 in `hands-on-activities.md` (Machine-Element Activities).
- Items 36-37 in `hands-on-activities-bill-of-materials.md` (scissor jack,
  torque screwdriver); item 14 (shared calipers).
