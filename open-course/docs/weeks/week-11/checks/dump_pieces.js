// Prints, as JSON, every problem the Week 11 seeded piece can give (problem
// numbers 0 to 9999), the L30 curvature slider's values at every position and
// the L29 fit across its tolerance band.
// check_week11_pieces.py compares this with its own Python version.
// Run: node dump_pieces.js
"use strict";
const path = require("path");
const W11 = require(path.join(__dirname, "..", "slides", "week11-pieces.js"));
// The slide's screw jack: d = 25 mm, p = 5 mm, single start, f = 0.08, 5 kN.
const out = { screw: [], curve: [], curveDone: W11.curveDone(),
              jack: { tan: 5 / (Math.PI * 22.5), TL: W11.lowerTorque(5000, 25 - 5 / 2, 5, 0.08) } };
// The L29 fit at every slider position, 18 to 59 micrometers, and at 0.050 mm.
out.fit = [];
for (let um = 18; um <= 59; um++) out.fit.push(W11.fit(um / 1000));
out.fit50 = W11.fit(0.05);
out.bandEnd = W11.BAND_END;
for (let p = 0; p < 10000; p++) out.screw.push(W11.screw(p));
for (let k = W11.CURVE_MIN; k <= W11.CURVE_MAX; k += W11.CURVE_STEP) out.curve.push(W11.curve(k));
process.stdout.write(JSON.stringify(out));
