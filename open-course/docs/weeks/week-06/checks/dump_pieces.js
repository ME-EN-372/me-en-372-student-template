// Prints, as JSON, every problem the Week 6 thrust and ranking pieces can give
// (problem numbers 0 to 9999) and the ball piece's values at every slider position.
// check_week06_pieces.py compares this with week06_pieces_ref.py.
// Run: node dump_pieces.js
"use strict";
const path = require("path");
const W6 = require(path.join(__dirname, "..", "slides", "week06-pieces.js"));
const out = { thrust: [], ball: {}, example: W6.thrustValues(40, 400, 30, 100000),
              constants: { ALPHA: W6.ALPHA, E_STEEL: W6.E_STEEL, RHO: W6.RHO, G: W6.G, SY: W6.SY } };
out.rank = [];
for (let p = 0; p < 10000; p++) { out.thrust.push(W6.thrust(p)); out.rank.push(W6.rank(p)); }
for (let h = 0; h <= 22; h++) for (let u = 0; u <= 40; u++) out.ball[h + "," + u] = W6.ball(h / 2, 10 * u);
process.stdout.write(JSON.stringify(out));
