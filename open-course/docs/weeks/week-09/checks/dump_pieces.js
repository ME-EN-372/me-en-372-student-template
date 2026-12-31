// Prints, as JSON, every problem the Week 9 duty-block piece can give
// (problem numbers 0 to 9999). check_week09_pieces.py compares it with its
// own Python version, week09_pieces_ref.py. Run: node dump_pieces.js
"use strict";
const path = require("path");
const W9 = require(path.join(__dirname, "..", "slides", "week09-pieces.js"));
const out = { block: [] };
for (let p = 0; p < 10000; p++) out.block.push(W9.block(p));
process.stdout.write(JSON.stringify(out));
