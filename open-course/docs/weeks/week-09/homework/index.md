# Homework 8: Combined-Load Fatigue, Shaft Design, and Miner's Rule

**Covers:** the lectures of the week it is due, October 26 to 30:
combined-loading fatigue with the von Mises alternating and midrange stresses
(L23; Shigley [§6-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4), p. 359), fatigue design of shafts, where the
check is run at every stress raiser (L24; Shigley [§7-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4), p. 392), and
cumulative damage by Miner's rule (L25; Shigley [§6-17](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4), p. 363).
Problem 1 returns to the bottom-bracket spindle of Homeworks 1 and 3, and
Problem 2 to the breaker bar of Homework 3.

**Length:** 5 problems, **100 points**.

**Equations:** every relation this set needs is on the
course equation sheet,
in its section for Lectures 22 to 25 (combined-load fatigue, shafts and
Miner's rule), with the endurance limit, Marin factors and $K_f$ of its
Lectures 20 to 21 section.

**Format expectations (the standard homework rhythm):**

- Work **Problem 5 in the full BYU ME structured problem-solving template**:
  *Given / Find / Sketch / Assumptions / Equations / Solve / Sanity check*.
- For Problems 1 to 4 an abbreviated format is fine, but every problem must
  include at minimum: a **sketch or free-body diagram (FBD)**, the **governing
  equations named symbolically before numbers go in**, and a **boxed numerical
  answer with units**.
- Grading: your initial grade appears in Canvas
  Grades at 8:00 am on Monday, November 2, when the solution
  guide opens inside HW8: Self-Grade &
  Corrections.
  Grade your own work against its checklists there by 11:59 pm on
  Thursday, November 5 (required). Corrections are optional: they earn back the same
  share of your missed points as your initial grade, so 70 earns back up to 70%
  of the 30 you missed, up to 91, and 50 earns back up to 50% of the 50 you
  missed, up to 75.

**Reference data** (Shigley, *Mechanical Engineering Design*, the values used
on the exams):

- Machined AISI 1045 cold-drawn steel: $S_{ut} = 630$ MPa, $S_y = 530$ MPa
  (Shigley [Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]), p. 1074).
- Fully corrected endurance limit, 50 percent reliability, room temperature
  (Shigley [Eq. (6-17)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4/2[data-uuid-95c0a2d9672b44f4b7cc44dc0a2e0e6e]/12[data-uuid-9a08dd8b78194bc5b9e160cd88e7869d]/2[data-uuid-7c0e599948a549a29556beda98f58802]/2[data-uuid-0cdf840c3c8e4cbea257f81e481165c7]/2/2/4[data-uuid-b4bbfa19ebe945d896766da92e512848]), p. 321):
  $S_e = k_a k_b S_e'$ with $S_e' = 0.5 S_{ut} = 315$ MPa, $k_a = 0.751$
  (machined, [Eq. (6-18) and Table 6-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4/2[data-uuid-95c0a2d9672b44f4b7cc44dc0a2e0e6e]/18[data-uuid-3be8169f4d1d469da4ee84016b41f854]/28[data-uuid-8346e37113b243fea852d53c499effd5]/2[data-uuid-3791f8d64d6343f18c7c54f567899ca5]/2[data-uuid-a3a816c33a674ed29fcb7802f13e5eb6]/2/2/4[data-uuid-421add8fc749429498f22a065cb543a7]), p. 323) and
  $k_b = (d/7.62)^{-0.107}$, $d$ in mm ([Eq. (6-19)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4/2[data-uuid-95c0a2d9672b44f4b7cc44dc0a2e0e6e]/20[data-uuid-27e188aa42a649b1ba6ef4a520946111]/10[data-uuid-d46628ec93d54d0081c2ce3ffd65650a]/2[data-uuid-0c5645e11a464ad18a8a33aadb0ab8d9]/2[data-uuid-67c047d424d44c1fa7938afaa07b9105]/2/2/4[data-uuid-3a484f26d49841a4ad8dfedd480821a7]), p. 324),
  as in Homework 7. For the diameters in this set: $S_e = 213$ MPa at
  $d = 20$ mm, $218$ MPa at $16$ mm, and $220$ MPa at $15$ mm. Use these
  values for every part in the set, including the ones that do not rotate
  (Problem 2 and Problem 4, Design A): their equivalent diameter
  ([Eq. (6-23)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4/2[data-uuid-95c0a2d9672b44f4b7cc44dc0a2e0e6e]/20[data-uuid-27e188aa42a649b1ba6ef4a520946111]/32[data-uuid-254e79de57b1439fbdb865ecd93be1c6]/2[data-uuid-c1d5f36bb1a6474b86e635b32c60249a]/2[data-uuid-942ea828dc264d05b9511dd3d87de3de]/2/2/4[data-uuid-e3d0b5056f6c4d9a94a75c38e7655527]), p. 325) falls below the 7.62 mm lower limit of
  the size-factor equation, and the rotating value is the conservative
  choice. With the von Mises stresses carrying the torsion, $k_c = 1$; with
  room temperature and 50 percent reliability, $k_d = k_e = 1$.
- Fatigue strength fraction at $10^3$ cycles: $f = 0.862$, from Shigley
  [Eq. (6-11)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4/2[data-uuid-0867af5a922b4ff1b3baf6e3af17aa1c]/16[data-uuid-b160b633fb0c43e0aa9bef0b780bff18]/6[data-uuid-f2123f55ae2c4b3cbd15d864b45636a6]/2[data-uuid-5f23a28f11a14a3d8e68a0b238ba48fa]/2[data-uuid-9114ba18548d4e4d934754e8e1d3aed0]/2/2/4[data-uuid-b8f1feca89424310bf3212cc2389cb2e]), p. 318, at $S_{ut} = 630$ MPa.

---

## Problem 1: The bottom-bracket spindle in fatigue (15 pts)

The bottom-bracket spindle of Homework 3 Problem 3, solid, **d = 20 mm**,
carries **M = 70.2 N·m** of bending and **T = 102 N·m** of torque at the
section at the drive-side bearing. This time the spindle is machined AISI
1045 CD. The pedal force keeps its direction in space while the spindle
turns. Treat the torque as **steady** at its peak value.

- **a.** Sketch the section with the point on its surface you will check. In
   one sentence each, say why the bending stress at that point is fully
   reversed and why the torsional shear stress at that point stays steady.
- **b.** Compute $\sigma_a$ and $\sigma_m$ from $M$, and $\tau_a$ and
   $\tau_m$ from $T$ (symbolic first).
- **c.** Form the von Mises alternating and midrange stresses $\sigma'_a$ and
   $\sigma'_m$.
- **d.** Compute the fatigue factor of safety by the modified Goodman
   criterion, and the factor of safety against first-cycle yield,
   $n_y = S_y/\sigma'_{\max}$ (Shigley [Eqs. (7-15) and (7-16)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/6[data-uuid-9f118164972f4f2687b52ae60bb8c22f]/52[data-uuid-120ab109778f47d8abc63999cd3c67b0]/2[data-uuid-1eddbedd68724e328fc9232cf87b0b64]/2[data-uuid-9e5f9aeeea6146edb1db44005c100c31]/2/2/4[data-uuid-86e1504f20964bba97af41804fe6b418]),
   p. 394).

*Source: original problem, in the style of the rotating-shaft examples of
Shigley [§7-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4), p. 392, on the course's spindle
(everyday-examples guide,
§8).*

<p><iframe style="width: 768px; height: 472px; max-width: 100%;" title="Animation for Problem 1: the bottom-bracket spindle, its loads, and a point on its surface as it turns" data-media-type="video" src="" loading="lazy" allowfullscreen="allowfullscreen" allow="fullscreen"></iframe></p>

*Animation (43 s, no sound): the spindle in its bottom bracket, the moment and torque at the drive-side bearing, and one point on the surface as the spindle turns. Drawn for this course with CadQuery and PyVista; the frame, crank and pedal are illustrative. Shigley [§6-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4), p. 359, and [§7-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4), p. 392.*

## Problem 2: Repeated bending and torsion together: breaker bar (20 pts)

A tire shop uses the breaker bar of Homework 3 Problem 4 to crack loose every
lug nut before the impact gun spins it off, several hundred pulls a day. Each
pull takes the handle force from **0 to F = 250 N** and back to zero. The
handle arm is **a = 250 mm** and the shank, solid, **d = 16 mm**, is
**b = 200 mm** long. At the socket end the shank steps down into the square
drive through a well-rounded shoulder; take the fatigue stress-concentration
factors there as the first-pass values of Shigley [Table 7-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/8[data-uuid-c95c6a41d85446cda0cdfad764471f38]/26[data-uuid-c6d586a3282b4b838e7c85e0bc07ab8d]/2[data-uuid-e3b4241f4f934700a15ed4c2e174a153]), p. 398,
with $q = 1$: **$K_f = 1.7$** in bending and **$K_{fs} = 1.5$** in torsion.
The bar is machined AISI 1045 CD. The shank does not rotate.

![Plan view of an L-shaped breaker bar. A socket is at the left end of a straight shank 200 mm long and 16 mm in diameter; at the right end of the shank the handle turns 90 degrees and runs 250 mm to a grip, where the handle force F acts straight down, into the page. The critical section is marked at the shoulder where the shank steps into the square drive, next to the socket. Beside it, a plot of the handle force against time rises from 0 to 250 N and falls back to 0 once per pull](figures/hw8-p2-breaker-bar.png)

- **a.** At the critical section, compute the peak bending stress
   $\sigma_{\max}$ and peak torsional shear stress $\tau_{\max}$, then split
   each into its alternating and midrange parts.
- **b.** Apply $K_f$ and $K_{fs}$ and form $\sigma'_a$ and $\sigma'_m$
   (Shigley [Eqs. (6-66) and (6-67)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4/2[data-uuid-49bdd94fe2a74674816df36a08e4d476]/18[data-uuid-a25c848a365d4283a6da980f9bf3beac]/2[data-uuid-34dc9381f4264ae6bb29c1ea0860342c]/2[data-uuid-272a845faa3d439e978733a1c3e58105]/2/2/4[data-uuid-ce74c9b129334bfcba882fcbc3594ad5]), p. 360).
- **c.** Compute the modified Goodman factor of safety and the first-cycle
   yield factor of safety $n_y = S_y/\sigma'_{\max}$.
- **d.** The endurance limit in the reference data is a median. Recompute the
   Goodman factor of safety at 99 percent reliability, $k_e = 0.814$
   (Shigley [Table 6-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4/2[data-uuid-95c0a2d9672b44f4b7cc44dc0a2e0e6e]/26[data-uuid-45fb686d6e2d4f3b844e1f8b4879e98e]/12[data-uuid-54a79d56c1a845f68671acb9e2d3e920]/2[data-uuid-dc081fbb4e134e5787cc39ec62731f62]/2[data-uuid-3e7ec3410249428abe10dcce65f4b99e]/2/2/4[data-uuid-cabbb6f3fb1546c389bbea13651608b8]), §6-9, p. 329), and say in one sentence
   what the result means for the bar.

*Source: original problem, in the style of Shigley's combined-loading
fatigue examples, [§6-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4), p. 359, on the breaker bar of Homework 3.*

<p><iframe style="width: 768px; height: 472px; max-width: 100%;" title="Animation for Problem 2: the breaker bar on a lug nut, pulled from zero to 250 N and back" data-media-type="video" src="" loading="lazy" allowfullscreen="allowfullscreen" allow="fullscreen"></iframe></p>

*Animation (43 s, no sound): the breaker bar on a car's lug nut, pulled three times from zero to 250 N and back. The close-up is the shoulder at the socket end, where the shank steps down into the square drive. The bar's deflection is drawn 8 times larger. Drawn for this course with CadQuery and PyVista; the wheel is illustrative. Shigley [§6-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4), p. 359, and [Table 7-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/8[data-uuid-c95c6a41d85446cda0cdfad764471f38]/26[data-uuid-c6d586a3282b4b838e7c85e0bc07ab8d]/2[data-uuid-e3b4241f4f934700a15ed4c2e174a153]), p. 398.*

## Problem 3: Which feature governs: e-bike mid-drive spindle (25 pts)

The spindle of an electric cargo bike's mid-drive motor is machined AISI 1045
CD and turns under bending moments that keep their direction in space, while
it carries a **steady torque T = 60 N·m** through two stress raisers:

- a **shoulder** from D = 24 mm down to **d = 20 mm** with a fillet
  **r = 2 mm**, where **M = 50 N·m**. For $D/d = 1.2$ and $r/d = 0.10$,
  Shigley [Figures A-15-9 and A-15-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]) (Table A-15, p. 1060 onward)
  give $K_t = 1.63$ and $K_{ts} = 1.34$. The notch sensitivities for this
  steel and radius are $q = 0.80$ and $q_s = 0.84$ (Shigley
  [Eqs. (6-33) to (6-36)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4/2[data-uuid-0004c3da89fd4a03ad6f96621586374c]/38[data-uuid-3e15438bfad64395a49151380d371f4a]/2[data-uuid-79c0d8ab9f9e4584b13e6e3dfd8e6e50]/2[data-uuid-81d68aa7b18e4caeb6bd0105a512e7ef]/2/2/4[data-uuid-0f4d1163f4724d83bb500f8fcee50b53]), p. 334).
- a **retaining-ring groove** on the 20 mm diameter, where **M = 15 N·m**.
   Take the first-pass factors of Shigley [Table 7-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/8[data-uuid-c95c6a41d85446cda0cdfad764471f38]/26[data-uuid-c6d586a3282b4b838e7c85e0bc07ab8d]/2[data-uuid-e3b4241f4f934700a15ed4c2e174a153]), p. 398, with
   $q = 1$: $K_f = 5.0$ and $K_{fs} = 3.0$.

![A stepped spindle drawn from the side. A 24 mm section on the left steps down at a shoulder with a 2 mm fillet to a 20 mm section on the right, which carries a retaining-ring groove further along. A bending moment of 50 N·m is marked at the shoulder and 15 N·m at the groove, both fixed in direction while the spindle turns, and a steady torque of 60 N·m passes through both features](figures/hw8-p3-spindle.png)

- **a.** Compute $K_f$ and $K_{fs}$ at the shoulder.
- **b.** At each feature, compute $\sigma'_a$ and $\sigma'_m$.
- **c.** Compute the modified Goodman factor of safety at each feature, and
   say which feature governs.
- **d.** At the governing feature, compute the first-cycle yield factor of
   safety $n_y = S_y/\sigma'_{\max}$.
- **e.** Propose one change to the design that raises the governing factor of
   safety, and show with a number from your work why it helps.

*Source: original problem, in the style of the shaft examples of Shigley
[§7-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4), p. 392, where the check is run at each stress raiser.*

<p><iframe style="width: 768px; height: 472px; max-width: 100%;" title="Animation for Problem 3: the e-bike spindle's shoulder and retaining-ring groove under bending and steady torque" data-media-type="video" src="" loading="lazy" allowfullscreen="allowfullscreen" allow="fullscreen"></iframe></p>

*Animation (46 s, no sound): the spindle inside an e-bike's mid-drive motor, its shoulder and retaining-ring groove, and the moments and steady torque the statement gives. Drawn for this course with CadQuery and PyVista; the motor, gears and chainring are illustrative. Shigley [§7-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4), p. 392, and [Table 7-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/8[data-uuid-c95c6a41d85446cda0cdfad764471f38]/26[data-uuid-c6d586a3282b4b838e7c85e0bc07ab8d]/2[data-uuid-e3b4241f4f934700a15ed4c2e174a153]), p. 398.*

## Problem 4: Stationary or rotating axle: garden cart (15 pts)

A garden cart's wheel can be carried two ways, shown below. In both, the
axle is solid, **d = 15 mm**, machined AISI 1045 CD, and on rough ground the
bending moment at the critical section A swings between **20 N·m and
60 N·m**. The ground reaction on the wheel always points up, so the moment
keeps its direction in space.

- **Design A:** the axle is clamped to the frame and the wheel turns on
  bearings in its hub.
- **Design B:** the wheel is keyed to the axle and the axle turns in bearings
  on the frame.

![Two side views of a cart axle. Left, Design A: the axle is clamped in the frame at its left end and the wheel at the right end turns on bearings in its hub. Right, Design B: the axle runs through two bearings mounted on the frame and the wheel is keyed to its right end. In both, the ground reaction pushes up on the wheel and a critical section A is marked on the axle just inboard of the wheel](figures/hw8-p4-cart-axles.png)

- **a.** For each design, sketch the bending stress at one point on the
   surface at section A against time, over a few bumps.
- **b.** For each design, compute $\sigma_a$ and $\sigma_m$ at section A.
   For Design B, take $\sigma_m = 0$ and the alternating stress at the
   largest moment, 60 N·m.
- **c.** Compute the modified Goodman factor of safety for each design.
- **d.** Which design do you choose? In one sentence, say which of the two
   the Meudon locomotive axle of L24 was, and what that did to its bending
   stress.

*Source: original problem, in the style of Shigley's fluctuating-stress
examples, [§6-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4), p. 337, and [§6-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4), p. 339.*

<p><iframe style="width: 768px; height: 472px; max-width: 100%;" title="Animation for Problem 4: the garden cart's wheel carried two ways, Design A and Design B" data-media-type="video" src="" loading="lazy" allowfullscreen="allowfullscreen" allow="fullscreen"></iframe></p>

*Animation (46 s, no sound): a garden cart, then Design A and Design B side by side over the same bumps, with one point on the axle's surface at section A. Drawn for this course with CadQuery and PyVista; the cart is illustrative. Shigley [§6-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4), p. 337, and [§6-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4), p. 339.*

## Problem 5: Miner's rule: BMX race axle (25 pts)

A BMX race bike's rear axle is machined AISI 1045 CD, with $S_e = 220$ MPa at
its critical section and $S_{ut} = 630$ MPa. A typical **race weekend** loads
it in three blocks. The amplitudes below are already the **equivalent fully
reversed** amplitudes $\sigma_{ar}$ at that section, with the notch and the
mean stress folded in (Shigley [Eq. (6-59)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/262[data-uuid-416f3b4bb7894e4e93d598368f83a8ad]!/4/2[data-uuid-3084225d268c4ea9afd2944a0c8839fc]/12[data-uuid-3af266707e3f4ed8a885e6db8d60f54d]/8[data-uuid-b10b55e9cd4d4129839b72a7a3132397]/2[data-uuid-efbec274d27449c6add9264a1fb900da]/2[data-uuid-32e7d7bcb8664b0b9f4b9457012d397a]/2/2/4[data-uuid-96501fc15f184eefb7f88096be101ed4]), p. 355), so they go
straight onto the S-N line:

| Block | Equivalent fully reversed amplitude | Cycles per weekend |
|---|---:|---:|
| Jump landings | 400 MPa | 200 |
| Rhythm-section hits | 300 MPa | 1,000 |
| Chain pull while pedaling | 180 MPa | 50,000 |

**Work this problem in the full structured template** (*Given / Find /
Sketch / Assumptions / Equations / Solve / Sanity check*).

- **a.** Compute the S-N constants $a$ and $b$ (Shigley
   [Eqs. (6-13) and (6-14)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4/2[data-uuid-0867af5a922b4ff1b3baf6e3af17aa1c]/18[data-uuid-61070d938d374d23847385765420bc13]/10[data-uuid-45096c2669a14febb63defee9d49245d]/2[data-uuid-85ac956f6c5a4fc3af8f8c13a3d96ddb]/2[data-uuid-cf6a6dae7ec64808a652309aae5292a7]/2/2/4[data-uuid-5888f897820049c985a687332154df26]), p. 319), then the life $N$ at each
   amplitude that causes damage. Which block causes no damage in this model,
   and why?
- **b.** Use Miner's rule to compute the damage accumulated per race weekend.
- **c.** Estimate how many race weekends the axle lasts, and recommend, in
   one sentence tied to your number, an inspection or replacement interval.

*Source: original problem, in the style of the cumulative-damage examples of
Shigley [§6-17](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4), p. 363; the Aloha Airlines Flight 243 case study
of L25 is the reason part (c) asks for an inspection interval rather than a
life.*

<p><iframe style="width: 768px; height: 472px; max-width: 100%;" title="Animation for Problem 5: the BMX rear axle and the three loading blocks of a race weekend" data-media-type="video" src="" loading="lazy" allowfullscreen="allowfullscreen" allow="fullscreen"></iframe></p>

*Animation (43 s, no sound): a BMX rear wheel, its axle clamped in the dropouts while the hub turns on bearings round it, and the three loading blocks of a race weekend. The critical section is drawn on the drive side, between the hub's bearing and the dropout. Drawn for this course with CadQuery and PyVista; the bike is illustrative. Shigley [§6-17](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4), p. 363.*

## Instructor materials



---

## Problem-solving reference sheets

In general, homework and the checklists you self-grade against follow
the principles of the BYU structured problem-solving format (see links
below), though only one problem per homework (Problem 5 here) requires
the full SAFER template.

- Real-world problem solving, overview
- The SAFER method
- Worked example, problem solving with DSEC
