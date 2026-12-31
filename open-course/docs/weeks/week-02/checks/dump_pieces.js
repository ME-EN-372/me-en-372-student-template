// Prints, as JSON, every problem the Week 2 pieces can give (problem numbers
// 0 to 9999), the verdict for every section of every critical-section problem,
// the worked lines and shear labels each problem prints, and the fixed pieces'
// values. check_week02.py compares this with its own Python version.
// Run: node dump_pieces.js
"use strict";
const path = require("path");
const W2 = require(path.join(__dirname, "..", "slides", "week02-pieces.js"));
const out = { shaft: [], critical: [], arm: [], belt: {}, books: {}, shaftLines: [], armLines: [], shear: [] };
for (let p = 0; p < 10000; p++) {
  const s = W2.shaft(p);
  out.shaft.push(s);
  out.shaftLines.push(W2.shaftLines(s));
  const c = W2.critical(p);
  out.shear.push(W2.shearSteps(c));
  c.verdicts = W2.sections(c).map((sec) => W2.criticalVerdict(c, sec));
  out.critical.push(c);
  const a = W2.arm(p);
  out.arm.push(a);
  out.armLines.push(W2.armLines(a));
}
for (const d of ["down", "up"]) for (let b = 150; b <= 350; b += 10) out.belt[d + b] = W2.belt(d, b);
for (let i = 0; i <= 20; i++) out.books[i] = W2.books(i / 20);
process.stdout.write(JSON.stringify(out));
