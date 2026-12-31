# Analysis & debrief (5 min)

Each team answers these on the back of its prediction sheet and turns it in.

**A-1.** Compute your prediction error:
(*P*<sub>max</sub> − *P*<sub>pred</sub>) / *P*<sub>max</sub> × 100 %. Which
input do you trust *least* in your prediction chain, *E*, *I*, *L*, the
*F*/*P* force estimate, or the assumption *K* = 1? Justify in one sentence.

**A-2.** Did the member you predicted actually fail first? If not, explain
what the real failure tells you: a **joint failure** means your structure
never tested Euler at all; a *different* member buckling means your force
estimate (*F*/*P*) ranked the members wrong.

**A-3.** Redesign without rebuilding: change **one thing**, shorten one
member, add one strand to a bundle, add one brace. And estimate the new
collapse load. Which single change buys the most capacity per gram added?
(Hint: *P*<sub>cr</sub> ∝ *n*/*L*², so halving *L* beats doubling *n*.)

**A-4.** Your glued joints are neither ideal pins (*K* = 1.0) nor ideal
fixed ends (*K* = 0.5). If the true effective *K* were 0.8, by what factor
would the true member *P*<sub>cr</sub> exceed your *K* = 1 prediction?
(Answer: 1/0.8² ≈ 1.56×.) Is this consistent with the direction of your
error in A-1?

**A-5.** **Conceptual connection.** Point to one member of a real structure
you have seen this week (bridge, crane, scaffold, bike frame) that plays the
same role as your critical member, and name the design feature that protects
it from buckling.

## Debrief (instructor-led)

- Sort the board's data table by score: what do the top trusses share?
  (Almost always: short, bundled compression members and light single-strand
  tension chords.)
- Poll the failure-mode column: what fraction of failures were actual member
  buckling (**MB**)? Connect joint failures to the real-world discipline of
  connection design.
- Close the loop to theory: today's winner was decided by
  π² *E I* / (*K L*)² applied member by member. The same check Shigley
  [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4) formalizes, plus the Johnson formula for members too stocky
  for Euler (not an issue for pasta, always Euler-slender).

## Deliverables

- **Per team:** prediction sheet (Step 3 table) with A-1-A-5 on the back,
  plus the labeled design sketch.
- **Due:** end of class.

## Going further

- Shigley's *Mechanical Engineering Design* (2024 Release): [§4-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4) (Euler),
  [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4) (Johnson), [§4-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4) (eccentric loading), Table 4-3 (end-condition
  constants).
- Quantitative follow-on: the sibling
  <a href="/ruler-buckling/">Ruler Column Buckling lab</a>
  measures all four Euler end conditions with a scale; the
  <a href="/pvc-pipe-buckling/">PVC Pipe Buckling demo</a>
  shows the same prediction-vs-measurement loop at whole-class scale.

## Cross-references

- Activity 6.2 in `hands-on-activities.md` (Spaghetti Truss Buckling
  Competition); evidence base: Drake (2011).
- Tier-1 items 7, 8 (spaghetti, tacky glue) plus the mini hot-glue gun and
  Elmer's stick 100-pack in `hands-on-activities-bill-of-materials.md`.
- Simpler variant (from the activity sheet): coffee stir sticks and tape,
  two-member frame, ~\$2.
- BYU Prototyping Lab enhancement: 3D-print precision gusset plates and
  joint connectors so boundary conditions are controlled and failure focuses
  on member buckling rather than the glue.
