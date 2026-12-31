# Project rubric

Every point in the project, in one place. What each deliverable is for is in
the [project brief](index.md); what to hand in is on each deliverable's page.
The team deliverables total 100 points, and the oral defense is scored out of
100 on its own; the [syllabus](../course/syllabus.md#assessment) gives each its
share of the course grade.

**How points are given.** Each row is split into items, with each item's points
in parentheses. An item earns all its points when everything it asks for is
there and correct, half when part of it is missing or wrong, and nothing
otherwise. An error costs points once, on the first item that asks for it, and
work carried forward unchanged from an earlier deliverable is not graded again.
Nothing outside these items is graded.

| Deliverable | Points |
|---|---:|
| P1, product selection | 10 |
| P2, teardown package | 20 |
| P3, analysis plan | 29 |
| P4a, showcase video | 10 |
| P4, final analysis package | 31 |
| **Team total** | **100** |
| Oral defense, individual | 100, scored on its own |

## P1, product selection (10 points)

| Row | Items |
|---|---|
| Criteria sheet (4) | Three machine elements named, from three different families (2); the hand tools that open it (1); a receipt photograph showing \$15 or less before tax (1) |
| Why this product (3) | The evidence that each of the four criteria is met (2); the elements you expect to find inside, named (1). No comparison with products you put back is needed |
| The component you expect to analyze (2) | The component (1); a first-guess load path through it: where the load enters, what carries it, where it reacts out (1) |
| Risk (1) | What could make this a bad choice, and the fallback product (1) |

## P2, teardown package (20 points)

| Row | Items |
|---|---|
| Machine-element inventory (6) | Every recognizable element named by type, such as "spur pinion, 11 teeth" rather than "gear" (2); each measured, with its tier (2); each photographed and tagged, and the fasteners bagged by subsystem and photographed (2) |
| Teardown video (4) | The video, with a link that opens for someone outside the team (2); each subsystem photographed before it is opened, on camera (2) |
| Load-path free-body diagrams (6) | One diagram per operating state, such as idle, normal use, and jam or overload (2); on each, where the load enters, what carries it, and where it reacts out (2); the system boundary stated (2) |
| Photographs (2) | Organized by subsystem (1); captioned (1) |
| Safety record (2) | The de-energizing steps shown in photographs: battery pack out and stored, springs identified before release, eye protection worn (2) |

## P3, analysis plan (29 points)

| Row | Items |
|---|---|
| Idealization (5) | Three load cases (normal operation, worst credible service, overload), each with its magnitude, direction, point of application and source, and the governing case named with the reason (2); the idealized geometry and supports, sketched with dimensions (2); every simplification stated (1) |
| Failure-mode hypothesis (4) | Static yielding or fracture, with the criterion that fits the material and why (2); a second mode the component can reach, such as fatigue, buckling, joint separation, contact or deflection, either checked with its criterion or ruled out with a reason specific to this component (2) |
| Hand calculations at the critical section (8) | In the structured format throughout: reactions and internal loads, with the section located by a dimension (1); section properties from measured geometry (1); each nominal stress, in symbols before numbers (1); the stress concentration factor with its source, or the reason it is taken as 1 (1); the combined stress and the criterion it goes into, with every Marin factor shown for a fatigue check (2); each factor of safety and, separately, the target design factor with its source (1); a sources table giving every input's tier (1) |
| Checks (5) | The static factor of safety against yielding or fracture, beside its target (3); the second mode's check against its own criterion, or the ruling-out argument carried through (2) |
| Sanity, units and sensitivity (3) | Units carried through every substitution, and a reason the answer is plausible (1); the two inputs with the largest effect varied over their stated ranges, with the factor of safety at each end (2) |
| Preliminary FEA model (4) | Geometry as modeled, material and its source, loads, supports, and element type with element count (2); the quantity of interest, away from any singular feature, with its first-pass value and a screenshot (1); the agreement tolerance, stated with its reason before the comparison (1) |

## P4a, showcase video (10 points)

| Row | Items |
|---|---|
| Product story (3) | The video runs between 3:00 and 5:00 (1, all or nothing); what the product is, what it does and what it cost (1); what is inside, naming the machine elements (1) |
| Teardown highlights (2) | Clips from the P2 teardown video showing the product coming apart (2) |
| Analysis result (4) | The component, its load case, and why it was chosen (1); the headline number (a factor of safety or a life), its failure mode, and whether it comes from the hand calculation, the FEA, or both (2); what the number means for the product, and what you would change (1) |
| Watchable (1) | Narration audible on a phone speaker, and figures and numbers readable at phone size (1) |

## P4, final analysis package (31 points)

| Row | Items |
|---|---|
| FEA model (2) | A table of analysis type, element type and order, units, material ($E$, $\nu$ and the strength compared against, each with its source) and any contact; a table of loads and supports with what each represents on the real part; a figure of them; and the uploaded model, matching the report, on the finest mesh (1); what changed since P3 in geometry, material, supports, loads and mesh, and why, or why the P3 choice held (1) |
| Mesh convergence (5) | The quantity of interest, marked on a figure: a stress or displacement at least one wall thickness from any singular feature, or a reaction that is not statically determinate (1); at least three meshes, each a systematic refinement of the one before, with element size, element count and the quantity tabulated; two meshes earn half (2); the convergence metric $\varepsilon$ for each step (1); whether $\varepsilon$ between the last two meshes is below 5 percent and what it means if not, and the peak at each singular feature for each mesh, or a sentence saying there is none (1) |
| FEA against the hand calculation (8) | The P3 tolerance restated; if P3 stated none, this item earns nothing, and a tolerance stated here lets the rest be graded (1); the tolerance justified: each assumption the two models make differently, with an estimate in percent of how far it could move them apart, plus $\varepsilon$, and whether together they support it (2); the comparison table: quantity with location, units and sign, hand value, FEA value on the finest mesh, signed $\Delta_\%$, and inside the tolerance or not (never if the signs differ) (2); the diagnosis: the most likely cause of the difference, one result in the report that tests it, and whether that result confirms or rules out the cause, required even inside the tolerance; a cause with no result earns half (3) |
| Engineering decision (5) | What the FEA showed that the hand calculation could not, specific to this component, with its number on a figure; a statement true of any FEA model earns half (2); the final factor of safety (or life) for each failure mode P3 kept, beside its target and its source, and none taken at a singular feature (1); what you would change and the recalculated factor of safety, or why you would leave it, with the margin that supports that (2) |
| Report quality (3) | An abstract of 150 words or fewer with the component, the hand and FEA values, $\Delta_\%$ and the final factor of safety, and an introduction stating the engineering decision as a question with a number in it (1); a dimensioned figure or table with every dimension the hand calculation uses, and a sources table giving every input's tier (1); figures numbered, captioned and cited, result plots with units and color scale, and references in one style, Shigley by section and page (1) |
| Meeting with a professional (3) | The brief, sent before the meeting and pasted in with the date sent (1); the record: who, their role, the date, who attended, and the recording, or each question with its answer if they declined to be recorded (1); at least three suggestions (every one, if fewer were made), each marked adopted or not with a one-line reason (1). A meeting that breaks the rules on the [P4 page](p4-report-and-video.md#the-meeting-with-a-professional) earns nothing on this row |
| AI Use Statement (3) | An appendix with one row for each AI interaction whose output went into the model or any project submission, P1 to P4 (1); each row gives the tool and version, the prompt word for word and the output used (1); each row says what you changed or checked and how, and why you accepted or rejected the output (1). If no AI tool was used, one sentence saying so earns all 3 points |
| Contribution statements (2) | One per member, naming the sections, calculations or model work that member did (1); consistent with the team repository's history and the teardown photographs, or saying how shared work was split (1) |

The two quantities P4 uses, each in percent:

$$
\varepsilon = \frac{\left|Q_{\text{fine}} - Q_{\text{coarse}}\right|}{\left|Q_{\text{fine}}\right|} \times 100
$$

$$
\Delta_\% = \frac{\left|Q_{\text{FEA}}\right| - \left|Q_{\text{hand}}\right|}{\left|Q_{\text{hand}}\right|} \times 100
$$

where $Q_{\text{fine}}$ and $Q_{\text{coarse}}$ are the quantity of interest on
the finer and the coarser of two successive meshes, $Q_{\text{FEA}}$ is the
quantity on the finest mesh, and $Q_{\text{hand}}$ is the same quantity from the
hand calculation. A positive $\Delta_\%$ means the FEA magnitude is larger.

## Oral defense (100 points, individual)

The format, the five questions and the six scored rows, with the points at each
level, are on the [oral defense page](oral-defense-rubric.md), which is the one
home for the defense.
