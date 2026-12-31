# Equation sheet

The equations handed out on Exam 1 and Exam 2, grouped by topic. Exam 1 uses
the first six groups and Exam 2 all of them (the [exams page](index.md) has
the coverage). Each equation is written with the symbols of the
[notation page](../course/notation.md), says when it applies, and cites
Shigley by section and printed page. Every equation here is derived or used
in a lecture; [check_equation_sheet.py](checks/check_equation_sheet.py) finds
each one in the lecture pages, and [check_symbols.py](checks/check_symbols.py)
finds each subscripted symbol on the notation page.

## 1. Factor of safety

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Factor of safety against yielding | $n = \dfrac{S_y}{\sigma}$ | the stress is proportional to the load; for a shear stress, use the shear yield strength, $n = S_{sy}/\tau$. A part sized to a design factor $n_d$ must have $n \ge n_d$ | [§1-11, p. 15][S1-11] |

## 2. Equilibrium, shear and moment

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Equilibrium | $\sum F = 0$, $\sum M = 0$ | the part, or any piece cut from it, is at rest | [§3-1, p. 92][S3-1] |
| Load and shear | $q = \dfrac{dV}{dx}$ | between point forces; a point force steps $V$ by its size, in its direction | [§3-2, p. 94][S3-2] |
| Shear and moment | $V = \dfrac{dM}{dx}$ | between concentrated couples; a clockwise couple steps $M$ up | [§3-2, p. 94][S3-2] |
| Change in shear | $V_B - V_A = \displaystyle\int_{x_A}^{x_B} q\,dx$ | add each point force as a step | [§3-2, p. 94][S3-2] |
| Change in moment | $M_B - M_A = \displaystyle\int_{x_A}^{x_B} V\,dx$ | add each concentrated couple as a step | [§3-2, p. 94][S3-2] |

Signs follow Shigley [Figure 3-3, p. 96][F3-3]: positive $V$ turns a slice
clockwise, positive $M$ sags the member, and $q$ is positive upward.

## 3. Axial loading and torsion

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Axial stress | $\sigma = \dfrac{F}{A}$ | a straight bar with $F$ through the centroid of the section, away from the ends and from changes of section | [§3-9, p. 112][S3-9] |
| Torsional shear stress | $\tau = \dfrac{T r}{J}$ | a round shaft, solid or hollow, elastic; largest at the outside surface, $r = d/2$ | [§3-12, p. 126][S3-12] |
| Polar second moment of area | $J = \dfrac{\pi d^4}{32}$, and $J = \dfrac{\pi (d_o^4 - d_i^4)}{32}$ for a tube | round sections | [§3-12, p. 126][S3-12] |
| Largest torsional shear, solid shaft | $\tau_{\max} = \dfrac{16 T}{\pi d^3}$ | a solid round shaft | [§3-12, p. 126][S3-12] |
| Angle of twist | $\theta = \dfrac{T l}{G J}$ | a round shaft with constant $T$, $G$ and $J$ over the length $l$; $\theta$ in radians | [§3-12, p. 126][S3-12] |

## 4. Stress at a point: plane stress and Mohr's circle

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Normal stress on a plane at $\phi$ | $\sigma = \dfrac{\sigma_x + \sigma_y}{2} + \dfrac{\sigma_x - \sigma_y}{2}\cos 2\phi + \tau_{xy}\sin 2\phi$ | plane stress; $\phi$ is the angle from $x$ to the normal of the plane, counterclockwise positive | [§3-6, p. 102][S3-6] |
| Shear stress on a plane at $\phi$ | $\tau = -\dfrac{\sigma_x - \sigma_y}{2}\sin 2\phi + \tau_{xy}\cos 2\phi$ | the same plane | [§3-6, p. 102][S3-6] |
| Principal directions | $\tan 2\phi_p = \dfrac{2\tau_{xy}}{\sigma_x - \sigma_y}$ | gives two directions $90°$ apart; put one into the first equation of this group to see whether it carries $\sigma_A$ or $\sigma_B$ | [§3-6, p. 102][S3-6] |
| Center and radius of Mohr's circle | $C = \dfrac{\sigma_x + \sigma_y}{2}$, $R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$ | plane stress | [§3-6, p. 102][S3-6] |
| In-plane principal stresses | $\sigma_A, \sigma_B = C \pm R$ | plane stress, $\sigma_A \ge \sigma_B$; with the zero normal stress of a free surface, the three ordered principal stresses $\sigma_1 \ge \sigma_2 \ge \sigma_3$ are $\sigma_A$, $\sigma_B$ and 0 in order of size (group 7) | [§3-6, p. 102][S3-6] |
| Largest in-plane shear stress | $\tau_{\max} = R$ | in the plane of the element; it acts at $45°$ to the principal directions | [§3-6, p. 102][S3-6] |

Mohr's circle convention ([§3-6, p. 102][S3-6]): shear that turns the
element clockwise is plotted above the $\sigma$ axis, and turning the
element by $\phi$ moves its point $2\phi$ around the circle in the same
direction.

## 5. Bending and transverse shear

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Bending stress | $\sigma_x = -\dfrac{M y}{I}$ | a straight beam, elastic, bent about a principal axis of its section; $y$ is measured from the neutral axis, which passes through the centroid | [§3-10, p. 114][S3-10] |
| Largest bending stress | $\sigma_{\max} = \dfrac{M c}{I}$ | at the fiber farthest from the neutral axis, distance $c$ | [§3-10, p. 114][S3-10] |
| Second moment of area | $I = \dfrac{b h^3}{12}$ (solid rectangle, $h$ in the plane of bending), $I = \dfrac{\pi d^4}{64}$ (solid round) | about the centroidal axis; subtract the hole for a hollow section | [§3-10, p. 114][S3-10] |
| Transverse shear stress | $\tau = \dfrac{V Q}{I b}$ | $Q$ is the first moment, about the neutral axis, of the area on one side of the cut, and $b$ the width of the cut | [§3-11, p. 118][S3-11] |
| Largest transverse shear stress | $\tau_{\max} = \dfrac{3V}{2A}$ (solid rectangle), $\tau_{\max} = \dfrac{4V}{3A}$ (solid round) | at the neutral axis | [Table 3-1, p. 121][T3-1] |

## 6. Deflection

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Moment and curvature | $EI\dfrac{d^2y}{dx^2} = M$ | small, elastic deflections; integrate twice, and fix the constants with the supports ($y = 0$ at a support, $dy/dx = 0$ also at a fixed end) | [§4-3, p. 182][S4-3] |
| Cantilever, force $F$ at the free end | $y_{\max} = -\dfrac{F l^3}{3EI}$, at the free end | $y$ positive up; $F$ downward | [Table A-9, p. 1047][TA-9] |
| Cantilever, uniform load $q$ | $y_{\max} = \dfrac{q l^4}{8EI}$, at the free end | $q < 0$ for a downward load | [Table A-9, p. 1047][TA-9] |
| Simply supported, force $F$ at midspan | $y_{\max} = -\dfrac{F l^3}{48EI}$, at midspan | $F$ downward | [Table A-9, p. 1047][TA-9] |
| Simply supported, uniform load $q$ | $y_{\max} = \dfrac{5 q l^4}{384EI}$, at midspan | $q < 0$ for a downward load | [Table A-9, p. 1047][TA-9] |
| Superposition | $y = y_1 + y_2 + \cdots$ | linear elastic and small deflections; add the cases at the same point and in the same direction | [§4-5, p. 187][S4-5] |

## 7. Three-dimensional stress and stress concentration

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Largest shear stress | $\tau_{\max} = \dfrac{\sigma_1 - \sigma_3}{2}$ | any stress state, with the three principal stresses ordered $\sigma_1 \ge \sigma_2 \ge \sigma_3$; count the zero normal stress of a free surface | [§3-7, p. 109][S3-7] |
| Stress-concentration factors | $K_t = \dfrac{\sigma_{\max}}{\sigma_0}$, $K_{ts} = \dfrac{\tau_{\max}}{\tau_0}$ | $\sigma_0$ and $\tau_0$ are the nominal stresses as the chart defines them, usually at the reduced section. Apply them to a brittle part, though Shigley lets gray cast iron go without them because its graphite flakes are already in its measured strength; for a ductile part under one static load they are usually left out ([§5-2, p. 257][S5-2]) | [§3-13, p. 136][S3-13] |

## 8. Static failure

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Von Mises stress | $\sigma' = \left[\dfrac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}\right]^{1/2}$ | any stress state | [§5-5, p. 261][S5-5] |
| Von Mises stress, plane stress | $\sigma' = \left(\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2\right)^{1/2}$ | $\sigma_A$ and $\sigma_B$ are the in-plane principal stresses | [§5-5, p. 261][S5-5] |
| Von Mises stress from components | $\sigma' = \left(\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2\right)^{1/2}$, and $\sigma' = (\sigma_x^2 + 3\tau_{xy}^2)^{1/2}$ when $\sigma_y = 0$ | plane stress | [§5-5, p. 261][S5-5] |
| Distortion energy | $n = \dfrac{S_y}{\sigma'}$ | a ductile material (true strain at fracture $\epsilon_f \ge 0.05$) under a static load | [§5-5, p. 261][S5-5] |
| Maximum shear stress | $n = \dfrac{S_y}{\sigma_1 - \sigma_3}$ | a ductile material; more conservative than distortion energy | [§5-4, p. 259][S5-4] |
| Shear yield strength | $S_{sy} = 0.577\,S_y$ (distortion energy), $S_{sy} = 0.500\,S_y$ (maximum shear stress) | pure shear | [§5-5, p. 261][S5-5] |
| Coulomb-Mohr, brittle | $\dfrac{\sigma_A}{S_{ut}} - \dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{n}$ | a brittle material with $\sigma_A \ge 0 \ge \sigma_B$; $S_{uc}$ is a positive number | [§5-9, p. 275][S5-9] |
| Modified Mohr | $n = \dfrac{S_{ut}}{\sigma_A}$; $n = -\dfrac{S_{uc}}{\sigma_B}$ when $0 \ge \sigma_A \ge \sigma_B$ | brittle; the first when $\sigma_A \ge \sigma_B \ge 0$, or when $\sigma_A \ge 0 \ge \sigma_B$ and $\lvert\sigma_B/\sigma_A\rvert \le 1$ | [§5-9, p. 275][S5-9] |
| Modified Mohr, larger compression | $\dfrac{(S_{uc} - S_{ut})\,\sigma_A}{S_{uc} S_{ut}} - \dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{n}$ | brittle; $\sigma_A \ge 0 \ge \sigma_B$ and $\lvert\sigma_B/\sigma_A\rvert > 1$ | [§5-9, p. 275][S5-9] |

## 9. Fatigue

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Alternating and midrange stress | $\sigma_a = \left\lvert\dfrac{\sigma_{\max} - \sigma_{\min}}{2}\right\rvert$, $\sigma_m = \dfrac{\sigma_{\max} + \sigma_{\min}}{2}$ | one cycle between $\sigma_{\min}$ and $\sigma_{\max}$; at a notch the stresses include $K_f$ (or $K_{fs}$ for shear) | [§6-11, p. 337][S6-11] |
| Endurance limit of the test specimen | $S_e' = 0.5\,S_{ut}$ | steel with $S_{ut} \le 1400$ MPa; above that, $S_e' = 700$ MPa | [§6-8, p. 316][S6-8] |
| Endurance limit of the part | $S_e = k_a\,k_b\,k_c\,k_d\,k_e\,S_e'$ | the Marin factors below; a factor not given is 1 | [§6-9, p. 321][S6-9] |
| Surface factor | $k_a = a\,S_{ut}^{\,b}$ | $a$ and $b$ for the finish are given with the problem (Shigley's Table 6-2), $S_{ut}$ in MPa | [§6-9, p. 321][S6-9] |
| Size factor | $k_b = (d/7.62)^{-0.107}$ | rotating bending or torsion, $d$ in mm, $2.79 \le d \le 51$ mm, with $k_b$ above 1 for $d$ below 7.62 mm; $k_b = 1.51\,d^{-0.157}$ for $51 < d \le 254$ mm; $k_b = 1$ under axial loading | [§6-9, p. 321][S6-9] |
| Load factor | $k_c = 1\ \text{bending},\ 0.85\ \text{axial},\ 0.59\ \text{torsion}$ | one kind of loading; with the von Mises stresses of combined loading, $k_c = 1$ | [§6-9, p. 321][S6-9] |
| Temperature and reliability factors | $k_d = \dfrac{S_T}{S_{RT}}$, $k_e = 1 - 0.08\,z_a$ | $S_T$ and $S_{RT}$: tensile strength at the operating and at room temperature; $z_a$ for the reliability is given with the problem | [§6-9, p. 321][S6-9] |
| Fatigue stress-concentration factors | $K_f = 1 + q(K_t - 1)$, $K_{fs} = 1 + q_s(K_{ts} - 1)$ | $q$ and $q_s$: notch sensitivity in bending or axial loading and in torsion, given with the problem | [§6-10, p. 332][S6-10] |
| S-N line | $S_f = aN^b$, $a = \dfrac{(fS_{ut})^2}{S_e}$, $b = -\dfrac{1}{3}\log\dfrac{fS_{ut}}{S_e}$ | steel, from $10^3$ to $10^6$ cycles; $f$ is the fraction of $S_{ut}$ reached at $10^3$ cycles, given with the problem | [§6-8, p. 316][S6-8] |
| Life at a completely reversed stress | $N = \left(\dfrac{\sigma_{ar}}{a}\right)^{1/b}$ | $\sigma_{ar}$ is the completely reversed amplitude, $\sigma_a$ itself when $\sigma_m = 0$; the life is infinite when $\sigma_{ar} \le S_e$ | [§6-8, p. 316][S6-8] |
| Modified Goodman | $\dfrac{1}{n_f} = \dfrac{\sigma_a}{S_e} + \dfrac{\sigma_m}{S_{ut}}$ | infinite life, $\sigma_m \ge 0$ | [§6-13, p. 345][S6-13] |
| First-cycle yield (Langer) | $n_y = \dfrac{S_y}{\sigma_a + \sigma_m}$ | the largest stress of the cycle against yielding | [§6-13, p. 345][S6-13] |
| Combined loading | $\sigma_a' = \sqrt{\sigma_a^2 + 3\tau_a^2}$, $\sigma_m' = \sqrt{\sigma_m^2 + 3\tau_m^2}$ | the alternating and midrange stresses at the point, with $K_f$ and $K_{fs}$ applied; then $\sigma_a'$ and $\sigma_m'$ take the places of $\sigma_a$ and $\sigma_m$ in the Goodman line, with $k_c = 1$ | [§6-16, p. 359][S6-16] |
| Goodman, combined loading | $\dfrac{1}{n_f} = \dfrac{\sigma_a'}{S_e} + \dfrac{\sigma_m'}{S_{ut}}$ | as above | [§6-16, p. 359][S6-16] |
| First-cycle yield, combined loading | $n_y = \dfrac{S_y}{\sigma_{\max}'}$ | $\sigma_{\max}'$ is the von Mises stress at the peak of the cycle, from $\sigma_a + \sigma_m$ and $\tau_a + \tau_m$ | [§6-16, p. 359][S6-16] |
| Rotating shaft, steady torque | $\sigma_a' = K_f\dfrac{32M}{\pi d^3}$, $\sigma_m' = \sqrt{3}\,K_{fs}\dfrac{16T}{\pi d^3}$ | a solid round shaft turning under a bending moment $M$ fixed in direction, with a steady torque $T$ | [§7-4, p. 392][S7-4] |
| Miner's rule | $D = \sum \dfrac{n_i}{N_i}$ | $n_i$ cycles at a level whose life is $N_i$; failure is predicted at $D = 1$; levels at or below $S_e$ add nothing in uncracked steel | [§6-17, p. 363][S6-17] |

## 10. Pressure vessels, press fits and curved beams

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Thin-walled cylinder | $\sigma_t = \dfrac{p\,d_i}{2t}$, $\sigma_l = \dfrac{p\,d_i}{4t}$ | thin wall, $r_i/t \ge 10$; averages through the wall; $\sigma_l$ with closed ends | [§3-14, p. 138][S3-14] |
| Thick-walled cylinder, inside pressure | $\sigma_t = \dfrac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 + \dfrac{r_o^2}{r^2}\right)$, $\sigma_r = \dfrac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 - \dfrac{r_o^2}{r^2}\right)$ | elastic, $r_i \le r \le r_o$; both are largest in size at the bore | [§3-14, p. 138][S3-14] |
| Longitudinal stress, closed ends | $\sigma_l = \dfrac{p_i r_i^2}{r_o^2 - r_i^2}$ | away from the ends | [§3-14, p. 138][S3-14] |
| Thick-walled cylinder, inside and outside pressure | $\sigma_t = A + \dfrac{B}{r^2}$, $\sigma_r = A - \dfrac{B}{r^2}$, $A = \dfrac{p_i r_i^2 - p_o r_o^2}{r_o^2 - r_i^2}$, $B = \dfrac{r_i^2 r_o^2\,(p_i - p_o)}{r_o^2 - r_i^2}$ | $A$ and $B$ here are the two constants of the solution, not an area or principal stresses | [§3-14, p. 138][S3-14] |
| Interference | $\delta = \delta_o + \lvert\delta_i\rvert$ | $\delta$ is the radial interference, half the diametral one; $\delta_o$: growth of the hub's bore; $\delta_i$: change of the shaft's radius, negative | [§3-16, p. 144][S3-16] |
| Interface pressure, one material | $p = \dfrac{E\delta}{2R^3}\left[\dfrac{(r_o^2 - R^2)(R^2 - r_i^2)}{r_o^2 - r_i^2}\right]$ | hub and shaft of the same material; $R$: interface radius; $r_o$: hub's outside radius; $r_i$: shaft's bore, 0 for a solid shaft | [§3-16, p. 144][S3-16] |
| Interface pressure, two materials | $p = \dfrac{\delta}{\dfrac{R}{E_o}\left(\dfrac{r_o^2 + R^2}{r_o^2 - R^2} + \nu_o\right) + \dfrac{R}{E_i}\left(\dfrac{R^2 + r_i^2}{R^2 - r_i^2} - \nu_i\right)}$ | subscript $o$ for the hub, $i$ for the shaft | [§3-16, p. 144][S3-16] |
| Stresses at the interface | $\sigma_t = p\,\dfrac{r_o^2 + R^2}{r_o^2 - R^2}$ and $\sigma_r = -p$ at the hub's bore; $\sigma_t = \sigma_r = -p$ in a solid shaft | elastic | [§3-16, p. 144][S3-16] |
| Torque and axial force the fit carries | $T = \dfrac{\pi}{2} f p\, l\, d^2$, $F = \pi f p\, l\, d$ | $f$: coefficient of friction; $l$: length of the fit; $d = 2R$ | [§7-8, p. 418][S7-8] |
| Shrink fit | $\Delta T = \dfrac{\delta_d}{\alpha d}$ | temperature rise of the hub to remove the interference; $\delta_d = 2\delta$, plus any assembly clearance; $\alpha$: coefficient of thermal expansion | [§3-17, p. 145][S3-17] |
| Curved beam: neutral axis | $r_n = \dfrac{A}{\displaystyle\int \dfrac{dA}{r}}$, $r_n = \dfrac{h}{\ln(r_o/r_i)}$ (rectangle), $e = r_c - r_n$ | radii from the center of curvature; $r_c$: radius of the centroid; keep four or five figures in $r_n$, because $e$ is a small difference | [§3-18, p. 146][S3-18] |
| Curved beam: stress | $\sigma = \dfrac{M(r_n - r)}{Ae\,r}$ | $M$ taken about the centroidal axis of the section, positive when it opens the curve | [§3-18, p. 146][S3-18] |
| Curved beam: inner and outer fibers | $\sigma_i = \dfrac{Mc_i}{Ae\,r_i} + \dfrac{F}{A}$, $\sigma_o = -\dfrac{Mc_o}{Ae\,r_o} + \dfrac{F}{A}$ | $c_i = r_n - r_i$ and $c_o = r_o - r_n$; $F$: normal force on the section, positive in tension, zero when there is none | [§3-18, p. 146][S3-18] |

<!-- shigley-links -->
[F3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/36[data-uuid-290236abb4fb452fad2e861a94a32512]/4/2[data-uuid-25b57905bbd143b3831680682ea08608]/2[data-uuid-e7625a3206674e99a6b01d4e2e449475]/4/1:13[nti%2Con%20]
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S3-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4
[S3-18]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4
[S3-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S3-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4
[S4-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4
[S4-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4
[S5-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/208[data-uuid-fad1c3aa5578477d8370913b02ff3857]!/4
[S5-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S5-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/222[data-uuid-c54510c89e70451280a6b7aa659df7aa]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[S6-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
[S6-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4
[S6-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4
[S6-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[T3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
[S3-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/154[data-uuid-5718136b54104776b4bd39fb8114bae2]!/4
[S7-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4
