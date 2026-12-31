[impact jig]:Parts.yaml#ImpactJig
[catch shield]:Parts.yaml#CatchShield
[score sheet]:Parts.yaml#ScoreSheet

# Impact testing (10 min)

Check the [catch shield]{Qty: '1 per station', Cat: tool} is in place (it
keeps fragments contained instead of scattered across the bench), then
assign roles: **releaser**, **reader** (calls θ<sub>f</sub>), **recorder**
(writes the row immediately). Rotate roles each trial so everyone runs
the rig.

Run the **cold specimens first** (they warm toward room temperature within
minutes), then room, then warm.

For each specimen:

1. With the pendulum of the [impact jig]{Qty: '1 per station', Cat: tool}
   **hanging at rest**, clamp the specimen as a vertical cantilever:
   lower half in the clamp, notch/groove **at the clamp line, facing the
   striker**, free half standing in the swing path.
2. Releaser raises the arm to the team's standard release angle
   θ<sub>i</sub> (from Step 2, typically 90°) and releases without
   pushing; a shove changes the drop energy and ruins the comparison.
3. The striker breaks the specimen at the bottom of the swing. The reader
   watches the angle scale and calls the **peak follow-through angle
   θ<sub>f</sub>** on the far side (first swing only, ignore the
   return oscillations).
4. Let the arm swing down and catch it at the bottom of its arc once it
   has slowed.
5. Recorder logs the row on the [score sheet]{Qty: '1 per team', Cat: tool}
   and notes the **fracture appearance**: clean, flat and glassy
   (brittle-like) against smeared, hinged or partly attached (soft and
   ductile-like).

   **Record the terminal event as one of three outcomes**, because they mean
   different things and only one of them is a lower bound on the energy:

   | Outcome | What to write | What it means |
   |---|---|---|
   | The specimen separated completely | `complete fracture` | θ<sub>f</sub> is valid; compute E<sub>abs</sub> from it |
   | The arm stopped or rebounded at the specimen without breaking it | `arrested` | The specimen absorbed **at least** the arm's whole incoming energy: a genuine lower bound, E<sub>abs</sub> > *m g L*(1 − cos θ<sub>i</sub>) |
   | The arm pushed through, bending the bar but not separating it | `passed, no fracture` | **Not** a lower bound on rig capacity. The arm did some finite work bending the bar and carried on. θ<sub>f</sub> still measures the energy the specimen took, but the specimen never failed, so the number is not a fracture energy |

   The distinction that matters is the last one. A bar that bends and lets the
   arm through has not "exceeded the rig", it has absorbed some energy without
   fracturing, and calling that "E<sub>abs</sub> greater than rig capacity"
   overstates it. Only an **arrested** arm licenses that claim.
6. Clear fragments from the base (they interfere with the next swing),
   reload, repeat: **3 replicates per condition minimum.**

## Record: trial log

| Trial | Specimen | Condition | θ<sub>i</sub> (°) | θ<sub>f</sub> (°) | Fracture appearance | Outcome (complete fracture / arrested / passed, no fracture) |
|---|---|---|---:|---:|---|---|
| 1 | C-1 | Cold | | | | |
| 2 | C-2 | Cold | | | | |
| 3 | C-3 | Cold | | | | |
| 4 | R-1 | Room | | | | |
| 5 | R-2 | Room | | | | |
| 6 | R-3 | Room | | | | |
| 7 | W-1 | Warm | | | | |
| 8 | W-2 | Warm | | | | |
| 9 | W-3 | Warm | | | | |
| 10+ | X-… | Extra type | | | | |

> **What this shows:** the follow-through angle *is* the measurement, the
> pendulum arrives at the specimen with kinetic energy
> *m g L* (1 − cos θ<sub>i</sub>) and leaves with
> *m g L* (1 − cos θ<sub>f</sub>); the specimen kept the difference. Watch
> the qualitative correlation forming in your own table as you test: cold
> bars should snap cleanly and let the arm sail on (small angle loss =
> little energy absorbed), warm bars should slow the arm visibly (large
> angle loss) or refuse to break, the brittle/soft transition made
> audible and visible, three replicates deep so that scatter is data, not
> an accident.
