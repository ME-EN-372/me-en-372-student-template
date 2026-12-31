[spreadsheet]:Parts.yaml#Spreadsheet

# Spreadsheet verification and error analysis (21 min)

## Enter and verify (12 min)

1. In the [spreadsheet]{Qty: 1, Cat: tool}, confirm the geometry block from
   Setup (*b*, *h*, *I* for both beams; *L* and gauge positions per run) and
   enter the handbook moduli: acrylic ≈ 450 × 10³ psi, HDPE ≈ 115 × 10³ psi.
2. Enter all six runs, configuration, load, and both gauge readings. The
   workbook computes the theoretical deflection at *both gauge stations*
   from the tabulated beam formulas:

   Simply supported, center load:

   $$\delta(x) = \frac{P x (3L^2 - 4x^2)}{48 E I}, \quad x \le L/2$$

   Cantilever, end load:

   $$\delta(x) = \frac{P x^2 (3L - x)}{6 E I}$$

   Propped cantilever, center load (δ at the load):

   $$\delta = \frac{7 P L^3}{768 E I}$$

   and reports the **signed relative difference, (measured − theory)/theory**,
   for each of your twelve readings.

   **Sign convention, fixed here so the whole team uses one.** Record every
   downward deflection as a **positive** number. Theory values are positive
   too. A positive relative difference then means the beam moved *more* than
   theory predicted, which is what a support that is softer than its ideal
   would produce.
3. Fill in the summary as a team:

| Run | Beam | Configuration | % error at Gauge 1 | % error at Gauge 2 |
|---|---|---|---|---|
| 1a | stiff | simply supported | ______ | ______ |
| 1b | stiff | cantilever | ______ | ______ |
| 1c | stiff | propped cantilever | ______ | ______ |
| 2a | flex | simply supported | ______ | ______ |
| 2b | flex | cantilever | ______ | ______ |
| 2c | flex | propped cantilever | ______ | ______ |

4. **Change one input at a time and watch what moves.** The workbook exposes the
   full chain for each run, reactions, shear $V(x)$, moment $M(x)$,
   curvature $M/(E I)$, slope, deflection, as columns. Pick run 1c (propped
   cantilever) and find where $M = 0$. That is the inflection point, and for
   a center-loaded propped cantilever theory puts it at $x = 3L/11$, which
   for $L = 24\,\mathrm{in}$ is **6.55 in from the clamp**. Check that against what the
   spreadsheet returns before you trust the rest of its columns.

   Then mark 6.55 in on the beam, sight along it from the side, and see
   whether you can find the curvature reversal there. **You may well not be
   able to.** At these loads the curvature is gentle either side of that
   point and the reversal is subtle. That is a real result about the limits
   of eyeballing, not a failed step: if you cannot see it, say so and say
   what you would change (more load, a more flexible beam, a longer span) to
   make it visible.

## Analysis & discussion (9 min)

Answer on the team sheet:

**A-1.** Which configuration shows the largest differences from theory, and
is it the same one for both beams? The usual champion is the clamped root in
the cantilever and propped runs: the jaws always allow a little rotation, so
the real boundary condition sits between "clamped" and "pinned."

Work out the sign before you look. A root that rotates is *softer* than a
perfect clamp, so the beam deflects **more** than theory says, so with the
downward-positive convention above the relative difference comes out
**positive**. Does your data show it? If your clamped runs came out negative,
either the clamp is not the dominant effect or something else is going on,
and A-2 is where you say which.

**A-2.** The polymer *E* values are quoted from handbooks at ±10-15 %, and
HDPE creeps. Which of your twelve readings are most polluted by each
effect? Propose (don't run) a two-minute experiment with this kit that
would measure your beams' actual *E*.

**A-3.** Boundary-condition leverage. Be careful which family you are
comparing against, because the two are reciprocals of each other and mixing
them up is the easiest mistake on this page.

Write each case as $\delta = \frac{c P L^3}{E I}$. The **deflection coefficients** are

$$c = \frac{1}{48} \text{ (simply supported)}, \qquad \frac{1}{3} \text{ (cantilever)}, \qquad \frac{7}{768} \text{ (propped cantilever)}$$

so the **stiffness** $k = \frac{P}{\delta} = \frac{1}{c}\,\frac{E I}{L^3}$, and the normalized
stiffnesses are

$$\frac{k}{E I / L^3} = \frac{1}{c} = 48, \quad 3, \quad \frac{768}{7} \approx 109.7$$

From your own Gauge-1 data, compute $k = P/\delta$ for runs 1a, 1b and 1c,
divide each by $E I / L^3$ for that run, and compare against 48, 3 and 109.7.
Dividing *k* by $c E I / L^3$ instead gives you the family upside down and
lands nowhere near unity. If you would rather stay in the compliance picture,
compute $\delta / P$ and normalize it by $L^3 / (E I)$, and then you should recover
*c* itself: 0.0208, 0.333, 0.00911.

How close did the hardware come?

**A-4.** Superposition preview: the propped cantilever has no entry of its
own in some deflection tables, it can be *built* by superposition (a
cantilever with the center load) + (a cantilever with an upward tip force
sized so the tip deflection is zero). Sketch this decomposition and state
the equation you would solve for the prop reaction.

> **What this shows:** the matched spreadsheet turns the beam-theory chain
> load → *V* → *M* → curvature → slope → δ from lecture material into columns
> you can audit against hardware, the linkage this activity exists to build.
> The systematic errors you quantified (imperfect clamps, uncertain *E*,
> creep) are precisely the ones a practicing engineer carries as design
> margin: nobody's boundary condition is as clean as its free-body diagram.

## Reading

- Shigley [§4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4) to [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4) and **Table A-9** (beam deflection formulas);
  [§4-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4)-style statically indeterminate reasoning for the propped case.
- Companion activities: *Pool Noodle Deflection Shapes* (qualitative
  boundary-condition intuition) and the *Four-Part Beam Deflection Lab*
  (parameter scaling with *P*, *L*, *E*, *I*).
