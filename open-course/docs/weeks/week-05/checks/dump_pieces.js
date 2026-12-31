// Prints, as JSON, every problem the Week 5 seeded piece can give (problem
// numbers 0 to 9999) and the overhang piece's values at every slider stop.
// check_week05_pieces.py compares this with its own Python version.
// Run: node dump_pieces.js
"use strict";
const path = require("path");
const W5 = require(path.join(__dirname, "..", "slides", "week05-pieces.js"));
const out = { gauge: [], overhang: {}, shape: {} };
for (let p = 0; p < 10000; p++) out.gauge.push(W5.gauge(p));
for (let l = 100; l <= 400; l += 10) {
  for (let a = 40; a <= 200; a += 10) {
    out.overhang[l + "," + a] = W5.overhang(l, a);
    // The drawn shape at the slide's 97 sample points.
    const L = l + a, ys = [];
    for (let i = 0; i <= 96; i++) ys.push(W5.overhangShape(l, a, L * i / 96));
    out.shape[l + "," + a] = ys;
  }
}
process.stdout.write(JSON.stringify(out));
