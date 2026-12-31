[PLA filament]:Parts.yaml#PLAFilament
[printer access]:Parts.yaml#PrinterAccess

# Between sessions: Print the bracket (homework)

One team member exports and submits the print job through
[printer access]{Qty: 1, Cat: tool} at the BYU Prototyping Lab, using the
class-standard settings below. **Submit at least 3 working days before
Session 2**, the queue plus one failed print can eat a weekend.

## 1. Export

1. In SolidWorks: **File → Save As → STL**. In **Options**, set units mm,
   resolution *Fine*. Eyeball the STL preview, a faceted loading hole is
   fine; a missing feature is not.
2. Name it `<team>-bracket-v1.stl` and keep the CAD file, the Session 2
   revision edits the named dimensions, not the STL.

## 2. Class-standard print settings (write them on the worksheet)

| Setting | Value | Why it matters to your prediction |
|---|---|---|
| Material | [PLA filament]{Qty: 20 g, Cat: part} | Matches the *E* and strength you committed |
| Orientation | **Flat on the widest face** | Filament roads run along the bending direction; layer boundaries are *not* across the tension path |
| Perimeters / walls | 3 | Walls carry most of the bending stress |
| Infill | **100 %** | Your FEA modeled a solid; print a solid, anything less makes *E* and strength team-dependent |
| Layer height | 0.2 mm | Lab default. Keep it the same across the class: layer height changes the printed dimensions slightly, and it changes interlayer bonding and therefore strength. Second-order here compared with orientation and infill, but not nothing, and a team that printed at a different height has one more suspect in the step 5 diagnosis |

If the lab must deviate (different infill, ABS instead of PLA), **record
the actual settings**, they become prime suspects in the Session 2
diagnosis, not excuses discovered after the fact.

## 3, why orientation is non-negotiable

FDM parts are **anisotropic**: strength across layer boundaries (the Z
direction) is commonly only ~50-80 % of the in-plane strength, and failure
loves to run along a layer line. Printed flat, your bracket's bending
tension runs *along* the extruded roads, the strong direction, and the
closest match to the isotropic material your FEA assumed. A team that
prints upright is silently testing a different, weaker material than the
one it committed predictions for.

## 4. Pickup checklist (before test day)

- [ ] Part complete, no missing top layers, no delamination visible on
      the tab or root fillet
- [ ] No elephant-foot flare on the clamping tab (light sanding OK; note it)
- [ ] Loading hole clear, a 5 mm drill bit or the S-hook passes freely
- [ ] Slicer-reported mass recorded on the worksheet (design-rule check ≤ 20 g)

> **What this shows:** manufacturing is part of the model. The moment the
> part became G-code, three assumptions entered that no simulation
> screen showed: anisotropy (orientation), effective modulus (infill and
> bonding), and geometric error (over/under-extrusion, which is why
> Session 2 starts with calipers). "The FEA was wrong" is almost never the
> full diagnosis; "the part we tested wasn't the part we modeled" often is.
