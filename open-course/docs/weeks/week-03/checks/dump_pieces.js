// Prints, as JSON, every problem the Week 3 bar piece can give (problem
// numbers 0 to 9999), and the ruler and stringer pieces' numbers at every
// slider position.
// check_week03_pieces.py compares this with its own Python version.
// Run: node dump_pieces.js
"use strict";
const path = require("path");
const W3 = require(path.join(__dirname, "..", "slides", "week03-pieces.js"));
const out = { bar: [], ruler: {}, stringer: {} };
for (let p = 0; p < 10000; p++) out.bar.push(W3.bar(p));
for (let w = 20; w <= 40; w += 1) for (let t = 1; t <= 5; t += 0.5) out.ruler[w + "x" + t] = W3.ruler(w, t);
const S = W3.STRINGER;
for (let e = S.eMin; e <= S.eMax; e += S.eStep) out.stringer[e] = W3.stringer(e);
process.stdout.write(JSON.stringify(out));
