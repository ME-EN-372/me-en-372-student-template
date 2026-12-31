# Stage B, part 2: take the principle somewhere real (43-46 min in lab, finish after)


## Before you choose a route

Two orientation videos, one per route. Each opens with the two eigenvalue cases against Euler, the ratio that checks them, and the bowed column, then turns to the route. They are the map, not the walkthrough.

### Your own everyday example

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/qpRuRhrfnFc" title="ME EN 372 Lab 13 (Stage B) - Buckling to Four Figures, and the Ratio That Checks It" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 13 (Stage B) - Buckling to Four Figures, and the Ratio That Checks It](https://www.youtube.com/watch?v=qpRuRhrfnFc). BYU Machine Design.* Pinned-pinned 2007.607 N and fixed-free 502.244 N against Euler's 2009.21 and 502.30, a ratio of 3.997 against an exact 4 - and that ratio, not either value alone, is what tells you the two models are right.

### Case study: three sections, one weight of steel

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/XpFoeIDM-jY" title="ME EN 372 Lab 13 (Stage B) - Three Sections, One Weight of Steel" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 13 (Stage B) - Three Sections, One Weight of Steel](https://www.youtube.com/watch?v=XpFoeIDM-jY). BYU Machine Design.* The same two cases, then the comparison a designer actually faces: solid square, tube and I-section at one weight of steel (the I-section is flanges 112.5 x 10 and a 130 x 5 web, stated so you can check the 4.23x and 0.84x ratios yourself). Unbraced, a column picks its weak axis - which is what three critical loads do not prove about a member that still has to be braced.


11. Choose **one** of the two tasks below, set it up before you leave, and finish it in your writeup by Tue Dec 8. Doing the other one too is worth up to 2.5 points of extra credit. Both are graded for accuracy against the rubric in section 8, not for completion.
    - **Case study: the Hartford Civic Center roof, 1978.** The space-frame roof came down under snow, hours after a sold-out event had emptied it, and the compression members had been built as cruciform sections made of four angles. At home, take three sections of **equal cross-sectional area**: a cruciform of four angles, an I-section, and a square tube. Compute I, the radius of gyration r, the slenderness KL/r at a 6 m length, and the Euler load of each, as ratios to the cruciform. One paragraph: for the same weight of steel, how much more load does the tube carry, and what does that say about choosing a section by area? Source material: `outputs/case-studies/sources/10_hartford-civic-center-roof-1978-space-frame-buckling/`. Report the section properties you used and where they came from; do not attempt Hartford's own members, whose original geometry is not established.
    - **Your own everyday example.** Section 5 of the [everyday-examples guide](../everyday-examples/#5-buckling-of-slender-compression-members) collects the slender compression members around you: a tent pole, a folding-chair leg, a bike spoke, a shelf standard, a soda can wall. Pick one, measure its length and section, estimate E, and compute P_cr for the end conditions it actually has. One paragraph: how does that compare with the load it really carries, what is the safety factor, and is the end condition you assumed the one the part actually gets?
