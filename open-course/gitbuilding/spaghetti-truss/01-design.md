[spaghetti]:Parts.yaml#Spaghetti
[12-inch ruler]:Parts.yaml#Ruler12in

# Design the truss (10 min)

Sketch before you glue. Ten minutes of layout thinking is worth more than
any amount of extra pasta.

## Design constraints (same for every team)

| Constraint | Value |
|---|---|
| Clear span | **12 in** between desk edges (truss rests ≥ 1 in on each desk) |
| Loading | central platform on the top of the truss |
| Materials | [spaghetti]{Qty: 20, Cat: part} strands + glue only |
| Time | build must finish within the 15-min build window |
| Score | peak load ÷ truss weight (g/g), every strand you add must earn its keep |

## Feel the physics first (1 min)

Take one strand of spaghetti and push its ends together between your
fingers. It bows sideways at a force you can barely feel. Now snap it in
half and push again, noticeably harder. Half the length, **four times** the
buckling load. Then pull a strand in tension: it holds far more than it ever
did in compression. That asymmetry *is* the design problem.

## Know your single-strand numbers

Using *E* ≈ 0.5 × 10⁶ psi and *I* ≈ 1.2 × 10⁻⁶ in⁴
(*d* ≈ 0.07 in), Euler's formula *P*<sub>cr</sub> = π² *E I* / *L*² gives,
per strand (pinned ends, *K* = 1):

| Member length *L* | *P*<sub>cr</sub> (single strand) |
|---:|---:|
| 3 in | ≈ 0.65 lb ≈ 290 g |
| 4 in | ≈ 0.36 lb ≈ 165 g |
| 5 in | ≈ 0.23 lb ≈ 105 g |
| 6 in | ≈ 0.16 lb ≈ 73 g |
| 8 in | ≈ 0.09 lb ≈ 41 g |
| 10 in | ≈ 0.06 lb ≈ 26 g |

Tension members, by contrast, hold on the order of **2-4 lb per strand**
before snapping. Buckling governs, always.

## Design rules that fall out of the table

1. **Sketch your truss** (side view) with the [12-inch ruler]{Qty: 1, Cat: tool}
   to scale, and **mark every member T (tension) or C (compression)** under
   the central load. Rule of thumb for a simply supported truss loaded on
   top: **top chords and diagonals near the load are in compression; the
   bottom chord is in tension.** If you cannot classify a member, assume C.
2. **Keep compression members short**, *P*<sub>cr</sub> ∝ 1/*L*². Break a
   long top chord into segments with triangulating web members.
3. **Bundle compression members**, glue 2-3 strands side by side along
   their length. A glued *n*-strand bundle carries at least *n*× the single
   strand load, and more if the glue makes the strands act as one thicker
   cross-section (*I* grows faster than area).
4. **Spend tension members cheaply**, single strands are fine for the
   bottom chord and tension diagonals.
5. **Triangulate everything.** A rectangle folds; a triangle doesn't.
   Un-triangulated joints turn your members into bending members, which
   pasta is terrible at.
6. **Use depth.** A taller truss (2-4 in deep) lowers the chord forces for
   the same applied load, but adds weight. That trade-off is the
   competition.

## Record your design (before any glue)

| Item | Team answer |
|---|---|
| Truss type (Warren / Pratt / Howe / A-frame / other) | |
| Number of members | |
| Longest compression member: length, strand count | |
| Predicted first member to buckle (label it on the sketch) | |

## What this shows

Truss design against buckling is a *layout* problem before it is a strength
problem: since *P*<sub>cr</sub> ∝ *n* / *L*², you win by making compression
members **shorter** and **fatter**, and by putting slender pasta only where
the load is tension. Real steel trusses obey the same logic, compare the
stocky top chords and slender tie rods of any bridge you drive under.
