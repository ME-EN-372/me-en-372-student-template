# Lab 9 key

For [Lab 9](lab-9.md). Every team analyzes its own component, so there is no
common answer. This key gives what full marks need, the acceptable answers to
the two decisions, a complete example scope with its numbers, common errors,
and the running order. Every number below is recomputed, and checked a second
way, by [check_project.py](../../project/check_project.py).

## What full marks need

| Row | Full marks | Half | Nothing |
|---|---|---|---|
| Individual (3) | A free-body diagram of the component alone, a load magnitude with its physical reasoning, and a hypothesis naming a criterion and a feature, committed before the huddle | The load has no reasoning ("assume 100 N") | Committed after the huddle, or no free-body diagram |
| Worksheet (2) | Every row filled; dimensions with units on a sketch; assumed inputs marked; a first factor of safety with the strength's source | Dimensions without a sketch, or an unsourced strength | No worksheet |
| Critique given (2) | Two or more named findings on loads, supports, idealization or strength sources | "Looks good" findings | None |
| Posted (2) | Committed before the team left, all five criteria answered | One criterion unanswered | Not committed |
| Exit question (1) | The reasoning behind the load and the assumption most likely wrong | | Not answered |

The individual row is graded from the commit time and the content; the
worksheet's quality is graded again in P3, so grade it for completeness here.

## The decisions: acceptable answers

**The load.** Acceptable: a measurement of the product; a nameplate with the
conversion shown (a 120 W motor at 1500 rev/min gives $T = H/\omega = 0.764$ N m at
rated speed, and a stall torque needs its own source or an assumed range); a
weighed product with a stated multiplier, written as a product, not a sum (a
4.2 kg mixer lifted by its handle is $4.2 \times 9.81 = 41.2$ N, and with an
assumed dynamic factor of 2 the design load is $82.4$ N); a stated classroom
value, cited as one. Not acceptable: a bare number, or a load whose strength
counterpart has no source either.

**The supports.** Acceptable: simple supports at plain bearings and bushings; a
fixed support where the part is clamped or pressed along a length, with a
sentence on how stiff the holder is; any support the team showed on the part
and can defend. A "fixed" support on a screw boss in a plastic housing, with no
sentence on its flexibility, earns half on the worksheet row.

**On the factor of safety.** A value well below 1 is not automatically wrong: it
is the right answer for a misuse or stall case the product does not survive.
Ask which load case it is and whether the part survives it in service; if the
answer is "normal use, and it survives", suspect a unit slip, which shows as a
factor of $10^3$ (N against kN, mm against m) or $10^6$ (MPa against Pa). A value
above about 20 usually means the load case is not the governing one. Never
coach a team to change a load until the factor of safety looks comfortable.

**Plastic parts.** A yield criterion written for metals, applied to a molded
plastic, is a screening estimate; the team says so in a sentence and states the
duty cycle, because a part under sustained load needs a creep argument rather
than a yield check.

## An example scope that passes

The crank shaft of a hand-crank pencil sharpener: a 6.0 mm steel shaft in two
bushings 30 mm apart, turned by a knob on a 45 mm crank arm. The knob's force
line is 20 mm outboard of the near bushing, and a retaining-ring groove with a
5.4 mm root diameter sits 4 mm outboard of the near bushing. The torque leaves
through the cutter's gear at the far end.

| Field | Entry |
|---|---|
| Component, and any dissent | Crank shaft. One member preferred the plastic cutter gear; recorded, because its plastic and its tooth contact are outside the course |
| Material, and the evidence | Low-carbon steel: magnetic, zinc plated. $S_y = 250$ MPa assumed, range 170 to 400 MPa, until a hardness test identifies it |
| Idealized geometry | A round shaft on two simple supports with an overhanging load and a torque |
| Load case | $F = 60$ N at the knob, perpendicular to the arm: the largest of three luggage-scale pulls (52, 57, 60 N) with the cutter jammed on a colored pencil. Measured |
| Supports | Two brass bushings: simple supports, because a short sleeve carries force but almost no moment |
| Critical dimensions | Shaft 6.0 mm, groove root 5.4 mm, crank radius 45 mm, knob offset 20 mm, groove offset 4 mm, bushing spacing 30 mm; all measured with calipers |
| Critical section | The groove root: a smaller moment than at the bushing, but a smaller diameter, which governs |
| Hypothesis | Static yielding by distortion energy for the jam case; fatigue at the groove second, one load cycle per use, checked in P3 |
| First stress and factor of safety | $\sigma' = 164$ MPa at the groove root; $n = 1.5$ with the assumed $S_y$ |

The numbers behind the last row:

1. Torque: $T = FR = (60\ \text{N})(45\ \text{mm}) = 2700\ \text{N mm}$.
2. Reactions, from moments about each bushing: $R_{\text{near}} = F(a + l)/l = 60(50)/30 = 100$ N and $R_{\text{far}} = Fa/l = 60(20)/30 = 40$ N, where $a$ is the knob offset and $l$ the bushing spacing. They differ by $F$, as they must.
3. Bending moment at the near bushing: $M = Fa = 1200$ N mm. At the groove, 4 mm outboard: $M = 60(20 - 4) = 960$ N mm; from the other side of the cut, $40(34) - 100(4) = 960$ N mm.
4. At the groove root, $d_r = 5.4$ mm: $\sigma = 32M/(\pi d_r^3) = 62.1$ MPa and $\tau = 16T/(\pi d_r^3) = 87.3$ MPa.
5. Von Mises stress, $\sigma' = \sqrt{\sigma^2 + 3\tau^2} = 164$ MPa. At the bushing face, with $d = 6.0$ mm and the larger moment, the same formula gives $124$ MPa, so the groove governs.
6. $n = S_y/\sigma' = 250/164 = 1.5$; over the assumed range of $S_y$, from 1.0 to 2.4. No stress-concentration factor is applied in this static check of a ductile steel (Shigley [§5-2, p. 257][S5-2]); the groove's factor from [Table A-15, p. 1060][TA-15] enters the fatigue check in P3.

**Critique block (partner team).**

| Finding | Response |
|---|---|
| Reviewer A: is the crank arm's root more critical than the shaft? | Checked: the $8 \times 3$ mm arm bent in its plane at 40 mm from the knob carries $M = 2400$ N mm over a section modulus of $32\ \text{mm}^3$, so $\sigma = 75.0$ MPa, below the shaft's 164 MPa. The shaft stays critical. Accepted |
| Reviewer B: $S_y$ has no source | Accepted: marked assumed with its range; a hardness test is requested before P3 |
| Reviewer B: a jam is not the worst case; a user can lean on the knob | Rebutted in part: leaning loads the knob along the shaft, not around it; noted as a second load case for P3 |

**Exit question, a full-marks answer.** "Our load is the largest of three
luggage-scale pulls on the knob with the cutter jammed, 60 N. The assumption
most likely wrong is that a jam on a colored pencil is the worst case: a harder
pencil or a younger user's jerk on the knob could load it more." Two common
weak answers: a number with no source, and an assumption that is not in the
reasoning ("the material might be different").

## Common errors

- **"Assume 100 N".** No source, so the worksheet fails the first criterion.
- **The critical section at the largest moment only,** missing a groove, hole or
  shoulder nearby.
- **A dynamic factor added to a force** ("41 N + 2") instead of multiplying it.
- **A strength with no source,** which makes the factor of safety look as
  trustworthy as a real one.
- **The whole product as the component.** One component, one load case.

## Running the session

| Time | Phase | If running late |
|---|---|---|
| 0 to 8 min | Individual estimates, committed | Never cut |
| 8 to 20 min | Huddle, load case, measurements | Measurements can finish during the hand calculation |
| 20 to 30 min | Supports, critical section, first stress and factor of safety | Accept a stress without a factor of safety, but the load's source must be written |
| 30 to 40 min | Critique: four minutes each way, two minutes for written responses | Never cut; post the pairings before minute 25 |
| 40 to 47 min | Five-criteria check and commit | Never cut: no team leaves without a committed scope |
| 47 to 50 min | Exit question, alone | Never cut |

<!-- shigley-links -->
[S5-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/208[data-uuid-fad1c3aa5578477d8370913b02ff3857]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
