[shock cord]:Parts.yaml#ShockCord
[protractor]:Parts.yaml#Protractor

# Problem 2: 3D member on a ball-and-socket with two cables (15 min)

This is the problem the kit exists for: 3D support reactions, the topic
students consistently rank hardest, and the one where this kit's evidence
base showed its largest gains.

1. Peg the **ball-and-socket** support to the *floor* panel near the corner
   where the three panels meet. Clip a printed member into the socket so it
   stands like a mast leaning into the room.
2. Guy the mast with **two** [shock cord]{Qty: 2, Cat: part} "cables" from
   the mast's top hole to anchors on the two *different* upright panels, so
   the cords and the mast are clearly non-coplanar. Cinch both with visible
   stretch; set both arrow beads pointing away from the mast (cables pull).
3. Apply a load: one more cord from the top hole pulled down and outward to
   a floor anchor.
4. **Feel the constraint set.** Grip the mast and gently try each motion:
   - Push it sideways in any direction, the socket refuses to translate
     (three reaction components *O*<sub>x</sub>, *O*<sub>y</sub>,
     *O*<sub>z</sub>).
   - Try to *twist* the mast about its own axis, it spins freely. The
     socket offers **no moment reactions**; only the cables stop the mast
     from toppling.
   - Unhook **one** cable (pinch both sides of the hook!): the mast swings
     about the line through the socket and the remaining cable's anchor, 
     you have found the axis about which that missing cable provided the
     moment.
5. **Draw the 3D free-body diagram (FBD)** on the floor panel next to the socket: three unknown
   components at *O*, one tension along each cable's known line of action
   (*T*<sub>1</sub>, *T*<sub>2</sub>), and the known load. Count: 5
   unknowns; 6 equations, but Σ*M* about the mast's own axis is trivially
   satisfied (every force line intersects it), so 5 useful equations.
   Determinate.
6. **Set up (don't fully grind) the solution.** Estimate each cord's
   direction cosines by counting pegboard holes to its anchor
   (Δ*x*, Δ*y*, Δ*z* in grid units; the [protractor]{Qty: 1, Cat: tool}
   checks the panel angles), write the unit vector for one cable, and write
   Σ*M*<sub>O</sub> = Σ(**r** × **F**) = 0 symbolically. Solving one moment
   component for *T*<sub>1</sub>/*T*<sub>2</sub> is enough, the goal is
   the *setup*.

**Record:**

| Item | Cable 1 | Cable 2 |
|---|---|---|
| Anchor offsets Δ*x*, Δ*y*, Δ*z* (holes) | | |
| Unit vector components | | |
| Relative stretch (which is tighter?) | | |
| Which mast motion does it prevent? | | |

**Check:** does the tighter cable match the one your moment equation says
carries more tension?

> **What this shows:** in 3D, choosing reactions is pure constraint
> accounting, a ball-and-socket blocks three translations (three force
> unknowns, zero moment unknowns), and cables add one unknown each along a
> *known* line. The equilibrium toolkit is the same Σ**F** = 0,
> Σ**M** = 0 of Shigley [§3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4) to [§3-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/126[data-uuid-1b9466531f3646d89742f4a50316f953]!/4/2[data-uuid-aaaf99774ec348cebe9c232c35bf173c]), just with **r** × **F** cross
> products, and the kit's swinging-mast failure in step 4 is what a lost
> equation physically looks like.
