# Homework 10 key

For [Homework 10](homework-10.md). Grade your work against the checklist
under each problem, as the [syllabus](../../course/syllabus.md) describes.
Each assumption below quotes the sentence of the problem that allows it.
Small differences from rounding (298.1 against 298 MPa) earn full credit. A
factor of 2 usually means a diametral interference used where the radial one
belongs, or a diameter used for a radius.

## Problem 1 (30 points)

**Answer:** no. The loosest sprocket (0.010 mm) holds 32.5 N m, enough for
the 30 N m starting torque, but the tightest (0.030 mm) has a von Mises
stress of 539 MPa at the hub bore, so $n = 0.98$, short of 1.5. The fit works
for any diametral interference from 0.0092 mm to 0.0197 mm, so put a band
inside that window on the drawing, for example 0.010 to 0.019 mm.

**Assumptions.**

- Same-material fit on a solid shaft: "The shaft is solid, 10 mm in
  diameter" and "Both parts are steel with $E = 207$ GPa", so the
  same-material pressure equation applies with $r_i = 0$, and Poisson's ratio
  cancels ([§3-16, p. 144][S3-16]).
- Plane stress in the hub: "treat it as a thick cylinder with free ends", so
  $\sigma_z = 0$ and the bore stresses are the thick-cylinder ones
  ([§3-14, p. 138][S3-14]).
- Only the hub is checked: "only the sprocket's hub needs a check."
- All the torque crosses the interface by friction: "with no key" and "Take
  the coefficient of friction at the interface as $f = 0.15$", so
  $T = (\pi/2) f p l d^2$ ([§7-8, p. 418][S7-8]).
- No factor on slip: "the fit must carry it without slipping", so the
  requirement is $T \ge 30$ N m.
- Yield by distortion energy: "a factor of safety of at least 1.5 against
  yielding", and the hub is a ductile steel, so $n = S_y/\sigma'$
  ([§5-5, p. 261][S5-5]). The maximum-shear-stress theory, stated, also earns
  the rows; it gives $n = 0.85$ at the tightest fit and a window of 0.0092 to
  0.0171 mm.

**Solution.** $R = 5$ mm, $r_o = 15$ mm, $l = 15$ mm, $d = 10$ mm. The
radial interference is half the diametral one, so the loosest fit has
$\delta = 0.005$ mm and the tightest $\delta = 0.015$ mm.

1. Contact pressure for a solid shaft:
   $p = \dfrac{E\delta}{2R}\left(1 - \dfrac{R^2}{r_o^2}\right) = \dfrac{(207\,000\ \text{MPa})\,\delta}{10\ \text{mm}}\left(1 - \dfrac{25}{225}\right) = (18\,400\ \text{MPa/mm})\,\delta$
2. Loosest fit, $\delta = 0.005$ mm: $p = (18\,400)(0.005) = 92.0$ MPa.
3. Torque it holds:
   $T = \dfrac{\pi}{2} f p l d^2 = \dfrac{\pi}{2}(0.15)(92.0\ \text{MPa})(15\ \text{mm})(10\ \text{mm})^2 = 32\,515\ \text{N mm} = 32.5\ \text{N m}$,
   at least 30 N m: **holds**.
4. Tightest fit, $\delta = 0.015$ mm: $p = (18\,400)(0.015) = 276$ MPa.
5. Stresses at the hub bore:
   $\sigma_t = p\,\dfrac{r_o^2 + R^2}{r_o^2 - R^2} = (276)\dfrac{225 + 25}{225 - 25} = 345\ \text{MPa}$,
   and $\sigma_r = -p = -276$ MPa.
6. $\sigma' = \sqrt{\sigma_t^2 - \sigma_t\sigma_r + \sigma_r^2} = \sqrt{345^2 - (345)(-276) + 276^2} = 538.9\ \text{MPa}$
7. $n = \dfrac{S_y}{\sigma'} = \dfrac{530}{538.9} = 0.98$, below 1.5:
   **the tightest sprockets fail the requirement** (they would yield).
8. Smallest interference for the torque:
   $p_{\min} = \dfrac{T_s}{(\pi/2) f l d^2} = \dfrac{30\,000\ \text{N mm}}{(\pi/2)(0.15)(15)(100)\ \text{mm}^3} = 84.9\ \text{MPa}$,
   so $\delta_{\min} = 84.9/18\,400 = 0.00461$ mm, a diametral interference
   of 0.0092 mm.
9. Largest interference for $n = 1.5$: steps 5 and 6 give
   $\sigma' = 1.953\,p$, so
   $p_{\max} = \dfrac{S_y}{1.5 \times 1.953} = \dfrac{530}{2.929} = 181.0\ \text{MPa}$,
   $\delta_{\max} = 181.0/18\,400 = 0.00983$ mm, a diametral interference of
   0.0197 mm.
10. Any band inside 0.0092 to 0.0197 mm works, for example **0.010 to
    0.019 mm**. The window is only about 0.010 mm wide, so this is a
    precision fit.

![Two plots against diametral interference: the torque the fit holds rises in a straight line and crosses the 30 N m starting torque at 0.0092 mm; the hub's von Mises factor of safety falls and crosses 1.5 at 0.0197 mm, reaching 0.98 at 0.030 mm; the drawing's band of 0.010 to 0.030 mm is shaded and the working window is marked](figures/key-p1-window.png)

*Torque capacity and factor of safety across the drawing's band, with the
working window marked. Drawn by
[make_hw10_figures.py](figures/make_hw10_figures.py).*

**Sanity check.** Pressure, torque and stress are all proportional to the
interference, so the tightest fit holds three times the loosest one's torque,
$3 \times 32.5 = 97.5$ N m, and has three times its von Mises stress,
$3 \times 179.6 = 538.9$ MPa. The three-principal-stress form of the von
Mises stress, with $\sigma_1 = 345$, $\sigma_2 = 0$ and
$\sigma_3 = -276$ MPa, gives
$\sqrt{\left[(345)^2 + (276)^2 + (621)^2\right]/2} = 538.9$ MPa, the same
number.

| Checklist | Points |
|---|---:|
| Sketch of hub and shaft with $R$, $r_o$, $l$ and the interference | 3 |
| Pressure equation in symbols, radial $\delta$ as half the diametral, $p = 92.0$ MPa at the loosest fit | 5 |
| $T = 32.5$ N m at the loosest fit, at least 30 N m | 5 |
| Bore stresses 345 and $-276$ MPa and $\sigma' = 539$ MPa at the tightest fit | 7 |
| $n = 0.98$, below 1.5: the drawing does not work | 3 |
| Window 0.0092 to 0.0197 mm, and a drawing band inside it | 7 |

## Problem 2 (30 points)

**Answer:** no. At 2.0 kN the inner fiber of section A-A carries
$\sigma_i = 298$ MPa, so $n = 1.78$, short of 2. The largest force for
$n = 2$ is 1.78 kN, so print a rating of **1.7 kN**.

**Given.** AISI 1045 cold-drawn steel, $S_y = 530$ MPa. Section A-A:
rectangular, $b = 8$ mm thick and $h = 20$ mm deep, $r_i = 10$ mm,
$r_o = 30$ mm. The screw's centerline is 40 mm from the inner surface at A-A.
Rated force $F = 2.0$ kN; required $n = 2$.

**Find.** The stresses at the inner and outer fibers of A-A at 2.0 kN, the
factor of safety, and the largest force for $n = 2$.

**Sketch.**

![Free body of the jaw cut at section A-A: F = 2.0 kN on the screw line, 50 mm from the section's centroid, balanced at the cut by 2.0 kN of tension and M = 100 N m; beside it, the normal stress across A-A from the inner fiber to the outer fiber, 298 MPa at the inner fiber and -124 MPa at the outer, with the straight-beam line from 200 to -175 MPa for comparison](figures/key-p2-fbd-stress.png)

*The jaw cut free at A-A, and the stress across the section. Drawn by
[make_hw10_figures.py](figures/make_hw10_figures.py).*

**Assumptions.**

- Curved-beam theory at A-A: the critical section is "at the back of the C,
  where the frame is curved: inner radius $r_i = 10$ mm and outer radius
  $r_o = 30$ mm". With $r_c/h = 1$ the curve is tight, so the straight-beam
  formula would be well off ([§3-18, p. 146][S3-18]).
- The load: "the workpiece pushes the screw and the opposite jaw apart with
  the clamping force $F$, along the screw's centerline." The free body cut at
  A-A carries $F$ on that line and nothing else.
- Tension plus bending at the cut: "Section A-A is perpendicular to the
  screw's centerline", so $F$ is normal to the section and gives a direct
  stress $F/A$ and a moment about the centroidal axis, with no shear.
- Yield of a uniaxial stress: "a factor of safety of 2 against yielding". The
  fibers carry only the normal stress, so $n = S_y/\sigma$.
- Stress proportional to load: the steel stays elastic below yield, so the
  rating scales linearly.

**Equations.** For a rectangular section ([§3-18, p. 146][S3-18]):
$r_n = \dfrac{h}{\ln(r_o/r_i)}$, $e = r_c - r_n$,
$\sigma_i = \dfrac{M c_i}{A e r_i} + \dfrac{F}{A}$ and
$\sigma_o = -\dfrac{M c_o}{A e r_o} + \dfrac{F}{A}$, with $c_i = r_n - r_i$,
$c_o = r_o - r_n$ and $M$ positive when it opens the curve.

**Solve.**

1. $A = bh = (8)(20) = 160\ \text{mm}^2$ and
   $r_c = \dfrac{r_i + r_o}{2} = 20\ \text{mm}$.
2. $r_n = \dfrac{20\ \text{mm}}{\ln(30/10)} = 18.20\ \text{mm}$
3. $e = r_c - r_n = 1.795$ mm, $c_i = r_n - r_i = 8.205$ mm and
   $c_o = r_o - r_n = 11.795$ mm.
4. Lever arm: the screw line is 40 mm from the inner surface, which is 10 mm
   from the center of curvature, so the line is 30 mm beyond the center, and
   the centroid is 20 mm on the other side: $a = 20 + 30 = 50$ mm.
   $M = Fa = (2000\ \text{N})(50\ \text{mm}) = 100\,000\ \text{N mm}$, opening
   the C, so positive.
5. $\sigma_i = \dfrac{(100\,000)(8.205)}{(160)(1.795)(10)} + \dfrac{2000}{160} = 285.6 + 12.5 = 298.1\ \text{MPa}$
6. $\sigma_o = -\dfrac{(100\,000)(11.795)}{(160)(1.795)(30)} + 12.5 = -136.9 + 12.5 = -124.4\ \text{MPa}$
7. $n = \dfrac{S_y}{\sigma_i} = \dfrac{530}{298.1} = 1.78$, below 2: **the
   frame does not meet the requirement at 2.0 kN.**
8. The stress is proportional to $F$: $\sigma_i/F = 298.1/2000 = 0.1491$
   MPa per N, so
   $F_{\max} = \dfrac{S_y}{n\,(0.1491)} = \dfrac{530}{(2)(0.1491)} = 1778\ \text{N} = 1.78\ \text{kN}$.
   Round down for the label: **1.7 kN** (1.75 kN, also below 1.78 kN, earns
   the same credit).

**Sanity check.** A straight bar with the same section gives
$\dfrac{Mc}{I} + \dfrac{F}{A} = \dfrac{(100\,000)(10)}{(8)(20)^3/12} + 12.5 = 187.5 + 12.5 = 200$
MPa at the inner fiber. The curved-beam bending stress, 285.6 MPa, is 1.52
times the straight one, more than the factor of about 1.3 in L30's examples,
where $r_c/h = 1.5$, as a tighter curve should give. The check script also
integrates the bending stress over the section: it sums to zero force and to
$M$ about the centroid.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| Free body cut at A-A with $F$, and $M = F \times 50$ mm | 5 |
| $r_n = 18.20$ mm and $e = 1.795$ mm | 5 |
| $\sigma_i = 298$ MPa (and $\sigma_o = -124$ MPa), with $F/A$ included | 6 |
| $n = 1.78$, below 2 | 4 |
| $F_{\max} = 1.78$ kN, and a printed rating at or below it | 5 |

## Problem 3 (25 points)

**Answer:** push with **90.7 N** at the handle. The thread is self-locking
($\pi f d_m = 9.19$ mm is more than the 5 mm lead), so the jaw stays clamped
when you let go.

**Assumptions.**

- Square-thread equations: "a single-start square thread with a major
  diameter of 22 mm and a pitch of 5 mm", so the lead is $l = p = 5$ mm and
  $d_m = d - p/2$ ([§8-2, p. 438][S8-2]).
- Clamping raises the load: "Turning it pushes the movable jaw", so the screw
  advances against the 4.0 kN and the torque is $T_R$.
- Collar friction adds: "through a thrust collar of mean diameter 30 mm" and
  "a friction coefficient of 0.15 for both the thread and the collar."
- Hand force: "The handle is turned by a hand 200 mm from the screw's axis",
  so the hand force is $F_h = T/(200\ \text{mm})$.

**Solution.**

1. $d_m = d - p/2 = 22 - 2.5 = 19.5$ mm, and $l = 5$ mm.
2. $T_R = \dfrac{F d_m}{2}\,\dfrac{l + \pi f d_m}{\pi d_m - f l} = \dfrac{(4000)(19.5)}{2}\,\dfrac{5 + \pi(0.15)(19.5)}{\pi(19.5) - (0.15)(5)} = (39\,000)\dfrac{14.189}{60.511} = 9145\ \text{N mm}$
3. $T_c = \dfrac{F f_c d_c}{2} = \dfrac{(4000)(0.15)(30)}{2} = 9000\ \text{N mm}$
4. $T = T_R + T_c = 18\,145\ \text{N mm} = 18.1\ \text{N m}$
5. $F_h = \dfrac{T}{200\ \text{mm}} = \dfrac{18\,145}{200} = 90.7\ \text{N}$
6. Self-locking: $\pi f d_m = \pi(0.15)(19.5) = 9.19$ mm $> l = 5$ mm, so the
   thread alone holds the jaw. The torque to loosen it, thread only, is
   $T_L = (39\,000)\dfrac{9.189 - 5}{61.261 + 0.75} = 2635\ \text{N mm}$,
   positive: you must turn the handle back to release the work.

**Sanity check.** For a square thread
$T_R = \dfrac{F d_m}{2}\tan(\lambda + \phi)$, with lead angle
$\lambda = \arctan\dfrac{5}{\pi(19.5)} = 4.67°$ and friction angle
$\phi = \arctan 0.15 = 8.53°$: $(39\,000)\tan 13.20° = 9145$ N mm, the same.
$\phi > \lambda$ is the self-locking condition said another way. The
efficiency, $Fl/(2\pi T) = 20\,000/(2\pi \times 18\,145) = 17.5$ percent,
is low, as a self-locking screw's must be. And 90.7 N is a firm one-hand push.

| Checklist | Points |
|---|---:|
| Sketch with the screw, collar, handle and the 4.0 kN load | 3 |
| $d_m = 19.5$ mm and $l = 5$ mm | 3 |
| $T_R = 9.15$ N m from the square-thread equation | 6 |
| $T_c = 9.00$ N m and $T = 18.1$ N m | 4 |
| $F_h = 90.7$ N | 4 |
| Self-locking, with the reason ($\pi f d_m > l$, or $\phi > \lambda$) | 5 |

## Problem 4 (15 points)

**Answer:** with anti-seize each bolt clamps with **10.0 kN** instead of the
intended 6.00 kN, 1.67 times as much. That is still below the 11.8 kN proof
load (85 percent of it), but the handlebar is clamped 67 percent harder than
the stem's maker intended.

**Assumptions.**

- Torque to preload: "tightens each bolt to the marked 6 N m", with "dry
  threads, for which $K = 0.20$" and anti-seize, "which drops $K$ to 0.12", so
  $T = K F_i d$ with $d = 5$ mm ([§8-8, p. 461][S8-8]).
- Proof load from the given area and strength: "$A_t = 14.2$ mm²" and
  "$S_p = 830$ MPa", so $F_p = A_t S_p$ ([§8-6, p. 455][S8-6]).

**Solution.**

1. Dry, as intended:
   $F_i = \dfrac{T}{Kd} = \dfrac{6000\ \text{N mm}}{(0.20)(5\ \text{mm})} = 6000\ \text{N} = 6.00\ \text{kN}$
2. With anti-seize:
   $F_i = \dfrac{6000}{(0.12)(5)} = 10\,000\ \text{N} = 10.0\ \text{kN}$, which
   is $10.0/6.00 = 1.67$ times the dry value.
3. $F_p = A_t S_p = (14.2\ \text{mm}^2)(830\ \text{MPa}) = 11\,786\ \text{N} = 11.8\ \text{kN}$
4. $10.0/11.8 = 0.85$: **below proof**, at 85 percent of it (a bolt stress of
   $10\,000/14.2 = 704$ MPa against 830 MPa). Dry, the bolt sits at 51
   percent of proof.

**Sanity check.** At a fixed torque the preload goes as $1/K$, so the ratio
is $0.20/0.12 = 1.67$ without computing either preload.

| Checklist | Points |
|---|---:|
| $T = K F_i d$ in symbols, with $d = 5$ mm | 2 |
| Dry preload 6.00 kN | 3 |
| Anti-seize preload 10.0 kN, 1.67 times the dry value | 4 |
| $F_p = 11.8$ kN, and the bolt below it (85 percent) | 4 |
| Verdict: below proof, but 67 percent more clamping than intended | 2 |

<!-- shigley-links -->
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S3-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4
[S3-18]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S7-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4
[S8-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/302[data-uuid-17535baa46cb4f91acd7a52c3e5defd1]!/4
[S8-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4
[S8-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4
