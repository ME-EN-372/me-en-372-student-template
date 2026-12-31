[gear set]:Parts.yaml#GearIdSet
[worksheet]:Parts.yaml#Worksheet

# Station 1: Gear types and what each trades for what (8 min)

The tray holds four unlabeled specimens from the
[gear set]{Qty: 1, Cat: part}. Identify each and. The actual point, 
articulate its trade.

1. Handle each gear. Sort by two questions: **are the teeth straight or
   angled across the face?** and **are the shafts parallel, intersecting,
   or crossed?**
   - *Spur:* straight teeth, parallel shafts. Teeth engage all-at-once
     (that's the noise); no axial thrust.
   - *Helical:* teeth angled at the helix angle ψ, parallel (or crossed)
     shafts. Engagement is gradual, quiet, higher load capacity. But the
     angled tooth force has an axial component: **thrust** the bearings
     must react (Shigley [§13-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/476[data-uuid-effbcb07b8a64984919c8cceccd375b9]!/4)).
   - *Bevel:* teeth on a cone, **intersecting** shafts (usually 90°), 
     the right-angle drive.
   - *Worm + wheel:* a screw driving a gear, crossed shafts; huge ratio in
     one stage (ratio = wheel teeth / worm threads) via sliding contact, 
     which costs efficiency, as Station 3 will measure.
2. Mesh the pairs that mesh. Feel the spur pair click tooth-by-tooth
   versus the helical pair's smooth handoff. Try to **back-drive** the
   worm by turning the wheel. Note what happens for Station 3.
3. Fill in the trade-off table on the [worksheet]{Qty: 1, Cat: tool}, 
   one honest "gives up" per type:

| Type | Shafts | Buys you | Gives up |
|---|---|---|---|
| Spur | parallel | simple, cheap, no thrust | noise; all-at-once engagement |
| Helical | | | |
| Bevel | | | |
| Worm | | | |

> **What this shows:** gear selection is the same shaped decision as
> bearing selection, type first, size second. Every entry in the "gives
> up" column is a load path or a loss: the helix angle that quiets a gear
> is exactly what generates thrust (*W*<sup>a</sup> = *W*<sup>t</sup> tan ψ),
> and the sliding that lets a worm do 40:1 in one stage is exactly where
> Station 3's missing 40-70 % of power will go.
