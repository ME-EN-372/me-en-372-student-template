# L21: Marin factors and notch sensitivity

**Pre-class (required):** step through the
[L21 presentation](slides/l21-marin-notch-pre-class.html){target=_blank} and read
Shigley [§6-9, p. 321][S6-9] and [§6-10, p. 332][S6-10].

**In class:** a nicked paper clip is bent to failure beside a plain one, as in
the [paper-clip fatigue activity](../../activities/paper-clip-fatigue-lab.md)
of Lecture 20.

## What you already know

[Lecture 20](l20-fatigue-sn-curves.md) gave the endurance limit of a polished
specimen, $S_e' = 0.5\,S_{ut}$, and used a part's endurance limit $S_e$ as a
given. From [Week 3](../week-03/index.md) you know the stress-concentration
factor $K_t$ of a hole, fillet or groove ([Shigley §3-13, p. 136][S3-13], with
the charts in [Table A-15, p. 1060][TA-15]), and from
[Lecture 19](../week-07/l19-choosing-a-theory.md) in Week 7 that a ductile part under one
static load can ignore it, because the metal at the notch
yields and passes the load to its neighbors ([§5-2, p. 257][S5-2]). This
lecture finds $S_e$ for a real part, and shows that in fatigue the notch
counts again.

## The idea: correct the strength for the part, and the stress for the notch

The specimen behind $S_e'$ is small, polished, turned in bending, kept at room
temperature, and half of such specimens fail below the value. A real part
differs on each count, so Shigley multiplies $S_e'$ by one **Marin factor**
per difference ([§6-9, p. 321][S6-9]). A rough surface is covered in tiny
notches; a larger section has more metal near the peak stress; axial loading
puts the whole section at the peak; heat changes the strength; and a design
that must survive more often than half the time needs a lower value.

A notch is the other half. Under a repeated load below yield, nothing yields
to share the peak, so the metal at the notch takes the raised stress on every
cycle and the crack starts there. Fatigue tests show that a part feels only
part of $K_t$: the **fatigue stress-concentration factor** $K_f$ lies between
1 and $K_t$, and the **notch sensitivity** $q$ says where
([§6-10, p. 332][S6-10]). Fine-grained, strong steels and gentle notches are
nearly fully sensitive ($q$ near 1); soft steels and very sharp notches less
so.

A designer needs both, because the endurance limit of a real part is often
less than half of $S_e'$, and fatigue cracks start at notches: a fillet, a
keyseat, a groove or a hole.

## The equations

**The Marin equation** ([§6-9, p. 321][S6-9]):

$$
S_e = k_a\,k_b\,k_c\,k_d\,k_e\,S_e'
$$

**Surface factor**, with $S_{ut}$ in MPa, from Table 6-2 in [§6-9][S6-9]
(p. 323):

$$
k_a = \begin{cases} 1.38\,S_{ut}^{-0.067} & \text{ground} \\ 3.04\,S_{ut}^{-0.217} & \text{machined or cold-drawn} \\ 38.6\,S_{ut}^{-0.650} & \text{hot-rolled} \\ 54.9\,S_{ut}^{-0.758} & \text{as-forged} \end{cases}
$$

**Size factor**, for a round section in rotating bending or in torsion
([§6-9][S6-9], p. 324):

$$
k_b = \begin{cases} \left(\dfrac{d}{7.62}\right)^{-0.107} & 2.79 \le d \le 51\ \text{mm} \\ 1.51\,d^{-0.157} & 51 < d \le 254\ \text{mm} \end{cases}
$$

A round section that does not rotate uses the equivalent diameter
$d_e = 0.370\,d$ in place of $d$. Under axial loading $k_b = 1$.

**Loading, temperature and reliability factors** ([§6-9][S6-9], pp. 326 to
329): $k_c = 1$ in bending, 0.85 in axial loading and 0.59 in torsion;
$k_d = S_T/S_{RT}$, which is 1 at room temperature; and
$k_e = 1 - 0.08\,z_a$, which Table 6-4 (p. 329) lists as 1.000 at 50 percent
reliability, 0.897 at 90, 0.814 at 99 and 0.753 at 99.9 percent.

**Fatigue stress-concentration factor** ([§6-10, p. 332][S6-10]):

$$
K_f = 1 + q\,(K_t - 1)
$$

$$
\sigma_{\max} = K_f\,\sigma_0
$$

**Notch sensitivity** from the charts in [§6-10][S6-10], or from Neuber's
equation, for steel in bending or axial loading:

$$
q = \frac{1}{1 + \sqrt{a}/\sqrt{r}}
$$

$$
\sqrt{a} = 0.246 - 3.08(10^{-3})S_{ut} + 1.51(10^{-5})S_{ut}^2 - 2.67(10^{-8})S_{ut}^3
$$

Here $k_a$ to $k_e$ are the surface, size, loading, temperature and
reliability factors; $d$ the diameter in mm; $S_T$ and $S_{RT}$ the tensile
strength at the operating and at room temperature; $z_a$ the number of
standard deviations below the mean endurance limit; $K_t$ and $K_f$ the
theoretical and fatigue stress-concentration factors; $\sigma_0$ the nominal
stress at the notch and $\sigma_{\max}$ the stress the notch root feels; $q$
the notch sensitivity, from 0 to 1; $r$ the notch radius; and $\sqrt{a}$
Neuber's constant, a property of the steel, in $\sqrt{\text{in}}$ with
$S_{ut}$ in kpsi (1 kpsi = 6.895 MPa) and $r$ in inches. Neuber's $a$ is not
the constant $a$ of Lecture 20's S-N line.

**When they apply.** The surface and size factors hold for steels; $k_c = 0.59$
is for torsion alone ([Lecture 23](../week-09/l23-combined-fatigue.md) combines loads with $k_c = 1$). The factors
correct the strength; $K_f$ corrects the stress. Apply $K_f$ once, to the
stress, and leave $S_e$ alone. With no notch, $K_f = 1$.

## Example 1: the head-pulley shaft of a quarry conveyor

![CAD model of a conveyor head pulley: a drum with two end disks clamped to a long round shaft that runs through two pillow-block bearings, with the belt wrapped over the top of the drum](figures/l21-ex1-head-pulley.png)

*Head pulley and its shaft on two pillow-block bearings. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l21-ex1-head-pulley.step)).*

**Given.** The head pulley of a quarry conveyor turns on a 60 mm shaft of
hot-rolled AISI 1035 steel: $S_{ut} = 500$ MPa, $S_y = 270$ MPa
([Table A-20, p. 1074][TA-20]). Between the pulley's end disks the shaft keeps
its hot-rolled surface. The belt pull bends the turning shaft, so the stress
there is rotating bending. The shaft runs at room temperature, and a stopped
conveyor stops the quarry, so the designers want 99 percent reliability.

**Find.** The endurance limit $S_e$ of the shaft surface between the disks.

**Solution.**

1. $S_e' = 0.5\,S_{ut} = 0.5(500) = 250\ \text{MPa}$.
2. Hot-rolled surface: $k_a = 38.6(500)^{-0.650} = 0.680$.
3. Rotating bending of a 60 mm round section:
   $k_b = 1.51(60)^{-0.157} = 0.794$.
4. Bending, room temperature, 99 percent reliability: $k_c = 1$, $k_d = 1$,
   $k_e = 0.814$.
5. $S_e = (0.680)(0.794)(1)(1)(0.814)(250\ \text{MPa}) = 110\ \text{MPa}$.

![Bar chart of the endurance limit falling from 250 MPa for the polished specimen to 170 MPa after the surface factor, 135 MPa after the size factor and 110 MPa after the reliability factor](figures/l21-ex1-marin.png)

*How each factor lowers the endurance limit of the head-pulley shaft. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Critical result:** $S_e = 110$ MPa, 44 percent of $S_e'$ and 22 percent of
$S_{ut}$; the mill scale costs the most. A second way: at 50 percent
reliability the same factors give 134.9 MPa, and $0.814 \times 134.9 = 110$
MPa.

## Example 2: the wheel-seat fillet of the ballast-wagon axle

![Cut-away CAD view of one end of the wagon axle: the 30 mm wheel seat inside the wheel hub steps down to the 20 mm axle body through a 1 mm fillet radius, inboard of the wheel](figures/l21-ex2-wheel-seat.png)

*The wheel seat of [Lecture 20's](l20-fatigue-sn-curves.md) wagon axle, cut
along its axis, with the fillet where the seat meets the body. CAD model and
render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l20-ex2-wagon-axle.step)).*

**Given.** The axle of [Lecture 20, Example 2](l20-fatigue-sn-curves.md): machined
AISI 1040 cold-drawn steel, $S_{ut} = 590$ MPa, $S_y = 490$ MPa, body 20 mm in
diameter, bearings 60 mm outboard of the rail contacts, room temperature, 50
percent reliability. Inboard of each wheel the 30 mm wheel seat steps down to
the body through a fillet of radius $r = 1.0$ mm. For $D/d = 30/20 = 1.5$ and
$r/d = 0.05$, the chart for a round shaft with a shoulder fillet in bending
([Table A-15, p. 1060][TA-15]) gives $K_t = 2.07$. With part of its ballast
unloaded, the wagon puts 3.6 kN on the axle.

**Find.** The endurance limit of the axle, $K_f$ at the fillet, and the life
at the fillet.

**Solution.**

1. $S_e' = 0.5(590) = 295\ \text{MPa}$; machined, $k_a = 3.04(590)^{-0.217} = 0.761$;
   20 mm in rotating bending, $k_b = (20/7.62)^{-0.107} = 0.902$;
   $k_c = k_d = k_e = 1$. So $S_e = (0.761)(0.902)(295) = 203\ \text{MPa}$,
   the value Lecture 20 used.
2. Neuber's constant at $S_{ut} = 590\ \text{MPa} = 85.6\ \text{kpsi}$:
   $\sqrt{a} = 0.246 - 0.2636 + 0.1106 - 0.0167 = 0.0763\ \sqrt{\text{in}}$.
3. $r = 1.0\ \text{mm} = 0.0394\ \text{in}$, so $\sqrt{r} = 0.198\ \sqrt{\text{in}}$
   and $q = \dfrac{1}{1 + 0.0763/0.198} = 0.722$.
4. $K_f = 1 + 0.722(2.07 - 1) = 1.773$.
5. The fillet lies between the wheels, where the moment is constant:
   $M = (1.8\ \text{kN})(60\ \text{mm}) = 108\ \text{N m}$, so
   $\sigma_0 = \dfrac{32M}{\pi d^3} = \dfrac{32(108\,000)}{\pi (20)^3} = 137.5\ \text{MPa}$.
6. $\sigma_{ar} = K_f\,\sigma_0 = 1.773(137.5) = 243.8\ \text{MPa}$, above
   $S_e = 203$ MPa (and below $S_y$), so the life at the fillet is finite.
7. With Lecture 20's line for this axle ($a = 1301$ MPa, $b = -0.13446$):
   $N = \left(\dfrac{243.8}{1301}\right)^{1/(-0.13446)} = 2.56 \times 10^{5}$
   revolutions, about 101 km.

**Critical result:** $S_e = 203$ MPa and $K_f = 1.77$. The plain body would
have an infinite life at 3.6 kN ($n_f = 203/137.5 = 1.48$), but the fillet
cracks after about $2.6 \times 10^5$ revolutions. A larger fillet, a thicker
body or a rolled fillet (which leaves the surface in compression) would fix
it. As a check, $K_f$ lies between 1 and $K_t$; with the full $K_t$ the root
stress would be $2.07(137.5) = 284.6$ MPa.

## Check yourself

**1.** In Example 1, the shaft is machined all over instead. What is $S_e$?

??? note "Answer"
    $k_a = 3.04(500)^{-0.217} = 0.789$, so
    $S_e = (0.789)(0.794)(0.814)(250) = 127.5$ MPa, 16 percent more. The
    other factors do not change.

**2.** In Example 2, what is the largest axle load for an infinite life at the
fillet?

??? note "Answer"
    The root stress may reach $S_e$: $\sigma_0 = 203/1.773 = 114.5$ MPa, so
    $M = 114.5(785.4\ \text{mm}^3) = 89.9$ N m, each bearing carries
    $89.9/0.060 = 1.50$ kN and the axle 3.0 kN.

**3.** A classmate divides $S_e$ by $K_f$ and also multiplies the stress by
$K_f$. What happens to the factor of safety?

??? note "Answer"
    It is divided by $K_f$ twice, so it comes out 1.77 times too small in
    Example 2. Apply $K_f$ once; this course applies it to the stress.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Marin equation | $S_e = k_a k_b k_c k_d k_e S_e'$ | the endurance limit of the part | steels; each factor 1 when the part matches the specimen |
| Surface factor | $k_a = 3.04\,S_{ut}^{-0.217}$ (machined), others above | finish | $S_{ut}$ in MPa, Table 6-2 |
| Size factor | $k_b = (d/7.62)^{-0.107}$ or $1.51\,d^{-0.157}$ | section size | round, rotating bending or torsion; first form for $2.79 \le d \le 51$ mm, second for $51 < d \le 254$ mm; $d_e = 0.370d$ if not rotating; 1 in axial |
| Loading factor | $k_c = 1$, 0.85, 0.59 | bending, axial, torsion | torsion value for torsion alone |
| Reliability factor | $k_e = 1 - 0.08\,z_a$ | surviving more often than half the time | Table 6-4 values |
| Fatigue concentration | $K_f = 1 + q(K_t - 1)$, $\sigma_{\max} = K_f\sigma_0$ | the stress at a notch in fatigue | apply to the stress, once |
| Neuber's equation | $q = 1/(1 + \sqrt{a}/\sqrt{r})$ | notch sensitivity | steel; $S_{ut}$ in kpsi, $r$ in inches |

Symbols: $S_e'$ and $S_e$ endurance limits of the specimen and of the part,
$k_a$ to $k_e$ Marin factors, $K_t$ and $K_f$ stress-concentration factors,
$q$ notch sensitivity, $r$ notch radius, $\sigma_0$ nominal stress. All are in
Shigley [§6-9, p. 321][S6-9] and [§6-10, p. 332][S6-10]; the
[notation page](../../course/notation.md) separates $K_t$, $K_f$ and the
Marin $k$'s.

<!-- shigley-links -->
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S5-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/208[data-uuid-fad1c3aa5578477d8370913b02ff3857]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
