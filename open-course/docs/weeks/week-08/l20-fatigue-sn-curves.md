# L20: Fatigue, S-N curves and the endurance limit

**Pre-class (required):** step through the
[L20 presentation](slides/l20-fatigue-sn-pre-class.html){target=_blank} and read
Shigley [§6-1, p. 298][S6-1], [§6-7, p. 314][S6-7] and [§6-8, p. 316][S6-8].
Sections 6-5 and 6-6 (the fracture-mechanics and strain-life methods) are not
used in this course.

**In class:** the [paper-clip fatigue activity](../../activities/paper-clip-fatigue-lab.md),
in which pairs bend paper clips to failure and pool the counts.

## What you already know

The static failure theories of Weeks 6 and 7, such as distortion energy
([Shigley §5-5, p. 261][S5-5]), compare one stress state with the yield
strength. They answer whether a part survives a load once. This lecture
answers a different question: **how many times can the load be applied?**

## The idea: a repeated stress grows a crack

A stress that repeats can break a part at a stress well below its yield
strength. Each cycle grows a small crack a little, usually from the surface at
a scratch, a notch or a flaw, until the section left can no longer carry the
load and the part breaks in one cycle ([§6-1, p. 298][S6-1]). The crank of a
bicycle, a shaft, a spring and the skin of an aircraft all fail this way, and
most machine parts see far more cycles than a designer might guess: a shaft at
1800 rev/min turns a million times in about nine hours.

Shigley's **stress-life method** ([§6-7, p. 314][S6-7]) rates a material by
spinning polished specimens in bending, each at one stress amplitude, and
counting the cycles to failure. Plotted on log-log axes, the **fatigue
strength** $S_f$ against the **cycles to failure** $N$ is the **S-N diagram**.
Each point on a spinning specimen goes from tension to equal compression once
per turn: a **fully reversed** cycle, with **stress amplitude** $\sigma_a$ and
**midrange (mean) stress** $\sigma_m = 0$. [Lecture 22](l22-goodman.md) adds a mean stress.

For steels the curve bends at a knee near $10^6$ cycles and levels off: below
the **endurance limit** the specimens do not fail. Aluminum alloys show no
such level; their curve keeps falling, so an aluminum part is designed for a
stated number of cycles.

A designer needs this for two decisions: whether a part can be given an
infinite life (its stress amplitude below the endurance limit), and, if not,
how many cycles it lasts.

## The equations

**Endurance limit of the polished specimen** ([§6-8, p. 316][S6-8]):

$$
S_e' = \begin{cases} 0.5\,S_{ut} & S_{ut} \le 1400\ \text{MPa} \\ 700\ \text{MPa} & S_{ut} > 1400\ \text{MPa} \end{cases}
$$

**Endurance limit of the part**, $S_e$: $S_e'$ corrected for the part's
surface, size, type of loading, temperature and reliability. [Lecture 21](l21-marin-notch.md) finds
it; in this lecture $S_e$ is given.

**The S-N line between $10^3$ and $10^6$ cycles** ([§6-8, p. 316][S6-8]): a
straight line on log-log axes through $f S_{ut}$ at $10^3$ cycles and $S_e$ at
$10^6$ cycles,

$$
S_f = a N^b
$$

$$
a = \frac{(f S_{ut})^2}{S_e}
$$

$$
b = -\frac{1}{3}\log\frac{f S_{ut}}{S_e}
$$

**Life at a fully reversed stress amplitude** $\sigma_{ar}$, the line solved
for $N$:

$$
N = \left(\frac{\sigma_{ar}}{a}\right)^{1/b}
$$

**Fatigue factor of safety**, for an infinite life:

$$
n_f = \frac{S_e}{\sigma_{ar}}
$$

and for a target life $N$:

$$
n_f = \frac{S_f}{\sigma_{ar}}
$$

Here $S_{ut}$ is the ultimate tensile strength (MPa); $S_e'$ the endurance
limit of the rotating-beam specimen; $S_e$ the endurance limit of the part;
$S_f$ the fatigue strength at $N$ cycles; $N$ the number of cycles; $f$ the
fatigue strength fraction, the strength at $10^3$ cycles as a fraction of
$S_{ut}$, read from the curve in [§6-8, p. 316][S6-8] (0.9 for steels below
about 480 MPa); $a$ (MPa) and $b$ (no units) the constants of the line, with
$\log$ to base 10; $\sigma_{ar}$ the fully reversed stress amplitude; and
$n_f$ the fatigue factor of safety.

**When they apply.** The line is the idealized curve for steels, fully
reversed, at room temperature. Use it between $10^3$ and $10^6$ cycles: below
$10^3$ cycles the part yields every cycle (low-cycle fatigue, not used here),
and a steel part whose $\sigma_{ar}$ is below $S_e$ has an infinite life in
this model. The life equation applies for $S_e < \sigma_{ar} < f S_{ut}$. Keep
four or five figures in $a$ and $b$: $1/b$ is near $-8$, so a small rounding
in $b$ moves $N$ a lot. The line is a median: lives at one stress scatter by a
factor of ten or more ([Lecture 26](../week-10/l26-reliability.md)).

## Example 1: a strain-gauged bracket on a generator

![CAD model of a bent steel bracket bolted by two bolts to a generator housing, holding a cylindrical air-cleaner canister on its outer end, with a strain gauge on the top face of the arm at its root](figures/l20-ex1-bracket.png)

*Bracket on the generator housing, with the strain gauge near its root. CAD
model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l20-ex1-bracket.step)).*

**Given.** A steel bracket bolted to a diesel generator holds the engine's
air-cleaner canister. A strain gauge on the top face of the arm, along its
length at the root of the arm, where the bending stress is largest, reads a
fully reversed strain amplitude
$\epsilon_a = 300 \times 10^{-6}$ at 30 Hz, once per engine revolution. The bracket is
hot-rolled AISI 1020 steel: $S_{ut} = 380$ MPa and $S_y = 210$ MPa
([Table A-20, p. 1074][TA-20]), $E = 207$ GPa. Its endurance limit, corrected
for its surface and size, is $S_e = 146$ MPa, and $f = 0.9$.

**Find.** Whether the bracket has an infinite life, and with what factor of
safety. A loose mount later triples the strain amplitude: how long does the
bracket last then?

**Solution.**

1. The gauge sits on a face in bending, where the stress along the bracket is
   uniaxial, so $\sigma_a = E\epsilon_a = (207\,000\ \text{MPa})(300 \times 10^{-6}) = 62.1\ \text{MPa}$.
2. $\sigma_a < S_e$, so the life is infinite in the steel model, with
   $n_f = S_e/\sigma_a = 146/62.1 = 2.35$.
3. With the strain tripled, $\sigma_{ar} = 186.3\ \text{MPa}$: above $S_e$,
   so the life is finite, and below $S_y$, so nothing yields.
4. The line: $f S_{ut} = 0.9(380) = 342\ \text{MPa}$, so
   $a = \dfrac{342^2}{146} = 801.1\ \text{MPa}$ and
   $b = -\tfrac{1}{3}\log\dfrac{342}{146} = -0.12322$.
5. $N = \left(\dfrac{186.3}{801.1}\right)^{1/(-0.12322)} = 1.38 \times 10^{5}\ \text{cycles}$.
6. At 30 cycles per second, $1.38 \times 10^5/30 = 4600\ \text{s}$, about
   **1.3 hours**.

![S-N line for the bracket from 342 MPa at one thousand cycles to 146 MPa at one million cycles, level beyond; the point at 62.1 MPa sits below the endurance limit and the point at 186.3 MPa meets the line at 138 thousand cycles](figures/l20-ex1-sn.png)

*The bracket's S-N line and its two operating points. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Critical result:** an infinite life with $n_f = 2.35$ as designed, and about
1.3 hours of running once the mount works loose. A second way: the line gives
$N = 10^6\,(\sigma_{ar}/S_e)^{1/b} = 10^6 (186.3/146)^{-8.115} = 1.38 \times 10^5$
cycles, the same number.

## Example 2: the axle of a ballast wagon on a ride-on railway

![CAD model of a ride-on railway wheelset: a solid axle with two pressed-on flanged wheels and a bearing housing outboard of each wheel, sitting on two rails](figures/l20-ex2-wagon-axle.png)

*Wheelset of the ballast wagon, with the bearings outboard of the wheels. CAD
model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l20-ex2-wagon-axle.step)).*

**Given.** A park's ride-on railway (184 mm gauge) uses a works wagon to carry
crushed-rock ballast. Each axle turns with its two pressed-on wheels, and the
wagon rests on a bearing outboard of each wheel, 60 mm outside the wheel's
contact with the rail. Loaded, one axle carries 6.0 kN, shared equally by its
two bearings. The axle is machined AISI 1040 cold-drawn steel:
$S_{ut} = 590$ MPa, $S_y = 490$ MPa ([Table A-20, p. 1074][TA-20]). Its body
between the wheels is 20 mm in diameter, with $S_e = 203$ MPa ([Lecture 21,
Example 2](l21-marin-notch.md#example-2-the-wheel-seat-fillet-of-the-ballast-wagon-axle) finds it) and $f = 0.871$. The wheels are 125 mm in diameter.

**Find.** The life of the axle body, in revolutions and in kilometers of
loaded running.

**Solution.**

1. Free body of the axle: each bearing pushes down with 3.0 kN, and each rail
   pushes up with 3.0 kN at its wheel, 60 mm inboard. Between the wheels the
   shear is zero and the moment is constant:
   $M = (3.0\ \text{kN})(60\ \text{mm}) = 180\ \text{N m}$.
2. $\sigma = \dfrac{32M}{\pi d^3} = \dfrac{32(180\,000\ \text{N mm})}{\pi (20\ \text{mm})^3} = 229.2\ \text{MPa}$.
3. The axle turns under a load fixed in space, so each point of its surface
   goes from tension to equal compression once per revolution:
   $\sigma_{ar} = 229.2$ MPa with $\sigma_m = 0$.
4. $\sigma_{ar} > S_e$, so the life is finite. $f S_{ut} = 0.871(590) = 513.9\ \text{MPa}$,
   $a = \dfrac{513.9^2}{203} = 1301\ \text{MPa}$ and
   $b = -\tfrac{1}{3}\log\dfrac{513.9}{203} = -0.13446$.
5. $N = \left(\dfrac{229.2}{1301}\right)^{1/(-0.13446)} = 4.06 \times 10^{5}\ \text{revolutions}$.
6. Each revolution rolls the wagon $\pi(0.125\ \text{m}) = 0.393\ \text{m}$,
   so the axle body lasts about **159 km** of loaded running.

![S-N line for the axle from 514 MPa at one thousand cycles to 203 MPa at one million cycles; the loaded operating point at 229.2 MPa meets the line at 406 thousand revolutions](figures/l20-ex2-sn.png)

*The axle's S-N line and the loaded operating point. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Critical result:** about $4.06 \times 10^5$ revolutions, 159 km. With 3.6 kN
on the axle instead, $\sigma_{ar} = 137.5$ MPa is below $S_e$ and the body's
life has no end; Lecture 21 shows that the fillet at the wheel seat changes
that. A second way: $10^6 (229.2/203)^{-7.437} = 4.06 \times 10^5$ revolutions.

## Check yourself

**1.** How long does Example 1's generator take to run $10^6$ cycles, the knee
of the steel curve? What does that say about designing the bracket for a
finite life?

??? note "Answer"
    $10^6/30 = 33\,300\ \text{s}$, about 9.3 hours. A generator runs for
    thousands of hours, so any amplitude above $S_e$ would crack the bracket
    within weeks. Parts that cycle this fast are designed for an infinite
    life, with $\sigma_a$ below $S_e$.

**2.** In Example 2, what axle load puts the axle body exactly at its
endurance limit?

??? note "Answer"
    $M = S_e \pi d^3/32 = (203)(785.4\ \text{mm}^3) = 159.4\ \text{N m}$, so
    each bearing carries $159.4/0.060 = 2.66$ kN and the axle 5.31 kN. Below
    that load the body has an infinite life.

**3.** An aluminum version of Example 1's bracket shows the same 62.1 MPa
amplitude. Can you claim an infinite life?

??? note "Answer"
    No. Aluminum alloys have no endurance limit: their S-N curve keeps
    falling, so they are rated by a fatigue strength at a stated number of
    cycles and designed for a finite life.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Specimen endurance limit | $S_e' = 0.5\,S_{ut}$, or 700 MPa | the polished rotating-beam value | steels; 700 MPa when $S_{ut} > 1400$ MPa |
| S-N line | $S_f = a N^b$ | fatigue strength at $N$ cycles | steels, fully reversed, $10^3 \le N \le 10^6$ |
| Line constants | $a = \dfrac{(f S_{ut})^2}{S_e}$, $b = -\dfrac{1}{3}\log\dfrac{f S_{ut}}{S_e}$ | fitting the line through its two ends | $f$ from the curve in §6-8 |
| Life | $N = \left(\dfrac{\sigma_{ar}}{a}\right)^{1/b}$ | cycles to failure | $S_e < \sigma_{ar} < f S_{ut}$ |
| Factor of safety | $n_f = S_e/\sigma_{ar}$ or $S_f/\sigma_{ar}$ | margin for an infinite or a finite life | fully reversed stress |

Symbols: $S_{ut}$ ultimate tensile strength, $S_e'$ and $S_e$ endurance limits
of the specimen and of the part, $S_f$ fatigue strength, $N$ cycles, $f$
fatigue strength fraction, $a$ and $b$ the line's constants, $\sigma_{ar}$
fully reversed stress amplitude, $n_f$ fatigue factor of safety. All are in
Shigley [§6-7, p. 314][S6-7] and [§6-8, p. 316][S6-8].

<!-- shigley-links -->
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S6-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/236[data-uuid-193b2aed98154eeea0a8bd7b9498eb22]!/4
[S6-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4
[S6-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
