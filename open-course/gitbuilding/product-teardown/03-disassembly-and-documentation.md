[smartphone]:Parts.yaml#Smartphone
[parts tray]:Parts.yaml#PartsTray

# Disassembly & documentation (20 min)

Your product leaves this step as a catalog of parts and photos, the
raw *Given* for the analysis in Step 4. Slow is fast here: an
undocumented teardown cannot be analyzed or reassembled.

## Before the first screw comes out

1. **Operate it.** Squeeze the clamp, click the stapler, spin the
   chuck. Each member states one prediction: *"When we open it, I
   expect to find ___ because ___."* The Documenter writes all 4-5
   predictions on the poster margin, you will grade yourselves in
   Step 5.
2. **Exterior photos** with the team [smartphone]{Qty: 1, Cat: tool}:
   whole product, nameplate/ratings label, and every visible fastener.
3. Start the **parts catalog** (below) with entry 0 = the assembled
   product.

## Disassemble in recorded stages

4. Remove fasteners one *stage* at a time (a stage = one subassembly
   comes free). After each stage:
   - Photo of the newly exposed interior, with the removed parts laid
     next to the product.
   - Fasteners go into the next [parts tray]{Qty: 1, Cat: tool}
     compartment, and the compartment number goes in the catalog row, 
     reassembly runs the catalog in reverse.
   - One catalog row per significant part (skip duplicate screws;
     count them instead).

| # | Part name (your best guess) | Material (guess) | How it's loaded (axial / bending / torsion / shear / contact) | Joins to what, via what joint? | Tray slot / photo # |
|---|---|---|---|---|---|
| 0 | Assembled product | n/a | n/a | n/a | P0 |
| 1 | | | | | |
| 2 | | | | | |
| … | | | | | |

5. **Stop rules:** stop disassembling when (a) 20 minutes are up,
   (b) the next step would be destructive (pressed-in pin, adhesive,
   riveted joint, *note it and leave it*), or (c) you have exposed the
   full load path from handle to ground. You do **not** need every part
   out to analyze well.
6. **Trace the load path aloud.** The Analyst runs a finger along the
   parts from where the user pushes to where the reaction exits,
   narrating: *"force enters the handle, bends the lever about this
   pivot pin, the pin shears, the frame carries it in combined bending
   + axial…"* The Documenter stars the 2-3 parts that seem to carry
   the most load, these are your Step 4 candidates.

## Documentation quality bar (Documenter's checklist)

- [ ] Photo per stage, in order, with parts visible next to product (required)
- [ ] Catalog row for every significant part, loading column attempted (required)
- [ ] Fastener inventory (required): count, drive type, thread size (compare
      to a known screw), and *pattern* (how many hold the main housing?)
- [ ] Starred stress-critical candidates, 2 to 3 of them (required)
- [ ] Predictions from step 1 still legible on the poster (required)

**What this shows:** you have just built the *Given* stage of the
structured method from a physical artifact, measured geometry,
observed materials, and an inferred loading for every part. Notice how
much of "Given" was a decision, not a fact: *that* is why the method
makes you write assumptions down before solving.
