/* Week 7 interactive pieces for the L17 and L18 presentations.

   The top half is pure arithmetic with no page access: the seeded problem
   generator, the T-beam of L18 and the answer checks. checks/check_week07.py
   runs it under Node for every problem number, 0 to 9999, and compares each
   result with its own Python version, checks/week07_pieces_ref.py. The
   bottom half draws the pieces and wires them to
   ../../../assets/deck/deck.js, which saves their state in the browser.

   Units: stresses and strengths in MPa, lengths in mm, moments in kN m.
   Plane stress: sigma_A >= sigma_B are the in-plane principal stresses and
   the third principal stress is zero. */
(function (global) {
"use strict";

/* ================================================================ arithmetic */
function mulberry32(a) {
  a = a >>> 0;
  return function () {
    a = (a + 0x6D2B79F5) >>> 0;
    var t = a;
    t = Math.imul(t ^ (t >>> 15), 1 | t) >>> 0;
    t = ((t + (Math.imul(t ^ (t >>> 7), 61 | t) >>> 0)) >>> 0) ^ t;
    return (t ^ (t >>> 14)) >>> 0;
  };
}
var SALT = { state: 0x57A7E };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
function values(o) { return Object.keys(o).map(function (k) { return o[k]; }); }
// True when every pair differs by at least pct percent of the larger.
function separated(vals, pct) {
  for (var i = 0; i < vals.length; i++) for (var j = i + 1; j < vals.length; j++) {
    if (100 * Math.abs(vals[i] - vals[j]) < pct * Math.max(Math.abs(vals[i]), Math.abs(vals[j]))) return false;
  }
  return true;
}

/* Piece: your own stress state (L17). The three principal stresses, ordered,
   with the zero; both factors of safety; and the wrong answers that the
   usual slips give, each with its own hint. */
function principal(sA, sB) { return [sA, sB, 0].sort(function (x, y) { return y - x; }); }
function stateValues(Sy, sA, sB, kind) {
  var s = principal(sA, sB), d = s[0] - s[2];
  var vm = Math.sqrt(sA * sA - sA * sB + sB * sB);
  var nT = Sy / d, nD = Sy / vm;
  // MSS and its wrong versions.
  var mT = { tauSy: 2 * nT, half: nT / 2, de: nD };
  if (kind === "mixed") mT.noB = Sy / Math.max(Math.abs(sA), Math.abs(sB));   // the zero taken as an end
  else mT.inplane = Sy / Math.abs(sA - sB);                                    // the zero left out
  // DE and its wrong versions.
  var mD = { halfDE: nD / 2, plus: Sy / Math.sqrt(sA * sA + sA * sB + sB * sB),
             nocross: Sy / Math.sqrt(sA * sA + sB * sB), mss: nT };
  return { s: s, d: d, vm: vm, nT: nT, nD: nD, mT: mT, mD: mD };
}
function state(p) {
  var r = stream(p, "state");
  for (var tries = 1; tries < 200; tries++) {
    var Sy = pick(r, [260, 300, 370]);               // the yield strengths the Week 7 decks state
    var kind = pick(r, ["same", "same", "mixed", "mixed", "comp"]);
    var a = 10 * (2 + (r() % 29));                     // 20 to 300 MPa
    var b = 10 * (2 + (r() % 29));
    var sA, sB;
    if (kind === "same") { sA = Math.max(a, b); sB = Math.min(a, b); }
    else if (kind === "mixed") { sA = a; sB = -b; }
    else { sA = -Math.min(a, b); sB = -Math.max(a, b); }
    if (sA === sB) continue;                           // equal biaxial: the in-plane slip has no value
    var v = stateValues(Sy, sA, sB, kind);
    if (v.nT >= 1.2 && v.nT <= 6 && separated([v.nT].concat(values(v.mT)), 4) &&
        separated([v.nD].concat(values(v.mD)), 4)) {
      return { problem: p, tries: tries, Sy: Sy, kind: kind, sA: sA, sB: sB,
               s1: v.s[0], s2: v.s[1], s3: v.s[2], d: v.d, vm: v.vm, nT: v.nT, nD: v.nD,
               mistakesT: v.mT, mistakesD: v.mD };
    }
  }
  throw new Error("state: no problem for " + p);
}

/* Piece: which way up (L18). The deck's T-section, flange 60 by 10 mm and
   stem 10 by 50 mm, in class 30 gray iron, sagging under a moment M (kN m),
   so the bottom face is in tension. orient "down": flange at the bottom, on
   the tension side; "up": flange at the top. */
var TB = (function () {
  var bf = 60, tf = 10, ts = 10, hs = 50;
  var Af = bf * tf, As = ts * hs;
  var ybar = (Af * tf / 2 + As * (tf + hs / 2)) / (Af + As);        // from the flange face
  var I = bf * tf * tf * tf / 12 + Af * (ybar - tf / 2) * (ybar - tf / 2) +
          ts * hs * hs * hs / 12 + As * (tf + hs / 2 - ybar) * (tf + hs / 2 - ybar);
  return { bf: bf, tf: tf, ts: ts, hs: hs, h: tf + hs, ybar: ybar, I: I, cFl: ybar, cSt: tf + hs - ybar, Sut: 214, Suc: 752 };
})();
function tbeam(orient, M) {
  var cT = orient === "down" ? TB.cFl : TB.cSt;      // tension face, the bottom
  var cC = orient === "down" ? TB.cSt : TB.cFl;      // compression face, the top
  var Mfrac = TB.Sut * TB.I / cT / 1e6;              // tension face reaches S_ut
  var Mc = Math.min(M, Mfrac);                       // the stresses stop at fracture
  return { orient: orient, M: M, cT: cT, cC: cC, Mfrac: Mfrac, cracked: M >= Mfrac,
           sT: Mc * 1e6 * cT / TB.I, sC: Mc * 1e6 * cC / TB.I, sCfrac: Mfrac * 1e6 * cC / TB.I };
}

var W7 = { mulberry32: mulberry32, stream: stream, separated: separated, principal: principal,
           stateValues: stateValues, state: state, TB: TB, tbeam: tbeam };
if (typeof module !== "undefined" && module.exports) module.exports = W7;
global.W7 = W7;
if (typeof document === "undefined" || !global.Deck) return;

/* ================================================================ drawing */
var NS = "http://www.w3.org/2000/svg";
function svgEl(tag, attrs, parent) {
  var e = document.createElementNS(NS, tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (parent) parent.appendChild(e);
  return e;
}
function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }
function fmt(v, d) { var s = (Math.abs(v) < 0.5 * Math.pow(10, -d) ? 0 : v).toFixed(d); return s.replace("-", "−"); }
// Three significant figures, the way the decks round a factor of safety.
function sig3(v) { var a = Math.abs(v); return fmt(v, a >= 100 ? 0 : a >= 10 ? 1 : 2); }
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
// SVG text with an optional subscript: label(svg, x, y, "S", "ut", " = 214", attrs).
function label(svg, x, y, base, sub, tail, attrs) {
  var t = svgEl("text", Object.assign({ x: x, y: y, "font-size": 16, fill: INK, stroke: "#fff", "stroke-width": 4,
                                       "stroke-linejoin": "round", "paint-order": "stroke" }, attrs || {}), svg);
  t.appendChild(document.createTextNode(base));
  if (sub) {
    var s = svgEl("tspan", { "baseline-shift": "sub", "font-size": "0.75em" }, t);
    s.textContent = sub;
  }
  if (tail) {
    var u = svgEl("tspan", sub ? { "baseline-shift": "0" } : {}, t);
    u.textContent = tail;
  }
  return t;
}
var INK = "#14203f", GRID = "#b9bfcc", RED = "#b84f32", BLUE = "#166487", VIOLET = "#7252a6", MUTED = "#687187";

function choiceGroup(name, options, picked, onPick) {
  var box = el("div", { "class": "choices", role: "radiogroup" });
  options.forEach(function (o) {
    var lab = el("label");
    var inp = el("input", { type: "radio", name: name, value: o[0] });
    if (picked === o[0]) { inp.checked = true; lab.classList.add("picked"); }
    inp.addEventListener("change", function () {
      box.querySelectorAll("label").forEach(function (x) { x.classList.remove("picked"); });
      lab.classList.add("picked");
      onPick(o[0]);
    });
    lab.appendChild(inp);
    lab.appendChild(document.createTextNode(o[1]));
    box.appendChild(lab);
  });
  return box;
}
function setChoice(box, value) {
  box.querySelectorAll("input").forEach(function (i) { i.checked = i.value === value; i.parentNode.classList.toggle("picked", i.checked); });
}
// Feedback and solutions are built only from this file's own text and numbers,
// never from what a student typed, so they may carry subscript markup:
// "S_y", "S_ut", "σ_1", "σ_A", "τ_max" become subscripts.
function rich(text) { return String(text).replace(/([Sστ])_(ut|uc|max|y|[123AB])/g, "$1<sub>$2</sub>"); }
// A locked step is dimmed and out of reach of the mouse and the keyboard.
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
function setFb(node, ok, text) { node.innerHTML = rich(text); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }

/* ================================================================ L17 piece */

/* Mohr's three circles for sigma_1 >= sigma_2 >= sigma_3, the largest drawn
   heavy, with tau_max at its top. */
function drawMohr(svg, P) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 520 290");
  var R = (P.s1 - P.s3) / 2, C = (P.s1 + P.s3) / 2, k = 112 / R, Y = 150;
  var x = function (s) { return 260 + k * (s - C); };
  svgEl("line", { x1: 12, y1: Y, x2: 508, y2: Y, stroke: GRID, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: x(0), y1: 22, x2: x(0), y2: 278, stroke: GRID, "stroke-width": 1.5 }, svg);
  label(svg, 496, Y - 8, "σ", "", "", { "text-anchor": "end", fill: MUTED });
  label(svg, x(0) + 6, 34, "τ", "", "", { fill: MUTED });
  [[P.s2, P.s3], [P.s1, P.s2]].forEach(function (q) {
    var r = (q[0] - q[1]) / 2;
    if (r > 0) svgEl("circle", { cx: x((q[0] + q[1]) / 2), cy: Y, r: k * r, fill: "none", stroke: BLUE, "stroke-width": 2 }, svg);
  });
  svgEl("circle", { cx: 260, cy: Y, r: 112, fill: RED, "fill-opacity": 0.06, stroke: RED, "stroke-width": 3.5 }, svg);
  svgEl("line", { x1: 260, y1: Y, x2: 260, y2: Y - 112, stroke: RED, "stroke-width": 2, "stroke-dasharray": "5 4" }, svg);
  label(svg, 268, Y - 118, "τ", "max", " = " + fmt(R, 0) + " MPa", { fill: RED, "font-weight": 700 });
  [[P.s1, "1"], [P.s2, "2"], [P.s3, "3"]].forEach(function (q, i) {
    svgEl("circle", { cx: x(q[0]), cy: Y, r: 5, fill: INK }, svg);
    var anchor = i === 0 ? "start" : i === 2 ? "end" : "middle";        // sigma_1 right, sigma_3 left, sigma_2 lower
    label(svg, x(q[0]) + (i === 0 ? 8 : i === 2 ? -8 : 0), i === 1 ? Y + 44 : Y + 24, "σ", q[1], " = " + fmt(q[0], 0),
          { "text-anchor": anchor, "font-size": 15 });
  });
}

/* Your own stress state: MSS, then DE, each with hints for the usual slips. */
Deck.piece("week07-l17-state", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  function inputRow(labelHtml, id) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }); lab.innerHTML = labelHtml;
    var inp = el("input", { id: id, type: "text", inputmode: "decimal", autocomplete: "off" });
    var b = el("button", { type: "button", "class": "primary" }, "Check");
    row.appendChild(lab); row.appendChild(inp); row.appendChild(b);
    return { row: row, inp: inp, btn: b };
  }
  var s1 = inputRow("Maximum shear stress (MSS), <i>n</i> =", api.id + "-mss");
  var fb1 = el("p", { "class": "fb", "aria-live": "polite" });
  var s2 = inputRow("Distortion energy (DE), <i>n</i> =", api.id + "-de");
  var fb2 = el("p", { "class": "fb", "aria-live": "polite" });
  var step2 = el("div", { "class": "piece-step" });
  step2.appendChild(s2.row); step2.appendChild(fb2);
  var svg = svgEl("svg", { role: "img", "aria-label": "Mohr's three circles for your stress state, the largest drawn heavy" });
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another stress state");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  foot.appendChild(showSol); foot.appendChild(again); foot.appendChild(badge); foot.appendChild(count);
  var sol = el("div", { "class": "read" }); sol.hidden = true;
  [head, s1.row, fb1, step2, svg].forEach(function (n) { fig.appendChild(n); });
  [foot, sol].forEach(function (n) { ctl.appendChild(n); });
  var P;
  var T_HINT = {
    inplane: "That is the circle through σ_A and σ_B only. The third principal stress is zero: order all three, zero included, before taking σ_1 − σ_3.",
    noB: "With opposite signs the zero is the middle principal stress, so σ_1 − σ_3 = σ_A − σ_B: both stresses count.",
    tauSy: "That compares the largest shear stress with S_y. MSS compares it with S_y/2: n = S_y/(σ_1 − σ_3).",
    half: "That compares σ_1 − σ_3 with S_y/2. Compare τ_max = (σ_1 − σ_3)/2 with S_y/2, or σ_1 − σ_3 with S_y.",
    de: "That is the distortion-energy factor. MSS divides S_y by σ_1 − σ_3."
  };
  var D_HINT = {
    halfDE: "That compares the von Mises stress with S_y/2, the MSS limit for shear. DE compares σ′ with S_y itself.",
    plus: "Check the sign of the middle term: σ′ = √(σ_A² − σ_Aσ_B + σ_B²), with the signs of the stresses kept.",
    nocross: "The middle term, −σ_Aσ_B, is missing from the von Mises stress.",
    mss: "That is the MSS factor again. DE divides S_y by the von Mises stress σ′."
  };
  function mistakes(map, hints) { return Object.keys(map).map(function (k) { return { value: map[k], hint: hints[k], kind: k }; }); }
  function setup() {
    var p = api.problem();
    P = state(p);
    if (st.problem !== p) { st.problem = p; st.mss = null; st.de = null; st.shown = false; api.save(); }
    head.innerHTML = rich("Problem " + p + ": a ductile steel part with S_y = " + P.Sy + " MPa carries σ_A = " + fmt(P.sA, 0) +
      " MPa and σ_B = " + fmt(P.sB, 0) + " MPa at its critical point. The third principal stress is zero. Work it on paper first.");
    s1.inp.value = st.mss ? st.mss.text : ""; s2.inp.value = st.de ? st.de.text : "";
    setFb(fb1, st.mss ? st.mss.ok : null, st.mss ? st.mss.fb : "");
    setFb(fb2, st.de ? st.de.ok : null, st.de ? st.de.fb : "");
    lock(step2, !(st.mss && st.mss.ok) && !st.shown);
    drawFigure();
    sol.hidden = true; sol.textContent = "";
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  // The circles show the answer, so they wait for a right MSS answer or the solution.
  function drawFigure() {
    var open = (st.mss && st.mss.ok) || st.shown;
    svg.style.display = open ? "" : "none";
    if (open) drawMohr(svg, P);
  }
  s1.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s1.inp.value);
    var r = Deck.classify(v, P.nT, mistakes(P.mistakesT, T_HINT), {
      sign: "A factor of safety is positive: divide S_y by the size of σ_1 − σ_3.",
      units: "Off by a factor of 1000: S_y and the stresses are both in MPa, so n has no units.",
      generic: "List σ_A, σ_B and 0, order them as σ_1 ≥ σ_2 ≥ σ_3, then n = S_y/(σ_1 − σ_3)."
    });
    var text = r.ok ? "Right: σ_1 = " + fmt(P.s1, 0) + ", σ_2 = " + fmt(P.s2, 0) + " and σ_3 = " + fmt(P.s3, 0) +
      " MPa, so n = " + P.Sy + "/" + fmt(P.d, 0) + " = " + sig3(P.nT) + ". Now DE." : r.hint;
    st.mss = { text: s1.inp.value, ok: r.ok, fb: text }; st.tries = (st.tries || 0) + 1; api.save();
    setFb(fb1, r.ok, text);
    lock(step2, !r.ok && !st.shown);
    drawFigure();
    if (r.ok) s2.inp.focus();
  });
  s2.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s2.inp.value);
    var r = Deck.classify(v, P.nD, mistakes(P.mistakesD, D_HINT), {
      sign: "A factor of safety is positive, and so is σ′.",
      units: "Off by a factor of 1000: S_y and σ′ are both in MPa, so n has no units.",
      generic: "Find σ′ = √(σ_A² − σ_Aσ_B + σ_B²) with the signs kept, then n = S_y/σ′."
    });
    var text = r.ok ? "Right: σ′ = " + fmt(P.vm, 1) + " MPa, so n = " + sig3(P.nD) + ". DE's factor is " +
      fmt(100 * (P.nD / P.nT - 1), 0) + " percent higher than MSS's." : r.hint;
    st.de = { text: s2.inp.value, ok: r.ok, fb: text }; st.tries = (st.tries || 0) + 1;
    if (r.ok) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb2, r.ok, text);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  [s1, s2].forEach(function (s) { s.inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); s.btn.click(); } }); });
  showSol.addEventListener("click", function () {
    st.shown = true; api.save();
    lock(step2, false); drawFigure();
    var same = P.kind !== "mixed";
    sol.hidden = false;
    sol.innerHTML = rich("1. Ordered with the zero: σ_1 = " + fmt(P.s1, 0) + ", σ_2 = " + fmt(P.s2, 0) + ", σ_3 = " + fmt(P.s3, 0) + " MPa. " +
      (same ? "Both stresses have the same sign, so the zero is an end. " : "The signs are opposite, so the zero is the middle. ") +
      "2. MSS: n = S_y/(σ_1 − σ_3) = " + P.Sy + "/" + fmt(P.d, 0) + " = " + sig3(P.nT) + ". " +
      "3. DE: σ′ = √(" + fmt(P.sA, 0) + "² − (" + fmt(P.sA, 0) + ")(" + fmt(P.sB, 0) + ") + " + "(" + fmt(P.sB, 0) + ")²) = " +
      fmt(P.vm, 1) + " MPa, and n = " + P.Sy + "/" + fmt(P.vm, 1) + " = " + sig3(P.nD) + ".");
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); s1.inp.focus(); });
  setup();
});

/* ================================================================ L18 piece */

/* The T-section to scale beside its bending stress across the depth, with
   the tensile and compressive strengths as limits. */
function drawTbeam(svg, m) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 520 300");
  var K = 3, top = 50, bot = top + K * TB.h, cx = 92;            // 3 px per mm
  var flangeDown = m.orient === "down";
  var yNA = bot - K * m.cT;                                      // tension face at the bottom
  var g = { fill: "#e3e7ef", stroke: INK, "stroke-width": 2 };
  var fy = flangeDown ? bot - K * TB.tf : top, sy = flangeDown ? top : top + K * TB.tf;
  svgEl("rect", Object.assign({ x: cx - K * TB.bf / 2, y: fy, width: K * TB.bf, height: K * TB.tf }, g), svg);
  svgEl("rect", Object.assign({ x: cx - K * TB.ts / 2, y: sy, width: K * TB.ts, height: K * TB.hs }, g), svg);
  // Stress axis: compression to the left, tension to the right.
  var x0 = 440, ks = 248 / 1000;                                  // px per MPa
  var xs = function (s) { return x0 + ks * s; };
  svgEl("line", { x1: 8, y1: yNA, x2: 512, y2: yNA, stroke: VIOLET, "stroke-width": 1.5, "stroke-dasharray": "6 5" }, svg);
  label(svg, 188, yNA - 6, "neutral axis", "", "", { "font-size": 12, fill: VIOLET });
  svgEl("line", { x1: x0, y1: top - 14, x2: x0, y2: bot + 14, stroke: GRID, "stroke-width": 1.5 }, svg);
  [[TB.Sut, RED, "S", "ut", " = 214", "start"], [-TB.Suc, BLUE, "−S", "uc", " = −752", "start"]].forEach(function (q) {
    svgEl("line", { x1: xs(q[0]), y1: top - 20, x2: xs(q[0]), y2: bot + 6, stroke: q[1], "stroke-width": 2, "stroke-dasharray": "5 4" }, svg);
    label(svg, xs(q[0]) + (q[0] > 0 ? -2 : 4), top - 26, q[2], q[3], q[4], { fill: q[1], "font-size": 14, "text-anchor": q[0] > 0 ? "end" : "start" });
  });
  var tCol = m.cracked ? "#8a3a20" : RED;
  svgEl("path", { d: "M" + x0 + " " + yNA + " L" + xs(m.sT) + " " + bot + " L" + x0 + " " + bot + " Z", fill: tCol, "fill-opacity": 0.28, stroke: tCol, "stroke-width": 2.5 }, svg);
  svgEl("path", { d: "M" + x0 + " " + yNA + " L" + xs(-m.sC) + " " + top + " L" + x0 + " " + top + " Z", fill: BLUE, "fill-opacity": 0.18, stroke: BLUE, "stroke-width": 2.5 }, svg);
  label(svg, xs(-m.sC) - 4, top + 16, fmt(-m.sC, 0), "", "", { "text-anchor": "end", fill: BLUE, "font-size": 15, "font-weight": 700 });
  label(svg, x0 - 6, bot - 6, "+" + fmt(m.sT, 0), "", "", { "text-anchor": "end", fill: tCol, "font-size": 15, "font-weight": 700 });
  label(svg, 380, bot + 34, "bending stress, MPa", "", "", { "font-size": 13, fill: MUTED, "text-anchor": "middle" });
  if (m.cracked) {
    svgEl("path", { d: "M" + (cx - 6) + " " + bot + " l5 -12 l-6 -8 l7 -12 l-4 -9", fill: "none", stroke: RED, "stroke-width": 3 }, svg);
    label(svg, 4, bot + 24, "cracked at the tension face", "", "", { fill: RED, "font-size": 14, "font-weight": 700 });
  }
}

Deck.piece("week07-l18-tbeam", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  st.broke = st.broke || {};
  var pred = choiceGroup(api.id + "-pred", [["tension", "tension side"], ["compression", "compression side"], ["same", "no difference"]],
    st.prediction, function (v) { st.prediction = v; api.save(); unlock(); update(); });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  [pred, fb].forEach(function (n) { ctl.appendChild(n); });
  var svg = svgEl("svg", { role: "img", "aria-label": "The T-section drawn to scale beside its bending stress across the depth, with the tensile and compressive strengths marked" });
  var live = el("div", { "class": "controls" });
  var orientRow = el("div", { "class": "row" });
  orientRow.appendChild(el("span", { "class": "read" }, "The beam sags, so its bottom is in tension. Flange:"));
  var orient = choiceGroup(api.id + "-orient", [["down", "at the bottom"], ["up", "at the top"]], st.orient || "down", function (v) { st.orient = v; api.save(); update(); });
  orientRow.appendChild(orient);
  var mRow = el("div", { "class": "row" });
  var mLab = el("label", { "for": api.id + "-m" }, "Bending moment:");
  var slider = el("input", { id: api.id + "-m", type: "range", min: "0", max: "100", step: "1", value: String(st.k || 0) });
  var out = el("output", { "for": api.id + "-m" });
  mRow.appendChild(mLab); mRow.appendChild(slider); mRow.appendChild(out);
  live.appendChild(orientRow); live.appendChild(mRow);
  var read = el("p", { "class": "read" });
  [svg, live, read].forEach(function (n) { fig.appendChild(n); });
  function unlock() { lock(live, !st.prediction); }
  slider.addEventListener("input", function () { st.k = parseInt(slider.value, 10); api.save(); update(); });
  function update() {
    var k = parseInt(slider.value, 10), M = k / 20, o = st.orient || "down";
    var m = tbeam(o, M);
    out.textContent = fmt(M, 2) + " kN m";
    drawTbeam(svg, m);
    var where = o === "down" ? "The flange face is in tension, " + fmt(m.cT, 1) + " mm from the neutral axis."
                             : "The tip of the stem is in tension, " + fmt(m.cT, 1) + " mm from the neutral axis.";
    read.innerHTML = rich(m.cracked
      ? where + " The tension face reached S_ut = 214 MPa at M = " + fmt(m.Mfrac, 2) + " kN m and cracked; the compression face was then at " +
        fmt(m.sCfrac, 0) + " MPa, far below S_uc = 752 MPa."
      : where + " Tension face " + fmt(m.sT, 0) + " MPa against S_ut = 214; compression face " + fmt(m.sC, 0) + " MPa against S_uc = 752.");
    if (m.cracked) { st.broke[o] = true; api.save(); }
    if (!st.prediction) { setFb(fb, null, "Choose a side to unlock the beam."); return; }
    if (st.broke.down && st.broke.up) {
      var right = st.prediction === "tension";
      var down = tbeam("down", 0), up = tbeam("up", 0);
      setFb(fb, right, (right ? "As you predicted, the flange belongs on the tension side" : "You chose " +
        (st.prediction === "same" ? "no difference" : "the compression side") + ". The flange belongs on the tension side") +
        ": the beam cracks at " + fmt(down.Mfrac, 2) + " kN m that way up and at " + fmt(up.Mfrac, 2) + " kN m the other way, " +
        fmt(down.Mfrac / up.Mfrac, 1) + " times the capacity.");
      api.done();
    } else if (st.broke[o]) {
      setFb(fb, null, "Now turn the beam over and raise the moment until it cracks that way up too.");
    } else {
      setFb(fb, null, "Raise the moment until the tension face reaches S_ut, then turn the beam over and do it again.");
    }
  }
  unlock(); update();
});

})(typeof window !== "undefined" ? window : globalThis);
