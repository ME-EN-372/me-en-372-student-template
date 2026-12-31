# Lab 11 Key: Pressure-Vessel Shell & Press-Fit Models (Th Nov 12)

Instructor/TA answer key for `./lab-11-pressure-vessel-press-fit.md`.
Two 2D-axisymmetric models: (A) thick-walled cylinder vs. Lamé, (B) press-fit
interference vs. Shigley eq. 3-61.

**Deliverable:** Lab 11 writeup (written per pair, committed by each partner in their own repository), link submitted on
the Canvas lab writeup submission, due Wed Nov 18, 5:00 pm MT. Canvas: 10 pts +
up to 2.5 extra credit, graded for accuracy against the rubric below (two-stage lab
structure, issue 149; adopted 2026-08-20, remaining labs converted on PR 168).

---

## 1 · Expected results (hand-calc benchmarks)

### Stage A: the arbor-press demo (Ø25.03 shaft into a Ø25.00 bore, Ø50 hub, 15 mm long, μ = 0.15)

- Hand value, eq. 3-61 (§3-16, p. 144, same material): **p = 90.0 MPa**. Reference run (sibling repository `ansys/course-labs/lab11_stagea_result.txt`): 88.9, 90.9 and 92.2 MPa at mid-length for 1, 0.5 and 0.25 mm meshes. **Graded row: mid-length pressure, accept 85 to 95 MPa.**
- Uniform-pressure estimates from P-6: total normal force p × 2πRL ≈ 106 kN, press-in force μ × that ≈ 15.9 kN. The reference run integrates **180.9 kN** (178.6 to 182.0 across the meshes) and **27.1 kN**, 1.7 times the estimate, because the pressure rises steeply within about 2 mm of each free end and on a 15 mm hub those end regions are a third of the length. Shigley says as much (§3-16, p. 145: a hub pressed onto a shaft has "an increased pressure at each end of the hub", allowed for with a stress-concentration factor whose "theoretical value is seldom greater than 2"). **Reported rows, not graded:** full marks need the gap named and explained, not a force within a few percent of 15.9 kN. A pair whose total force lands near 106 kN has usually left the contact Bonded or adjusted the interference away.

### Model A: thick-walled cylinder (r_i = 50 mm, r_o = 80 mm, p = 40 MPa, open ends)

Lamé common factor: p·r_i²/(r_o² − r_i²) = 40(2500)/(6400 − 2500) = 40(2500)/3900
= **25.64 MPa**.

| Location | σ_t (hoop) | σ_r (radial) |
|---|---:|---:|
| Bore, r = 50 mm | 25.64 × (1 + 6400/2500) = 25.64 × 3.560 = **91.3 MPa** | 25.64 × (1 − 2.560) = **−40.0 MPa** (= −p, exact) |
| Mid-wall, r = 65 mm (path check) | 25.64 × (1 + 6400/4225) = **64.5 MPa** | **−13.2 MPa** |
| OD, r = 80 mm | 25.64 × (1 + 1) = **51.3 MPa** | **0** (exact, free surface) |

- Thin-wall estimate (P-2): σ_t ≈ p·r_m/t = 40 × 65/30 = **86.7 MPa**, 5.1% below the
  true bore peak, but *qualitatively* wrong: uniform hoop, no −40 MPa radial. t/r_i =
  0.6 ≫ 0.1, firmly thick-wall (A-2 answer).
- Bore von Mises (open ends, σ_z = 0): σ' = √(91.3² − 91.3(−40) + 40²) = √13 582 =
  **116.5 MPa**, maximum at the bore. **A-3 wants the claim stated with its
  conditions.** For *this* cylinder, homogeneous, isothermal and loaded by internal
  pressure alone, yielding starts at the bore because both |σ_t| and |σ_r| peak there
  and have opposite signs, which maximizes the difference the von Mises criterion cares
  about. It does not follow that a thick cylinder *always* yields at the bore: external
  pressure, a thermal gradient, autofrettage residual stress, a large axial load, a
  geometry transition or graded properties can each move it. Credit any one of those as
  the counter-condition.
- **FEA tolerance:** bore σ_t within **±2-3%** of 91.3 MPa at the 1 mm mesh, < 2% change
  on refining to 0.5 mm (smooth problem, converges fast). A pair off by more than ~5%
  has a *settings* error, not a mesh error. Check 2D Behavior = Axisymmetric first,
  wrong stress component second.
- **Path location:** the wall path is taken at the model's axial mid-length, y = 25 mm,
  not along an end edge. The frictionless end supports are a boundary condition and Lamé
  describes a long cylinder's interior, so an end path compares two different problems.
  In this open-ended model the difference is small, which is exactly why an unstated
  path location survives unnoticed until it does not.
- **Element order** is quadratic, stated in §3. It is not left to the default because
  the writeup asks students to report element type.
- Component mapping with Y as the rotation axis (P-5): **X = radial, Y = axial,
  Z = hoop**.

### Model B: press fit (solid Ø50 shaft, hub OD 100 × 40 long, δ = 0.05 mm radial, same steel)

Interference pressure (eq. 3-61, same materials, solid shaft):

```
p = E δ (r_o² − R²) / (2 R r_o²)
  = 200 000 × 0.05 × (2500 − 625) / (2 × 25 × 2500)
  = 200 000 × 0.05 × 1875 / 125 000  =  150 MPa
```

- Hub-bore hoop stress: σ_t = p(r_o² + R²)/(r_o² − R²) = 150 × 3125/1875 = **250 MPa**
  (tension); hub-bore radial σ_r = −p = **−150 MPa**.
- Shaft (solid, uniform): σ_t = σ_r = −p = **−150 MPa** throughout.
- Hub-bore von Mises: σ' = √(250² − 250(−150) + 150²) = √122 500 = **350 MPa** exactly;
  n = 420/350 = **1.2** against S_y, the fit alone nearly yields the hub.
- **FEA expectations, graded rows (Table 6-2).** Contact pressure at hub **mid-length
  ≈ 150 MPa within ±10%, that is 135-165 MPa**. (An earlier version of this key printed
  "±10% (140-165 MPa passes)". 140 is only 6.67% low, so the stated interval and the
  stated tolerance disagreed. If a deliberately asymmetric band is ever wanted, say so
  and justify it; otherwise ±10% of 150 is 135 to 165.) Contact pressure **2 mm in from
  the hub end face: higher than mid-length**, typically **1.2-1.6×**, and it converges
  because it is a defined station away from the corner. **Total normal contact force**
  should sit near p × 2πRL = 150 N/mm² × 2π × 25 mm × 40 mm = 150 × 6 283 mm² =
  **942 kN**; accept **850-1 050 kN**, and treat a large miss as a global equilibrium
  failure worth chasing, because an
  integrated quantity is much harder to get wrong by accident than a probe. Hub-bore σ_t
  at mid-length ≈ 250 MPa ±10%, that is **225-275 MPa**.
- **The hub-end peak (Table 6-3) is a diagnostic and its value is not graded.** The
  corner where the free end face meets the contact surface is a zero-radius
  discontinuity, so the peak has no converged value: expect it to rise by tens of percent
  between the 0.25 mm and 0.125 mm contact meshes, and expect it to keep rising after
  that. Grade only that both readings were recorded and that A-5 draws the right
  conclusion from them. This is the item Edison flagged: the previous key described this
  value as locally singular *and* asked students to report it as a result.
- **A-4 answer:** for torque capacity (an integrated quantity) use the mid-length or
  hand-calc pressure; for local yielding and fretting at the hub face use the pressure
  2 mm in from the end, which is where real fretting damage is found and which has a
  number you can defend. The Table 6-3 peak answers neither question: it is not a
  material state, it is a statement about how finely you meshed a corner you drew sharp.
- **A-5 answer:** the peak means something only once the model carries the feature the
  real hub has. Name a chamfer or an edge radius on the hub bore at the end face (a
  0.5 mm break is typical), or a relieved bore. Give the radius a mesh and the peak
  becomes finite and convergent. Credit any answer that identifies the missing geometric
  feature rather than proposing to refine further.
- **A-6 torque bonus:** T = μ·p·(2πRL)·R = 0.2 × 150 × 10⁶ × (2π × 0.025 × 0.040) ×
  0.025 = 0.2 × 150e6 × 6.283e-3 × 0.025 ≈ **4.7 kN·m**, roughly **80×** the 60 N·m
  the Lab 8 keyed shaft carried. Accept 3-5 kN·m (some students use the FEA mid-length
  p). The point: heavy fits transmit enormous torque without a keyseat's Kt.
- Exit-question key: the "Adjust to Touch" ≈ 0 value is the **modeling-choice
  artifact**; the end spike is the **real physical effect** the infinite-hub hand calc
  cannot see; you tell them apart because the artifact vanishes when the setting is
  corrected while the end effect *persists and sharpens* under mesh refinement at a
  known geometric discontinuity.

Pooled-histogram expectations: cylinder ratio (FEA/Lamé) clusters tightly at 1.00
± 0.03; press-fit ratio (FEA mid-length/150) scatters ~0.85-1.15. Unit slips in
eq. 3-61 (δ in m with E in MPa, etc.) appear as ratios of 10⁻³/10³, call them out live.

---

## 2 · Setup gotchas & common student errors

| Symptom | Cause | Fix |
|---|---|---|
| Model A bore σ_t misses 91.3 by > 5%, contours "look fine" | 2D Behavior left at Plane Stress | Analysis Settings → 2D Behavior = Axisymmetric; re-solve (the #1 error today) |
| Hoop stress ≈ tiny or negative | Reading Normal Stress Y (axial) or X (radial) as hoop | Z is hoop with Y as the axis, P-5 exists for this |
| Contact pressure ≈ 0 in Model B | Interface Treatment = "Adjust to Touch" deleted the 0.05 mm interference | Set Add Offset, No Ramping / offset 0, the drawn overlap *is* the interference |
| Model B won't converge / wild displacement | No axial constraint → rigid-body motion | u_y = 0 on the shaft's two end edges (10 mm clear of the hub) plus Weak Springs = On. **Not** u_y along a whole hub edge: that pins the hub against the axial stretch the fit causes, which is the effect the end-pressure question is about |
| "Contact pressure = 300-400 MPa!" | Probed the hub-end peak as *the* pressure | Table 6-2 wants mid-length and the station 2 mm in from the end face. The peak goes in Table 6-3, at two mesh sizes, precisely so the pair can see it does not settle |
| Both models in one project overwritten | Saved Model B over Model A | Sheet says save A before starting B, remind at the :20 transition |
| Press-fit solves in 1 iteration, p uniform and exact | Contact left Bonded | Set Frictional μ = 0.2, Augmented Lagrange |
| Hand p off by 10³ | δ = 0.05 mm mixed with E in Pa | Carry mm-MPa-N consistently: 200 000 MPa, 0.05 mm |

Model A frictionless supports on both axial edges enforce plane cross-sections, pairs
who fix one edge fully add a spurious axial stress; it barely moves σ_t but shows up in
σ_y plots, not worth chasing unless numbers are off.

---

## 3 · Grading guide (10 pts + 2.5 EC; accuracy, not completion)

Same table as the sheet's instructor notes, which is the authoritative copy:

| Item | Pts | What full marks requires |
|---|---:|---|
| Stage A demo model | 4 | Axisymmetric, Frictional contact with the interference actually drawn (not adjusted away); mid-length pressure within a few percent of eq. 3-61 (graded); total normal force and press-in force recorded and their gap above the uniform-pressure estimate explained by the end peaks (reported, not graded); reconciliation names stiffness, that steel's modulus turns one part in 800 of strain into ~90 MPa |
| Stage B: both models + reconciliation | 4 | Model A tables complete with the path result taken at mid-length and matched to Lamé; Model B contact correct with Table 6-2 complete; Table 6-3 recorded at two mesh sizes with a stated conclusion; A-1 to A-6 causes physical rather than restated |
| Stage B: part 2 | 2 | Aloha option: hoop and longitudinal stresses correct, Kt sourced and cited, and the paragraph identifies the hoop load as the one the longitudinal lap joint carries. Everyday option: geometry and pressure or interference measured, hand calc and model both run, and the sensitivity claim supported by an actual second calculation |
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
| −5 min | Stations up, all three start files verified open, projector on empty pooled sheet | TA spot-checks the axisymmetric setting is *not* pre-set. Students must set it |
| 0-15 | **Stage A: arbor-press demo model** | This is where the contact setup gets learned, so hover here rather than at Model B. The two settings that decide the whole day are Frictional (not Bonded) and Add Offset (not Adjust to Touch) |
| 15-17 | Committed values stated aloud | No committed prediction → commit P-1/P-3 now, before solving, and the writeup grade notes it |
| 17-28 | Model A: axisymmetric setup, solve, path result, Lamé + thin-wall comparison | Hard stop at 28 min; unfinished pairs record what they have and move on |
| 28-41 | Model B: contact setup, solve, Table 6-2, the second Table 6-3 read at 0.125 mm, yield check | Faster than it used to be, because contact was set up once already in stage A |
| 41-43 | Pooled reveal: two histograms with lines at 1.0 | Narrate the tight vs. scattered clouds |
| 43-46 | **Stage B part 2 launch** | Pairs choose Aloha or their own vessel or fit and set it up; finishing happens after lab |
| 46-50 | **Individual exit question** | On the Canvas lab writeup submission before leaving; do not skip when running behind |

The sheet's instructor notes carry this same table plus a paragraph on what the
two-stage conversion cost this lab and which block to cut first when a section
runs late. Read that before the first section, not during it.
