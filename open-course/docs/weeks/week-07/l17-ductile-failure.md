# L17: Static failure of ductile parts

**Pre-class (required):** step through the
[L17 presentation](slides/l17-ductile-failure-pre-class.html){target=_blank}
and read Shigley [§5-1, p. 256][S5-1], static strength;
[§5-3, p. 259][S5-3], failure theories; [§5-4, p. 259][S5-4], the
maximum-shear-stress theory; [§5-5, p. 261][S5-5] again, distortion energy;
and [§5-7, p. 270][S5-7], the summary for ductile materials, with its worked
Examples 5-3 and 5-4 (no link available).

## What you already know

[L16](../week-06/l16-von-mises.md) reduced any stress state to the von Mises
stress $\sigma'$ and compared it with the yield strength, $n = S_y/\sigma'$.
[L14](../week-06/l14-combined-loading.md) found the principal stresses of a
surface element, with the third principal stress zero at the free surface. A
tension test of a ductile metal shows yielding at $S_y$, then a long stretch
before it breaks; a stick of chalk twisted to failure breaks on a helix
instead, with no yielding at all. L17 to L19 sort parts into those two
families.

## The idea: ductile metals yield by shear

**Yielding is slip.** In a ductile metal, yielding is crystal planes sliding
over one another, and shear stress drives the sliding. In a tension test at
yield, the largest shear stress is $S_y/2$, on planes at 45° to the load, and
that is where the slip bands of a yielded specimen run.

**The maximum-shear-stress theory (MSS, or Tresca)** says that a part yields
when its largest shear stress reaches $S_y/2$, the largest shear stress in a
tension specimen at yield. **The distortion-energy theory (DE, or von
Mises)**, from L16, says that it yields when the energy of shape change
reaches its value in a tension specimen at yield. The two agree for a single
tensile or compressive stress and for equal tension in two directions. They
differ most in pure shear, and where one in-plane principal stress is half the
other with the same sign: there DE's factor of safety is 15 percent higher
than MSS's. MSS is never the less conservative of the two. Tests on ductile
metals fall between them, closer to DE, so DE is the theory for analysis and
MSS a quick, conservative check.

**Include the zero.** The largest shear stress is $(\sigma_1 - \sigma_3)/2$,
with all three principal stresses ordered, and at a free surface one of the
three is zero. When the two stresses in the plane of the element are both
tensile, the zero is $\sigma_3$; when both are compressive, it is $\sigma_1$.
Either way the largest shear stress acts on planes tilted out of the
element's plane. A Mohr's circle drawn for the plane alone
misses it.

## The equations

**Maximum shear stress.** Yielding is predicted when
$\tau_{\max} = (\sigma_1 - \sigma_3)/2$ reaches $S_y/2$, so

$$
n = \frac{S_y}{\sigma_1 - \sigma_3}.
$$

In plane stress, with the two in-plane principal stresses $\sigma_A \ge \sigma_B$
and the third zero, this becomes three cases:

| Stress state | $\sigma_1$, $\sigma_3$ | MSS factor of safety |
|---|---|---|
| $\sigma_A \ge \sigma_B \ge 0$ | $\sigma_A$, 0 | $n = S_y/\sigma_A$ |
| $\sigma_A \ge 0 \ge \sigma_B$ | $\sigma_A$, $\sigma_B$ | $n = S_y/(\sigma_A - \sigma_B)$ |
| $0 \ge \sigma_A \ge \sigma_B$ | 0, $\sigma_B$ | $n = -S_y/\sigma_B$ |

**Distortion energy.** As in L16, $n = S_y/\sigma'$ with
$\sigma' = \sqrt{\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2}$ in plane stress
([Eq. (5-13)][E5-13], p. 263).

**Yield in shear.** In pure shear, $\sigma_1 = \tau$ and $\sigma_3 = -\tau$.
MSS predicts yielding at $S_{sy} = 0.500\,S_y$, DE at
$S_{sy} = 0.577\,S_y$ ([Eq. (5-21)][E5-21], p. 264); their ratio,
$2/\sqrt{3} = 1.155$, is the largest disagreement between the theories.

All of this applies to ductile materials, whose tensile and compressive yield
strengths are equal, under steady loads.

**A thin-walled cylinder under internal pressure** (needed for Example 1),
inside diameter $d_i$, wall $t$, pressure $p$, closed ends, away from the ends
([§3-14, p. 138][S3-14]):

$$
\sigma_t = \frac{p\, d_i}{2t}
$$

$$
\sigma_l = \frac{p\, d_i}{4t}
$$

with the radial stress, between $-p$ inside and zero outside, neglected. These
apply when the wall is thin compared with the radius.

**Chalk and taffy.** A stick of chalk and a piece of taffy, a ductile candy,
are each twisted until they break. Where does each one break: straight across
the axis, or on a 45° spiral?

<details class="demo-video" markdown>
<summary>Play the video: breaking chalk under tension and torsion (BYU Machine Design, on YouTube)</summary>
<iframe src="https://www.youtube-nocookie.com/embed/6IcgO29wcUk" title="Breaking chalk under tension and torsion" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" style="width:100%;max-width:640px;aspect-ratio:16/9;border:0"></iframe>

[Open it on YouTube](https://youtu.be/6IcgO29wcUk).
</details>

<details class="demo-video" markdown>
<summary>Play the video: a Mamba Taffy breaks flat whether in tension or in torsion (BYU Machine Design, on YouTube)</summary>
<iframe src="https://www.youtube-nocookie.com/embed/JV3UbXFfEoI" title="A Mamba Taffy breaks flat whether in tension or in torsion" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" style="width:100%;max-width:640px;aspect-ratio:16/9;border:0"></iframe>

[Open it on YouTube](https://youtu.be/JV3UbXFfEoI).
</details>

??? note "Answer"
    The chalk breaks on a 45° spiral and the taffy straight across. The
    surface of a twisted bar is in pure shear: the largest tension acts at
    45° to the axis, and the largest shear acts on planes across the axis and
    along it. Chalk is brittle and separates across the largest tension.
    Taffy is ductile: it yields by shear and separates on the plane across
    the axis. That is why the theories in this lecture work with shear
    stress, and those in [L18](l18-brittle-failure.md) with normal stress.

The [chalk and Tootsie Roll tutorial](../../chalk-tootsie-failure/index.html)
runs the same test step by step (optional).

## Example 1: a shop air receiver

![CAD model of a horizontal shop air receiver: a cylindrical steel shell 400 mm in inside diameter with domed heads, standing on four legs, with a relief valve and a pressure gauge on top](figures/l17-ex1-receiver.png)

*Shop air receiver. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l17-ex1-receiver.step)).*

**Given.** The shell of a compressor's air receiver is a steel cylinder with
inside diameter $d_i = 400$ mm and wall $t = 3$ mm, closed by welded heads. Its
relief valve opens at $p = 1.2$ MPa. The plate steel has $S_y = 260$ MPa
(supplied value).

**Find.** The factor of safety against yielding of the shell at the relief
pressure, by both theories.

**Assumptions.** The wall is thin: $t$ is 1.5 percent of the radius. The
point checked is on the outside surface, away from the heads, the welds and
the fittings. The pressure is steady.

**Solution.**

1. $\sigma_t = \dfrac{p\, d_i}{2t} = \dfrac{(1.2)(400)}{2(3)} = 80$ MPa and
   $\sigma_l = \dfrac{p\, d_i}{4t} = 40$ MPa; on the outside surface the
   radial stress is zero.
2. Ordered: $\sigma_1 = 80$, $\sigma_2 = 40$, $\sigma_3 = 0$ MPa.
3. The circle through $\sigma_t$ and $\sigma_l$ has a radius of only 20 MPa,
   but the largest shear stress is $(\sigma_1 - \sigma_3)/2 = 40$ MPa, on
   planes tilted 45° through the wall.
4. MSS: $n = \dfrac{S_y}{\sigma_1 - \sigma_3} = \dfrac{260}{80} = 3.25$.
5. DE: $\sigma' = \sqrt{80^2 - (80)(40) + 40^2} = 69.3$ MPa, so
   $n = 260/69.3 = 3.75$.
6. **Critical result: $n = 3.25$ by MSS and 3.75 by DE.** DE's factor is 15
   percent higher, as large a gap as the theories ever have: with
   $\sigma_2 = \sigma_1/2$, the receiver sits where they disagree most. Using
   the in-plane circle's 20 MPa as the largest shear stress would have
   reported $n = 6.5$, twice the true value.

![Three Mohr's circles for the receiver wall: principal stresses 80, 40 and 0 MPa; the in-plane circle through 40 and 80 has a radius of 20 MPa, and the largest circle, through 0 and 80, has a radius of 40 MPa](figures/l17-ex1-mohr.png)

*The three Mohr's circles of the receiver wall. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** On the inside surface the radial stress is $-p = -1.2$ MPa,
which raises $\sigma_1 - \sigma_3$ to 81.2 MPa and lowers the MSS factor to
3.20, a 1.5 percent change, the size of the thin-wall approximation itself.

## Example 2: a pickup's tailgate torsion bar

![CAD model of a pickup tailgate with a 12 mm torsion bar running along the hinge line, anchored to the body at one end and to the tailgate at the other](figures/l17-ex2-torsion-bar.png)

*Tailgate lift-assist torsion bar. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l17-ex2-torsion-bar.step)).*

**Given.** A pickup's tailgate is counterbalanced by a solid spring-steel
torsion bar, $d = 12$ mm, which is twisted as the tailgate opens. Fully open,
the bar carries $T = 60$ N m. The heat-treated steel has $S_y = 1100$ MPa
(supplied value).

**Find.** The factor of safety against yielding by both theories, and how
much the choice of theory matters for this part.

**Assumptions.** Pure torsion along the bar, away from its bent ends. The
steel is ductile. The load is treated as steady here; because the bar is
twisted at every opening, its real design check is fatigue, from Week 8.

**Solution.**

1. $\tau = \dfrac{16T}{\pi d^3} = \dfrac{16(60\,000)}{\pi (12)^3} = 176.8$ MPa.
2. Pure shear: $\sigma_1 = 176.8$, $\sigma_2 = 0$, $\sigma_3 = -176.8$ MPa.
3. MSS: $n = \dfrac{1100}{176.8 - (-176.8)} = \dfrac{1100}{353.7} = 3.11$.
4. DE: $\sigma' = \sqrt{3}\,\tau = 306.3$ MPa, so $n = 1100/306.3 = 3.59$.
5. **Critical result: $n = 3.11$ by MSS and 3.59 by DE, 15 percent apart.**
   Pure shear is the other state in which the theories disagree most, so a
   part loaded mainly in torsion is one where the choice of theory matters:
   for a bar sized by DE, MSS reports a factor 13 percent lower.

![The maximum-shear-stress hexagon inside the distortion-energy ellipse, in the sigma_A, sigma_B plane scaled by S_y, with the receiver's state at (0.31, 0.15) and the torsion bar's at (0.16, -0.16), each with its load line drawn out to both boundaries, which are farthest apart along those two lines](figures/l17-ex2-envelopes.png)

*The two ductile theories in the plane of the principal stresses, with both
examples. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** From the shear yield strengths: MSS
$0.5(1100) = 550$ MPa and $550/176.8 = 3.11$; DE $0.577(1100) = 635$ MPa and
$635/176.8 = 3.59$.

## Check yourself

**1.** For the receiver of Example 1, a classmate draws the circle through
$\sigma_t$ and $\sigma_l$ only and takes its 20 MPa radius as the largest
shear stress. What factor of safety does MSS then give, and what went wrong?

??? note "Answer"
    $n = 260/(2 \times 20) = 6.5$, twice the true 3.25. The zero third
    principal stress was left out: with $\sigma_1 = 80$ and $\sigma_3 = 0$,
    the largest shear stress is 40 MPa, on planes tilted through the wall.

**2.** With $S_y = 300$ MPa, find the factor of safety by both theories for
$(\sigma_A, \sigma_B) = (100, 100)$ MPa and for $(100, -100)$ MPa.

??? note "Answer"
    Equal biaxial tension: MSS $300/100 = 3.00$ and DE
    $\sigma' = 100$ MPa, so 3.00 as well; the theories agree. Pure shear:
    MSS $300/200 = 1.50$ and DE $\sigma' = 173.2$ MPa, so 1.73.

**3.** What diameter would the torsion bar of Example 2 need for MSS to give
the 3.59 that DE gives for 12 mm?

??? note "Answer"
    $\tau$ must fall to $\sqrt{3}/2$ of its value, and $\tau \propto 1/d^3$, so
    $d = 12\,(2/\sqrt{3})^{1/3} = 12.6$ mm. The theory changes a diameter
    by at most 5 percent, because the diameter goes as the cube root of the
    stress.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Maximum shear stress | $n = \dfrac{S_y}{\sigma_1 - \sigma_3}$ | factor of safety against yielding, conservative | ductile, principal stresses ordered, zero included |
| Distortion energy | $n = \dfrac{S_y}{\sigma'}$, $\sigma' = \sqrt{\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2}$ | factor of safety against yielding, best estimate | ductile, plane stress for this form |
| Shear yield strength | $S_{sy} = 0.500\,S_y$ (MSS), $0.577\,S_y$ (DE) | yield in pure shear | ductile |
| Thin-walled cylinder | $\sigma_t = \dfrac{p\, d_i}{2t}$, $\sigma_l = \dfrac{p\, d_i}{4t}$ | wall stresses from internal pressure | wall thin compared with the radius, closed ends for $\sigma_l$ |

<!-- shigley-links -->
[E5-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/56[data-uuid-e8fdeee7fb96409b8212fa662a16f22c]/2[data-uuid-0a3281a38ea8458c8a958d2c59a8a5ee]/2[data-uuid-fab14112bd444da1beeff177a10945a9]/2/2/4[data-uuid-c4387cfd1f304e94a2e1f035f26ccbaf]
[E5-21]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/112[data-uuid-8288f8ffd5b0400d9dbf194a8634d8f6]/2[data-uuid-a60b3427a3f040b793f369ced5132e7a]/2[data-uuid-cffa4e6e093a4c78828c94686279f37a]/2/2/4[data-uuid-d0629302f1fb433d908c01472b23f84d]
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S5-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/206[data-uuid-f4a6501ef42a4f0ea5081a5f8d81c9c3]!/4
[S5-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/210[data-uuid-157c0bf43d7d4b0aa6468fd8ec9f1008]!/4
[S5-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S5-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/218[data-uuid-85c248449c274d00aef2eabad05163b5]!/4
