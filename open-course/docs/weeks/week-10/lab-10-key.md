# Lab 10 Key: FEA Studio, Project Lab 3 (Th Nov 5)

Instructor/TA answer key for `./lab-10-fea-studio.md`.
Project studio on the teams' own teardown components.

**There is no benchmark model in this key, and that is deliberate rather than an
omission.** Every team analyses a different component, whose geometry, loads, boundary
conditions and material were fixed and posted back in Lab 9. There is therefore no
common stress, no common deflection and no expected FEA range to check anyone against,
and inventing one would tell a TA to steer teams toward a number that does not apply to
their part. What this key gives instead is what "done" looks like, the three legal trend
calls, and how to triage a singularity from a concentration. **The per-team numerical
audit trail is the team's own Lab 9 scope worksheet** (component, load case with
justification, BCs, critical dimensions, hand-calc stress and factor of safety), which is
where a TA who wants to check a team's numbers should look, and which is on the desk in
front of them all session.

The deliverable is a **committed convergence checkpoint** plus the first
FEA-vs-hand-calc reconciliation row, feeding P3 (Fri Nov 13) and P4.

---

## 1 · Expected outcomes & facilitation checklist

A section has succeeded when, by :33, **every team** has:

- [ ] A **running model of the posted idealization** (not a portrait of the part):
      material logged (E, S_y), load and BCs matching the Lab 9 scope worksheet, any
      deviation logged in the setup table and named in the commit message.
- [ ] The **sanity sweep** checked honestly: deformed shape animates plausibly, reaction
      forces balance the applied load, displacement magnitude believable. Calibration:
      a hand-loaded plastic bracket deflects **millimeters**; steel parts under design
      loads deflect **tens of microns to ~1 mm**. Nanometers or meters = unit slip
      and it will sail through convergence undetected if this sweep is skipped.
      **List the conversions separately when diagnosing; they do not share a signature.**
      1 lbf = 4.44822 N is a factor of 4.4, easily mistaken for a real modeling
      difference; 1 m = 1000 mm and 1 MPa = 10⁶ Pa are factors of 10³ and 10⁶. So a gap
      of about 4 points at a force-unit slip and a gap of 10³ or 10⁶ points at a length
      or pressure slip. Diagnose from the reaction total, the displacement, the stress
      and the applied load together, never from one of them.
- [ ] A **convergence checkpoint** with ≥ 3 runs tabulated (value + element count) and
      one of the three legal trend calls, committed:
      1. **Converging**, last change ≤ ~5%; mesh to be frozen for P4 stated.
      2. **Still moving**, plus a specific written refinement plan (e.g., "local
         sizing 0.3 mm at fillet").
      3. **Singular**, value climbing without bound at a named sharp feature, plus a
         *geometric* fix (real fillet radius from calipers, or move the probe), 
         "more mesh" is not a fix.
      Not a pass: < 3 runs, missing element counts, or "looks converged."
- [ ] The **first reconciliation row**: Lab 9 hand-calc value vs. best FEA value, using
      the sheet's definition Δ% = 100 × (Q_FEA − Q_hand)/|Q_hand|, positive meaning the
      FEA magnitude is higher, and undefined when Q_hand is zero or near zero (report the
      absolute difference instead). **Check the two sides are the same quantity before
      accepting a percentage:** a nominal beam stress, a Kt-corrected surface stress, an
      averaged nodal stress and a nodal maximum are four different quantities, and a Kt
      applied in the hand calc *and* resolved by a modeled fillet is counted twice. Then
      the %
      difference, and (if > ~25%) one front-runner cause named, not resolved. Expect
      roughly **half the room outside ±25% on the first try**, that is normal and is
      the Lab 14 story, not a failure. Common legitimate causes: BC mismatch with the
      hand calc, Kt in the hand calc but fillet defeatured in FEA (FEA reads low),
      sharp corner in FEA where the hand calc used Kt (FEA singular/high), load
      distributed vs. point, unit error.
- [ ] Pooled-table row entered (component, checkpoint quantity, converged?/singular,
      FEA-vs-hand %).

Singularity vs. concentration triage (TA version): a **real
concentration** converges to a plateau as the fillet is refined; a **singularity** at a
zero-radius corner or point constraint grows without bound run-over-run while the rest
of the field settles. The convergence table is the evidence either way.

---

## 2 · Setup gotchas & common failure modes

| Symptom | Cause | TA response |
|---|---|---|
| Team has no CAD from Lab 9 | Stalled | Fast path: rebuild the idealization as primitives in SpaceClaim/DesignModeler, a posted idealization is a ~10-min solid. Do not let them fight a broken STEP for 30 min |
| "Huge stress" at a corner, growing every refinement | Sharp-corner singularity | Geometric fix: model the real fillet (measure it, calipers are out in this session) or probe a small distance away. Repeat "more mesh won't converge a singularity" until it sticks |
| FEA vs. hand calc off by 10³ or 10⁶ but "converged" | Length or pressure unit mix (mm/m, MPa/Pa) | Ask for the sanity-sweep checkboxes before the checkpoint counts |
| FEA vs. hand calc off by about 4.4 | Force-unit mix (lbf entered as N or the reverse) | 1 lbf = 4.44822 N. This one hides in plain sight because a factor of 4 looks like a plausible modeling difference; check the reaction total against the stated applied load |
| Δ% quoted between two different quantities | Nominal versus Kt-corrected versus averaged versus peak nodal stress, or a Kt counted in both models | Make them name the quantity and the location on both sides before the row counts |
| BCs quietly different from the posted scope | Model drift | The setup log's "matches Lab 9? Y/N" boxes; a deviation needs a logged reason |
| Team meshing to 10⁶ elements while queue backs up | Gold-plating past convergence | Freeze-and-log, move on |
| Model portrait-faithful: every rib, draft, logo | Over-faithful geometry | "Your team posted an idealization, build that." Features can be added back later as a P4 experiment |
| Point load / point constraint hot-spot | Idealized load introduction | Spread over a small face or use a remote load; or accept and probe away from it, stated in the log |
| Reaction ≠ applied load | Partial BC, load on wrong face, weak springs on | Fix before anything else is believed |

Queue management: TAs sweep table-by-table from :20 (do not wait for flags), ≤ 2 min
per table; a committed "still moving + plan" is a pass. Teams not at checkpoint by
:30 get the TA anyway, an empty table is the only failing outcome.

---

## 3 · Grading guide (10 pts: one item on Canvas)

The Canvas submission (quiz 644771, due Thu Nov 5, 5:00 pm) is one graded item, a
link to the team's committed work, worth all 10 points, plus an optional ungraded
feedback box. Grade from what the link shows: a convergence checkpoint with any of
the 3 legal outcomes, the setup log with its sanity and matches-scope boxes, and a
first reconciliation row, with the hot-spot predictions beside them. Completion-oriented: "singular, with a named
fix" earns the same checkpoint points as "converged", the content matures in P3/P4.

---

## 4 · Timing plan (50 min of project work)

| Time | Phase | If running late |
|---|---|---|
| 0-18 | Model build: idealized geometry, material, loads/BCs per the posted scope, first solve + sanity sweep | Fast-path stalled teams to primitive geometry immediately |
| 18-30 | Convergence checkpoint; TAs sweep from :20, ≤ 2 min per team | Accept "still moving + plan" liberally, it is a legal outcome by design |
| 30-35 | Pooled rows + 2-min snapshot (teaser only, full debrief is Lab 14) | Snapshot shrinks to reading the % column aloud, 60 s |
| 35-50 | Project work continues: fourth runs, local sizing, geometry fixes; TAs circulate | Commit what exists before leaving |

Cut order when behind: (1) pooled snapshot commentary, (2) fourth convergence run,
(3) reconciliation-cause discussion (log the front-runner, move on). Never cut: the
sanity sweep or the committed checkpoint.
