# Stage B, part 2: take the principle somewhere real (43-46 min in lab, finish after)


## Before you choose a route

Two orientation videos, one per route. Each opens with what the keyseat model has to give you, the four checks that say it is right, and the traps, then turns to the route: a stress raiser you own, or the Comet window corner. They are the map, not the walkthrough.

### Your own everyday example

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/2GMW66gFWfc" title="ME EN 372 Lab 8 (Stage B) - A Keyseat Kt, and the Rung That Says You Are Converged" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 8 (Stage B) - A Keyseat Kt, and the Rung That Says You Are Converged](https://www.youtube.com/watch?v=2GMW66gFWfc). BYU Machine Design.* The measured ladder: Kts = 2.3078 on a 3 mm global mesh, 2.4789 at 0.30 mm, 2.4913 at 0.20 mm, against Shigley's chart 3.0. Plus the four checks the reference run prints, including a far field that reproduces the hand formula to 0.05 %.

### Case study: the Comet window corner

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/VpZZsnWnDv4" title="ME EN 372 Lab 8 (Stage B) - The Comet Window Corner, and What a Static Test Missed" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 8 (Stage B) - The Comet Window Corner, and What a Static Test Missed](https://www.youtube.com/watch?v=VpZZsnWnDv4). BYU Machine Design.* The same problem at a smaller radius, where the ladder keeps climbing long after a keyseat has settled - and the question the case turns on: the airframe passed its static test, so what did that test not measure?


10. Choose **one** of the two tasks below, set it up before you leave, and finish it in your writeup by Wed Oct 28. Doing the other one too is worth up to 2.5 points of extra credit. Both are graded for accuracy against the rubric in section 8, not for completion.
    - **Case study: the de Havilland Comet, the other half.** Lab 3 asked you what a square window's corner radius does to the peak stress. L21 supplied what was missing then: q, and Kf = 1 + q(Kt − 1). At home, take your Lab 3 square-hole model (or rebuild it: 10 × 10 mm hole, 1 mm corner radii, in the 100 × 40 × 5 mm plate) and carry its Kt through to Kf for an aluminum skin at S_ut = 470 MPa. Report Kt, q, Kf, and the alternating stress a 50 MPa nominal cabin cycle actually applies at that corner. One paragraph: the aircraft was proof-tested to well above its service pressure and still failed in service, so what did the static test not measure? Source material: `outputs/case-studies/sources/01_de-havilland-comet-pressurization-fatigue-failures/`.
    - **Your own everyday example.** Section 4 of the [everyday-examples guide](../everyday-examples/#4-fatigue-failure-and-stress-concentrations) collects the notches around you that see repeated load: a keyway, a first engaged thread, a snap-fit root, a spoke bend. Photograph one, measure or estimate r and d, read Kt from the chart and q from Fig. 6-26/6-27, and report Kf. One paragraph: where would the crack start, and what single geometry change would you make first, and by what factor would it move Kf?
