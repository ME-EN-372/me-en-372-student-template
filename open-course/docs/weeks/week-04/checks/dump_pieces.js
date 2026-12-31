// Prints, as JSON, every problem the Week 4 shaft piece can give (problem
// numbers 0 to 9999), and the piece's arithmetic on the L9 deck's pump shaft.
// check_week04_pieces.py compares this with its own Python version.
// Run: node dump_pieces.js
"use strict";
const path = require("path");
const W4 = require(path.join(__dirname, "..", "slides", "week04-pieces.js"));
const out = { shaft: [], example: {} };
for (let p = 0; p < 10000; p++) out.shaft.push(W4.shaft(p));
// Example 2: d = 20 mm, 500 N at 60 mm, 3.8 kW at 1450 rev/min, F_a = 2.5 kN in tension, the force down.
const T = 3800 / (2 * Math.PI * 1450 / 60);
out.example.stresses = W4.stresses(20, 60, 500, T, 2500);
out.example.points = W4.points(out.example.stresses, true);
process.stdout.write(JSON.stringify(out));
