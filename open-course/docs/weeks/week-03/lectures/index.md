# Week 3 Lecture


## Week 3, Mon Sep 14 to Fri Sep 18

| When | What | Links |
|---|---|---|
| Mon Sep 14, 12:00 to 12:50 pm | L5, Bending stress | presentation{target="_blank" rel="noopener"}, [\[DEPRECATED\] deck]() |
| Wed Sep 16, 12:00 to 12:50 pm | L6, Transverse shear | presentation{target="_blank" rel="noopener"}, [\[DEPRECATED\] deck](), [class recording](https://youtu.be/ooB7kteMr3E) |
| Thu Sep 17, 2:00 or 3:00 pm, your section's slot | Lab 3, Shear Versus Bending (Beam Length finite element analysis (FEA)) | [tutorial page](../../../lab-03-shear-versus-bending/), writeup submission |
| Fri Sep 18, 12:00 to 12:50 pm | L7, Stress concentrations | presentation{target="_blank" rel="noopener"}, [\[DEPRECATED\] deck]() |

**Deadlines:** pre-class check-in Mon Sep 14 at 12:00 noon (required); Lab 2 writeup Wed Sep 16 at 5:00 pm (required); HW 2 Fri Sep 18 at 5:00 pm (required).


Each lecture has an interactive presentation that opens in a new tab: step through it with the right arrow key, and pause on each question before revealing its answer. The earlier PowerPoint decks on OneDrive are still linked, marked \[DEPRECATED\].

Working through the presentations and submitting the check-in quiz are required. The hands-on tutorials linked with the demos are optional.

## Pre-class check-in (5 points)

Work through the presentations listed below, then answer this quiz by **Monday, Sep 14 at 12:00 noon**: ten concept questions from the presentations, plus an ungraded box for the question you want addressed in class. All three presentations (L5, L6 and L7) are pre-class material for this Monday check-in, even though L6 is taught on Wed Sep 16 and L7 on Fri Sep 18. L7 mentions Lab 3 (Thu Sep 17) in a few places; you can follow those parts without having done the lab yet. Unlimited attempts before the deadline, highest score kept. The feedback on the concept questions links the Shigley section each came from. Your two lowest check-in scores are dropped.

## L5: Mon Sep 14: Bending stress

Flexure formula and bending-stress distributions (Shigley [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114). Demo, in class on Wednesday, September 16 and Friday, September 18: the [configurable beam kit](../../../beam-bending-kit/), loaded with a plastic ruler. Everyday example: why a diving board tapers toward the tip.

<p style="margin:1em 0 0.4em"><strong>Open the L5 interactive presentation</strong></p>

It opens in a new tab. If it does not open, use the L5 presentation assignment instead.

[\[DEPRECATED\] L5 slide deck]()

**Shigley for this presentation** (each link opens the online reader at that section, which needs your VitalSource access; the section number and page beside it work in any copy):

- [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114, Normal stresses for beams in bending, with worked Examples [3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/42[data-uuid-bc96f85f165e4767aae599bcf7b98691]/2[data-uuid-84603d68c9354afaa27c4b5aa8fc0b39]/1:9[e%203%2C%E2%80%937]) and [3-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/44[data-uuid-4354706c12a7446a9202e2f9fef3caa5]/16[data-uuid-47e954709ee34be58e12560b34000c30]/2[data-uuid-82cf05c33c67470d99b5a5bae1c85b01]/1:9[e%203%2C%E2%80%938]), pp. 115 to 117: the bending stress formula, Equation 3-27, the neutral axis at the centroid, and section modulus. [Figure 3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/28[data-uuid-2e03b7ce21b8452da29ad7847b3fa62d]/4/2[data-uuid-8ceabc0f1f054df992254166aa893e40]/4/1:21[cco%2Crdi]) (p. 114) draws the bending stresses according to Equation 3-27, zero at the axis and largest at the surfaces.

## L6: Wed Sep 16: Transverse shear

Shear stress in beams and where it actually peaks (Shigley [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4), p. 118). Callback: the torsion and direct-shear cases of the [foam beam with grid lines](../../../foam-beam-grid/) from Lecture 3 (Wednesday, September 9).

<p style="margin:1em 0 0.4em"><strong>Open the L6 interactive presentation</strong></p>

It opens in a new tab. If it does not open, use the L6 presentation assignment instead.

[\[DEPRECATED\] L6 slide deck]()

**Shigley for this presentation:**

- [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4), p. 118, Shear stresses for beams in bending, with worked Examples [3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/106[data-uuid-112ff0686cbd45f390c0cfcee3e7d6a1]/2[data-uuid-39c0c4edff10440482a327a878669361]/1:9[e%203%2C%E2%80%939]) and [3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/110[data-uuid-07e81c93d4cd4a358e0c525278303dd4]/2[data-uuid-87885e8b445944efb93b353dedf2b952]/1:10[%203%E2%80%93%2C10]), pp. 123 to 124: τ = VQ/Ib, [Figure 3-22](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/46[data-uuid-e991d14502e148ab8ccc8de566e0a50c]/4/2[data-uuid-3f35401ca7224071931252f3e9faecae]/4/1:23[ess%2Ces%20]), p. 120 (the transverse shear stresses in a rectangular beam, parabolic and largest at the neutral axis), and [Table 3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]), p. 121, formulas for maximum transverse shear stress in the common sections. [Figure 3-23](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/98[data-uuid-9dd1118ecfd84d1cb86087d3fc8e3d76]/4/2[data-uuid-3e372b68fcb741b7962970bc73d902d9]/4/1:23[s%20m%2Caxi]) (p. 122) shows when transverse shear matters next to bending.

## L7: Fri Sep 18: Stress concentrations

Kt = σmax/σnom, reading Kt charts ([Table A-15](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]), p. 1060), and the static-design caveat for ductile materials (Shigley [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), p. 136 and [Table A-15](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]), p. 1060). Demo, moved later in the semester: [photoelasticity with a notched model, Kt made visible](../../../photoelasticity/). Everyday examples: the first engaged thread, keyway corners, weld toes. Also in this lecture: the teardown briefing (~10 min, safety, required teardown video, documentation checklist).

<p style="margin:1em 0 0.4em"><strong>Open the L7 interactive presentation</strong></p>

It opens in a new tab. If it does not open, use the L7 presentation assignment instead.

[\[DEPRECATED\] L7 slide deck]()

**Shigley for this presentation:**

- [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), p. 136, Stress concentration, with worked [Example 3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4/2[data-uuid-d79de405ff5c40a9ada9511c4a95eb21]/34[data-uuid-f06a15aa872c49218b4957c7a9be20cf]/2[data-uuid-f989d49c6fb14f17ba43aacea15e822e]/1:10[%203%E2%80%93%2C16]), p. 137: Kt = σmax/σnom is Equation 3-48, [Figure 3-34](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4/2[data-uuid-d79de405ff5c40a9ada9511c4a95eb21]/22[data-uuid-5a6841ae6b4d49a88acc478bf8d1eb76]/4/2[data-uuid-bcc43b26c8d34b9a846f2ba53ed8ab2f]/4/1:19[nsi%2Con%20]) (p. 136) is the thin plate in tension with a transverse central hole that defines the nominal stress on the net section, and the caveat for a ductile part under static loading is on p. 137.
- [Table A-15](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]), pp. 1060 to 1066: the stress-concentration charts. Figure A-15-1, the bar with a transverse hole in tension, and Figure A-15-9, the shoulder fillet in bending, are the two the lecture reads. The link opens the reader at the table itself.
- [§5-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/208[data-uuid-fad1c3aa5578477d8370913b02ff3857]!/4), p. 257, Stress concentration, in the static-failure chapter: the same caveat, from the failure side.

