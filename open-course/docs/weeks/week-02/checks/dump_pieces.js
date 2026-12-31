// Prints, as JSON, every problem the Week 2 pieces can give (problem numbers
// 0 to 9999), the verdict for every section of every critical-section problem,
// and the fixed pieces' values. check_week02.py compares this with its own
// Python version. Run: node dump_pieces.js
"use strict";
const path = require("path");
const W2 = require(path.join(__dirname, "..", "slides", "week02-pieces.js"));
const out = { shaft: [], critical: [], arm: [], belt: {}, books: {} };
for (let p = 0; p < 10000; p++) {
  out.shaft.push(W2.shaft(p));
  const c = W2.critical(p);
  c.verdicts = W2.sections(c).map((s) => W2.criticalVerdict(c, s));
  out.critical.push(c);
  out.arm.push(W2.arm(p));
}
for (const d of ["down", "up"]) for (let b = 150; b <= 350; b += 10) out.belt[d + b] = W2.belt(d, b);
for (let i = 0; i <= 20; i++) out.books[i] = W2.books(i / 20);
process.stdout.write(JSON.stringify(out));
