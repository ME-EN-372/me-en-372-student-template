# Homework 12: Bolted Joints and Buckling

**Homework 11 and Homework 12 are now one set, due Friday, December 4 at
5:00 pm**, so nothing is due during the Exam 2 window (Wednesday, November 18
to Saturday, November 21) or over Thanksgiving. If you already started
Homework 11, that work carries over: its Problems 2, 3 and 4 are Problems 1, 2
and 3 here, with the same data and questions. Its Problems 1 and 5 are
dropped.

**Covers:** bolted joints (Shigley [Ch. 8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/298[data-uuid-ef209e955267483f95e03c3031d470a9]!/4)),
L33 on Wednesday, November 18 and L34 on Friday, November 20, starting from
the torque and preload relation of L31: Problem 1 is joint stiffness and how a
preloaded joint shares an external load, Problem 2 is bolt fatigue, and
Problem 3 is eccentric shear on a bolt pattern. Then buckling (Shigley
[Ch. 4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/164[data-uuid-ee61bd98efdd41e19eec3e781557ff76]!/4)):
Euler columns and end conditions (L36, Monday, November 30) in Problems 4 and
5, Johnson columns and eccentric loading (L37, Wednesday, December 2) in
Problem 6, and buckling design (L38, Friday, December 4) in Problem 7.

**Length:** 7 problems, **100 points**, targeted at **about 85 minutes** of
work. The minutes beside each problem are the pace the exams expect for a
problem of that size, with the course equation sheet beside you.

**Equations:** every relation this set needs is on the
course equation sheet:
its section for Lectures 31, 33 and 34 (bolted joints and bolt patterns) for
Problems 1 to 3, and its section for Lectures 36 to 38 (buckling) for
Problems 4 to 7.

**Format expectations (the standard homework rhythm):**

- Work **Problem 7 in the full BYU ME structured problem-solving template**:
  *Given / Find / Sketch / Assumptions / Equations / Solve / Sanity check*.
- For Problems 1 to 6 an abbreviated format is fine, but every problem must
  include at minimum: a **sketch** (the joint or the bolt pattern with its
  load, or the column with its end conditions and load), the **governing
  equations named symbolically before numbers go in**, and a **boxed
  numerical answer with units**. In Problem 2 the sketch is the Goodman
  diagram with the preload point and the load line marked.
- Every row of the self-grading checklist asks for something this page asks
  for. If a row surprises you, the wording here is what is wrong, so say so.
- Self-grading: the solution guide opens on Canvas at 8:00 am on Monday,
  December 7, inside HW12: Self-Grade &
  Corrections,
  where you grade your own work against its checklists and enter your score by
  11:59 pm on Thursday, December 10. Corrections are optional: they earn back
  the same share of your missed points as you earned in the first place, so 70
  earns back up to 70% of the 30 you missed, up to 91, and 50 earns back up to
  50% of the 50 you missed, up to 75.

**Reference data** (the same values used on the exams). The letter $C$ means
two different things in this set, as it does in Shigley: in Problems 1 to 3 it
is the joint constant, and in Problems 4 to 7 the end-condition constant.

*Bolted joints, Problems 1 to 3:*

- Tensile-stress area of a metric coarse thread, Shigley Table 8-1
  ([§8-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4),
  p. 434): M10 × 1.5, $A_t = 58.0\ \text{mm}^2$.
- Property class 8.8, the course values: proof strength $S_p = 600$ MPa,
  $S_y = 660$ MPa, $S_{ut} = 830$ MPa. Shigley Table 8-11
  ([§8-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4),
  pp. 455 to 458) lists these for class 8.8 in sizes M16 to M36 only; every
  bolt in this set is an M8 or an M10, and the lectures use the same values
  for an M12. Use them so everyone gets the same answers.
- Fully corrected endurance strength of rolled-thread class 8.8 bolts, the
  course value $S_e = 129$ MPa. Shigley Table 8-17
  ([§8-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4),
  p. 468) lists it for M16 to M36. The thread's fatigue stress-concentration
  factor is already inside it.
- Torque and preload,
  [Eq. (8-27)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4/2[data-uuid-3a72b81299074d3dbd3078dd0cbe01e6]/36[data-uuid-2ad926c3c24543b0a5b8c75205cc1072]/2[data-uuid-0151f84dcc754af195498f7fb6e5efe5]/2[data-uuid-a29a00d0309b4f59ac91a2abddea8619]/2/2/4[data-uuid-f897bc372d97443d80e77dd3e9f5a87f]),
  §8-8, p. 461: $T = K F_i d$, with torque coefficient $K = 0.2$ unless a
  problem says otherwise.
- Joint constant $C = k_b/(k_b + k_m)$. While the faces stay in contact,
  [Eqs. (8-24)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4/2[data-uuid-80f0dd82b057494bb790c844ac4f63cb]/52[data-uuid-337fc058e5d34d0b810ef16bda96b810]/15:73[ber%2Cs.])
  and
  [(8-25)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4/2[data-uuid-80f0dd82b057494bb790c844ac4f63cb]/56[data-uuid-4daf97ea3e6f45f88a680e885c0591ca]/11:94[the%2C%20me]),
  §8-7, p. 459: bolt force $F_b = CP + F_i$ and member force
  $F_m = (1 - C)P - F_i$, negative while the members are in compression.
  The faces part at $P_0 = F_i/(1 - C)$.
- Factor of safety against separation,
  [Eq. (8-30)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4/2[data-uuid-a0a3c0f73d624214b7287ff7ac95729a]/38[data-uuid-0033fcc21094408090f9f20308cf1c22]/2[data-uuid-c4f79864a267494cb1f231dbfec3ddc7]/2[data-uuid-f2d30c51c3ca4c9486ad2d1aeaf013fa]/2/2/4[data-uuid-2b05d24e3fde43feb28e85891d545373]),
  §8-9, p. 464: $n_0 = F_i/[P(1 - C)]$.
- Bolt fatigue under an external load cycling from 0 to $P$,
  [Eqs. (8-35)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4/2[data-uuid-d0960666201348d7817c0aa90b378872]/22[data-uuid-e1562c0fbbdb4ddbb729034ed8f0057e]/2[data-uuid-08a75a414158479d8eff31b5658d3c13]/2[data-uuid-5f5688a2fca0434a903f8adcc7b44e0a]/2/2/4[data-uuid-fc6a7ab7a7b1434da9dc3ec57a800d88]),
  [(8-36)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4/2[data-uuid-d0960666201348d7817c0aa90b378872]/26[data-uuid-45f17fa19b5b4fec8dd4283e52b6d7b2]/2[data-uuid-b5af215afce14c59b054ed5912d8a9a2]/2[data-uuid-66777f5bdd824bac8faf30bc754d57a1]/2/2/4[data-uuid-25c61f1a58ac4a7d8ea55a16e2342bd8])
  and
  [(8-38)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4/2[data-uuid-d0960666201348d7817c0aa90b378872]/50[data-uuid-bc4434c3ffa346d78b0a37f0a0276fc0]/2[data-uuid-a4f9648d8fcd4ff1b52b7932b3e8c67c]/2[data-uuid-3a7e24969adb40049742614dfb610874]/2/2/4[data-uuid-584a65a8037846c8b1c8c8b703950032]),
  §8-11, p. 469: $\sigma_a = CP/(2A_t)$, $\sigma_i = F_i/A_t$,
  $\sigma_m = \sigma_a + \sigma_i$, and the Goodman factor measured along the
  load line from the preload point,
  $n_f = \dfrac{S_e(S_{ut} - \sigma_i)}{S_{ut}\sigma_a + S_e(\sigma_m - \sigma_i)}$.
- Bolt pattern in eccentric shear
  ([§8-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4),
  p. 475): primary shear $F' = V/n$ for $n$ equal bolts, and secondary shear
  $F''_n = M r_n / \sum r^2$ about the centroid of the pattern
  ([Eq. (8-57)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4/2[data-uuid-5c87a3e2ecda4f0cb8c537ce1bf8036f]/52[data-uuid-d8e6817476124ac281b8d07a2037c38f]/36[data-uuid-ccb87419f8eb4c6f96c4959ef0fb0c2e]/2[data-uuid-15c7a7e2dc634e59b8ce4b2d83ca6d65]/2[data-uuid-f711905cfdad46a18768f7cd35900d38]/2/2/4[data-uuid-e8d3c17be6604ddf96e5dc4069d4a25e]),
  p. 480), perpendicular to the radius $r_n$ of bolt $n$.

*Columns, Problems 4 to 7:*

- Steel: $E = 207$ GPa (Shigley
  [Table A-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4),
  Appendix A). AISI 1018 hot-rolled: $S_y = 220$ MPa (Shigley
  [Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]),
  p. 1074).
- Aluminum 6061-T6 (Problem 5): $E = 71.7$ GPa (Shigley Table A-5, all aluminum alloys), $S_y = 276$ MPa (the Aluminum Association's typical value for 6061-T6, which Shigley's tables do not list).
- Rigid PVC (Problem 4): $E = 3.0$ GPa, compressive strength about 50 MPa.
- Notation is Shigley's and the Week 14 presentations': $l$ is the column
  length, $k = \sqrt{I/A}$ the radius of gyration, $l/k$ the slenderness
  ratio, and $C$ the end-condition constant. Many other texts write the same
  load with an effective-length factor $K = 1/\sqrt{C}$ as
  $P_{cr} = \pi^2EI/(Kl)^2$ and the slenderness ratio as $KL/r$. Either form
  earns full credit.
- Euler column, Shigley
  [Eq. (4-43)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/14[data-uuid-a9082390a4434048aa251c70827e7936]/2[data-uuid-78ba70082b8e4cb383408c8f93a520d0]/2[data-uuid-a8f91e16043640519902c3b896b43ba1]/2/2/4[data-uuid-0d0719d3792b480fb23c7ea35f8e7d81]),
  p. 218, and
  [Eq. (4-44)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/22[data-uuid-85f642aa9846453d857e4160e38927f3]/2[data-uuid-1a38f635fe614c73b799ea344f7547e1]/2[data-uuid-fe3b5d3bcadb43fcae649cb0d8aedada]/2/2/4[data-uuid-0713c364f6384f168561a0e59ff9107e]),
  p. 219:
  $P_{cr} = \dfrac{C\pi^2EI}{l^2}$, or per unit area
  $\dfrac{P_{cr}}{A} = \dfrac{C\pi^2E}{(l/k)^2}$.
- End-condition constants $C$, Shigley Table 4-3
  ([§4-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4),
  p. 219):

  | Ends | Theoretical | Conservative | Recommended |
  |---|---:|---:|---:|
  | Fixed-free | 1/4 | 1/4 | 1/4 |
  | Rounded-rounded (pinned) | 1 | 1 | 1 |
  | Fixed-rounded | 2 | 1 | 1.2 |
  | Fixed-fixed | 4 | 1 | 1.2 |
- Euler-Johnson transition, Shigley
  [Eq. (4-45)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/52[data-uuid-61c9bbdca4094222892c484067966d9a]/6[data-uuid-615b5d1ebf2e412a98fc2c0385960fcc]/8[data-uuid-9fa63b8decaf4c25812f97695293f465]/3:0[%2C%20yi]),
  p. 221: $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2CE}{S_y}\right)^{1/2}$.
  Use Euler when $l/k$ is above it and Johnson when it is below.
- Johnson (intermediate) column, Shigley
  [Eq. (4-48)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4/2[data-uuid-2ccc8f19042244cd88eef2e9958e2287]/20[data-uuid-ac7ac53fff25492ea4511c75bed86ae0]/6[data-uuid-5a04038bcbec49548dfa2dcc21527450]/10[data-uuid-c4842e97aaf8463cad2ca993ce9ecef5]/2[data-uuid-d0be5ed4c24040e19957f7293a59c25a]/2[data-uuid-867c04ceabff426aaee2aa415c2c5a82]/2/2/4[data-uuid-1a85d70b3ccd49e08c6976436ed7b5fd]),
  p. 222:
  $\dfrac{P_{cr}}{A} = S_y - \left(\dfrac{S_y\,l}{2\pi k}\right)^2\dfrac{1}{CE}$.
- Eccentric load (Problem 6), the secant formula for the largest compressive
  stress, Shigley
  [Eq. (4-53)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4/4[data-uuid-35f121b1e0b940c49cf1e9bd1c419a0a]/32[data-uuid-6145660d430f4b93a090b1b286c1b9e6]/2[data-uuid-59281cd144e24613b7cec69b16886195]/2[data-uuid-9c1580010f2743358dcb8e284111058b]/2/2/4[data-uuid-1f2c1b8404044796b206ccacbfaf939b]),
  p. 223, for pinned ends:
  $\sigma_c = \dfrac{P}{A}\left[1 + \dfrac{ec}{k^2}\sec\left(\dfrac{l}{2k}\sqrt{\dfrac{P}{AE}}\right)\right]$,
  where $e$ is the eccentricity, $c$ the distance from the centroid to the
  outer fiber, and the angle is in radians.

**Worked examples in Shigley for this set** (optional; each link opens the
online reader at that section, and the section and page work in any copy):

- Problem 1, a preloaded joint under an external load: Example 8-4 in
  [§8-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4),
  from p. 464.
- Problem 2, bolt fatigue: Example 8-5 in
  [§8-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4),
  from p. 468.
- Problem 3, a bolt pattern in eccentric shear: Examples 8-6 and 8-7 in
  [§8-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4),
  from p. 475.
- Problems 4 to 7: [§4-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4),
  p. 218, long columns (Problems 4, 5 and 7, with the round-column design
  equation,
  [Eq. (4-46)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/52[data-uuid-61c9bbdca4094222892c484067966d9a]/8[data-uuid-21a39b992640480abc1c417faa3b0960]/12[data-uuid-a02e4c2b892644a6be511d2f05059c85]/2[data-uuid-22355ed5e7fa4e84a65c521165061878]/2[data-uuid-c6e93766ece34de1a06272476e724175]/2/2/4[data-uuid-6e38bfaaf78c4f09aa93666782e16c74]),
  p. 221, for Problem 7);
  [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4),
  p. 221, intermediate columns (Problem 6); and
  [§4-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4),
  p. 223, eccentric loading, with worked Examples 4-16 to 4-19 (Problem 6,
  part d).

---

## Problem 1: Joint stiffness and load sharing: hanging-chair bracket (12 pts, ~10 min)

A hanging egg chair hangs from the steel arm of its free-standing stand, by a
steel hook bracket clamped to the underside of the arm with **two M10 × 1.5
class 8.8 through bolts and nuts** ($A_t = 58.0\ \text{mm}^2$ each). Each
bolt is torqued to **T = 30 N·m** ($K = 0.2$). Joint stiffnesses, per bolt:
**$k_b$ = 200 MN/m** and **$k_m$ = 600 MN/m**. The worst-case external
tensile load on the joint (occupant plus swinging) is **3.2 kN total**,
shared equally, so **P = 1.6 kN per bolt**.

![A hook bracket clamped to the underside of the steel arm of a hanging-chair stand by two M10 through bolts with nuts on top of the arm, a hanging chair load of 3.2 kN total on the bracket eye, 1.6 kN per bolt, and the per-bolt stiffnesses of bolt and clamped members, 200 and 600 MN/m](figures/hw11-p2-chair-bracket.png)

- **a.** Sketch the joint, then compute the preload $F_i$ per bolt from the
   wrench torque.
- **b.** Compute the joint constant $C$. Which carries most of an external
   load increment, the bolt or the clamped members?
- **c.** At P = 1.6 kN per bolt, compute the bolt force $F_b$ and the member
   force $F_m$. Is the joint still clamped?
- **d.** Compute the external load per bolt $P_0$ that would just separate the
   joint, and the factor of safety against separation $n_0$ at the working
   load.

*Source: original problem, in the style of the preloaded tension joints of
Shigley [§8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4),
p. 459, and [§8-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4),
p. 464; the instrumented
[bolted-joint clamping demo](../../../bolted-joint-clamping/)
(Activity 5.2).*

## Problem 2: Bolt fatigue: the same bracket, swinging (12 pts, ~12 min)

The chair of Problem 1 swings, so each bolt sees an **external load cycling
from 0 to 1.6 kN** every few seconds, millions of cycles over the bracket's
life. Use $S_e = 129$ MPa and $S_{ut} = 830$ MPa (the course values in the
reference data), with $F_i$ and $C$ from Problem 1.

- **a.** Compute the preload stress $\sigma_i$ and the alternating stress
   $\sigma_a$ in the bolt. Write both equations symbolically first; note the
   factor $C$ and the factor 2 in $\sigma_a$.
- **b.** Sketch the Goodman diagram with the preload point and the load line,
   and compute the fatigue factor of safety $n_f$ from Eq. (8-38).
- **c.** Suppose the nut works loose until the preload is essentially zero.
   The faces now open under every load cycle and the bolt carries the whole
   load, so model it with $C = 1$. Compute the new $\sigma_a$ and the factor
   by which it rose. With the preload gone the cycle runs from 0 to $P$, so
   $\sigma_m = \sigma_a$; run the Goodman check,
   $n = 1/(\sigma_a/S_e + \sigma_m/S_{ut})$, which is Eq. (8-38) with
   $\sigma_i = 0$. Does this model predict that the loose bolt fails? Then
   name two effects of a loose joint that this calculation does not model,
   and say what each does to fatigue life.

*Source: original problem, in the style of the bolt-fatigue examples of
Shigley [§8-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4),
p. 468; the preloaded-bolt lesson of L33 and L34 and the course
[everyday-examples guide, §9](../../../everyday-examples/#sec-9).*

## Problem 3: Bolt pattern: lumber-rack arm (19 pts, ~15 min)

A garage lumber rack is built from vertical steel posts with flat-bar steel
arms. Each arm is bolted flat against the side face of a post by **four M8
bolts** in a square pattern, **100 mm × 100 mm**, and projects from the post
in its own plane. The lumber stacked on one arm weighs **P = 2.0 kN** (about
200 kg), and its resultant acts straight down, in the plane of the arm, at a
horizontal distance **e = 200 mm** from the centroid of the bolt group. The
bolts are class 8.8 ($S_y = 660$ MPa, the course value) and the **8 mm
shank**, not the thread, lies in the shear plane.

![Face view of a flat-bar arm bolted to the side face of a vertical steel post with four bolts in a 100 mm by 100 mm square pattern around centroid G, the arm projecting to the right, and a 2.0 kN downward lumber load applied on the arm 200 mm from G](figures/hw11-p4-bolt-pattern.png)

- **a.** Compute the primary (direct) shear force on each bolt.
- **b.** Compute the moment on the bolt group about its centroid and the
   secondary (moment-induced) shear force on each bolt.
- **c.** Sketch the primary and secondary shear vectors at each bolt, add
   them, and identify the critical bolt or bolts and the resultant force on
   them.
- **d.** Compute the shear stress in the critical bolt and its factor of
   safety against shear yield, with $S_{sy} = 0.577 S_y$
   ([Eq. (5-21)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/112[data-uuid-8288f8ffd5b0400d9dbf194a8634d8f6]/2[data-uuid-a60b3427a3f040b793f369ced5132e7a]/2[data-uuid-cffa4e6e093a4c78828c94686279f37a]/2/2/4[data-uuid-d0629302f1fb433d908c01472b23f84d]),
   §5-5, p. 264).

*Source: original problem, in the style of the eccentrically loaded bolt
groups of Shigley [§8-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4),
p. 475 (Example 8-7); the bolt-pattern part of L34.*

## Problem 4: Euler basics: the PVC pipe from the class demonstration (8 pts, ~5 min)

In the L36 demonstration on Monday, November 30, a length of 3/4 in
Schedule 40 PVC pipe is pushed end to end through a luggage scale until it
bows ([PVC pipe buckling](../../../pvc-pipe-buckling/)).
Take a **1.2 m** pipe with its ends pinned ($C = 1$). Section properties:
**$I = 1.55 \times 10^4$ mm⁴**, **$A = 215$ mm²**, and $E = 3.0$ GPa.

![The PVC pipe drawn as a pinned-pinned column, l = 1.2 m long, pushed at both ends by the load P that the luggage scale reads; the section view shows the three-quarter-inch Schedule 40 pipe ring, outside diameter 26.7 mm, with I = 1.55 times 10 to the fourth mm to the fourth, A = 215 square millimeters, and E = 3.0 GPa](figures/hw12-p1-pvc-pipe.png)

- **a.** Compute the radius of gyration $k$ and the slenderness ratio $l/k$.
- **b.** Compute the Euler critical load, in newtons and as the reading in
   kilograms on the luggage scale.
- **c.** Compute the axial stress at buckling, $P_{cr}/A$, compare it with the
   pipe's compressive strength of about 50 MPa, and state in one sentence what
   that comparison tells you about why this member fails.

*Source: in the style of the long-column problems of Shigley
[§4-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4),
p. 218 ([Eq. (4-43)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/14[data-uuid-a9082390a4434048aa251c70827e7936]/2[data-uuid-78ba70082b8e4cb383408c8f93a520d0]/2[data-uuid-a8f91e16043640519902c3b896b43ba1]/2/2/4[data-uuid-0d0719d3792b480fb23c7ea35f8e7d81])); the pipe is the one in the L36 demonstration, and
§5 of the everyday-examples guide
has more slender members that fail this way.*

## Problem 5: End conditions: a floor-to-ceiling cat-tree pole (15 pts, ~10 min)

A floor-to-ceiling cat tree stands on one aluminum tube (6061-T6) jacked
between the floor and the ceiling: length **$l = 2.4$ m**, outside diameter
**25 mm**, wall thickness **1.5 mm**. A spring in the foot presses the tube
against the ceiling with 300 N, and a 7 kg cat landing on the top platform
adds up to 150 N more, so the tube carries up to **$P = 450$ N** in
compression. Rubber pads at both ends grip the floor and the ceiling.

![Floor-to-ceiling cat-tree pole, 2.4 m long, between a hatched ceiling and floor, with a rubber pad at the top and a spring-loaded foot with a rubber pad at the bottom; the axial compressive load P, up to 450 N, pushes down on the top end and up on the bottom end; a section detail shows the 25 mm outside diameter aluminum 6061-T6 tube with a 1.5 mm wall](figures/hw12-p2-cat-pole.png)

- **a.** Compute $I$, $A$, $k$ and $l/k$, and show that with pinned ends
   ($C = 1$) the tube is an Euler column.
- **b.** Compute the critical load with pinned ends, and the factor of safety
   $n = P_{cr}/P$ at 450 N.
- **c.** If the pads held both ends fully fixed, what would the critical load
   be with the theoretical $C$ of Table 4-3? With Shigley's recommended $C$
   for fixed ends? The transition $(l/k)_1$ depends on $C$, so check that
   Euler still applies in each case.
- **d.** In one or two sentences: which $C$ should the maker use to rate this
   pole, and what factor of safety does that give at 450 N?

*Source: in the style of the end-condition problems of Shigley
[§4-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4),
pp. 218 to 219 ([Eq. (4-43)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/14[data-uuid-a9082390a4434048aa251c70827e7936]/2[data-uuid-78ba70082b8e4cb383408c8f93a520d0]/2[data-uuid-a8f91e16043640519902c3b896b43ba1]/2/2/4[data-uuid-0d0719d3792b480fb23c7ea35f8e7d81]) and Table 4-3), and of the four ruler grips in L37;
a tension-rod shower caddy or a spring-loaded curtain rod is the same column.*

## Problem 6: Johnson column: a basement jack post (15 pts, ~12 min)

An adjustable steel jack post (a lally column) props up a sagging basement
beam. It is a steel tube, **outside diameter 76 mm, wall 3 mm**, length
**$l = 2.4$ m**, ends pinned ($C = 1$), AISI 1018 hot-rolled
($S_y = 220$ MPa, $E = 207$ GPa). The manufacturer rates the post at
**30 kN**.

![Basement jack post: a vertical steel tube between the slab and a sagging beam, 2.4 m long with pinned ends, carrying the beam load P at the 30 kN rating; the load line sits e = 15 mm off the post axis, drawn larger than scale; a section detail shows the 76 mm outside diameter AISI 1018 hot-rolled tube with a 3 mm wall](figures/hw12-p3-jack-post.png)

- **a.** Compute $I$, $A$, $k$ and $l/k$, and compare $l/k$ with the transition
   $(l/k)_1$ for this steel. Which formula governs?
- **b.** Compute the critical load from the governing formula, and the factor
   of safety at the 30 kN rating.
- **c.** Compute what the Euler formula would predict for this post, and the
   percentage by which it is higher than the governing value. In one sentence:
   physically, why does Euler overpredict here?
- **d.** The beam bears on the top plate **15 mm** off the post's axis. Use the
   secant formula, [Eq. (4-53)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4/4[data-uuid-35f121b1e0b940c49cf1e9bd1c419a0a]/32[data-uuid-6145660d430f4b93a090b1b286c1b9e6]/2[data-uuid-59281cd144e24613b7cec69b16886195]/2[data-uuid-9c1580010f2743358dcb8e284111058b]/2/2/4[data-uuid-1f2c1b8404044796b206ccacbfaf939b]), to find the largest compressive stress in the
   post at the 30 kN rating, and compare it with the centric stress $P/A$. In
   one sentence: what does the offset do to the post's margin?

*Source: in the style of the intermediate-column problems of Shigley
[§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4),
p. 221 ([Eq. (4-48)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4/2[data-uuid-2ccc8f19042244cd88eef2e9958e2287]/20[data-uuid-ac7ac53fff25492ea4511c75bed86ae0]/6[data-uuid-5a04038bcbec49548dfa2dcc21527450]/10[data-uuid-c4842e97aaf8463cad2ca993ce9ecef5]/2[data-uuid-d0be5ed4c24040e19957f7293a59c25a]/2[data-uuid-867c04ceabff426aaee2aa415c2c5a82]/2/2/4[data-uuid-1a85d70b3ccd49e08c6976436ed7b5fd]), p. 222), and the eccentric-column problems of
[§4-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4),
p. 223 ([Eq. (4-53)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4/4[data-uuid-35f121b1e0b940c49cf1e9bd1c419a0a]/32[data-uuid-6145660d430f4b93a090b1b286c1b9e6]/2[data-uuid-59281cd144e24613b7cec69b16886195]/2[data-uuid-9c1580010f2743358dcb8e284111058b]/2/2/4[data-uuid-1f2c1b8404044796b206ccacbfaf939b])); the post proportions are those of common adjustable
steel columns.*

## Problem 7: Buckling design: a replacement workbench leg (19 pts, ~20 min)

A heavy-duty folding workbench needs a replacement rear leg: a **solid
round steel rod** of AISI 1018 hot-rolled ($E = 207$ GPa,
$S_y = 220$ MPa), length **$l = 700$ mm**, pinned at both ends by its
fold-out pivots ($C = 1$). The worst-case leg load (the full rated load,
placed unevenly, with someone sitting on the corner) is **$P = 4.0$ kN**,
and the design factor against buckling is **$n_d = 3$**. Round bar is
stocked in diameters of 12, 14, 15, 16, 18 and 20 mm.
**Work this problem in the full structured template** (*Given / Find /
Sketch / Assumptions / Equations / Solve / Sanity check*).

![Workbench leg modeled as a pinned-pinned solid round steel column, l = 700 mm long, carrying the design load P = 4.0 kN with design factor n d = 3, with the unknown rod diameter d called out on the AISI 1018 hot-rolled section](figures/hw12-p5-bench-leg.png)

- **a.** Solve the Euler equation for the required diameter $d$
   symbolically, then evaluate it with $P_{cr} = n_d P$.
- **b.** Select the smallest stocked diameter that meets the design factor,
   and compute its critical load and actual factor of safety.
- **c.** Check that Euler applies: compute $l/k$ for the bar you selected and
   compare it with $(l/k)_1$ for 1018 hot-rolled.
- **d.** Compute the direct compressive stress $P/A$ and compare it with
   $S_y$. In one sentence: which failure mode governs this leg, and how do you
   know?

*Source: in the style of the round-column design problems of Shigley
[§4-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4),
p. 218 (the design equation for a round column, [Eq. (4-46)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/52[data-uuid-61c9bbdca4094222892c484067966d9a]/8[data-uuid-21a39b992640480abc1c417faa3b0960]/12[data-uuid-a02e4c2b892644a6be511d2f05059c85]/2[data-uuid-22355ed5e7fa4e84a65c521165061878]/2[data-uuid-c6e93766ece34de1a06272476e724175]/2/2/4[data-uuid-6e38bfaaf78c4f09aa93666782e16c74]), is on p. 221),
following the procedure of L38.*

---

## Problem-solving reference sheets

In general, homework and the checklists you self-grade against follow
the principles of the BYU structured problem-solving format (see links
below), though only one problem per homework (Problem 7 here) requires
the full SAFER template.

- Real-world problem solving, overview
- The SAFER method
- Worked example, problem solving with DSEC
