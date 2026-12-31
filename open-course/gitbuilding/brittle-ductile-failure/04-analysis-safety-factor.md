[worksheet]:Parts.yaml#Worksheet

# Analysis, safety factor & exit question (8 min)

Complete the analysis on your [worksheet]{Qty: '1 per student', Cat: tool}
individually; compare with a neighbor before the class debrief.

## A-1. Compare observation to prediction (5 min)

Consolidate your four tests and score your Step-1 predictions:

| Test | Predicted theory class | Predicted angle | Observed angle | Prediction correct? |
|---|---|---|---|---|
| Chalk, torsion | | 45° (if brittle) | | |
| Chalk, bending | | 0° (if brittle) | | |
| Tootsie Roll, torsion | | 0° (if ductile) | | |
| Tootsie Roll, bending | | yields/hinges (if ductile) | | |

Answer in one sentence each:

- **A-1a.** Both specimens were loaded in the *same mode*, nominal torsion,
  which puts principal tension at 45° to the axis and maximum shear on the
  transverse plane. Why did they then break on planes 45° apart? (Note what
  the question is not claiming: the two specimens did not see the same torque
  or the same stress magnitude, only the same *orientation* of principal
  planes.)
- **A-1b.** Which two observations (angle aside) independently identify the
  chalk as brittle? *(Hint: warning before failure; do the halves refit?)*

## A-2. Quick factor-of-safety calculation (3 min)

Treat a chalk stick as a solid round bar of diameter *d* ≈ 9.5 mm
(*r* ≈ 4.75 mm) with an ultimate shear strength **τ<sub>ult</sub> ≈ 2 MPa**.

1. Compute the torque that fractures it. For a solid round section,
   τ = *T r* / *J* with *J* = π *r*⁴ / 2, so
   *T*<sub>ult</sub> = τ<sub>ult</sub> · π *r*³ / 2.
   You should get *T*<sub>ult</sub> ≈ 2 × 10⁶ Pa × π × (4.75 × 10⁻³ m)³ / 2
   ≈ **0.34 N·m**, which is why bare hands break it so easily.
2. Suppose a working torque of *T* = 0.10 N·m. On a 9.5 mm diameter that is a
   tangential force of 0.10 / 0.00475 ≈ 21 N at the surface, which is a light
   two-finger twist. (It is not a stubborn jar lid: those are far larger in
   diameter and take much more torque. The number here is chosen to be a
   convenient fraction of the fracture torque, not to model anything.)

   Compute the ratio *T*<sub>ult</sub> / *T* ≈ 0.34 / 0.10 ≈ **3.4**.
3. **Now say what that 3.4 is and is not.** It is the ratio of one estimated
   fracture torque to one assumed working torque, using a single handbook
   value for τ<sub>ult</sub>, on one specimen, in one loading mode. Writing
   *n* = 3.4 and calling it a factor of safety implies a design basis that
   none of those inputs supply. Missing from it, at minimum:
   - an **allowable** strength rather than a mean ultimate one;
   - the **scatter** of that strength, which for a brittle moulded material
     is wide and is the whole reason brittle design is statistical;
   - a stated **reliability target** the factor is meant to achieve;
   - the **flaw population**, since brittle fracture starts at the worst flaw
     in the stressed volume and a bigger part contains worse flaws;
   - **load uncertainty**, environment, and what happens if it fails.

   On your worksheet, in one sentence: name **one reason brittle parts are
   given larger design factors than ductile ones**, and in a second sentence,
   name **one item from the list above** that you would most want before
   putting a number like this on a drawing. (Think: how much warning does the
   part give, and how much does its strength vary piece to piece?)

## Exit question (individual, typed into your worksheet file and committed before you leave)

> In one sentence each: **(a)** what does the 45° chalk fracture tell you?
> **(b)** What does it *not* tell you about von Mises vs. Tresca?

*(Expected: (a) chalk is normal-stress-governed, brittle fracture follows
the plane of maximum tensile σ<sub>1</sub>; (b) nothing, von Mises and
Tresca are both ductile yield criteria that predict yield magnitude, not
fracture planes, so no fracture-angle observation can choose between
them.)*

## Debrief (instructor-led, last 2 min)

- Show of hands: who predicted all four planes correctly?
- Design connection: given only a material datasheet, the *first* decision
  in Shigley [Ch. 5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/204[data-uuid-7394f3027cab4fec84ec887bfdff6d2e]!/4) is brittle vs. ductile (a common screen: brittle if
  elongation at fracture < ~5 %), that single classification selects the
  theory family, exactly as it selected the fracture plane today.
- Optional extension (quantitative): an instrumented torsion test of a
  thin-wall annealed aluminum or copper tube with a low-range digital
  torque adapter *can* separate von Mises from Tresca, because they predict
  different yield torques (0.577 vs. 0.5 · S<sub>y</sub>), groups predict
  under all three theories, then compare to the measured value.

## Going further

- Shigley's *Mechanical Engineering Design* (11th ed.): **[§5-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/210[data-uuid-157c0bf43d7d4b0aa6468fd8ec9f1008]!/4)**
  (maximum-shear-stress / Tresca), **[§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4)** (distortion energy / von
  Mises), **[§5-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/220[data-uuid-9d503cb763314b82989f68b3fc9b0e5c]!/4)** (maximum-normal-stress), **[§5-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/222[data-uuid-c54510c89e70451280a6b7aa659df7aa]!/4) to [§5-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/224[data-uuid-b23f1b20c2714e8b888c9212265a085b]!/4)**
  (Coulomb-Mohr and modified Mohr for brittle materials).

## Cross-references

- Activity 4.1 (and companion Activity 2.2) in
  `hands-on-activities/hands-on-activities.md`.
- Tier-1 items 3-4 in `hands-on-activities/hands-on-activities-bill-of-materials.md`.
- Related tutorials in this series: *Chocolate Fracture Competition*
  (impact energy) and *Photoelasticity Stress Visualization*
  (stress concentration).
