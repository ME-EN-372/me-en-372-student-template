# Lab Sheet: Ruler Column Buckling: Four Euler End Conditions

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** BK-01 &nbsp;|&nbsp; **Version:** 1.1 (2026-07)
**What this lab certifies:** you can predict when a compression member buckles.
**Shigley sections:** [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4) (Euler / Johnson columns, effective length, end-condition K factors)
**Duration:** 50 min long form (this sheet) or 15 min short form (skip Section 5 quantitative testing)
**Group size:** 2 students (pairs) &nbsp;|&nbsp; **Per-pair materials cost:** ≈ \$7 (1 ruler + 1 C-clamp; reusable across semesters)

> *Companion handout to Activity 6.3 in `./hands-on-activities.md`. Addresses end-condition / K-factor alignment requested in PR review.*

A public web version of this activity lives at <../ruler-buckling/>.

---

## 1 · Learning Objectives

By the end of this 50-minute session you should be able to:

1. Recognize and physically realize each of the four standard Euler end conditions (fixed-fixed, fixed-pinned, pinned-pinned, fixed-free) using a 12-inch metal ruler and simple desk fixtures.
2. State the K factor (effective length factor) for each end condition and the corresponding P_cr ratio relative to a pinned-pinned reference.
3. Rank, by direct measurement, the four end conditions from highest to lowest critical buckling load and compare your ranking to the theoretical 1/K² ratios.
4. Compute the predicted critical load P_cr = π² E I / (K L)² for a 12-in steel ruler in each end condition and quantify the discrepancy with the measured value.

---

## 2 · Background (read **before** class)

A slender column under axial compression fails by **buckling** when the load reaches the critical Euler load

$$P_{cr} = \frac{\pi^2 E I}{(K L)^2}$$

where E is Young's modulus, I is the second moment of area of the cross-section about the axis of buckling, L is the actual column length, and **K is the effective-length factor** that depends on the end conditions.

The four standard cases are:

![Four standard Euler end conditions](figures/euler-end-conditions.svg)

The ratio of critical loads relative to the pinned-pinned baseline depends on **both** *K* **and** the per-test unsupported length *L* (the C-clamps consume 1 in of grip, so *L* is not the same in every test. See Section 4). The correct benchmark ratio is

> P_cr,test / P_cr,pp = (K_pp · L_pp / (K_test · L_test))² = (12 / (K_test · L_test))²

Plugging in the standard *K* and *L* values for this lab:

| End condition | K (theoretical) | L (in) | True P_cr ratio (= (12/(KL))²) | (Equal-*L* shortcut 1/K²) |
|---|:---:|:---:|:---:|:---:|
| Fixed-Fixed | 0.5 | 10.0 | **5.76** | 4.00 |
| Fixed-Pinned | 0.7 (≈ 0.699) | 11.0 | **2.43** | 2.04 |
| Pinned-Pinned | 1.0 | 12.0 | 1.00 (reference) | 1.00 |
| Fixed-Free | 2.0 | 11.0 | **0.30** | 0.25 |

The equal-*L* "1/K²" column on the right is the textbook shortcut you will see in Shigley; the **True P_cr ratio** column is what you should actually compare your measurements against in this lab, because every C-clamp consumes 1 in of column length and changes *L*.

So a fixed-fixed column carries **16 times** the load of a fixed-free column of identical length, material, and cross-section. End conditions matter as much as material choice in many slender designs.

**Prerequisite reading:** Shigley [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4).

---

## 3 · Warm-up (work these before class; nothing is handed in)

Work these before class, in your notes or in your head. Nothing is handed in and nothing is graded here: they exist so the prediction you commit in class is one you can defend. The item marked **committed** is typed into [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in your course repository before the test runs, and never revised afterwards.

**P-1.** Write the Euler formula for P_cr. Label every symbol.

**P-2.** For a standard 12-inch steel ruler approximately 1.0 inch wide and 0.030 inch thick, compute I for buckling about the **thin axis** (the axis that lets the ruler bend most easily. The one with the small h). Take E_steel = 30 × 10⁶ psi.

**P-3.** Using your I from P-2, compute the theoretical P_cr for each of the four end conditions using the **per-test unsupported length** *L* from the Section 4 table (12.0, 10.0, 11.0, 11.0 in for pinned-pinned, fixed-fixed, fixed-pinned, fixed-free respectively). Convert to lb-force. (For the nominal ruler your four numbers should span roughly 1.4 lbf for fixed-free up to about 27 lbf for fixed-fixed, and the spread between them is the point of the lab.)

**P-4.** Rank the four end conditions from highest P_cr to lowest. Write your ranking explicitly: e.g., "fixed-fixed > fixed-pinned > pinned-pinned > fixed-free."

**P-5.** Real-world example: A vertical "Lally column" supporting a basement beam typically has a fixed plate at the bottom and is welded to a beam at the top, but with some rotational freedom. Which of the four end conditions best approximates this column? Justify in one sentence.

---

## 4 · Materials

### Per-pair materials

| Item | Qty | Notes |
|---|---:|---|
| Metal ruler, 12-inch, ≈ 1 in × 0.030 in | 1 | Buy in 10-pack from Amazon ([LEXININ B0CWGWW2W9](https://www.amazon.com/dp/B0CWGWW2W9), ~\$2.00 each). |
| Small C-clamp (2-inch capacity) | 1-2 | One clamps to the desk edge for the "fixed" base; second optional for fixed-fixed at top. |
| Notched wood block or pencil-pair (for "pinned" knife-edge) | 1 | Cut a shallow V-groove with a hand saw, or rest the ruler tip in the gap between two pencils. |
| Digital kitchen / postal scale, **≥ 15 kg / 33 lb capacity preferred** (compression-platform; the kind used to weigh food) | 1 (shared across class) | Required for quantitative P_cr. A 10 kg / 22 lb scale (e.g., [Mik-Nana B0BTSJK226](https://www.amazon.com/Mik-Nana-Digital-Kitchen-Graduation-Stainless/dp/B0BTSJK226), ~\$10) is the cheap minimum but may over-range in the fixed-fixed test, where theoretical P_cr ≈ 26 lb / 12 kg. **Do not substitute a luggage or spring scale**. Those measure tension on a hook and cannot be loaded in compression. |
| **Second 12-inch ruler (deflection gauge)** | 1 | Taped to the desk **horizontally** behind the column at mid-height with its scale facing the observer. Provides an objective 5 mm (≈ 3/16 in) deflection target. See Section 5. A scrap of grid paper taped vertically behind the column works equally well. |
| Masking tape (≈ 6 in) | n/a | To anchor the deflection gauge and (if needed) the kitchen scale. |
| Calibration mass (2 lb dumbbell, 1 kg / 5 lb labeled lab mass, or 5 lb bag of sugar) | 1 per scale | Used once at the start of each session to verify the kitchen scale reads within ±5 %. |
| Push board (4 in × 6 in plywood / acrylic, or a thick hardcover book) | 1 per pair | Spreads the loader's hand across the top C-clamp in the fixed-fixed test; any rigid flat object already in the room is fine. |
| Worksheet: [`scratch/ruler-buckling.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch) in one partner's repository, with the tables from Section 6 | 1 per pair | |

#### Standard unsupported lengths *L* (use these in Euler calcs)

To make results comparable between groups, **every group uses the same nominal unsupported length** *L* (the distance between the inside faces of the bottom and top fixtures, i.e., the part of the ruler that is actually free to buckle). With a 12.0 in ruler and a 1.0 in grip in each C-clamp:

| Test | End conditions | Bottom grip | Top grip | **Unsupported length *L*** |
|---|---|---:|---:|---:|
| 1 | Pinned-Pinned | V-groove (≈ 0 in) | V-groove (≈ 0 in) | **12.0 in** |
| 2 | Fixed-Fixed | C-clamp on lowest 1.0 in | C-clamp on highest 1.0 in | **10.0 in** |
| 3 | Fixed-Pinned | C-clamp on lowest 1.0 in | V-groove (≈ 0 in) | **11.0 in** |
| 4 | Fixed-Free | C-clamp on lowest 1.0 in | Free | **11.0 in** |

Mark the inside edge of the bottom C-clamp at the 1.0 in tick on the ruler so every pair clamps identically.

---

## 5 · Procedure

Work as a pair: one **loader** presses straight down on the top of the ruler, one **observer** watches for the onset of buckling and reads the scale.

### How force is measured (read this first)

You will measure axial load with a **flat-platform digital kitchen / postal scale** (the same kind used to weigh food), **not** a luggage / spring scale. A luggage scale reads tension on a hook and cannot be loaded in compression, so it is the wrong tool for a column-buckling test.

For every test below:

1. Place the kitchen scale flat on the desk. If it is light, tape its base to the desk so it cannot shift or tip if the column collapses sideways.
2. **One-time calibration check (start of session):** put a known weight (e.g., a 2 lb dumbbell or a labeled lab mass) on the scale and confirm the reading is within ±5 %. Published buckling-teaching work (Arimoto & Fredriksson, JSEE 2020) notes that consumer digital scales can drift, so this 30-second check is worth doing.
3. Put the **bottom fixture** for the test (V-groove block, or a C-clamp resting on its back with the ruler's bottom 1 in clamped in it) on the scale platform.
4. Press **Tare** so the scale reads zero with the fixture in place.
5. Stand the ruler vertically with its bottom seated in the fixture.
6. Apply load by pressing **straight down** on the top end through the appropriate top fixture (V-groove held by hand, second C-clamp, or, for Test 4, directly on the free top). Compressive force passes through the ruler into the bottom fixture and the scale reads it directly.
7. Increase the force **slowly** (over several seconds, not in a jab). The reading rises smoothly until the ruler suddenly bows; the scale reading then *drops or fluctuates* because the column is no longer carrying the increment. Record the **peak stable reading just before** the ruler bowed visibly, *not* the value displayed during the wobble after buckling. (This read criterion addresses the well-documented fluctuation of consumer digital scales at the instant of buckling onset.)

### Objective deflection criterion (read this too)

"Visibly bowed" is subjective and varies between observers. To make readings comparable between groups, use the following objective criterion:

- Tape a **second 12-inch ruler horizontally to the desk** behind the column at roughly mid-height of the test column, with its scale facing the observer and the **0 mark aligned with the undeflected column centerline**. (A scrap of grid paper taped vertically behind the column works equally well.)
- The observer calls the reading when the column's midpoint has deflected sideways by **5 mm (≈ 3/16 in, ≈ 0.20 in)** relative to its straight starting position. This is small enough to be clearly post-onset but well short of permanent kinking.
- Record the **peak stable scale reading** at the moment the midpoint first reaches the 5 mm tick. Stop loading immediately afterward.

### Setup: physical realization of each end condition

![How to realize each end condition with a ruler](figures/ruler-buckling-setup.svg)

### Test 1: Pinned-Pinned (reference case, K = 1.0, *L* = 12.0 in)

1. Set a V-groove block (or two pencils taped together with a ~1 mm gap) on the kitchen-scale platform. Tare. Confirm the **deflection gauge** (second ruler) is taped horizontally behind the column at mid-height (~6 in up from the scale) with 0 aligned to the column centerline.
2. Stand the ruler on end with its bottom seated in the V-groove. Hold a **second V-groove** over the top of the ruler. Both ends can rotate freely; neither can translate sideways. Unsupported length *L* = **12.0 in**.
3. Press **straight down** on the upper V-groove with a smooth, monotonic motion. The **observer** watches both the scale and the deflection gauge; record the **peak stable scale reading** at the moment the column's midpoint reaches the **5 mm (≈ 3/16 in)** tick on the gauge (see "Objective deflection criterion" above).
4. Release the load. Repeat 2 more times and report the **mean ± standard deviation** for the three trials.

### Test 2: Fixed-Fixed (K = 0.5, *L* = 10.0 in)

5. Clamp the **bottom 1.0 inch** of the ruler in a C-clamp (clamp jaw flush with the 1 in tick). Rest the C-clamp body flat on the scale platform with the ruler pointing straight up. Tare.
6. Clamp the **top 1.0 inch** of the ruler in a second C-clamp so neither rotation nor translation is possible at the top (a tightly-pinched binder clip is acceptable if you only have one C-clamp per pair). Unsupported length *L* = **10.0 in**.
7. Press **straight down** on the top C-clamp (a small board or thick book on top of the clamp gives a flat pushing surface). Apply load slowly. Record the **peak stable scale reading** at the moment the **midpoint reaches the 5 mm tick** on the deflection gauge. Repeat 2 more times and report mean ± std. dev.

### Test 3: Fixed-Pinned (K ≈ 0.7, *L* = 11.0 in)

8. Reuse the **bottom C-clamp on the scale** (fixed base, gripping the lowest 1.0 in) from Test 2; tare again. Hold a **V-groove block by hand** against the top of the ruler (pinned top). Unsupported length *L* = **11.0 in**.
9. Press straight down on the upper V-groove. Record the **peak stable scale reading** at the moment the **midpoint reaches the 5 mm tick** on the deflection gauge. Repeat 2 more times and report mean ± std. dev.

### Test 4: Fixed-Free (K = 2.0, *L* = 11.0 in)

10. C-clamp the **bottom** on the scale (fixed, gripping the lowest 1.0 in as in Tests 2 and 3) and leave the **top** completely **free** (cantilever). Tare. Unsupported length *L* = **11.0 in**.
11. **Press straight down** on the free top with a fingertip (a small flat eraser or rubber pad distributes the contact) and record the **peak stable scale reading** at the moment the **free top deflects sideways by 5 mm (≈ 3/16 in)** relative to its undeflected position. *Note:* in the fixed-free mode shape the maximum deflection is at the free top (not at mid-height), so re-aim the deflection gauge at the top of the ruler for this test. Go **slowly**: the free top will want to swing sideways under any eccentricity, so keep your finger aligned with the ruler's centerline. If a trial veers sideways before the 5 mm tick is reached, discard it and repeat. Repeat 2 more times and report mean ± std. dev. **This axial measurement is the value you enter in the Section 6 data table.**
12. *(Optional qualitative demo, not entered in the data table)* Apply a small lateral nudge near the top until the column bows into its first mode. This is the classic visualization of the fixed-free shape, but a lateral load measures cantilever bending stiffness rather than P_cr, so do not record this as a P_cr value.

---

## 6 · Data Tables

### Ruler properties (measure once)

| Quantity | Value | Units |
|---|---:|---|
| Ruler total length (nominal 12 in) | | in |
| Ruler width b | | in |
| Ruler thickness h | | in |
| I = b h³ / 12 (about thin axis) | | in⁴ |
| Young's modulus E (steel = 30×10⁶, aluminum = 10×10⁶) | | psi |

*(The unsupported length **L** used in each Euler calc is per-test. See the table below and Section 4.)*

### Measured P_cr (average of 3 trials)

Use the **standard unsupported length *L*** for each test (Section 4) in your theoretical P_cr column so all groups compute against the same yardstick.

| End condition | *L* (in) | Trial 1 (lb) | Trial 2 (lb) | Trial 3 (lb) | **Avg P_cr,meas** (lb) | **Theoretical P_cr** (lb) | Ratio (meas/theory) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fixed-Fixed (K = 0.5) | 10.0 | | | | | | |
| Fixed-Pinned (K ≈ 0.7) | 11.0 | | | | | | |
| Pinned-Pinned (K = 1.0) | 12.0 | | | | | | |
| Fixed-Free (K = 2.0) | 11.0 | | | | | | |

### Observed ranking (highest to lowest measured P_cr)

> _________ > _________ > _________ > _________

---

## 7 · Analysis

**A-1.** Compute the **observed** P_cr ratios using your pinned-pinned average as the baseline (i.e., divide every other case by the pinned-pinned value). Compare against the **true theoretical ratios** for this lab's per-test *L* values, namely (12 / (K · L))² → **5.76, 2.43, 1.00, 0.30**. (Do **not** compare to the equal-*L* shortcut 1/K² = 4.00, 2.04, 1.00, 0.25, because *L* changes between tests.)

| Case | Observed ratio (P_cr / P_pp) | True theoretical ratio (12/(KL))² | % error |
|---|---:|---:|---:|
| Fixed-Fixed | | 5.76 | |
| Fixed-Pinned | | 2.43 | |
| Pinned-Pinned | 1.00 | 1.00 | 0 |
| Fixed-Free | | 0.30 | |

**A-2.** Where is your largest error? Why is the **fixed** case especially hard to realize physically? List two practical reasons your hand-built fixed boundary might behave more like a partially-rotating spring than an ideal fixed end.

**A-3.** Compute the **effective slenderness ratio** KL/r for each end condition (where r = √(I/A) is the radius of gyration; the cutoff comparison uses the effective length KL, the same length the Euler formula does). Is the Euler formula appropriate, or should the Johnson parabolic formula be used? Cite Shigley [§4-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4) for the cutoff slenderness.

**A-4.** What would happen to P_cr if you used an **18-inch** ruler instead of a 12-inch ruler of the same cross-section? Predict the ratio in one short sentence (no recalculation needed if you reason from the formula).

**A-5.** **Conceptual connection.** A bicycle seatpost is held by a binder clamp around its lower section and supports the rider at its top, which of the four end conditions best models this column under the rider's weight? Justify in one sentence.

---

## 8 · Deliverables

Each **pair** commits one worksheet file, `scratch/ruler-buckling.md` in one partner's repository (data tables, analysis A-1 through A-5), before the end of class.

Each **student** individually:

- Your P-3/P-4 values, committed to `scratch/predictions.md` in your repository before the first test. Do not revise them after testing; A-1 asks you to reconcile them with your measurements instead.
- **Exit question (last 5 minutes, alone, no discussion; typed under today's heading in `scratch/predictions.md` and committed before you leave):** *A colleague claims that welding both ends of a slender strut will "roughly double" its buckling load compared to pin joints. Using the 1/K² ratios and your own measured fixed-fixed result, is that claim optimistic, pessimistic, or about right. And what practical fixture effect should temper it?*

Due: **end of class**.

---

## 9 · Wrap-up / Debrief (instructor-led, last 10 min)

- **Class-pooled reveal:** each pair calls out its measured fixed-fixed / pinned-pinned ratio; the instructor builds a histogram on the board next to the theoretical value of 4.00. Where does the class distribution sit, and why is it almost always *below* 4.00? (Real clamps allow some rotation. The "fixed" end behaves like a rotational spring.)
- Class poll: which end condition was hardest to realize cleanly, and why?
- Show of hands: how many pairs got within 25 % of the theoretical fixed-fixed value? Within 50 %?
- Connection to design: a single column might shift from "near-pinned" to "near-fixed" depending on the moment connection at its top. How does an engineer choose K conservatively when the actual condition is uncertain?
- Real failures: introduce the AISC commentary on K and the historical Quebec Bridge (1907) buckling collapse as case studies.

---

