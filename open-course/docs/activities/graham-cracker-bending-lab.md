# Lab Sheet: Graham Cracker Bending: Three-Point vs. Four-Point

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** GC-01 &nbsp;|&nbsp; **Version:** 1.1 (2026-07)
**What this lab certifies:** you can draw the free body and the shear-moment diagrams of a real part.
**Shigley sections:** [§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 94 (shear and moment diagrams); [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114 (bending stress)
**Duration:** 50 min &nbsp;|&nbsp; **Group size:** 3 students &nbsp;|&nbsp; **Per-group materials cost:** ≈ \$0.40 (3 crackers + 4 pencils)

> *Inspired by Beth Hess's classroom suggestion (BYU ME EN 372 review, 2026).*

---

## 1 · Learning Objectives

By the end of this 50-minute session you should be able to:

1. Draw a correct free-body diagram (FBD) for both three-point and four-point bend tests on a simply supported beam.
2. Sketch the shear-force ($V$) and bending-moment ($M$) diagrams for each loading and identify the location and magnitude of $M_{\max}$.
3. Predict, **before testing**, whether a graham-cracker specimen will tend to break at midspan (3-pt) or anywhere in the inner region (4-pt), and explain why in one or two sentences using your M-diagram.
4. Connect the brittle, low-toughness behavior of the cracker to stress concentration, the spread of flaws through the material, and the scatter in strength from one specimen to the next, and contrast it with how a ductile specimen would respond.

---

## 2 · Background (read **before** class)

In the **three-point bend test** a simply supported beam of span $l$ carries a single concentrated force $F$ at midspan. The maximum bending moment, at the load point only, is

$$M_{\max} = \frac{Fl}{4} \qquad \text{(three-point bending)}$$

In the **four-point bend test** the same simply supported beam carries two equal forces $F/2$ placed symmetrically about midspan, each a distance $a$ from its support. The moment between the two inner loads is **constant**:

$$M_{\max} = \frac{Fa}{2} \qquad \text{(four-point bending, uniform over the inner span)}$$

This difference is why four-point bending is the preferred test for brittle materials: every point inside the inner span sees the same bending stress, so failure occurs at the **largest defect** anywhere in that region, not just at the load contact. That makes the test sensitive to **specimen statistics**, the scatter in strength from one specimen to the next (described by the Weibull distribution), rather than to local indentation damage at a single point load.

The bending stress at the tension face is $\sigma = M_{\max}/Z$, where $Z = bh^2/6$ is the section modulus of a rectangle of width $b$ and depth $h$ ([§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114).

![Three-point bending, setup](figures/3point-bend-setup.svg)

![Four-point bending, setup](figures/4point-bend-setup.svg)

![Shear and moment diagrams for both loadings](figures/bending-shear-moment-diagrams.svg)

**Graham cracker microstructure.** A standard graham cracker is a baked, low-moisture biscuit (wheat flour, graham flour, sweeteners, leavening, fat) with a porous, heterogeneous internal structure. Crystalline sugar phases, air voids from leavening, and partially-gelatinized starch all act as **defect sites**. Under bending stress the tensile face of the cracker tends to fail abruptly with very little plastic deformation: the cracker is a classic **brittle solid**. Scoring lines (the perforations that divide a cracker into halves and quarters) introduce **stress concentrations** that bias where cracks initiate.

**Prerequisite reading:** Shigley [§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 94 (shear and moment diagrams) and [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114 (bending stress). Optional, for the last wrap-up question: [§4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/172[data-uuid-e7d2f304bc194794b78de135a435ec6a]!/4), p. 186 to [§4-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/176[data-uuid-71741d22d65c44608277f6c0eedb6c07]!/4), p. 189 (beam deflection by superposition and singularity functions).

---

## 3 · Warm-up (work these before class; nothing is handed in)

Work these before class, in your notes or in your head. Nothing is handed in and nothing is graded here: they exist so the prediction you commit in class is one you can defend. The item marked **committed** is typed into [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in your course repository before the test runs, and never revised afterwards.

**Do not** test any crackers before class.

**P-1.** Draw the free-body diagram (FBD) of a simply supported beam of span $l$ carrying a single midspan force $F$. Label the support reactions $R_A$ and $R_B$ in terms of $F$.

**P-2.** Sketch the $V$ and $M$ diagrams for the FBD in P-1. Mark the maximum bending moment with its value in terms of $F$ and $l$.

**P-3.** Repeat P-1 and P-2 for a simply supported beam of span $l$ carrying two equal forces $F/2$, each a distance $a$ from its support.

**P-4.** A graham cracker is about $h = 5$ mm thick and $b = 60$ mm wide. If you support it on pencils $l = 100$ mm apart and it breaks under a midspan force $F = 4$ N (the weight of about 400 g), what is the bending stress $\sigma = M/Z$ at the tensile face?

**P-5. Committed prediction (do not revise later):** Where do you predict a 3-pt cracker will break? Where do you predict a 4-pt cracker will break? Justify each in **one sentence** using your M-diagram from P-2 or P-3.

---

## 4 · Materials

### Per-group materials (3 students)

| Item | Qty | Notes |
|---|---:|---|
| Graham crackers (Honey Maid or generic), full-size rectangle | 3 | One per test below. |
| Round #2 pencils (or 5 mm dowels) | 4 | Two for supports, two for the upper loading bar in the 4-pt test. |
| Loading bar (12-in metal ruler, alternate cracker, or stiff plastic) | 1 | Sits across the two upper pencils in the 4-pt test. |
| US quarters (each ≈ 5.67 g) **or** a digital kitchen scale | 1 set | For estimating applied load at failure. The 4 N of P-4 is about 72 quarters. |
| Plastic ruler or digital caliper | 1 | Measure span $l$ and specimen dimensions $b$, $h$. |
| Worksheet: [`scratch/graham-cracker-bending.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch) in one member's repository, with the tables from Section 6 | 1 per group | |
| Paper towel and napkin / small zip bag | 1 | Crumb cleanup. |

### Classroom notes

- Graham crackers are wheat. Anyone avoiding gluten runs the fixture with a dry spaghetti or chalk specimen instead; the method is the same, with $Z = \pi d^3/32$ for a round specimen of diameter $d$.
- The crackers used as specimens are not food; fresh ones at the door if the class gets a treat.
- Bag the fragments at the end of the activity and wipe the desk.

---

## 5 · Procedure

Work as a group of three. Rotate roles every test so each student does **predict / load / record** at least once.

### Test 1: Three-point bend

1. Place two pencils on the desk, parallel, **$l$ ≈ 100 mm apart** (measure with the ruler; record $l$ below). Orient the cracker so the long edge spans the supports and the **scoring lines run across the span** (the cracker is longer than $l$, so it overhangs both pencils).
2. Measure and record cracker dimensions: width $b$, thickness $h$, and total length.
3. **Predict** the failure location with a small pencil mark on the cracker. (Don't change your mark after testing!)
4. Place the loading bar / stack of quarters at **midspan**. If using quarters, add them one at a time onto a small flat tile or coin tray balanced on the cracker.
5. Slowly increase the load until the cracker fails. **Stop** the moment you hear a snap. If using quarters, count the number $n_q$ at failure: applied force $F \approx n_q \times 0.0556$ N. If using a kitchen scale, set the two pencils on its platform, tare, press down at midspan and record the peak reading.
6. Note the **failure location** (relative to the load point) and a brief description of the fracture surface (clean, jagged, multiple cracks, near a scoring line, etc.).

### Test 2: Four-point bend (same span L)

7. Keep the same pencil supports. Place the loading bar across **two additional pencils** resting on top of the cracker, with the two upper pencils symmetric about midspan and a distance **$a$ ≈ 25 mm** from each support (measure and record $a$).
8. **Predict** the failure location. Pay attention: the moment is constant over the entire inner span, so what does that imply about *where* you expect failure?
9. Apply load slowly through the loading bar (centered) until failure. Record $n_q$ at failure and the actual failure location.

### Test 3: Specimen statistics (Weibull preview)

10. Repeat **Test 2** with a fresh cracker, same geometry, same procedure. Record $n_q$ at failure and the failure location.
11. Compare Tests 2 and 3: did the two crackers break at the same load? At the same location?
12. (Class-level, instructor-led.) Your instructor will tabulate all 4-pt failure loads from every group on the board. Sketch the resulting histogram in the analysis section. Working alone, you can make the histogram from five or more of your own four-point breaks.

---

## 6 · Data Tables (fill in)

### Specimen geometry (single set, both tests)

| Quantity | Value | Units |
|---|---:|---|
| Span $l$ | | mm |
| Cracker width $b$ | | mm |
| Cracker thickness $h$ | | mm |
| Section modulus $Z = bh^2/6$ | | mm³ |

### Test 1: Three-point bend

| Quantity | Value | Units |
|---|---:|---|
| Predicted failure location | | (sketch) |
| Number of quarters at failure $n_q$ | |  |
| Applied force $F = 0.0556\,n_q$ | | N |
| $M_{\max} = Fl/4$ | | N·mm |
| Bending stress $\sigma = M_{\max}/Z$ | | MPa |
| **Actual** failure location | | (sketch) |
| Fracture description | | |

### Tests 2 & 3: Four-point bend, $a$ ≈ 25 mm

| | Test 2 | Test 3 | Units |
|---|---:|---:|---|
| Predicted failure location | | | (sketch) |
| $n_q$ at failure | | |  |
| $F = 0.0556\,n_q$ | | | N |
| $M_{\max} = Fa/2$ | | | N·mm |
| $\sigma = M_{\max}/Z$ | | | MPa |
| **Actual** failure location | | | (sketch) |
| Fracture description | | | |

### Class histogram of 4-pt failure stresses (sketch)

```
σ (MPa)
   |
   |
   |
   |
   +─────────────────────────  count
```

---

## 7 · Analysis

**A-1.** Compute the bending stress at failure for Test 1, Test 2, and Test 3. They should all be roughly the same order of magnitude. **Are they?** If not, what is the most likely physical reason?

**A-2.** In Test 1, did failure occur **at the load point** or near a scoring line / pre-existing defect? Use your M-diagram to explain why the load point is the most likely 3-pt failure site, then explain any deviation you observed.

**A-3.** In Tests 2 and 3, did failure occur at the inner load points, or somewhere **between** them? Use the constant-M region on your 4-pt M-diagram to argue *which result is more "informative"* about the material's defect distribution.

**A-4.** Looking at the class histogram of 4-pt failure stresses: is the scatter narrow (coefficient of variation, the standard deviation divided by the mean, below about 10 %), moderate (10 to 25 %), or wide (above 25 %)? Brittle materials typically scatter by 10 to 25 % or more. How does this compare to what you would expect from a ductile material like aluminum?

**A-5.** A graham cracker is *not* a structural material, but the test method (3-pt vs. 4-pt) is real. Industrial ceramics, concrete, and bone are routinely tested in 4-pt bending for the reasons you just observed. In **one sentence**, explain why a manufacturer of ceramic dinnerware would prefer 4-pt over 3-pt for quality-control testing.

---

## 8 · Deliverables

Each **group** commits one worksheet file, `scratch/graham-cracker-bending.md` in one member's repository, before the end of class:

- All the blanks filled and all three sketches photographed in (data tables and class histogram).
- Your P-2 and P-3 diagrams and your P-5 prediction, photographed and committed to `scratch/predictions.md` in your repository before the first cracker breaks (individual).

Each **student** individually:

- **Exit question (last 5 minutes of class, alone, no discussion; typed under the session's date heading in `scratch/predictions.md` and committed before you leave):** *In one sentence each: (1) why does a 4-pt bend test probe the material's defect population while a 3-pt test mostly probes the load point? (2) Did your measured failure location match your P-5 prediction, and if not, what physically explains the difference?*
- A short reflection (≤ 150 words) on **A-5** plus one sentence stating what surprised you most about the tests (typed under the same heading in `scratch/predictions.md`).

Due: **end of class** for the worksheet and exit question; **before next lecture** for the individual reflection.

---

## 9 · Wrap-up / Debrief Prompts (instructor-led, last 5 min)

The instructor will pick 2-3 of these for whole-class discussion:

- Show of hands: how many groups had Test 1 fail at a scoring line rather than at the exact load point? What does that imply about ideal vs. real beams?
- Predict-vs-observe: what fraction of your group's predictions were correct? Where were they wrong, and why?
- If we tested chocolate instead of graham crackers, which test (3-pt or 4-pt) would give more repeatable numbers, and why? (The [chocolate fracture tutorial](../chocolate-fracture/index.html) breaks chocolate bars.)
- How would you redesign this experiment to extract the modulus of elasticity $E$ in addition to fracture stress?
- Real-world parallel: the de Havilland Comet airliners broke up when fatigue cracks grew from the corners of openings in the fuselage, a stress concentration. How is that like a graham cracker failing at a scoring line, and how is it different?

---

