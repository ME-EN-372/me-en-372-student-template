[heat-treated clips]:Parts.yaml#HeatTreatedClips

# Analysis and Connection (7 min)

Answer A-1 to A-5 on your tally sheet using the pooled class table and the
projected plot. Then compare against your Step-1 predictions.

**A-1. Amplitude effect.** Compute the class ratio
median *N*<sub>45°</sub> ÷ median *N*<sub>90°</sub>. Compare it to your Q-2
prediction. Is life closer to *linear* in amplitude, or much steeper?

**A-2. Scatter.** From the table, what is max ÷ min at your amplitude? Was
your Q-3 prediction of partner-to-partner agreement too optimistic? In one
sentence: why can two "identical" clips have very different lives?
(Hint: think surface nicks, wire microstructure, exact bend location, and the
bend radius each bender happened to use.)

**A-3. Shape of the trend.** On the projected amplitude-vs-log *N* plot,
describe the trend in words: does amplitude fall as life rises, and by how
much between your two or three groups? Do **not** fit
*S*<sub>f</sub> = *a N*<sup>*b*</sup> to it. Two or three amplitude levels
cannot test a power law, and the vertical axis is a commanded angle rather
than a stress, so a fitted *a* and *b* would be numbers without units or
meaning.

**A-4. Why this cannot give an endurance limit.** Steels exhibit an
**endurance limit** *S*<sub>e</sub>, a stress amplitude below which life
becomes very long, appearing as a "knee" that flattens the S-N curve near
10⁶ to 10⁷ cycles (Shigley
[§6-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4);
*S*<sub>e</sub>′ ≈ 0.5 *S*<sub>ut</sub> for steels below about 200 kpsi
ultimate strength, capped at 100 kpsi above that, and it is a design idealization
under stated surface, size, and environment conditions rather than a promise of
infinite life). List, in three bullets, the reasons your class data cannot be
extrapolated to a 10⁶-cycle amplitude. Aim at these: nothing measured a
stress; the specimens ran in the low-cycle regime where plastic strain rather
than elastic stress governs; and no specimen was run out without failing, so
the data contain no evidence about where a knee would be.

**A-5. Mean stress, as a contrast.** A fully reversed cycle has equal tension
and compression peaks, mean stress σ<sub>m</sub> = 0 and stress ratio
*R* = −1. In a stress-controlled elastic test, adding a **tensile mean
stress** at the same alternating stress shortens life, which the modified
Goodman line expresses as
σ<sub>a</sub>/*S*<sub>e</sub> + σ<sub>m</sub>/*S*<sub>ut</sub> = 1/*n*.
State that relationship in one sentence of your own.

Then say why bending your clip from 0° to +90° instead of ±90° would **not**
be a test of it: the clip is already yielded, so it carries residual curvature
and a residual stress field that neither σ<sub>a</sub>, σ<sub>m</sub>, nor
*R* can be read off the commanded angles. Halving the angular range does not
halve a stress you never measured.

## Optional A/B demo: heat-treated clips

If the instructor prepared
[heat-treated clips]{Qty: '3 per condition per section', Cat: part} before
class, a volunteer pair runs three **quenched**, three **annealed** and three
untreated control clips at ±90° while the class watches the counts:

- The **quenched** clips should be harder and less able to absorb plastic
  strain, so a short life is the expected direction.
- The **annealed** clips should bend with less force and take more strain per
  cycle before cracking.

Whether the class actually sees that is the interesting part. Office paper
clips are an undocumented low-carbon steel and the treatment is a torch and a
bucket, so the effect may be smaller than the factor of 2 to 3 scatter you
just measured on untreated clips. Three specimens per condition is enough to
say "the groups look different" or "they do not"; it is not enough to put a
number on the difference. Keep these counts out of the pooled class data,
because they are a different specimen population.

(The torch and quench work happens before class. Students handle the clips
only after they are labeled and fully cooled, so there is nothing hot
enough to burn anyone.)

## What this shows

This activity has touched the map of Shigley [Chapter 6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/234[data-uuid-679da4c52d0b4c5fbdbbf607afe27e8d]!/4): cyclic
plastic strain drives crack initiation and growth ([§6-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/236[data-uuid-193b2aed98154eeea0a8bd7b9498eb22]!/4) to [§6-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/240[data-uuid-ee3e814d163440f78716949d2b2b3eac]!/4)); life against
amplitude follows a steep power law that only looks sensible on a log axis
([§6-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/242[data-uuid-ccf1bf69f4b24b1a87670ce22826a353]!/4), Eq. 6-13); scatter is intrinsic and motivates the reliability factor
([§6-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4)); steels show an endurance limit at long life ([§6-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4)); and mean stress
shifts the whole picture, which the **Goodman diagram** ([§6-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4)) exists to
handle.

What it has **not** done is measure any of them. No stress was measured, three
amplitude levels cannot fit a curve, no specimen was run out, and the clip's
alloy is unknown. Every quantitative fatigue result in this course comes from
a controlled test, not from this one. What you take away is the shape of the
trend and the size of the scatter.

The scatter is the part worth carrying forward. When you next compute
*S*<sub>e</sub> = *k*<sub>a</sub>*k*<sub>b</sub>*k*<sub>c</sub>*k*<sub>d</sub>*k*<sub>e</sub>*k*<sub>f</sub>*S*<sub>e</sub>′
on a homework problem, remember the cloud your class just made, and remember
that only *k*<sub>e</sub> is about that cloud. The other five factors correct
for surface finish, size, load type, temperature, and everything else
(Shigley [§6-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4)).
