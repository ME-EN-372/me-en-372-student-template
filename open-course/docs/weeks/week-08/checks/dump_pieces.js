// Prints, as JSON, every problem the Week 8 pieces can give (problem numbers
// 0 to 9999), the verdict and margins for every point the placing piece can
// take (a 10 MPa grid), and its fixed choices. check_week08_pieces.py compares
// this with its own Python version. Run: node dump_pieces.js
"use strict";
const path = require("path");
const W8 = require(path.join(__dirname, "..", "slides", "week08-pieces.js"));
const out = { own: [], place: {}, bump: W8.bumpChoices() };
for (let p = 0; p < 10000; p++) out.own.push(W8.own(p));
for (let sm = 0; sm <= 1500; sm += 10) for (let sa = 0; sa <= 450; sa += 10) {
  const m = W8.margins(sm, sa);
  // JSON has no Infinity: write it as the string "inf".
  for (const k of Object.keys(m)) if (m[k] === Infinity) m[k] = "inf";
  out.place[sm + "," + sa] = { verdict: W8.placeVerdict(sm, sa), margins: m };
}
process.stdout.write(JSON.stringify(out));
