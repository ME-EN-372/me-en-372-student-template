# Notation and sign conventions

Every page, presentation, homework set, key and exam in this course uses the
symbols on this page, and they follow Shigley. Each symbol has one meaning in
the course. Where Shigley uses one letter for two things, or the course adds a
symbol of its own, [Symbols that collide](#symbols-that-collide) gives the
course's choice. Most pages use SI units: lengths in mm (or m for spans),
forces in N, and stresses in MPa, which is N/mm². A page that works in US
customary units says so.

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
$q = dV/dx$ and $V = dM/dx$ (Shigley [§3-2, p. 94][S3-2]). Where Shigley draws a downward load as $w$, it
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

Most subscripts mean the same on every symbol: $i$ and $o$ are inside and
outside (or inner and outer), $\max$ and $\min$ the largest and smallest
value, and a point's letter, or a word that names a point, the value at
that point ($V_A$, $M_B$, $y_{\text{tip}}$). Other capital subscripts abbreviate a word, as the tables
say ($T_R$ for raising, $S_T$ for temperature, $C_S$ for strength). The
exceptions are in the tables too: $\sigma_A$ and $\sigma_B$ are the
in-plane principal stresses, $F_i$ is a bolt's preload, and in Miner's rule
$i$ counts the load levels.

### Loads, geometry and sections

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $x$, $y$ | position along a member from its left end; the upward coordinate, and in $\sigma_x = -My/I$ the distance from the neutral axis | mm or m | Week 2, L3 | same |
| $l$ | length: of a span, a shaft, a fit or a column | mm or m | Week 1, L2 | same |
| $a$; $b$; $s$ | distance from a support or an end to a load; a second such distance where a page needs two (L9 Example 1's pulley overhang); an overhang from a support or a section to an end force (L10, Homework 3 Problem 1) | mm or m | Week 1, L2; Week 4, L9; Week 4, L10 | same for $a$ and $b$ ([Table A-9][TA-9]); $s$ is a course symbol |
| $F$ | a point force, the axial force in a bar, or the normal force on a curved beam's section | N | Week 1, L2 | same |
| $F_a$ (Week 4) | the axial force on a shaft that also carries a transverse force $F$ | N | Week 4, L8 | course symbol |
| $P$, $P_{cr}$ | the external tensile load on a bolted joint; the axial load on a column and its critical (buckling) value | N | Week 12, L33; Week 14, L36 | same ([§8-7, p. 459][S8-7]; [§4-12, p. 218][S4-12]) |
| $q$ | load intensity: distributed load per unit length, positive upward | N/m | Week 2, L3 | same ([§3-2, p. 94][S3-2]) |
| $m$, $g$, $W$ | mass; acceleration of gravity, 9.81 m/s²; weight, $W = mg$ | kg, m/s², N | Week 1, L1; Week 2, L4 for $W$ | same |
| $F_t$, $F_r$; $r_p$ | the tangential and radial parts of a gear's force at its pitch circle; the pitch radius | N; mm | Week 4, L9 | writes the two parts $W_t$ and $W_r$ in its gear chapters, as L9 says |
| $R_A$, $R_B$ | support reaction at point A or B | N | Week 2, L3 | numbers them $R_1$, $R_2$ in its examples |
| $V_A$, $V_B$, $M_A$, $M_B$, $x_A$, $x_B$ | a quantity at a named point: the shear, the moment or the position at A or B; at a fixed support A, $M_A$ is the moment the support carries | as the quantity | Week 2, L3 | same in [§3-2][S3-2]; numbers a fixed end's moment $M_1$ in its examples |
| $V$, $M$, $T$ | internal shear force; internal bending moment; torque | N; N m; N m | Week 2, L3; Week 1, Lab 1 for $M$; Week 1, L2 for $T$ | same ([Figure 3-3][F3-3]) |
| $H$, $\omega$ | power a shaft transmits; its angular speed, so $T = H/\omega$ | W; rad/s | Week 4, L9 | same |
| $M_0$ | a concentrated couple applied to a beam, a load rather than an internal moment | N m | Exam 1 practice; L3 in words | course symbol; L3 describes the couple in words |
| $A$ | cross-sectional area | mm² | Week 1, L2 | same |
| $d$, $D$ | diameter; at a shoulder, $d$ is the smaller diameter and $D$ the larger | mm | Week 1, L2; Week 3, L5 | same ([Table A-15, p. 1060][TA-15]) |
| $d_o$, $d_i$ | outside and inside diameter of a tube or a vessel | mm | Week 1, L2 | same |
| $r$ | radius: the radial distance in a shaft, a cylinder or a curved beam; the fillet or notch radius in a stress-concentration chart | mm | Week 1, L2 | same for a cylinder, a curved beam and a chart; in torsion it writes the radial distance $\rho$ ([§3-12, p. 126][S3-12]) |
| $b$, $h$, $t$; $b_i$, $h_i$ | width and depth of a rectangular section, $h$ in the plane of bending; thickness of a wall or plate; inside width and depth of a rectangular tube | mm | Week 1, Lab 1; Week 3, L5 for $h$ | same |
| $w$ | width of a plate in a stress-concentration chart, as in $d/w$ | mm | Week 3, L7 | same ([Table A-15, p. 1060][TA-15]) |
| $c$ | distance from the neutral axis to the outer fiber | mm | Week 1, Lab 1 | same ([§3-10, p. 114][S3-10]) |
| $I$, $J$ | second moment of area; polar second moment of area | mm⁴ | Week 1, Lab 1; Week 1, L2 | same ([§3-10, p. 114][S3-10]; [§3-12, p. 126][S3-12]) |
| $I_x$, $I_y$; $I_{\text{net}}$; $I_{\min}$ | second moment about the x or the y axis; second moment of the section left at a hole; the smallest second moment of the case the page names (a section's weak-axis value for buckling, or the least value that meets a deflection limit) | mm⁴ | Week 13, Lab 13; Week 1, Lab 1; Week 14, L37 | a subscript names the axis in Shigley too ([§3-10, p. 114][S3-10]); $I_{\text{net}}$ and $I_{\min}$ are course symbols |
| $Q$, $Z$ | first moment of area, for transverse shear; section modulus $I/c$ | mm³ | Week 3, L6; Week 3, L5 | same |
| $y_1$ (cut); $A'$, $\bar{y}'$; $\bar{y}$ | the height of a cut above the neutral axis (not the deflection $y_1$ of Week 5); the area beyond the cut and the distance of its centroid from the neutral axis; the height of a section's centroid | mm; mm²; mm; mm | Week 3, L6; Week 3, L5 | same ([§3-11, p. 118][S3-11]) |
| $f$ (shear flow) | shear force per unit length along a joint, $f = VQ/I$ | N/mm | Week 3, L6 | course symbol; Shigley writes $q$, which the course keeps for the load intensity ([§3-11, p. 118][S3-11]) |
| $a$, $b$ (ellipse) | the half-axes of an elliptical hole, across and along the load | mm | Week 3, L7 | course symbols, after Inglis (1913) |
| $k$ | radius of gyration of a column's section, $k = \sqrt{I/A}$ | mm | Week 13, Lab 13; Week 14, L36 | same ([§4-12, p. 218][S4-12]) |

### Stress, strain and deflection

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $\sigma$, $\tau$ | normal stress, positive in tension; shear stress | MPa | Week 1, L2 | same |
| $\sigma_x$, $\sigma_y$, $\tau_{xy}$; $\sigma_z$, $\tau_{yz}$, $\tau_{zx}$ | stress components on the $x$ and $y$ faces of an element; the components that a general (three-dimensional) state adds | MPa | Week 1, L2; Week 4, L10 | same ([§3-6, p. 102][S3-6]; [§3-7, p. 109][S3-7]) |
| $\sigma_A$, $\sigma_B$ | the two in-plane principal stresses of plane stress, $\sigma_A \ge \sigma_B$ | MPa | Week 1, L2 | same in Chapter 5; [§3-6][S3-6] writes them $\sigma_1$, $\sigma_2$ |
| $\sigma_1$, $\sigma_2$, $\sigma_3$ | the three principal stresses, ordered $\sigma_1 \ge \sigma_2 \ge \sigma_3$ | MPa | Week 1, L2 | same ([§3-7, p. 109][S3-7]) |
| $I_1$, $I_2$, $I_3$ | stress invariants: the coefficients of the cubic $\lambda^3 - I_1\lambda^2 + I_2\lambda - I_3 = 0$ whose roots are the principal stresses | MPa, MPa², MPa³ | Week 4, L10 | writes the cubic's coefficients out in full ([§3-7, p. 109][S3-7]) |
| $\phi$, $\phi_p$ | rotation of a stress element, counterclockwise positive; the angle from $x$ to a principal direction | degrees | Week 1, L2 | same ([§3-6, p. 102][S3-6]) |
| $C$, $R$ | center and radius of Mohr's circle | MPa | Week 1, L2 | course symbols; Shigley writes the center and radius out in full ([§3-6, p. 102][S3-6]) |
| $\tau_{\max}$; $\tau_i$ | the largest shear stress of the case the page names: $(\sigma_1 - \sigma_3)/2$ at a point, $Tr/J$ at a shaft's surface, or the neutral-axis value in transverse shear; the torsional shear stress at a tube's inside surface | MPa | Week 1, L2; Exam 1 practice for $\tau_i$ | same |
| $\tau_V$ | the part of a shear stress that the shear force $V$ causes, added to the torsional part at a point | MPa | Week 4, L8 | course symbol |
| $\sigma'$ | von Mises stress | MPa | Week 6, L16 | same ([§5-5, p. 261][S5-5]) |
| $\sigma_0$, $\tau_0$ | nominal stress at a notch, as the stress-concentration chart defines it | MPa | Week 1, Lab 1; Week 3, L7 | same ([§3-13, p. 136][S3-13]) |
| $\sigma_{\max}$, $\sigma_{\min}$ | the largest and smallest normal stress: at a notch, $\sigma_{\max} = K_t\sigma_0$; in fatigue, the extremes of a cycle | MPa | Week 3, L5 | same |
| $\epsilon$; $\epsilon_t$ | normal strain; the tangential (hoop) strain of a cylinder | none | Week 3, L5; Week 10, L27 | same |
| $E$, $G$, $\nu$ | modulus of elasticity, shear modulus, Poisson's ratio | GPa, GPa, none | Week 1, Lab 1; Week 2, Lab 2 for $G$ | same |
| $y$, $y_{\max}$; $y_1$, $y_2$ | deflection of a beam, positive upward, and its largest value; the deflections of separate load cases, added by superposition (also named for their load, as $y_F$ and $y_q$) | mm | Week 5, L11 | same ([§4-3, p. 182][S4-3]) |
| $\theta$; $\theta_A$ | angle of twist of a shaft; on a deflection page, the slope $dy/dx$ of a beam, and $\theta_A$ its value at point A | rad | Week 2, Lab 2; Week 5, L11 | same ([§3-12, p. 126][S3-12]; [§4-3, p. 182][S4-3]) |
| $\delta$ | a change of length (the elongation of a bar, the compression of a joint's members) or the radial interference of a fit | mm | Week 5, L11 | same |
| $\rho$ | radius of curvature of a bent beam | mm | Week 3, L5 | same |
| $\alpha$, $\Delta T$ | coefficient of thermal expansion; change of temperature | 1/°C; °C | Week 6, L15 | same |

### Strength and factors of safety

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $S_y$ | yield strength | MPa | Week 1, L1 | same ([Table A-20, p. 1074][TA-20]) |
| $S_{ut}$, $S_{uc}$ | ultimate strength in tension and in compression, $S_{uc}$ written as a positive number | MPa | Week 7, L17; L18 | same |
| $S_{sy}$ | shear yield strength | MPa | Week 6, L16 | same |
| $\epsilon_f$ | true strain at fracture: at least 0.05 for a ductile material | none | Week 7, L19, in words; the equation sheet | same ([§5-3, p. 259][S5-3]) |
| $n$, $n_d$ | factor of safety; design factor | none | Week 1, L1 | same ([§1-11, p. 15][S1-11]) |
| $n_f$, $n_y$ | fatigue factor of safety; factor of safety against yielding on the first cycle | none | Week 8, L22 | same |
| $\mu$, $\hat\sigma$; $z$, $\Phi(z)$ | mean and standard deviation of a quantity, as $\mu_S$ and $\hat\sigma_S$ for a strength; the standard normal variable and the probability below it | as the quantity; none | Week 10, L26 | same ([§1-12, p. 18][S1-12]) |
| $R$, $p_f$ (reliability) | reliability, and probability of failure $p_f = 1 - R$ | none | Week 10, L26 | same ([§1-12, p. 18][S1-12]) |
| $C_S$, $C_\sigma$; $\bar n$; $m$ (margin) | coefficients of variation $\hat\sigma/\mu$ of a strength and of a stress; the design factor of the means, $\mu_S/\mu_\sigma$; the margin $m = S - \sigma$ | none; none; MPa | Week 10, L26 | same ([§1-13, p. 22][S1-13]) |

### Stress concentration and fatigue

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $K_t$, $K_{ts}$ | stress-concentration factor in bending or axial loading, and in torsion | none | Week 1, Lab 1; Week 3, L7 | same ([§3-13, p. 136][S3-13]) |
| $K_f$, $K_{fs}$ | fatigue stress-concentration factor in bending or axial loading, and in torsion | none | Week 8, L21 | same ([§6-10, p. 332][S6-10]) |
| $q$, $q_s$ | notch sensitivity in bending or axial loading, and in torsion | none | Week 8, L21 | writes $q_s$ as $q_{\text{shear}}$ |
| $\sigma_a$, $\sigma_m$; $\tau_a$, $\tau_m$ | alternating and midrange normal stress; the same for shear. They are the stresses at the point, with $K_f$ or $K_{fs}$ applied at a notch | MPa | Week 8, L20 | same ([§6-11, p. 337][S6-11]) |
| $\sigma_a'$, $\sigma_m'$, $\sigma_{\max}'$ | von Mises alternating and midrange stresses; the von Mises stress at the peak of the cycle | MPa | Week 9, L23 | same ([§6-16, p. 359][S6-16]) |
| $\sigma_{ar}$ | completely reversed stress amplitude, the one an S-N line takes | MPa | Week 8, L20 | same |
| $S_a$, $S_m$ | alternating and midrange strength: where a load line meets a fatigue failure line | MPa | Week 8, Homework 7; Week 12, L34 | same ([§6-13, p. 345][S6-13]) |
| $F_a$, $F_m$; $M_a$, $M_m$; $T_a$, $T_m$ | alternating and midrange force, bending moment and torque | N; N m; N m | Week 8, Homework 7; Week 9, L24 | same ([§6-11, p. 337][S6-11]; [§7-4, p. 392][S7-4]) |
| $S_e'$, $S_e$ | endurance limit of the rotating-beam test specimen; endurance limit of the part, after the Marin factors | MPa | Week 8, L20; L21 | same ([§6-8, p. 316][S6-8]) |
| $S_f$, $N$ | fatigue strength at a life of $N$ cycles; the life in cycles | MPa; cycles | Week 8, L20 | same |
| $a$, $b$, $f$ | constants of the S-N line $S_f = aN^b$; the fraction of $S_{ut}$ reached at $10^3$ cycles | MPa, none, none | Week 8, L20 | same ([§6-8, p. 316][S6-8]) |
| $k_a$, $k_b$, $k_c$, $k_d$, $k_e$ | Marin factors for surface, size, loading, temperature and reliability | none | Week 8, L21 | same ([§6-9, p. 321][S6-9]); its miscellaneous-effects factor $k_f$ is not used |
| $d_e$ | effective diameter, for the size factor of a part that is not a round bar in rotating bending | mm | Week 8, L21 | same ([§6-9, p. 321][S6-9]) |
| $S_T$, $S_{RT}$; $z_a$ | tensile strength at the operating temperature and at room temperature; the transformation variate of a reliability | MPa; none | Week 8, L21 | same |
| $n_i$, $N_i$, $D$ | cycles run at level $i$; the life at that level; the damage $D = \sum n_i/N_i$ | cycles; none | Week 9, L25 | same ([§6-17, p. 363][S6-17]) |

### Pressure vessels, press fits and curved beams

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $p$, $p_i$, $p_o$ | pressure; pressure inside and outside a cylinder; at a fit, the interface pressure | MPa | Week 4, L10; Week 10, L27 | same ([§3-14, p. 138][S3-14]) |
| $r_i$, $r_o$ | inside and outside radius of a cylinder, a hub or a curved beam; in a fit, $r_i$ is the shaft's bore (0 if solid) | mm | Week 4, L10; Week 10, L27 | same |
| $\sigma_t$, $\sigma_r$, $\sigma_l$ | tangential (hoop), radial and longitudinal stress | MPa | Week 4, L10; Week 10, L27 | same |
| $R$ (fit) | interface radius of a press or shrink fit | mm | Week 11, L29 | same ([§3-16, p. 144][S3-16]) |
| $F_n$ | normal force on a fit's interface, $F_n = 2\pi R l p$ | N | Week 11, Lab 11 | course symbol |
| $\delta_o$, $\delta_i$, $\delta_d$ | growth of the hub's bore; change of the shaft's radius (negative); diametral interference $2\delta$ | mm | Week 11, L29 | same |
| $E_o$, $\nu_o$; $E_i$, $\nu_i$ | modulus and Poisson's ratio of the outer member (the hub) and of the inner member (the shaft) of a fit | GPa, none | Week 11, L29 | same |
| $f$ (friction) | coefficient of friction | none | Week 1, L1 | same |
| $r_c$, $r_n$, $e$ | radius of the centroidal axis and of the neutral axis of a curved beam; $e = r_c - r_n$ | mm | Week 11, L30 | same ([§3-18, p. 146][S3-18]) |
| $e$ (load) | the eccentricity of a load: the distance from its line of action to the centroid of the section it bends, as for L18's arbor press | mm | Week 7, L18 | same as a column's eccentricity ([§4-14, p. 223][S4-14]) |
| $c_i$, $c_o$; $\sigma_i$, $\sigma_o$ | distance from the neutral axis to the inner and outer fibers; the stress there | mm; MPa | Week 11, L30 | same |

### Bolted joints and columns

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $F_i$, $A_t$ | preload in a bolt; tensile-stress area of its thread | N; mm² | Week 11, L31 | same |
| $S_p$, $F_p$ | proof strength of a bolt; its proof load, $F_p = A_t S_p$ | MPa; N | Week 11, L31 | same ([§8-6, p. 455][S8-6]) |
| $d_m$, $d_c$, $f_c$ | mean diameter of a power screw's thread; mean diameter of its thrust collar, and the collar's coefficient of friction | mm; mm; none | Week 11, L31 | same ([§8-2, p. 438][S8-2]) |
| $T_R$, $T_L$, $T_c$ | torque to raise and to lower a load with a power screw; torque to turn its collar | N mm | Week 11, L31 | same ([§8-2, p. 438][S8-2]) |
| $l$ (screw), $\lambda$ | lead of a power screw, the distance its nut advances in one turn; its lead angle, $\tan\lambda = l/(\pi d_m)$ | mm; degrees | Week 11, L31 | same ([§8-2, p. 438][S8-2]) |
| $K$ | torque coefficient, in $T = K F_i d$ | none | Week 11, L31 | same ([§8-8, p. 461][S8-8]) |
| $k_b$, $k_m$ | stiffness of the bolt and of the clamped members | N/mm | Week 12, L33 | same ([§8-4, p. 448][S8-4]; [§8-5, p. 451][S8-5]) |
| $A_d$, $l_d$, $l_t$ | area of a bolt at its major diameter; lengths of its unthreaded and threaded parts within the grip | mm²; mm | Week 12, L33 | same ([§8-4, p. 448][S8-4]) |
| $L$, $L_T$ | a bolt's length under its head and its threaded length; the grip is $l$ | mm | Week 12, L33 | same ([§8-4, p. 448][S8-4]) |
| $F_b$, $F_m$ | the bolt's tension and the members' force under an external load $P$: $F_b = CP + F_i$, $F_m = (1 - C)P - F_i$ | N | Week 12, L33 | same ([§8-7, p. 459][S8-7]) |
| $\sigma_i$ (bolt) | a bolt's preload stress, $F_i/A_t$, in L34 only | MPa | Week 12, L34 | same ([§8-11, p. 468][S8-11]) |
| $V$, $e$ (bolt group); $F'$, $F''_j$; $r_j$ | a load in the plane of a bolted joint, and the perpendicular distance from the bolt group's centroid to its line of action, so $M = Ve$; the primary shear on each bolt, $V/N$, and the secondary shear on bolt $j$, $Mr_j/\sum r^2$; bolt $j$'s distance from the centroid | N; mm; N; N; mm | Week 12, L34 | the method of [§8-12, p. 475][S8-12] |
| $P_0$; $n_L$, $n_0$, $n_p$ | the external load at which the joint separates; the load factor against the bolt reaching its proof load, the factor against separation, and the bolt's whole tension against its proof load, $n_p = S_pA_t/(CP + F_i)$ | N; none | Week 12, L33 | same ([§8-9, p. 464][S8-9]) |
| $C$ (joint) | joint constant, $C = k_b/(k_b + k_m)$ | none | Week 12, L33 | same ([§8-7, p. 459][S8-7]) |
| $C$ (column) | end-condition constant of a column | none | Week 14, L36 | same ([§4-12, p. 218][S4-12]) |
| $K$ (column) | effective-length factor, $K = 1/\sqrt{C}$, in the ruler-buckling activity only | none | Ruler-buckling activity | course symbol, from steel design practice; L36 writes $C$ |
| $l/k$; $(l/k)_1$ | slenderness ratio of a column; its value where the Euler and Johnson curves meet, $(l/k)_1 = (2\pi^2 CE/S_y)^{1/2}$ | none | Week 13, Lab 13 | same ([§4-12, p. 218][S4-12]; [§4-13, p. 221][S4-13]) |
| $\sigma_c$; $e$ (column) | the largest compressive stress in an eccentrically loaded column, from the secant formula; the eccentricity of its load | MPa; mm | Week 14, L37 | same ([§4-14, p. 223][S4-14]) |

### Gears and rolling bearings (L35, L40)

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $W^t$ | a gear's transmitted (tangential) load at the pitch circle in the Lewis equation; L9's $F_t$ | N | Week 13, L35 | same ([§14-1, p. 758][S14-1]) |
| $F$ (gear), $m$, $N$ (gear), $Y$ | a gear tooth's face width; the module, pitch diameter per tooth; the number of teeth; the Lewis form factor | mm; mm; none; none | Week 13, L35 | same ([§14-1, p. 758][S14-1]) |
| $K_v$, $V$, $n$ (gear) | the velocity factor; the pitch-line velocity; the gear's speed | none; m/s; rev/min | Week 13, L35 | same ([§14-1, p. 758][S14-1]) |
| $C_{10}$, $L_{10}$ | a rolling bearing's catalog load rating; the rating life that goes with it, the revolutions that 90 percent of identical bearings reach | N; rev | Week 15, L40 | same ([§11-2, p. 593][S11-2]; [§11-3, p. 594][S11-3]) |
| $F_D$, $L_D$ | the design load on a bearing; its life at that load, $L_D = (C_{10}/F_D)^a L_{10}$, with $a = 3$ for a ball bearing | N; rev | Week 15, L40 | same ([§11-3, p. 594][S11-3]) |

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
- **$\theta$ and $\phi$**: $\theta$ is a shaft's angle of twist, and on a
  deflection page the slope $dy/dx$ of a beam, as Shigley writes it
  ([§4-3, p. 182][S4-3]). A page that has both, as L13 does, writes each
  slope with its point ($\theta_A$) and names the twist in words. $\phi$ is
  the rotation of a stress element; in L30's derivation it is the angle a
  curved-beam element spans, and $d\phi$ the rotation of its end face.
- **$y$**: the upward coordinate. In a stress formula it is the distance from
  the neutral axis; in a deflection formula, and in Table A-9, it is the
  deflection. A page that uses both says which in words.
- **$\delta$ and $y$**: $\delta$ is a change of length or the interference of
  a fit, never the deflection of a beam, which is $y$.
- **$R$ and $R_A$**: $R$ alone is the radius of Mohr's circle, in a press
  fit the interface radius (Shigley's letter in §3-16), and in L26 the
  reliability. A support reaction always carries the point's subscript. In
  fatigue, Shigley's stress ratio $R = \sigma_{\min}/\sigma_{\max}$ is
  defined on the page that uses it.
- **$C$**: the center of Mohr's circle, the joint constant of a bolted joint,
  and the end-condition constant of a column, which never meet on one page;
  $C_1$, $C_2$ are constants of integration, in L26 $C_S$ and $C_\sigma$
  are coefficients of variation, and in L40 $C_{10}$ is a bearing's catalog
  rating. Points are always called "point C" in the
  text.
- **$n$ and $N$**: $n$ is a factor of safety, with a subscript for its kind
  ($n_d$, $n_f$, $n_y$). In Miner's rule $n_i$ counts cycles and always
  carries its $i$. $N$ is a life in cycles, and on bolted-joint pages
  Shigley's number of bolts. Rotational speed is $\omega$ in rad/s, or words
  with units (rev/min), and a thread's number of starts and a buckling mode's
  number are written in words.
- **$a$ and $b$**: the constants of the S-N line. The surface factor's
  constants, also $a$ and $b$ in Shigley, appear only inside
  $k_a = aS_{ut}^{\,b}$ and are given with the finish. $a$ is also the
  position of a load in Table A-9, and $b$ a section's width; a page that
  needs two of these says which. Neuber's constant $\sqrt{a}$ appears only
  inside the notch-sensitivity equation (L21 and the homework that uses
  it), in the units that equation states, and in a bearing's life equation
  (L35, L40) $a$ is the life exponent.
- **$f$**: the fraction of $S_{ut}$ reached at $10^3$ cycles in the S-N
  line, and the coefficient of friction in a press fit or a thread. The
  coefficient of friction is never written $\mu$, which in L26 is a mean.
- **$D$**: the larger diameter at a shoulder, and the damage in Miner's rule,
  $D = \sum n_i/N_i$, only there.
- **$F$ and $P$**: every force is $F$, except Shigley's $P$ for the external
  load on a bolted joint and the axial load on a column. L35's Lewis equation
  keeps Shigley's gear symbols ([§14-1, p. 758][S14-1]): $W^t$ the
  transmitted load (L9's $F_t$), $F$ the face width, $m$ the module, $N$ the
  number of teeth, $Y$ the form factor, $K_v$ the velocity factor, $V$ the
  pitch-line velocity and $n$ the speed in rev/min. L35 names each where it
  appears. A belt's two pulls are $F_1$ on the tight side and $F_2$ on the
  slack side (L9).
- **$F_a$ and $F_m$**: in fatigue, the alternating and midrange force. On
  bolted-joint pages $F_m$ is the members' force and $F_b$ the bolt's, as in
  [§8-7][S8-7]. An axial force is $F$, except in Week 4's combined loading,
  where a transverse force $F$ acts on the same shaft and the axial force is
  $F_a$. No page uses two of these meanings.
- **$L$**: a bolt's length under its head (L33). Every other length is $l$.
  In the bearing examples of L35 and L40, $L$ is a life in revolutions, as
  in $FL^{1/a}$ = constant ([§11-3, p. 594][S11-3]).
- **$I$**: a second moment of area. With a subscript 1, 2 or 3 it is a
  stress invariant (L10), only beside the cubic for the principal stresses.
- **$m$**: a mass. In L26 $m = S - \sigma$ is the margin between a strength
  and a stress, only there.
- **$A$ and $B$**: $A$ is an area. In a thick-walled cylinder $A$ and $B$ are
  the two constants of the solution ([§3-14, p. 138][S3-14]), only in those
  equations, and in Lab 12's fit for the members' stiffness,
  $k_m = EdA\exp(Bd/l)$, they are the fit's two constants
  ([§8-5, p. 451][S8-5]). On a stress, the subscripts $A$ and $B$ name the in-plane
  principal stresses, so the stress at a point labeled A is described in
  words ("$\sigma_x$ at point A"). On a reaction, a shear, a moment or a
  position, a point's letter names the point ($R_A$, $V_A$, $M_B$, $x_B$).
- **$e$**: $r_c - r_n$ in a curved beam, and the eccentricity of a load (L18's
  arbor press, L34's bolt group, a column); the meanings never meet on one
  page.
- **$\sigma_i$**: the stress at a curved beam's inner fiber (Week 11, L30).
  In Week 12's L34 only, as in [§8-11, p. 468][S8-11], it is a bolt's
  preload stress, $\sigma_i = F_i/A_t$; the two never meet on one page.
- **$p$**: a pressure. A thread's pitch, also $p$ in Shigley, appears only in
  thread geometry.
- **$\hat\sigma$**: a standard deviation, always written with its hat, so
  it never reads as a stress.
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
- **$\sigma_l$ and $\sigma_1$; $\sigma_0$ and $\sigma_o$**: in print the
  longitudinal stress $\sigma_l$ (a letter) looks like the largest principal
  stress $\sigma_1$ (a digit), and the nominal stress $\sigma_0$ (zero) like
  the outer-fiber stress $\sigma_o$ (a letter). A page that uses both of a
  pair names each in words beside it.
- **$\rho$**: the radius of curvature of a bent beam. Shigley also writes a
  shaft's radial distance as $\rho$ in torsion; the course writes it $r$. A
  notch's root radius is $r$, and a density is named in words.
- **$\lambda$**: the unknown of the cubic for the principal stresses (L10),
  the lead angle of a screw (L31), the load multiplier of a buckling analysis
  (Lab 13), and the exponent of a sharp corner's stress field (L39). Each
  page uses one of them and says which.
- **$l$**: a length; on power-screw pages (L31), Shigley's lead of a thread,
  only there.
- **$h$**: the depth of a rectangular section, in the plane of bending. In
  Homework 3 Problem 3 it is the height of the sign's wind force above the
  post's base plate, named there.
- **$w$**: Shigley draws some downward distributed loads as $w$ (so
  $w = -q$), and $w$ is also a width. The course writes every distributed load
  as $q$ with its sign, and keeps $w$ for widths.
- **$\epsilon$**: a normal strain, including the true strain at fracture
  $\epsilon_f$.
- **$\alpha$**: the coefficient of thermal expansion. A thread's half-angle,
  also $\alpha$ in Shigley, appears only in thread geometry.

<!-- shigley-links -->
[F3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/36[data-uuid-290236abb4fb452fad2e861a94a32512]/4/2[data-uuid-25b57905bbd143b3831680682ea08608]/2[data-uuid-e7625a3206674e99a6b01d4e2e449475]/4/1:13[nti%2Con%20]
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S1-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/56[data-uuid-17c146aefb0e4d8c8bc4215ff068ebb4]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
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
[S8-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4
[S8-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4
[S8-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4
[S4-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[S8-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/302[data-uuid-17535baa46cb4f91acd7a52c3e5defd1]!/4
[S8-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4
[S1-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/58[data-uuid-d65c09d11a10416eb223feabe538927f]!/4
[S4-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4
[S11-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/386[data-uuid-e6b8467517a0491c811495e384306404]!/4
[S11-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/388[data-uuid-7456b326324741b59c8504900398ab26]!/4
[S14-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/484[data-uuid-b979f3e631bf4c8e985301754e894ea3]!/4
