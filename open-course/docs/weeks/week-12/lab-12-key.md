# Lab 12 Key: Bolted-Joint FEA: Pretension and Contact (Th Nov 19)

Instructor/TA answer key for `./lab-12-bolted-joint-fea.md`.
Model: two 12 mm steel plates (grip l = 24 mm), M10 × 1.5 class 8.8 bolt, F_i = 26.1 kN,
frictional plate contact (μ = 0.2), P ramped 0 → 12 kN in 6 locked-pretension steps.

**Deliverable:** Lab 12 writeup (written per pair, committed by each partner in their own repository), link submitted on
the Canvas lab writeup submission, due Tue Nov 24, 5:00 pm MT (pulled forward one day: Wed Nov 25 is a BYU no-class day). Canvas: 10 pts +
up to 2.5 extra credit, graded for accuracy against the rubric below (two-stage lab
structure, issue 149; adopted 2026-08-20, remaining labs converted on PR 168).

---

## 1 · Expected results (hand-calc benchmarks)

### Section 4 items P-1-P-5 (worked)

**P-1, bolt stiffness** (A_d = 78.5 mm², A_t = 58.0 mm², l_d = 9 mm, l_t = 15 mm,
E = 207 000 MPa):

```
k_b = A_d A_t E / (A_d l_t + A_t l_d)
    = 78.5 × 58.0 × 207 000 / (78.5 × 15 + 58.0 × 9)
    = 9.425e8 / 1699.5  =  554 600 N/mm  ≈  555 kN/mm
```

**P-2, member stiffness** (Eq. 8-23, steel: A = 0.787 15, B = 0.628 73, d = 10, l = 24):

```
k_m = E d A e^(B d / l) = 207 000 × 10 × 0.787 15 × e^(0.628 73 × 10/24)
    = 1.6294e6 × e^0.2620 = 1.6294e6 × 1.2995  =  2 117 600 N/mm  ≈  2 118 kN/mm
```

**P-3:** C = 555/(555 + 2118) = **0.208** (accept 0.205-0.210 from rounding).

**P-4:** F_b(8 kN) = 26.1 + 0.208 × 8 = **27.8 kN**;
F_m(8 kN) = 26.1 − (1 − 0.208) × 8 = 26.1 − 6.34 = **19.8 kN**.

**P-5:** P₀ = F_i/(1 − C) = 26.1/0.792 = **33.0 kN** → **no separation** anywhere in the
0-12 kN range (12 ≪ 33). Classic 10³ error signature: k_m computed with E in GPa gives
C ≈ 0.996 and P₀ ≈ 26 kN-ish nonsense, catch it against the printed check line
(k_b ≈ 0.55 MN/mm, k_m ≈ 2.1 MN/mm, C ≈ 0.21).

### In-lab FEA benchmarks

| Check | Expected | Accept | Symptom if broken |
|---|---:|---|---|
| Step 1 Working Load | ≈ 26.1 kN | 26.0-26.3 kN | far off → pretension not applied/probed wrong |
| Hand-calc F_b table (for spotting) | 26.5 / 26.9 / 27.3 / 27.8 / 28.2 / 28.6 kN at P = 2/4/6/8/10/12 kN | FEA slope shallower (see below) | flat at 26.1 → Lock error |
| **C_FEA = ΔF_b/ΔP** (Steps 2-7 fit) | **0.12-0.22**, typically *below* the 0.208 hand value | 0.10-0.25 with a defended cause | ≈ 0 → preload never locked; ≈ 1 → probing reaction force, not the bolt |
| Frustum outer diameter (Step 1 contact-pressure annulus) | ≈ **30 mm** (Shigley 30° cone: 16 mm head + 2 × 12 × tan 30° = 29.9 mm at mid-grip) | 25-35 mm estimate | whole face pressurized → bonded plate contact |
| Separation at 12 kN | none (P₀ ≈ 33 kN) | cosmetic "Near" fringes at corners OK | real gap → contact or load-step error |
| Stretch goal at P → 40 kN | F_b-P curve turns up and joins slope 1 past ≈ 33 kN | qualitative | n/a |

**Why C_FEA reads low (A-1/A-3 key):** the fully fixed bottom face and the full-face
pressure load make the members stiffer than the 30° frustum idealization (larger
effective clamp zone, load introduced at the outer faces rather than the head/nut
planes), larger k_m → smaller C. Both model choices push C_FEA **down**; that is the
systematic offset the pooled dot plot should show. Accept any single cause defended
with a plot (measured frustum OD > 30 mm is the cleanest evidence).

**A-2:** with C ≈ 0.2, each added kN puts ~0.2 kN into the bolt; the other ~0.8 kN
unloads the clamped members (contact pressure visibly drops between Step 1 and Step 7
while stresses barely move in the bolt).

**A-4 (fatigue bridge):** P cycling 0 → 8 → 0 kN gives bolt alternating force
F_a = C·P/2 ≈ 0.208 × 8/2 = **0.83 kN** hand-calc (≈ 0.5-0.9 kN with C_FEA) on a mean
of ~26.9 kN, the joint converts an 8 kN external cycle into a sub-kN bolt cycle; small
C is the bolt's fatigue protection.

**Exit-question key:** the other ~0.8 kN goes into relieving member compression; at
separation (P₀ ≈ 33 kN) the members can unload no further, C jumps to 1, and the bolt
takes every additional newton.

---

## 2 · Setup gotchas & common student errors

| Symptom | Cause | Fix |
|---|---|---|
| F_b flat at 26.1 kN for all steps (C_FEA ≈ 0) | Steps 2-7 pretension on "Load" not "Lock" | Set Define By = Lock for steps 2-7 (start file is preconfigured; rebuilt models hit this) |
| C_FEA ≈ 0.99-1.0 | Probed reaction at the fixed face (returns ≈ P + const) or force-summed a body | Use the Bolt Pretension probe → **Working Load** |
| "F_b" ≈ 0.05-0.2 mm | Reading the pretension **Adjustment** (a length) | Working Load, not Adjustment |
| Weird kink in the fitted slope | Line fitted through Step 1 (no external load; settling) | Fit Steps 2-7 only, or (F_b,12 − F_b,2)/10 |
| C hand calc ≈ 0.99 in the hand calculation | k_m with E in GPa (10³ unit slip) | Recompute with E = 207 000 MPa; check line printed in the sheet |
| "Plates separated!" at 12 kN | Cosmetic Near-status fringe at plate corners | Require contact *pressure* → 0 over a finite zone; P₀ ≈ 33 kN says no |
| Contact pressure covers whole interface | Plate, plate contact left Bonded | Frictional, μ = 0.2 |
| Solve fails at Step 2 | Head/nut bonded pairs missing after a rebuild | Restore from the archive; bonded head/nut faces carry the pretension path |

Pace note: the Step-1-only solve first (Working Load ≈ 26.1 kN) is the cheap smoke test
that catches broken pretension setups before pairs burn 10 minutes on a 7-step solve.

---

## 3 · Grading guide (10 pts + 2.5 EC; accuracy, not completion)

Same table as the sheet's instructor notes, which is the authoritative copy:

| Item | Pts | What full marks requires |
|---|---:|---|
| Stage A demo model | 4 | Three contact pairs found with the plate pair Frictional; Working Load returns the applied preload; interface contact force equals it; frustum diameter measured off the plot; reconciliation names equilibrium and identifies the clamping force as what the load cell read |
| Stage B: sweep + reconciliation | 4 | Table 6-1 complete for all six steps; pretension locked after step 1; C_FEA fitted; % differences against P-3 and P-4; one defensible cause with one piece of plot evidence, not a list |
| Stage B: part 2 | 2 | Hyatt option: C reported for both grip lengths with k_m recomputed rather than reused, and the paragraph says which stiffness fell faster and which way C moved (0.208 to 0.141 with both stiffnesses recomputed), rather than asserting a larger bolt share. Everyday option: a real manufacturer torque specification sourced, preload and stress computed, and the fraction of proof strength stated |
| Extra credit: other part-2 task | +2.5 | Same standard as the chosen task |

Accuracy means the numbers and the reasoning are right, not that %diff is 0.0:
an outlier %diff whose cause is correctly diagnosed earns the stage B points in
full; an unexplained perfect table copied from a neighbor does not. The exit
question gates the submission (incomplete without it) and carries no separate
points.

---

## 4 · Timing plan (50 min)

| Time | Phase | Notes |
|---|---|---|
| −5 min | Stations booted, start archive link projected | Verify license count before the 2:00 section. |
| 0-15 min | **Stage A: instrumented-joint demo model** | Where the contact types and the pretension feature get learned. Hover here: the plate-to-plate pair defaults to Bonded on auto-detection, and a bonded interface makes the whole of stage B meaningless |
| 15-17 min | Committed predictions logged | |
| 17-24 min | Stage B setup: seven steps, pretension locked after step 1 | Faster than it used to be, because contact was set up once already in stage A. Leaving the pretension on Load instead of Lock is the one error that survives to the pooled plot |
| 24-36 min | Six-step external-load sweep; Table 6-1 | TAs circulate; most common stall is probing total force instead of the pretension Working Load. |
| 36-41 min | C_FEA slope, % difference, cause | Enforce "one cause + one plot", not a list. |
| 41-43 min | Pooled reveal | Narrate the dot plot filling in; ask for the offset direction before revealing causes. |
| 43-46 min | **Stage B part 2 launch** | Pairs choose the Hyatt grip-length study or their own preloaded joint and set it up; finishing happens after lab |
| 46-50 min | **Individual exit question** | On the Canvas lab writeup submission before leaving; do not skip when running behind. |

The sheet's instructor notes carry this same table plus a paragraph on what the
two-stage conversion cost this lab and which block to cut first when a section
runs late. Read that before the first section, not during it.
