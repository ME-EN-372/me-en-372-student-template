[shock cord]:Parts.yaml#ShockCord

# Problem 3: Two-force and three-force members (10 min)

A fast pattern-recognition round. These two shortcuts kill more algebra than
any other statics idea, and the kit makes both of them visible.

1. **Build a two-force member.** On the wall panel, clip a straight printed
   member between two pins (pin at each end, no other load). Load the
   *structure around it* however you like with [shock cord]{Qty: 1, Cat: part}
   segments hooked to the pins' base plates, never to the member itself.
2. **Observe:** unpin one end slightly and feel the direction the member
   pushes or pulls, always **along the line joining its two pins**,
   whatever the surrounding loading. Rotate the member's orientation and
   repeat: same result.
   *Rule:* a member loaded only through two points carries pure axial force
   (tension or compression) along the line between them. Truss analysis is
   this rule applied everywhere.
3. **Break the rule on purpose:** hook a cord to the member's *mid-span*
   hole and load it. Feel the ends now, they resist rotation-plane shear
   too; the direction-of-force trick is gone. Three loading points →
   three-force member.
4. **Build a three-force member.** Pin a member at one end (bracket), hang
   a load cord from its far end, and support it with one angled cord from
   mid-span to an upper anchor, three forces total.
5. **Observe concurrency:** trace each force's line of action on the panel
   with dry-erase marker: the load line (vertical), the cord line (along
   the cord), and extend both to their intersection. For moments to balance,
   the pin's reaction must pass through that same point, draw it. Now
   *measure* the member's felt push direction at the pin and confirm it
   points along your drawn line.
   *Rule:* three non-parallel forces on a body in equilibrium are
   **concurrent**: which hands you the pin-reaction *direction* for free.

**Record:**

| Configuration | Where were forces applied? | Force direction at the ends | Shortcut that applies |
|---|---|---|---|
| Member, pin, pin, no mid load | | | |
| Same member + mid-span load | | | |
| Pinned member + tip load + one guy cord | | | |

**Spot-quiz each other (30 s each):** point at any member in the room's
kits, teammate must call "two-force" or "three-force" and, if two-force,
whether it's in tension or compression. Settle disputes by unhooking a pin
and feeling.

> **What this shows:** two-force and three-force recognition are *geometric*
> consequences of Σ*M* = 0, for two forces, equilibrium forces them
> collinear; for three, concurrent. Spotting these members before writing
> equations (Shigley [§3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4) to [§3-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/126[data-uuid-1b9466531f3646d89742f4a50316f953]!/4/2[data-uuid-aaaf99774ec348cebe9c232c35bf173c])) is how experienced engineers dismantle a
> mechanism free-body diagram (FBD) in seconds, and it is why the pin reaction's direction on a
> lever or link is often known before any algebra starts.
