/* Week 9 interactive pieces for the L25 presentation (Miner's rule).

   The top half is arithmetic with no page access: the seeded problem
   generator and the values its hints name. checks/check_week09.py runs it
   under Node for every problem number, 0 to 9999, and compares each result
   with its Python version, checks/week09_pieces_ref.py. The bottom half
   draws the piece and wires it to ../../../assets/deck/deck.js, which saves
   its state in the browser.

   The S-N line is the L25 crane axle's, with the constants the deck states:
   a = 1356 MPa, 1/b = -7.22, S_e = 200 MPa, valid from 10^3 to 10^6 cycles.
   The piece computes with those rounded constants, so its worked solution
   gives what a student gets from the numbers on the slide. Stresses in MPa,
   cycles per year. */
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
var SALT = { block: 0xB10C25 };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
function range(a, b, step) { var out = []; for (var v = a; v <= b; v += step) out.push(v); return out; }
function values(o) { return Object.keys(o).map(function (k) { return o[k]; }); }
// True when every pair differs by at least pct percent of the larger.
function separated(vals, pct) {
  for (var i = 0; i < vals.length; i++) for (var j = i + 1; j < vals.length; j++) {
    if (100 * Math.abs(vals[i] - vals[j]) < pct * Math.max(Math.abs(vals[i]), Math.abs(vals[j]))) return false;
  }
  return true;
}

// The axle steel's S-N line as the deck states it. b is the rounded
// exponent; inverting it, 1/(-0.139) = -7.19, is a mistake a hint names.
var SN = { a: 1356, inv: -7.22, Se: 200, b: -0.139 };
// Cycles to failure on the line N = (s/a)^(1/b), ignoring the endurance limit.
function line(s, inv) { return Math.pow(s / SN.a, inv); }
// Cycles to failure at a fully reversed amplitude s; null (infinite) below S_e.
function cycles(s) { return s < SN.Se ? null : line(s, SN.inv); }

/* Piece: your own duty block. One year of a crane axle: full load, part
   load and empty hook, each a run of fully reversed cycles. The empty hook
   runs below S_e in some problems and above it in others. */
function block(p) {
  var r = stream(p, "block");
  for (var tries = 1; tries < 200; tries++) {
    var s = [pick(r, range(300, 420, 10)), pick(r, range(220, 290, 10)),
             pick(r, [150, 160, 170, 180, 190, 210, 220, 230, 240])];
    var n = [500 * pick(r, range(1, 12, 1)), 5000 * pick(r, range(2, 20, 1)), 10000 * pick(r, range(5, 30, 1))];
    if (s[2] > s[1] - 20 || n[2] <= n[1]) continue;
    var N = [cycles(s[0]), cycles(s[1]), cycles(s[2])];
    var d = [n[0] / N[0], n[1] / N[1], N[2] === null ? 0 : n[2] / N[2]];
    var D = d[0] + d[1] + d[2];
    var fin = N[2] === null ? [0, 1] : [0, 1, 2];        // segments above S_e
    var inverted = 0, rounded = 0;
    fin.forEach(function (k) { inverted += N[k] / n[k]; rounded += n[k] / line(s[k], 1 / SN.b); });
    // Wrong damage sums, each with its own hint.
    var mD = { inverted: inverted, rounded: rounded, percent: 100 * D, life: 1 / D };
    fin.forEach(function (k) { mD["drop" + k] = D - d[k]; });
    if (N[2] === null) mD.below = D + n[2] / line(s[2], SN.inv);
    var life = 1 / D;
    // Wrong lives: the damage itself, and the fraction left after one year.
    var mL = { damage: D, left: 1 - D };
    var ok = D >= 0.15 && D <= 0.9 && inverted < 500 &&
      fin.every(function (k) { return d[k] >= 0.06 * D; }) &&
      separated([D].concat(values(mD)), 3) && separated([life].concat(values(mL)), 3);
    if (ok) return { problem: p, tries: tries, s: s, n: n, N: N, d: d, D: D, life: life, mistakesD: mD, mistakesLife: mL };
  }
  throw new Error("block: no problem for " + p);
}

/* Piece: which change buys more life (the deck's slider slide). The same
   arithmetic as the slide's own inline script, which draws the bar: the
   unrounded S-N line from f = 0.868, S_ut = 600 MPa and S_e = 200 MPa, full
   load at 350 MPa, 50,000 part-load revolutions a year at the stress s2. */
var WH = { f: 0.868, Sut: 600, Se: 200, s1: 350, n2: 50000 };
WH.a = Math.pow(WH.f * WH.Sut, 2) / WH.Se;
WH.b = Math.log10(WH.f * WH.Sut / WH.Se) / -3;
function which(n1, s2) {
  var N1 = Math.pow(WH.s1 / WH.a, 1 / WH.b);
  var N2 = s2 < WH.Se ? null : Math.pow(s2 / WH.a, 1 / WH.b);
  var d1 = n1 / N1, d2 = N2 === null ? 0 : WH.n2 / N2, D = d1 + d2;
  return { n1: n1, s2: s2, N1: N1, N2: N2, d1: d1, d2: d2, D: D, years: D > 0 ? 1 / D : null };
}

var W9 = { mulberry32: mulberry32, stream: stream, separated: separated, SN: SN, line: line, cycles: cycles, block: block,
           WH: WH, which: which };
if (typeof module !== "undefined" && module.exports) module.exports = W9;
global.W9 = W9;
if (typeof document === "undefined" || !global.Deck) return;

/* ================================================================ drawing */
var NS = "http://www.w3.org/2000/svg";
function svgEl(tag, attrs, parent) {
  var e = document.createElementNS(NS, tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (parent) parent.appendChild(e);
  return e;
}
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }
function fmt(v, d) { return v.toFixed(d).replace("-", "−"); }
// Three significant figures with thousands separators: 17650 -> "17,700".
function sig3(x) {
  var p = Math.pow(10, Math.floor(Math.log(x) / Math.LN10) - 2);
  return String(Math.round(Math.round(x / p) * p)).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}
function count(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
// A locked step is dimmed and out of reach of the mouse and the keyboard.
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
// Feedback is built only from this file's own text and numbers, never from
// what a student typed, so it may carry markup.
function setFb(node, ok, html) { node.innerHTML = html; node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }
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
var INK = "#14203f", GRID = "#b9bfcc", COLORS = ["#b84f32", "#7252a6", "#166487"];
var SEG = ["1: full load", "2: part load", "3: empty hook"];
var SE_TXT = "S<sub>e</sub> = 200 MPa";

/* The damage sum for one year as a bar on a scale from 0 to 1. On a phone
   (page view) the drawing is narrower, so its text is larger on screen. */
function drawDamage(svg, b, show, narrow) {
  clear(svg);
  var VW = narrow ? 360 : 520;
  svg.setAttribute("viewBox", "0 0 " + VW + " 116");
  var X0 = 12, X1 = VW - 16, W = X1 - X0;
  svgEl("rect", { x: X0, y: 24, width: W, height: 40, fill: "#f0f3f8", stroke: GRID, "stroke-width": 1.5 }, svg);
  var x = X0;
  if (show) b.d.forEach(function (dk, k) {
    if (dk <= 0) return;
    var w = W * dk;
    svgEl("rect", { x: x, y: 24, width: w, height: 40, fill: COLORS[k] }, svg);
    if (w > 46) {
      var t = svgEl("text", { x: x + w / 2, y: 50, "font-size": 15, "font-weight": 700, "text-anchor": "middle", fill: "#fff" }, svg);
      t.textContent = fmt(dk, 3);
    }
    x += w;
  });
  svgEl("line", { x1: X1, y1: 16, x2: X1, y2: 72, stroke: INK, "stroke-width": 2, "stroke-dasharray": "6 4" }, svg);
  [[0, "0"], [0.5, "0.5"], [1, "1"]].forEach(function (q) {
    var t = svgEl("text", { x: X0 + W * q[0], y: 88, "font-size": 15, "text-anchor": q[0] === 0 ? "start" : q[0] === 1 ? "end" : "middle", fill: INK }, svg);
    t.textContent = q[1];
  });
  var cap = svgEl("text", { x: X0, y: 16, "font-size": 15, fill: INK }, svg);
  cap.textContent = show ? "Damage for one year: " + fmt(b.D, 3) + " of the life" : "Damage for one year: shown once you have it";
  var one = svgEl("text", { x: X0, y: 110, "font-size": 14, fill: "#687187" }, svg);
  one.textContent = "Dashed line: a sum of 1, where failure is predicted";
}

/* ================================================================ L25 pieces */

/* Your own duty block: the damage sum for one year, then the life. */
Deck.piece("week09-l25-block", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var table = el("table", { "class": "num" });
  var svg = svgEl("svg", { role: "img", "aria-label": "The damage sum for one year as a bar on a scale from 0 to 1, one colored part per segment" });
  var sol = el("div", { "class": "read" }); sol.hidden = true;
  [head, table, svg, sol].forEach(function (n) { fig.appendChild(n); });
  function inputRow(label, unit, id) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }); lab.innerHTML = label;
    var inp = el("input", { id: id, type: "text", inputmode: "decimal", autocomplete: "off" });
    var b = el("button", { type: "button", "class": "primary" }, "Check");
    row.appendChild(lab); row.appendChild(inp);
    if (unit) row.appendChild(el("span", { "class": "read" }, unit));
    row.appendChild(b);
    return { row: row, inp: inp, btn: b };
  }
  var s1 = inputRow("Damage per year, D =", "", api.id + "-d");
  var fb1 = el("p", { "class": "fb", "aria-live": "polite" });
  var s2 = inputRow("Life =", "years", api.id + "-life");
  var fb2 = el("p", { "class": "fb", "aria-live": "polite" });
  var step2 = el("div", { "class": "piece-step" });
  step2.appendChild(s2.row); step2.appendChild(fb2);
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another duty block");
  var badge = el("span", { "class": "badge" }, "Done");
  var tally = el("span", { "class": "small" });
  foot.appendChild(showSol); foot.appendChild(again); foot.appendChild(badge); foot.appendChild(tally);
  [s1.row, fb1, step2, foot].forEach(function (n) { ctl.appendChild(n); });
  var B;
  var D_HINT = {
    inverted: "That is the sum of N<sub>i</sub>/n<sub>i</sub>, upside down. Each segment spends n<sub>i</sub>/N<sub>i</sub>: the cycles it runs over the cycles it would last.",
    rounded: "Close, but the exponent was rounded. Use 1/b = −7.22 as given: inverting the rounded b = −0.139 gives −7.19, and with an exponent this large every N moves by a few percent.",
    percent: "That looks like a percent. Enter the damage as a fraction of the life: 0.5 is half of it.",
    life: "That is the life in years, 1/D. Enter the damage for one year first: the sum of n<sub>i</sub>/N<sub>i</sub>.",
    drop0: "That leaves out the full-load segment. Every segment above " + SE_TXT + " adds its own n<sub>i</sub>/N<sub>i</sub>.",
    drop1: "That leaves out the part-load segment. Every segment above " + SE_TXT + " adds its own n<sub>i</sub>/N<sub>i</sub>.",
    drop2: "That leaves out the empty-hook segment. Its stress is above " + SE_TXT + ", so its life is finite and it costs damage.",
    below: "The empty-hook segment runs below " + SE_TXT + ": in this model its life is infinite and it costs nothing. The S-N line stops at S<sub>e</sub>."
  };
  var HUGE = "A sum that large means some N came out tiny. Check the exponent: N = (&sigma;<sub>a</sub>/a)<sup>1/b</sup> with 1/b = −7.22, so every N lies between 10<sup>3</sup> and 10<sup>6</sup> cycles.";
  var L_HINT = {
    damage: "That is the damage for one year. The life is its reciprocal, 1/D.",
    left: "That is the fraction of the life left after one year. The life in years is 1/D."
  };
  function mistakes(map, hints) { return Object.keys(map).map(function (k) { return { value: map[k], hint: hints[k], kind: k }; }); }
  function revealed() { return !!((st.dd && st.dd.ok) || st.shown); }
  function fillTable() {
    var show = revealed();
    var rows = "<thead><tr><th>Segment</th><th>&sigma;<sub>a</sub> (MPa)</th><th>n<sub>i</sub> per year</th><th>N<sub>i</sub></th><th>n<sub>i</sub>/N<sub>i</sub></th></tr></thead><tbody>";
    for (var k = 0; k < 3; k++) {
      var Nk = B.N[k] === null ? "infinite" : sig3(B.N[k]);
      rows += "<tr><td>" + SEG[k] + "</td><td>" + B.s[k] + "</td><td>" + count(B.n[k]) + "</td><td>" + (show ? Nk : "?") +
        "</td><td>" + (show ? (B.N[k] === null ? "0" : fmt(B.d[k], 3)) : "?") + "</td></tr>";
    }
    table.innerHTML = rows + "</tbody>";
    drawDamage(svg, B, show, api.pages());
  }
  function setup() {
    var p = api.problem();
    B = block(p);
    if (st.problem !== p) { st.problem = p; st.dd = null; st.life = null; st.tries = 0; st.shown = false; api.save(); }
    head.innerHTML = "Problem " + p + ": one year of service of your crane axle, every revolution a fully reversed bending cycle. " +
      "The S-N line: a = 1356 MPa, 1/b = −7.22, " + SE_TXT + ".";
    s1.inp.value = st.dd ? st.dd.text : ""; s2.inp.value = st.life ? st.life.text : "";
    setFb(fb1, st.dd ? st.dd.ok : null, st.dd ? st.dd.fb : "");
    setFb(fb2, st.life ? st.life.ok : null, st.life ? st.life.fb : "");
    lock(step2, !(st.dd && st.dd.ok));
    sol.hidden = true; sol.innerHTML = "";
    if (st.shown) solution();
    showSol.disabled = !(st.tries > 0);
    tally.textContent = "Solved so far: " + (st.solved || 0) + ".";
    fillTable();
  }
  s1.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s1.inp.value);
    var r = isFinite(v) && v >= 1000 ? { ok: false, hint: HUGE } :
      Deck.classify(v, B.D, mistakes(B.mistakesD, D_HINT), {
        units: "Off by a factor of 1000. The damage sum has no units: it is a fraction of the life.",
        sign: "Each n<sub>i</sub>/N<sub>i</sub> is a positive fraction, so the sum is positive.",
        generic: "Not yet. For each segment above " + SE_TXT + ", find N<sub>i</sub> = (&sigma;<sub>a</sub>/a)<sup>1/b</sup>, then add n<sub>i</sub>/N<sub>i</sub> over the segments."
      });
    var text = r.ok ? "Right: D = " + fmt(B.D, 3) + " for one year, " +
      (B.N[2] === null ? "with nothing from the empty hook, which runs below S<sub>e</sub>." : "including the empty hook, which runs above S<sub>e</sub>.") : r.hint;
    st.dd = { text: s1.inp.value, ok: r.ok, fb: text }; st.tries = (st.tries || 0) + 1; api.save();
    setFb(fb1, r.ok, text);
    lock(step2, !r.ok);
    showSol.disabled = false;
    fillTable();
    if (r.ok) s2.inp.focus();
  });
  s2.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s2.inp.value);
    var r = Deck.classify(v, B.life, mistakes(B.mistakesLife, L_HINT), {
      sign: "A life is a positive number of years.",
      generic: "The life in years is 1 divided by the damage for one year."
    });
    var text = r.ok ? "Right: the axle lasts " + fmt(B.life, 2) + " years, so failure is predicted partway through year " +
      Math.ceil(B.life) + "." : r.hint;
    st.life = { text: s2.inp.value, ok: r.ok, fb: text }; st.tries = (st.tries || 0) + 1;
    if (r.ok) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb2, r.ok, text);
    tally.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  [s1, s2].forEach(function (s) { s.inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); s.btn.click(); } }); });
  function solution() {
    var lines = [], terms = [], k;
    for (k = 0; k < 3; k++) {
      if (B.N[k] === null) {
        lines.push("Segment " + (k + 1) + ": " + B.s[k] + " MPa is below " + SE_TXT + ", so N<sub>i</sub> is infinite and n<sub>i</sub>/N<sub>i</sub> = 0.");
      } else {
        lines.push("Segment " + (k + 1) + ": N<sub>i</sub> = (" + B.s[k] + "/1356)<sup>−7.22</sup> = " + sig3(B.N[k]) +
          ", so n<sub>i</sub>/N<sub>i</sub> = " + count(B.n[k]) + "/" + sig3(B.N[k]) + " = " + fmt(B.d[k], 3) + ".");
        terms.push(fmt(B.d[k], 3));
      }
    }
    lines.push("D = " + terms.join(" + ") + " = " + fmt(B.D, 3) + " for one year.");
    lines.push("Life = 1/D = 1/" + fmt(B.D, 3) + " = " + fmt(B.life, 2) + " years: failure is predicted partway through year " + Math.ceil(B.life) + ".");
    sol.innerHTML = lines.map(function (t, i) { return (i + 1) + ". " + t; }).join("<br>");
    sol.hidden = false;
  }
  showSol.addEventListener("click", function () { st.shown = true; api.save(); solution(); fillTable(); });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); s1.inp.focus(); });
  setup();
});


/* Which change buys more life: choose first, then the sliders unlock. The
   slide's own inline script draws the bar and the readout from the same
   sliders; this piece gates them and judges the choice once both changes
   have been tried. */
Deck.piece("week09-l25-which", function (api) {
  var ctl = api.slot("controls"), st = api.state;
  var box = api.slot("sliders");
  var n1 = api.el.querySelector("#mb-n1"), s2 = api.el.querySelector("#mb-s2");
  var ask = el("p", { "class": "read" }, "Which buys more life?");
  var pred = choiceGroup(api.id + "-pred", [["lifts", "Halve the full-load revolutions"], ["stress", "Lower the half-load stress to 230 MPa"]],
    st.prediction, function (v) { st.prediction = v; api.save(); unlock(); update(); });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  [ask, pred, fb].forEach(function (n) { ctl.appendChild(n); });
  // Restore the sliders before the slide's own script first draws them.
  if (st.n1 !== undefined) n1.value = String(st.n1);
  if (st.s2 !== undefined) s2.value = String(st.s2);
  function unlock() { lock(box, !st.prediction); n1.disabled = s2.disabled = !st.prediction; }
  function update() {
    var n = parseInt(n1.value, 10), s = parseInt(s2.value, 10);
    if (st.prediction) {
      if (n === 2500 && s === 260) st.lifts = true;
      if (n === 5000 && s === 230) st.stress = true;
    }
    if (!st.prediction) { setFb(fb, null, "Choose an answer to unlock the sliders."); return; }
    if (st.lifts && st.stress) {
      var half = which(2500, 260), cool = which(5000, 230), base = which(5000, 260);
      var right = st.prediction === "stress";
      setFb(fb, right, (right ? "As you predicted: the lower stress buys more, " : "You chose half the full-load revolutions. The lower stress buys more: ") +
        fmt(cool.years, 2) + " years against " + fmt(half.years, 2) + ". Halving the full-load revolutions takes " + fmt(base.d1 - half.d1, 3) +
        " off each year's damage; the lower stress takes " + fmt(base.d2 - cool.d2, 3) + " off.");
      api.done();
      return;
    }
    var todo = [];
    if (!st.lifts) todo.push("half the full-load revolutions (2500 a year, the half-load stress at 260 MPa)");
    if (!st.stress) todo.push("the lower half-load stress (230 MPa, 5000 full-load revolutions a year)");
    setFb(fb, null, "Now try " + todo.join(", then ") + ", and compare the years.");
  }
  [n1, s2].forEach(function (i) {
    i.addEventListener("input", function () { st.n1 = parseInt(n1.value, 10); st.s2 = parseInt(s2.value, 10); update(); api.save(); });
  });
  unlock(); update();
});

})(typeof window !== "undefined" ? window : globalThis);
