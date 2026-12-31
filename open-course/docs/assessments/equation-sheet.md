# Equation sheet

The equations handed out on Exam 1 and Exam 2, grouped by topic. Exam 1 uses
the first six groups and Exam 2 all of them (the [exams page](index.md) has
the coverage). Each equation is written with the symbols of the
[notation page](../course/notation.md), says when it applies, and cites
Shigley by section and printed page. Every equation here is derived or used
in a lecture; [check_equation_sheet.py](checks/check_equation_sheet.py) finds
each one in the lecture pages.

## 1. Factor of safety

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Factor of safety against yielding | $n = \dfrac{S_y}{\sigma}$ | the stress is proportional to the load; for a shear stress, use the shear yield strength, $n = S_{sy}/\tau$. A part sized to a design factor $n_d$ must have $n \ge n_d$ | [§1-11, p. 15][S1-11] |

## 2. Equilibrium, shear and moment

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Equilibrium | $\sum F = 0$, $\sum M = 0$ | the part, or any piece cut from it, is at rest | [§3-1, p. 92][S3-1] |
| Load and shear | $q = \dfrac{dV}{dx}$ | between point forces; a point force steps $V$ by its size, in its direction | [§3-2, p. 96][S3-2] |
| Shear and moment | $V = \dfrac{dM}{dx}$ | between concentrated couples; a clockwise couple steps $M$ up | [§3-2, p. 96][S3-2] |
| Change in shear | $V_B - V_A = \displaystyle\int_{x_A}^{x_B} q\,dx$ | add each point force as a step | [§3-2, p. 96][S3-2] |
| Change in moment | $M_B - M_A = \displaystyle\int_{x_A}^{x_B} V\,dx$ | add each concentrated couple as a step | [§3-2, p. 96][S3-2] |

Signs follow Shigley [Figure 3-3, p. 96][F3-3]: positive $V$ turns a slice
clockwise, positive $M$ sags the member, and $q$ is positive upward.

## 3. Axial loading and torsion

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Axial stress | $\sigma = \dfrac{F}{A}$ | a straight bar with $F$ through the centroid of the section, away from the ends and from changes of section | [§3-9, p. 112][S3-9] |
| Torsional shear stress | $\tau = \dfrac{T r}{J}$ | a round shaft, solid or hollow, elastic; largest at the outside surface, $r = d/2$ | [§3-12, p. 127][S3-12] |
| Polar second moment of area | $J = \dfrac{\pi d^4}{32}$, and $J = \dfrac{\pi (d_o^4 - d_i^4)}{32}$ for a tube | round sections | [§3-12, p. 127][S3-12] |
| Largest torsional shear, solid shaft | $\tau_{\max} = \dfrac{16 T}{\pi d^3}$ | a solid round shaft | [§3-12, p. 127][S3-12] |
| Angle of twist | $\theta = \dfrac{T l}{G J}$ | a round shaft with constant $T$, $G$ and $J$ over the length $l$; $\theta$ in radians | [§3-12, p. 126][S3-12] |

## 4. Stress at a point: plane stress and Mohr's circle

| Name | Equation | Applies when | Shigley |
|---|---|---|---|
| Normal stress on a plane at $\phi$ | $\sigma = \dfrac{\sigma_x + \sigma_y}{2} + \dfrac{\sigma_x - \sigma_y}{2}\cos 2\phi + \tau_{xy}\sin 2\phi$ | plane stress; $\phi$ is the angle from $x$ to the normal of the plane, counterclockwise positive | [§3-6, p. 103][S3-6] |
| Shear stress on a plane at $\phi$ | $\tau = -\dfrac{\sigma_x - \sigma_y}{2}\sin 2\phi + \tau_{xy}\cos 2\phi$ | the same plane | [§3-6, p. 103][S3-6] |
| Principal directions | $\tan 2\phi_p = \dfrac{2\tau_{xy}}{\sigma_x - \sigma_y}$ | gives two directions $90°$ apart; check which one carries $\sigma_1$ with the first equation of this group | [§3-6, p. 104][S3-6] |
| Center and radius of Mohr's circle | $C = \dfrac{\sigma_x + \sigma_y}{2}$, $R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$ | plane stress | [§3-6, p. 104][S3-6] |
| In-plane principal stresses | $\sigma_1, \sigma_2 = C \pm R$ | plane stress; with the zero normal stress of a free surface, order all three before taking the largest shear (group 7) | [§3-6, p. 104][S3-6] |
| Largest in-plane shear stress | $\tau_{\max} = R$ | in the plane of the element; it acts at $45°$ to the principal directions | [§3-6, p. 104][S3-6] |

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

<!-- shigley-links -->
[F3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/36[data-uuid-290236abb4fb452fad2e861a94a32512]/4/2[data-uuid-25b57905bbd143b3831680682ea08608]/2[data-uuid-e7625a3206674e99a6b01d4e2e449475]/4/1:13[nti%2Con%20]
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S3-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4
[S4-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4
[S4-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4
[T3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
