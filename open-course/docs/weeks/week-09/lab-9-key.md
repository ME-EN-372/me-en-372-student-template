# Lab 9 Key: Analysis Studio, Project Lab 2 (Th Oct 29)

Instructor/TA answer key for `./lab-09-analysis-studio.md`.
Non-numerical project session: the deliverable is a **posted component scope** per
team (component choice, justified load case, realistic BCs, first-pass hand calc,
critique responses), feeding P3 (due Fri Nov 13).

---

## 1 · Expected outcomes & facilitation checklist

A section has succeeded when, by :45, **every team** has:

- [ ] **One component chosen** (not an assembly), logged with any dissent recorded.
- [ ] A **load magnitude with written physical justification**, a bound, a spec, or a
      measurement. Calibration for TAs on what passes:
      - PASS: "hand grip 150 N, the course's stated classroom bound for a sustained
        one-hand power grip, used as the worst case";
        "motor nameplate: 120 W, 1 500 rpm → T = P/ω ≈ 0.76 N·m, stall ×3 ≈ 2.3 N·m";
        "product weighs 4.2 kg (measured), so static handle load = 4.2 × 9.81 = 41.2 N;
        with a dynamic factor of 2 applied to that force, design load = 2 × 41.2 =
        **82.4 N**".
      - FAIL: "assume 100 N"; any bare number with no source; any load whose strength
        counterpart has no source either.
      **Write the dynamic factor as a multiplication, not an addition.** An earlier
      version of this key printed "41 N + 2× dynamic factor", which adds a force to a
      dimensionless number and is not evaluable. A dynamic factor multiplies the static
      load; if a student copies the "+" form they get 43 N instead of 82 N and the error
      is invisible because both are plausible handle loads.
      Sanity anchors for challenging estimates come from the sheet's human-effort table
      and are **stated classroom values, not published percentiles**: sustained one-hand
      power grip 150 N, one-hand wrist torque on a handle 10 N·m, body weight 700 N,
      one-finger push 10 to 50 N. Say that out loud when you use one. They are bounds for
      teaching, they vary hugely with hand size, posture, grip span, direction and
      duration, and a real specification would name the percentile it designs to. A
      measurement or a nameplate always beats them.
- [ ] **BCs that match the hardware**, TA physically asks "show me on the part." A
      snap-fit or screwed plastic boss modeled as rigid "fixed" must be flagged (pinned/
      compliant support or at minimum a stated conservatism argument).
- [ ] **3-5 critical dimensions** measured with calipers, with units, on a dimensioned
      sketch; guessed inputs ★-flagged.
- [ ] A **first-pass stress and FoS** at a feature-driven critical section, **with the
      strength's source named.** This is scope-check criterion 4 on the student sheet and it
      is not optional: a stress needs only a load and a geometry, but a factor of safety
      needs a strength, and an invented strength produces a number that looks exactly
      like a real one. The sheet's measurement hierarchy (measure it, else a named
      Shigley table or datasheet, else the stated course default with the lowest
      plausible strength in the family) is what a TA checks against.

      The number itself may be rough; the reasoning trail is what gets graded.

      **On the value of n itself, be careful what you teach.** Most well-designed
      consumer components land somewhere around 1.5 to 6, and values outside that are
      worth a question rather than a verdict:
      - **n well below 1** is not automatically an error. It is the correct answer for a
        misuse case, a stall condition, an impact, a degraded or fatigued material, or a
        genuinely under-designed part, and a student who has predicted a real failure
        should be congratulated, not corrected. Ask "what load case is this, and does the
        part actually survive it in service?" *Then*, if the answer is "normal use and
        yes it survives", suspect a unit slip: N versus kN and mm versus m show up as
        factors of 10³ and 10⁶, which is a different signature from a factor of 3.
      - **n above about 20** usually means the component fails test 3 (interesting stress
        state) or that the load case chosen is not the governing one. Steer, do not veto.
      - Never coach a student to adjust a load until n lands in a comfortable range. That
        is the one habit this session exists to prevent.
- [ ] **Critique block: ≥ 2 named reviewer findings each way** with written owner
      accept/rebut responses. "Looks good" does not count; "convinced me that X because
      Y" does.
- [ ] **Scope worksheet committed** to the team's P3 folder before the team leaves.

Scope-check rubric (all **five** required, from the lab sheet, repeated here for the
clipboard): (1) load justified in writing with its source, (2) BCs match the hardware,
(3) idealization stated (what was simplified away and why acceptable), (4) **a stress
and a first factor of safety at a feature-driven critical section, with the strength's
source named**, (5) critique block complete with written responses. Criterion 4 used to
be missing from the four-item list even though this key's checklist expected every team
to have a factor of safety by :45; the two now agree.

Failure-theory hypothesis sanity check (P-3 and worksheet). For a **metal** the
familiar mapping holds: ductile → distortion energy (von Mises) against S_y for static
and Goodman for cyclic duty; brittle cast iron → Coulomb-Mohr or maximum normal stress.

**For polymers, do not apply that mapping categorically.** Most of what students find in
a \$15 consumer product is an injection-moulded thermoplastic, often glass- or
mineral-filled, and those materials are frequently anisotropic (the fill aligns with the
flow), rate-sensitive, temperature-sensitive, notch-sensitive, and prone to creep under
sustained load. Which of those matters depends on the part and the duty cycle, and none
of it is settled by asking whether the plastic feels "tough" or "filled". So:

- Treat a metal-style yield criterion applied to a polymer as a **screening estimate**,
  and require the team to say so in one sentence.
- Require the duty cycle to be stated. A part under sustained load wants a creep
  argument, not a yield check.
- If the part is filled and the load is not aligned with an obvious flow direction, that
  uncertainty belongs in the writeup, not hidden in a factor of safety.
- "Best guess plus evidence" is enough to *pick a screening calculation*. It is not
  enough to *certify* a criterion, and the difference is worth a sentence when you stop at the table.

If the hypothesis and the planned calculation do not match (a "fatigue" hypothesis with
no Kf and no duty-cycle statement, or a yield check on a part that is obviously
creeping), that is a conditional-fix item.

---

## 2 · Setup gotchas & common failure modes

| Symptom | Cause | TA response |
|---|---|---|
| Team debating the "coolest" part (gear tooth, motor armature) at :10 | Test 1 ignored | Ask "what load does it see, and how do you *know*?", do not pick for them |
| "Assume 100 N" on the worksheet | No physical justification | Say it fails criterion 1 and offer the bounding-argument menu above |
| "Fixed" support on a snap-fit/screwed boss | Fantasy BC | "Show me on the hardware"; require support type + why realistic |
| Team analyzing the whole product / two load cases | Scope creep | One component, one load case, the posted scope is a contract |
| Mutual-compliment critique, no findings | Critique theater | Require 2 named findings per reviewer before the worksheet goes up |
| Team deep in CAD at :25, no worksheet | Sequencing | Worksheet first, CAD once the scope is posted |
| Teams idle once the scope is up | Nothing named for :35 to :45 | The CAD start in step 9 is that work; say so out loud. TAs sweep tables at :30 to catch the load-case arguments early |
| FoS wildly off (10⁻³ or 10⁶) | Unit slip (N/kN, mm/m, MPa/Pa) | Have them re-carry units once on the worksheet |
| Nominations coordinated (3 identical nominations, identical wording) | Defeats the individual element | Note it; the A-1 reconciliation still works, but remind teams the point is independent nomination |

Logistics gotchas: pairings must be posted *before* :25 or the critique dissolves; call
the swap at 30:00 sharp; the exit question is on the Canvas submission, so nothing is collected.; caliper checkout list or calipers walk away.

---

## 3 · Grading guide (10 pts: matches the lab sheet's own point table)

| Row | Criterion | Pts |
|---|---|---:|
| 1 | Nomination P-1-P-3 with the FBD sketch, committed before the huddle | 3 |
| 2 | Scope worksheet complete: ★-flags, dimensions with units, hypothesis + first FoS | 2 |
| 3 | Critique given: ≥ 2 substantive named findings on the partner team's sheet | 2 |
| 4 | Scope worksheet posted to the P3 folder with all five criteria answered | 2 |
| 5 | Exit question answered on Canvas (completion) | 1 |

Canvas submission = the link to `labs/lab-09/scope.md` in the team's P3
folder + completion sentence, due Mon Nov 2, 5 pm. Grade from the committed worksheet; content quality is re-graded in P3, so grade this
completion-style: the gate is the posted scope, and the stress number can be rough.

---

## 4 · Timing plan (50 min per section)

| Time | Phase | If running late |
|---|---|---|
| 0-12 | Scope huddle: 60-s pitches, vote, worksheet + caliper measurements | Cap pitches at 45 s; measurements can finish during hand-calc time |
| 12-25 | First-pass hand calc (critical section, stress, FoS, ★-flags) | Accept stress-only (defer FoS to homework-time), but the load justification must be in the worksheet |
| 25-35 | Pair critique: **4 min each way, swap at 29:00 sharp, 2 min written responses** | 4 + 4 + 2 = 10 and fits the block exactly. Do NOT cut it, it is what makes the posted scopes worth reading |
| 35-45 | Scope posting + CAD start (2 TAs + instructor circulating) | No queue to run. Read the committed worksheets during the week and reply in the team repository if a scope has to move |
| 45-50 | Class scope-table reveal + individual exit question on Canvas | Reveal shrinks to 1 min; the exit question is never skipped |

Cut order when behind: (1) class-reveal discussion depth, (2) FoS computation (stress +
justification suffice in this session), (3) critique to 3 min each way. Never cut: the nomination commits, the
critique itself, the posting gate, the exit question. The hard invariant: **no team leaves
without a committed scope worksheet**; a team without one gets an
instructor follow-up before Monday.
