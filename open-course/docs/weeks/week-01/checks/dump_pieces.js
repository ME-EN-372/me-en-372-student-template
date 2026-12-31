// Prints, as JSON, every problem the Week 1 half-shaft piece can give
// (problem numbers 0 to 9999) and the can piece's stresses at every slider
// position. check_week01_pieces.py compares this with its own Python version.
// Run: node dump_pieces.js
"use strict";
const path = require("path");
const W1 = require(path.join(__dirname, "..", "slides", "week01-pieces.js"));
const out = { halfshaft: [], turned: {} };
for (let p = 0; p < 10000; p++) out.halfshaft.push(W1.halfshaft(p));
for (let phi = 0; phi <= 180; phi += 5) out.turned[phi] = W1.turned(0, 0, 1, phi);
process.stdout.write(JSON.stringify(out));
