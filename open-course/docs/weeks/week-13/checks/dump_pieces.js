// Prints, as JSON, every problem the Week 13 notch piece can give (problem
// numbers 0 to 9999), every state of the bearing slider, and the two pieces'
// functions applied to the worked examples. check_week13_pieces.py compares
// this with its own Python version. Run: node dump_pieces.js
"use strict";
const path = require("path");
const W13 = require(path.join(__dirname, "..", "slides", "week13-pieces.js"));
const out = { notch: [], bearing: {}, example: {} };
for (let p = 0; p < 10000; p++) out.notch.push(W13.notch(p));
const [lo, hi, step] = W13.SLIDER;
for (let RA = lo; RA <= hi; RA += step) out.bearing[RA] = W13.bearing(RA);
// Example 2's shaft and Check yourself 3's bearings, through the same code.
const W = 2 * 4000 / 18.75 / Math.cos(20 * Math.PI / 180);
out.example.shaft = W13.solve(40, 11, 6, 17, W, 10, 12, 9.6, W13.KT.round, W13.KT.groove);
out.example.bearings = W13.bearing(out.example.shaft.RA, out.example.shaft.RB);
process.stdout.write(JSON.stringify(out));
