// Prints, as JSON, every problem the Week 9 duty-block piece can give
// (problem numbers 0 to 9999) and every state of the slider piece.
// check_week09_pieces.py compares it with its own Python version,
// week09_pieces_ref.py. Run: node dump_pieces.js
"use strict";
const path = require("path");
const W9 = require(path.join(__dirname, "..", "slides", "week09-pieces.js"));
const out = { block: [], which: {} };
for (let p = 0; p < 10000; p++) out.block.push(W9.block(p));
for (let n1 = 0; n1 <= 10000; n1 += 500) for (let s2 = 200; s2 <= 300; s2 += 5) out.which[n1 + "," + s2] = W9.which(n1, s2);
process.stdout.write(JSON.stringify(out));
