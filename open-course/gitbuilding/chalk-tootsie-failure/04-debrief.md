# Debrief and exit question (5 min)

Compare your four observation rows against your four predictions. As a class,
assemble the summary table. Fill it from what the room actually observed, not
from the expected column: if a quarter of the class got a ragged or angled
Tootsie Roll break, that goes in the table and gets explained.

| Load | Chalk (brittle), expected | Chalk, class observed | Tootsie Roll (ductile), expected | Tootsie Roll, class observed | Governing quantity |
|---|---|---|---|---|---|
| Torsion | 45° helical fracture | | Flat transverse shear | | $\sigma_1$ (chalk) vs. $\tau_{\max}$ (Tootsie) |
| Bending | Flat transverse fracture, from the tension face | | Plastic bending, necking, stringy tear | | $\sigma_1$ (chalk) vs. yielding and shear flow (Tootsie) |

The one-line takeaway to write in your notes:

> **Brittle materials fail on planes of maximum normal stress; ductile
> materials yield and fail on planes of maximum shear.**

## What this demo does, and does not, tell you

A careful caution before anyone over-claims. The fracture planes you observed
distinguish *principal-normal-stress-driven* failure from *shear-driven*
failure. They do **not** distinguish **von Mises from Tresca**: both are
ductile **yield** criteria predicting the *onset of yielding*, and neither
prescribes the fracture plane you saw. Where they differ is quantitative: in
pure torsion, Tresca predicts yield at a shear stress
$S_{sy} = 0.50\, S_y$, while von Mises (distortion energy) predicts
$S_{sy} = S_y / \sqrt{3} \approx 0.577\, S_y$. That is a 15 % disagreement you
resolve with instrumented tests, not with candy. Treat von Mises vs. Tresca
as a separate, quantitative question.

Two more things this demonstration does not give you.

**It measured no stresses.** Nobody applied a known torque or a known moment,
and the two specimens differ in diameter and in stiffness, so the only thing
the chalk and the candy genuinely shared was the *loading mode*. Every claim
here is about the **orientation** of failure planes. Nothing here supports a
statement about how strong either material is, and the fracture angle you
measured is the only number in the activity.

**The Tootsie Roll is a qualitative stand-in, not a validated surrogate for
ductile metal.** It is a temperature- and strain-rate-sensitive viscoelastic
food, and the Midgee is short and fat enough (length about twice its diameter)
that it is not in uniform torsion at all. If your specimen misbehaved, that is
the reason, and you saw the temperature part yourself if you tried a cold
one.

## Exit question (individual, typed under the session's date heading in [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) and committed before you leave)

> In one sentence each: state what the 45° chalk fracture **tells** you, and
> what it does **NOT** tell you about von Mises vs. Tresca.

## Where you'll use this

- **Failure analysis:** a shaft's fracture surface is a fingerprint. A 45°
  helix says brittle material (or fatigue in torsion, later in Chapter 6); a
  flat shear lip says ductile overload.
- **Choosing a failure theory (Shigley [Ch. 5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/204[data-uuid-7394f3027cab4fec84ec887bfdff6d2e]!/4)):** ductile parts → maximum
  shear (Tresca, [§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4)) or distortion energy (von Mises, [§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4)); brittle
  parts → maximum normal stress and Coulomb-Mohr-type theories ([§5-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/220[data-uuid-9d503cb763314b82989f68b3fc9b0e5c]!/4) to
  [§5-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/224[data-uuid-b23f1b20c2714e8b888c9212265a085b]!/4)). You have just watched the physical reason for that fork in the road.
- **Cleanup:** chalk pieces and Tootsie Rolls in the trash, tested or not,
  including any spares that were handed out; wipe up the chalk dust.
