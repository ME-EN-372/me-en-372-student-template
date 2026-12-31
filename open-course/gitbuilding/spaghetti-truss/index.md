[spaghetti]:Parts.yaml#Spaghetti
[hot glue gun]:Parts.yaml#HotGlueGun

# Spaghetti Truss Buckling Competition

**Course:** ME EN 372, Machine Design  
**Activity:** 6.2 · Builds: buckling prediction · Shigley [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4)  
**Duration:** 45 min (design → build → predict → test → analyze)  
**Group size:** teams of 3-4

## Background

A truss turns one applied load into a mix of **tension** and **compression**
members. And the two fail completely differently. A spaghetti strand in
tension is surprisingly strong; the same strand in compression **buckles** at
a load you can barely feel, because its critical load is set by stiffness and
slenderness, not strength:

> **Euler's formula:**  *P*<sub>cr</sub> = π² *E I* / (*K L*)²  
> where:
> - *P*<sub>cr</sub> = critical buckling load of the member (lb)
> - *E* = Young's modulus (≈ 0.5 × 10⁶ psi for dry pasta)
> - *I* = second moment of area; for a round strand of diameter *d*,
>   *I* = π *d*⁴ / 64 ≈ 1.2 × 10⁻⁶ in⁴ at *d* ≈ 0.07 in
> - *K* ≈ 1.0 (glued pasta joints behave close to pins)
> - *L* = member length between joints (in)

That mismatch is why nearly every truss in this competition dies the same
way: **a long compression member bows sideways and snaps.** Drake (2011)
showed that spaghetti trusses make this failure mode vivid and push students
to think about member selection and layout to prevent buckling, which is
exactly the game here. Teams build a truss from [spaghetti]{Qty: 1, Cat: part}
and a [hot glue gun]{Qty: 1, Cat: tool}, **predict which member buckles
first** with a hand calculation, then load to failure and compete on
**load-to-weight ratio**.

- The Efficient Engineer, *"Understanding Column Buckling"*
- Practical Engineering, *"Why Do Columns Buckle?"*

Sibling buckling tutorials: the whole-class
<a href="/pvc-pipe-buckling/">PVC Pipe Buckling demo</a>
and the quantitative
<a href="/ruler-buckling/">Ruler Column Buckling lab</a>
(all four Euler end conditions).


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/wRYKWWHoW0U" title="Making and Testing a Spaghetti Bridge!" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Making and Testing a Spaghetti Bridge!](https://www.youtube.com/watch?v=wRYKWWHoW0U). StructurePlanet.* Watch where the failures happen: almost every spaghetti structure dies by a compression member buckling, not by a tension member breaking. Design yours knowing that.

### More on this

- [CIVL 260 Bridge Failures 2009](https://www.youtube.com/watch?v=EYGm4vKOvRE). Spiragon: a compilation of failure modes in one minute of watching.
- [Understanding Buckling](https://www.youtube.com/watch?v=21G7LA2DcGQ). The Efficient Engineer: the theory behind why your compression members go first.


## What you will build / measure

Each team designs and builds a spaghetti truss that spans a **12-inch gap**
between two desks and carries a centrally loaded platform. Before testing,
the team commits in writing to (a) which member buckles first and (b) the
predicted collapse load from Euler's formula. Then the truss is loaded in
~100 g increments to failure while the class watches for the tell-tale
sideways bow.

**Learning goal:** identify the compression members in a
structure, compute Euler buckling loads for them, and use
*P*<sub>cr</sub> ∝ 1/*L*² thinking (short members, bundled members,
triangulation) to design against buckling.

**Score = peak supported load ÷ truss weight** (both in grams). A typical
first-try truss weighs ~30-60 g and carries 1-3 kg; ratios above 50 win
bragging rights.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 5 of the [everyday-examples guide](../everyday-examples/#5-buckling-of-slender-compression-members) collects the ones you already own: buckling of slender compression members. Photograph what you find and bring it to class.

The same physics turns up in more than one of the course's case studies: **the Quebec Bridge**, a compression chord that failed under a dead load nobody rechecked; **transmission towers**, a dataset of built-up members failing below their calculated capacity. When we get to them, you will have already held the mechanism in your hands.


## Steps in this guide

1. [.](01-design.md){step}
2. [.](02-build.md){step}
3. [.](03-predict-failure.md){step}
4. [.](04-load-test.md){step}
5. [.](05-analysis.md){step}
