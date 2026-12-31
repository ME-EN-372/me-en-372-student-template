[structured worksheet]:Parts.yaml#StructuredWorksheet
[team whiteboard]:Parts.yaml#TeamWhiteboard
[calculator]:Parts.yaml#Calculator

# Stage 4: Execute the plan (15 min)

Work your numbered plan in order on the
[structured worksheet]{Qty: 1, Cat: part}, one row of the calculation
table per plan step. Split the work, one member drives the
[calculator]{Qty: 1, Cat: tool}, one keeps the FBD and running results
on the [team whiteboard]{Qty: 1, Cat: tool}, one audits every line's
units in the second marker color. The instructor circulates but does
not confirm answers.

## Calculation table (one row per plan step)

| Plan step | Equation (symbols first) | Substitution (numbers **with units**) | Result + unit | Sanity note |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

Rules of the table:

1. **Symbols before numbers.** Write the equation algebraically, solve
   for the target symbol, *then* substitute. (This is what makes your
   work checkable in Stage 5, and gradeable partial-credit-wise on
   every exam in this course.)
2. **Units ride along in the substitution column.** If N·mm meets MPa
   meets inches in one line, the audit marker catches it here.
3. **Sanity note per row**, one clause: "≈ 126 N·m from power
   cross-check", "stress ≪ *S*<sub>y</sub>, plausible", "*K*<sub>f</sub>
   assumed, flag for Verify".
4. **Draw the FBD before plan step 2.** The shaft between bearings
   with the overhung pulley: belt tensions, bearing reactions, torque
   in and out. If your FBD carries only a torque arrow, revisit the
   Socratic question from Step 2.

## Likely plan, in symbols (don't peek until your own plan exists)

- Net drive torque from the belt: *T* = (*F*<sub>1</sub> −
  *F*<sub>2</sub>) · *D*/2, cross-check against
  *T* = *P* / ω from the motor data through the reducer.
- Moment at the failed shoulder from the overhung radial load
  *F*<sub>r</sub> ≈ *F*<sub>1</sub> + *F*<sub>2</sub>:
  *M* = *F*<sub>r</sub> · (overhang).
- Section stresses at *d* = 35 mm: σ<sub>rev</sub> = 32 *M* /
  (π *d*³), **fully reversed**, because the shaft rotates under a
  fixed-direction moment, and τ<sub>steady</sub> = 16 *T* / (π *d*³).
- Endurance limit: *S*<sub>e</sub> = *k*<sub>a</sub> *k*<sub>b</sub>
  *k*<sub>c</sub> *k*<sub>d</sub> *k*<sub>e</sub> *k*<sub>f</sub> ·
  0.5 *S*<sub>ut</sub> (Shigley [Ch. 6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/234[data-uuid-679da4c52d0b4c5fbdbbf607afe27e8d]!/4)). Write down the value you
  used for **every one of the six**, including the ones you set to 1.0.
  Taking *k*<sub>e</sub> = 1.0 is a choice, and the choice it makes is a
  50 % reliability basis, which is worth saying out loud in a failure
  investigation.
- Stress concentration at the shoulder. The as-built fillet radius was
  never recorded, so run the three trial radii the packet supplies
  (r = 0.5, 1.5 and 3.5 mm at *D*/*d* ≈ 1.57): *K*<sub>t</sub> from
  Shigley Fig. A-15-9 in bending and *K*<sub>ts</sub> from Fig. A-15-8 in
  torsion, the notch sensitivity *q* from Fig. 6-26 (Fig. 6-27 for
  torsion) at *S*<sub>ut</sub> = 630 MPa, and then
  *K*<sub>f</sub> = 1 + *q*(*K*<sub>t</sub> − 1) and *K*<sub>fs</sub>
  likewise. Report *n* for all three radii; the spread is the answer to
  "how much does the missing dimension matter".
- Modified-Goodman factor of safety at the shoulder:
  1/*n* = *K*<sub>f</sub> σ<sub>rev</sub> / *S*<sub>e</sub> +
  σ′<sub>m</sub> / *S*<sub>ut</sub>, with the steady torsion entering as a
  von Mises midrange stress
  σ′<sub>m</sub> = √3 · *K*<sub>fs</sub> τ<sub>steady</sub>. The
  concentration belongs on **both** terms: the shoulder concentrates the
  steady torsional stress as well as the alternating bending, and leaving
  it off the mean term reads *n* high, by roughly 5 to 8 % here.

Finish by **boxing** your *n* on the whiteboard with its two most
fragile assumptions written beside it, not "done", *defensible*.

**What this shows:** Execute is deliberately the *least* creative
stage, if stages 1-3 were honest, this is fifteen minutes of careful
bookkeeping. Teams that feel lost here are almost always paying for a
skipped assumption or an unconverted unit upstream, which is the
lesson: the structured method moves the struggle to where it is cheap.
