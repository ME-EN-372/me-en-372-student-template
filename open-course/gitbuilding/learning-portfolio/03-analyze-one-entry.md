# Analyze: the structured problem-solving core (~45 min per entry)

Every entry uses the course's structured problem-solving format, the same
one from the in-class activities, so the portfolio doubles as evidence that
you can run the method without a problem statement handed to you.

1. **Given / Find.** State what you know (dimensions, load estimate,
   material guess) and the single question you are answering, usually
   "what is the factor of safety?" or "what load would make this fail?"
2. **FBD and load path.** Draw the free-body diagram of the load-bearing
   member. Show where the load enters, the reactions, and mark the critical
   section. A photo of a clean hand sketch is expected, this is the free-body
   muscle in every entry.
3. **Governing equation and hand calculation.** Write the governing
   relation *symbolically first*, then substitute numbers. Typical
   single-concept entries:
   - Bending member: σ<sub>max</sub> = *M c* / *I*, with *I* = *b h*³ / 12
     (rectangle) or *I* = π *d*⁴ / 64 (round)
   - Pin or bolt in shear: τ = *F* / *A*
   - Slender column: *P*<sub>cr</sub> = π² *E I* / (*K L*)², state your
     *K* and why
   - Beam stiffness: δ = *P L*³ / (3 *E I*) (cantilever tip) or
     *P L*³ / (48 *E I*) (center of simple span)
   - Fatigue-loaded member: mean/alternating stress and a Goodman check
4. **Material property with a source.** Look up (and cite) the strength you
   compare against, Shigley's tables, MatWeb, a manufacturer datasheet.
   Choosing a defensible *S*<sub>y</sub> or *S*<sub>ut</sub> for an unknown
   consumer material is itself independent learning; record how you decided.
5. **Answer with a sanity check.** Report the factor of safety, or the
   predicted failure load, to **two significant figures**, your inputs are
   estimates. And name the criterion the *n* is computed against:
   *n* = *S*<sub>y</sub>/σ' with a von Mises equivalent stress for a
   ductile part under combined loading, a Goodman check for the fatigue
   entry, a buckling load ratio for the column. A bare *n* = *S*/σ is only
   meaningful when both symbols are the same kind of quantity, and saying
   which kind is part of the analysis.

   Then sanity-check it against the world, not against a target band.
   There is no range consumer hardware "should" land in: a plastic snap
   fit near 1, a hand tool at 20, and a sacrificial shear pin below 1 by
   design are all real, and adjusting assumptions until *n* falls
   somewhere comfortable is the habit this assignment exists to break. The
   useful checks are external: a printed load rating, a code requirement,
   a manufacturer spec, or the plain fact that the artifact survives its
   daily load. If *n* < 1 for a load the object visibly carries, something
   in the model is wrong, and finding it is the entry. If *n* is
   legitimately extreme, say *why* the designer chose it.
6. **Reflection (the independent-learning paragraph, required).** In 5-8 sentences answer:
   What did you have to learn or figure out on your own to finish this
   entry (a property, a modeling choice, a formula from a chapter we
   skipped)? Where did you look, and how did you decide the source was
   trustworthy? Which estimate most controls your answer, and how would you
   tighten it? What would you now ask the component's designer?

## Worked micro-example (level of depth expected)

> *Closet shelf bracket, stamped steel, 250 mm arm, cross-section ~20 × 2 mm
> at the root, thickness measured with borrowed calipers. Load estimate:
> 150 N of books at mid-arm →
> M ≈ 150 N × 0.125 m ≈ 19 N·m. Flat-strip model: I = b h³/12 =
> 0.02 × (0.002)³/12 ≈ 1.3 × 10⁻¹¹ m⁴, c = 0.001 m → σ = M c / I ≈
> 1.4 GPa, far beyond the yield strength of any plausible stamped mild
> steel, so the flat-plate bending model must be wrong. The bracket's
> formed lips make the root a channel, and measuring them gives the model
> its missing depth: outer section 20 mm wide × 20 mm deep, 2 mm thick
> throughout. Composite-section arithmetic puts the centroid 7.4 mm from
> the flange, I ≈ 4.5 × 10⁻⁹ m⁴, and the far fiber at c ≈ 12.6 mm, so
> σ = M c / I ≈ 52 MPa. Against S<sub>y</sub> = 250 MPa for low-carbon
> sheet (an assumed classroom value, since the bracket's grade is
> unknown), n ≈ 4.8. Reflection: the insight I had to find on my own is
> that the formed lip moves the blank's material away from the neutral
> axis, so the same mass buys ~350× the I of the flat strip. It also
> stiffens the free edge and gives the part a screw land, so I would not
> claim stiffness is its only purpose. The analysis failed until the model
> matched the geometry.*

The false start is deliberately included: entries that show a wrong first
model corrected by physical reasoning score **better** than entries that
present only a polished answer.

## What this shows

Hand analysis of unfamiliar hardware is where the structured method proves
its worth: with no answer at the back of the book, the only way to trust
your number is the discipline of the steps, symbolic first, cited
properties, sanity check against the world. The required reflection converts
the calculation into independent-learning evidence: what you *learned independently*, not
just what you computed.
