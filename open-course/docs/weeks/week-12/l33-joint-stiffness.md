# L33: Joint stiffness and load sharing

**Pre-class (required):** step through the
[L33 presentation](slides/l33-joint-stiffness-pre-class.html){target=_blank}
and read Shigley [§8-4, p. 448][S8-4], the stiffness of the bolt;
[§8-5, p. 451][S8-5], the stiffness of the clamped parts;
[§8-7, p. 459][S8-7], the external load; and [§8-9, p. 464][S8-9], the
statically loaded joint with preload.

**In class:** the [instrumented bolted-joint demonstration](../../bolted-joint-clamping/index.html),
a bolt's clamping force measured as it is torqued, dry and lubricated.

## What you already know

From [L31](../week-11/l31-threads-torque-preload.md), in Week 11, you can choose a preload,
$F_i = 0.75F_p$ for a joint that is taken apart again, and the torque
$T = KF_id$ that sets it, $K$ being the torque coefficient
([§8-8, p. 461][S8-8]). From mechanics of materials
you know that a bar in tension is a spring of stiffness $AE/l$, and that
springs in series add as reciprocals. This lecture puts the two together to
answer one question: **when a load pulls a preloaded joint apart, how much of
it reaches the bolt?**

## The idea: the bolt and the clamped parts share the load

Tightening the nut stretches the bolt and squeezes the clamped parts, the
**members**, with the same force $F_i$. An external load $P$ per bolt then
pulls the joint apart. While the members stay in contact, the bolt stretches
further by exactly the amount the members spring back, so the two act as
springs side by side: the bolt's tension rises by part of $P$, and the
members' compression falls by the rest. The stiffer spring takes the larger
part. In the steel joint of Example 1 the members are about four times stiffer
than the bolt, so the bolt feels about a fifth of the load.

A designer needs the split for three reasons. It sets the bolt's tension,
and with it the margin against the proof load. It sets the load at which the members lose
contact and the joint **separates**: past that point the bolt carries all of
$P$, and a sealed joint leaks. And it sets how much of a cycling load reaches
the bolt, which is the fatigue check of L34.

## The equations

**Stiffness of the bolt** ([§8-4, p. 448][S8-4]). Within the grip the bolt is
two springs in series, the unthreaded shank and the threaded length:

$$
k_b = \frac{A_d A_t E}{A_d l_t + A_t l_d}
$$

Here $A_d = \pi d^2/4$ is the area at the major diameter $d$, $A_t$ the
tensile-stress area ([Table 8-1, §8-1, p. 434][S8-1]), $E$ the bolt's
modulus, $l$ the **grip** (the total thickness clamped), $L$ the bolt's
length under the head and $L_T$ its threaded length. The unthreaded length in
the grip is $l_d = L - L_T$ and the threaded length in the grip is
$l_t = l - l_d$. Metric bolts up to 125 mm long are threaded for
$L_T = 2d + 6$ mm ([Table 8-7, §8-4, p. 448][S8-4]).

**Stiffness of the members** ([§8-5, p. 451][S8-5]). The clamping force
spreads from the washer face under the head and under the nut through a cone
of half-angle 30°. Cut where the material changes and where the two cones meet
at mid-grip, the members become a stack of **frusta** (cones with their tops
cut off), each a spring:

$$
k_i = \frac{0.5774\pi E d}{\ln\left[\dfrac{(1.155t + D - d)(D + d)}{(1.155t + D + d)(D - d)}\right]}
$$

$$
\frac{1}{k_m} = \frac{1}{k_1} + \frac{1}{k_2} + \frac{1}{k_3} + \cdots
$$

Here $k_i$ is one frustum's stiffness, $t$ its thickness, $D$ its smaller diameter (the washer
face, $1.5d$, for a frustum that starts under the head or nut), $d$ the bolt
diameter (the hole is taken as $d$), and $E$ the modulus of that member. The
constants are $\tan 30° = 0.5774$ and $2\tan 30° = 1.155$. When both members
are of one material, the two halves of the grip are equal frusta with
$D = 1.5d$, and the stack reduces to

$$
k_m = \frac{0.5774\pi E d}{2\ln\left(5\,\dfrac{0.5774l + 0.5d}{0.5774l + 2.5d}\right)}
$$

**Load sharing** ([§8-7, p. 459][S8-7]). With $C$ the **joint stiffness
constant**,

$$
C = \frac{k_b}{k_b + k_m}
$$

$$
F_b = CP + F_i
$$

$$
F_m = (1 - C)P - F_i
$$

where $F_b$ is the bolt's tension and $F_m$ the members' force (negative in
compression). Here $C$ is Shigley's symbol for the joint constant, not the
center of Mohr's circle.

**Load factors** ([§8-9, p. 464][S8-9]). The joint separates when $F_m$
reaches zero, at the external load $P_0$ per bolt, and the **separation
factor** $n_0$ is the ratio of $P_0$ to the actual load:

$$
P_0 = \frac{F_i}{1 - C}
$$

$$
n_0 = \frac{F_i}{P(1 - C)}
$$

The **load factor** $n_L$ is how many times $P$ can grow before the bolt
reaches its proof load $F_p = S_pA_t$, and $n_p$ compares the bolt's whole
tension with the proof load:

$$
n_L = \frac{S_p A_t - F_i}{CP}
$$

$$
n_p = \frac{S_p A_t}{CP + F_i}
$$

with $S_p$ the proof strength of the property class
([Table 8-11, §8-6, p. 455][S8-6]).

**When they apply.** The members stay in contact ($F_m < 0$, so $P < P_0$),
everything is linear elastic, and $P$ is shared equally by the bolts. $F_b$,
$F_m$ and $n_L$ assume the joint is still closed; once $P > P_0$ the bolt
carries $F_b = P$. A soft gasket in the grip is a further spring in the stack
(L34).

## Example 1: the end cap of a hydraulic cylinder

![CAD model of the blind end of a hydraulic cylinder with one quarter cut away: a round cap 20 mm thick bolted to a 20 mm barrel flange by eight bolts and nuts on a circle around the 80 mm bore](figures/l33-ex1-cylinder-cap.png)

*Blind end of a hydraulic cylinder, a quarter cut away to show the cap, the
barrel flange and the bolts. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l33-ex1-cylinder-cap.step)).*

**Given.** The cylinder has an 80 mm bore and works at up to 16 MPa; the
pressure acts over the bore. The cap and the barrel flange are steel, each 20
mm thick, $E = 207$ GPa. Eight M12 × 1.75 bolts of property class 10.9 hold
the cap, each with a nut; each bolt is 55 mm long under the head and threaded
for 30 mm, with washer faces $1.5d = 18$ mm across under the head and the
nut. An M12 × 1.75 thread has $A_t = 84.3\ \text{mm}^2$
([Table 8-1, §8-1, p. 434][S8-1]); class 10.9 has $S_p = 830$ MPa
([Table 8-11, §8-6, p. 455][S8-6]). An O-ring in a groove seals the bore, so
the cap and the flange touch metal to metal. The cap comes off whenever the
seals are replaced, so the preload is $0.75F_p$.

**Find.** The bolt's tension at full pressure, and how far the pressure could
rise before the joint separates or a bolt reaches its proof load.

**Solution.**

1. Load per bolt:
   $A_c = \pi(80\ \text{mm})^2/4 = 5027\ \text{mm}^2$, so
   $P = pA_c/8 = (16\ \text{MPa})(5027\ \text{mm}^2)/8 = 10\,053\ \text{N} = 10.05\ \text{kN}$.
2. Grip and bolt lengths: $l = 20 + 20 = 40$ mm; $l_d = L - L_T = 55 - 30 = 25$ mm;
   $l_t = l - l_d = 15$ mm; $A_d = \pi(12\ \text{mm})^2/4 = 113.1\ \text{mm}^2$.
3. $k_b = \dfrac{(113.1)(84.3)(207\,000)}{(113.1)(15) + (84.3)(25)} = 518\,800\ \text{N/mm} = 518.8\ \text{kN/mm}$.
4. One material, so
   $k_m = \dfrac{0.5774\pi(207\,000)(12)}{2\ln\left(5\,\dfrac{0.5774(40) + 0.5(12)}{0.5774(40) + 2.5(12)}\right)} = 2235\ \text{kN/mm}$.
5. $C = \dfrac{518.8}{518.8 + 2235} = 0.188$.
6. Preload: $F_p = A_tS_p = (84.3\ \text{mm}^2)(830\ \text{MPa}) = 69.97\ \text{kN}$, so
   $F_i = 0.75F_p = 52.48\ \text{kN}$.
7. Bolt and members at full pressure: $CP = 0.1884(10.05) = 1.894\ \text{kN}$, so
   $F_b = 1.894 + 52.48 = 54.37\ \text{kN}$; $(1 - C)P = 8.16\ \text{kN}$, so
   $F_m = 8.16 - 52.48 = -44.32\ \text{kN}$, still in compression.
8. $n_0 = \dfrac{F_i}{P(1 - C)} = \dfrac{52.48}{8.16} = 6.43$ and
   $n_L = \dfrac{S_pA_t - F_i}{CP} = \dfrac{69.97 - 52.48}{1.894} = 9.24$; also
   $n_p = \dfrac{S_pA_t}{F_b} = \dfrac{69.97}{54.37} = 1.29$.
9. **The joint separates first.** At $P_0 = F_i/(1 - C) = 64.7$ kN per bolt
   the cap lifts off, while the bolt is still below its proof load
   ($64.7 < 69.97$ kN). $n_L = 9.24$ never applies, because past $P_0$ the
   bolt carries all of $P$ and reaches proof when $P = F_p$, at 6.96 times
   the load at full pressure. Full pressure raises each bolt's tension by
   only 1.89 kN, 3.6 percent of the preload.

![Joint diagram: force against deformation, with the bolt line rising from the origin and the members line falling, crossing at the preload of 52.5 kN; the external load of 10.05 kN fits between the lines, adding 1.89 kN to the bolt and taking 8.16 kN off the members](figures/l33-joint-diagram.png)

*Joint diagram for one bolt of the cap. The external load $P$ fits between
the bolt line and the members line, so it divides as $CP$ and $(1 - C)P$.
Drawn by [make_diagrams.py](figures/make_diagrams.py).*

## Example 2: a pillow block on an aluminum plate

![CAD model of a cast-iron pillow block carrying a shaft, its 20 mm foot bolted to a 15 mm aluminum plate by an M12 bolt and nut on each side, with a 15 kN belt pull upward on the shaft](figures/l33-ex2-pillow-block.png)

*Cast-iron pillow block bolted to an aluminum mounting plate. CAD model and
render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l33-ex2-pillow-block.step)).*

**Given.** A gray cast-iron pillow block, $E = 100$ GPa, has a foot 20 mm
thick. It is bolted to an aluminum plate 15 mm thick, $E = 71$ GPa, by one
M12 × 1.75 bolt of class 10.9 on each side of the shaft, head on the foot and
nut under the plate. Each bolt is 50 mm long and threaded for 30 mm, with
$A_t = 84.3\ \text{mm}^2$ and $S_p = 830$ MPa as in Example 1 and
$E = 207$ GPa. The washer faces under the head and the nut are 18 mm across.
A belt on the shaft pulls the block straight up with 15 kN, midway between
the bolts. The bearing is replaced in service, so the preload is $0.75F_p$.

**Find.** The joint constant, and the factors against separation and against
proof load; then the joint constant if the plate were steel.

![Section through the grip: 20 mm of cast iron over 15 mm of aluminum, with pressure cones spreading from 18 mm washer faces under the head and the nut and meeting at mid-grip, 17.5 mm from each face; three shaded frusta](figures/l33-ex2-frusta.png)

*The grip of Example 2 cut into three frusta where the material changes and
where the cones meet. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Grip $l = 20 + 15 = 35$ mm; $l_d = 50 - 30 = 20$ mm; $l_t = 35 - 20 = 15$ mm.
   $k_b = \dfrac{(113.1)(84.3)(207\,000)}{(113.1)(15) + (84.3)(20)} = 583.5\ \text{kN/mm}$.
2. Mid-grip is 17.5 mm from each face. From the head, frustum 1 is cast iron,
   $t = 17.5$ mm, $D = 18$ mm. From the nut, frustum 2 is the aluminum,
   $t = 15$ mm, $D = 18$ mm, and frustum 3 is the last 2.5 mm of cast iron,
   starting where cone 2 ended: $D = 18 + 2(15)\tan 30° = 35.3$ mm.
3. Frustum stiffnesses from the frustum equation: $k_1 = 2269\ \text{kN/mm}$,
   $k_2 = 1714\ \text{kN/mm}$, $k_3 = 37\,860\ \text{kN/mm}$.
4. $\dfrac{1}{k_m} = \dfrac{1}{2269} + \dfrac{1}{1714} + \dfrac{1}{37\,860}$, so
   $k_m = 951.7\ \text{kN/mm}$.
5. $C = \dfrac{583.5}{583.5 + 951.7} = 0.380$.
6. Load per bolt $P = 15/2 = 7.5$ kN, and $F_i = 52.48$ kN as in Example 1.
   $CP = 2.85$ kN, so $F_b = 55.33$ kN, and $F_m = (1 - 0.380)(7.5) - 52.48 = -47.83$ kN.
7. $n_0 = \dfrac{52.48}{7.5(1 - 0.380)} = 11.29$ and
   $n_L = \dfrac{69.97 - 52.48}{2.85} = 6.14$.
8. Steel plate instead: frustum 2 becomes steel, $k_2 = 4996$ kN/mm, while
   frusta 1 and 3 stay cast iron, so $k_m = 1498$ kN/mm and $C = 0.280$.
9. **The aluminum plate raises the bolt's share by about a third**, from
   $C = 0.280$ to $0.380$. Here the load factor governs: the bolt would reach
   its proof load at $6.14P$, well before the joint opens at $11.29P$.

## Check yourself

**1.** In Example 1 the cap is made of aluminum instead, $E = 71$ GPa, and
the flange stays steel, each still 20 mm thick. What is $C$ now, and how much
of the 10.05 kN reaches each bolt?

??? note "Answer"
    Two frusta, each $t = 20$ mm and $D = 18$ mm, meeting at mid-grip:
    $k_{Al} = 1533$ kN/mm and $k_{St} = 4470$ kN/mm, so
    $k_m = 1/(1/1533 + 1/4470) = 1142$ kN/mm and
    $C = 518.8/(518.8 + 1142) = 0.312$. Each bolt's tension rises by
    $CP = 3.14$ kN instead of 1.89 kN. Two steel frusta give $4470/2 = 2235$
    kN/mm, the one-material result of Example 1.

**2.** In Example 1, what cylinder pressure would open the joint, and what
carries the pressure load beyond it?

??? note "Answer"
    The separation factor is 6.43, so the joint opens at about
    $6.43(16) = 103$ MPa, a load of $P_0 = 64.7$ kN per bolt. Beyond it the
    cap no longer presses on the flange, the bolts carry the whole load, and
    the O-ring sees a gap that grows with pressure.

**3.** For a bolt preloaded to $0.75F_p$, why can $n_p$ never exceed 1.33,
whatever the load? Which factor tells you how much the load can grow?

??? note "Answer"
    At $P = 0$, $n_p = F_p/F_i = 1/0.75 = 1.33$, and any load only lowers it.
    The preload has used three quarters of the proof load by design, so $n_p$
    says little about the external load. The load factor
    $n_L = (F_p - F_i)/(CP)$ is the number of times $P$ can grow before the
    bolt reaches proof, provided the joint is still closed then. In Example 1,
    $n_p = 1.29$ while $n_L = 9.24$.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Bolt stiffness | $k_b = \dfrac{A_d A_t E}{A_d l_t + A_t l_d}$ | the bolt as shank and thread in series | $l_d = L - L_T$ and $l_t = l - l_d$ inside the grip |
| Frustum stiffness | $k_i = \dfrac{0.5774\pi E d}{\ln\left[\dfrac{(1.155t + D - d)(D + d)}{(1.155t + D + d)(D - d)}\right]}$ | one layer of the members | 30° pressure cone; split at each change of material and at mid-grip |
| Members in series | $\dfrac{1}{k_m} = \sum \dfrac{1}{k_i}$ | a grip of several frusta | every frustum carries the same clamp force |
| Members of one material | $k_m = \dfrac{0.5774\pi E d}{2\ln\left(5\,\dfrac{0.5774l + 0.5d}{0.5774l + 2.5d}\right)}$ | the usual steel or one-alloy joint | washer faces $1.5d$, no gasket in the grip |
| Joint constant | $C = \dfrac{k_b}{k_b + k_m}$ | the bolt's share of $P$ | joint closed, linear elastic |
| Bolt tension | $F_b = CP + F_i$ | bolt load under the external load | $P < P_0$ |
| Members' force | $F_m = (1 - C)P - F_i$ | clamp force left on the joint | $P < P_0$; negative is compression |
| Separation load | $P_0 = \dfrac{F_i}{1 - C}$ | load per bolt that opens the joint | $P$ shared equally |
| Separation factor | $n_0 = \dfrac{F_i}{P(1 - C)}$ | margin against opening, sealing | $P$ shared equally |
| Load factor | $n_L = \dfrac{S_p A_t - F_i}{CP}$ | margin on $P$ before the bolt reaches proof | valid only if $n_L < n_0$ |
| Proof factor | $n_p = \dfrac{S_p A_t}{CP + F_i}$ | bolt tension against proof load | at most $F_p/F_i$ |

Symbols: $d$ major diameter, $A_d = \pi d^2/4$, $A_t$ tensile-stress area,
$E$ modulus, $l$ grip, $L$ bolt length, $L_T$ threaded length, $l_d$ and
$l_t$ unthreaded and threaded lengths in the grip, $t$ and $D$ a frustum's
thickness and smaller diameter, $k_b$ and $k_m$ stiffnesses of the bolt and
the members (N/mm), $C$ joint constant, $P$ external load per bolt, $F_i$
preload, $F_b$ bolt tension, $F_m$ members' force, $S_p$ proof strength,
$F_p = S_pA_t$ proof load. The stiffnesses are in Shigley
[§8-4, p. 448][S8-4] and [§8-5, p. 451][S8-5], the load sharing in
[§8-7, p. 459][S8-7], and the load factors in [§8-9, p. 464][S8-9].

<!-- shigley-links -->
[S8-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4
[S8-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/306[data-uuid-1e41c714a81b48f8b511f205c8c0b2ec]!/4
[S8-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/308[data-uuid-1e98eb2c914445f79c3cdf6b5b4e26bd]!/4
[S8-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4
[S8-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4
[S8-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4
[S8-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4
