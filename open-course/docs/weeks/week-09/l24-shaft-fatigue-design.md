# L24: Fatigue design of a shaft

**Pre-class (required):** step through the
[L24 presentation](slides/l24-shaft-fatigue-design-pre-class.html){target=_blank}
and read Shigley [§7-4, p. 392][S7-4].

## What you already know

From L23 you can combine the bending and torsional stresses at one point into
$\sigma_a'$ and $\sigma_m'$ and find $n_f$ with the modified Goodman line. From
Week 2 you can draw a shaft's moment diagram, and from Week 8 you can read
$K_t$ for a shoulder or a groove from a chart and turn it into $K_f$. This
lecture answers two design questions: **where along a shaft will it crack
first, and how large must it be so that it does not?**

## The idea: check every feature, not just the largest moment

A shaft cracks at a stress raiser, which is not always where the moment is
largest: a shoulder fillet, the end of a keyseat, a retaining-ring groove, the
edge of a press fit. The stress there is the nominal stress multiplied by
$K_f$, so a sharp feature at a modest moment can be worse than a gentle one at
the peak moment. The check therefore runs over a list of features
([§7-4, p. 392][S7-4]):

1. Draw the bending moment and torque diagrams. When the loads act in two
   planes, the moment at each section is the resultant,
   $M = \sqrt{M_{xy}^2 + M_{xz}^2}$, where $M_{xy}$ and $M_{xz}$ are the
   moments in the two perpendicular planes that contain the shaft's axis $x$.
2. List every feature with its diameter, $M$, $T$, $K_t$ and $K_{ts}$.
3. At each feature find $K_f$ and $K_{fs}$, then $\sigma_a'$, $\sigma_m'$ and
   $n_f$. The smallest $n_f$ governs.
4. Check first-cycle yield at the governing feature.

To **size** a new shaft, the diameters and fillet radii are not known yet,
and so neither are $K_t$ and $k_b$. Start from first-pass factors for typical features
([Table 7-1, p. 398][T7-1]), take $q = 1$, which is conservative, and guess
$k_b$. Solve for $d$, recompute $k_b$ at that diameter, and repeat; then
choose a stock size and check it with the real factors.

## The equations

For a solid round shaft with no axial load, rotating or not, the L23
equations with $\sigma = 32M/(\pi d^3)$ and $\tau = 16T/(\pi d^3)$ collapse
into one line,
the distortion-energy Goodman criterion ([§7-4, p. 392][S7-4]):

$$
\frac{1}{n_f} = \frac{16}{\pi d^3}\left\{\frac{1}{S_e}\left[4(K_f M_a)^2 + 3(K_{fs} T_a)^2\right]^{1/2} + \frac{1}{S_{ut}}\left[4(K_f M_m)^2 + 3(K_{fs} T_m)^2\right]^{1/2}\right\}
$$

Solved for the diameter that gives a chosen factor of safety $n$:

$$
d = \left(\frac{16\,n}{\pi}\left\{\frac{1}{S_e}\left[4(K_f M_a)^2 + 3(K_{fs} T_a)^2\right]^{1/2} + \frac{1}{S_{ut}}\left[4(K_f M_m)^2 + 3(K_{fs} T_m)^2\right]^{1/2}\right\}\right)^{1/3}
$$

Here $M_a$ and $M_m$ are the alternating and midrange bending moments and
$T_a$ and $T_m$ the alternating and midrange torques at the feature, in
N mm; $K_f$ and $K_{fs}$ are its fatigue stress-concentration factors; $S_e$
and $S_{ut}$ are in MPa, so $d$ comes out in mm. The size factor for a
rotating round shaft is $k_b = (d/7.62)^{-0.107}$ for
$2.79 \le d \le 51$ mm ([§6-9, p. 321][S6-9]); a shaft that does not rotate
uses $d_e = 0.370d$ in place of $d$.

**When they apply.** The shaft is solid and round, rotating or not, and
carries no significant axial load; the bending and torsional stresses rise and
fall in phase, at the same frequency. A rotating shaft under a moment fixed in
space has $M_m = 0$. Because $S_e$ depends on $d$
through $k_b$, the sizing equation needs a guess of $k_b$ and one or two
repeats.

## Example 1: the intermediate shaft of a spur-gear reducer

![CAD model of a reducer intermediate shaft on two pillow-block bearings, with a large gear keyed near the left bearing and a pinion to its right; leaders mark the end of the keyseat at the gear hub and the shoulder fillet where the shaft steps up beside the gear](figures/l24-ex1-reducer-shaft.png)

*Intermediate shaft of a two-stage spur-gear reducer: the gear is keyed to a
30 mm seat, and a shoulder with a 3 mm fillet locates it. CAD model and
render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l24-ex1-reducer-shaft.step)).*

**Given.** The shaft is machined from AISI 1045 cold-drawn steel,
$S_{ut} = 630$ MPa and $S_y = 530$ MPa ([Table A-20, p. 1074][TA-20]). It
carries a steady torque $T = 120$ N m between the gear and the pinion, and the
gear forces keep their direction while it turns. Two features on the 30 mm
diameter:

- the **shoulder fillet** ($D/d = 1.2$, $r/d = 0.1$), where $M = 150$ N m,
  $K_t = 1.63$, $K_{ts} = 1.34$, $q = 0.83$ and $q_s = 0.87$;
- the **end of the end-milled keyseat**, where $M = 120$ N m; take the
  first-pass $K_f = 2.14$ and $K_{fs} = 3.0$ ([Table 7-1, p. 398][T7-1],
  with $q = 1$).

Use 50 percent reliability ($k_e = 1$) and $k_d = k_f = 1$.

**Find.** Which feature governs, and its fatigue factor of safety.

![Modified Goodman diagram for the reducer shaft with the Goodman line from 204 MPa to 630 MPa, the dashed first-cycle yield line, the shoulder's working point at 51 MPa midrange and 86 MPa alternating, and the keyseat's at 118 MPa midrange and 97 MPa alternating, each with its load line from the origin to the Goodman line](figures/l24-ex1-goodman.png)

*Both features on one Goodman diagram. The keyseat sits closer to the line even
though its moment is smaller. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Endurance limit at 30 mm: $k_a = 3.04(630)^{-0.217} = 0.751$,
   $k_b = (30/7.62)^{-0.107} = 0.864$, so
   $S_e = (0.751)(0.864)(0.5)(630\ \text{MPa}) = 204$ MPa.
2. Nominal stresses:
   $\sigma = 32M/(\pi d^3) = 56.6$ MPa at the shoulder and 45.3 MPa at the
   keyseat; $\tau = 16T/(\pi d^3) = 22.6$ MPa at both.
3. Shoulder factors: $K_f = 1 + 0.83(1.63 - 1) = 1.52$ and
   $K_{fs} = 1 + 0.87(1.34 - 1) = 1.30$.
4. Shoulder: $\sigma_a' = (1.52)(56.6) = 86.0$ MPa,
   $\sigma_m' = \sqrt{3}(1.30)(22.6) = 51.0$ MPa, and
   $1/n_f = 86.0/204 + 51.0/630 = 0.422 + 0.081$, so $n_f = 1.99$.
5. Keyseat: $\sigma_a' = (2.14)(45.3) = 96.9$ MPa,
   $\sigma_m' = \sqrt{3}(3.0)(22.6) = 117.6$ MPa, and
   $1/n_f = 96.9/204 + 117.6/630 = 0.475 + 0.187$, so $n_f = 1.51$.
6. Yield at the keyseat: $\sigma_{max}' = \sqrt{96.9^2 + 117.6^2} = 152.4$ MPa,
   so $n_y = 530/152.4 = 3.48$ (the quick check gives 2.47).
7. **Result: the keyseat governs, with $n_f = 1.51$**, although its moment is
   20 percent smaller than the shoulder's. The steady torque matters there
   because $K_{fs} = 3.0$ triples it. At 99 percent reliability
   ($k_e = 0.814$), $S_e = 166$ MPa and the keyseat's $n_f$ drops to 1.30.

## Example 2: sizing the head shaft of a grain bucket elevator

![CAD model of a bucket-elevator head shaft on two pillow-block bearings 500 mm apart, with a chain sprocket keyed at mid-span, the chain and two buckets hanging below it, and the drive coupling at the right end](figures/l24-ex2-elevator-head-shaft.png)

*Head shaft of a grain bucket elevator: the drive turns the sprocket, which
lifts the chain of buckets. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l24-ex2-elevator-head-shaft.step)).*

**Given.** At the sprocket's end-milled keyseat the shaft carries
$M = 200$ N m from the chain pull and the sprocket's weight, fixed in
direction while it turns, and a steady torque $T = 300$ N m from the drive.
Take the first-pass $K_f = 2.14$ and $K_{fs} = 3.0$ ([Table 7-1, p. 398][T7-1],
$q = 1$). The shaft is machined from AISI 1040 cold-drawn steel,
$S_{ut} = 590$ MPa and $S_y = 490$ MPa ([Table A-20, p. 1074][TA-20]), and
must have $n_f = 2.0$ at 50 percent reliability. The bar stock comes in 40,
42, 45, 48 and 50 mm diameters.

**Find.** The diameter at the keyseat, as one of the stock sizes.

**Solution.**

1. Fully reversed bending and steady torque: $M_a = 200\,000$ N mm, $M_m = 0$,
   $T_a = 0$, $T_m = 300\,000$ N mm.
2. $k_a = 3.04(590)^{-0.217} = 0.761$. Guess $k_b = 0.85$:
   $S_e = (0.761)(0.85)(0.5)(590\ \text{MPa}) = 190.9$ MPa.
3. The two bracketed terms: $\sqrt{4(2.14 \times 200\,000)^2} = 856\,000$ N mm
   and $\sqrt{3(3.0 \times 300\,000)^2} = 1\,558\,800$ N mm.
4. $d = \left[\dfrac{16(2.0)}{\pi}\left(\dfrac{856\,000}{190.9} + \dfrac{1\,558\,800}{590}\right)\right]^{1/3} = 41.7$ mm.
5. Repeat with $k_b = (41.7/7.62)^{-0.107} = 0.834$: $S_e = 187.2$ MPa and
   $d = 41.9$ mm. A third pass changes nothing in the first decimal.
6. Choose **$d = 42$ mm**, the smallest stock size above 41.9 mm. Check it:
   $k_b = 0.833$, $S_e = 187.1$ MPa, and the criterion gives $n_f = 2.02$.
   First cycle: $\sigma_a' = 58.8$ MPa, $\sigma_m' = 107.2$ MPa,
   $\sigma_{max}' = 122.3$ MPa and $n_y = 490/122.3 = 4.01$.
7. **Result: 42 mm at the keyseat**, with $n_f = 2.02$. With a real keyseat
   drawing, $K_f$ comes from its own fillet radius.

## Check yourself

**1.** In Example 1, a retaining ring holds the gear against its shoulder.
Its groove ($K_f = 5.0$, $K_{fs} = 3.0$) is cut in the 30 mm diameter on the
gear's other side, between the gear and the left bearing. The torque enters
the shaft at the gear and leaves at the pinion, so none passes the groove.
What is the largest bending moment at the groove for which it does not become
the weakest feature?

??? note "Answer"
    With no torque the groove has $\sigma_m' = 0$, and the Goodman line gives
    $n_f = S_e/\sigma_a'$. To stay at or above the keyseat's $n_f = 1.51$ it
    needs $\sigma_a' \le 204/1.51 = 135$ MPa, a nominal bending stress of at
    most $135/5.0 = 27.0$ MPa, so
    $M \le \pi(30\ \text{mm})^3(27.0\ \text{MPa})/32 = 71.6$ N m. The moment
    falls to zero at the bearing, so a groove close to it is safe.

**2.** In Example 2, the elevator reverses often, so the torque swings
between $+300$ and $-300$ N m with no steady part. Does the shaft get larger
or smaller?

??? note "Answer"
    Larger. The torque moves from the midrange term, divided by $S_{ut}$, to
    the alternating term, divided by $S_e$, which is about a third of
    $S_{ut}$. Repeating the sizing gives $d = 46.1$ mm, so the next stock
    size, 48 mm. This treats the torque as if it reversed in phase with the
    bending on every turn. It actually reverses with the elevator, far less
    often than the shaft turns, so 48 mm is on the safe side; Miner's rule
    ([L25](l25-miners-rule.md)) can count the few reversals more closely.

**3.** Why does the sizing equation need a guess and a repeat, and why does it
settle so fast?

??? note "Answer"
    $S_e$ contains $k_b$, which depends on the diameter being solved for. The
    exponent in $k_b$ is small ($-0.107$), so a 10 percent change in $d$
    moves $k_b$ by about 1 percent, and $d$ changes by a third of that. A
    guess of 0.85 is usually within a few percent; one repeat settles it.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Resultant moment | $M = \sqrt{M_{xy}^2 + M_{xz}^2}$ | the moment at a section with loads in two planes | round shaft |
| Distortion-energy Goodman check | $\dfrac{1}{n_f} = \dfrac{16}{\pi d^3}\left\{\dfrac{\left[4(K_f M_a)^2 + 3(K_{fs} T_a)^2\right]^{1/2}}{S_e} + \dfrac{\left[4(K_f M_m)^2 + 3(K_{fs} T_m)^2\right]^{1/2}}{S_{ut}}\right\}$ | $n_f$ at each feature | solid round shaft, no axial load, in phase |
| Diameter for a factor of safety | $d = \left(\dfrac{16 n}{\pi}\left\{\dfrac{\left[4(K_f M_a)^2 + 3(K_{fs} T_a)^2\right]^{1/2}}{S_e} + \dfrac{\left[4(K_f M_m)^2 + 3(K_{fs} T_m)^2\right]^{1/2}}{S_{ut}}\right\}\right)^{1/3}$ | sizing a shaft | same; iterate on $k_b$ |
| Fatigue stress-concentration factors | $K_f = 1 + q(K_t - 1)$, $K_{fs} = 1 + q_s(K_{ts} - 1)$ | each feature | $q = 1$ for a first pass |
| Size factor | $k_b = (d/7.62)^{-0.107}$ | $S_e$ at diameter $d$ in mm | rotating, $2.79 \le d \le 51$ mm |

Symbols: $M_a$, $M_m$ alternating and midrange bending moments and $T_a$,
$T_m$ alternating and midrange torques (N mm); $K_t$, $K_{ts}$ geometric and
$K_f$, $K_{fs}$ fatigue stress-concentration factors for bending and torsion;
$q$, $q_s$ notch sensitivities; $n$ design factor of safety; $d$ diameter
(mm).

<!-- shigley-links -->
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[T7-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/8[data-uuid-c95c6a41d85446cda0cdfad764471f38]/26[data-uuid-c6d586a3282b4b838e7c85e0bc07ab8d]/2[data-uuid-e3b4241f4f934700a15ed4c2e174a153]
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
