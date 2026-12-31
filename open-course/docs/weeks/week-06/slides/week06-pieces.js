/* Week 6 interactive pieces for the L15 and L16 presentations.

   The top half is pure arithmetic with no page access: the seeded problem
   generators, the fixed piece's values and the answer checks.
   checks/check_week06.py runs it under Node for every problem number, 0 to
   9999, and compares each result with checks/week06_pieces_ref.py. The bottom
   half draws the pieces and wires them to ../../../assets/deck/deck.js, which
   saves their state in the browser.

   Units inside the generators: N, mm, MPa (N/mm^2), degrees C. Shown in kN,
   mm and MPa. No Math.pow anywhere a number is compared with Python: powers
   are written as products so both languages round the same way. */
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
var SALT = { thrust: 0x7E57, rank: 0x5A9C };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
// True when every pair differs by at least pct percent of the larger.
function separated(values, pct) {
  for (var i = 0; i < values.length; i++) for (var j = i + 1; j < values.length; j++) {
    if (100 * Math.abs(values[i] - values[j]) < pct * Math.max(Math.abs(values[i]), Math.abs(values[j]))) return false;
  }
  return true;
}
function values(o) { return Object.keys(o).map(function (k) { return o[k]; }); }

/* Piece: a shaft held axially at both bearings, warmer than its housing.
   L15 Example 1's relations: free growth delta = alpha dT l, shaft stiffness
   k_s = A E / l, rigid-housing thrust E alpha dT A, and the shaft and housing
   as springs in series, F = delta / (1/k_s + 1/k_h). alpha and E are the
   values L15 states. */
var ALPHA = 12e-6, E_STEEL = 207000;          // per degree C; MPa
function thrustValues(d, l, dT, kh) {         // mm, mm, degrees C, N/mm
  var A = Math.PI * d * d / 4;                // mm^2
  var delta = ALPHA * dT * l;                 // mm
  var ks = A * E_STEEL / l;                   // N/mm
  var Frig = E_STEEL * ALPHA * dT * A;        // N
  var F = delta / (1 / ks + 1 / kh);          // N
  var lm = l / 1000;
  return {
    A: A, delta: delta, ks: ks, Frig: Frig, F: F,
    // Wrong rigid-housing thrusts, N.
    rig: { radius: E_STEEL * ALPHA * dT * (Math.PI * d * d),
           quarter: E_STEEL * ALPHA * dT * (Math.PI * (d / 2) * (d / 2) / 4),
           stress: E_STEEL * ALPHA * dT * 1000 },
    // Wrong thrusts with the real housing, N.
    real: { rigid: Frig, parallel: delta * (ks + kh), housing: delta * kh,
            radius: delta / (1 / (4 * ks) + 1 / kh),
            meters: (ALPHA * dT * lm) / (1 / (A * E_STEEL / lm) + 1 / kh) }
  };
}
function thrust(p) {
  var r = stream(p, "thrust");
  for (var tries = 1; tries < 200; tries++) {
    var d = pick(r, [25, 30, 35, 40]);
    var l = pick(r, [300, 350, 400, 450, 500, 550, 600]);
    var dT = pick(r, [10, 15, 20, 25, 30, 35, 40]);
    var kh = 1000 * pick(r, [50, 75, 100, 150, 200]);
    if (d === 40 && l === 400 && dT === 30 && kh === 100000) continue;   // L15 Example 1 itself
    var v = thrustValues(d, l, dT, kh);
    var a = [v.Frig].concat(values(v.rig), [v.Frig * 1000, v.Frig / 1000]);
    var b = [v.F].concat(values(v.real), [v.F * 1000, v.F / 1000]);
    if (separated(a, 3) && separated(b, 3)) {
      var kN = function (o) { var out = {}; Object.keys(o).forEach(function (k) { out[k] = o[k] / 1000; }); return out; };
      return {
        problem: p, tries: tries, d: d, l: l, dT: dT, kh: kh,
        A: v.A, delta: v.delta, ks: v.ks,
        Frig: v.Frig / 1000, F: v.F / 1000,               // kN
        sigRig: -E_STEEL * ALPHA * dT, sig: -v.F / v.A,  // MPa
        stretch: v.F / kh, squeeze: v.F / v.ks,           // mm
        mistakesRig: kN(v.rig), mistakesF: kN(v.real)
      };
    }
  }
  throw new Error("thrust: no problem for " + p);
}

/* Piece: a steel ball at depth. Water pressure p = rho g h acts equally from
   every side; an optional pull adds a tensile stress along one axis. The von
   Mises stress is Shigley Eq. (5-12). rho, g and S_y are the values L16
   states. */
var RHO = 1025, G = 9.81, SY = 370;              // kg/m^3, m/s^2, MPa
function ball(hkm, pull) {                       // depth in km, pull in MPa
  var p = RHO * G * (hkm * 1000) / 1e6;          // MPa
  var s1 = pull - p, s2 = -p, s3 = -p;
  var vm = Math.sqrt(((s1 - s2) * (s1 - s2) + (s2 - s3) * (s2 - s3) + (s3 - s1) * (s3 - s1)) / 2);
  return { p: p, s1: s1, s2: s2, s3: s3, vm: vm, n: vm > 0 ? SY / vm : null };
}

/* Piece: rank three plane stress states by von Mises stress, Shigley
   Eq. (5-15). Each state is a different kind, drawn in whole MPa: uniaxial,
   pure shear, equal-sign biaxial, opposite-sign biaxial, or tension with
   shear. A problem is kept when the three von Mises stresses differ by at
   least 8 percent (one right order) and ranking by the largest stress
   component gives a different order. */
var RANK_KINDS = ["uni", "shear", "same", "opp", "tshear"];
function rankState(kind, r) {                    // [sigma_x, sigma_y, tau_xy], MPa
  if (kind === "uni") { var a = 10 * (6 + r() % 11); return [r() % 3 === 0 ? -a : a, 0, 0]; }
  if (kind === "shear") return [0, 0, 10 * (4 + r() % 7)];
  if (kind === "same") { var b = 10 * (8 + r() % 9); return [b, 10 * (4 + r() % (b / 10 - 3)), 0]; }
  if (kind === "opp") return [10 * (4 + r() % 9), -10 * (4 + r() % 9), 0];
  return [10 * (4 + r() % 9), 0, 10 * (2 + r() % 7)];
}
function vonMises(sx, sy, txy) { return Math.sqrt(sx * sx - sx * sy + sy * sy + 3 * txy * txy); }
function sigma1(sx, sy, txy) { var h = (sx - sy) / 2; return (sx + sy) / 2 + Math.sqrt(h * h + txy * txy); }
function orderBy(v) { return [0, 1, 2].sort(function (i, j) { return v[j] - v[i]; }); }
function rank(p) {
  var r = stream(p, "rank");
  for (var tries = 1; tries < 200; tries++) {
    var rem = RANK_KINDS.slice(), kinds = [];
    for (var i = 0; i < 3; i++) kinds.push(rem.splice(r() % rem.length, 1)[0]);
    var states = kinds.map(function (k) { return rankState(k, r); });
    var vm = states.map(function (q) { return vonMises(q[0], q[1], q[2]); });
    var big = states.map(function (q) { return Math.max(Math.abs(q[0]), Math.abs(q[1]), Math.abs(q[2])); });
    var s1 = states.map(function (q) { return sigma1(q[0], q[1], q[2]); });
    var bigDistinct = big[0] !== big[1] && big[0] !== big[2] && big[1] !== big[2];
    if (separated(vm, 8) && bigDistinct && orderBy(big).join() !== orderBy(vm).join()) {
      var s1Distinct = Math.abs(s1[0] - s1[1]) >= 1 && Math.abs(s1[0] - s1[2]) >= 1 && Math.abs(s1[1] - s1[2]) >= 1;
      return { problem: p, tries: tries, kinds: kinds, states: states, vm: vm, big: big, s1: s1,
               order: orderBy(vm), bigOrder: orderBy(big), s1Order: s1Distinct ? orderBy(s1) : null };
    }
  }
  throw new Error("rank: no problem for " + p);
}

var W6 = { mulberry32: mulberry32, stream: stream, thrustValues: thrustValues, thrust: thrust, ball: ball,
           rank: rank, vonMises: vonMises, ALPHA: ALPHA, E_STEEL: E_STEEL, RHO: RHO, G: G, SY: SY };
if (typeof module !== "undefined" && module.exports) module.exports = W6;
global.W6 = W6;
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
// Three significant figures, for readouts and worked solutions.
function sig3(v) { var a = Math.abs(v); return fmt(v, a >= 100 ? 0 : a >= 10 ? 1 : a >= 1 ? 2 : a >= 0.1 ? 3 : 4); }
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
function text(svg, x, y, s, attrs) {
  var t = svgEl("text", Object.assign({ x: x, y: y, "font-size": 16, fill: INK }, attrs || {}), svg);
  t.textContent = s;
  return t;
}
/* SVG text with subscripts: parts alternate plain text and subscript, as in
   ["σ", "1", " = 0"]. */
function label(svg, x, y, parts, attrs) {
  var t = svgEl("text", Object.assign({ x: x, y: y, "font-size": 16, fill: INK }, attrs || {}), svg);
  var down = false;
  parts.forEach(function (s, i) {
    var sub = i % 2 === 1;
    if (!s) return;
    var ts = svgEl("tspan", sub ? { dy: down ? 0 : 5, "font-size": "0.75em" } : (down ? { dy: -5 } : {}), t);
    ts.textContent = s;
    down = sub;
  });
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
// Feedback and solutions are built only from this file's own text and numbers,
// never from what a student typed, so they may carry subscript markup.
function rich(s) {
  return String(s).replace(/\bk_([sh])\b/g, "k<sub>$1</sub>").replace(/\bF_rigid\b/g, "F<sub>rigid</sub>")
    .replace(/\bsigma_([123])\b/g, "σ<sub>$1</sub>").replace(/\bS_y\b/g, "S<sub>y</sub>");
}
// A locked step is dimmed and out of reach of the mouse and the keyboard.
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
function setFb(node, ok, s) { node.innerHTML = rich(s); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }
function mistakes(map, hints) { return Object.keys(map).map(function (k) { return { value: map[k], hint: hints[k], kind: k }; }); }

/* ================================================================ L15 piece */

/* The shaft and its housing, with the problem's numbers; once the thrust is
   right, a bar showing how the free growth splits between the two. */
function drawShaft(svg, P, solved, narrow) {
  clear(svg);
  var W = narrow ? 360 : 520, m = narrow ? 14 : 30, fs = narrow ? 15 : 16;
  var H = solved ? (narrow ? 330 : 300) : (narrow ? 220 : 200);
  svg.setAttribute("viewBox", "0 0 " + W + " " + H);
  var xa = m + (narrow ? 40 : 60), xb = W - m - (narrow ? 40 : 60);   // bearing centers
  // Housing: a frame with a bearing seat at each end.
  svgEl("rect", { x: m, y: 40, width: W - 2 * m, height: 100, rx: 8, fill: "#f0f3f8", stroke: MUTED, "stroke-width": 2 }, svg);
  svgEl("rect", { x: m + 40, y: 60, width: W - 2 * m - 80, height: 60, fill: "#fff", stroke: "none" }, svg);
  [xa, xb].forEach(function (x) {
    svgEl("rect", { x: x - 14, y: 56, width: 28, height: 68, rx: 4, fill: "#d8dde8", stroke: INK, "stroke-width": 1.6 }, svg);
  });
  // Shaft, through both bearings.
  svgEl("rect", { x: m + 16, y: 80, width: W - 2 * m - 32, height: 20, rx: 3, fill: "#c9d4e6", stroke: INK, "stroke-width": 1.8 }, svg);
  // Dimension l between the bearing centers.
  svgEl("line", { x1: xa, y1: 166, x2: xb, y2: 166, stroke: INK, "stroke-width": 1.4 }, svg);
  svgEl("line", { x1: xa, y1: 156, x2: xa, y2: 176, stroke: INK, "stroke-width": 1.4 }, svg);
  svgEl("line", { x1: xb, y1: 156, x2: xb, y2: 176, stroke: INK, "stroke-width": 1.4 }, svg);
  text(svg, W / 2, 160, "l = " + P.l + " mm", { "text-anchor": "middle", "font-size": fs });
  text(svg, W / 2, 28, "d = " + P.d + " mm, " + P.dT + " °C warmer than the housing", { "text-anchor": "middle", "font-size": fs });
  label(svg, W / 2, 196, ["housing: k", "h", " = " + P.kh / 1000 + " kN/mm along the axis"], { "text-anchor": "middle", fill: MUTED, "font-size": fs - 1 });
  if (!solved) return;
  // The free growth, split: the housing stretches F/k_h, the shaft is squeezed back F/k_s.
  var x0 = m, BW = W - 2 * m, y = narrow ? 250 : 236, sh = BW * P.stretch / P.delta;
  text(svg, x0, y - 12, "Free growth " + sig3(P.delta) + " mm, shared:", { "font-size": fs - 1 });
  svgEl("rect", { x: x0, y: y, width: sh, height: 22, fill: RED, "fill-opacity": 0.7 }, svg);
  svgEl("rect", { x: x0 + sh, y: y, width: BW - sh, height: 22, fill: BLUE, "fill-opacity": 0.7 }, svg);
  if (narrow) {
    text(svg, x0, y + 44, "housing stretches " + sig3(P.stretch) + " mm", { fill: RED, "font-size": fs - 1 });
    text(svg, x0, y + 66, "shaft squeezed back " + sig3(P.squeeze) + " mm", { fill: BLUE, "font-size": fs - 1 });
  } else {
    text(svg, x0, y + 42, "housing stretches " + sig3(P.stretch) + " mm", { fill: RED, "font-size": 15 });
    text(svg, x0 + BW, y + 42, "shaft squeezed back " + sig3(P.squeeze) + " mm", { fill: BLUE, "font-size": 15, "text-anchor": "end" });
  }
}

Deck.piece("week06-l15-thrust", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img", "aria-label": "Sketch of the shaft in its two bearings and housing, with its diameter, bearing spacing, temperature rise and housing stiffness" });
  function inputRow(label, unit, id) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }); lab.innerHTML = label;
    var inp = el("input", { id: id, type: "text", inputmode: "decimal", autocomplete: "off" });
    var u = el("span", { "class": "read" }, unit);
    var b = el("button", { type: "button", "class": "primary" }, "Check");
    row.appendChild(lab); row.appendChild(inp); row.appendChild(u); row.appendChild(b);
    return { row: row, inp: inp, btn: b };
  }
  var t1 = el("p", { "class": "read" }, "1. With a rigid housing:");
  var s1 = inputRow("F<sub>rigid</sub> =", "kN", api.id + "-rig");
  var fb1 = el("p", { "class": "fb", "aria-live": "polite" });
  var t2 = el("p", { "class": "read" }, "2. With the housing given:");
  var s2 = inputRow("F =", "kN", api.id + "-f");
  var fb2 = el("p", { "class": "fb", "aria-live": "polite" });
  var step2 = el("div", { "class": "piece-step" });
  [t2, s2.row, fb2].forEach(function (n) { step2.appendChild(n); });
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another shaft");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  foot.appendChild(showSol); foot.appendChild(again); foot.appendChild(badge); foot.appendChild(count);
  var sol = el("div", { "class": "read" }); sol.hidden = true;
  svg.style.flex = "none";
  [s1.inp, s2.inp].forEach(function (i) { i.style.width = "5.5em"; });
  [head, svg, sol].forEach(function (n) { fig.appendChild(n); });
  [t1, s1.row, fb1, step2, foot].forEach(function (n) { ctl.appendChild(n); });
  var P, narrow = api.pages();
  // In slide view the sketch is capped so the worked solution fits under it.
  function draw() { narrow = api.pages(); svg.style.maxHeight = narrow ? "" : "250px"; drawShaft(svg, P, !!(st.f && st.f.ok), narrow); }
  addEventListener("resize", function () { if (api.pages() !== narrow) draw(); });
  var RIG_HINT = {
    radius: "That area is 4 times too large: it uses the diameter as the radius. A = πd²/4.",
    quarter: "That area is a quarter of the right one: it puts the radius into πd²/4. Use the diameter there, or πr² with the radius.",
    stress: "That is the stress EαΔT in MPa. The thrust is that stress times the shaft's area."
  };
  var F_HINT = {
    rigid: "That is the rigid-housing thrust. This housing gives, so it and the shaft share the free growth as springs in series.",
    parallel: "That adds the stiffnesses, as for springs side by side. The same force passes through the shaft and the housing, so their flexibilities add: δ = F/k_s + F/k_h.",
    housing: "That is δ times k_h alone: the shaft's own squeeze, F/k_s, is missing. Both springs give under the same force.",
    radius: "Check the shaft's area in k_s = AE/l: A = πd²/4, with the diameter.",
    meters: "A length went in as meters. With forces in N and stiffnesses in N/mm, keep every length in mm: in δ = αΔTl and in k_s = AE/l."
  };
  function setup() {
    var p = api.problem();
    P = thrust(p);
    if (st.problem !== p) { st.problem = p; st.rig = null; st.f = null; api.save(); }
    head.innerHTML = "Problem " + p + ": a steel shaft, d = " + P.d + " mm, runs in two bearings l = " + P.l +
      " mm apart, both holding it axially. It runs " + P.dT + " °C warmer than its housing, which, with the covers and bearings, acts as a spring of k<sub>h</sub> = " +
      P.kh / 1000 + " kN/mm along the axis. α = 12 × 10<sup>−6</sup> per °C, E = 207 GPa. No preload at assembly.";
    s1.inp.value = st.rig ? st.rig.text : ""; s2.inp.value = st.f ? st.f.text : "";
    setFb(fb1, st.rig ? st.rig.ok : null, st.rig ? st.rig.fb : "");
    setFb(fb2, st.f ? st.f.ok : null, st.f ? st.f.fb : "");
    lock(step2, !(st.rig && st.rig.ok));
    draw();
    sol.hidden = true; sol.textContent = "";
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  s1.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s1.inp.value);
    var r = Deck.classify(v, P.Frig, mistakes(P.mistakesRig, RIG_HINT), {
      units: "Off by a factor of 1000: give the thrust in kN (1 kN = 1000 N), with E in MPa and A in mm².",
      sign: "Give the size of the thrust, a positive number of kN; the shaft is in compression.",
      generic: "Held rigidly, the shaft cannot grow: σ = −EαΔT, whatever its length, and the thrust is that stress times A."
    });
    var t = r.ok ? "Right: F_rigid = EαΔT A = " + sig3(P.Frig) + " kN, an upper bound for any housing." : r.hint;
    st.rig = { text: s1.inp.value, ok: r.ok, fb: t }; api.save();
    setFb(fb1, r.ok, t);
    lock(step2, !r.ok);
    if (r.ok) s2.inp.focus();
  });
  s2.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s2.inp.value);
    var r = Deck.classify(v, P.F, mistakes(P.mistakesF, F_HINT), {
      units: "Off by a factor of 1000: give the thrust in kN, with every length in mm and k in N/mm.",
      sign: "Give the size of the thrust, a positive number of kN.",
      generic: "Share the free growth: δ = αΔTl = F/k_s + F/k_h, with k_s = AE/l. Solve for F."
    });
    var t = r.ok ? "Right: F = " + sig3(P.F) + " kN, " + fmt(100 * P.F / P.Frig, 0) + " percent of the rigid-housing value. The housing stretches " +
      sig3(P.stretch) + " mm of the " + sig3(P.delta) + " mm free growth." : r.hint;
    var first = r.ok && !(st.f && st.f.ok);
    st.f = { text: s2.inp.value, ok: r.ok, fb: t };
    if (first) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb2, r.ok, t);
    draw();
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  [s1, s2].forEach(function (s) { s.inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); s.btn.click(); } }); });
  showSol.addEventListener("click", function () {
    sol.hidden = false;
    sol.innerHTML = rich("1. Free growth: δ = αΔTl = (12 × 10<sup>−6</sup>)(" + P.dT + ")(" + P.l + ") = " + sig3(P.delta) + " mm. " +
      "2. Area: A = π(" + P.d + ")²/4 = " + fmt(P.A, 1) + " mm². Rigid housing: σ = −EαΔT = −" + fmt(-P.sigRig, 1) +
      " MPa, so F_rigid = " + fmt(-P.sigRig, 1) + " × " + fmt(P.A, 1) + " = " + fmt(1000 * P.Frig, 0) + " N = " + sig3(P.Frig) + " kN. " +
      "3. Shaft stiffness: k_s = AE/l = (" + fmt(P.A, 1) + ")(207 000)/" + P.l + " = " + fmt(P.ks / 1000, 1) + " kN/mm. " +
      "4. Springs in series: F = δ/(1/k_s + 1/k_h) = " + sig3(P.delta) + "/(1/" + fmt(P.ks, 0) + " + 1/" + P.kh + ") = " + fmt(1000 * P.F, 0) + " N = " + sig3(P.F) +
      " kN, and σ = −F/A = " + sig3(P.sig) + " MPa. 5. Check: the housing stretches F/k_h = " + sig3(P.stretch) +
      " mm and the shaft is squeezed F/k_s = " + sig3(P.squeeze) + " mm, which add to the free growth.");
    if (api.pages() && sol.scrollIntoView) sol.scrollIntoView({ block: "nearest" });
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); s1.inp.focus(); });
  setup();
});

/* ================================================================ L16 piece */

/* The ball under pressure (left) and its Mohr's circles (right). */
function drawBall(svg, b, pull, narrow) {
  clear(svg);
  // Slide view: the ball at the left and the circles at the right. Page view:
  // the ball above the circles, so the text stays legible on a phone.
  var W = narrow ? 400 : 640, H = narrow ? 590 : 360;
  svg.setAttribute("viewBox", "0 0 " + W + " " + H);
  var cx = narrow ? 200 : 120, cy = narrow ? 130 : 170, R = 56;
  // Pressure arrows from every side, longer with depth (110.6 MPa draws 46 px).
  var len = 6 + 40 * b.p / 110.6;
  for (var k = 0; k < 12; k++) {
    var a = k * Math.PI / 6, ux = Math.cos(a), uy = Math.sin(a);
    var x1 = cx + ux * (R + 8 + len), y1 = cy + uy * (R + 8 + len), x2 = cx + ux * (R + 6), y2 = cy + uy * (R + 6);
    svgEl("line", { x1: x1, y1: y1, x2: x2, y2: y2, stroke: BLUE, "stroke-width": 3 }, svg);
    svgEl("path", { d: "M" + x2 + " " + y2 + " l" + (ux * 9 - uy * 5) + " " + (uy * 9 + ux * 5) + " l" + (uy * 10) + " " + (-ux * 10) + " Z", fill: BLUE }, svg);
  }
  svgEl("circle", { cx: cx, cy: cy, r: R, fill: "#c9d4e6", stroke: INK, "stroke-width": 2 }, svg);
  if (pull > 0) {
    // The added pull, along one axis, outward on both sides.
    var pl = 10 + 50 * pull / 400;
    [-1, 1].forEach(function (sgn) {
      var xa = cx + sgn * (R - 4), xb = cx + sgn * (R - 4 + pl);
      svgEl("line", { x1: xa, y1: cy, x2: xb, y2: cy, stroke: RED, "stroke-width": 5 }, svg);
      svgEl("path", { d: "M" + (xb + sgn * 12) + " " + cy + " l" + (-sgn * 14) + " -8 v16 Z", fill: RED }, svg);
    });
  }
  var ty = narrow ? cy + 128 : 322;
  text(svg, cx, ty, "p = " + fmt(b.p, 1) + " MPa from every side", { "text-anchor": "middle", fill: BLUE, "font-size": 16 });
  if (pull > 0) text(svg, cx, ty + 22, "plus a " + pull + " MPa pull", { "text-anchor": "middle", fill: RED, "font-size": 16 });
  // Mohr's circles: sigma from -150 to 450 MPa.
  var X0 = narrow ? 14 : 252, X1 = narrow ? 386 : 632, Y = narrow ? 440 : 200;
  var S = (X1 - X0) / 600;
  function px(sv) { return X0 + S * (sv + 150); }
  svgEl("line", { x1: X0, y1: Y, x2: X1, y2: Y, stroke: GRID, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: px(0), y1: Y - 140, x2: px(0), y2: Y + 140, stroke: GRID, "stroke-width": 1.5 }, svg);
  text(svg, X1 - 4, Y + 20, "σ", { "text-anchor": "end", fill: MUTED });
  text(svg, px(0) + 6, Y - 126, "τ", { fill: MUTED });
  // Dashed: the largest circle before yielding, from the same sigma_3.
  svgEl("circle", { cx: px(b.s3 + SY / 2), cy: Y, r: S * SY / 2, fill: "none", stroke: VIOLET, "stroke-width": 1.8, "stroke-dasharray": "6 5" }, svg);
  label(svg, px(b.s3 + SY) - 4, Y + 20, ["S", "y", " circle"], { "text-anchor": "end", fill: VIOLET, "font-size": 14 });
  if (pull > 0) svgEl("circle", { cx: px((b.s1 + b.s3) / 2), cy: Y, r: S * (b.s1 - b.s3) / 2, fill: RED, "fill-opacity": 0.12, stroke: RED, "stroke-width": 3 }, svg);
  svgEl("circle", { cx: px(b.s3), cy: Y, r: 6, fill: BLUE }, svg);
  if (pull > 0) {
    svgEl("circle", { cx: px(b.s1), cy: Y, r: 6, fill: RED }, svg);
    label(svg, px(b.s1) + 8, Y - 10, ["σ", "1"], { fill: RED });
    label(svg, px(b.s3) + 10, Y + 26, ["σ", "2", " = σ", "3"], { fill: BLUE });
  } else {
    label(svg, px(b.s3) + 10, Y + 26, ["σ", "1", " = σ", "2", " = σ", "3"], { fill: BLUE });
  }
}

Deck.piece("week06-l16-ball", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var svg = svgEl("svg", { role: "img", "aria-label": "A steel ball pressed equally from every side by the water, and the Mohr's circles of its stress state" });
  svg.style.flex = "none";
  var read = el("p", { "class": "read" });
  fig.appendChild(svg); fig.appendChild(read);
  var narrow = api.pages();
  addEventListener("resize", function () { if (api.pages() !== narrow) update(); });
  var ask = el("p", { "class": "read" }, "At 11 km down, the steel ball:");
  var pred = choiceGroup(api.id + "-pred", [["yes", "yields"], ["no", "does not yield"], ["depends", "depends on the steel"]], st.prediction, function (v) {
    st.prediction = v; api.save(); unlock(); update();
  });
  function slider(label, id, max, value, unit) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }, label);
    var inp = el("input", { id: id, type: "range", min: "0", max: String(max), step: "1", value: String(value) });
    var out = el("output", { "for": id });
    row.appendChild(lab); row.appendChild(inp); row.appendChild(out);
    return { row: row, inp: inp, out: out };
  }
  var depth = slider("Depth:", api.id + "-h", 22, st.h || 0);
  var pull = slider("Pull along one axis:", api.id + "-pull", 40, st.pull || 0);
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  [ask, pred, depth.row, pull.row, fb].forEach(function (n) { ctl.appendChild(n); });
  function unlock() {
    lock(depth.row, !st.prediction);
    depth.inp.disabled = !st.prediction;
    var open = !!st.verdict;
    lock(pull.row, !open);
    pull.inp.disabled = !open;
  }
  function update() {
    var hkm = parseInt(depth.inp.value, 10) / 2, pu = 10 * parseInt(pull.inp.value, 10);
    var b = ball(hkm, pu);
    depth.out.textContent = fmt(hkm, 1) + " km";
    pull.out.textContent = pu + " MPa";
    narrow = api.pages();
    drawBall(svg, b, pu, narrow);
    if (!st.prediction) {
      read.textContent = "";
      setFb(fb, null, "Choose an answer to unlock the depth slider.");
      return;
    }
    var states = pu > 0
      ? "sigma_1 = " + fmt(b.s1, 1) + " MPa and sigma_2 = sigma_3 = " + fmt(b.s3, 1) + " MPa"
      : "sigma_1 = sigma_2 = sigma_3 = " + fmt(b.s3, 1) + " MPa";
    var atYield = b.vm >= SY - 1e-9;
    var verdict = b.vm === 0 ? "no yielding is predicted" : atYield ? "yielding is predicted, since \u03c3\u2032 has reached S_y = 370 MPa"
      : "n = S_y/\u03c3\u2032 = 370/" + fmt(b.vm, 0) + " = " + fmt(b.n, 2);
    read.innerHTML = rich("Depth " + fmt(hkm, 1) + " km: water pressure p = "  + fmt(b.p, 1) + " MPa. " + states + ", so \u03c3\u2032 = " +
      fmt(b.vm, 1) + " MPa: " + verdict + ".");
    if (hkm === 11 && pu === 0) {
      var right = st.prediction === "no";
      var said = { yes: "You predicted it yields. It does not, ", depends: "You predicted it depends on the steel. It does not yield, ",
                   no: "As you predicted, it does not yield, " }[st.prediction];
      setFb(fb, right, said + "at 11 km or any depth, for any steel. All three principal stresses are " + fmt(b.s3, 1) +
        " MPa, every difference in Eq. (5-12) is zero, and \u03c3\u2032 = 0. Now add a pull along one axis.");
      if (!st.verdict) { st.verdict = true; api.save(); unlock(); }
      api.done();
    } else if (pu > 0) {
      setFb(fb, null, "\u03c3\u2032 = " + fmt(b.vm, 0) + " MPa, the pull itself, at any depth: the pressure adds the same amount to all three principal stresses and drops out of their differences.");
    } else {
      setFb(fb, null, st.verdict ? "With no pull, \u03c3\u2032 = 0 at every depth." : "Lower the ball to 11 km.");
    }
  }
  depth.inp.addEventListener("input", function () { st.h = parseInt(depth.inp.value, 10); api.save(); update(); });
  pull.inp.addEventListener("input", function () { st.pull = parseInt(pull.inp.value, 10); api.save(); update(); });
  unlock(); update();
});

/* A stress element with sigma_x, sigma_y and tau_xy drawn on its faces. */
function drawElement(svg, q) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 180 160");
  var x0 = 60, y0 = 50, w = 60;
  svgEl("rect", { x: x0, y: y0, width: w, height: w, fill: "#f0f3f8", stroke: INK, "stroke-width": 2 }, svg);
  function arrow(xa, ya, xb, yb, color) {
    var dx = xb - xa, dy = yb - ya, L = Math.sqrt(dx * dx + dy * dy), ux = dx / L, uy = dy / L;
    svgEl("line", { x1: xa, y1: ya, x2: xb - ux * 7, y2: yb - uy * 7, stroke: color, "stroke-width": 3 }, svg);
    svgEl("path", { d: "M" + xb + " " + yb + " l" + (-ux * 10 - uy * 5) + " " + (-uy * 10 + ux * 5) + " l" + (uy * 10) + " " + (-ux * 10) + " Z", fill: color }, svg);
  }
  function normal(v, horizontal) {
    if (!v) return;
    var L = 12 + 26 * Math.abs(v) / 160, out = v > 0;
    [-1, 1].forEach(function (sg) {
      if (horizontal) {
        var xf = sg > 0 ? x0 + w + 2 : x0 - 2, y = y0 + w / 2;
        if (out) arrow(xf, y, xf + sg * L, y, RED); else arrow(xf + sg * L, y, xf, y, RED);
      } else {
        var yf = sg > 0 ? y0 - 2 : y0 + w + 2, x = x0 + w / 2;
        if (out) arrow(x, yf, x, yf - sg * L, RED); else arrow(x, yf - sg * L, x, yf, RED);
      }
    });
  }
  normal(q[0], true);
  normal(q[1], false);
  if (q[2]) {   // positive tau_xy: up on the +x face, right on the +y face, and opposite on the others
    var o = 7, a = 12, b = w - 12;
    arrow(x0 + w + o, y0 + b, x0 + w + o, y0 + a, BLUE);
    arrow(x0 - o, y0 + a, x0 - o, y0 + b, BLUE);
    arrow(x0 + a, y0 - o, x0 + b, y0 - o, BLUE);
    arrow(x0 + b, y0 + w + o, x0 + a, y0 + w + o, BLUE);
  }
}

Deck.piece("week06-l16-rank", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var row = el("div", { style: "display:flex;gap:10px" });
  fig.appendChild(head); fig.appendChild(row);
  var check = el("button", { type: "button", "class": "primary" }, "Check my order");
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var foot = el("div", { "class": "row" });
  var again = el("button", { type: "button" }, "Another three");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  [again, badge, count].forEach(function (n) { foot.appendChild(n); });
  [check, fb, foot].forEach(function (n) { ctl.appendChild(n); });
  var R, panels = [], NAMES = ["A", "B", "C"];
  for (var i = 0; i < 3; i++) (function (i) {
    var box = el("div", { style: "flex:1 1 0;border:1.5px solid #d8dde8;border-radius:10px;padding:6px 8px;background:#fff;display:grid;gap:5px;align-content:start" });
    var svg = svgEl("svg", { role: "img" });
    svg.style.width = "100%"; svg.style.maxHeight = "150px"; svg.style.flex = "none";
    var vals = el("p", { "class": "read" });
    var pick = el("div", { "class": "choices", role: "group" });
    var buttons = [1, 2, 3].map(function (k) {
      var b = el("button", { type: "button", "aria-pressed": "false" }, String(k));
      b.addEventListener("click", function () { choose(i, k); });
      pick.appendChild(b);
      return b;
    });
    var result = el("p", { "class": "fb" });
    [svg, vals, pick, result].forEach(function (n) { box.appendChild(n); });
    row.appendChild(box);
    panels.push({ svg: svg, vals: vals, pick: pick, buttons: buttons, result: result });
  })(i);
  function choose(i, k) {
    if (st.committed) return;
    var j = st.ranks.indexOf(k);
    if (j >= 0 && j !== i) st.ranks[j] = st.ranks[i];   // swap, so each rank is used once
    st.ranks[i] = k;
    api.save(); render();
  }
  function complete() { return st.ranks.slice().sort().join() === "1,2,3"; }
  function render() {
    panels.forEach(function (pn, i) {
      pn.buttons.forEach(function (b, k) {
        var on = st.ranks[i] === k + 1;
        b.classList.toggle("picked", on); b.setAttribute("aria-pressed", String(on));
        b.disabled = !!st.committed;
      });
      if (st.committed) {
        var place = R.order.indexOf(i) + 1, ok = place === st.ranks[i];
        pn.result.innerHTML = "σ′ = " + fmt(R.vm[i], 1) + " MPa: " + (place === 1 ? "closest to yielding" : place === 3 ? "farthest" : "between");
        pn.result.className = "fb " + (ok ? "ok" : "no");
      } else { pn.result.textContent = ""; pn.result.className = "fb"; }
    });
    check.disabled = !complete() || !!st.committed;
    var tried = Object.keys(st.first || {}), right = tried.filter(function (k) { return st.first[k]; }).length;
    count.textContent = tried.length ? "Right on the first try: " + right + " of " + tried.length + "." : "";
  }
  function setup() {
    var p = api.problem();
    R = rank(p);
    if (st.problem !== p) { st.problem = p; st.ranks = [0, 0, 0]; st.committed = false; st.fb = ""; st.ok = null; api.save(); }
    head.textContent = "Problem " + p + ": three points in the same steel. Rank them 1 (closest to yielding) to 3 (farthest).";
    panels.forEach(function (pn, i) {
      var q = R.states[i];
      drawElement(pn.svg, q);
      pn.svg.setAttribute("aria-label", "Element " + NAMES[i] + ": sigma x " + q[0] + " MPa, sigma y " + q[1] + " MPa, tau x y " + q[2] + " MPa");
      pn.vals.innerHTML = "<b>" + NAMES[i] + "</b>: σ<sub>x</sub> = " + fmt(q[0], 0) + ", σ<sub>y</sub> = " + fmt(q[1], 0) +
        ", τ<sub>xy</sub> = " + fmt(q[2], 0) + " MPa";
      pn.pick.setAttribute("aria-label", "Rank of element " + NAMES[i]);
    });
    setFb(fb, st.committed ? st.ok : null, st.committed ? st.fb : "Rank all three, then check.");
    render();
  }
  check.addEventListener("click", function () {
    if (!complete() || st.committed) return;
    var mine = [0, 1, 2].sort(function (a, b) { return st.ranks[a] - st.ranks[b]; }).join();
    var right = mine === R.order.join(), t;
    if (right) t = "Right. Each element's von Mises stress is now under it.";
    else if (mine === R.bigOrder.join()) t = "That ranks them by the largest stress on each element. In σ′ a shear stress enters as 3τ<sub>xy</sub><sup>2</sup>, so pure shear τ gives σ′&nbsp;=&nbsp;1.73τ, and two normal stresses partly cancel when they have the same sign and add when they do not. The values are now under each element.";
    else if (R.s1Order && mine === R.s1Order.join()) t = "That ranks them by the largest principal stress, σ<sub>1</sub>. σ′ measures the spread between the principal stresses, so shear or a compressive stress raises it. The values are now under each element.";
    else t = "Not this order. Work σ′ for each element from its components, Eq. (5-15); the values are now under each one.";
    st.first = st.first || {};
    if (!(st.problem in st.first)) st.first[st.problem] = right;
    st.committed = true; st.ok = right; st.fb = t;
    if (right && st.first[st.problem]) api.done();
    api.save();
    setFb(fb, right, t);
    render();
    again.focus();                                   // Check is now disabled; keep the keyboard in the piece
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); panels[0].buttons[0].focus(); });
  setup();
});

})(typeof window !== "undefined" ? window : globalThis);
