# L34: Bolt fatigue, bolt patterns and gasketed joints

**Pre-class (required):** step through the
[L34 presentation](slides/l34-bolt-fatigue-patterns-pre-class.html){target=_blank}
and read Shigley [§8-11, p. 468][S8-11], fatigue loading of tension joints,
and [§8-12, p. 475][S8-12], bolted joints loaded in shear. Skim
[§8-10, p. 467][S8-10] on gasketed joints.

**In class:** the [photoelasticity demonstration](../../photoelasticity/index.html),
the stress flowing around a loaded bolt hole in a polystyrene sheet.

## What you already know

From L33 you can split an external load $P$ into $CP$ on the bolt and
$(1 - C)P$ on the members. From [L22](../week-08/l22-goodman.md), in Week 8, you can
place a fluctuating stress on a Goodman diagram and read off its fatigue
factor of safety ([§6-13, p. 345][S6-13]). From statics you can replace a
force by the same force at another point plus a couple. This lecture uses the
first two to check a bolt that is loaded again and again, and the third to
find the most heavily loaded bolt in a group that carries a load in shear.

## The idea: preload keeps the alternating stress small

When the external load on a joint cycles between 0 and $P$, the bolt's
tension cycles between $F_i$ and $F_i + CP$. The alternating part, $CP/2$, is
a small fraction of the load because $C$ is small, and it rides on the large
steady stress of the preload. Without preload the joint opens at once, the
bolt carries all of $P$, and its alternating stress is several times larger
(Example 1 compares the two).

A fatigue crack in a bolt usually starts at the root of the first thread
engaged in the nut, where the load passes from the bolt into the nut. The
endurance strengths for bolts in Shigley's Table 8-17
([§8-11, p. 468][S8-11]) are fully corrected for rolled threads and already
include the thread's fatigue stress-concentration factor, so they are used
directly with stresses computed on $A_t$.

## The equations: fatigue of a preloaded bolt

For an external load per bolt that cycles between 0 and $P$
([§8-11, p. 468][S8-11]):

$$
\sigma_a = \frac{CP}{2A_t}
$$

$$
\sigma_i = \frac{F_i}{A_t}
$$

$$
\sigma_m = \sigma_i + \sigma_a
$$

Here $\sigma_a$ is the alternating stress, $\sigma_i$ the stress from preload
and $\sigma_m$ the midrange stress, all on the tensile-stress area $A_t$.
Because $\sigma_m - \sigma_a = \sigma_i$ whatever the size of $P$, the load
line on the Goodman diagram starts at $\sigma_i$ on the midrange axis and
rises at 45° in stress units. It meets the Goodman line at the strength $S_a$, and the
fatigue factor of safety is the ratio of the two:

$$
S_a = \frac{S_e (S_{ut} - \sigma_i)}{S_{ut} + S_e}
$$

$$
n_f = \frac{S_a}{\sigma_a}
$$

with $S_e$ the bolt's fully corrected endurance strength (Table 8-17,
[§8-11, p. 468][S8-11]) and $S_{ut}$ its ultimate strength
([Table 8-11, §8-6, p. 455][S8-6]).

**When they apply.** The load cycles from zero to $P$ and back, the joint
stays closed ($P < P_0$), and the threads are rolled, as the Table 8-17 values
assume. Cut threads have lower endurance strengths.

## Gasketed joints

An O-ring in a groove, as in L33's cylinder cap, leaves the cap and the flange
metal to metal, and the stiffnesses of L33 apply. A full-face gasket that is
not confined in a groove sits in the grip as one more spring, a soft one in
series with the members: $k_m$ falls, $C$ rises, and more of a cycling load
reaches the bolt (Check yourself, question 1). Shigley [§8-10, p. 467][S8-10]
also bounds the spacing of the bolts around a gasketed cover, so that the
gasket is pressed evenly between them.

## The equations: a bolt group in shear

A load $V$ in the plane of a joint whose line of action misses the centroid
of the bolt group (for bolts of one size, the average of their positions) is
the same as $V$ at the centroid plus a couple $M = Ve$, with $e$ the
perpendicular distance from the centroid to the line of action
([§8-12, p. 475][S8-12]). The plate is taken as rigid, turning about the
centroid. Each of the $N$ bolts then carries an equal **primary shear**,
parallel to $V$, and a **secondary shear** from the couple, perpendicular to
its radius $r_j$ from the centroid:

$$
F' = \frac{V}{N}
$$

$$
F''_j = \frac{M r_j}{\sum r^2}
$$

The force on bolt $j$ is the vector sum of $F'$ and $F''_j$. The largest
lies at a bolt far from the centroid where the two point the same way. Its
shear stress is

$$
\tau = \frac{F}{A}
$$

with $A$ the area in the shear plane: $A_d = \pi d^2/4$ when the unthreaded
shank crosses it, or the thread's minor-diameter area $A_r$
([Table 8-1, §8-1, p. 434][S8-1]) when the threads do. Against yielding in
shear, $S_{sy} = 0.577S_y$ (distortion energy).

**When they apply.** The bolts carry the load in shear: friction between the
plates is ignored, as it must be once the joint slips into bearing. The plate
is much stiffer than the bolts, and the bolts are of one size.

## Example 1: the cylinder cap under cycling pressure

![CAD model of the blind end of a hydraulic cylinder with one quarter cut away: a round cap bolted to the barrel flange by eight bolts and nuts](figures/l33-ex1-cylinder-cap.png)

*The cylinder cap of L33, Example 1. Computer-aided design (CAD) model and
render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l33-ex1-cylinder-cap.step)).*

**Given.** The cylinder of L33, Example 1, cycles between 0 and 16 MPa at
every stroke, so the load on each bolt cycles between 0 and
$P = 10.05$ kN. From that example, $C = 0.1884$ and $F_i = 52.48$ kN, with
M12 × 1.75 bolts, $A_t = 84.3\ \text{mm}^2$. Class 10.9 has
$S_{ut} = 1040$ MPa ([Table 8-11, §8-6, p. 455][S8-6]) and, with rolled
threads, $S_e = 162$ MPa (Table 8-17, [§8-11, p. 468][S8-11]).

**Find.** Whether the bolts have infinite life, and with what factor of
safety; then the same check with no preload.

**Solution.**

1. $\sigma_a = \dfrac{CP}{2A_t} = \dfrac{(0.1884)(10\,053\ \text{N})}{2(84.3\ \text{mm}^2)} = 11.23\ \text{MPa}$.
2. $\sigma_i = \dfrac{F_i}{A_t} = \dfrac{52\,480\ \text{N}}{84.3\ \text{mm}^2} = 622.5\ \text{MPa}$,
   which is $0.75S_p$.
3. $\sigma_m = 622.5 + 11.23 = 633.7\ \text{MPa}$.
4. $S_a = \dfrac{(162)(1040 - 622.5)}{1040 + 162} = 56.27\ \text{MPa}$.
5. $n_f = \dfrac{S_a}{\sigma_a} = \dfrac{56.27}{11.23} = 5.01$.
6. With no preload the bolt carries all of $P$: $\sigma_a = \sigma_m = P/(2A_t) = 59.6$ MPa.
   The load line now starts at the origin, so
   $n_f = 1\big/\left(\dfrac{59.6}{162} + \dfrac{59.6}{1040}\right) = 2.35$.
7. **Infinite life, with $n_f = 5.01$.** The pressure moves each bolt's
   stress by only $\pm 11.2$ MPa. Preload more than doubles the fatigue
   factor of safety, from 2.35 to 5.01, and keeps the seal closed.

![Goodman diagram with the Goodman line from 162 MPa on the alternating axis to 1040 MPa on the midrange axis, the load line rising at 45 degrees in stress units, drawn steeper because the alternating axis is stretched, from the preload stress of 622.5 MPa, the stress point at (633.7, 11.2) MPa and the strength point at an alternating stress of 56.3 MPa](figures/l34-ex1-goodman.png)

*Goodman diagram for the cap bolts. The load line starts at the preload
stress $\sigma_i$ and rises at 45° in stress units; it looks steeper because
the alternating axis is stretched. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

## Example 2: the bolts that hold a bicycle's disc brake rotor

![CAD model of a bicycle disc brake rotor, 160 mm across, bolted to the wheel hub by six bolts on a 44 mm circle, with the brake caliper gripping the rotor on one side](figures/l34-ex2-brake-rotor.png)

*Disc brake rotor on its hub, with the caliper. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l34-ex2-brake-rotor.step)).*

**Given.** In a hard stop, the front tire pushes back on the road with 785 N
(a 100 kg rider and bike slowing at 0.8 times the acceleration of gravity, all
on the front wheel). The wheel's rolling radius is 350 mm. The brake pads
grip the rotor at an effective radius of 70 mm. Six M5 × 0.8 bolts of
property class 10.9 on a 44 mm circle hold the rotor to the hub, one of them
on the radius through the middle of the caliper. The bolts
are threaded to the head, so the threads cross the shear plane between rotor
and hub; the minor-diameter area of the thread is
$A_r = 12.7\ \text{mm}^2$ ([Table 8-1, §8-1, p. 434][S8-1]). Class 10.9 has
$S_y = 940$ MPa ([Table 8-11, §8-6, p. 455][S8-6]); take the shear yield
strength as $S_{sy} = 0.577S_y$. Friction between the
rotor and the hub, clamped by the bolts' preload, normally carries this
torque; check the bolts as if the joint had slipped and they carried it in
shear.

**Find.** The bolt that carries the largest force, and its factor of safety
against yielding in shear.

**Solution.**

1. Braking torque on the wheel: $T = (785\ \text{N})(0.350\ \text{m}) = 274.75\ \text{N m}$.
2. Pad force on the rotor: $F = T/r_{pad} = 274.75/0.070 = 3925\ \text{N}$.
   Moved to the hub axis, the centroid of the bolt circle, it becomes 3925 N
   there plus the couple $M = (3925\ \text{N})(70\ \text{mm}) = 274\,750\ \text{N mm}$.
3. Primary shear: $F' = 3925/6 = 654.2\ \text{N}$ on each bolt, opposing the
   pad force.
4. Every bolt is at $r = 22$ mm, so $\sum r^2 = 6(22)^2 = 2904\ \text{mm}^2$ and
   $F'' = \dfrac{(274\,750)(22)}{2904} = 2081.4\ \text{N}$, perpendicular to
   each radius.
5. At the bolt nearest the caliper, $F''$ points the same way as $F'$:
   $F = 654.2 + 2081.4 = 2735.6\ \text{N}$. At the opposite bolt they oppose:
   $2081.4 - 654.2 = 1427\ \text{N}$.
6. $\tau = \dfrac{F}{A_r} = \dfrac{2735.6\ \text{N}}{12.7\ \text{mm}^2} = 215.4\ \text{MPa}$.
7. $S_{sy} = 0.577(940) = 542.4\ \text{MPa}$, so $n = 542.4/215.4 = 2.52$.
8. **The bolt nearest the caliper carries the most, 2.74 kN, with
   $n = 2.52$** against yielding in shear, even with the clamp lost.

![Bolt circle of the rotor with each bolt's primary shear (all the same, opposing the pad force), secondary shear (perpendicular to the radius) and their resultant; the resultant is largest at the bolt on the caliper side, drawn bold](figures/l34-ex2-shear-vectors.png)

*Forces of the bolts on the rotor: primary (blue), secondary (orange) and
resultant (black). Drawn by [make_diagrams.py](figures/make_diagrams.py).*

## Check yourself

**1.** A full-face gasket replaces the O-ring in Example 1, and the joint
constant rises to $C = 0.50$, with the same preload. Do the bolts still meet
a fatigue factor of safety of 2 on the load line of Example 1, and does the
cap stay clamped at 16 MPa?

??? note "Answer"
    $\sigma_a = (0.50)(10\,053)/(2 \times 84.3) = 29.8$ MPa. The preload is
    unchanged, so $S_a = 56.27$ MPa still, and $n_f = 56.27/29.8 = 1.89$:
    below 2. The cap stays clamped, with $P_0 = 52.48/0.50 = 105$ kN per
    bolt against 10.05 kN. Fatigue, not separation, limits the gasketed
    joint.

**2.** In Example 2 the rotor is mounted on a 60 mm bolt circle instead.
How large is the force on the worst bolt?

??? note "Answer"
    $F'' = M r/\sum r^2 = M/(6r) = 274\,750/(6 \times 30) = 1526.4$ N, and
    the worst bolt carries $654.2 + 1526.4 = 2180.6$ N, 20 percent less than
    on the 44 mm circle. The primary shear does not change.

**3.** If the cap of Example 1 were never taken off, the bolts could be
preloaded to $0.90F_p$. What would that do to the fatigue factor of safety,
and why?

??? note "Answer"
    $\sigma_a$ stays 11.23 MPa, because $C$ and $P$ do not change. The
    preload stress rises to $\sigma_i = 0.90(830) = 747.0$ MPa, which starts
    the load line closer to $S_{ut}$:
    $S_a = 162(1040 - 747.0)/1202 = 39.49$ MPa and
    $n_f = 39.49/11.23 = 3.52$, down from 5.01. On the Goodman line a higher
    steady stress leaves less room for the alternating one. The higher
    preload still raises the separation load, to $P_0 = 77.6$ kN per bolt.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Alternating stress | $\sigma_a = \dfrac{CP}{2A_t}$ | bolt stress amplitude | load per bolt cycles from 0 to $P$, joint closed |
| Preload stress | $\sigma_i = \dfrac{F_i}{A_t}$ | start of the load line | $A_t$ from Table 8-1 |
| Midrange stress | $\sigma_m = \sigma_i + \sigma_a$ | the stress point on the Goodman diagram | as above |
| Goodman strength on the load line | $S_a = \dfrac{S_e(S_{ut} - \sigma_i)}{S_{ut} + S_e}$ | the alternating strength the bolt can take | $S_e$ from Table 8-17, rolled threads |
| Fatigue factor of safety | $n_f = \dfrac{S_a}{\sigma_a}$ | infinite-life check of a preloaded bolt | as above |
| Primary shear | $F' = \dfrac{V}{N}$ | each bolt's share of the load | bolts of one size |
| Secondary shear | $F''_j = \dfrac{M r_j}{\sum r^2}$ | each bolt's share of the couple | rigid plate turning about the centroid |
| Bolt shear stress | $\tau = \dfrac{F}{A}$ | stress in the worst bolt | $A = A_d$ for the shank, $A_r$ for threads in the shear plane |
| Shear yield strength | $S_{sy} = 0.577S_y$ | factor of safety in shear | distortion energy, ductile bolt |

Symbols: $P$ external load per bolt, $C$ joint constant, $A_t$
tensile-stress area, $F_i$ preload, $\sigma_a$, $\sigma_m$ and $\sigma_i$
alternating, midrange and preload stresses, $S_e$ fully corrected endurance
strength, $S_{ut}$ ultimate strength, $S_a$ alternating strength, $n_f$
fatigue factor of safety; $V$ load in the plane of the joint, $e$ its
distance from the centroid, $M = Ve$, $N$ number of bolts, $r_j$ radius of
bolt $j$ from the centroid, $F'$ and $F''_j$ primary and secondary shear,
$A_d$ and $A_r$ shank and minor-diameter areas, $S_y$ and $S_{sy}$ yield
strengths in tension and shear. Fatigue of tension joints is in Shigley
[§8-11, p. 468][S8-11], and joints in shear in [§8-12, p. 475][S8-12].

<!-- shigley-links -->
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
[S8-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4
[S8-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4
[S8-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/318[data-uuid-b1a25e2ca1ae44ddbcbd8f52dd7f5bbd]!/4/2[data-uuid-31e273ce91b345a8a2d907be05e04a44]/10[data-uuid-d785c4641a4b42048aedc80426bf72a6]/2[data-uuid-f1044231a6fc4e6b95ca545ae43686b8]
[S8-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4
[S8-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4
