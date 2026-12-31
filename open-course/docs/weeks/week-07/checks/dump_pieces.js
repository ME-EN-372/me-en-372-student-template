// Prints, as JSON, every problem the Week 7 seeded piece can give (problem
// numbers 0 to 9999) and the T-beam piece's values at every slider position
// in both orientations. check_week07_pieces.py compares this with its own
// Python version, week07_pieces_ref.py. Run: node dump_pieces.js
"use strict";
const path = require("path");
const W7 = require(path.join(__dirname, "..", "slides", "week07-pieces.js"));
const out = { state: [], tbeam: {}, TB: W7.TB };
for (let p = 0; p < 10000; p++) out.state.push(W7.state(p));
for (const o of ["down", "up"]) for (let k = 0; k <= 100; k++) out.tbeam[o + k] = W7.tbeam(o, k / 20);
process.stdout.write(JSON.stringify(out));
