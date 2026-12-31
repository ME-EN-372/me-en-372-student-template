# Notation and sign conventions

Every page, presentation, homework and key in this course uses the symbols on
this page, and they follow Shigley. Where the course adds a symbol of its own,
the last column says so. Units are SI; stresses are in MPa, which is N/mm².

## Sign convention for internal loads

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

## Symbols

| Symbol | Meaning | Units | First used | Shigley |
|---|---|---|---|---|
| $x$ | position along a member, from its left end | m or mm | Week 2, L3 | same |
| $l$ | length of a member | m or mm | Week 2, L3 | same |
| $F$ | a concentrated (point) force, or the axial force in a bar | N | Week 1 | same |
| $q$ | load intensity: distributed load per unit length, positive upward | N/m | Week 2, L3 | same ([Eq. (3-3)][E3-3]) |
| $m$, $g$, $W$ | mass; acceleration of gravity, 9.81 m/s²; weight, $W = mg$ | kg, m/s², N | Week 2, L4 | same |
| $R_A$, $R_B$ | support reaction (a force) at point A or B | N | Week 2, L3 | numbers them $R_1$, $R_2$ in its examples |
| $V$ | internal shear force at a cut | N | Week 2, L3 | same ([Figure 3-3][F3-3]) |
| $M$ | internal bending moment at a cut | N m | Week 2, L3 | same |
| $T$ | torque (twisting moment) | N m | Week 1 | same |
| $A$ | cross-sectional area | mm² | Week 1 | same |
| $d$, $r$ | diameter; radius, or radial distance from a shaft's axis | mm | Week 1 | same |
| $J$ | polar second moment of area | mm⁴ | Week 1 | same ([Eq. (3-38)][E3-38]) |
| $\sigma$, $\tau$ | normal stress; shear stress | MPa | Week 1 | same |
| $\sigma_x$, $\sigma_y$, $\tau_{xy}$ | stress components on the $x$ and $y$ faces of an element | MPa | Week 1, L2 | same ([§3-6, p. 102][S3-6]) |
| $\sigma_1$, $\sigma_2$, $\sigma_3$ | principal stresses, ordered $\sigma_1 \ge \sigma_2 \ge \sigma_3$ | MPa | Week 1, L2 | same ([§3-7, p. 109][S3-7]) |
| $\phi_p$ | angle from the $x$ axis to a principal direction, counterclockwise positive | degrees | Week 1, L2 | same ([Eq. (3-13), p. 104][E3-13]) |
| $C$, $R$ | center and radius of Mohr's circle | MPa | Week 1, L2 | course symbols for the quantities in [Eq. (3-14)][E3-14] |
| $\theta$ | angle of twist of a shaft | rad | Week 2, Lab 2 | same ([Eq. (3-35), p. 126][E3-35]) |
| $E$, $G$, $\nu$ | modulus of elasticity, shear modulus, Poisson's ratio | GPa, GPa, none | Week 2, Lab 2 | same |
| $S_y$ | yield strength | MPa | Week 1 | same ([Table A-20][TA-20]) |
| $n$, $n_d$ | factor of safety; design factor | none | Week 1 | same ([§1-11, p. 15][S1-11]) |

## Symbols that collide

Shigley reuses some letters across chapters. The rule the course follows for
each:

- **$q$**: load intensity in Chapter 3, and notch sensitivity in Chapter 6.
  Notch sensitivity only ever appears beside $K_t$ and $K_f$; anywhere else,
  $q$ is a load per unit length.
- **$w$**: Shigley draws some downward distributed loads as $w$ (so
  $w = -q$), and $w$ is also a width. The course writes every distributed load
  as $q$ with its sign, and keeps $w$ for widths.
- **$K_t$, $k$ and $k_a$ to $k_f$**: $K_t$ (capital, subscript $t$) is the
  stress-concentration factor and $K_f$ the fatigue one; $k$ alone, or $k_b$
  and $k_m$ in a bolted joint, is a stiffness in N/mm; $k_a$ to $k_f$ are the
  Marin factors. Shigley uses $k_b$ for both the Marin size factor and the
  bolt stiffness, so a page that needs both writes "size factor $k_b$" for
  the Marin one.
- **$\theta$ and $\phi$**: $\theta$ is a shaft's angle of twist; $\phi$
  (with $\phi_p$ and $\phi_s$) is the rotation of a stress element.
- **$R$ and $R_A$**: $R$ alone is the radius of Mohr's circle; a support
  reaction always carries the point's subscript.
- **$C$**: the center of Mohr's circle in an equation, and a point label
  (such as the tip C of a beam) in a figure. Points are always called "point
  C" in the text.
- **$n$**: factor of safety (no units) and, from the shaft chapters on,
  rotational speed (always with rev/min beside it).

<!-- shigley-links -->
[E3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/6[data-uuid-7e376cf8afc944c68a9fcaf1819e46cc]/2[data-uuid-ef55bb9b65824fd08c8860843d6ab380]/2[data-uuid-7553d3b8377f4b30b2a0b1174fbc0145]/2/2/4[data-uuid-5293d669ca144cf5886a8a594c64aafe]
[E3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]
[E3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/20[data-uuid-dbb00178003749e0ae2284a6f37166de]/2[data-uuid-ac8178012aa84c72b01dd9a00c693476]/2[data-uuid-566336259edc4268a7326715054f05fc]/2/2/4[data-uuid-d5364d0a47444df5aec1d7a4a7d4b1b9]
[E3-35]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/14[data-uuid-c32ff8312b61439790c131d310f9a93c]/2[data-uuid-2f0da1185ee7449dac48bd95c84715bf]/2[data-uuid-0ada269c47bd47c0bd7707423ddf213e]/2/2/4[data-uuid-7cb609f8fdad489495a2c9235bdc2e02]
[E3-38]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/34[data-uuid-a1d16720516b4ee8849a8df65d4ed8ea]/2[data-uuid-36ced6b5d2974cdda7ea7edbf5c7347d]/2[data-uuid-5e594735bc4a48ffae278d225a27d6e8]/2/2/4[data-uuid-89a33203b97d48cd933b0d44fd545370]
[E3-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/20[data-uuid-dbb00178003749e0ae2284a6f37166de]/2[data-uuid-ac8178012aa84c72b01dd9a00c693476]/2[data-uuid-566336259edc4268a7326715054f05fc]/2/6/4[data-uuid-443826a5d98b405f8e5a711e73399466]
[F3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/36[data-uuid-290236abb4fb452fad2e861a94a32512]/4/2[data-uuid-25b57905bbd143b3831680682ea08608]/2[data-uuid-e7625a3206674e99a6b01d4e2e449475]/4/1:13[nti%2Con%20]
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
