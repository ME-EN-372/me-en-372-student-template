// Prints, as JSON, every problem the Week 10 pieces can give (problem numbers
// 0 to 9999) and the can piece's values at every slider setting.
// check_week10_pieces.py compares this with its own Python version.
// Run: node dump_pieces.js
"use strict";
const path = require("path");
const W10 = require(path.join(__dirname, "..", "slides", "week10-pieces.js"));
const out = { pipe: [], can: {} };
for (let p = 0; p < 10000; p++) out.pipe.push(W10.pipe(p));
for (let pk = 100; pk <= 600; pk += 10) for (let th = 10; th <= 30; th++) out.can[pk + "/" + th] = W10.can(pk, th);
process.stdout.write(JSON.stringify(out));
