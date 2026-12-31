// Prints, as JSON, every problem the Week 15 hand-check piece can give
// (problem numbers 0 to 9999), the mesh study's data and each of its six
// steps. check_week15_pieces.py compares this with week15_pieces_ref.py and
// with ccx_l39_results.json. Run: node dump_pieces.js
"use strict";
const path = require("path");
const W15 = require(path.join(__dirname, "..", "slides", "week15-pieces.js"));
const out = { handcheck: [], mesh: W15.MESH, steps: [] };
for (let p = 0; p < 10000; p++) out.handcheck.push(W15.handcheck(p));
for (let i = 0; i < 6; i++) out.steps.push(W15.meshStep(i));
process.stdout.write(JSON.stringify(out));
