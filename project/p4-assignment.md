# Project P4a and P4: Showcase video and final analysis package

**One person submits P4a and P4 for the whole team**, so [join your team](https://byu.instructure.com/courses/36965/groups) before you submit. **Late work is not accepted** on P4a or P4 unless the instructor approves it before the deadline.

**How the points are given.** Each rubric row is split into items, with each item's points in parentheses. An item earns all its points when everything it asks for is there and correct, half when part of it is missing or wrong, and nothing otherwise. An error or omission costs points once, on the first item that asks for it. Work carried over unchanged from P3 is not graded again, except by the tolerance item. Nothing outside these items is graded.

## P4a: Showcase video (due Wed Dec 9 at 11:59 pm, 10 points)

**What to submit (required):** a link to your 3 to 5 minute video, in the Website URL box on the [P4a assignment](https://byu.instructure.com/courses/36965/assignments/1440427). On YouTube, make it unlisted and answer "No, it's not made for kids"; on Box, OneDrive or Google Drive, share it so that anyone with the link can view and download it.

| Element | Pts |
|---|---:|
| Product story | 3 |
| Teardown highlights | 2 |
| Analysis result | 4 |
| Watchable | 1 |

### What earns the P4a points

- **Product story:** the video runs between 3:00 and 5:00 (1, all or nothing); what the product is, what it does and what it cost (1); what is inside, naming the machine elements you found (1).
- **Teardown highlights:** clips from your P2 teardown video showing the product coming apart (2).
- **Analysis result:** the component you analyzed, its load case, and why you chose it (1); the headline number (a factor of safety or a life), the failure mode it is for, and whether it comes from the hand calculation, the finite element analysis (FEA), or both (2); what the number means for the product, and what you would change (1).
- **Watchable:** narration you can hear on a phone speaker, and figures and numbers you can read at phone size (1).

## P4: Final analysis package (due Fri Dec 11 at 11:59 pm, 31 points)

**What to upload** to the [P4 assignment](https://byu.instructure.com/courses/36965/assignments/1440428):

1. **The report (required):** one PDF of [`project/p4-report.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/project/p4-report.md) from your team repository, filled in.
2. **The model (required):** the final FEA model as an Ansys Workbench archive (`.wbpz`, from File, then Archive), or the native model file from other software.
3. **The meeting recording**, required if the meeting was recorded: an audio or video file or, if it is too large to upload, a link in the report that anyone with the link can play.

| Element | Pts |
|---|---:|
| FEA model | 2 |
| Mesh convergence | 5 |
| FEA versus hand calculation | 8 |
| Engineering decision | 5 |
| Report quality | 3 |
| Meeting with a professor or another professional | 3 |
| AI Use Statement | 3 |
| Individual contribution statements | 2 |

### FEA model (2 points)

- **Settings and inputs (1):** a table of the analysis type, the element type and order, the units, the material ($E$, $\nu$ and the strength you compare against, each with its source) and any contact (its formulation, whether it is bonded, and the joint it represents); a table of the loads and supports, each with its magnitude, where it acts and what it represents on the real part; a figure of the model showing them; and the uploaded model, matching the report, on your finest mesh.
- **What changed since P3 (1):** for each of geometry, material, boundary conditions, loads and mesh, what changed and why, or why the P3 choice held up.

### Mesh convergence (5 points)

A **singular feature** is a sharp inside corner, a load or support applied to a point or an edge, the edge of a fixed face, or the sharp end of a contact: the stress there keeps rising as the mesh is refined.

- **The quantity of interest (1):** the one you named in P3, or a new one with the reason for the change, marked on a figure. A stress or displacement must be at least one wall thickness from any singular feature; a reaction must not be statically determinate.
- **At least three meshes (2),** each a systematic refinement of the one before (the element size halved, over the whole part for a displacement or reaction, or the number of elements through the thickness doubled), with the element size, the element count and the quantity of interest tabulated for each. Two meshes earn half; one earns nothing.
- **The convergence metric $\varepsilon$ (1)** for each refinement step, as a percentage (defined below).
- **The convergence statement (1):** whether $\varepsilon$ between the last two meshes is below 5%, and if it is not, what that means for the comparison; and the peak stress at each singular feature for each mesh, or a sentence saying the model has none.

The convergence metric is the relative change in the quantity of interest between two successive meshes:

```math
\varepsilon = \frac{\left|Q_{fine} - Q_{coarse}\right|}{\left|Q_{fine}\right|} \times 100\%
```

where $Q_{fine}$ and $Q_{coarse}$ are the quantity of interest on the finer and the coarser of the two meshes.

### FEA versus hand calculation (8 points)

- **The tolerance (1):** your P3 agreement tolerance, restated with its value; the comparison is judged against it. If your P3 stated none, this item earns nothing; state one here so the rest of the row can be graded.
- **The tolerance justified (2):** each assumption the two models make differently, with an estimate in percent of how far it could move the two values apart, plus $\varepsilon$ from your convergence study, and whether together they support the P3 value (either answer can earn full points). A tolerance wider than 25% needs a reason that names the assumption behind it.
- **The comparison table (2):** the quantity with its location, units and sign; the hand value, from P3 or from a corrected or new calculation in an appendix; the FEA value on your finest mesh; the signed difference $`\Delta_\%`$ (defined below); and whether it is inside the tolerance (never if the signs differ).
- **The diagnosis (3):** the cause you think most likely explains the difference; one result in the report that tests it, such as a re-run with that one input changed, with the value it gave; and whether that result confirms or rules out the cause. A cause with no result, or a conclusion the result does not support, earns half. A diagnosis is required even when the difference is inside the tolerance.

The signed difference uses the hand value as the reference:

```math
\Delta_\% = 100 \times \frac{\left|Q_{FEA}\right| - \left|Q_{hand}\right|}{\left|Q_{hand}\right|}
```

where $Q_{FEA}$ is the quantity of interest on your finest mesh and $Q_{hand}$ is the same quantity from the hand calculation.

### Engineering decision (5 points)

- **What the FEA showed (2)** that the hand calculation could not, specific to your component, with its number, marked on a figure. A statement that is true of any FEA model earns half.
- **The final factor of safety (1):** $n$ for each failure mode your P3 hypothesis kept, including any deferred from P3 such as buckling, or a life for finite-life fatigue. Beside each, its target (a design factor $n_d$, or the cycles the product needs) with where that target comes from, and whether the value comes from the FEA or the hand calculation. No $n$ may come from a stress at a singular feature.
- **The change (2):** what you would change about the component and the recalculated $n$ after the change, or why you would leave it as it is, with the margin that supports that.

### Report quality (3 points)

- **Abstract and introduction (1):** an abstract of 150 words or fewer giving the component, the hand and FEA values, $`\Delta_\%`$, the final $n$, and what they mean; and an introduction that states the engineering decision as a question with a number in it.
- **Methods (1):** a dimensioned figure or table giving every dimension the hand calculation uses and any fillet or hole radius at the quantity of interest, and a sources table in an appendix giving every input's tier (measured, instrumented, sourced or assumed) with its citation, or its range if it is assumed. Inputs unchanged since P3 may point to the P3 sources table.
- **Figures and references (1):** figures numbered, captioned and referred to in the text, with units and the color scale on result plots; references in one consistent style, each cited in the text, and Shigley, if you cite it, by section and page. The pasted meeting brief is exempt.

### Meeting with a professor or another professional (3 points)

Your team meets a professor or another professional about your analysis (required). A meeting that breaks either rule below earns nothing on this row.

- **Who:** a professor at any university, or someone who works or has worked as an engineer or in the field your question is about; not a student (graduate students included), and not this course's instructor or teaching assistants.
- **When:** after P3 was due (Fri Nov 13) and before you submit P4, with at least one member there, and not shared with another team. For a meeting held before Wed Dec 2, a brief written afterwards and notes can stand in for the brief and the recording.

What earns the points:

- **The brief (1):** sent before the meeting, and pasted into the report with the date you sent it. It gives the product and the component, with one photograph; the governing load case, with the load's magnitude, units and source; the hand-calculation factor of safety or life for the governing failure mode; one figure from your FEA model with the quantity of interest marked and its FEA value, hand value and $`\Delta_\%`$ in the caption; and at least two questions.
- **The record (1):** the person's name and role, the date, the members who attended, and the recording. If they decline to be recorded, give each question from the brief with their answer instead.
- **The suggestions (1):** at least three (every one, if they made fewer), each naming what to change, check or add, and each marked adopted or not adopted in P4 with a one-line reason.

### AI Use Statement (3 points)

- **Coverage (1):** an appendix titled "AI Use Statement", in the format of section 2 of the [AI Use Policy](https://byu.instructure.com/courses/36965/pages/ai-use-policy), with one row for each `@claude` issue or other AI interaction whose output went into the model or any project submission, P1 to P4 and the P4a video. A team that used no AI writes one sentence saying so, which earns all 3 points.
- **What was asked (1):** each row gives the tool and its version, the prompt word for word, and the output you used. For an `@claude` issue, a link to the issue can stand in for the prompt and the output.
- **What you did with it (1):** each row says what you changed or checked and how, and why you accepted or rejected the output.

### Individual contribution statements (2 points)

- **One statement per member (1),** naming the sections, calculations or model work that member did.
- **Consistent with the record (1):** no statement claims work that your team repository's commit history or the teardown photos show someone else did, unless it says how the work was shared.
