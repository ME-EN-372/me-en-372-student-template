# Stage B, part 2: take the principle somewhere real (43-46 min in lab, finish after)


## Before you choose a route

Two orientation videos, one per route. Each opens with the load-sharing model, the check that shows the preload landed, and the ladder showing how much the answer depends on where the external load is introduced, then turns to the route. They are the map, not the walkthrough.

### Your own everyday example

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/t7M_i3TQqFA" title="ME EN 372 Lab 12 (Stage B) - Where the Load Enters Decides the Answer" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 12 (Stage B) - Where the Load Enters Decides the Answer](https://www.youtube.com/watch?v=t7M_i3TQqFA). BYU Machine Design.* The joint constant comes out 0.2051 against the hand 0.208 - but only when the load enters at the bearing annulus. Spread it over the whole plate face and the same model gives 0.011. That difference is the lab.

### Case study: the Hyatt Regency connection

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/M2J6Qkp2yIk" title="ME EN 372 Lab 12 (Stage B) - The Hyatt Regency Connection, and a Doubled Load Path" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 12 (Stage B) - The Hyatt Regency Connection, and a Doubled Load Path](https://www.youtube.com/watch?v=M2J6Qkp2yIk). BYU Machine Design.* The load-sharing model, then the 1981 walkway connection where a detail change doubled what one connection carried: where a doubled load path shows up in the numbers, and what the analysis does not entitle you to claim.


11. Choose **one** of the two tasks below, set it up before you leave, and finish it in your writeup by Tue Nov 24. Doing the other one too is worth up to 2.5 points of extra credit. Both are graded for accuracy against the rubric in section 8, not for completion.
    - **Case study: the Hyatt Regency walkways, 1981.** The L33 lecture worked the connection. A single rod originally carried both walkways; the built detail put the upper walkway's box beam between two nuts and doubled the load that one connection had to carry. At home, take this lab's joint model and run the same load-sharing sweep with the joint length `l` doubled to 48 mm, recomputing k_m from Eq. 8-23 and k_b from Eq. 8-17 for the longer bolt. Report C for both lengths (Shigley §8-7, p. 459: C = k_b/(k_b + k_m) "is called the stiffness constant of the joint", and the bolt carries CP + F_i, Eq. 8-24). One paragraph on what the numbers say: with both stiffnesses recomputed, C falls from about 0.208 to 0.141, because the longer bolt loses stiffness faster than the members do; the bolt's share rises only if the bolt stiffness is held fixed while the members soften. Either way, what does a change of a third in C say about a connection detail changed on a shop drawing without redoing the arithmetic? Source material: `outputs/case-studies/sources/02_hyatt-regency-walkway-collapse-hanger-rod-connection/`.
    - **Your own everyday example.** Section 9 of the [everyday-examples guide](../everyday-examples/#9-bolted-and-threaded-fasteners-preload) collects the preloaded joints around you: a wheel nut, a bicycle stem bolt, a cylinder-head stud, a furniture cam bolt. Pick one, find the manufacturer's torque specification, and compute the preload and bolt stress it implies. One paragraph: what fraction of proof strength is that, and what would happen to the joint if someone tightened it by feel instead?
