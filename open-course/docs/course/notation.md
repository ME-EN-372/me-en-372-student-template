# Notation and sign conventions

Every page, presentation, homework set, key and exam in this course uses the
symbols on this page, and they follow Shigley. Each symbol has one meaning in
the course. Where Shigley uses one letter for two things, or the course adds a
symbol of its own, [Symbols that collide](#symbols-that-collide) gives the
course's choice. Units are SI: lengths in mm (or m for spans), forces in N,
and stresses in MPa, which is N/mm².

## Sign conventions

### Internal loads and stresses

The course uses Shigley's convention, [Figure 3-3, p. 96][F3-3]:

- **Shear force $V$** is positive when it acts upward on the left face of a
  slice and downward on its right face, so that the pair turns the slice
  clockwise.
- **Bending moment $M$** is positive when it bends the member concave up
  (sagging), which compresses the top and stretches the bottom.
- **Load intensity $q$** is positive upward (in $+y$). A downward distributed
  load of 5 kN/m is written $q = -5$ kN/m.
- $x$ runs along the member from its left end, and $y$ is positive upward.
- **Stress components**: normal stress is positive in tension. Shear stress
  $\tau_{xy}$ is positive when it acts in $+y$ on the face whose outward
  normal is $+x$ (and so in $+x$ on the $+y$ face), as in Shigley
  [§3-6, p. 102][S3-6].

![Positive V and M on both faces of a cut and on a slice of length dx](../weeks/week-02/figures/notation-sign-convention.png)

*Left: a member cut in two, with positive $V$ and $M$ on each cut face. Right:
a slice of length $dx$ with positive $V$ and $M$ on both faces. Drawn by
[make_diagrams.py](../weeks/week-02/figures/make_diagrams.py).*

With this convention the load, shear and moment relations are
$q = dV/dx$ ([Shigley Eq. (3-3), p. 96][E3-3]) and $V = dM/dx$
([Eq. (3-4), p. 96][E3-4]). Where Shigley draws a downward load as $w$, it
is the same relation with $w = -q$, so $dV/dx = -w$.

### Principal stresses and Mohr's circle

- In plane stress, the center and radius of Mohr's circle give the two
  in-plane principal stresses, $\sigma_A, \sigma_B = C \pm R$, with
  $\sigma_A \ge \sigma_B$.
- The three principal stresses, with the zero normal stress of a free
  surface counted, are ordered $\sigma_1 \ge \sigma_2 \ge \sigma_3$
  ([§3-7, p. 109][S3-7]). With $\sigma_A = 80$ and $\sigma_B = -20$ MPa, for
  example, $\sigma_1 = 80$, $\sigma_2 = 0$ and $\sigma_3 = -20$ MPa.
- On Mohr's circle, shear that turns the element clockwise is plotted above
  the $\sigma$ axis, and turning the element by $\phi$ moves its point
  $2\phi$ around the circle in the same direction ([§3-6, p. 102][S3-6]).
  Angles $\phi$ are positive counterclockwise.

### Deflection, twist and curvature

- **Deflection $y$** is positive upward, as in Shigley's beam tables
  ([Table A-9, p. 1047][TA-9]), so a sag is negative. The slope is
  $dy/dx$.
- **Angle of twist $\theta$** follows the right-hand rule about the shaft's
  axis.
- **A curved beam's moment $M$** is positive when it opens the curve, which
  puts the inner fiber in tension ([§3-18, p. 146][S3-18]). Radii $r$ are
  measured from the center of curvature.

### Pressure and interference

- **Pressure $p$** is positive when it pushes on the surface, so the radial
  stress at a pressurized surface is $\sigma_r = -p$
  ([§3-14, p. 138][S3-14]).
- **Interference $\delta$** is radial and positive for an interference fit:
  the shaft's radius minus the hub's bore radius before assembly, half the
  diametral interference $\delta_d$ ([§3-16, p. 144][S3-16]).

## Symbols

### Loads, geometry and sections

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $x$, $y$ | position along a member from its left end; the upward coordinate, and in $\sigma_x = -My/I$ the distance from the neutral axis | mm or m | Week 2, L3 | same |
| $l$ | length: of a span, a shaft, a fit or a column | mm or m | Week 1, L2 | same |
| $a$ | distance from a support or an end to a load | mm or m | Week 1, L2 | same ([Table A-9][TA-9]) |
| $F$ | a point force, the axial force in a bar, or the normal force on a curved beam's section | N | Week 1, L2 | same |
| $P$, $P_{cr}$ | the external tensile load on a bolted joint; the axial load on a column and its critical (buckling) value | N | Week 12, L33; Week 14, L36 | same ([§8-7, p. 459][S8-7]; [§4-12, p. 218][S4-12]) |
| $q$ | load intensity: distributed load per unit length, positive upward | N/m | Week 2, L3 | same ([Eq. (3-3)][E3-3]) |
| $m$, $g$, $W$ | mass; acceleration of gravity, 9.81 m/s²; weight, $W = mg$ | kg, m/s², N | Week 2, L4 | same |
| $W_t$ | tangential force on a gear tooth | N | Week 4, L9 | same |
| $R_A$, $R_B$; $M_A$ | support reaction at point A or B; the moment reaction at a fixed support A | N; N m | Week 2, L3 | numbers them $R_1$, $R_2$, $M_1$ in its examples |
| $V$, $M$, $T$ | internal shear force; internal bending moment; torque | N; N m; N m | Week 2, L3; Week 1, L2 for $T$ | same ([Figure 3-3][F3-3]) |
| $A$ | cross-sectional area | mm² | Week 1, L2 | same |
| $d$, $D$ | diameter; at a shoulder, $d$ is the smaller diameter and $D$ the larger | mm | Week 1, L2; Week 3, L7 | same ([Table A-15, p. 1060][TA-15]) |
| $d_o$, $d_i$ | outside and inside diameter of a tube or a vessel | mm | Week 3, Homework 2 | same |
| $r$ | radius: the radial distance in a shaft, a cylinder or a curved beam; the fillet or notch radius in a stress-concentration chart | mm | Week 1, L2 | same |
| $b$, $h$, $t$ | width and depth of a rectangular section, $h$ in the plane of bending; thickness of a wall or plate | mm | Week 3, L5 | same |
| $c$ | distance from the neutral axis to the outer fiber | mm | Week 3, L5 | same ([§3-10, p. 114][S3-10]) |
| $I$, $J$ | second moment of area; polar second moment of area | mm⁴ | Week 3, L5; Week 1, L2 | same ([Eq. (3-38)][E3-38]) |
| $Q$, $Z$ | first moment of area, for transverse shear; section modulus $I/c$ | mm³ | Week 3, L6; Week 3, L5 | same |
| $k$ | radius of gyration of a column's section, $k = \sqrt{I/A}$ | mm | Week 14, L36 | same ([§4-12, p. 218][S4-12]) |

### Stress, strain and deflection

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $\sigma$, $\tau$ | normal stress, positive in tension; shear stress | MPa | Week 1, L2 | same |
| $\sigma_x$, $\sigma_y$, $\tau_{xy}$ | stress components on the $x$ and $y$ faces of an element | MPa | Week 1, L2 | same ([§3-6, p. 102][S3-6]) |
| $\sigma_A$, $\sigma_B$ | the two in-plane principal stresses of plane stress, $\sigma_A \ge \sigma_B$ | MPa | Week 1, L2 | same in Chapter 5; [§3-6][S3-6] writes them $\sigma_1$, $\sigma_2$ |
| $\sigma_1$, $\sigma_2$, $\sigma_3$ | the three principal stresses, ordered $\sigma_1 \ge \sigma_2 \ge \sigma_3$ | MPa | Week 4, L8 | same ([§3-7, p. 109][S3-7]) |
| $\phi$, $\phi_p$ | rotation of a stress element, counterclockwise positive; the angle from $x$ to a principal direction | degrees | Week 1, L2 | same ([Eq. (3-13), p. 104][E3-13]) |
| $C$, $R$ | center and radius of Mohr's circle | MPa | Week 1, L2 | course symbols for the quantities in [Eq. (3-14)][E3-14] |
| $\tau_{\max}$ | the largest shear stress of the case the page names: $(\sigma_1 - \sigma_3)/2$ at a point, $Tr/J$ at a shaft's surface, or the neutral-axis value in transverse shear | MPa | Week 1, L2 | same |
| $\sigma'$ | von Mises stress | MPa | Week 6, L16 | same ([§5-5, p. 261][S5-5]) |
| $\sigma_0$, $\tau_0$ | nominal stress at a notch, as the stress-concentration chart defines it | MPa | Week 3, L7 | same ([§3-13, p. 136][S3-13]) |
| $\sigma_{\max}$, $\sigma_{\min}$ | the largest and smallest normal stress: at a notch, $\sigma_{\max} = K_t\sigma_0$; in fatigue, the extremes of a cycle | MPa | Week 3, L5 | same |
| $\epsilon$ | normal strain | none | Week 3, L5 | same |
| $E$, $G$, $\nu$ | modulus of elasticity, shear modulus, Poisson's ratio | GPa, GPa, none | Week 2, Lab 2 | same |
| $y$ | deflection of a beam, positive upward | mm | Week 5, L11 | same ([§4-3, p. 182][S4-3]) |
| $\theta$ | angle of twist of a shaft | rad | Week 2, Lab 2 | same ([Eq. (3-35), p. 126][E3-35]) |
| $\delta$ | a change of length (the elongation of a bar, the compression of a joint's members) or the radial interference of a fit | mm | Week 6, L15 | same |
| $\rho$ | radius of curvature of a bent beam | mm | Week 3, L5 | same |
| $\alpha$, $\Delta T$ | coefficient of thermal expansion; change of temperature | 1/°C; °C | Week 6, L15 | same |

### Strength and factors of safety

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $S_y$ | yield strength | MPa | Week 1, L2 | same ([Table A-20][TA-20]) |
| $S_{ut}$, $S_{uc}$ | ultimate strength in tension and in compression, $S_{uc}$ written as a positive number | MPa | Week 7, L17; L18 | same |
| $S_{sy}$ | shear yield strength | MPa | Week 6, L16 | same |
| $\epsilon_f$ | true strain at fracture: at least 0.05 for a ductile material | none | Week 7, L19 | same ([§5-3, p. 259][S5-3]) |
| $n$, $n_d$ | factor of safety; design factor | none | Week 1, L1 | same ([§1-11, p. 15][S1-11]) |
| $n_f$, $n_y$ | fatigue factor of safety; factor of safety against yielding on the first cycle | none | Week 8, L22 | same |

### Stress concentration and fatigue

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $K_t$, $K_{ts}$ | stress-concentration factor in bending or axial loading, and in torsion | none | Week 3, L7 | same ([§3-13, p. 136][S3-13]) |
| $K_f$, $K_{fs}$ | fatigue stress-concentration factor in bending or axial loading, and in torsion | none | Week 8, L21 | same ([§6-10, p. 332][S6-10]) |
| $q$, $q_s$ | notch sensitivity in bending or axial loading, and in torsion | none | Week 8, L21 | writes $q_s$ as $q_{\text{shear}}$ |
| $\sigma_a$, $\sigma_m$; $\tau_a$, $\tau_m$ | alternating and midrange normal stress; the same for shear. They are the stresses at the point, with $K_f$ or $K_{fs}$ applied at a notch | MPa | Week 8, L20 | same ([§6-11, p. 337][S6-11]) |
| $\sigma_a'$, $\sigma_m'$, $\sigma_{\max}'$ | von Mises alternating and midrange stresses; the von Mises stress at the peak of the cycle | MPa | Week 9, L23 | same ([§6-16, p. 359][S6-16]) |
| $\sigma_{ar}$ | completely reversed stress amplitude, the one an S-N line takes | MPa | Week 8, L20 | same |
| $S_e'$, $S_e$ | endurance limit of the rotating-beam test specimen; endurance limit of the part, after the Marin factors | MPa | Week 8, L20; L21 | same ([§6-8, p. 316][S6-8]) |
| $S_f$, $N$ | fatigue strength at a life of $N$ cycles; the life in cycles | MPa; cycles | Week 8, L20 | same |
| $a$, $b$, $f$ | constants of the S-N line $S_f = aN^b$; the fraction of $S_{ut}$ reached at $10^3$ cycles | MPa, none, none | Week 8, L20 | same ([§6-8, p. 316][S6-8]) |
| $k_a$, $k_b$, $k_c$, $k_d$, $k_e$ | Marin factors for surface, size, loading, temperature and reliability | none | Week 8, L21 | same ([§6-9, p. 321][S6-9]); its miscellaneous-effects factor $k_f$ is not used |
| $S_T$, $S_{RT}$; $z_a$ | tensile strength at the operating temperature and at room temperature; the transformation variate of a reliability | MPa; none | Week 8, L21 | same |
| $n_i$, $N_i$, $D$ | cycles run at level $i$; the life at that level; the damage $D = \sum n_i/N_i$ | cycles; none | Week 9, L25 | same ([§6-17, p. 363][S6-17]) |

### Pressure vessels, press fits and curved beams

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $p$, $p_i$, $p_o$ | pressure; pressure inside and outside a cylinder; at a fit, the interface pressure | MPa | Week 10, L27 | same ([§3-14, p. 138][S3-14]) |
| $r_i$, $r_o$ | inside and outside radius of a cylinder, a hub or a curved beam; in a fit, $r_i$ is the shaft's bore (0 if solid) | mm | Week 10, L27 | same |
| $\sigma_t$, $\sigma_r$, $\sigma_l$ | tangential (hoop), radial and longitudinal stress | MPa | Week 10, L27 | same |
| $R$ (fit) | interface radius of a press or shrink fit | mm | Week 11, L29 | same ([§3-16, p. 144][S3-16]) |
| $\delta_o$, $\delta_i$, $\delta_d$ | growth of the hub's bore; change of the shaft's radius (negative); diametral interference $2\delta$ | mm | Week 11, L29 | same |
| $f$ (friction) | coefficient of friction | none | Week 11, L29 | same |
| $r_c$, $r_n$, $e$ | radius of the centroidal axis and of the neutral axis of a curved beam; $e = r_c - r_n$ | mm | Week 11, L30 | same ([§3-18, p. 146][S3-18]) |
| $c_i$, $c_o$; $\sigma_i$, $\sigma_o$ | distance from the neutral axis to the inner and outer fibers; the stress there | mm; MPa | Week 11, L30 | same |

### Bolted joints and columns

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $F_i$, $A_t$ | preload in a bolt; tensile-stress area of its thread | N; mm² | Week 4, L10 | same |
| $S_p$ | proof strength of a bolt | MPa | Week 11, L31 | same ([§8-6, p. 455][S8-6]) |
| $K$ | torque coefficient, in $T = K F_i d$ | none | Week 11, L31 | same ([§8-8, p. 461][S8-8]) |
| $k_b$, $k_m$ | stiffness of the bolt and of the clamped members | N/mm | Week 12, L33 | same ([§8-4, p. 448][S8-4]; [§8-5, p. 451][S8-5]) |
| $C$ (joint) | joint constant, $C = k_b/(k_b + k_m)$ | none | Week 12, L33 | same ([§8-7, p. 459][S8-7]) |
| $C$ (column) | end-condition constant of a column | none | Week 14, L36 | same ([§4-12, p. 218][S4-12]) |
| $l/k$ | slenderness ratio of a column | none | Week 14, L36 | same |

## Symbols that collide

Shigley reuses some letters across chapters, and a few course symbols meet
Shigley's. The rule the course follows for each:

- **$\sigma_1$, $\sigma_2$ against $\sigma_A$, $\sigma_B$**: $\sigma_A$ and
  $\sigma_B$ are always the in-plane pair from $C \pm R$, and $\sigma_1$,
  $\sigma_2$, $\sigma_3$ always the three ordered principal stresses. Shigley's
  §3-6 calls the in-plane pair $\sigma_1$ and $\sigma_2$, which disagrees
  with the ordering whenever $\sigma_B < 0$; the course does not.
- **$K_t$, $K_f$, $k$ and $k_a$ to $k_e$**: a capital $K$ with a subscript
  is a stress-concentration factor ($K_t$, $K_{ts}$, $K_f$, $K_{fs}$), and $K$
  alone is a bolt's torque coefficient. Lowercase $k_a$ to $k_e$ are the
  Marin factors, always with their letter (never a bare $k$ for one of
  them). A stiffness always carries a subscript ($k_b$, $k_m$), and $k$ alone
  is a column's radius of gyration. Shigley writes $k_b$ for both the Marin
  size factor and the bolt stiffness, so a page that needs both writes "size
  factor $k_b$" for the Marin one.
- **$\theta$ and $\phi$**: $\theta$ is a shaft's angle of twist; $\phi$ is
  the rotation of a stress element. The slope of a deflected beam is written
  $dy/dx$ (Shigley also calls it $\theta$), and $d\phi$ is the angle of a
  curved-beam element in L30's derivation.
- **$y$**: the upward coordinate. In a stress formula it is the distance from
  the neutral axis; in a deflection formula, and in Table A-9, it is the
  deflection. A page that uses both says which in words.
- **$\delta$ and $y$**: $\delta$ is a change of length or the interference of
  a fit, never the deflection of a beam, which is $y$.
- **$R$ and $R_A$**: $R$ alone is the radius of Mohr's circle, and in a press
  fit the interface radius (Shigley's letter in §3-16); a support reaction
  always carries the point's subscript. In fatigue, Shigley's stress ratio
  $R = \sigma_{\min}/\sigma_{\max}$ and the reliability $R$ of L26 are
  defined on the page that uses them.
- **$C$**: the center of Mohr's circle, the joint constant of a bolted joint,
  and the end-condition constant of a column, which never meet on one page;
  $C_1$, $C_2$ are constants of integration. Points are always called "point
  C" in the text.
- **$n$ and $N$**: $n$ is a factor of safety, with a subscript for its kind
  ($n_d$, $n_f$, $n_y$). In Miner's rule $n_i$ counts cycles and always
  carries its $i$. $N$ is a life in cycles, and on bolted-joint pages
  Shigley's number of bolts. Rotational speed is written in words with its
  units (rev/min), and so are a thread's number of starts and a buckling
  mode's number.
- **$a$ and $b$**: the constants of the S-N line. The surface factor's
  constants, also $a$ and $b$ in Shigley, appear only inside
  $k_a = aS_{ut}^{\,b}$ and are given with the finish. $a$ is also the
  position of a load in Table A-9, and $b$ a section's width; a page that
  needs two of these says which.
- **$f$**: the fraction of $S_{ut}$ reached at $10^3$ cycles in the S-N
  line, and the coefficient of friction in a press fit or a thread. The
  coefficient of friction is never written $\mu$.
- **$D$**: the larger diameter at a shoulder, and the damage in Miner's rule,
  $D = \sum n_i/N_i$, only there.
- **$F$ and $P$**: every force is $F$, except Shigley's $P$ for the external
  load on a bolted joint and the axial load on a column.
- **$A$ and $B$**: $A$ is an area. In a thick-walled cylinder $A$ and $B$ are
  the two constants of the solution ([§3-14, p. 138][S3-14]), only in those
  equations. As subscripts they name the in-plane principal stresses, so the
  stress at a point labeled A is described in words ("$\sigma_x$ at point
  A").
- **$e$**: $r_c - r_n$ in a curved beam, and the eccentricity of the load on
  a column.
- **$\sigma_i$**: the stress at a curved beam's inner fiber. A bolt's preload
  stress is written $F_i/A_t$.
- **$p$**: a pressure. A thread's pitch, also $p$ in Shigley, appears only in
  thread geometry.
- **$\sigma_0$**: the nominal stress at a notch; the course does not write it
  $\sigma_{\text{nom}}$.
- **$\sigma_a$ and $\sigma_{ar}$**: $\sigma_a$ is the alternating stress at the
  point, with $K_f$ applied at a notch, so the alternating bending stress at
  a fillet is $\sigma_a = K_f\sigma_0$. An S-N line takes the completely
  reversed amplitude $\sigma_{ar}$, which equals $\sigma_a$ when
  $\sigma_m = 0$.
- **$\tau_{\max}$**: always the largest shear stress of the case the page
  names. The largest in-plane shear stress is $R$.
- **$q$**: load intensity in Chapter 3, and notch sensitivity in Chapter 6.
  Notch sensitivity only ever appears beside $K_t$ and $K_f$; anywhere else,
  $q$ is a load per unit length.
- **$w$**: Shigley draws some downward distributed loads as $w$ (so
  $w = -q$), and $w$ is also a width. The course writes every distributed load
  as $q$ with its sign, and keeps $w$ for widths.
- **$\epsilon$**: a normal strain, including the true strain at fracture
  $\epsilon_f$.
- **$\alpha$**: the coefficient of thermal expansion. A thread's half-angle,
  also $\alpha$ in Shigley, appears only in thread geometry.

<!-- shigley-links -->
[E3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/6[data-uuid-7e376cf8afc944c68a9fcaf1819e46cc]/2[data-uuid-ef55bb9b65824fd08c8860843d6ab380]/2[data-uuid-7553d3b8377f4b30b2a0b1174fbc0145]/2/2/4[data-uuid-5293d669ca144cf5886a8a594c64aafe]
[E3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]
[E3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/20[data-uuid-dbb00178003749e0ae2284a6f37166de]/2[data-uuid-ac8178012aa84c72b01dd9a00c693476]/2[data-uuid-566336259edc4268a7326715054f05fc]/2/2/4[data-uuid-d5364d0a47444df5aec1d7a4a7d4b1b9]
[E3-35]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/14[data-uuid-c32ff8312b61439790c131d310f9a93c]/2[data-uuid-2f0da1185ee7449dac48bd95c84715bf]/2[data-uuid-0ada269c47bd47c0bd7707423ddf213e]/2/2/4[data-uuid-7cb609f8fdad489495a2c9235bdc2e02]
[E3-38]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/34[data-uuid-a1d16720516b4ee8849a8df65d4ed8ea]/2[data-uuid-36ced6b5d2974cdda7ea7edbf5c7347d]/2[data-uuid-5e594735bc4a48ffae278d225a27d6e8]/2/2/4[data-uuid-89a33203b97d48cd933b0d44fd545370]
[E3-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/20[data-uuid-dbb00178003749e0ae2284a6f37166de]/2[data-uuid-ac8178012aa84c72b01dd9a00c693476]/2[data-uuid-566336259edc4268a7326715054f05fc]/2/6/4[data-uuid-443826a5d98b405f8e5a711e73399466]
[F3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/36[data-uuid-290236abb4fb452fad2e861a94a32512]/4/2[data-uuid-25b57905bbd143b3831680682ea08608]/2[data-uuid-e7625a3206674e99a6b01d4e2e449475]/4/1:13[nti%2Con%20]
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S3-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4
[S3-18]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S4-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4
[S4-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4
[S5-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/210[data-uuid-157c0bf43d7d4b0aa6468fd8ec9f1008]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[S6-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4
[S6-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4
[S6-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4
[S6-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S8-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/306[data-uuid-1e41c714a81b48f8b511f205c8c0b2ec]!/4
[S8-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/308[data-uuid-1e98eb2c914445f79c3cdf6b5b4e26bd]!/4
[S8-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4
[S8-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4
[S8-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
