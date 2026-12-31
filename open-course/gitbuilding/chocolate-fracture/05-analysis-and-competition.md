[score sheet]:Parts.yaml#ScoreSheet

# Analysis, class pooling & competition (13 min)

Compute (5 min), pool with the class (5 min), then judge the competition
and answer the exit question (3 min). Everything goes on the
[score sheet]{Qty: '1 per team', Cat: tool}.

## A-1. Compute E<sub>abs</sub> and impact strength (5 min)

For every completed-break trial:

1. **Absorbed energy:**
   E<sub>abs</sub> = *m g L* (cos θ<sub>f</sub> − cos θ<sub>i</sub>).
   Work in kg and m, keep your angle units consistent, and the result is in
   joules.

   **Subtract your Step-2 friction offset E<sub>fric</sub> from every trial**,
   not only from the ones where it happens to be large. Subtracting it only
   above some threshold leaves a known one-sided bias in every trial below the threshold and treats the three
   temperature conditions inconsistently, which is exactly the comparison the
   activity is making. A correction you apply to some trials and not others is
   worse than no correction.

   Then note what the correction is and is not. E<sub>fric</sub> comes from an
   **empty** swing, and an empty swing takes a different path over a different
   time from a swing that hits a specimen, so it is an approximation. Say in
   your write-up how big it was relative to your E<sub>abs</sub> values,
   because that ratio is how much this approximation could matter.
   *Worked example:* *m* = 0.20 kg, *L* = 0.25 m, θ<sub>i</sub> = 90°,
   θ<sub>f</sub> = 75° →
   E<sub>abs</sub> = 0.20 × 9.81 × 0.25 × (cos 75° − cos 90°)
   = 0.4905 × (0.259 − 0) ≈ **0.13 J**.
2. **Impact strength:** divide by the ligament area from Step 3,
   *a*<sub>imp</sub> = E<sub>abs</sub> / *A*. With *A* in m²
   (1 mm² = 10⁻⁶ m²) the units are J/m²; divide by 1000 for kJ/m².
   *Continuing the example:* *A* = 10 mm × 5 mm = 50 mm² = 5.0 × 10⁻⁵ m²
   → *a*<sub>imp</sub> ≈ 0.13 / 5.0 × 10⁻⁵ ≈ 2.6 × 10³ J/m² ≈ **2.6 kJ/m²**.

   > **This is a rig-specific ranking number, not a material property.** The
   > energy you divided by the ligament area is everything the swing lost:
   > work done fracturing the specimen, plus work spent bending and smearing
   > it, plus what went into the clamp and the frame. Dividing that total by
   > an area does not isolate anything transferable, and it looks more like a
   > strength than it is. Use it to rank your own three conditions on your own
   > rig, which is what the competition asks, and nothing further.
3. For each condition, report the **median and range** of the three
   replicates. Medians resist the one weird trial better than means do.

   **Rule for trials with no complete fracture.** These are *censored*: you
   know the value is above something but not what it is, so they cannot be
   dropped and they cannot be treated as numbers. With three replicates,
   ordered smallest to largest, the median is the middle one, and:

   | Censored trials in the condition | What you can report |
   |---|---|
   | 0 | The median is the middle value. Report it |
   | 1, and it is the largest | The median is still the middle **measured** value. Report it, and note that one trial was censored above |
   | 1, and its lower bound is below the largest measured value | The median is **bounded**: report it as "at least *x*", where *x* is the smaller of the two measured values |
   | 2 or 3 | The median is **not identifiable**. Report "> *x*", where *x* is the largest lower bound you have, and say so in words |

   Do not compute a range across a censored set either. Report the range of
   the trials that fractured and say how many did not.

| Condition | E<sub>abs</sub> trials (J) | Trials censored (of 3) | Median E<sub>abs</sub> (J, or bound) | Median *a*<sub>imp</sub> (kJ/m²) | Range of fractured trials (kJ/m²) |
|---|---|---:|---:|---:|---:|
| Cold | / / | | | | |
| Room | / / | | | | |
| Warm | / / | | | | |
| Extra type | / / | | | | |

## A-2. Pool the class data (5 min)

One reporter per team writes your **median *a*<sub>imp</sub> per
condition** on the board table. As a class:

- **A-2a.** Do the team medians agree on the *ranking* (cold vs. room vs.
  warm) even where the *magnitudes* disagree? Why would magnitudes differ
  between rigs when the ranking does not? *(Rig constants, notch
  execution, arm-mass systematic error from Step 2. All shift the scale
  of one rig's numbers without reordering its conditions.)*
- **A-2b.** Is between-team scatter larger or smaller than your own
  three-replicate scatter? What does that tell you about which
  uncertainties dominate, specimen-to-specimen or rig-to-rig?
- **A-2c.** Where did the "arrested" trials cluster? What does a
  censored ("greater-than") data point do to a median vs. a mean?

## A-3. Judge the competition (2 min)

The instructor awards the win for the **best prediction with the best
uncertainty-supported explanation**. A team whose Step-1 ranking matched their
data *and* who can say which quantity most limits their confidence beats a
team with merely the largest number.

To make that a real judgement rather than a vibe, the winning team has to name
its largest uncertainty from this list and say roughly how big it is:

- **release angle** θ<sub>i</sub>, read off a printed scale by eye;
- **follow-through angle** θ<sub>f</sub>, read off a moving arm, which is
  usually the worst one;
- **arm mass and effective length**, both of which enter E<sub>abs</sub>
  linearly and are rig constants your team measured once;
- **ligament area**, from a hand-scored groove in chocolate;
- **specimen temperature** at the moment of impact, which is not the fridge
  temperature and is drifting the whole time;
- **the friction correction**, and how large it was relative to your results;
- **specimen-to-specimen variation**, which is the only one the range of three
  replicates actually measures.

That last point is the reason a bare range is not enough: three replicates
capture specimen scatter and nothing else on the list.

## Exit question (individual, typed under today's heading in [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) and committed before you leave)

> In one or two sentences: your team measured an impact strength of a few
> kJ/m² for chocolate. **Why can this number not be reported as the
> fracture toughness K<sub>IC</sub> of chocolate?** Name at least one
> requirement of a valid K<sub>IC</sub> measurement that this test lacks.

*(Expected: K<sub>IC</sub> is a geometry-independent fracture-mechanics
property, units MPa·√m, requiring a sharp pre-crack, standardized specimen
geometry, and validity checks; the jig measures absorbed energy, which
depends on specimen, notch, striker, and machine, like Charpy energy, it
ranks materials on one rig but is not a transferable constant.)*

## Debrief (instructor-led)

- The chocolate brittle/soft transition is the classroom cousin of the
  **ductile-to-brittle transition** in BCC steels. The reason Liberty
  ships fractured in cold Atlantic water and why impact specs (e.g.,
  Charpy energy at a stated temperature) appear in pressure-vessel and
  pipeline codes.
- Design connection: when a load arrives suddenly, stresses and
  deflections can be roughly **double** the static values (Shigley [§4-17](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/198[data-uuid-0dd033ce83e84b1ca4af316b085881a8]!/4))
, "how much energy can it eat?" is a different design question from
  "what stress can it hold?", and the first kind is what you measured here.

## Going further

- Shigley's *Mechanical Engineering Design* (11th ed.): **[§5-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/228[data-uuid-8c6e6ebdde694346b1e098d1b962b004]!/4)**
  (introduction to fracture mechanics, what K<sub>IC</sub> actually is),
  **[§4-17](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/198[data-uuid-0dd033ce83e84b1ca4af316b085881a8]!/4)** (shock and impact).
- Lucon et al. (2020), NIST, on why Charpy absorbed energy depends on
  machine and specimen geometry.

## Cross-references

- Activity 4.2 in `hands-on-activities/hands-on-activities.md` (including
  the 10-station standardized variant this guide follows).
- Tier-1 item 6 in `hands-on-activities/hands-on-activities-bill-of-materials.md`.
- Related tutorials in this series: *Brittle vs. Ductile Failure* (failure
  theory classes) and *Photoelasticity Stress Visualization* (stress
  concentration, why the notch matters).
