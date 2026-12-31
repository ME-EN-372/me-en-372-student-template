[hand tool set]:Parts.yaml#HandToolSet
[zip bags]:Parts.yaml#ZipBags
[marker and tape]:Parts.yaml#MarkerAndTape
[safety glasses]:Parts.yaml#SafetyGlasses
[calipers]:Parts.yaml#Calipers
[work tray]:Parts.yaml#WorkTray

# Teardown week (own time, ~2-3 h)

Disassembly happens on your team's **own time** during the scheduled
window, not in class, qualifying products are hand-tool disassemblable by
criterion. Bring the [calipers]{Qty: 1, Cat: tool} and a
[work tray]{Qty: 1, Cat: tool} as well as your tools: every dimension in the
analysis below is something you measure rather than look up, and the tray is
what catches the fastener that escapes and where the parts live until the
bazaar. For tool access and hands-on help, Kevin Cole
([ME directory](https://www.me.byu.edu/directory/kevin-cole)) and the teaching assistants (TAs)
support teardowns at the **BYU Project Support Center (PSC), 107 EB**; a
dedicated support block is scheduled during the window, and you can book
PSC appointments and equipment anytime at
<https://projectsupportcenter.simplybook.me/v2/> (info:
[psc.byu.edu](https://psc.byu.edu/)).

The PSC posts its hours as Monday to Friday, 8:00 am to 5:00 pm, with two gaps
to plan around: closed Tuesdays from 11:00 am to 1:00 pm for devotional, and
closing at 4:00 pm on Thursdays, ten minutes after the later lab section ends.
Hours are as posted on the PSC [About Us](https://psc.byu.edu/about-us) page in
August 2026, so check it before you walk over.

Once the first fastener comes out, a product with a plug or a battery is
never powered again (tape over the plug); wear glasses while prying, ease
spring-loaded covers open pointed away from your face, and stay with hand
tools, since a fastener that defeats your [hand tool set]{Qty: 1, Cat: tool}
is a PSC visit, not a hammer problem.

## Record as you go

1. **Start the video before the first fastener.** Teams are **required to
   video the teardown process**, it is part of the documentation
   deliverable. Prop the phone on a shelf or tripod; narrate what you
   remove and what you find, engineerguy-style.
2. Work subassembly by subassembly. As each comes off, bag its fasteners
   in [zip bags]{Qty: 10, Cat: part} labeled with
   [marker and tape]{Qty: 1, Cat: tool} in teardown order
   ("3, gearbox cover, 4 × M4 Phillips"). Photograph each layer before
   removing the next.
3. For **each claimed Shigley element**, capture a clear photo, note its
   function in the load path, and record quick measurements with the
   calipers (shaft diameters at steps, gear tooth
   counts for ratios, spring wire and coil diameters, fastener sizes and
   thread series). This is also where your **P claims** from the criteria
   sheet get checked: for each one, say whether the teardown confirmed it,
   and if not, what you found instead.

## Start the analysis package

4. While the product is open, gather what the analysis needs (the write-up
   itself follows the Cross-Cutting Activity 1 teardown package):
   - **Free bodies:** pick 2-3 key components and sketch their FBDs in
     operation, where does the motor torque or user force enter, and what
     reacts it?
   - **Combined loading:** identify one element under combined loading
     and analyze it. In a gearbox shaft the **tangential** tooth force both
     transmits the torque and bends the shaft, the **radial (separating)**
     force bends it in the perpendicular plane, and a **helical** gear adds
     an axial force as well, so you have bending about two axes plus torsion
     plus possibly axial load. Resolve the bending into a resultant at the
     critical section before you combine anything.

     Then be careful with the equation. The form σ′ = √(σ² + 3τ²) is the
     von Mises equivalent stress for the **particular** plane-stress case of
     one normal stress and one shear stress acting together, which is the
     usual shaft situation and is why it is the form you see most. It is not
     the general expression. If your element carries two significant normal
     stresses, or you are evaluating a point where the stress state is not
     that simple, go back to the general von Mises form. State which case
     yours is.

     **Where the numbers come from.** You are analyzing a used product with
     no drawings, so every input has to be sourced explicitly. Use the
     where-your-numbers-come-from hierarchy in section 7 of
     the project brief
     (measured, instrumented, sourced, assumed) and write down which tier
     each number came from:

     - **Measure** every dimension you can: shaft diameter, gear pitch
       diameter, tooth count, fillet radius at the critical section, bearing
       span between supports. Geometry is almost always measurable with the
       calipers, so almost nothing geometric should come from a lower tier.
     - **Derive the load from the nameplate**, stating each assumption. A
       nameplate gives power and speed, so torque at the output shaft is
       *T* = *P*/ω, and getting from there to a tooth force needs the pitch
       radius you measured and the gear's pressure angle. If the pressure
       angle is not marked, assume **20°**, the modern standard, and say you
       assumed it. (The TA-supervised torque measurement the brief calls
       "instrumented" is available at Labs 9 and 10 if you want a measured
       value instead.)
     - **Source material properties, never guess them silently.** No
       material property is measurable with the tools in this activity, so
       every strength you use is a sourced or assumed value. For an unmarked
       steel shaft, take AISI 1018 cold drawn (*S*<sub>y</sub> = 54 ksi,
       *S*<sub>ut</sub> = 64 ksi, Shigley Table A-20) and say so; for an
       unmarked zinc or aluminum die-cast housing, say that you cannot put a
       strength on it. Either way, say what your conclusion would need to
       change if the part turned out to be something else.
     - **If a load genuinely cannot be estimated, say that** instead of
       inventing it. "This spring's working deflection is not recoverable
       from the torn-down product because the travel stop is missing" is a
       complete and acceptable answer.

     Your write-up is defensible if every number in it is traceable to a
     stated tier. It is not defensible if a torque appears without a source.
   - **Failure theory:** for one ductile and (if present) one
     brittle part, state which static failure theory applies and why.
   - **Fasteners/joints:** document one bolted or screwed joint, 
     grip length, thread series, what preload does for it.
5. Note evidence of *why it ended up at Deseret Industries (DI)*: worn gear flanks, a fatigued
   spring, a stripped thread. A credible failure story earns its own
   discussion at the bazaar.

## Deliverable checklist (end of teardown week)

- [ ] Teardown video, complete and narrated (required)
- [ ] Labeled bags and layer photos, the disassembly record (required)
- [ ] Element table: photo, function, measurements for each Shigley element (required)
- [ ] Draft FBDs and the combined-loading candidate identified (required)
- [ ] Parts stored in the work tray, ready to display at the bazaar (required)

## What this shows

A teardown is stress analysis run in reverse: every dimension you measure
is a designer's answer to a load case you have to reconstruct.

The video and labeled-bag discipline is what makes the disassembly legible
to someone who was not there, which is what the bazaar and the written
analysis both depend on. **The product is not reassembled and never powered
again**, so the record you make during teardown is the only record there
will be. If you did not photograph a layer before you removed it, that
layer is gone.
