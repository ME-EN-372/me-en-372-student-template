# Reconciliation & wrap-up (10 min)

Time to grade the predictions, including your own.

1. Lay the shaft on the table next to the completed worksheet. Each team
   member compares their **signed Step-1 prediction** to the **computed
   critical section** (smallest *n* from Step 4).
2. Fill in the team tally and report it when the instructor polls the class:

| Outcome | Count |
|---|---:|
| Predicted the computed critical section exactly | |
| Predicted a geometric feature, but the wrong one | |
| Predicted the maximum-moment location (not a feature) | |
| **Surprised** (prediction ≠ computation) | |
| **Confirmed** (prediction = computation) | |

3. Discuss as a team, then write short answers:

**R-1.** Did the smallest *n* land at the **maximum-moment** section or at a
**geometric feature**? If they differ, compute the ratio of
*K*<sub>f</sub>*M*/*d*³ between the two sections to show *why* the feature won.

**R-2.** Your shaft survived service before it was salvaged. If your smallest
*n* came out near (or below) 1, list two reasons the real part lived anyway
(hint: assumed *S*<sub>ut</sub>, assumed loading, actual duty cycle,
conservative *K*<sub>f</sub>).

**R-3.** Propose **one geometry change** (not a material change) that would
raise the critical section's *n* by at least 50 %, and **prove it with the
full Eq. 7-8**, recomputing both terms rather than arguing from one factor.

Two routes that work, and one that usually does not:

- **Diameter.** In a bending-dominated section, and allowing for the way
  *k*<sub>b</sub> moves with *d*, increasing the diameter by about **15 %**
  raises *n* by roughly 50 %. This is the reliable route.
- **Fillet radius.** A larger *r* raises *r*/*d* and drops both
  *K*<sub>t</sub> and *K*<sub>ts</sub>; look up both new values and
  recompute. Whether it reaches 50 % depends on how sharp the original was.
- **Keyseat substitution, which usually falls short.** Replacing a profile
  keyseat (*K*<sub>t</sub> ≈ 2.14) with a sled-runner one (≈ 1.7 in
  Table 7-1's first-iteration values) improves the bending term by about
  23 % at *q* = 0.8, and the steady-torsion term does not improve at all
  unless you also supply the new *K*<sub>ts</sub>. Work it and see; getting
  a number below 50 % is a correct answer.

**R-4.** **Critical speed teaser** (Shigley [§7-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/290[data-uuid-e2c8c6b5c77045a9973ef71fcf1f41a2]!/4)): if the instructor runs the
drill-chuck shaft-whirl demo, note the RPM where the thin rod suddenly bows
out. What property of the shaft would you change to raise that first critical
speed?

## Deliverables

- **Per team:** one completed worksheet, geometry table, *V*/*M*/*T*
  diagrams, DE-Goodman table, R-1 to R-3.
- **Per student:** the signed Step-1 prediction.
- **Due:** end of class.

## Going further

- **Primary text:** Shigley's *Mechanical Engineering Design* (11th ed.), 
  **[§7-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/280[data-uuid-7cd9eadd8171461184ef977121ab02cf]!/4) to [§7-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4)** (shaft layout, shaft materials, shaft design for stress),
  **Eq. 7-8** (DE-Goodman), **Table 7-1** (first-iteration *K*<sub>t</sub>
  values), **Fig. A-15-8 / A-15-9** (shoulder charts), **[§6-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4) / Eq. 6-32**
  (notch sensitivity).

## Cross-references

- Activity ME.1 in `hands-on-activities.md` (Machine-Element Activities).
- Item 35 in `hands-on-activities-bill-of-materials.md` (salvaged shaft set);
  item 14 (shared calipers).
