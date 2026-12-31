# HW1 Problem 5 on the board: the diving board's shear and moment diagrams

Instructor copy for the board. Unpublished on purpose: it gives away Problem 5 of Homework 1, which is due Friday, September 11 at 5 pm, and the guide it comes from releases Monday, September 14 at 8 am.

**Board plan, about 15 minutes.** Sign convention and the two rules, beam and free-body diagram, reactions, walk V left to right, walk M as the area under V, cut once and check both pieces, the five checks from the Lecture 3 recording, the top-fiber question.

## The problem

Pin at A (x = 0), roller at B (x = 1.2 m), free tip C (x = 3.0 m). A 700 N swimmer stands at C. The board's own weight is neglected.

<img src="" alt="Diving board: pin at A, roller at B 1.2 m from A, free tip C 1.8 m past B, 700 N down at C" style="max-width:100%;height:auto;">

Find V(x) and M(x), the largest shear and moment magnitudes and where they occur, and whether the top surface between A and B is in tension or compression.

## Sign convention first, and the two rules

Shigley section 3-2, Figure 3-3, the same as Hibbeler and as slide 5 of the recording. Cut the beam and look at a thin slice at the cut.

<img src="" alt="Left: a slice with positive V, up on the left face and down on the right face, and positive M, sagging. Right: the slice the board has between A and B, with V reversed and M hogging" style="max-width:100%;height:auto;">

- **Positive V** acts up on the left face of the slice and down on the right face, so it turns the slice clockwise.
- **Positive M** sags the slice: concave up, bottom fibers stretched. Negative M hogs: concave down, top fibers stretched.

Those two definitions give two rules you can apply from either side of a cut, with up counted positive and d the distance from each force to the cut:

<p style="margin-left:1em">\(\displaystyle V(x) = \sum F_{\text{up}} \text{ (forces left of the cut)} = -\sum F_{\text{up}} \text{ (forces right of the cut)}\)</p>

<p style="margin-left:1em">\(\displaystyle M(x) = \sum F_{\text{up}}\, d \text{ (forces left of the cut)} = \sum F_{\text{up}}\, d \text{ (forces right of the cut)}\)</p>

V flips sign between the two sides; M does not. Walking left to right, V jumps by each force in the force's direction, and M is the running area under V.

## The question from class: shouldn't V start positive?

It would, if A pushed up. When the load sits between two supports, both reactions push up and V starts at +A_y. Here the swimmer stands past the roller, so the board wants to tip about B, and the only thing stopping it is the pin at A pulling **down**. Three ways to see that the first value is negative:

1. **Moments about B.** The swimmer's 700 N at 1.8 m past B is 1260 N·m of tipping. A is 1.2 m on the other side, so A has to supply 1260 / 1.2 = 1050 N, pulling down. Just right of A the only force to the left of the cut is 1050 N down, so V = −1050 N.
2. **Walk in from the free end instead.** Between B and C the only force to the right of a cut is the 700 N down, so V = −(−700) = +700 N there. Going left through B, V drops by the 1750 N reaction: 700 − 1750 = −1050 N. Both ends give the same sign.
3. **Closure fails the other way.** Start at +1050 and the jumps force V to 1050 + 1750 = 2800 N at B and 2800 − 700 = 2100 N at C, not zero. A diagram that does not close has a wrong sign or a wrong reaction in it.

Hold a ruler on a pencil with the long end hanging off, press the long end down, and feel what your other finger has to do at the short end: hold it down. That finger is A.

## Step 1: reactions, every term written out (this is Problem 2)

Assume both reactions point up. Moments about A, counterclockwise positive, so the pin drops out:

<p style="margin-left:1em">\(\displaystyle \sum M_A = 0: \quad B_y (1.2\ \text{m}) - (700\ \text{N})(3.0\ \text{m}) = 0\)</p>

<p style="margin-left:1em">\(\displaystyle (700)(3.0) = 2100\ \text{N}\cdot\text{m}, \qquad B_y = \frac{2100}{1.2} = 1750\ \text{N up}\)</p>

Vertical forces, up positive:

<p style="margin-left:1em">\(\displaystyle \sum F_y = 0: \quad A_y + B_y - 700 = 0\)</p>

<p style="margin-left:1em">\(\displaystyle A_y = 700 - 1750 = -1050\ \text{N}, \text{ so } 1050\ \text{N down}\)</p>

Check with moments about B instead, counterclockwise positive. An upward A_y at 1.2 m to the left of B turns the board clockwise; the swimmer at 1.8 m to the right also turns it clockwise:

<p style="margin-left:1em">\(\displaystyle \sum M_B = 0: \quad -A_y (1.2) - (700)(1.8) = 0 \quad\Rightarrow\quad A_y = -\frac{1260}{1.2} = -1050\ \text{N}\)</p>

Same answer from an independent equation, so the reactions are right. Redraw the free body with the true directions: 1050 N down at A, 1750 N up at B, 700 N down at C. Check: 1750 = 1050 + 700.

## Step 2: shear V, walked left to right with every jump written out

No distributed load, so V is flat between forces. At each force, V jumps by that force, up counted positive.

<p style="margin-left:1em">\(\displaystyle V(0^-) = 0\)</p>

<p style="margin-left:1em">\(\displaystyle V(0^+) = 0 + (-1050) = -1050\ \text{N} \quad \text{(A pulls down)}\)</p>

<p style="margin-left:1em">\(\displaystyle V = -1050\ \text{N} \text{ for } 0 &lt; x &lt; 1.2\ \text{m} \quad \text{(no forces in between)}\)</p>

<p style="margin-left:1em">\(\displaystyle V(1.2^+) = -1050 + 1750 = +700\ \text{N} \quad \text{(B pushes up)}\)</p>

<p style="margin-left:1em">\(\displaystyle V = +700\ \text{N} \text{ for } 1.2 &lt; x &lt; 3.0\ \text{m}\)</p>

<p style="margin-left:1em">\(\displaystyle V(3.0^+) = 700 - 700 = 0 \quad \text{(closes at the free tip)}\)</p>

Cross-check from the right side with the second form of the rule:

<p style="margin-left:1em">\(\displaystyle 1.2 &lt; x &lt; 3.0: \quad V = -(-700) = +700\ \text{N}\)</p>

<p style="margin-left:1em">\(\displaystyle 0 &lt; x &lt; 1.2: \quad V = -(1750 - 700) = -1050\ \text{N}\)</p>

| Where | V |
|---|---|
| A to B | −1050 N, flat |
| B to C | +700 N, flat |
| Past C | 0, closed |

Largest shear magnitude: **1050 N**, everywhere between A and B. Not 1750 N: that is the size of the jump at B, not the value on either side of it.

## Step 3: moment M, walked as the area under V, with the rectangles written out

M = 0 at A (pin at the very end, nothing to the left of it) and at C (free tip). Between them dM/dx = V, so each flat stretch of V adds a rectangle of area to M and M is a straight line with slope V.

A to B, a rectangle of height −1050 N and width 1.2 m:

<p style="margin-left:1em">\(\displaystyle M(1.2) = M(0) + (-1050\ \text{N})(1.2\ \text{m}) = 0 - 1260 = -1260\ \text{N}\cdot\text{m}\)</p>

B to C, a rectangle of height +700 N and width 1.8 m:

<p style="margin-left:1em">\(\displaystyle M(3.0) = M(1.2) + (+700\ \text{N})(1.8\ \text{m}) = -1260 + 1260 = 0\)</p>

The same two segments as functions of x, from the left-side rule M = ΣF_up d:

<p style="margin-left:1em">\(\displaystyle 0 \le x \le 1.2: \quad M(x) = (-1050)(x) = -1050\,x\)</p>

<p style="margin-left:1em">\(\displaystyle 1.2 \le x \le 3.0: \quad M(x) = -1050\,x + 1750\,(x - 1.2) = 700\,x - 2100\)</p>

Spot values: M(0.6) = −630 N·m; M(1.2) = −1260 from either expression; M(3.0) = 2100 − 2100 = 0.

From the right side, for a cut between B and C only the swimmer is to the right, 3.0 − x away and pushing down:

<p style="margin-left:1em">\(\displaystyle M(x) = (-700)(3.0 - x), \qquad M(1.2) = (-700)(1.8) = -1260\ \text{N}\cdot\text{m}\)</p>

| Point | M |
|---|---|
| A | 0 |
| B | −1260 N·m |
| C | 0 |

Two straight segments, both below the axis. Largest moment magnitude: **1260 N·m at B**, over the fulcrum.

## Cut once and check both pieces

Cut at x = 0.6 m, halfway from A to B, and draw each piece with the true directions.

<img src="" alt="The whole board with a cut at 0.6 m, then the left piece with 1050 N down at A, 1050 N up on the cut face and 630 N·m clockwise, then the right piece with 1050 N down on its cut face, 630 N·m counterclockwise, 1750 N up at B and 700 N down at C" style="max-width:100%;height:auto;">

Left piece, A to the cut. Forces: 1050 N down at A, so the cut face must push **up** 1050 N. On a right-hand face positive V points down, so this is V = −1050 N. Moments about the cut: the 1050 N at A, 0.6 m to the left, pulling down, turns the piece counterclockwise by 1050 × 0.6 = 630 N·m, so the face must supply 630 N·m clockwise. On a right-hand face positive M is counterclockwise, so this is M = −630 N·m, which matches −1050 × 0.6.

Right piece, the cut to C. The face carries the equal and opposite pair: 1050 N down and 630 N·m counterclockwise. Forces: −1050 + 1750 − 700 = 0. Moments about the cut, counterclockwise positive: 1750 × 0.6 − 700 × 2.4 = 1050 − 1680 = −630, so the face must supply +630 counterclockwise. On a left-hand face positive M is clockwise, so this is again M = −630 N·m, and the face force, down on a left-hand face, is again V = −1050 N. Both pieces agree, which is the fifth check below.

## Answers

- Max |V| = 1050 N, on the whole span A to B.
- Max |M| = 1260 N·m, at B.
- Part (c): M is negative from A to B, so the board hogs there (arches up) and the **top surface is in tension**. That is why a diving board needs strength on top near the fulcrum, not just underneath.

## The five checks (slide 12 of the recording)

1. **Closure.** V and M both return to zero at C. A miss here means a wrong reaction, so fix that first.
2. **Extremes.** V never crosses zero inside a segment, so M cannot peak mid-span; it peaks at a support, B.
3. **Jumps.** 1050 at A, 1750 at B, 700 at C, each matching a force on the free body.
4. **Curvature.** No distributed load, so V is flat and M is straight.
5. **Two faces of a cut.** The cut at 0.6 m above: V = −1050 N and M = −630 N·m from either piece.

## Three errors the self-grading key flags

- Starting V at +1050 N, missing that the reaction at A acts downward.
- An M diagram that does not come back to zero at C, usually an arm or area slip.
- Reporting 1750 N as the maximum shear.

## Tie to the recording and to Monday

Same shape as the overhanging beam in the recording: negative moment over the roller, top fibers in tension there, and the governing moment at the support rather than between the supports. Lecture 5 on Monday, September 14 turns the 1260 N·m into a bending stress.

## Target picture

<img src="" alt="Loading, shear, and moment diagrams for the diving board: 1050 N down at A, 1750 N up at B, 700 N down at C; V at −1050 N from A to B and +700 N from B to C; M falling to −1260 N·m at B and returning to zero at C" style="max-width:100%;height:auto;">

## If you would rather keep the homework numbers back

Swap the swimmer for 900 N and everything else stays the same:

| Quantity | Value |
|---|---|
| B_y | 900 (3.0) / 1.2 = 2250 N up |
| A_y | 900 − 2250 = −1350 N, so 1350 N down |
| V, A to B | −1350 N |
| V, B to C | +900 N |
| M at B | −1350 (1.2) = −1620 N·m |
| M at C | −1620 + 900 (1.8) = 0 |
