# Lab 9: Analysis Studio (Project Lab 2)

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 9 of 14 (Th Oct 29) &nbsp;|&nbsp; **Version:** 1.0 (2026-08)
**What this lab certifies:** you can draw the free body and the shear-moment diagrams of a real part; compute the stresses in a part and its life under static and fatigue loads; choose a static failure theory and defend the safety factor it gives; work a problem with the structured method this course grades; take the analysis to a real product and write it up; and build a finite element model you can defend, and know when to trust it.
**Shigley sections:** [Ch. 3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/120[data-uuid-14a05948c766434991e806e48c21f5e5]!/4) (stress, combined loading, Kt), Ch. 5 (static failure), Ch. 6 (fatigue, incl. [§6-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/262[data-uuid-416f3b4bb7894e4e93d598368f83a8ad]!/4) combined loading), whichever apply to your component
**Duration:** 50 min (computer lab) &nbsp;|&nbsp; **Format:** teardown teams at adjacent workstations; teams pre-paired for the critique
**Deliverable:** idealization worksheet with the scope check answered, posted to your team repository → feeds **P3, component analysis plan + hand calcs (due Fri Nov 13, 5 pm)**

> *Project lab 2 of 4 for the Deseret Industries (DI) teardown project. The gate for this session: **no team leaves without a posted component scope**. The analysis your P3/P4 grade rides on. Bring your candidate components (the physical parts, from the team bin) and calipers if you have them.*

---

## 1 · Materials & Safety

### Per-team materials

| Item | Qty | Notes |
|---|---:|---|
| Candidate components (physical parts from the team bin) | 2-3 | Bring only candidates, not the whole bin |
| Digital calipers | 1 | Team-owned or checked out from the teaching assistant (TA) cart (return at :50) |
| Idealization worksheet | 1 | This handout's Section 6 tables |
| Ansys + SolidWorks workstation logins | all | Same accounts as Labs 1-8 |
| Shigley (tables A-15, 6-1/6-2) | 1 | Text or course formula packet |

### Safety

- Disassembled parts have sharp edges and residual grease, handle deliberately, keep parts on paper towels, not on keyboards.
- **No re-energizing, ever**, measuring a motor component does not mean powering it. Nameplate data only.
- Standard computer-lab rules: no food/drink at workstations; save Ansys and computer-aided design (CAD) work to your course network directory, not the local drive.

---

## 2 · Learning Objectives

By the end of this session you should be able to:

1. Select **one load-bearing component** from your teardown that is worth analyzing: it carries a definable load, its geometry can be idealized (beam, shaft, bracket, lever, column, pin), and its failure would matter.
2. **Idealize** real hardware into an analyzable model: simplified geometry, an explicit load case with a defensible magnitude, and stated boundary conditions, writing down every assumption you make.
3. Execute first-pass **hand calculations**: critical section, stress state (with Kt/Kf where a feature demands it), and a failure-mode hypothesis using the static and fatigue toolkit through combined-loading fatigue (L1-L23).
4. Give and take a structured **peer critique** of an idealization, loads and boundary conditions especially. And revise before committing.
5. Start the CAD and finite element analysis (FEA) model of the idealized (not the as-scanned) geometry, ready for the Lab 10 FEA studio.

---

## 3 · Background (read before the session)

The project analyzes **one idealized component, not the whole product**. Real consumer products hide their loads (who knows the torque a blender lid sees?) and defeat closed-form checks; a well-chosen single component. A bracket, lever, shaft, handle, or pin, admits both a hand calculation and an FEA model, and the comparison between them is the heart of P4.

A good component choice satisfies four tests:

1. **Definable load case**. You can bound the force or torque it sees from physics (measured weights, motor stall specs on the nameplate, spring rates you can measure, or a human-effort bound from the table below) rather than pure guesswork.
2. **Idealizable geometry**. It maps onto something you can hand-calc: prismatic-ish beam, stepped shaft, plate with holes, short column, pin in shear. Ribs, drafts, and fillets can be simplified *and you can say why that's acceptable*.
3. **Interesting stress state**, at least one of: combined loading, a stress concentration, a fatigue-relevant duty cycle. A component that only sees mild uniform tension will bore you for six weeks.
4. **Measurable**, calipers reach the critical dimensions.

### Human-effort figures, and how to use them

You will often need a human force, and you cannot measure the population you are designing for. So the course supplies these **stated classroom values**, not published percentiles:

| Effort | Classroom value | What it is for |
|---|---:|---|
| One-hand power grip, sustained | 150 N | An upper bound on a squeeze a product is designed to be held with |
| One-finger push on a button or lever | 10 to 50 N | Sizing a small actuating member |
| Wrist torque, one hand on a handle | 10 N·m | A bound on twisting a hand-held product |
| Body weight leaned on a component | 700 N | A misuse case (someone stands or sits on it) |

Three things to be honest about when you use them:

- **They are teaching bounds, not data.** Real grip and torque capability vary enormously with hand size, posture, grip span, direction, whether the effort is a brief maximum or sustained, and with the person. Published human-factors data give distributions and percentiles, and a real product specification would name the percentile it designs to.
- **So say where the number came from.** "Grip force 150 N, the ME EN 372 stated classroom bound for a sustained one-hand power grip" is an acceptable and auditable input. "Grip force 150 N" on its own is not, because a reader cannot tell whether you measured it, looked it up, or guessed.
- **Prefer a measurement or a nameplate when one exists.** A weighed product, a motor nameplate, a measured spring rate and a measured drop height all beat any figure in this table, because they are about *your* product.

The wrist-torque figure is the one most often misused. It is a bound on what one hand can twist a hand-held object with, at a comfortable grip, and it is not a universal limit on human torque: two hands on a long lever produce far more, and a torque wrench produces whatever it is set to.

The failure-mode hypothesis matters as much as the numbers: is the governing mode static yield (distortion energy), brittle fracture, or fatigue at a notch? By now you have the full static toolkit plus fatigue through combined-loading fatigue (L20-L23), so make the hypothesis with the theory that fits your material and duty cycle. And let it tell you *which* calculation to run.

### The inputs a first factor of safety needs

A stress is arithmetic on your load and your geometry, and you can get one from measurements alone. A **factor of safety needs a strength**, and a strength has to come from somewhere. Before the critique, your worksheet must carry each of these, in this order of preference:

| Input | 1. Measure it | 2. Take it from a named source | 3. Course default |
|---|---|---|---|
| Critical dimensions | Calipers, on a dimensioned sketch | Nameplate or a drawing | none: measure it |
| Load magnitude | Weigh, or measure a spring rate | Motor or product nameplate | The human-effort table above, cited as such |
| Material identity | Magnet, density, a file, a stamped resin code | Product literature | Stated best guess, ★-flagged |
| Yield or ultimate strength | Not measurable here | Shigley Table A-20 to A-24 for a named alloy; a resin datasheet for a named polymer | If the material is a guess, take the **lowest** plausible strength in the family and say you did |
| Fatigue properties (only if your hypothesis is fatigue) | Not measurable here | Shigley Ch. 6 estimate from S_ut, with the Marin factors you can justify | If you cannot justify a duty cycle, your hypothesis is not fatigue. Say so and do the static check |

Every entry that came from column 2 or 3 gets a **★** and a one-line source. An unsourced strength is the single commonest reason a worksheet fails the scope check, because a factor of safety computed from an invented strength looks exactly like one computed from a real one.

**Why the pair critique:** loads and boundary conditions, not algebra, are where analyses go wrong, and scope mistakes are cheapest to fix *now*, before you have built a model on them. Ten structured minutes of another team poking at your assumptions catches over-optimistic load estimates and impossible BCs while they still cost nothing.

**Prerequisite reading:** Shigley [Ch. 5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/204[data-uuid-7394f3027cab4fec84ec887bfdff6d2e]!/4) summary, [§6-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4), [§6-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/262[data-uuid-416f3b4bb7894e4e93d598368f83a8ad]!/4); your team's P2 package (element inventory, load-path free-body diagrams); L24's analysis-studio prep notes.

**Related web tutorial:** [3D-Printed FEA Validation Mini-Project](../../fea-validation-project/), free, public step-by-step version of the hand-calc-vs-FEA validation workflow this studio scopes.

---

## 4 · Your nomination (individual: committed in the first eight minutes, before the huddle)

Nothing is due before the session. Do these three **individually** in the opening minutes and commit them to `labs/lab-09/nomination-<netid>.md` in your own repository before the team huddle starts. Team scope discussion starts *from* these nominations. Do not coordinate them; three near-identical nominations tell the team something, and so do three different ones.

**P-1.** Nominate **one component** from your team's product for the project analysis. State: component name, material (best guess + evidence), and how it scores on the four tests in Section 3 (one line each).

**P-2.** **Sketch your nominated component's load case**: a free-body diagram (FBD) of the component alone, where load enters, magnitude estimate **with the physical reasoning** (not "assume 100 N"), reactions/supports, and the loading type at the likely critical section (axial / bending / torsion / shear / combined). A photograph of a whiteboard sketch, committed beside your nomination, is fine.

**P-3.** State a failure-mode hypothesis for your nominee: which failure theory or fatigue criterion governs, and the one geometric feature (fillet, hole, thread, shoulder) you'd watch. Two sentences.

---

## 5 · Procedure (50 min)

### Scope huddle: pick the component (0-12 min)

1. Open the committed nominations on the table's screens. Each member gets **60 seconds** to pitch theirs against the four tests. (A nomination nobody committed can still be pitched, but say so.)
2. Pick **one component**, majority vote if needed; log dissent in the worksheet (a recorded minority view is useful when the choice gets hard in week 12).
3. Fill in the **Scope worksheet** (Section 6): component, material + evidence, idealized geometry class, load case with magnitude *and its physical justification*, boundary conditions, failure-mode hypothesis. Measure the 3-5 critical dimensions with calipers and record them **with units, on a dimensioned sketch**.

### First-pass hand calc (12-25 min)

4. Identify the critical section (feature-driven, not just max-moment, Lab 8's keyway lesson). Compute the nominal stress state there from your load case; apply Kt (Table A-15) or Kf if the hypothesis is fatigue.
5. Compute a first factor of safety against your hypothesized mode (von Mises vs. Sy for ductile static; Goodman with von Mises alternating/midrange for fatigue; Coulomb-Mohr if brittle). **Log the numbers in the worksheet**, order-of-magnitude honesty beats false precision; flag every guessed input with a "★".

### Pair critique: 10 minutes, structured (25-35 min)

The block is 10 minutes and it holds exactly 10 minutes of work:

> 4 min critiquing their worksheet + 4 min while they critique yours + 2 min writing your responses = **10 min**

Five minutes each way plus the two-minute response step would be twelve minutes in a ten-minute block, which is how a critique quietly eats the modeling time behind it. Four minutes is enough for the three questions below if you start with loads and do not drift into redesigning their product.

6. Pair with your assigned partner team (posted on the projector). **Exchange worksheets. Four minutes each way**, critiquing in this order:
   - **Loads:** Is the magnitude justified by physics or plucked from air? Is a worse, realistic load case being ignored?
   - **BCs:** Are the supports as drawn actually how the part is held in the product? Fixed vs. pinned vs. contact, would the real constraint move the critical section?
   - **Idealization:** What geometry was simplified away, and could it matter (a rib, a fillet, a second load path)?
   - **Strengths, sources:** does every strength on their worksheet have a source, and is every ★ input actually flagged? This is the fastest finding to make and the one most often needed.
   - Reviewer writes **at least two findings** (a challenge, a question, or a "convinced me") on the owner's worksheet critique block, with their name against each.
7. Back at your own table (**2 min**, ending at :35): accept or rebut each finding **in writing** on the worksheet. "Rebutted because…" is a fine answer; silence is not.

### Post your scope: the gate (35-45 min)

8. Check your own worksheet against the five criteria. All five must be answered on the sheet before it goes up:

    1. **Load justified in writing** (a bound, a spec, or a measurement, with its source).
    2. **BCs match the hardware**, and the TA may ask you to show them on the part.
    3. **Idealization stated**: what was simplified away, and why that is acceptable.
    4. **A stress and a first factor of safety at a feature-driven critical section**, with the strength's source named. The number may be rough. Where it came from may not be.
    5. **Critique block complete**, at least two named findings received and a written accept or rebut for each.

    Then post it: commit the worksheet to your team repository in the P3 folder before you leave. *A posted scope is a scope contract: P3 is graded against this component and load case, and if it changes later, P3 says what changed and why.* The instructor reads the committed worksheets during the week and replies in your repository if a scope has to move, which is a longer look than anyone gets in a queue at :40.
9. Once your scope is posted: **start the CAD model of the idealized geometry** (not a faithful scan, model what you'll analyze). Enter your team's row in the shared class scope table (projected): component type, idealization class, load case, hypothesized failure mode.

### Class reveal + exit question (45-50 min)

10. Instructor scrolls the completed class scope table: the spread of components (how many shafts? brackets? anything in torsion? whose load case is cleverest?) and flags one strong load justification and one to emulate carefully.
11. **Individually, no discussion**, answer the exit question on the Canvas lab writeup submission.

---

## 6 · Data Tables

### Scope worksheet (one per team)

| Field | Entry |
|---|---|
| Chosen component (+ dissent, if any) | |
| Material + evidence | |
| Idealized geometry class (beam / shaft / plate / column / pin / bracket) | |
| Load case: magnitude + physical justification | |
| Boundary conditions (support type, location, and why realistic) | |
| Critical dimensions (3-5, with units; ★ = guessed) | |
| Critical section + governing feature | |
| Failure-mode hypothesis + criterion | |
| First-pass stress at critical section / first FoS | / |

### Critique block (filled by the partner team)

| Reviewer finding (≥ 2, name the reviewer) | Owner response (accept / rebut + why) |
|---|---|
| 1. | |
| 2. | |
| 3. | |

### Scope check (the team answers this, then posts the worksheet)

| All five criteria answered above (load justified, BCs match the hardware, idealization stated, stress and factor of safety with the strength sourced, critique block complete) | Posted to the P3 folder at |
|---|---|
| ☐ Yes &nbsp; ☐ Not yet: ______________ | |

---

## 7 · Analysis (finish as a team before uploading)

**A-1.** *(Reconciliation, individual.)* Compare the team's chosen scope with your own P-1 nomination. If they differ, state in two sentences which of the four tests your nominee failed. If the team chose *your* nominee, state the strongest critique finding against it and how it was answered.

**A-2.** *(Team.)* For every ★-flagged input in the worksheet, state how you will firm it up before P3 (measurement, nameplate datum, literature value, bounding argument). One line each.

**A-3.** *(Team.)* Write the P3 skeleton: idealization statement (one paragraph), load case (one paragraph), planned hand-calc sequence (bulleted), and the FEA question the model must answer in Lab 10 (one sentence, e.g., "does the fillet Kt push the root stress past Goodman?").

---

## 8 · Deliverables

**Each student:** nomination P-1-P-3 (committed before the huddle) and A-1.

- **Exit question (last 5 minutes, alone, no discussion):**

> *Your team's load-case magnitude: in one sentence, state the physical reasoning behind the number. And in a second sentence, name the assumption in that reasoning most likely to be wrong.*

**Each team:** scope worksheet with critique block and the scope check answered, A-2/A-3.

**Submission:** fill in the idealization worksheet as [`labs/lab-09/scope.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/README.md) in your team's P3 folder (the template is in the folder), then **complete the Canvas lab writeup submission with the link to it**, by Mon Nov 2, 5 pm.

---

## 9 · Wrap-up / Debrief Prompts (instructor-led, during the class reveal)

- The scope table: which load-case justification is the most *defensible*. And what makes it so (bounding physics vs. a spec vs. a measurement)?
- Who changed their scope because of the pair critique? What did the reviewers see that the owners couldn't?
- Several teams idealized away ribs or fillets. When is that conservative, and when is it dangerous?
- Every posted scope is a contract: what does industry call this step? (Analysis plan, or basis-of-analysis review. It gets recorded and circulated there, too.)

---

