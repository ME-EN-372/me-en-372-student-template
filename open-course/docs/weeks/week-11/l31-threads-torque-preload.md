# L31: Threads, torque and preload

**Pre-class (required):** step through the
[L31 presentation](slides/l31-threads-preload-pre-class.html){target=_blank}
and read Shigley [§8-1, p. 434][S8-1], thread definitions;
[§8-2, p. 438][S8-2], the mechanics of power screws; and
[§8-8, p. 461][S8-8], relating bolt torque to bolt tension. Read
[§8-9, p. 464][S8-9] as far as the recommended preload. Optional:
[§8-6, p. 455][S8-6], bolt strength, where Table 8-11 lists the proof
strengths.

**In class:** the [power-screw scissor jack](../../power-screw-jack/index.html),
which shows where the torque on a screw goes as it lifts a load.

## What you already know

From statics you can find the force that pushes a block up a slope against
friction, and the force that holds it from sliding down. A screw thread is
that slope wrapped around a cylinder, and the nut is the block.

## The idea: most of the torque on a thread goes into friction

A thread does two different jobs. In a **power screw** (a vise, a jack, the
lead screw of a 3D printer or a machine tool) it turns a torque into a large
axial force that moves something. In a **bolt** it turns the wrench torque
into **preload** $F_i$, the tension that clamps a joint together. In both,
most of the torque is spent on friction in the threads and under the nut or
collar.

A designer uses these relations to size a motor or a handle, to decide
whether a screw holds its load when it is let go (**self-locking**), and to
choose the wrench setting that gives a joint the preload it needs. The
preload is chosen first, from the bolt's strength; the torque is only the
means of reaching it, and an uncertain one.

## The equations

**Thread terms** ([§8-1, p. 434][S8-1]): $d$ is the major (nominal)
diameter; $p$ the pitch, the distance between adjacent threads (here $p$ is
not a pressure); $l$ the lead, the distance the nut advances in one turn
($l = p$ for a single-start thread, $l = 4p$ for a four-start one); $d_m$ the
mean diameter ($d_m = d - p/2$ for a square thread); and $\lambda$ the lead
angle:

$$
\tan\lambda = \frac{l}{\pi d_m}
$$

**Power screw torque** ([§8-2, p. 438][S8-2]), for a square thread carrying
an axial load $F$ with thread friction coefficient $f$. Torque to raise the
load (move it against $F$):

$$
T_R = \frac{F d_m}{2}\left(\frac{l + \pi f d_m}{\pi d_m - f l}\right)
$$

Torque to lower it (move it with $F$):

$$
T_L = \frac{F d_m}{2}\left(\frac{\pi f d_m - l}{\pi d_m + f l}\right)
$$

A thrust collar of mean diameter $d_c$ and friction coefficient $f_c$ adds

$$
T_c = \frac{F f_c d_c}{2}
$$

to either. **Self-locking:** the load cannot turn the screw by itself when
$T_L > 0$, that is when

$$
\pi f d_m > l
$$

which is the same as $f > \tan\lambda$. The efficiency of raising, the work
out over the work in, is $F l/(2\pi T_R)$; a self-locking square thread is
always below 50 percent efficient. For an Acme or trapezoidal thread, replace
$f$ by $f\sec\alpha$ in the friction terms, with $\alpha$ half the thread
angle.

**Bolt torque and preload** ([§8-8, p. 461][S8-8]):

$$
T = K F_i d
$$

$K$ is the torque coefficient (a capital $K$; a lowercase $k$ with a
subscript is a stiffness on the [notation page](../../course/notation.md)).
It lumps the thread friction, the friction under the nut and the thread
geometry into one number. It depends on the plating and the lubrication of
the threads and the nut face; Shigley Table 8-15, in [§8-8, p. 461][S8-8], lists it
for common conditions, and 0.20 is used when nothing else is known.

**Choosing the preload** ([§8-9, p. 464][S8-9]), with $A_t$ the
tensile-stress area of the thread ([Table 8-1, §8-1, p. 434][S8-1]) and $S_p$
the proof strength of the bolt's property class
([Table 8-11, §8-6, p. 455][S8-6]):

$$
F_p = A_t S_p
$$

$$
F_i = 0.75\,F_p \quad\text{(a joint that is taken apart again)}
$$

$$
F_i = 0.90\,F_p \quad\text{(a permanent joint)}
$$

**When they apply.** The power screw relations assume steady motion with
uniform friction; starting friction is higher. A self-locking screw can still
creep under vibration. $T = KF_i d$ is approximate: the same torque on bolts
from one box gives a wide scatter of preload, because $K$ scatters. When the
preload matters, measure it (bolt stretch, turn of the nut, or a load-indicating
washer).

## Example 1: does a 3D printer's Z axis hold when the motor is off?

![CAD model of the Z axis of a 3D printer: a vertical trapezoidal lead screw driven by a stepper motor at its base, with a brass nut carrying the X gantry](figures/l31-ex1-lead-screw.png)

*Z axis of a 3D printer: stepper motor, lead screw and nut. CAD model and
render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l31-ex1-lead-screw.step)).*

**Given.** The X gantry, with the print head, weighs $F = 20$ N and hangs on
one vertical lead screw, a TR8 × 8: major diameter $d = 8$ mm, pitch
$p = 2$ mm, four starts, so the lead is $l = 8$ mm and $d_m = 7$ mm. The
brass nut has $f = 0.15$. There is no collar friction (the screw turns in a
ball bearing). Treat the thread as square; its 15 degree flank angle would
raise the friction terms by $\sec 15° = 1.035$, which does not change the
answer.

**Find.** Does the gantry stay up when the motor is switched off? What torque
must the motor supply to raise it and to hold it? How would a single-start
TR8 × 2 screw ($l = 2$ mm) change that?

**Solution.**

1. $\tan\lambda = \dfrac{l}{\pi d_m} = \dfrac{8}{\pi(7)} = 0.364$, so
   $\lambda = 20.0°$, against a friction angle $\tan^{-1} 0.15 = 8.5°$.
2. Self-locking test: $\pi f d_m = \pi(0.15)(7\ \text{mm}) = 3.30$ mm, less
   than $l = 8$ mm, so the screw is **not** self-locking.
3. $T_L = \dfrac{(20\ \text{N})(7\ \text{mm})}{2}\left(\dfrac{3.30 - 8}{\pi(7) + 0.15(8)}\right) = -14.2\ \text{N mm}$.
   Negative: the gantry's weight turns the screw, so the motor must resist
   14.2 N mm to hold it.
4. $T_R = \dfrac{(20)(7)}{2}\left(\dfrac{8 + 3.30}{\pi(7) - 0.15(8)}\right) = 38.0\ \text{N mm}$,
   with an efficiency of $Fl/(2\pi T_R) = 160/239.0 = 67$ percent.
5. A TR8 × 2: $\pi f d_m = 3.30$ mm is more than $l = 2$ mm, so it is
   self-locking ($T_L = +4.08$ N mm, $\lambda = 5.2°$). It needs only
   $T_R = 17.1$ N mm, but its efficiency is 37 percent and the gantry moves
   2 mm per turn instead of 8.
6. **Result: the TR8 × 8 back-drives.** With the motor off, the gantry
   settles unless the motor's holding torque or a brake keeps it up. The
   four-start screw trades self-locking for speed and efficiency.

## Example 2: preload and torque for a pump cover's bolts

![CAD model of a pump casing with its round cover held by a ring of hex bolts, one bolt drawn lifted out above its hole](figures/l31-ex2-pump-cover.png)

*Pump cover held by M16 bolts. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l31-ex2-pump-cover.step)).*

**Given.** The cover of a pump is held by M16 × 2 bolts of property class 8.8,
removed at every service. An M16 × 2 thread has $A_t = 157\ \text{mm}^2$
([Table 8-1, §8-1, p. 434][S8-1]); class 8.8 has $S_p = 600$ MPa
([Table 8-11, §8-6, p. 455][S8-6]). The bolts are zinc plated, used as
received: take $K = 0.20$.

**Find.** The preload and the wrench torque to put on the drawing, and how
much of that torque stretches the bolt.

**Solution.**

1. Proof load: $F_p = A_t S_p = (157\ \text{mm}^2)(600\ \text{MPa}) = 94.2\ \text{kN}$.
2. The joint is taken apart again, so $F_i = 0.75 F_p = 70.7$ kN, and the
   bolt's stress at preload is $F_i/A_t = 450$ MPa, three quarters of $S_p$.
3. $T = K F_i d = 0.20(70\,650\ \text{N})(0.016\ \text{m}) = 226\ \text{N m}$.
4. The part of the torque that stretches the bolt is the lead term,
   $F_i p/(2\pi) = (70\,650)(0.002)/(2\pi) = 22.5$ N m, 10 percent of the
   226 N m. Friction in the threads and under the nut takes the other
   90 percent, which is why a change in lubrication changes the preload so
   much.
5. **Result: specify 226 N m for a preload of 70.7 kN**, with the thread
   condition (zinc plated, as received) stated beside it.

## Check yourself

**1.** A car's scissor jack and a bench vise use single-start screws, while
the printer of Example 1 uses a four-start one. Why?

??? note "Answer"
    The jack and the vise must hold their load when the handle is let go, so
    they need $\pi f d_m > l$: a small lead and a self-locking screw, at the
    cost of efficiency below 50 percent and many turns. The printer wants
    speed and efficiency and has a motor to hold position, so it accepts a
    screw that back-drives.

**2.** The cover of Example 2 is made a permanent joint. What preload and
torque would you specify?

??? note "Answer"
    $F_i = 0.90 F_p = 0.90(94.2) = 84.8$ kN and
    $T = 0.20(84\,780)(0.016) = 271$ N m.

**3.** Why is the preload for a reused joint set at 75 percent of the proof
load and not closer to 100 percent?

??? note "Answer"
    Because the torque wrench sets the torque, not the preload. With $K$
    scattering from bolt to bolt, a target near the proof load would yield
    some bolts, which then stretch permanently and lose preload when the
    joint is reassembled. 75 percent leaves room for the scatter.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Lead angle | $\tan\lambda = \dfrac{l}{\pi d_m}$ | the slope of the unwrapped thread | $l$ is the lead, not the pitch, for a multi-start thread |
| Raising torque | $T_R = \dfrac{Fd_m}{2}\dfrac{l + \pi f d_m}{\pi d_m - fl}$ | motor or handle torque to move a load against $F$ | square thread; $f\sec\alpha$ for Acme |
| Lowering torque | $T_L = \dfrac{Fd_m}{2}\dfrac{\pi f d_m - l}{\pi d_m + fl}$ | torque to move the load with $F$; negative means it back-drives | square thread |
| Collar torque | $T_c = \dfrac{F f_c d_c}{2}$ | friction at a thrust collar | add to $T_R$ or $T_L$ |
| Self-locking | $\pi f d_m > l$ | does the screw hold its load when let go | static load, no vibration |
| Bolt torque | $T = K F_i d$ | wrench setting for a preload | $K$ for the actual thread condition |
| Proof load | $F_p = A_t S_p$ | the largest tension with no permanent set | $A_t$ from Table 8-1, $S_p$ from Table 8-11 |
| Preload target | $F_i = 0.75 F_p$ (reused), $0.90 F_p$ (permanent) | choosing the preload | Shigley's recommendation, [§8-9, p. 464][S8-9] |

Symbols: $d$ major diameter, $p$ pitch, $l$ lead, $d_m$ mean diameter,
$\lambda$ lead angle, $F$ axial load, $f$ and $f_c$ thread and collar
friction coefficients, $d_c$ collar diameter, $K$ torque coefficient, $F_i$
preload, $A_t$ tensile-stress area, $S_p$ proof strength, $F_p$ proof load.

<!-- shigley-links -->
[S8-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4
[S8-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/302[data-uuid-17535baa46cb4f91acd7a52c3e5defd1]!/4
[S8-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4
[S8-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4
[S8-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4
