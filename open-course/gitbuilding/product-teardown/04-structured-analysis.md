[poster paper]:Parts.yaml#PosterPaper

# Structured engineering analysis (25 min)

Pick your **two starred parts** from Step 3 (one *must* be a bolted,
screwed, or pinned joint, or a part retained by one). For each, run
the full structured worksheet below. Copy the skeleton onto your
[poster paper]{Qty: 1, Cat: tool} for the best of the two; the other
can stay on scratch paper.

## The structured worksheet (one per analyzed part)

**GIVEN**: organize what you know; measure what you can:

| Item | Value / sketch |
|---|---|
| Part & function | |
| Geometry (measure with the tool-kit rule; sketch the critical cross-section with dimensions) | |
| Material (guess + justification: magnetic? color? weight? molding marks?) | |
| Load estimate (e.g., grip force ≈ 100-150 N; drill stall torque from nameplate; stapler impact ≫ static) | |
| Boundary conditions (what holds it, and does that end behave fixed or pinned?) | |

**FIND**: one specific, answerable question. Good: *"What is the
maximum bending stress at the frame's inner fiber at 150 N clamp
force, and what factor of safety does that imply?"* Bad: *"Is it
strong?"*

**ASSUMPTIONS**: write at least three, each with a one-clause
justification. Typical teardown assumptions: static loading, load
magnitude estimate, idealized geometry (straight beam vs. curved),
material properties from a handbook table, stress concentrations
ignored (or not, say which).

**SOLUTION**: in this order:

1. **Free-body diagram (FBD) first.** Isolate the part; draw every force and moment where
   parts touched it (you saw the contact faces. Use them). No
   equations before the FBD is closed.
2. **Classify the loading** at the critical section: axial, bending,
   torsion, transverse shear, contact, often two or more combined.
3. **Set up (and, if time allows, run) the stress calculation.** The
   *setup* is graded, numbers are a bonus: σ = *M c* / *I* for
   bending, τ = *T c* / *J* for torsion, σ = *F* / *A* for axial,
   τ = *F* / *A* for pin shear, combined per distortion energy where
   needed.
4. **Name the governing failure mode** and theory: ductile yielding
   (von Mises / distortion energy), brittle fracture (max normal
   stress, think die-cast zinc or glass-filled nylon), fatigue (does
   this part see thousands of cycles? staplers and brake levers do),
   buckling (any slender member in compression?), or wear/contact.

**VERIFY**: all four checks, every time:

- [ ] **Units** carry through (N·mm and MPa, or lbf·in and psi, no mixing)
- [ ] **Magnitude sanity:** stress vs. handbook yield strength, is the
      implied factor of safety between ~1.5 and ~10? Outside that range,
      hunt for the error or explain the design choice
- [ ] **Limiting case:** double the load in your head, does the answer
      move the way physics says it should?
- [ ] **Hardware check:** does the part *look* sized for your governing
      mode? (Extra material where you predict high stress; ribs along
      your bending axis?)

## Joint assessment (for the fastened part)

| Question | Your answer |
|---|---|
| Joint type: bolted / machine screw into plastic boss / pin / snap-fit / press-fit? | |
| Is the fastener loaded in **tension** (clamping) or **shear** (dowel-style)? | |
| Why *this many* fasteners in *this pattern*? (What load tries to open the joint, and where?) | |
| What provides preload retention, thread-locker residue, lock washer, nyloc, plastic thread grip? | |
| Redesign question: could one fewer fastener work? What would fail first? | |

**What this shows:** every entry above is a Shigley chapter in
miniature, FBDs (Ch. 3), combined loading and stress transformation
(Ch. 3-4), static failure theories (Ch. 5), fatigue (Ch. 6), and
threaded joints (Ch. 8), but the deliverable is the *worksheet
discipline* itself. When the givens are estimates, the Assumptions and
Verify stages are what separate an engineering analysis from a guess.
