# Safety, right-sized

Nearly every hands-on activity in this course loads household objects by
hand: chalk, candy, crackers, spaghetti, foam, paper clips, rulers, playing
cards. Those activities carry **no safety section at all**. Nothing about
them is more hazardous than the aisle the objects were bought in, and a page
of precautions in front of a stick of chalk teaches students to skim past
the one warning that ever matters. (Instructor direction, Aug 21, 2026: the
previous four-control hazard block was over the top for these activities and
was retired; `scripts/check_activity_safety.py` now enforces this document
instead, including flagging boilerplate that tries to creep back.)

A safety note appears only where the hazard is real, and it is one or two
plain sentences in the activity's own words:

- **Product teardown: energy isolation.** Battery out first; a cordless
  drill is fully energized while unplugged; capacitors and loaded springs
  stay dangerous inside a dead product. The full procedure lives in
  [`assessments/final-design-project.md`](../../assessments/final-design-project.md)
  and teardown pages point there rather than restating fragments of it.
- **Heat.** Hot-glue guns and any heat-treatment step burn people; say so
  and name the glove.
- **Instructor load-to-failure demos on rigid fixtures** (design-build-test
  competition rigs, the over-torque demo). Real stored energy, real
  fragments: the shield does the work, and one sentence says who stands
  behind it.
- **Food used as a specimen.** One line: marked or handled specimens are
  not food; fresh ones at the door if the class gets a treat.

What no activity gets: PPE mandates for hand-loaded household objects,
exclusion-zone radii, named verifier roles, call-out choreography, or
per-person safety-glasses counts. If a new activity shows up with genuinely
stored energy (pressurized, preloaded, motorized), give it its plain
sentence or two and add it to the checker's real-hazard list.
