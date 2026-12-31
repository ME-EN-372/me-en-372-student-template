// Prints, as JSON, every state the Week 14 slider pieces can show (the L36
// scaffold for each yield strength and brace spacing, the L37 rods for each
// length) and every problem the L38 prop-rod piece can give (problem numbers
// 0 to 9999). check_week14_pieces.py compares this with its own Python
// version. Run: node dump_pieces.js
"use strict";
const path = require("path");
const W14 = require(path.join(__dirname, "..", "slides", "week14-pieces.js"));
const out = { scaffold: {}, rods: {}, prop: [] };
for (let Sy = 200; Sy <= 400; Sy += 5) for (let n = 5; n <= 30; n++) out.scaffold[Sy + "/" + n * 100] = W14.scaffold(Sy, n * 100);
for (let l = 25; l <= 500; l += 25) out.rods[l] = W14.rods(l);
for (let p = 0; p < 10000; p++) out.prop.push(W14.prop(p));
process.stdout.write(JSON.stringify(out));
