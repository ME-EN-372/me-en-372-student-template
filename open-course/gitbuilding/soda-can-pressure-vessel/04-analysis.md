# Analysis & wrap-up (10 min calculation + 5 min discussion)

Work with the **magnitudes** of your strain changes from the previous page
(ε<sub>h</sub> = |Δε<sub>h</sub>|, ε<sub>a</sub> = |Δε<sub>a</sub>|), your
measured *r* and *t*, and aluminum properties *E* = 10 × 10⁶ psi, ν = 0.33.
Remember the gauges report **microstrain**: 500 με = 500 × 10⁻⁶ in/in.

**A-1. Recover the stresses.** Invert plane-stress Hooke's law:

> σ<sub>h</sub> = *E* (ε<sub>h</sub> + ν ε<sub>a</sub>) / (1 − ν²)  
> σ<sub>a</sub> = *E* (ε<sub>a</sub> + ν ε<sub>h</sub>) / (1 − ν²)

| Quantity | Value |
|---|---:|
| σ<sub>h</sub> (psi) | |
| σ<sub>a</sub> (psi) | |
| Measured stress ratio σ<sub>h</sub> / σ<sub>a</sub> | |
| Theoretical ratio | 2.00 |
| % error | |

Landing within ~15 % of 2:1 is a good result for a hand-bonded gauge on a
printed can wall.

**A-2. Back-calculate the pressure** two independent ways and compare:

> from hoop stress:  *p* = σ<sub>h</sub> *t* / *r*  
> from hoop strain directly (assumes the 2:1 ratio):  *p* = *E t* ε<sub>h</sub> / [*r* (1 − ν/2)]

| Method | *p* (psig) |
|---|---:|
| From σ<sub>h</sub> (A-1) | |
| From ε<sub>h</sub> directly | |
| Your committed P-3 prediction | |

Typical carbonation pressure at room temperature is ~30-45 psig. How close
was your prediction? Which of the two calculated values do you trust more,
and why?

**A-3. Error audit.** Your ratio will not be exactly 2.000. Rank these
candidate error sources from most to least important for *your* setup, with
one sentence each: (a) gauge misalignment; (b) wall thickness varying around
the can (and your *t* coupon coming from a different spot than the gauge);
(c) the can's wall carrying some bending near the domes; (d) temperature
change from your hands or from the soda outgassing; (e) the lacquer/ink layer
under the gauge.

**A-4. Design connection, why cans are this thin.** Using your σ<sub>h</sub>
and the yield strength of the hardened can-body alloy
(*S*<sub>y</sub> ≈ 40 000 psi for 3004-H19), compute the static factor of
safety *n* = *S*<sub>y</sub> / σ<sub>h</sub> at nominal carbonation pressure.

**A-4b. What heat does, and what you cannot calculate.** Cans carry a
printed warning about heat. Answer the question you *can* answer: **if the
pressure doubled, what would happen to σ<sub>h</sub> and to *n*?** (Stress
doubles; *n* halves.)

Do **not** try to compute the pressure at 120 °F from anything on this
page. A sealed carbonated drink is a gas and liquid in equilibrium, so its
pressure depends on the dissolved CO₂ content, the headspace volume, the
initial temperature, and the solubility curve of that particular
formulation, none of which you have. Ideal-gas scaling on the headspace
alone gives only 322/294 = 1.10, which is wrong for a different reason: it
ignores the CO₂ coming out of solution. Naming what is missing is the
answer here.

**A-5. Conceptual transfer.** A propane tank, a fire extinguisher, and a
submarine hull are all cylindrical vessels. For each, state whether the
governing stress is hoop tension or (for the submarine) hoop *compression*,
and name the extra failure mode the submarine must check that the propane
tank need not (hint: buckling).

## Debrief (instructor-led, last 5 min)

- Class poll: whose measured ratio came closest to 2.0? What was the class
  spread on back-calculated pressure?
- The trap, named out loud: strain ratio ≈ 4.9 vs. stress ratio = 2.0, who
  predicted the wrong one in P-4, and what would have happened in a design
  calculation?
- Crush finale: stand on an *open* (unpressurized) can vs. recall how stiff
  the sealed can felt. Internal pressure is a structural element. The can is
  a tension-stabilized structure, not a rigid one.
- Real failures: boiler explosions drove the ASME Boiler & Pressure Vessel
  Code; every certified vessel you will design is analyzed with exactly the
  equations you just verified for 56 cents.

## Deliverables

- **Per team:** one sheet with the strain table, A-1 through A-5, and the
  measured wall coupon taped to it (edges covered with tape).
- **Per student:** the P-3 prediction, committed to [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) before the release.
- **Due:** end of class.

## Going further

- **Primary text:** Shigley's *Mechanical Engineering Design* (11th ed.), 
  [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) (pressurized cylinders: thin- and thick-walled), [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4) (press and
  shrink fits. The thick-wall equations reappear in the Press Fit demo),
  [§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4) (distortion energy for the biaxial state you measured).
- **Cheap qualitative encore:** inflate a balloon with a marker grid. The
  circumferential grid lines spread faster than the axial ones, the same 2:1
  anisotropy with zero instrumentation.
- **Instrumented upgrade path:** the BYU Prototyping Lab can SLA-print clear
  vessel models with varied wall thickness and end caps, and laser-cut a
  gauge-alignment jig for repeatable bonding.

## Cross-references

- Activity 5.1 in `hands-on-activities.md` (Soda Can Pressure Vessel).
- Tier-2 item 21 and Tier-3 items 22-24 in
  `hands-on-activities-bill-of-materials.md`.
- Companion tutorials on vessels, fits and joints: the Bolted Joint Clamping Force Lab and the Press
  Fit Demonstration.
