[arbor press]:Parts.yaml#ArborPress
[spring scale]:Parts.yaml#SpringScale
[aluminum hub]:Parts.yaml#AluminumHub

# Extract, compare, and discuss (3 min press-out + 5 min discussion)

## Press it back out (instructor)

Flip the assembly on the [arbor press]{Qty: 1, Cat: tool} table, supported
on a spacer so the pin can exit, with a cup underneath to catch the pin
when it breaks free. Press the pin out through the
[spring scale]{Qty: 1, Cat: tool} the same way as before:

| Event | Scale reading (lbf) | × MA = ram force (lbf) |
|---|---:|---:|
| Extraction breakaway (peak) | | |
| Extraction steady sliding | | |
| (from previous page) Insertion steady sliding | | |

**Compare insertion vs. extraction.** Theory says the same *p* and the same
*f* act in both directions, so the forces should be similar. In practice
extraction often runs somewhat different: insertion burnishes the bore
(locally lowering interference), PVC creeps and relaxes *p* over even a few
minutes, and any bore scoring raises the effective *f*. Which effect won in
today's demo?

## Discussion: what if the interference is wrong? (whole class)

**Too large (δ ↑):**

- Hub hoop stress σ<sub>t,max</sub> = *p C* exceeds yield → the hub yields
  or (brittle hub) **splits longitudinally**. The classic cracked-hub
  failure. (Recall the soda-can lab: hoop stress governs cylinders.)
- Press force can exceed the press capacity, or the pin galls/scores on the
  way in, wrecking both parts.
- Design fix: reduce δ, lengthen the hub (more *L*, same *p*), use a
  stronger hub, or switch to a **shrink fit**, heat the hub so thermal
  expansion swallows δ and assembly force drops to ~zero (Shigley [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4)'s
  temperature-difference route).

**Too small (δ ↓):**

- *p* → 0 and the joint's transmittable force *F* = *f p* π *d L* → 0: the
  hub spins or walks off under working load. With δ at the low end of the
  tolerance stack, a "press fit" on the drawing can be a slip fit on the
  bench, exactly the metrology lesson from step 1.
- Design fix: tighten tolerances (grind/ream, select-fit), or add a backup
  torque path (key, adhesive, setscrew).

**The stiffness lever, as a calculation only.** It is tempting to repeat the press
with an [aluminum hub]{Qty: 'none (see the note)', Cat: part} at the same δ
and watch the handle force jump. Do not: at the same interference the
elastic model puts the aluminum hub past its own yield strength and asks
the press for about five times its rating, so the demonstration would be
neither valid nor safe. Work it as a calculation instead, then ask what
interference an aluminum hub *should* get, and notice that the answer is a
few ten-thousandths of an inch. That is the real lesson about stiff hubs:
they need tolerances a caliper cannot hold.

## Deliverables (exit ticket, per student)

- Your measured δ (with range), predicted *p* and *F*, the measured
  insertion/extraction forces, and one sentence on the dominant error
  source.
- One sentence: for a bearing race on a shaft, why is a press fit preferred
  over a setscrew?

## Going further

- **Primary text:** Shigley's *Mechanical Engineering Design* (11th ed.), 
  [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4) (press and shrink fits, Lamé thick-wall equations, this demo's
  math), [§7-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4) (interference fits on shafts: standard fit classes, torque
  capacity, and the stress-concentration penalty at the hub edge).
- **Torque capacity:** the same *p* gives transmittable torque
  *T* = *f p* π *d*² *L* / 2, repeat today's numbers to size a press-fit
  gear hub.
- **Prototyping Lab upgrades:** CNC-machined aluminum hub sets with
  engraved, calibrated interferences; clear PETG printed hubs to watch bore
  deformation live.

## Cross-references

- Activity 5.3 in `hands-on-activities.md` (Press Fit Demonstration).
- Tier-2 item 12 and the Activity 5.3 shopping list in
  `hands-on-activities-bill-of-materials.md`.
- Companion tutorials on vessels, fits and joints: the Soda Can Pressure Vessel lab (thin-wall
  partner to this thick-wall demo) and the Bolted Joint Clamping Force Lab
  (friction-dominated force delivery, same *f*-uncertainty lesson).
