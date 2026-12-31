# Stage B, part 2: take the principle somewhere real (43-46 min in lab, finish after)


## Before you choose a route

Two orientation videos, one per route. Each opens with what the two axisymmetric models have to give you and the checks that catch a model still sitting in plane stress, then turns to the route. They are the map, not the walkthrough.

### Your own everyday example

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/4hFaWZGefxU" title="ME EN 372 Lab 11 (Stage B) - Lame to Three Figures, and a Contact Force 8 % Over Hand" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 11 (Stage B) - Lame to Three Figures, and a Contact Force 8 % Over Hand](https://www.youtube.com/watch?v=4hFaWZGefxU). BYU Machine Design.* Hoop 91.279 MPa at the bore against Lame's 91.28, and a press fit whose total normal force is 1020 kN against a hand 942 kN - the 8 % being the two end peaks a uniform-pressure model cannot represent.

### Case study: the fuselage as a pressure vessel

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/vfyFTgZRqEw" title="ME EN 372 Lab 11 (Stage B) - A Fuselage as a Pressure Vessel" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 11 (Stage B) - A Fuselage as a Pressure Vessel](https://www.youtube.com/watch?v=vfyFTgZRqEw). BYU Machine Design.* The same two models, then a fuselage treated as a thin-walled vessel: which of the two loads its joints were really carrying, and what a single peak stress does not tell you about a structure that has to survive tens of thousands of cycles.


12. Choose **one** of the two tasks below, set it up before you leave, and finish it in your writeup by Wed Nov 18. Doing the other one too is worth up to 2.5 points of extra credit. Both are graded for accuracy against the rubric in section 8, not for completion.
    - **Case study: Aloha Airlines 243, 1988.** An 18-foot section of the upper fuselage tore away in flight, and the aeroplane landed. The fuselage is a thin-walled pressure vessel, and the failure ran along a riveted lap joint, a line of stress concentrations in the hoop direction. At home, take a cabin of radius **1.88 m** with a **1.0 mm** aluminum skin at a **0.055 MPa** pressure differential, and compute the hoop and longitudinal stresses from thin-wall theory. Then say what a row of Ø4 mm rivet holes at 25 mm pitch does to the hoop stress at the hole edge, using a Kt you source and cite. One paragraph: the hoop stress is twice the longitudinal, and the joint runs along the fuselage, so which of the two loads was the joint carrying, and why does that make a lap joint the place to look? Source material: `outputs/case-studies/sources/03_aloha-airlines-flight-243-fuselage-lap-joint-failure/`.
    - **Your own everyday example.** Section 6 of the [everyday-examples guide](../everyday-examples/#6-pressure-vessels-thin-walled) collects the pressure vessels in your kitchen and garage, and section 7 the [press fits](../everyday-examples/#7-press-fits-and-interference-fits) around you: a bearing on a shaft, a bicycle headset cup, a gear on a motor spindle. Pick one, measure or estimate the geometry and the pressure or the interference, and run the hand calculation and a model of it. One paragraph: what is the safety factor, and which single dimension is the answer most sensitive to?
