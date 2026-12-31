# Homework 6 key

For [Homework 6](homework-6.md). Grade your work against the checklist under
each problem, as the [syllabus](../../course/syllabus.md) describes. Each
assumption below quotes the sentence of the problem that allows it. Small
differences from rounding earn full credit. A factor of safety from a theory
of the wrong family (a yield theory for a brittle part, or a fracture theory
with $S_{ut}$ for a ductile one) earns no credit for that step, even when the
number happens to be close. The theories are abbreviated as in the problem
set: maximum shear stress (MSS), distortion energy (DE), brittle Coulomb-Mohr
(BCM) and modified Mohr (MM).

## Problem 1 (20 points)

**Answer:** **no, the shank does not yield.** Its factor of safety is
**1.61 by MSS** and **1.74 by DE**. The torque raises the von Mises stress 44
percent above the tension alone.

**Assumptions.**

- Ductile steel, so a yield theory: "The bolt steel has $S_y = 640$ MPa
  (supplied value) and is ductile."
- Tension and torsion on a plain round section: "the plain round shank, 10 mm
  in diameter, carries an axial tension of 20 kN and, from the friction in the
  threads, a torque of 30 N m".
- Steady loads: "All loads are steady."

**Solution.**

1. $\sigma = \dfrac{4F}{\pi d^2} = \dfrac{4(20\,000)}{\pi (10)^2} = 254.65$ MPa and
   $\tau = \dfrac{16T}{\pi d^3} = \dfrac{16(30\,000)}{\pi (10)^3} = 152.79$ MPa,
   everywhere on the shank's surface.
2. Mohr's circle: $C = 127.3$ MPa and $R = \sqrt{127.3^2 + 152.8^2} = 198.9$ MPa,
   so $\sigma_1 = 326.2$, $\sigma_2 = 0$ and $\sigma_3 = -71.6$ MPa.
3. MSS: $n = \dfrac{S_y}{\sigma_1 - \sigma_3} = \dfrac{640}{397.8} = 1.61$.
4. DE: $\sigma' = \sqrt{\sigma^2 + 3\tau^2} = \sqrt{254.65^2 + 3(152.79)^2} = 367.3$ MPa,
   so $n = 640/367.3 = 1.74$.

![The bolt shank's stress element, 254.6 MPa tension and 152.8 MPa shear, and its Mohr's circle with principal stresses of 326.2 and -71.6 MPa](figures/key6-p1-bolt.png)

*Stress element and Mohr's circle of the shank. Drawn by
[make_hw6_figures.py](figures/make_hw6_figures.py).*

**Sanity check.** The second way: $\sigma' = \sqrt{\sigma_1^2 - \sigma_1\sigma_3 + \sigma_3^2} = \sqrt{326.2^2 + (326.2)(71.6) + 71.6^2} = 367.3$ MPa.
The tension alone would give $640/254.65 = 2.51$; once the wrench comes off,
some of the thread torque relaxes, so the bolt is closest to yielding while it
is being tightened.

| Checklist | Points |
|---|---:|
| $\sigma = 254.6$ MPa and $\tau = 152.8$ MPa | 4 |
| Principal stresses, with the zero placed | 4 |
| MSS: $n = 1.61$ | 4 |
| DE: $n = 1.74$ | 4 |
| The verdict, no yielding | 2 |
| A sanity check | 2 |

## Problem 2 (25 points)

**Answer:** the boss breaks first at the **top of its root, where bending
puts it in tension**: **$n = 3.12$ by BCM and 3.37 by MM**. The bottom of the
root, in compression, has $n = 5.91$ (BCM) and 6.89 (MM).

**Assumptions.**

- Brittle gray iron, so a fracture theory: "cast in class 30 gray iron, with
  $S_{ut} = 214$ MPa and $S_{uc} = 752$ MPa (supplied values)".
- A cantilever boss in bending and torsion: "Treat the boss as built in at
  the wall"; the 1.2 kN hangs from an arm that "reaches 150 mm sideways,
  level and at right angles to the boss", so it twists the boss as well as
  bending it.
- Surface stresses only: "neglect the transverse shear and any stress
  concentration where the boss meets the wall".

**Solution.**

1. At the wall the boss carries $M = (1200)(100) = 120\,000$ N mm from the
   load's lever arm along the boss, and $T = (1200)(150) = 180\,000$ N mm from
   the arm.
2. $\sigma = \dfrac{32M}{\pi d^3} = \dfrac{32(120\,000)}{\pi (30)^3} = 45.27$ MPa
   and $\tau = \dfrac{16T}{\pi d^3} = \dfrac{16(180\,000)}{\pi (30)^3} = 33.95$ MPa.
3. Top of the root, $\sigma_x = +45.27$ MPa:
   $\sigma_A, \sigma_B = \dfrac{45.27}{2} \pm \sqrt{\left(\dfrac{45.27}{2}\right)^2 + 33.95^2}$,
   so $\sigma_A = 63.44$ and $\sigma_B = -18.17$ MPa.
4. BCM: $1/n = 63.44/214 + 18.17/752$, so $n = 3.12$. MM:
   $|\sigma_B| < \sigma_A$, so the tensile stress alone decides:
   $n = 214/63.44 = 3.37$.
5. Bottom of the root, $\sigma_x = -45.27$ MPa: $\sigma_A = 18.17$ and
   $\sigma_B = -63.44$ MPa. BCM: $1/n = 18.17/214 + 63.44/752$, so $n = 5.91$.
   MM: $|\sigma_B| > \sigma_A$, so
   $1/n = (752 - 214)(18.17)/[(752)(214)] + 63.44/752$, and $n = 6.89$.

![The Coulomb-Mohr and modified-Mohr boundaries for class 30 gray iron, with the top-of-root state at (63.4, -18.2) MPa and the bottom-of-root state at (18.2, -63.4) MPa and their load lines](figures/key6-p2-bracket.png)

*Both points of the boss against the brittle boundaries. Drawn by
[make_hw6_figures.py](figures/make_hw6_figures.py).*

**Sanity check.** The two points have the same Mohr's circle, mirrored, yet
the compressive one has about twice the margin: for a brittle material the tension
side decides. A yield theory would have rated both points the same.

| Checklist | Points |
|---|---:|
| $M = 120$ N m and $T = 180$ N m at the wall | 4 |
| $\sigma = 45.3$ MPa, $\tau = 34.0$ MPa | 4 |
| Principal stresses at both the top and the bottom of the root | 5 |
| BCM: 3.12 at the top (and 5.91 at the bottom) | 5 |
| MM: 3.37 at the top (and 6.89 at the bottom), with the region identified | 5 |
| A sanity check | 2 |

## Problem 3 (25 points)

**Answer:** the link survives in **steel, $n = 9.25$**, and in **gray iron,
$n = 2.82$** with $K_t$ applied, but **not in cast acrylic, $n = 0.92$**: it
would crack at the fillet.

**Assumptions.**

- Classification by elongation: "Where a problem gives a material's
  elongation, use it to decide whether the material is ductile or brittle":
  15 percent is ductile; under 1 percent and 3 percent are brittle.
- A single tensile stress at the fillet: "A flat tension link", "the nominal
  stress is 40 MPa", "$K_t = 1.9$".
- Steady load: "All loads are steady."

**Solution.**

1. Steel is ductile. Under a steady load the fillet yields locally and $K_t$
   is left out; with a single stress, $\sigma' = \sigma_{\text{nom}}$, so
   $n = 370/40 = 9.25$ (DE and MSS agree here).
2. Gray iron is brittle, so $K_t$ applies:
   $\sigma_{\max} = (1.9)(40) = 76$ MPa, a single tensile stress, for which
   BCM and MM give $n = 214/76 = 2.82$. This is the low end of the iron's
   margin: Shigley's exception for gray iron ([§3-13, p. 136][S3-13]) lets
   $K_t$ be left out, which gives $214/40 = 5.35$. An answer that leaves
   $K_t$ out for the iron and cites that exception is also right; either way
   the link survives.
3. Acrylic is brittle (3 percent is under about 5), so $K_t$ applies:
   $n = 70/76 = 0.92$, below 1.

![Factors of safety of the link: 9.25 in steel, 2.82 in gray iron and 0.92 in acrylic, against the line n = 1](figures/key6-p3-link.png)

*The link's factor of safety in each material. Drawn by
[make_hw6_figures.py](figures/make_hw6_figures.py).*

**Sanity check.** Leaving $K_t$ out for the acrylic would have reported
$70/40 = 1.75$, a safe-looking number for a part that breaks: classifying the
material first is what decides whether the notch counts.

| Checklist | Points |
|---|---:|
| Each material classified from its elongation | 6 |
| Steel: $K_t$ left out, $n = 9.25$ | 5 |
| Gray iron: $K_t$ applied, $n = 2.82$ (or $K_t$ left out, citing Shigley's exception for gray iron, $n = 5.35$) | 5 |
| Acrylic: $K_t$ applied, $n = 0.92$, does not survive | 7 |
| A sanity check | 2 |

## Problem 4 (30 points)

**Answer:** **14 mm.** DE requires 12.83 mm and MSS 13.13 mm, so **both pick
14 mm**, which has $n = 3.25$ by DE and 3.03 by MSS against the design factor
of 2.5. The 12 mm shaft would give only 2.05.

**Given.** Bearings 100 mm apart; pulley 40 mm above the upper bearing with a
net side pull of 600 N; blade torque 25 N m; ductile steel, $S_y = 390$ MPa;
$n_d = 2.5$; diameters 12, 14, 16 or 18 mm.

**Find.** The smallest available diameter at the upper bearing by DE, and
whether MSS changes the choice.

**Sketch.** The spindle on two bearings, the 600 N pull at the pulley above
the upper bearing, the blade's torque at the bottom; the free body with the
two bearing forces.

**Assumptions.**

- Simple supports: "a solid steel shaft in two bearings 100 mm apart, which
  act as simple supports".
- Bending from the belt only: "the belt pulls it sideways with a net 600 N",
  and "neglect the blade's own forces on the shaft".
- Torque through the whole shaft between pulley and blade: "The blade, on the
  bottom end below the lower bearing, takes a steady 25 N m from the shaft".
- Ductile steel and steady loads: "The steel is ductile, with $S_y = 390$ MPa
  (supplied value)", and "All loads are steady."

**Equations.** The largest moment is at the upper bearing, $M = F a$, with
$a = 40$ mm the pulley's overhang above it; with
$\sigma = 32M/(\pi d^3)$ and $\tau = 16T/(\pi d^3)$ in each theory:

$$
d_{DE} = \left(\frac{32\, n_d}{\pi S_y}\sqrt{M^2 + \tfrac{3}{4}T^2}\right)^{1/3}, \qquad
d_{MSS} = \left(\frac{32\, n_d}{\pi S_y}\sqrt{M^2 + T^2}\right)^{1/3}.
$$

**Solve.**

1. Free body: moments about the lower bearing give the upper bearing force
   $(600)(140)/100 = 840$ N, and the lower bearing carries 240 N the other
   way. The moment is largest at the upper bearing:
   $M = (600)(40) = 24\,000$ N mm. $T = 25\,000$ N mm.
2. DE:
   $d = \left(\dfrac{32(2.5)}{\pi (390)}\sqrt{24\,000^2 + \tfrac{3}{4}(25\,000)^2}\right)^{1/3} = 12.83\ \text{mm}$,
   so **14 mm**.
3. MSS:
   $d = \left(\dfrac{32(2.5)}{\pi (390)}\sqrt{24\,000^2 + 25\,000^2}\right)^{1/3} = 13.13\ \text{mm}$,
   also 14 mm.
4. Check at 14 mm: $\sigma = 89.1$ MPa, $\tau = 46.4$ MPa, $\sigma' = 120.0$ MPa,
   so $n = 3.25$ by DE; $\sigma_1 - \sigma_3 = 128.6$ MPa, so $n = 3.03$ by MSS.

![Bending moment along the spindle, zero at the pulley rising to 24 N m at the upper bearing and falling to zero at the lower bearing, and the torque of 25 N m from the pulley to the blade](figures/key6-p4-spindle.png)

*Moment and torque along the spindle. Drawn by
[make_hw6_figures.py](figures/make_hw6_figures.py).*

**Sanity check.** The 12 mm shaft: $\sigma' = 190.5$ MPa and $n = 2.05$, short
of 2.5, so 14 mm is the smallest that works. The two theories' diameters
differ by about 2 percent, within the 5 percent the cube root allows, and both
fall in the same stock interval, so the choice of theory does not matter here.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| Free body and the critical section at the upper bearing | 4 |
| $M = 24$ N m and $T = 25$ N m | 4 |
| DE: 12.83 mm, so 14 mm | 7 |
| MSS: 13.13 mm, so 14 mm as well | 5 |
| Check of the chosen size ($n = 3.25$ by DE) | 3 |
| A sanity check | 2 |

<!-- shigley-links -->
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
