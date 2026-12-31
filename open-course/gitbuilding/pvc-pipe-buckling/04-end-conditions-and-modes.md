[PVC pipe]:Parts.yaml#PVCPipe
[luggage scale]:Parts.yaml#LuggageScale
[C-clamp]:Parts.yaml#CClamp
[brace fixture]:Parts.yaml#BraceFixture

# End conditions and the second mode (6 min)

Two quick extensions close the demo: change *K* by changing the fixturing,
then suppress the first mode with a mid-span brace.

## A. Hand-held vs. desk-edge (fixed: free cantilever, 3 min)

1. Take the 48 in [PVC pipe]{Qty: 1, Cat: part} and clamp its **bottom
   6 in** flat against the desk edge with two [C-clamp]{Qty: 2, Cat: tool}s,
   pipe sticking out horizontally, free length ≈ 42 in. The clamped end is
   now **fixed**; the far end is **free** (*K* = 2).
2. Ask for a prediction first: *"Same pipe. Will the clamped-cantilever
   buckling load be higher or lower than the 67 lb we just measured?"*
   (Most students guess higher, clamping "feels" stronger.)
3. Clip the [luggage scale]{Qty: 1, Cat: tool} strap to the eye on the free
   end and pull **axially** (straight back along the pipe, toward the wall).
   The pipe bows in the classic quarter-sine cantilever shape at a
   strikingly low load.
4. Record the peak reading and compare:

| Configuration | *K* | *L* | Euler *P*<sub>cr</sub> | Measured |
|---|---:|---:|---:|---:|
| Hand-steadied vertical (Step 3) | 1.0 | 48 in | ≈ 67 lb | |
| Desk-edge cantilever | 2.0 | 42 in | ≈ 22 lb | |

**What this shows:** with *K* = 2 the effective length is *twice* the real
length, so *P*<sub>cr</sub> ∝ 1/(*K L*)² falls by roughly 4× at equal *L*.
Clamping one end and freeing the other made the column *weaker*, not
stronger, the free tip is what kills it. This is Shigley Table 4-3 made
tangible.

## B. Mid-span brace and the second mode (3 min)

1. Return the 48 in pipe to the vertical Step 3 configuration.
2. Seat its **mid-height** in the [brace fixture]{Qty: 1, Cat: tool}, which
   is bolted or clamped to a fixed bench. The brace carries no vertical
   load: its whole job is to stop sideways motion at that one point, **in
   both transverse directions**. A strip of tape to a bench leg will not do
   it, because tape only pulls, so it restrains one direction and a round
   pipe simply buckles into the other at its ordinary first-mode load. For
   the same reason, nobody holds the brace: a hand is a compliant brace and
   will not hold the node.
3. Pull down again, past the ≈ 67 lb first-mode load. The pipe **refuses to
   buckle** at loads where it collapsed minutes ago. **Stop at 100 lb**,
   just under the scale's 110 lb rating, whatever happens.
4. **You will not reach the second-mode critical load, and you should not
   try.** It is about 269 lb, more than twice the scale's rating and more
   than a person can pull on a strap. What the demonstration shows is the
   *absence* of buckling at loads that flattened the same pipe minutes ago,
   which is the whole point. The S-curve, two half-waves with a node at the
   brace, is what would appear if a stiffer rig could get there.

| Configuration | Mode | Effective half-wave | Euler *P*<sub>cr</sub> | Observation |
|---|---:|---:|---:|---|
| Unbraced, 48 in | *n* = 1 | 48 in | ≈ 67 lb | single bow |
| Braced at mid-span | *n* = 2 | 24 in | ≈ 269 lb (4×) | not reachable with this rig; no buckling up to the 100 lb stop |

**What this shows:** a brace that carries *no axial load at all* multiplies
the critical load by 4, because it forces the column into its second mode, 
each half-wave acts like a pinned column of length *L*/2, and
*P*<sub>cr</sub> ∝ 1/*L*². This is exactly why real structures use light
lateral bracing (girts, bridging, X-bracing) on compression members: the
cheapest pound of steel in the building is the one that shortens a column's
effective length.

## Wrap-up (1 min)

- Reveal the Euler column of the Step 1 prediction table; have students
  compute their own % error.
- **Exit question:** a shelf support, a connecting rod, and a hydraulic
  cylinder rod, which of today's *K* values does each most resemble?
- For the quantitative follow-on with all four Euler end conditions at desk
  scale, point students to the sibling activity
  <a href="/ruler-buckling/">Ruler Column Buckling</a>.

## Cross-references

- Activity 6.1 in `hands-on-activities.md` (PVC Pipe Buckling with Luggage
  Scale); evidence base: Diller (2016).
- Tier-2 items 12, 13, 18 in `hands-on-activities-bill-of-materials.md`.
- Shigley [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4); end-condition constants in **Table 4-3**
  (10th/11th ed.).
- BYU Prototyping Lab enhancement: 3D-print end fixtures (fixed / pinned /
  free) and laser-cut a base plate for repeatable *K*-factor runs.
