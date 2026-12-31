// Prints, as JSON, every problem the Week 12 seeded piece can give (problem
// numbers 0 to 9999) and every state of the separation-or-proof slider
// (preload 10 to 19 twentieths of F_p, load 0 to 90 kN), and the brake rotor
// at every caliper position. check_week12_pieces.py
// compares this with its own Python version. Run: node dump_pieces.js
"use strict";
const path = require("path");
const W12 = require(path.join(__dirname, "..", "slides", "week12-pieces.js"));
const out = { share: [], joint: {} };
for (let p = 0; p < 10000; p++) out.share.push(W12.share(p));
for (let k = 10; k <= 19; k++) for (let P = 0; P <= 90; P++) out.joint[k + "-" + P] = W12.joint(k, P);
out.rotor = {};
for (let cal = 0; cal < 360; cal += 15) out.rotor[cal] = W12.rotor(cal);
out.verdicts = [1, 2, 3, 4, 5, 6, "all"].map((p) => W12.rotorVerdict(W12.rotor(30), p));
out.constants = { KB: W12.KB, KM: W12.KM, FP: W12.FP, K: W12.K };
process.stdout.write(JSON.stringify(out));
