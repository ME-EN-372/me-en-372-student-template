# Exam 2 practice exam key

For the [Exam 2 practice exam](exam-2-practice.md). Each assumption quotes the
sentence of the problem that allows it, and every number is recomputed by
[check_exams.py](checks/check_exams.py). Small differences from rounding
(2.21 against 2.22) are not errors; a factor of 2 usually points to a
diametral interference used as a radial one, or a radius used for a
diameter.

## Part A

**A1: (d).** In pure torsion the in-plane principal stresses are
$\sigma_A = \tau$ and $\sigma_B = -\tau$. Distortion energy:
$\sigma' = (\tau^2 + \tau^2 + \tau^2)^{1/2} = \sqrt{3}\,\tau$, so
$n = S_y/(\sqrt{3}\,\tau)$. Maximum shear stress: $\sigma_1 - \sigma_3 = 2\tau$,
so $n = S_y/(2\tau)$. The ratio is $2/\sqrt{3} = 1.15$
([§5-4, p. 259][S5-4]; [§5-5, p. 261][S5-5]). Choice (a), 0.58, is
$1/\sqrt{3}$, the distortion-energy ratio $S_{sy}/S_y$ rather than a ratio
of factors of safety, and (b) is the ratio upside down.

**A2: (b).** With $\sigma_A \ge 0 \ge \sigma_B$:
$1/n = \sigma_A/S_{ut} - \sigma_B/S_{uc} = 60/200 - (-120)/750 = 0.300 + 0.160 = 0.460$,
so $n = 2.17$ ([§5-9, p. 275][S5-9]). Choice (a) uses $S_{ut}$ for both
terms, (c) is $S_{ut}/\sigma_A$, and (d) loses the sign of $\sigma_B$.

**A3: (a).** $1/n_f = \sigma_a/S_e + \sigma_m/S_{ut} = 50/200 + 50/600 = 0.250 + 0.083 = 0.333$,
so $n_f = 3.0$ ([§6-13, p. 345][S6-13]). Choice (b), $S_e/\sigma_a$, leaves
out the midrange stress; (c), $S_{ut}/(\sigma_a + \sigma_m)$, treats the
peak of the cycle as a static stress; (d), $S_{ut}/\sigma_m$, leaves out
the alternating stress.

**A4: (d).** A ground surface has a larger surface factor $k_a$ than a
machined one. A larger diameter lowers the size factor $k_b$, a reliability
of 99 percent gives a reliability factor $k_e$ below 1, and a high
temperature gives a temperature factor $k_d$ below 1
([§6-9, p. 321][S6-9]).

**A5: (c).** $D = \sum n_i/N_i = 2 \times 10^4/10^5 + 10^5/(5 \times 10^5) = 0.2 + 0.2 = 0.4$.
The remaining $1 - 0.4 = 0.6$ of the life at the first amplitude is
$0.6 \times 10^5 = 6 \times 10^4$ cycles ([§6-17, p. 363][S6-17]).

**A6: (b).** $r_i/t = 200/5 = 40$, so the wall is thin.
$\sigma_t = p d_i/(2t) = 2(400)/(2 \times 5) = 80$ MPa,
$\sigma_l = p d_i/(4t) = 40$ MPa, and $\sigma_r = 0$ at the outside
surface, so $\sigma_1 = 80$, $\sigma_2 = 40$ and $\sigma_3 = 0$ MPa, and
$\tau_{\max} = (\sigma_1 - \sigma_3)/2 = 40$ MPa
([§3-14, p. 138][S3-14]; [§3-7, p. 109][S3-7]). Choice (a),
$(\sigma_t - \sigma_l)/2$, is the largest shear in the plane of the wall
and misses the third principal stress.

**A7: (a).** The neutral axis of a curved beam lies a distance
$e = r_c - r_n$ from the centroid, toward the center of curvature
([§3-18, p. 146][S3-18]).

**A8: (c).** The interface pressure $p$ is proportional to the radial
interference $\delta$, and the torque the fit carries,
$T = (\pi/2) f p l d^2$, is proportional to $p$
([§3-16, p. 144][S3-16]; [§7-8, p. 418][S7-8]).

## B1. Solar-panel post

**Answer:** the critical points are on the surface at the base, on the
faces toward and away from the wind. At the tension point
$\sigma_x = 141.5$ MPa and $\tau_{xy} = 21.2$ MPa, so $\sigma_1 = 144.6$,
$\sigma_2 = 0$ and $\sigma_3 = -3.1$ MPa, and the largest shear stress is
73.9 MPa. The factor of safety is **1.69** by maximum shear stress and
**1.71** by distortion energy. A post **68.1 mm** in diameter would give
2.5 by distortion energy.

**Assumptions.**

- Support: "treat the post as fixed at its base".
- Load: "the wind pushes on the panel with a resultant force of 1.5 kN,
  horizontal and perpendicular to the face of the panel", acting "2.0 m
  above the base and 0.6 m to the side of the post's axis".
- No weights: "Leave out the weights of the panel and the post."
- Ductile, one static load, no notch given, so no stress-concentration
  factor: "For the steel, $S_y = 250$ MPa."

**Solution.**

1. Loads at the base, from a free body of the post and panel above it:
   shear force $V = 1.5$ kN, bending moment
   $M = (1.5\ \text{kN})(2.0\ \text{m}) = 3.0\ \text{kN m}$, and torque
   $T = (1.5\ \text{kN})(0.6\ \text{m}) = 0.90\ \text{kN m}$.
2. Critical point: the bending stress is largest at the two surface points
   farthest from the bending axis, on the faces toward and away from the
   wind; the torsional shear stress is the same everywhere on the surface;
   the transverse shear stress is zero at those two points. The face toward
   the wind is in tension; the other has the same magnitudes in
   compression, which gives the same $\sigma_1 - \sigma_3$ and the same
   $\sigma'$, so for a ductile steel the two points are equally critical.
   The tension point is worked below.
3. $\sigma_x = \dfrac{32M}{\pi d^3} = \dfrac{32(3.0 \times 10^6\ \text{N mm})}{\pi (60\ \text{mm})^3} = 141.5\ \text{MPa}$.
4. $\tau_{xy} = \dfrac{16T}{\pi d^3} = \dfrac{16(0.90 \times 10^6\ \text{N mm})}{\pi (60\ \text{mm})^3} = 21.2\ \text{MPa}$.
5. Mohr's circle ([§3-6, p. 102][S3-6]): $C = \sigma_x/2 = 70.7$ MPa and
   $R = \sqrt{70.7^2 + 21.2^2} = 73.9$ MPa, so $\sigma_A = C + R = 144.6$
   MPa and $\sigma_B = C - R = -3.1$ MPa. The free surface carries no
   normal stress, so the three principal stresses are $\sigma_1 = 144.6$,
   $\sigma_2 = 0$ and $\sigma_3 = -3.1$ MPa ([§3-7, p. 109][S3-7]).
6. $\tau_{\max} = (\sigma_1 - \sigma_3)/2 = 73.9$ MPa, equal to $R$ here
   because $\sigma_A$ and $\sigma_B$ have opposite signs.
7. Maximum shear stress ([§5-4, p. 259][S5-4]):
   $n = \dfrac{S_y}{\sigma_1 - \sigma_3} = \dfrac{250}{147.7} = 1.69$.
8. Distortion energy ([§5-5, p. 261][S5-5]):
   $\sigma' = \sqrt{\sigma_x^2 + 3\tau_{xy}^2} = \sqrt{141.5^2 + 3(21.2)^2} = 146.2$ MPa,
   and $n = S_y/\sigma' = 250/146.2 = 1.71$.
9. Distortion energy is the better estimate of yielding in a ductile steel
   and maximum shear stress the conservative one. They differ by 1 percent
   here because the stress state is close to uniaxial.
10. Both stresses vary as $1/d^3$, so $n$ varies as $d^3$:
    $d = 60\ \text{mm} \times (2.5/1.71)^{1/3} = 68.1$ mm.

**Sanity check.** $\sigma'/\sigma_x = \sqrt{1 + 3(21.2/141.5)^2} = 1.03$:
the torque adds little. At the two points on the bending axis there is no
bending stress and $\tau = 16T/(\pi d^3) + 4V/(3A) = 21.2 + 0.7 = 21.9$ MPa,
so $\sigma' = \sqrt{3}(21.9) = 38.0$ MPa, far below the critical points.
Units: $\text{N mm}/\text{mm}^3 = \text{MPa}$.

## B2. Cast-iron mill shaft

**Answer:** at the fillet $\sigma_x = \pm 140.8$ MPa and
$\tau_{xy} = 39.1$ MPa. On the tension side $\sigma_A = 150.9$ and
$\sigma_B = -10.1$ MPa, and modified Mohr gives **1.39**; on the
compression side $\sigma_A = 10.1$ and $\sigma_B = -150.9$ MPa, and it gives
4.24. The tension side is critical, where Coulomb-Mohr gives **1.37**. For a
ductile steel, $K_t$ would usually be left out under this single load,
because the fillet root yields locally and passes load to the material
around it.

**Assumptions.**

- Brittle theories: "gray cast iron", with "$S_{ut} = 210$ MPa and
  $S_{uc} = 750$ MPa": unequal strengths and no yield strength.
- One static load: "the operator leans on the crank once".
- Stress concentration applied: "$K_t = 1.8$ in bending and
  $K_{ts} = 1.5$ in torsion; apply both." A brittle part takes the full
  factor, as L19 shows. Shigley ([§5-2, p. 257][S5-2]) notes that the
  graphite flakes in gray iron already lower its measured strength, so the
  book allows the factors to be left out for gray iron; applying them is
  the conservative choice.
- "Leave out transverse shear."

**Solution.**

1. $\sigma_0 = \dfrac{32M}{\pi d^3} = \dfrac{32(120 \times 10^3\ \text{N mm})}{\pi (25\ \text{mm})^3} = 78.2\ \text{MPa}$.
2. $\tau_0 = \dfrac{16T}{\pi d^3} = \dfrac{16(80 \times 10^3\ \text{N mm})}{\pi (25\ \text{mm})^3} = 26.1\ \text{MPa}$.
3. At the fillet ([§3-13, p. 136][S3-13]):
   $\sigma_x = \pm K_t \sigma_0 = \pm 1.8(78.2) = \pm 140.8$ MPa and
   $\tau_{xy} = K_{ts}\tau_0 = 1.5(26.1) = 39.1$ MPa.
4. Tension side: $\sigma_A, \sigma_B = 70.4 \pm \sqrt{70.4^2 + 39.1^2} = 70.4 \pm 80.5$,
   so $\sigma_A = 150.9$ MPa and $\sigma_B = -10.1$ MPa.
5. $\sigma_A \ge 0 \ge \sigma_B$ with $|\sigma_B/\sigma_A| = 0.067 \le 1$,
   so modified Mohr ([§5-9, p. 275][S5-9]) gives
   $n = S_{ut}/\sigma_A = 210/150.9 = 1.39$.
6. Compression side: $\sigma_A, \sigma_B = -70.4 \pm 80.5$, so
   $\sigma_A = 10.1$ MPa and $\sigma_B = -150.9$ MPa, with
   $|\sigma_B/\sigma_A| = 14.9 > 1$:
   $\dfrac{1}{n} = \dfrac{(S_{uc} - S_{ut})\,\sigma_A}{S_{uc}S_{ut}} - \dfrac{\sigma_B}{S_{uc}} = \dfrac{(540)(10.1)}{(750)(210)} + \dfrac{150.9}{750} = 0.035 + 0.201 = 0.236$,
   so $n = 4.24$.
7. The tension side governs: $n = 1.39$.
8. Coulomb-Mohr at the tension side:
   $\dfrac{1}{n} = \dfrac{\sigma_A}{S_{ut}} - \dfrac{\sigma_B}{S_{uc}} = \dfrac{150.9}{210} + \dfrac{10.1}{750} = 0.7188 + 0.0135 = 0.7323$,
   so $n = 1.37$.
9. A ductile steel under one static load: $K_t$ is usually left out
   ([§5-2, p. 257][S5-2]), as L19 shows.

**Sanity check.** The two theories agree within 2 percent at the tension
side, as they should when $\sigma_B$ is small. Without $K_t$ and $K_{ts}$
the modified Mohr factor would be 2.44, so the fillet costs 43 percent of
the margin. The tension side governs because $S_{ut}$ is less than a third
of $S_{uc}$.

## B3. Winch pinion shaft

**Answer:** $K_f = 1.74$, $K_{fs} = 1.43$ and $S_e = 238$ MPa. At the
shoulder $\sigma_a' = 96.8$ MPa and $\sigma_m' = 34.5$ MPa. The fatigue
factor of safety by modified Goodman is **2.21**, and the first-cycle
yield factor is **6.13**.

**Assumptions.**

- Completely reversed bending: the shaft "rotates" while the gear force
  is "fixed in direction", so $\sigma_m = 0$.
- Steady torque: "carries a steady torque of 60 N m", so $\tau_a = 0$.
- Marin factors: "$k_a = a S_{ut}^{\,b}$ with $a = 3.04$ and $b = -0.217$
  for $S_{ut}$ in MPa", and the size factor from the
  [equation sheet](equation-sheet.md): "Take the size factor at the 28 mm
  diameter, and the load, temperature and reliability factors as 1." The
  fillet is on the 28 mm diameter, so the stresses are figured there too.
- Notch values: "$K_t = 1.9$, $K_{ts} = 1.5$, $q = 0.82$ and $q_s = 0.86$".
- $S_e' = 0.5 S_{ut}$, because $S_{ut} = 760$ MPa is below 1400 MPa.

**Solution.**

1. $K_f = 1 + q(K_t - 1) = 1 + 0.82(0.9) = 1.738$ ([§6-10, p. 332][S6-10]).
2. $K_{fs} = 1 + q_s(K_{ts} - 1) = 1 + 0.86(0.5) = 1.43$.
3. $S_e' = 0.5 S_{ut} = 0.5(760) = 380$ MPa ([§6-8, p. 316][S6-8]).
4. $k_a = 3.04(760)^{-0.217} = 0.721$ ([§6-9, p. 321][S6-9]).
5. $k_b = (d/7.62)^{-0.107} = (28/7.62)^{-0.107} = 0.870$.
6. $S_e = k_a k_b S_e' = 0.721(0.870)(380) = 238$ MPa.
7. Nominal stresses:
   $\sigma_0 = \dfrac{32M}{\pi d^3} = \dfrac{32(120 \times 10^3)}{\pi (28)^3} = 55.7$ MPa and
   $\tau_0 = \dfrac{16T}{\pi d^3} = \dfrac{16(60 \times 10^3)}{\pi (28)^3} = 13.9$ MPa.
8. $\sigma_a = K_f\sigma_0 = 1.738(55.7) = 96.8$ MPa with $\sigma_m = 0$, and
   $\tau_m = K_{fs}\tau_0 = 1.43(13.9) = 19.9$ MPa with $\tau_a = 0$.
9. Von Mises components ([§6-16, p. 359][S6-16]):
   $\sigma_a' = \sqrt{\sigma_a^2 + 3\tau_a^2} = 96.8$ MPa and
   $\sigma_m' = \sqrt{\sigma_m^2 + 3\tau_m^2} = \sqrt{3}(19.9) = 34.5$ MPa.
10. Modified Goodman ([§6-13, p. 345][S6-13]; [§7-4, p. 392][S7-4]):
    $\dfrac{1}{n_f} = \dfrac{\sigma_a'}{S_e} + \dfrac{\sigma_m'}{S_{ut}} = \dfrac{96.8}{238} + \dfrac{34.5}{760} = 0.406 + 0.045 = 0.452$,
    so $n_f = 2.21$.
11. First-cycle yield:
    $\sigma_{\max}' = \sqrt{(\sigma_a + \sigma_m)^2 + 3(\tau_a + \tau_m)^2} = \sqrt{96.8^2 + 3(19.9)^2} = 102.7$ MPa,
    so $n_y = S_y/\sigma_{\max}' = 630/102.7 = 6.13$. The problem asks for
    the von Mises stress at the peak of the cycle. Adding
    $\sigma_a' + \sigma_m' = 131.3$ MPa instead is a quicker estimate that is
    never lower than $\sigma_{\max}'$, so it is conservative:
    $630/131.3 = 4.80$ ([§7-4, p. 392][S7-4]).

**Sanity check.** The bending term is 90 percent of the Goodman sum
($0.406/0.452$), so a smaller moment or a larger fillet would help most,
and the steady torque matters little. $n_y$ is well above $n_f$: fatigue
governs, as it should in a rotating shaft.

## B4. Crusher shaft

**Answer:** $a = 1561$ MPa and $b = -0.1355$. Normal crushing, at 200 MPa,
is below $S_e$ and costs nothing; heavy feed has a life of
$1.93 \times 10^5$ cycles and a jam $2.31 \times 10^4$ cycles. The damage
is 0.0376 per week, so the shaft lasts about **26.6 weeks**. Heavy feed
uses up the most life: 83 percent of each week's damage.

**Assumptions.**

- Fully reversed, fully corrected amplitudes: "loaded in fully reversed
  bending. The fully corrected stress amplitudes at its critical shoulder,
  with $K_f$ already applied".
- The S-N line runs from $f S_{ut}$ at $10^3$ cycles to $S_e$ at $10^6$
  cycles: "$S_{ut} = 720$ MPa, the corrected endurance limit is
  $S_e = 240$ MPa, and the fraction of $S_{ut}$ reached at $10^3$ cycles
  is $f = 0.85$."
- Miner's rule, with no damage from amplitudes below $S_e$ in uncracked
  steel, as L25 teaches.

**Solution.**

1. $f S_{ut} = 0.85(720) = 612$ MPa.
2. $a = \dfrac{(f S_{ut})^2}{S_e} = \dfrac{612^2}{240} = 1561$ MPa ([§6-8, p. 316][S6-8]).
3. $b = -\dfrac{1}{3}\log\dfrac{f S_{ut}}{S_e} = -\dfrac{1}{3}\log\dfrac{612}{240} = -0.1355$,
   so $1/b = -7.379$.
4. Normal crushing: $\sigma_a = 200$ MPa is below $S_e = 240$ MPa, so
   $N$ is infinite and $n/N = 0$.
5. Heavy feed: the cycles are fully reversed, so $\sigma_{ar} = \sigma_a$, and
   $N = (\sigma_{ar}/a)^{1/b} = (300/1561)^{-7.379} = 1.93 \times 10^5$ cycles,
   and $n/N = 6.0 \times 10^3/1.93 \times 10^5 = 0.0311$.
6. Jam: $N = (400/1561)^{-7.379} = 2.31 \times 10^4$ cycles, and
   $n/N = 150/2.31 \times 10^4 = 0.0065$.
7. Damage per week ([§6-17, p. 363][S6-17]):
   $D = 0 + 0.0311 + 0.0065 = 0.0376$.
8. Life: $1/D = 1/0.0376 = 26.6$ weeks.
9. Heavy feed: $0.0311/0.0376 = 83$ percent of the damage.

**Sanity check.** The line returns the points it was built from:
$a(10^3)^b = 612$ MPa and $a(10^6)^b = 240$ MPa. Both lives lie between
$10^3$ and $10^6$ cycles, inside the line's range. The 150 jams cost a
fifth as much as the 6000 heavy cycles: a cycle's size matters more than
the count. Extending the line below $S_e$ would be wrong for uncracked
steel: it would give the 200 MPa level a life of $3.84 \times 10^6$
cycles, add 0.182 to each week's damage and cut the life to 4.5 weeks.

## B5. Flywheel shrink fit

**Answer:** $p = 65.2$ MPa. The fit carries **885 N m**, a factor of
**2.21** against slipping at 400 N m. At the hub bore $\sigma_t = 90.0$
MPa, $\sigma_r = -65.2$ MPa and $\sigma' = 135.0$ MPa, a factor of
**3.11** against yielding. Heating the hub by **64 °C** lets it slide on.

**Assumptions.**

- Same material: "For both parts, $E = 207$ GPa".
- "a solid steel shaft", so the shaft's bore radius is $r_i = 0$.
- The hub is a thick-walled cylinder: "Treat the hub as a thick-walled
  cylinder as long as the fit."
- The radial interference is half the diametral one: "a diametral
  interference of 0.030 mm".
- Friction: "The coefficient of friction at the interface is $f = 0.12$".
- No axial stress in the hub, so the bore is in plane stress.

**Solution.**

1. $R = 40/2 = 20$ mm, $r_o = 100/2 = 50$ mm, $r_i = 0$, and
   $\delta = 0.030/2 = 0.015$ mm.
2. Interface pressure ([§3-16, p. 144][S3-16]):
   $p = \dfrac{E\delta}{2R^3}\left[\dfrac{(r_o^2 - R^2)(R^2 - r_i^2)}{r_o^2 - r_i^2}\right] = \dfrac{207\,000(0.015)}{2(20)^3}\left[\dfrac{(50^2 - 20^2)(20^2)}{50^2}\right] = 65.2\ \text{MPa}$.
3. Torque capacity ([§7-8, p. 418][S7-8]):
   $T = \dfrac{\pi}{2} f p\, l\, d^2 = \dfrac{\pi}{2}(0.12)(65.2)(45)(40)^2 = 8.85 \times 10^5\ \text{N mm} = 885\ \text{N m}$.
4. Against slipping: $n = 885/400 = 2.21$.
5. Hub bore ([§3-14, p. 138][S3-14]):
   $\sigma_t = p\,\dfrac{r_o^2 + R^2}{r_o^2 - R^2} = 65.2\,\dfrac{50^2 + 20^2}{50^2 - 20^2} = 90.0$ MPa,
   and $\sigma_r = -p = -65.2$ MPa.
6. $\sigma' = \sqrt{\sigma_t^2 - \sigma_t\sigma_r + \sigma_r^2} = \sqrt{90.0^2 + 90.0(65.2) + 65.2^2} = 135.0$ MPa.
7. $n = S_y/\sigma' = 420/135.0 = 3.11$.
8. The solid shaft has $\sigma_t = \sigma_r = -p = -65.2$ MPa throughout,
   so its $\sigma'$ is 65.2 MPa: the hub bore governs.
9. Heating the hub to remove the interference ([§3-17, p. 145][S3-17]):
   $\Delta T = \dfrac{\delta_d}{\alpha d} = \dfrac{0.030\ \text{mm}}{(11.7 \times 10^{-6}/°\text{C})(40\ \text{mm})} = 64\ °\text{C}$.

**Sanity check.** Pressing the hub on instead would take
$F = \pi f p\, l\, d = 44.2$ kN, and $F d/2 = (44.2\ \text{kN})(0.020\ \text{m}) = 885$ N m,
the torque of line 3. The two radial displacements,
$\delta_o = (pR/E)\left[(r_o^2 + R^2)/(r_o^2 - R^2) + \nu\right]$ and
$|\delta_i| = (pR/E)(1 - \nu)$, add to 0.015 mm for any Poisson's ratio
$\nu$.

## B6. Bike hook

**Answer:** at section A-A the inner fiber carries **64.1 MPa** in tension
and the outer fiber **38.5 MPa** in compression, and the factor of safety
against yielding is **3.90**. The straight-beam formula gives 50.0 MPa of
bending stress at the inner fiber against the curved-beam 60.0 MPa: it is
low by a factor of **1.20**.

**Assumptions.**

- Curved beam of rectangular section: "bent from flat steel bar, 6 mm
  thick and 16 mm deep in the plane of the bend", with "an inner radius of
  24 mm".
- The load line passes through the center of curvature: "the design load
  of 400 N acts along a vertical line through the center of curvature", so
  the moment arm at section A-A is $r_c$.
- Elastic, one static load: "For the steel, $S_y = 250$ MPa."

**Solution.**

1. $h = 16$ mm, $b = 6$ mm, $r_i = 24$ mm, $r_o = r_i + h = 40$ mm,
   $r_c = r_i + h/2 = 32$ mm, and $A = bh = 96\ \text{mm}^2$.
2. $r_n = \dfrac{h}{\ln(r_o/r_i)} = \dfrac{16}{\ln(40/24)} = 31.322$ mm
   ([§3-18, p. 146][S3-18]).
3. $e = r_c - r_n = 0.678$ mm, $c_i = r_n - r_i = 7.322$ mm and
   $c_o = r_o - r_n = 8.678$ mm.
4. Loads on section A-A, from a free body of the hook below it: a normal
   force of 400 N in tension and, about the centroidal axis of the section,
   $M = F r_c = 400(32) = 12\,800$ N mm, which opens the curve, so $M$ is
   positive.
5. $\sigma_i = \dfrac{M c_i}{A e\, r_i} + \dfrac{F}{A} = \dfrac{12\,800(7.322)}{96(0.678)(24)} + \dfrac{400}{96} = 60.0 + 4.2 = 64.1$ MPa.
6. $\sigma_o = -\dfrac{M c_o}{A e\, r_o} + \dfrac{F}{A} = -\dfrac{12\,800(8.678)}{96(0.678)(40)} + 4.2 = -42.7 + 4.2 = -38.5$ MPa.
7. The inner fiber is in uniaxial tension: $n = S_y/\sigma_i = 250/64.1 = 3.90$.
8. Straight beam: $I = bh^3/12 = 6(16)^3/12 = 2048\ \text{mm}^4$ and
   $Mc/I = 12\,800(8)/2048 = 50.0$ MPa, so the curved-beam bending stress
   at the inner fiber is $60.0/50.0 = 1.20$ times the straight-beam value.

**Sanity check.** L30's ratio $\sigma_i/(Mc/I) = c_i h/(6 e\, r_i)$ gives
$7.322(16)/(6 \times 0.678 \times 24) = 1.20$ again, and integrating
$A/\int dA/r$ numerically gives the same $r_n$. Because $e$ is a small
difference, $r_n$ needs four or five figures: rounded to 31.3 mm it makes
$e = 0.70$ mm and the bending part of $\sigma_i$ 3 percent low.

<!-- shigley-links -->
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S3-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4
[S3-18]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S5-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/208[data-uuid-fad1c3aa5578477d8370913b02ff3857]!/4
[S5-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S5-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/222[data-uuid-c54510c89e70451280a6b7aa659df7aa]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
[S6-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4
[S6-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4
[S6-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[S3-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/154[data-uuid-5718136b54104776b4bd39fb8114bae2]!/4
[S7-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4
